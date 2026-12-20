"""Local web interface for Attention Lab; standard library only."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import json
import webbrowser
import threading

from attention_lab.experiment import run_experiment, write_results

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
RESULTS = ROOT / "results"
LAST_CSV = RESULTS / "model_comparison.csv"


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body, content_type="application/json; charset=utf-8", extra_headers=None):
        data = body if isinstance(body, bytes) else (body.encode("utf-8") if isinstance(body, str) else json.dumps(body, ensure_ascii=False).encode("utf-8"))
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        for key, value in (extra_headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/":
            self._send(200, (WEB / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif path == "/download":
            if not LAST_CSV.exists():
                self._send(404, "Ainda não existem resultados.", "text/plain; charset=utf-8")
            else:
                self._send(200, LAST_CSV.read_bytes(), "text/csv; charset=utf-8",
                           {"Content-Disposition": 'attachment; filename="attention-lab-results.csv"'})
        else:
            self._send(404, {"error": "Not found"})

    def do_POST(self):
        if urlparse(self.path).path != "/api/run":
            self._send(404, {"error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 10000:
                raise ValueError("Pedido inválido.")
            config = json.loads(self.rfile.read(length))
            participants = int(config.get("participants", 200))
            steps = int(config.get("steps", 80))
            warmup = int(config.get("warmup", 15))
            seed = int(config.get("seed", 7))
            if not 20 <= participants <= 1000:
                raise ValueError("Participantes: escolhe um valor entre 20 e 1000.")
            if not 20 <= steps <= 200:
                raise ValueError("Passos: escolhe um valor entre 20 e 200.")
            if not 0 <= warmup < steps:
                raise ValueError("Warmup tem de ser inferior ao número de passos.")
            results = run_experiment(seed, participants, steps, warmup)
            write_results(results, RESULTS)
            self._send(200, json.dumps({"results": results}, ensure_ascii=False))
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            self._send(400, json.dumps({"error": str(exc)}, ensure_ascii=False))
        except Exception:
            self.log_error("Experiment failed")
            self._send(500, {"error": "Erro interno ao executar a experiência. Consulta a janela do terminal."})

    def log_message(self, fmt, *args):
        print("[Attention Lab] " + fmt % args)


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    url = "http://127.0.0.1:8765"
    print("Attention Lab aberto em " + url)
    print("Mantém esta janela aberta enquanto utilizas a aplicação.")
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nA encerrar Attention Lab...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

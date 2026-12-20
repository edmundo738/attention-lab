"""Command-line interface."""
import argparse
from .experiment import run_experiment, write_results


def main():
    parser = argparse.ArgumentParser(prog="attention-lab")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="run a synthetic benchmark")
    run.add_argument("--seed", type=int, default=7)
    run.add_argument("--participants", type=int, default=200)
    run.add_argument("--steps", type=int, default=80)
    run.add_argument("--warmup", type=int, default=15)
    run.add_argument("--out", default="results")
    args = parser.parse_args()
    results = run_experiment(args.seed, args.participants, args.steps, args.warmup)
    path = write_results(results, args.out)
    print(f"Saved results to {path}")
    print(f"{'model':<14} {'accuracy':>9} {'macro-F1':>9} {'log-loss':>10} {'Brier':>9}")
    for row in results:
        print(f"{row['model']:<14} {row['accuracy']:>9.3f} {row['macro_f1']:>9.3f} "
              f"{row['log_loss']:>10.3f} {row['brier_score']:>9.3f}")


if __name__ == "__main__":
    main()

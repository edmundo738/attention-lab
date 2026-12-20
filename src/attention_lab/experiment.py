"""Experiment orchestration and CSV export."""
import csv
import random
from pathlib import Path
from .agents import SimulatedPerson, TOPICS
from .environment import make_candidates
from .metrics import accuracy, macro_f1, log_loss, brier_score
from .recommenders import build_recommenders


def run_experiment(seed=7, participants=200, steps=80, warmup=15):
    if participants < 1 or steps < 1 or not 0 <= warmup < steps:
        raise ValueError("Require participants >= 1, steps >= 1 and 0 <= warmup < steps")
    results = []
    master_rng = random.Random(seed)
    for model in build_recommenders():
        y_true, y_pred, distributions, participant_scores = [], [], [], []
        for _ in range(participants):
            rng = random.Random(master_rng.randrange(2**32))
            person = SimulatedPerson.create(rng)
            history = []
            local_true, local_pred = [], []
            for step in range(steps):
                candidates = make_candidates(rng)
                prediction, probabilities = model.choose(candidates, history, person.context)
                observation = person.respond(step, candidates)
                if step >= warmup:
                    local_true.append(observation.chosen_topic)
                    local_pred.append(prediction)
                    y_true.append(observation.chosen_topic)
                    y_pred.append(prediction)
                    distributions.append(probabilities)
                history.append(observation)
            participant_scores.append(accuracy(local_true, local_pred))
        results.append({
            "model": model.name, "seed": seed, "participants": participants,
            "steps": steps, "warmup": warmup, "n_predictions": len(y_true),
            "accuracy": accuracy(y_true, y_pred),
            "macro_f1": macro_f1(y_true, y_pred, list(TOPICS)),
            "log_loss": log_loss(y_true, distributions),
            "brier_score": brier_score(y_true, distributions, list(TOPICS)),
            "participant_accuracy_mean": sum(participant_scores) / len(participant_scores),
        })
    return results


def write_results(results, output_dir):
    if not results:
        raise ValueError("results must not be empty")
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    path = output / "model_comparison.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    return path

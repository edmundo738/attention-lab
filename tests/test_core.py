import random
import pytest
from attention_lab.agents import SimulatedPerson
from attention_lab.environment import make_candidates
from attention_lab.experiment import run_experiment
from attention_lab.metrics import accuracy, brier_score


def test_candidate_generation_is_reproducible_and_unique():
    assert make_candidates(random.Random(12)) == make_candidates(random.Random(12))
    candidates = make_candidates(random.Random(12))
    assert len(candidates) == len(set(candidates))


def test_candidate_generation_rejects_invalid_size():
    with pytest.raises(ValueError):
        make_candidates(random.Random(1), 0)


def test_person_observation_is_valid():
    person = SimulatedPerson.create(random.Random(4))
    observation = person.respond(0, ("anime", "physics", "music"))
    assert observation.chosen_topic in observation.candidates
    assert 0.0 <= observation.watch_fraction <= 1.0


def test_metrics():
    assert accuracy(["a", "b"], ["a", "a"]) == .5
    assert brier_score(["a"], [{"a": 1.0, "b": 0.0}], ["a", "b"]) == 0.0


def test_seed_reproducibility():
    assert run_experiment(19, 8, 20, 5) == run_experiment(19, 8, 20, 5)


def test_four_models_are_evaluated():
    rows = run_experiment(2, 5, 12, 3)
    assert {row["model"] for row in rows} == {"random", "popularity", "recency", "contextual"}

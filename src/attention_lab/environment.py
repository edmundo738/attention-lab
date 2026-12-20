"""Candidate generation, independent of participants' latent state."""
import random
from .agents import TOPICS


def make_candidates(rng: random.Random, n: int = 5) -> tuple[str, ...]:
    if not 1 <= n <= len(TOPICS):
        raise ValueError(f"n must be between 1 and {len(TOPICS)}")
    return tuple(rng.sample(list(TOPICS), k=n))

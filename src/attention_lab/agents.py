"""Synthetic participant model. Latent state is intentionally private."""
from dataclasses import dataclass, field
import random

TOPICS = ("anime", "physics", "mathematics", "edits", "humor", "music", "sport", "news")
STUDY = frozenset({"physics", "mathematics"})
ENTERTAINMENT = frozenset({"anime", "edits", "humor"})
CONTEXTS = ("seated", "lying_down", "walking", "with_someone")


@dataclass(frozen=True)
class Observation:
    step: int
    context: str
    candidates: tuple[str, ...]
    chosen_topic: str
    watch_fraction: float


@dataclass
class SimulatedPerson:
    """A toy data-generating process, not a validated psychological model."""
    rng: random.Random
    intention: str
    energy: float
    interests: dict[str, float] = field(default_factory=dict)
    mood: float = 0.6
    context: str = "seated"
    history: list[Observation] = field(default_factory=list)

    @classmethod
    def create(cls, rng: random.Random, intention=None, energy=None):
        base = dict(zip(TOPICS, (.78, .68, .66, .64, .60, .52, .50, .35)))
        interests = {t: min(1.0, max(0.0, v + rng.uniform(-.18, .18)))
                     for t, v in base.items()}
        return cls(rng, intention or rng.choice(("study", "relax")),
                   energy if energy is not None else rng.uniform(.35, 1.0), interests)

    def utility(self, topic: str) -> float:
        value = self.interests[topic]
        if topic in STUDY:
            if self.intention == "study":
                value += .18 * self.energy
            value -= .22 * (1.0 - self.energy)
        elif topic in ENTERTAINMENT:
            value += .22 * (1.0 - self.energy)
        value += .08 * (self.mood - .5)
        return min(1.0, max(0.0, value))

    def respond(self, step: int, candidates: tuple[str, ...]) -> Observation:
        if self.rng.random() < .08:
            self.context = self.rng.choice(CONTEXTS)
        utilities = [self.utility(topic) + self.rng.gauss(0.0, .12)
                     for topic in candidates]
        chosen = candidates[max(range(len(candidates)), key=utilities.__getitem__)]
        multiplier = {"seated": 1.0, "lying_down": 1.12,
                      "walking": .72, "with_someone": .62}[self.context]
        watch = min(1.0, max(0.0, .25 + .65 * self.utility(chosen)
                             * multiplier + self.rng.gauss(0.0, .12)))
        self.energy = min(1.0, max(0.0, self.energy - .008 - .025 * watch))
        observation = Observation(step, self.context, candidates, chosen, watch)
        self.history.append(observation)
        return observation

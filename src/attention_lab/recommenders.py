"""Observable-history-only prediction baselines."""
from collections import Counter, defaultdict
import math
from .agents import Observation


class Recommender:
    name = "base"

    def probabilities(self, candidates, history: list[Observation], context):
        raise NotImplementedError

    def choose(self, candidates, history, context):
        probabilities = self.probabilities(candidates, history, context)
        return max(candidates, key=lambda topic: probabilities[topic]), probabilities


class RandomRecommender(Recommender):
    name = "random"

    def probabilities(self, candidates, history, context):
        return {topic: 1.0 / len(candidates) for topic in candidates}


class PopularityRecommender(Recommender):
    name = "popularity"

    def probabilities(self, candidates, history, context):
        counts = Counter(obs.chosen_topic for obs in history)
        weights = {topic: counts[topic] + 1 for topic in candidates}
        total = sum(weights.values())
        return {topic: weights[topic] / total for topic in candidates}


class RecencyRecommender(Recommender):
    name = "recency"

    def probabilities(self, candidates, history, context):
        counts = Counter(obs.chosen_topic for obs in history[-5:])
        weights = {topic: 1 + 2 * counts[topic] for topic in candidates}
        total = sum(weights.values())
        return {topic: weights[topic] / total for topic in candidates}


class ContextualRecommender(Recommender):
    """A simple empirical watch-fraction model; probabilities are heuristic."""
    name = "contextual"

    def probabilities(self, candidates, history, context):
        by_topic = defaultdict(list)
        by_topic_context = defaultdict(list)
        for obs in history:
            by_topic[obs.chosen_topic].append(obs.watch_fraction)
            if obs.context == context:
                by_topic_context[obs.chosen_topic].append(obs.watch_fraction)
        scores = {}
        for topic in candidates:
            overall = (sum(by_topic[topic]) / len(by_topic[topic])
                       if by_topic[topic] else .5)
            contextual = (sum(by_topic_context[topic]) / len(by_topic_context[topic])
                          if by_topic_context[topic] else overall)
            scores[topic] = .75 * overall + .25 * contextual
        peak = max(scores.values())
        weights = {topic: math.exp((scores[topic] - peak) / .25) for topic in candidates}
        total = sum(weights.values())
        return {topic: weights[topic] / total for topic in candidates}


def build_recommenders():
    return [RandomRecommender(), PopularityRecommender(),
            RecencyRecommender(), ContextualRecommender()]

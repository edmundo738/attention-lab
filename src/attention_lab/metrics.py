"""Metrics for multiclass predictions and probability estimates."""
import math


def accuracy(y_true, y_pred):
    return sum(a == b for a, b in zip(y_true, y_pred)) / len(y_true) if y_true else 0.0


def macro_f1(y_true, y_pred, labels):
    scores = []
    for label in labels:
        tp = sum(a == label and b == label for a, b in zip(y_true, y_pred))
        fp = sum(a != label and b == label for a, b in zip(y_true, y_pred))
        fn = sum(a == label and b != label for a, b in zip(y_true, y_pred))
        denom = 2 * tp + fp + fn
        scores.append(2 * tp / denom if denom else 0.0)
    return sum(scores) / len(scores) if scores else 0.0


def log_loss(y_true, probabilities):
    if not y_true:
        return 0.0
    return -sum(math.log(max(1e-15, p.get(label, 1e-15)))
                for label, p in zip(y_true, probabilities)) / len(y_true)


def brier_score(y_true, probabilities, labels):
    if not y_true:
        return 0.0
    return sum(sum((p.get(k, 0.0) - (1.0 if k == label else 0.0)) ** 2
                   for k in labels)
               for label, p in zip(y_true, probabilities)) / len(y_true)

"""Classify a first break using an externally supplied value area high."""


def classify(high, close, prior_high, vah):
    if high <= prior_high:
        return "no break"
    if close >= prior_high:
        return "held or tied"
    return "sweep" if close > vah else "at or below value"

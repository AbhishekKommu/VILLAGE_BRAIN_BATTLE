"""Scoring: 100 base points for a correct answer + up to 50 speed bonus."""

BASE_POINTS = 100
MAX_BONUS = 50


def calculate(correct, time_left, time_limit):
    if not correct:
        return 0
    time_limit = max(float(time_limit), 1.0)
    ratio = max(0.0, min(float(time_left), time_limit)) / time_limit
    return BASE_POINTS + int(round(MAX_BONUS * ratio))

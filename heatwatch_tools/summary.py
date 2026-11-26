"""Summaries of sample station readings."""


def average_temperature(readings):
    if not readings:
        raise ValueError("provide at least one reading")
    return sum(readings) / len(readings)

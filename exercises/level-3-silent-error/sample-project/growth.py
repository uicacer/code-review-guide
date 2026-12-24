"""Cell growth helpers. Sample code for the Level 3 silent-error exercise.

This code is deliberately imperfect. Your job in the exercise is to review it.
"""

import math


def growth_rate(n_start, n_end, hours):
    """Return the exponential growth rate per hour."""
    if n_start <= 0 or n_end <= 0:
        raise ValueError("cell counts must be positive")
    if hours <= 0:
        raise ValueError("hours must be positive")
    return math.log10(n_end / n_start) / hours


def doubling_time(n_start, n_end, hours):
    """Return the time in hours for the population to double."""
    rate = growth_rate(n_start, n_end, hours)
    if rate <= 0:
        raise ValueError("population is not growing")
    return math.log(2) / rate

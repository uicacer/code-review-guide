"""Tests for growth.py. They all pass. Part of the exercise is to see why that
is not enough.
"""

import pytest

from growth import doubling_time, growth_rate


def test_growth_rate():
    assert growth_rate(100, 1000, 1) == pytest.approx(1.0)


def test_doubling_time():
    assert doubling_time(100, 800, 9) == pytest.approx(6.908, abs=0.001)


def test_rejects_zero_count():
    with pytest.raises(ValueError):
        growth_rate(0, 100, 5)


def test_rejects_shrinking_population():
    with pytest.raises(ValueError):
        doubling_time(200, 100, 5)

# Answer Key: The Silent Error

## By hand

100 → 200 → 400 → 800 is **three doublings in 9 hours, so one doubling takes 3 hours.** The pull request says 6.9. It is wrong by a factor of 2.3, and nothing crashed.

## The cause

`growth_rate` uses `math.log10`, and `doubling_time` uses `math.log`, which is the natural logarithm. The formula *ln(2) / rate* is valid only when the rate also uses the natural logarithm. The error factor is ln(10) ≈ 2.303.

Each function looks fine by itself. The bug is in how they fit together, which is why reading line by line misses it.

```python
    return math.log(n_end / n_start) / hours
```

## Why the check was green

The expected value `6.908` is what the code printed. The test asks "does the code do what it does?" and the answer is always yes. `test_growth_rate` looks convincing too, because a tenfold increase in one hour gives a tidy `1.0`. The exponential growth rate for that case is really ln(10) ≈ 2.303 per hour.

The input checks are good, and they add to the false confidence: careful-looking code earns trust that the formula has not earned.

## A review comment

`issue (blocking): 100 to 800 cells is three doublings, so 9 hours should give a doubling time of 3 hours, not 6.9. growth_rate uses log10, but doubling_time assumes the natural log. The expected value in the test seems to come from the code's own output. Could we fix the log and use hand-worked cases in the tests?`

## Tests that would have caught it

```python
def test_three_doublings_in_nine_hours():
    # 100 -> 200 -> 400 -> 800, worked out by hand
    assert doubling_time(100, 800, 9) == pytest.approx(3.0)


@pytest.mark.parametrize("hours", [1, 5, 24])
def test_one_doubling_takes_exactly_the_elapsed_time(hours):
    # a property: if the population doubled once, that took all of the time
    assert doubling_time(100, 200, hours) == pytest.approx(hours)
```

After the fix, the two tests that contain copied values fail. That is correct: replace `1.0` with `math.log(10)`, and `6.908` with `3.0`.

## What you practiced

- An independent check that took one minute and no code.
- Asking where an expected value came from.
- Seeing that a green check, clean code, and careful error handling can surround a wrong number.

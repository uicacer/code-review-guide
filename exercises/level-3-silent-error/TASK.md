# Exercise: The Silent Error

Practices [Level 3](../../tutorial/level-3-expert-and-ai.md) and [Research code](../../docs/05-research-code.md). Time: about 10 minutes.

A labmate asked an AI agent for a function that computes how fast a cell culture doubles. The pull request says:

> *Adds `growth_rate` and `doubling_time`. Handles invalid input. All tests pass. For our culture (100 to 800 cells in 9 hours) the doubling time is 6.9 hours.*

The code is in [`sample-project/growth.py`](sample-project/growth.py), and the tests are in [`test_growth.py`](sample-project/test_growth.py).

## Steps

1. **First impression (1 min).** Skim both files. Would you approve? Write down yes or no.
2. **Run the tests.** From inside `sample-project/`:
   ```bash
   python -m pytest
   ```
3. **Check by hand, without the code (3 min).** A culture grows from 100 to 800 cells in 9 hours. How many times did it double? So how long does one doubling take? Compare your answer with the pull request.
4. **Find the cause (3 min).** Which line is wrong, and why does it look right?
5. **Explain the green check (2 min).** Why did `test_doubling_time` pass? Where did its expected value probably come from?
6. **Write one blocking review comment** and one test that would have caught the bug.

Then open [answer-key.md](answer-key.md).

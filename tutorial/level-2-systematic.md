# Level 2: Systematic Review and Automation

**Goal:** let machines do the boring checks, then find what they miss. Before this: [Level 1](level-1-feedback.md).

## Part A: Your automatic reviewers

| Tool | What it does | Python example |
|---|---|---|
| [Formatter](../GLOSSARY.md#automation-the-tools-that-review-code-for-you) | Rewrites code into one style, so nobody argues about layout | `ruff format` |
| [Linter](../GLOSSARY.md#automation-the-tools-that-review-code-for-you) | Spell-check for code: unused variables, undefined names | `ruff check` |
| [Type checker](../GLOSSARY.md#automation-the-tools-that-review-code-for-you) | Catches the wrong kind of data, such as text used as a number | `mypy` |
| [Secret scanner](../GLOSSARY.md#security-terms) | Blocks passwords and keys | `gitleaks` |
| [SAST](../GLOSSARY.md#security-terms) | A linter that looks for security holes | `bandit` |
| [Tests](../GLOSSARY.md#automation-the-tools-that-review-code-for-you) | Check that the code gives the answers you expect | `pytest` |

They run in two places. **Pre-commit hooks** run on your laptop at every commit, and give instant feedback. **CI** runs on a server at every pull request, where nobody can skip it.

**Set it up in a real project (about 30 minutes):**

```bash
# from your project's top folder, with this guide cloned next to it
cp ../understand-first/templates/.pre-commit-config.yaml .
mkdir -p .github/workflows
cp ../understand-first/templates/github-actions-ci.yml .github/workflows/ci.yml

pip install pre-commit
pre-commit install            # run the checks at every commit
pre-commit run --all-files    # check everything once
```

The first run will probably change many files. Commit that cleanup by itself. After your first pull request shows a green check, turn on [branch protection](../docs/06-hosting-and-structure.md#protect-main).

## Part B: What a person adds

Go in this order, and stop at the first level that has a serious problem:

1. **Correctness and design.** Is this the right method? Try to break it: empty, zero, negative, missing, duplicated, very large.
2. **Tests.** Which of those cases are covered? Where did each expected value come from?
3. **Readability.** Could a new lab member follow it?
4. **Style.** The formatter handles this.

> **A green CI check only tells you that the checks you wrote have passed.** If the tests cover only the easy cases, broken code will pass them.

Answer **within one business day**, and approve a change when it **improves the code**, even if it is not perfect. If a change is over 400 lines, ask the author to split it.

## Do it

[Exercise: three bugs behind a green check](../exercises/level-2-review/TASK.md) (15 minutes). Use the [review checklist](../templates/review-checklist.md).

**Solo note:** when you work alone, these tools are your first reviewer. After you set them up, they check every commit. Then read your own diff the next morning, in the order above.

---

**Next:** [Level 3: AI code and attackers](level-3-expert-and-ai.md) | Previous: [Level 1](level-1-feedback.md) | Back to the [Protocol](../PROTOCOL.md)

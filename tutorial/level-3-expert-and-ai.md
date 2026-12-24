# Level 3 - AI Code and Attackers

**Goal:** review code that nobody typed, and check sensitive code the way an attacker would. Before this: [Level 2](level-2-systematic.md).

## Part A - When an agent wrote it

AI-written code is usually tidy, well commented, and confident. Those are the signs we normally use to trust code, so they no longer help. Three problems hide behind them:

1. **The silent error.** It runs, it looks right, and the number is wrong.
2. **The invented part.** A package, function, or option that does not exist.
3. **The missing owner.** Nobody can say why it works.

Each one has a simple answer:

| Problem | What you do |
|---|---|
| Silent error | Compare with a value that you worked out **without the code**. See [six independent checks](../docs/05-research-code.md#six-independent-checks). |
| Invented part | Run it, and look up every unfamiliar import in the official documentation. |
| Missing owner | The explain-it test: what does it do and why, what would make it wrong, and how do we know that it is not? |

### Worked example

An agent was asked for a standard deviation "for our sample of 5 mice", and wrote:

```python
def spread(values):
    """Return the standard deviation of the sample."""
    return np.std(values)
```

It runs, it reads well, and the docstring says "sample". But `np.std` divides by *n* unless told otherwise, and a sample needs *n* - 1.

**Check by hand:** for 1, 2, 3, 4, 5, the mean is 3 and the squared distances add up to 10. The sample standard deviation is √(10/4) = 1.58. The code returns √(10/5) = 1.41. The fix is `np.std(values, ddof=1)`.

A test that the agent wrote by copying its own output, 1.41, would have been green forever.

**Do it:** [Exercise: the silent error](../exercises/level-3-silent-error/TASK.md) (10 minutes).

### If you are the one using the agent

Review starts before the code exists. Have the agent plan first, restate the plan yourself, build in small steps, and ask where it departed from the plan. The full loop, with prompts to copy, is in [Working with AI agents](../docs/07-developing-with-ai.md#the-loop).

## Part B - When it touches sensitive data

For patient data, logins, permissions, or a model's inputs and outputs, add [Layer 5](../PROTOCOL.md#layer-5---adversarial--phi-pass-sensitive-code-only). Ask the six STRIDE questions:

- **S**poofing: could someone pretend to be someone else?
- **T**ampering: could someone change what they should not?
- **R**epudiation: would a log show who did it?
- **I**nformation disclosure: could data leak through logs, errors, or test files?
- **D**enial of service: could one bad input bring it down?
- **E**levation of privilege: could someone get more access than intended?

For every hole that you find, ask the defender's question: **would we notice?** The details are in [Adversarial review](../docs/03-adversarial-review.md).

**Do it:** [Exercise: an AI pull request with patient data](../exercises/level-3-ai-phi/TASK.md) (15 minutes).

## Part C - Pass it on

Review a change together with a newer colleague. Next time, let them lead while you watch. Teaching it is the best test of whether you understand it.

**Solo note:** open a fresh AI session that has not seen your conversation and ask it to find errors in the diff. Then check its claims yourself. For sensitive data, play the attacker out loud for 15 minutes, and involve your security or privacy office.

---

Previous: [Level 2](level-2-systematic.md) · Back to the [Protocol](../PROTOCOL.md) · Go deeper: [docs](../docs/)

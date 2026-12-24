# Reviewing AI-Written Code

How to read a change that a person did not type. This is [Layer 4](../PROTOCOL.md#layer-4---human-review) with your attention moved to where AI fails. New words are in the [Glossary](../GLOSSARY.md).

**The stance:** treat it like a pull request from a fast, confident junior colleague who will never say "I was not sure about this part".

## Where to spend your attention

| Spend less on (tools handle it) | Spend more on (only a person can) |
|---|---|
| Formatting and naming | **Intent:** does it solve the real problem, or a nearby easier one? |
| Lint-level mistakes | **Method:** right formula, units, statistical test, and assumptions? |
| | **Edges:** empty input, missing values, zero, duplicates, error paths |
| | **Tests:** where did the expected values come from? |
| | **Reality:** does this package or function exist, and do what the code assumes? |
| | **Security:** permissions, input handling, secrets |
| | **Fit:** does it repeat something the project already has? |

## Why clean-looking code still needs you

- **Silent errors survive.** Agents fix what crashes, because the crash tells them. They fix far fewer errors that produce a plausible wrong number ([Piao et al. 2026](https://doi.org/10.48550/arXiv.2612.02482)).
- **People are bad at spotting wrong checks.** Programmers recognized correct AI-written assertions 74% of the time and incorrect ones only 49%, with the same confidence ([Kaufman et al. 2026](https://doi.org/10.48550/arXiv.2607.08885)).
- **Security review is often shallow, even when it is rewarded.** Of 400 submissions built from AI suggestions, 22% were fully secure ([Khalid et al. 2026](https://doi.org/10.48550/arXiv.2609.21020)). Participants who edited the suggestions more ended up with fewer vulnerabilities.
- **Passing tests do not predict quality.** Across five models, the share of tasks solved had no direct correlation with the quality or security of the code ([Sabra et al. 2025](https://doi.org/10.48550/arXiv.2508.14727)).

## A review in seven moves

1. **Read the description, not the code.** What should this do, and how was it checked?
2. **Predict.** Before opening a function, say what you expect to find in it. Surprises are where to look.
3. **Read the tests first.** Is any expected value simply what the code printed? Was an existing test loosened or deleted?
4. **Check one result yourself,** by hand or with a trusted tool.
5. **Look up every unfamiliar import.** In one study, [about 20% of the packages that models recommended did not exist](https://doi.org/10.48550/arXiv.2406.10279), and 43% of the invented names came back every time the prompt was repeated. Attackers can register such names.
6. **Zoom out.** Each piece may be fine while the whole does not fit together: three helpers doing one job, or two names for one idea.
7. **Ask the author to explain** the part that matters most. If they cannot, the change is not ready, however good it looks.

## Red flags

- A test changed in the same commit as the code that it was failing on.
- `except: pass`, or any error that disappears silently.
- Permissions widened "to make it work".
- A new dependency for a small job.
- Constants with no source.
- A large change with a one-line description.
- Real data, names, or keys in examples, logs, or test files.

## AI review bots

Tools such as Copilot code review can read a pull request and comment on it. They are a useful first pass for obvious bugs and missing tests. GitHub's own guidance says to use its tool [to supplement human review, not to replace it](https://docs.github.com/en/copilot/responsible-use/code-review).

Run one only after your hooks and CI are in place, expect some false alarms, and [check that the tool is approved for your data](../PROTOCOL.md#before-you-use-an-ai-tool-on-a-project). It reads whatever is in the diff.

---

Back to the [Protocol](../PROTOCOL.md) · Practice: [Level 3](../tutorial/level-3-expert-and-ai.md) · Next: [Adversarial review](03-adversarial-review.md)

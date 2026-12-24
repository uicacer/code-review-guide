# Solo and Team Review

The [protocol](../PROTOCOL.md) is the same for one person or ten. What changes is who plays each part. New words are in the [Glossary](../GLOSSARY.md).

## Working alone

Many research projects have one developer. A well-known guide to scientific computing even [leaves formal code review out](https://doi.org/10.1371/journal.pcbi.1005510), because it pays off most when several people write a lot of code together. A solo developer can use four substitutes for the missing colleague:

1. **Automation.** [Hooks](../templates/.pre-commit-config.yaml) and [CI](../templates/github-actions-ci.yml) catch style, secrets, and broken tests every time.
2. **Distance.** Open a pull request to yourself and read it the next morning, out loud, with the [checklist](../templates/review-checklist.md).
3. **An occasional human.** Thirty minutes a month, spent on the riskiest change. Try a labmate, a campus research computing group, or the [US-RSE community](https://us-rse.org/).
4. **A fresh AI session.** Ask a session that has not seen your conversation to look for errors in the diff. Check what it finds yourself.

AI makes working alone harder in one way, because you receive code that no person has thought through yet. The [explain-it test](../PROTOCOL.md#layer-2-author-self-review) makes sure that you have.

## Working as a team

- **One reviewer per change is usually enough.** At Google, [fewer than 25% of changes have more than one](https://doi.org/10.1145/3183519.3183525).
- **Rotate reviewers,** so that knowledge spreads and nobody becomes the bottleneck.
- **Review within one business day.**
- **The author owes the reviewer a reviewable change:** small, tested, explained, with the AI-written and least certain parts pointed out. A large change is now quick to generate and still slow to review. If you send a colleague AI output that you have not read, they end up doing your work.
- **Use [CODEOWNERS](../templates/CODEOWNERS.example)** when certain files need a certain person.
- **Count review as real work,** in planning and in credit.

## Checking that review still works

Over time, review can turn into clicking "approve" without reading. In a study of 33,596 AI-written pull requests on GitHub, [61% had no recorded review](https://doi.org/10.48550/arXiv.2605.02273), and most of the reviewed ones were reviewed only by other bots.

Watch for these signs, and look at trends rather than targets:

| Sign | What it may mean |
|---|---|
| Approvals within minutes of opening | Rubber-stamping |
| Nobody ever requests changes | Review has become a formality |
| Pull requests wait days for a first look | Changes are too large, or the load is uneven |
| The author cannot answer "why this way?" | [Comprehension debt](../GLOSSARY.md#ai-coding-terms) is building up |

Test coverage and linter counts are easy to collect, but they do not show that the code is correct, so do not use them as targets.

**Solo version:** did you read the diff after a break? Did you merge within a minute of opening it? Could you explain last month's change today?

---

Back to the [Protocol](../PROTOCOL.md) | Practice: [Level 1](../tutorial/level-1-feedback.md)

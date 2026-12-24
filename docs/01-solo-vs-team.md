# Solo and Team Review, and Keeping It Honest

The [protocol](../PROTOCOL.md) is the same for one person or ten. What changes is who plays each part. New words are in the [Glossary](../GLOSSARY.md).

## Working alone

Many research projects have one developer. A well-known guide to scientific computing even [leaves formal code review out](https://doi.org/10.1371/journal.pcbi.1005510), because it pays off most when several people write a lot of code together. So do not copy a big team's ceremony. Replace the missing colleague with four cheap substitutes:

1. **Automation.** [Hooks](../templates/.pre-commit-config.yaml) and [CI](../templates/github-actions-ci.yml) catch style, secrets, and broken tests every time.
2. **Distance.** Open a pull request to yourself and read it the next morning, out loud, with the [checklist](../templates/review-checklist.md).
3. **An occasional human.** Thirty minutes a month, spent on the riskiest change. Try a labmate, a campus research computing group, or the [US-RSE community](https://us-rse.org/).
4. **A fresh AI session.** Ask a session that has not seen your conversation to look for errors in the diff. It gives you leads, not approval.

AI makes the solo case harder in one way: you now receive code that nobody in the room has thought through. The [explain-it test](../PROTOCOL.md#layer-2---author-self-review) is how you put a person back in the room.

## Working as a team

- **One reviewer per change is usually enough.** At Google, [fewer than 25% of changes have more than one](https://doi.org/10.1145/3183519.3183525).
- **Rotate reviewers,** so that knowledge spreads and nobody becomes the bottleneck.
- **Review within one business day.**
- **The author owes the reviewer a reviewable change:** small, tested, explained, with the AI-written and least certain parts pointed out. Generating a large change is now cheap, and reviewing it is not. Sending unread AI output to a colleague moves your work onto them.
- **Use [CODEOWNERS](../templates/CODEOWNERS.example)** when certain files need a certain person.
- **Count review as real work,** in planning and in credit.

## Is review still working?

Review decays quietly into clicking "approve". In a study of 33,596 AI-written pull requests on GitHub, [61% had no recorded review](https://doi.org/10.48550/arXiv.2605.02273), and most of the reviewed ones were reviewed only by other bots.

Watch for these signs, and look at trends rather than targets:

| Sign | What it may mean |
|---|---|
| Approvals within minutes of opening | Rubber-stamping |
| Nobody ever requests changes | Review has become a formality |
| Pull requests wait days for a first look | Changes are too large, or the load is uneven |
| The author cannot answer "why this way?" | [Comprehension debt](../GLOSSARY.md#ai-coding-terms) is building up |

Test coverage and linter counts are easy to collect, but they do not tell you that the code is right. Do not make them the goal.

**Solo version:** did you read the diff after a break? Did you merge within a minute of opening it? Could you explain last month's change today?

---

Back to the [Protocol](../PROTOCOL.md) · Practice: [Level 1](../tutorial/level-1-feedback.md)

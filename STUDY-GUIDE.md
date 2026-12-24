# Study Guide: The Two-Hour Path

Read in this order. Times are estimates at a normal reading pace, plus the time to do the exercises properly. You can stop after any block and still have something useful.

| Block | What to do | Time |
|---|---|---|
| **1. The idea** | [README](README.md), then [PROTOCOL](PROTOCOL.md) | 12 min |
| **2. Mechanics** *(skip if you use pull requests)* | [Level 0](tutorial/level-0-mechanics.md) | 5 min |
| **3. Feedback** | [Level 1](tutorial/level-1-feedback.md) and its [exercise](exercises/level-1-feedback/TASK.md) | 14 min |
| **4. Systematic review** | [Level 2](tutorial/level-2-systematic.md) and its [exercise](exercises/level-2-review/TASK.md) | 24 min |
| **5. AI code and attackers** | [Level 3](tutorial/level-3-expert-and-ai.md), then the [silent-error](exercises/level-3-silent-error/TASK.md) and [patient-data](exercises/level-3-ai-phi/TASK.md) exercises | 35 min |
| **6. Going deeper** | The [docs](docs/), in this order: [working with agents](docs/07-developing-with-ai.md), [research code](docs/05-research-code.md), [reviewing AI code](docs/02-reviewing-ai-code.md), [adversarial review](docs/03-adversarial-review.md), [solo and team](docs/01-solo-vs-team.md), [hosting and structure](docs/06-hosting-and-structure.md) | 25 min |

**Total: just under two hours.** Setting up the templates in your own repository takes about 30 minutes more, and is worth doing soon after you finish reading.

**If you only have 30 minutes,** do block 1, then the [silent-error exercise](exercises/level-3-silent-error/TASK.md).

---

## Check yourself

Answer out loud, without looking. If you cannot answer one, the link takes you back to it.

1. Why is a green CI check not proof that code is correct? ([Level 2](tutorial/level-2-systematic.md))
2. What makes a test an *independent* check, and why does a test written by the same AI that wrote the code often fail to be one? ([Research code](docs/05-research-code.md))
3. What are the three questions of the explain-it test? ([Protocol, Layer 2](PROTOCOL.md#layer-2-author-self-review))
4. When may a reviewer approve code that is not perfect? ([The golden rule](PROTOCOL.md#the-golden-rule))
5. What are the six STRIDE letters, and what question does each one ask? ([Adversarial review](docs/03-adversarial-review.md))
6. Your agent can read your home folder. Name two things that could go wrong. ([Working with AI agents](docs/07-developing-with-ai.md#limit-what-the-agent-can-reach))
7. You work alone. Who is your reviewer? ([Solo and team](docs/01-solo-vs-team.md))

---

## Using it in your own work

- **Today:** open your next change as a pull request, even if only you will read it.
- **This week:** copy [`.pre-commit-config.yaml`](templates/.pre-commit-config.yaml) and the [CI workflow](templates/github-actions-ci.yml) into one real project.
- **This month:** add the [pull request template](templates/pull_request_template.md) and a short [agent instructions file](templates/AGENTS.md.example), and write one test whose expected value you worked out by hand.

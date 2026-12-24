# Understand First

**A short, practical guide to building research software with AI coding agents, and reviewing it well enough to trust the results.**

AI agents now write working code in minutes. In research, "it runs" is not the finish line: the number in your paper has to be right, somebody has to be able to explain how it was produced, and private data has to stay private. This guide gives you a small set of habits that protect those three things, whether you work alone or on a team.

> **The one rule:** if you cannot explain it, do not merge it.

You can read everything and do the exercises in **about two hours**. No background in code review is assumed, and every technical term is in the [Glossary](GLOSSARY.md).

---

## Why bother? Five findings

| Finding | Source |
|---|---|
| **Wrong answers often look fine.** When AI agents wrote clinical R analyses, they fixed nearly all crashes, but 13 to 25% of attempts still ran cleanly and gave the wrong result. | [Piao et al. 2026](https://doi.org/10.48550/arXiv.2612.02482) |
| **Researchers rarely check with tests.** Of 506 accounts of AI-assisted research coding, 53% mention running the code, 3% mention tests, and 2% mention a colleague's review. | [O'Brien et al. 2026](https://doi.org/10.48550/arXiv.2609.22049) |
| **Working code is not understood code.** Novices with unrestricted AI built more, but only 23% could later repair their own program. With an "explain it first" step, 62% could. | [Sankaranarayanan 2026](https://doi.org/10.48550/arXiv.2602.20206) |
| **Security has not kept up.** In a vendor benchmark of more than 100 models, about 38% of generated samples still contained a known vulnerability in late 2026. | [Veracode 2026](https://www.veracode.com/blog/2026-security-year-in-review/) |
| **Confidence is a poor guide.** Programmers caught only 49% of incorrect AI-written assertions, and felt just as sure when they were wrong. | [Kaufman et al. 2026](https://doi.org/10.48550/arXiv.2607.08885) |

Each study has limits. They are listed, with the rest of the sources, in [Evidence and references](docs/04-references.md).

---

## The protocol in one table

Six layers. Each one catches what the previous one missed. Full version: [PROTOCOL.md](PROTOCOL.md).

| Layer | Name | Who or what | The question it answers |
|---|---|---|---|
| **0** | Plan and scope small | Author | Do we know what "correct" means before any code exists? |
| **1** | Automate the obvious | Pre-commit hooks | Can a machine catch this before it is saved? |
| **2** | Author self-review | Author | Can I explain this change and show that it is right? |
| **3** | CI safety net | A server, on every pull request | Does it still pass on a clean machine? |
| **4** | Human review | Peer, or you the next day | Does it solve the real problem, correctly? |
| **5** | Adversarial and PHI pass | Someone playing attacker | How could this be abused, or leak data? |

Layers 0 to 4 apply to every change. Layer 5 applies when a change touches sensitive data, logins, permissions, or machine-learning inputs and outputs.

---

## Where to start

| You are | Go to |
|---|---|
| Reading the whole guide | [Study guide](STUDY-GUIDE.md): the two-hour path, in order |
| In a hurry | [PROTOCOL.md](PROTOCOL.md), then copy the [templates](templates/) |
| New to Git and pull requests | [Tutorial Level 0](tutorial/level-0-mechanics.md) |
| Already using AI agents | [Working with AI agents](docs/07-developing-with-ai.md) and [Tutorial Level 3](tutorial/level-3-expert-and-ai.md) |
| Working alone | [Solo and team review](docs/01-solo-vs-team.md) |
| Handling patient or other sensitive data | [Adversarial review](docs/03-adversarial-review.md) |

## What is in the repository

- **[PROTOCOL.md](PROTOCOL.md)**: the workflow itself.
- **[tutorial/](tutorial/)**: four short levels, from "what is a pull request?" to reviewing AI code that touches patient data.
- **[exercises/](exercises/)**: four hands-on exercises with answer keys.
- **[docs/](docs/)**: one short page per topic, for when you want more depth.
- **[templates/](templates/)**: files to copy into your own project.
- **[GLOSSARY.md](GLOSSARY.md)**: plain-language definitions. Look things up; do not read it end to end.

This guide covers review and AI-assisted development. For the wider foundations (environments, containers, data management, licensing), see the companion workshop material: https://github.com/uicacer/Best_Practices_In_Research_Software_Development

---

## License

[Creative Commons Attribution 4.0](LICENSE). Use it, adapt it, teach from it, and give credit.

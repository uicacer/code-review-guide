# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

**Understand First** is a short documentation and templates repository on building research software with AI coding agents and reviewing it well, solo or on a team. It is organized around a 6-layer code-review protocol. The GitHub repo is `uicacer/understand-first`. Content is Markdown, except for two small Python sample projects.

- **PROTOCOL.md**: the canonical 6-layer workflow. Everything else must agree with it.
- **STUDY-GUIDE.md**: the two-hour reading order.
- **tutorial/**: Levels 0 to 3.
- **exercises/**: four exercises with answer keys (Level 0 uses GitHub Skills).
- **docs/**: one short page per topic. `04-references.md` holds the evidence tables.
- **templates/**: files to copy into other projects.
- **GLOSSARY.md**: plain-language definitions.

## The sample projects are wrong on purpose

`exercises/level-2-review/sample-project/` and `exercises/level-3-silent-error/sample-project/` contain deliberate bugs, and their tests pass on purpose. Do not fix the code or add tests without updating the matching `answer-key.md`.

```bash
(cd exercises/level-2-review/sample-project && python -m pytest)
(cd exercises/level-3-silent-error/sample-project && python -m pytest)
```

## Keep it short

The whole guide, with exercises, must stay close to **two hours**. Before you add something, look for what it replaces. Each idea has one home; other pages link to it. If you change a page's length noticeably, update the times in STUDY-GUIDE.md.

## Writing style

- The reader is a researcher or research software engineer who may be new to code review. Assume no knowledge. Link a term to GLOSSARY.md on first use.
- Plain, direct sentences. No em dashes, and no spaced hyphens used as dashes. Avoid slogans, one-line punchlines, "X, not Y" contrasts, rhetorical questions, and bold lead-ins that only announce the point. No contractions in prose (quoted comments and code are fine).
- Vendor-neutral. Name a product only as an example or a source.

## Rules for claims

- Every number and every research claim needs a source that you have opened and checked.
- Add the source to `docs/04-references.md` with its kind and its limits. Do not call a preprint peer reviewed.
- Small, vendor, or novice-only studies must say so there.
- Keep HIPAA statements precise: a disclosure is *presumed* to be a breach unless a risk assessment shows a low probability of compromise. Do not write legal conclusions.

## Invariants

- The six layers: 0 plan and scope small, 1 automate the obvious, 2 author self-review, 3 CI safety net, 4 human review, 5 adversarial and PHI pass.
- The layer table in README.md stays in sync with PROTOCOL.md.
- Every layer, and every tutorial level, has a solo version.
- A new Layer 5 requirement must also appear in `templates/review-checklist.md`.
- New terms go into GLOSSARY.md.
- Tutorial levels link to the previous and next level. Every page links back to PROTOCOL.md.
- Review comments use Conventional Comments (https://conventionalcomments.org/).
- PHI, STRIDE-lite, least privilege, audit logs, and synthetic data keep their precise meaning.
- Headings in PROTOCOL.md and GLOSSARY.md are link targets. If you rename one, fix the links to it.

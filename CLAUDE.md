# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

**Understand First** is primarily a documentation and templates repository on building software with AI coding agents and reviewing it well (solo or on a team), organized around a 6-layer code-review protocol. The GitHub repo is `uicacer/understand-first`. All content is Markdown except for a small Python sample project in `exercises/level-2-review/sample-project/` (deliberately imperfect code used as review practice material - do not "fix" it without updating the exercise answer key).

- **[PROTOCOL.md](PROTOCOL.md)**: the canonical 6-layer code review workflow (the "standard")
- **[tutorial/](tutorial/)**: 4-level hands-on tutorial (Level 0 mechanics → Level 3 expert/AI)
- **[docs/](docs/)**: deep-dives: solo review, reviewing AI code, adversarial review, measuring review health, references, hosting & project structure, developing with AI
- **[templates/](templates/)**: reusable artifacts: PR template, review checklist, `.pre-commit-config.yaml`, CODEOWNERS example, GitHub Actions CI workflow
- **[exercises/](exercises/)**: hands-on exercises with answer keys for tutorial Levels 1 to 3 (Level 0 uses GitHub Skills)
- **[GLOSSARY.md](GLOSSARY.md)**: plain-language definitions for every term used in the docs
- **[slides/](slides/)**: the talk version of the protocol - `Code_Review_Guide.pptx` (the deck shared as Google Slides, linked from README.md) and `code-review-protocol.md` (its Markdown source)

## Running the sample project

The only executable code is the Level 2 review exercise. Its tests are plain `pytest` with no dependencies:

```bash
cd exercises/level-2-review/sample-project && python -m pytest
```

The tests pass on purpose - they only cover the happy path. That green-but-incomplete state *is* the lesson, so do not add tests or fix the code without also updating `exercises/level-2-review/answer-key.md`.

## Conventions

**Tone and audience:** Written for research software engineers who may be new to code review. Explanations assume the reader knows nothing; every technical term is defined in GLOSSARY.md and cross-linked on first use.

**Cross-linking:** Every doc that introduces a term links to `GLOSSARY.md#anchor`. Every doc links back to PROTOCOL.md and to related tutorial levels. Keep these links alive when editing.

**The 6-layer model** (the organizing principle across all docs):
| Layer | Name | Who/what |
|---|---|---|
| 0 | Plan & scope small | Author |
| 1 | Automate the obvious | Pre-commit hooks |
| 2 | Author self-review | Author |
| 3 | CI safety net | GitHub Actions |
| 4 | Human review | Peer reviewer |
| 5 | Adversarial & PHI pass | Rotating attacker (for sensitive data) |

**Solo mode** is a first-class variant: any change to team-mode layers must have a corresponding solo-mode equivalent documented.

**PHI / HIPAA context:** The protocol is general-purpose - it applies to any software project - but gives extra care to sensitive/regulated data (e.g., patient data on AWS HealthLake/FHIR). Security and PHI language in docs/Layer 5 must stay precise (STRIDE-lite, least-privilege, audit logs, synthetic test data).

**Conventional Comments** (`praise:`, `nitpick:`, `suggestion:`, `issue:`, `question:` with `(blocking)`/`(non-blocking)`) are used throughout as the standard for review feedback. References to this convention link to https://conventionalcomments.org/.

## Editing guidance

When adding or revising content, maintain these invariants:
- New terms introduced in any doc must be added to GLOSSARY.md.
- Any new layer-5 requirement must also appear in `templates/review-checklist.md`.
- Tutorial levels must stay sequential; each level references the previous and next.
- The protocol summary table in README.md must stay in sync with PROTOCOL.md.
- `slides/code-review-protocol.md` and `slides/Code_Review_Guide.pptx` are two renderings of the same talk; keep them in sync when either changes.

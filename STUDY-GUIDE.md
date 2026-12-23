# Study Guide — How to Learn This Whole Guide

A suggested path through everything in this repository, in order, for someone starting from zero. Follow it to **learn code review yourself**, to **prepare for interviews**, or to **prepare to teach it** (e.g., the [ACER slide deck](slides/code-review-protocol.md)) — teaching it back is the strongest way to lock it in.

> Total time if you do every exercise: roughly **12–15 hours**, comfortably spread over two weeks. You can go faster by skimming parts you already know.

---

## The path, in phases

### Phase 0 — Orientation *(30 min)*
Read [README.md](README.md), then just the **"layers at a glance"** diagram and the **golden rule** in [PROTOCOL.md](PROTOCOL.md).
- **Goal:** say the six layers from memory, and explain *why* cheap/automatic checks come before scarce/human judgement.

### Phase 1 — The standard *(2–3 hrs) · your interview backbone*
Read [PROTOCOL.md](PROTOCOL.md) slowly, layer by layer, with [GLOSSARY.md](GLOSSARY.md) open beside it. After each layer, write your own one-sentence summary in your notes.
- **Goal:** explain every layer, the solo-mode variant of each, and the adoption ladder, in your own words.

### Phase 2 — Mechanics *(Level 0, ~2 hrs)*
[tutorial/level-0-mechanics.md](tutorial/level-0-mechanics.md). If git, branches, and PRs are already second nature, skim — but do read the new companion, [Where your code lives, and how it's organized](docs/06-hosting-and-structure.md), which covers hosting a repo and project structure.
- **Goal:** create a repo, set up branch protection, open a PR, and leave a review.

### Phase 3 — Giving & receiving feedback *(Level 1 + exercise, ~2 hrs)*
[tutorial/level-1-feedback.md](tutorial/level-1-feedback.md), then do [exercises/level-1-feedback/](exercises/level-1-feedback/) **before** reading its answer key.
- **Goal:** fluently write [Conventional Comments](https://conventionalcomments.org/) (`praise:`, `suggestion:`, `issue: (blocking)`, …) and take feedback without ego.

### Phase 4 — Systematic review & automation *(Level 2 + exercise, ~3 hrs) · linting / hooks / CI live here*
[tutorial/level-2-systematic.md](tutorial/level-2-systematic.md). Actually set up [`.pre-commit-config.yaml`](templates/.pre-commit-config.yaml) and a [CI workflow](templates/github-actions-ci.yml) on a throwaway repo. Then review the deliberately-imperfect project in [exercises/level-2-review/](exercises/level-2-review/) and compare to its answer key.
- **Goal:** run a review in priority order (correctness → tests → readability → style *last*), and have machines do the mechanical checks for you.

### Phase 5 — Expert: AI code & adversarial review *(Level 3 + exercise, ~3 hrs)*
[tutorial/level-3-expert-and-ai.md](tutorial/level-3-expert-and-ai.md), plus [docs/02-reviewing-ai-code.md](docs/02-reviewing-ai-code.md) and [docs/03-adversarial-review.md](docs/03-adversarial-review.md). Do the [exercises/level-3-ai-phi/](exercises/level-3-ai-phi/) exercise (STRIDE-lite on an AI-generated PHI pull request).
- **Goal:** review AI-generated code critically, and run a STRIDE-lite adversarial/PHI pass.

### Phase 6 — Depth & evidence *(docs, as needed)*
[docs/01-solo-vs-team.md](docs/01-solo-vs-team.md) (team vs. solo in depth), [docs/05-measuring-review-health.md](docs/05-measuring-review-health.md), and [docs/04-references.md](docs/04-references.md) for the research to cite.

### Phase 7 — Teach it back
Rehearse the [slide deck](slides/code-review-protocol.md). If you can present it and field questions, you have mastered it.

---

## If you are preparing for interviews

Be able to recite these cold:
- **The six layers**, and *why* they are ordered cheap/automatic → scarce/human ([defense in depth](GLOSSARY.md#security-terms)).
- **Review priority order:** correctness & design → tests → readability → style *last* (and style is automated, so you shouldn't be commenting on it at all).
- **The golden rule:** approve once the change *improves code health* — not once it is perfect.
- **Conventional Comments** and blocking vs. non-blocking.
- **The ~400-line rule** and why small PRs are the highest-leverage habit.
- **Reviewing AI code:** the ["70% problem"](GLOSSARY.md#ai-coding-terms), require proof it ran, human accountability for every line.
- **Calibrating to [blast radius](GLOSSARY.md#review-culture--process-terms)** — except that PHI/auth/data-access is always high-risk.

## If you are preparing to teach it (the ACER talk)

The deck already exists: [slides/code-review-protocol.md](slides/code-review-protocol.md) (source) and `slides/Code_Review_Guide.pptx`. Rehearse it against Phases 1, 4, and 5 above, which supply the depth behind each slide. Expect audience questions on: "isn't this too heavy for a small team?" (→ adoption ladder, solo mode), "can't AI just review it?" (→ AI bots are a first pass, not a verdict; human accountability), and "what about our patient data?" (→ Layer 5, no PHI in Git ever).

---

*Part of the [Code Review guide](README.md). The canonical standard is [PROTOCOL.md](PROTOCOL.md).*

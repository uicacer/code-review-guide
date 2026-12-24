# The Code Review Protocol

> **This is our standard.** It is a stack of **layers**. Each layer catches problems so the next layer sees less noise - cheap automated checks first, scarce human judgement last.
>
> **New to the terms** (lint, hook, CI, SAST, PHI, STRIDE...)? Every word is explained in the [**Glossary**](GLOSSARY.md). Never heard of a pull request? Start with the [**tutorial**](tutorial/).

**Golden rule (from [Google eng-practices](https://google.github.io/eng-practices/review/reviewer/standard.html)):** *Approve a change once it improves the overall [code health](GLOSSARY.md#review-culture--process-terms) of the system - do not demand perfection.* Review is for correctness, security, and shared understanding, not personal taste.

**Why this matters now.** When an AI can write in two hours what used to take a year, the scarce skill is no longer writing code but *understanding, trusting, and verifying* it. That is the theme of this whole guide: every layer below exists to keep a human genuinely understanding, and accountable for, what ships. The point is not to slow you down for its own sake. It is that a project you finish in two months and understand beats one you finish in two hours and do not.

---

## The layers at a glance

```
                     ┌─────────────────────────────────────────────┐
  cheap / automatic  │ Layer 0  Plan & scope small                 │
         │           │ Layer 1  Automate the obvious   (hooks)     │
         │           │ Layer 2  Author self-review     (you)       │
         │           │ Layer 3  CI safety net          (every PR)  │
         ▼           │ Layer 4  Human review           (a peer)    │
  scarce / human     │ Layer 5  Adversarial & PHI pass (sensitive) │  ← added for sensitive data
                     └─────────────────────────────────────────────┘
                              → MERGE (improves code health)
```

**Layers 0-4 are all industry-standard good practice** - keeping changes small and planning before building is as foundational as running a linter. **Layer 5 is what we add** specifically for code that handles **sensitive or patient data**, where a bug is not just wrong but potentially a reportable breach. A **solo mode** (bottom of this page) tells you what changes when you are the only developer.

---

## Layer 0 - Plan & scope small
*Not a filter - it decides how much work every later layer has to do.*
- Know what you are building **before** you write it. For AI-assisted work, write a short [spec](GLOSSARY.md#ai-coding-terms) first (see [Reviewing AI code](docs/02-reviewing-ai-code.md)).
- **Keep each change under ~400 changed lines.** Small changes get reviewed faster and more thoroughly; big ones are harder to review carefully, so defects slip through unnoticed.
- One logical change per [pull request](GLOSSARY.md#the-basics-git-branches-and-pull-requests). Split unrelated work into separate PRs.
- **Review the plan, not just the code.** The cheapest place to catch a bad approach is *before* generation: fixing a plan is a one-line edit, while fixing generated code is a rework cycle. For non-trivial AI-assisted work, get the spec/approach reviewed first.
- **Size AI tasks to roughly 40% of the model's context window.** Beyond that, output quality degrades (called "[context rot](GLOSSARY.md#ai-coding-terms)") and the change grows too big to review well. Smaller tasks help the AI and the reviewer alike.

## Layer 1 - Automate the obvious
*Machines catch mechanical problems the instant you commit. No human judgement needed.*
- A [**pre-commit hook**](GLOSSARY.md#automation-the-tools-that-review-code-for-you) runs automatically every time you commit and blocks the commit if a check fails. It runs:
  - a [**linter**](GLOSSARY.md#automation-the-tools-that-review-code-for-you) (flags likely mistakes),
  - a [**formatter**](GLOSSARY.md#automation-the-tools-that-review-code-for-you) (fixes style so nobody argues about it),
  - a [**type checker**](GLOSSARY.md#automation-the-tools-that-review-code-for-you) (catches wrong-data-type bugs),
  - a [**secret scanner**](GLOSSARY.md#security-terms) (blocks passwords/keys from being committed).
- Set-up is one file: [`templates/.pre-commit-config.yaml`](templates/.pre-commit-config.yaml). Learn it in [Tutorial Level 2](tutorial/level-2-systematic.md).

## Layer 2 - Author self-review
*Before you ask anyone (or any tool) to look, you review your own work.*
- **Run the code.** "It compiles" is not proof it works - see it actually run.
- **Read your own [diff](GLOSSARY.md#the-basics-git-branches-and-pull-requests)** line by line, as if a stranger wrote it. Ideally after a short break.
- Optionally get an **AI review in fresh context** (a second AI session that did not write the code) as a quick first opinion - never as final sign-off.
- **Write a clear PR description:** *what changed, why, how to test, rollback plan.* Use the [PR template](templates/pull_request_template.md).
- **If AI wrote any of it:** say so, and point to the parts you are least sure about. You are accountable for every line regardless of who/what typed it. (The "[AI PR contract](docs/02-reviewing-ai-code.md)".)

## Layer 3 - CI safety net
*An automatic server re-runs everything on every pull request, so nothing slips through because someone forgot.*
- [**CI (Continuous Integration)**](GLOSSARY.md#automation-the-tools-that-review-code-for-you) - e.g., **GitHub Actions**: runs on every PR and reports pass/fail:
  - the full [test suite](GLOSSARY.md#automation-the-tools-that-review-code-for-you),
  - the same lint/format/type checks (in case a hook was skipped),
  - [**SAST**](GLOSSARY.md#security-terms) (scans source code for security holes) and [**dependency scanning**](GLOSSARY.md#security-terms) (checks your libraries for known vulnerabilities),
  - secret scanning again, on the whole history.
- A red (failing) CI check means **no human review yet**: fix CI first.
- **AI PR-review bot** (e.g., GitHub Copilot review, CodeRabbit): runs automatically on every PR and posts inline comments as a first-pass commenter. Unlike the deterministic checks above, it makes probabilistic judgment calls - treat its output as suggestions, not verdicts, and verify before applying. Clears 70-80% of low-hanging-fruit nits so the human reviewer focuses on what matters. **Strongly recommended for solo developers**, who have no human peer reviewer and need every automated substitute they can get. Optional for teams with a dedicated human reviewer.

> ### ⚠ PHI CAVEAT - READ BEFORE ENABLING ANY AI REVIEW BOT
>
> **These tools send your entire diff to their servers.** Your codebase may contain PHI accidentally - test fixtures with real patient records, hardcoded MRNs, sample values in comments, or config files with credentials. Any of that goes to a third-party server. This is not a hypothetical: it is the most common source of inadvertent PHI disclosure in software teams using AI tooling.
>
> **Per-tool status (verified October 2026 - re-check before adoption as policies change):**
> - **[CodeRabbit](https://coderabbit.ai/privacy)** - most transparent: explicitly states no training on your code (except open-source repos), SOC 2 Type II certified, HIPAA mentioned in privacy policy. Contact them for a BAA before using with any PHI repository.
> - **[GitHub Copilot](https://github.com/features/copilot)** - Business/Enterprise plans do not train on your code; Individual plan may. HIPAA BAA not in public documentation - **contact GitHub/Microsoft sales before using with PHI repos**.
> - **[Graphite](https://graphite.com/privacy)** - does not mention HIPAA, training practices, or data isolation anywhere in public documentation. **Do not use with PHI repositories until their security team confirms compliance in writing.**
>
> Full comparison table with source links: [Reviewing AI code](docs/02-reviewing-ai-code.md#ai-reviewer-tools---what-they-are-and-do-we-need-them).

## Layer 4 - Human review
*Now a person spends their scarce attention only on what machines cannot judge.* Review in **priority order**: do not sweat the small stuff until the big stuff is clear:
1. **Correctness, design & alignment**: does it do the right thing, fit the architecture, and do *exactly* what it claims with no unrelated or tangled changes?
2. **Tests**: do they exist and cover the new logic and edge cases?
3. **Readability & naming**: will someone understand this in six months?
4. **Style**: *last*, and automated so humans never argue about it.

Rules of the human pass:
- **Respond within one business day.** Slow reviews block the author more than they help.
- **Use [Conventional Comments](https://conventionalcomments.org/):** prefix every comment - `praise:`, `nitpick:`, `suggestion:`, `issue:`, `question:` - and mark `(blocking)` vs `(non-blocking)`. Learn this in [Tutorial Level 1](tutorial/level-1-feedback.md).
- Comment on the code, not the person. Explain *why*. Ask, do not command.

**Calibrate review depth to risk ([blast radius](GLOSSARY.md#review-culture--process-terms)).** Not every change needs the same scrutiny. Spend your attention where a mistake would hurt most:
- **Low risk** (docs, tests, isolated helpers, cosmetic changes): a higher-level conceptual review is enough. Does the approach make sense? You may skip the line-by-line.
- **Medium / high risk** (shared code, data migrations, auth, API contracts, CI/CD, infrastructure): full line-by-line review.
- An AI reviewer can *suggest* a risk level, but a human decides. The point is not to review less. It is to reallocate attention to the changes that need it.
- **Caveat (non-negotiable):** risk-tiering may lighten Layer 4, but **never Layer 5**. Anything touching PHI, authentication, or data access is high-risk *by definition* and always gets the full [adversarial pass](docs/03-adversarial-review.md). "Low risk" is never a loophole around patient-data protections.

---

## Layer 5 - Adversarial & PHI pass  *(sensitive code only)*

**Required** for any change touching **sensitive or regulated data (e.g., patient data/PHI), authentication, data access, de-identification, a secure compute environment, or ML inputs/outputs**: common in research, data, and clinical projects (for example, a FHIR health-data pipeline). Full walkthrough with plain-language explanations: [Adversarial review](docs/03-adversarial-review.md).

This layer adds the **attacker's point of view** on top of normal review:
- One reviewer (rotating weekly) puts on the [**attacker hat**](GLOSSARY.md#the-adversarial-redblue-team-terms): instead of "does this work?", they ask **"how would I abuse this?"** This is [**adversarial review**](GLOSSARY.md#the-adversarial-redblue-team-terms).
- They run the [**STRIDE-lite**](GLOSSARY.md#the-adversarial-redblue-team-terms) checklist - six yes/no questions, one per threat type (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege).
- **PHI questions:** Is any patient data exposed in logs, errors, URLs, or test data? Is access [least-privilege](GLOSSARY.md#security-terms)? Is data encrypted [at rest and in transit](GLOSSARY.md#security-terms)? Are [audit logs](GLOSSARY.md#security-terms) on?
- **Defender follow-up (the "blue team" half):** for each risk found, ask *"would our logs/alerts catch it if it happened?"* If not, write it down as a detection gap.
- Use the [security & PHI checklist](templates/review-checklist.md).
- **If the change touches ML/AI components** (training, inference, data pipelines feeding a model), STRIDE-lite is not enough on its own - run the [AI/ML angle](docs/03-adversarial-review.md#the-aiml-angle-relevant-to-ml-projects) from docs/03 alongside it. STRIDE was designed for general software and does not cover ML-specific threats: **model poisoning** (adversarially corrupting training data to skew outputs), **membership inference** (querying a trained model to recover whether a specific patient was in the training set - a direct PHI risk), and **adversarial inputs** (crafted inputs that cause the model to behave incorrectly). These are not hypothetical for clinical ML systems; they require an explicit additional pass.

> **Why we add this:** a normal review asks if the code is correct. For patient data, a bug is not just wrong - it can be a reportable **HIPAA** breach or a harmful clinical result. The attacker lens catches a different, higher-stakes class of problem. See [why red/blue teaming, right-sized](docs/03-adversarial-review.md).

---

## Merge
- Author resolves every `(blocking)` comment (discuss, do not silently ignore).
- Receive feedback gracefully: fix the code, do not defend ego. Disagree productively; escalate if truly stuck.
- Reviewer **approves once the change improves code health**: not once it is flawless.
- **Squash merge** with a clear message; delete the branch.
- **Monitor** for ~30 minutes after any production deploy.

---

## Solo mode - when you are the only developer

Many projects have just one developer and no one to be the Layer 4 "peer." You do not skip review - you **manufacture** it. What changes:

| Layer | Team | **Solo** |
|---|---|---|
| 0 Plan & scope | same | same |
| 1 Hooks | same | **same - your most important safety net** |
| 2 Self-review | same | **same - do it seriously, with a delay** |
| 3 CI | same | **same - it is your tireless reviewer; also add an AI PR-review bot (strongly recommended - your closest substitute for a human peer; check data-handling terms first for PHI repos)** |
| 4 Human review | a peer approves | **you review your own PR the next morning, by checklist; + a monthly 30-min review with a peer (a colleague, collaborator, or someone found through a community like [US-RSE](https://us-rse.org/) or a departmental code clinic); + an AI review tool (e.g., CodeRabbit, GitHub Copilot review) as an additional automated pass when no human peer is available** |
| 5 Adversarial | rotating adversary | **a timed 15-minute attacker pass on your own diff, out loud** |

Honest note: for tiny, throwaway solo scripts, full process is overkill - lean on Layers 1-3 and a quick self-review. Scale up as the code gets closer to real patient data or production. Full detail: [Solo vs team](docs/01-solo-vs-team.md).

---

## Adoption ladder - start light, grow with the team
1. **Day one (even solo):** Layers 0-3 - pre-commit + CI + self-review, PR template in use.
2. **A second person joins:** add Layer 4 - one required reviewer per PR, rotate the role, one-business-day response.
3. **Code touches PHI / secure compute:** turn on Layer 5 - adversarial pass + security checklist.
4. **Larger / cross-team:** add [`CODEOWNERS`](GLOSSARY.md#review-culture--process-terms), required reviews, and dual approval across team boundaries. Avoid heavyweight central approval boards - evidence shows they make delivery slower *and* less stable.

See the full [references](docs/04-references.md).

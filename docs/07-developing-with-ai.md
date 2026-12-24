# Developing with AI, So You Still Understand It

> **The companion to [Reviewing AI code](02-reviewing-ai-code.md).** That page is about *verifying* AI output. This one is about the step before: *how to build with an AI agent so the result is correct, reviewable, and - above all - still understood by a human.* It maps onto [Layer 0 (plan)](../PROTOCOL.md#layer-0---plan--scope-small), [Layer 2 (self-review)](../PROTOCOL.md#layer-2---author-self-review), and [Layer 5 (adversarial)](../PROTOCOL.md#layer-5---adversarial--phi-pass-sensitive-code-only).
>
> New words are in the [Glossary](../GLOSSARY.md).

**The one principle:** *optimise for comprehension, not velocity.*

> **The trade this guide asks you to make.** A project that took a year before AI should not now take two hours. It should take about two months. You give up most of the raw speed on purpose, and in return you keep the three things the two-hour version throws away: a human who genuinely understands the system, code that stays maintainable, and security you can actually vouch for. Finishing in two hours *feels* like saving a year, but if nobody understands the result you have not saved that year, you have borrowed it at interest, and the bill comes due at the first bug, breach, or change request. Deliberate-but-understood beats fast-but-unowned.

The goal of this workflow is to keep a human genuinely understanding the system, even when that makes the build slower on purpose.

---

## Why speed-without-understanding is a trap (the evidence)

The measured reality of AI coding runs *opposite* to how it feels:

- **You feel faster; you are often slower.** In a 2025 randomised trial, experienced developers were **19% slower** with AI tools - yet still believed AI had made them **20% faster** ([METR, 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).
- **You feel secure; you are often not.** Developers with an AI assistant wrote **less secure code** while being **more likely to believe it was secure** - but those who stayed *skeptical* produced safer code ([Perry et al., Stanford, CCS 2023](https://arxiv.org/abs/2211.03622)). And **45%** of AI-generated code introduced a security flaw, with newer/larger models **no safer** ([Veracode, 2025](https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/)).
- **The codebase rots quietly.** Copy-pasted code is rising and refactoring is falling as AI favours *adding* code over reworking it ([GitClear, 2025](https://www.gitclear.com/ai_assistant_code_quality_2025_research)).

The common thread is a **perception gap**: AI inflates confidence faster than competence. This workflow is built to close that gap on purpose.

### Comprehension debt

**Comprehension debt** - a term used by Jason Gorman (2025) and Addy Osmani (2026) - is the gap between what your system *does* and what any human actually *understands*: the comprehension analogue of technical debt. Agent-generated code accrues it fast and silently - each piece looks clean, so nothing trips your correction reflex. Unpaid, it destroys the [bus factor](../GLOSSARY.md#review-culture--process-terms) (nobody can safely change the code), makes review theatre (you cannot verify what you do not understand), and - for [PHI](../GLOSSARY.md#health-data-terms) or production systems - turns a bug into a breach you never saw coming. **Comprehension is not a nice-to-have; it is the safety property.**

---

## The teach-first loop

A disciplined author-side workflow. Each stage exists to defeat a specific, documented failure mode.

| Stage | What you do | The failure it defeats |
|---|---|---|
| **1. Spec** | Write *what*, *why*, and acceptance criteria **before** prompting. | Vague prompts → the model guesses → drift. |
| **2. Teach-back** | Have the AI **explain its plan and write no code yet**; then *you* restate the plan in your own words. | False confidence - you cannot restate what you do not grasp. |
| **3. Build small** | One logical unit at a time; fresh/compact context; commit each as a checkpoint. | Context rot (below). |
| **4. Trace** | Map each plan step to the lines that implement it; require a short **deviation report**. | Plan ≠ proof - code can diverge from the explanation. |
| **5. Verify** | Run it. Test with edge cases **you** invented, and an independent [oracle](../GLOSSARY.md#automation-the-tools-that-review-code-for-you). | Automation bias - AI-written tests bless AI-written bugs. |
| **6. Attack** | A [STRIDE-lite](../GLOSSARY.md#the-adversarial-redblue-team-terms) red pass, then the blue-team question: *would our logs catch it?* | Insecure-by-default output. |
| **7. Merge** | Human-accountable [PR contract](02-reviewing-ai-code.md#the-ai-pr-contract-what-the-author-owes-the-reviewer); squash. | Diffused responsibility. |

Stages 1–2 are **[Layer 0](../PROTOCOL.md#layer-0---plan--scope-small)**: the cheapest place to catch a bad approach is *before* generation. Stages 3–5 are **[Layer 2](../PROTOCOL.md#layer-2---author-self-review)**. Stage 6 is **[Layer 5](../PROTOCOL.md#layer-5---adversarial--phi-pass-sensitive-code-only)**. The loop does not replace the protocol - it feeds it.

> **"Teach-back"** is borrowed from patient education (a clinician has the patient restate instructions to confirm understanding). The analogy is deliberate: in both, *restating in your own words* is the test of real comprehension. The underlying idea is old - [rubber-duck debugging](../GLOSSARY.md#ai-coding-terms) and the Feynman technique - applied to an AI that can actually talk back.

---

## Overcoming the three caveats

An honest workflow names its own weak points and engineers around them.

### 1. Plan ≠ proof (the code can diverge from the tutorial)
A convincing explanation describes *intent*, not what was actually written.
- **Require a deviation report.** Ask the agent: *"Where did you deviate from the plan, and what decisions did you make?"* This surfaces the judgment calls instead of making you hunt for them.
- **Trace the plan to the diff.** For each plan step, point to the lines that implement it. A step with no code - or code with no step - is where bugs hide.
- **Derive tests from the spec, not the code.** Acceptance criteria written in Stage 1 become tests that are *independent* of the implementation, so they can actually catch a divergence.

### 2. False confidence (a clear explanation feels like understanding)
This is the [automation bias](../GLOSSARY.md#ai-coding-terms) from the Stanford study, wearing a friendly face.
- **Active recall, not re-reading.** Before reading the code, *predict* what it does; after, *restate* it without looking. A gap you cannot fill is a gap in the code you do not understand.
- **Invent your own edge cases.** Do not let the AI both write the code and choose what to test. You pick the empty list, the negative number, the duplicate patient ID.
- **Get a disconfirming second opinion.** A fresh-context AI review (a model that did not write the code) is a cheap first pass - treated as *suggestion*, never sign-off ([Layer 2](../PROTOCOL.md#layer-2---author-self-review)).

### 3. Context rot (models degrade as input grows)
Model reliability drops as the context window fills ([Chroma, 2025](https://www.trychroma.com/research/context-rot)); context is a finite "attention budget" ([Anthropic, 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
- **Keep each task small** - one logical unit, well under the [~400-line](../PROTOCOL.md#layer-0---plan--scope-small) PR norm. Smaller tasks help the agent *and* the reviewer.
- **Externalise memory.** Keep the spec, plan, and a short decision log in files, so understanding lives in the repo - not in a chat window that will be compacted away.
- **Commit often as checkpoints**, and start a fresh session per unit rather than growing one giant conversation.

---

## Techniques worth adding

- **Independent oracles & differential testing.** The hard question is not "does it run?" but "is it *right*?" Check output against a hand-computed example, a reference implementation, or a known invariant - not against the AI's own say-so.
- **Property-based testing.** Assert properties ("the output is always sorted", "no patient ID ever appears in a log") and let the tool generate hundreds of inputs, catching edges humans miss.
- **Progressive autonomy.** Grant the agent capability in stages: read-only → propose a diff → apply with approval. Every output passes a **named human gate** before it takes effect ([human control points](02-reviewing-ai-code.md#human-control-points)).
- **Observability as the blue-team half.** For each risk you find, ensure a log or alert would catch it in production. An undetectable risk is a [detection gap](../GLOSSARY.md#the-adversarial-redblue-team-terms) - write it down.
- **Treat model output as untrusted input.** Generated code is [OWASP LLM05 "Improper Output Handling"](https://genai.owasp.org/llm-top-10/): validate it before it reaches a shell, an interpreter, or a database - exactly as you would a user's input.

---

## Two different red-team targets (don't conflate them)

- **(a) Red-teaming the AI *system* you build** - prompt injection, [excessive agency](../GLOSSARY.md#ai-coding-terms), data leakage. Use the [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/), [NIST's Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1), and Microsoft's [PyRIT](https://github.com/microsoft/PyRIT).
- **(b) Red-teaming the *code* the AI wrote** - classic application security on the diff, given the same-or-stronger [adversarial pass](03-adversarial-review.md) as human code.

(a) asks *"can the model be made to misbehave?"*; (b) asks *"is what it produced safe to run?"* Different threat models; a complete pipeline covers both.

---

## There is no perfect pipeline (and that's the point)

The goal is **not** zero risk - the evidence says that is not on offer, and the protocol's [golden rule](../PROTOCOL.md) is explicitly *"approve when it improves code health, not when it is perfect."* The goal is **defense in depth**: layered checks that make AI-assisted coding safe *enough* to rely on, with a human who **understands the change and is accountable for it**. A computer can never be held accountable; that is why comprehension stays a human job.

---

## Solo note

Solo, you *are* every stage of this loop, so the discipline matters more, not less. The teach-back step is your substitute for a colleague asking "wait, why does this work?" - ask it of yourself, out loud, the next morning. Externalised memory (spec + decision log) is also a gift to future-you, who will not remember why the agent made a given choice. See [Solo vs team](01-solo-vs-team.md).

---

## References (verified)
- Measuring the Impact of Early-2025 AI on Experienced Developer Productivity - METR, Jul 2025 - https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- Do Users Write More Insecure Code with AI Assistants? - Perry et al., Stanford (arXiv 2022 / ACM CCS 2023) - https://arxiv.org/abs/2211.03622
- 2025 GenAI Code Security Report - Veracode, 2025 - https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/
- AI Copilot Code Quality (2025) - GitClear - https://www.gitclear.com/ai_assistant_code_quality_2025_research
- Your Brain on ChatGPT: Accumulation of Cognitive Debt… - Kosmyna et al., MIT Media Lab, Jun 2025 (preprint, not peer-reviewed) - https://arxiv.org/abs/2506.08872
- Faster but Not Wiser: Copilot decouples programming performance from code comprehension - Qiao et al., 2025 - https://arxiv.org/abs/2511.02922
- The 70% Problem - Addy Osmani, Dec 2024 - https://addyo.substack.com/p/the-70-problem-hard-truths-about
- Beyond the 70% - Addy Osmani, Mar 2025 - https://addyo.substack.com/p/beyond-the-70-maximizing-the-human
- Claude Code best practices (explore → plan → code → commit) - Anthropic - https://code.claude.com/docs/en/best-practices
- Building Effective Agents - Anthropic, Dec 2024 - https://www.anthropic.com/engineering/building-effective-agents
- Effective context engineering for AI agents - Anthropic, Sep 2025 - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Context Rot - Chroma (Hong, Troynikov, Huber), Jul 2025 - https://www.trychroma.com/research/context-rot
- My LLM codegen workflow - Harper Reed, Feb 2025 - https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/
- How I use LLMs to help me write code - Simon Willison, Mar 2025 - https://simonwillison.net/2025/Mar/11/using-llms-for-code/
- spec-kit (spec-driven development) - GitHub - https://github.com/github/spec-kit
- OWASP Top 10 for LLM Applications (2025) - https://genai.owasp.org/llm-top-10/
- GenAI Red Teaming Guide - OWASP, Jan 2025 - https://genai.owasp.org/resource/genai-red-teaming-guide/
- AI Risk Management Framework + Generative AI Profile (AI 600-1) - NIST, 2023/2024 - https://doi.org/10.6028/NIST.AI.600-1
- Microsoft AI Red Team & PyRIT - https://learn.microsoft.com/en-us/security/ai-red-team/ · https://github.com/microsoft/PyRIT

---

*Part of the [Understand First guide](../README.md). Back to the [Protocol](../PROTOCOL.md) · [Reviewing AI code](02-reviewing-ai-code.md) · [Adversarial review](03-adversarial-review.md).*

# The Code Review Protocol

Six layers between an idea and a merged change. Machines handle what machines can decide; people spend their attention on what only people can judge. It works for one person or a team, and for code written by hand or by AI.

New words are in the [Glossary](GLOSSARY.md). The evidence behind each claim is in [Evidence and references](docs/04-references.md).

## The golden rule

**Approve a change when it clearly improves the [health of the code](GLOSSARY.md#review-culture--process-terms), even if it is not perfect.** This is [Google's review standard](https://google.github.io/eng-practices/review/reviewer/standard.html). It has one condition for AI-assisted work: **a person must be able to explain the change.** You are accountable for what you merge. A tool cannot be.

## At a glance

| Layer | Name | Who or what | Applies to |
|---|---|---|---|
| **0** | [Plan and scope small](#layer-0---plan--scope-small) | Author | Every change |
| **1** | [Automate the obvious](#layer-1---automate-the-obvious) | Pre-commit hooks | Every commit |
| **2** | [Author self-review](#layer-2---author-self-review) | Author | Every change |
| **3** | [CI safety net](#layer-3---ci-safety-net) | A server | Every pull request |
| **4** | [Human review](#layer-4---human-review) | Peer, or you the next day | Every pull request |
| **5** | [Adversarial and PHI pass](#layer-5---adversarial--phi-pass-sensitive-code-only) | Someone playing attacker | Sensitive changes |

Match the depth to the [blast radius](GLOSSARY.md#review-culture--process-terms), meaning how much breaks if the change is wrong. A typo in a README needs a glance. A change to the function that computes your main result needs all of it.

---

## Layer 0 - Plan & scope small

**The cheapest bug to fix is the one you catch before the code exists.**

- **Write a few lines first:** what you are building, why, what is out of scope, and **how you will know the answer is right**. For research code, that last line matters most: a hand-worked example, a published value, or a physical limit.
- **Review the plan before the code.** If an [agent](GLOSSARY.md#ai-coding-terms) is doing the work, ask it to propose a plan and write no code yet. Read the plan, then say it back in your own words. Fix it here, where a fix costs one sentence.
- **Keep changes small: one logical change per pull request.** Reviewers find fewer defects per line as a change grows, and a study at Cisco led to the common advice of [at most 200 to 400 changed lines](https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/). For comparison, the median change at Google was [24 lines](https://doi.org/10.1145/3183519.3183525). Treat 400 as a ceiling, not a goal.

**Solo:** the same. Put the plan in the pull request description or an issue. It is a note to yourself in six months.

---

## Layer 1 - Automate the obvious

**Never spend human attention on what a tool can decide.**

A [pre-commit hook](GLOSSARY.md#automation-the-tools-that-review-code-for-you) runs quick checks every time you commit, and stops the commit if one fails:

- **Formatter and linter:** consistent style, and likely mistakes flagged.
- **Secret scanner:** passwords and keys blocked before they enter history.
- **Large-file and notebook checks:** data and notebook outputs kept out of Git.

Set it up once with [`templates/.pre-commit-config.yaml`](templates/.pre-commit-config.yaml).

A line in an agent's instructions file is a request that it will usually follow. A hook is a rule that always runs. Put anything that must never be skipped in a hook or in CI.

**Solo:** this is your first reviewer, and it never gets tired.

---

## Layer 2 - Author self-review

**You are the first reviewer of your own change, whoever or whatever typed it.**

1. **Read your own [diff](GLOSSARY.md#the-basics-git-branches-and-pull-requests)** in the pull request view, as if a stranger wrote it.
2. **Take the explain-it test.** Without looking at the code or asking the AI:
   - What does this change do, and why this way?
   - What would make it give a wrong answer?
   - How do I know that it does not?

   If you get stuck, you have found the part to study before you open the pull request, not after.
3. **Show that it is right.** Run it, and compare the result with something the AI did not produce. See [Research code](docs/05-research-code.md).
4. **Fill in the [pull request template](templates/pull_request_template.md):** what, why, how to test, proof that it runs, what AI wrote, and where you are least sure.

A second AI session that has not seen the first conversation can critique the diff. Treat its comments as leads to check, never as approval.

**Solo:** wait a night before you review. Distance is the closest thing you have to a second person.

---

## Layer 3 - CI safety net

**The same checks again, on a clean machine, where nobody can skip them.**

[Continuous integration](GLOSSARY.md#automation-the-tools-that-review-code-for-you) (CI) runs your hooks, your tests, and your security scans on every pull request, and shows a green or red mark. Start from [`templates/github-actions-ci.yml`](templates/github-actions-ci.yml), then turn on [branch protection](GLOSSARY.md#review-culture--process-terms) so that `main` accepts only pull requests that pass.

**Green means the checks you wrote passed. It does not mean the code is correct.** When an agent makes CI green, look at how: a weakened test or a deleted assertion also turns it green.

**Solo:** protect `main` anyway. It makes you look at your own diff before it lands.

---

## Layer 4 - Human review

**A person judges what tools cannot: is this the right change, and is it right?**

Review in this order, and do not start on small things until the big ones are settled:

1. **Correctness and design.** Does it solve the real problem? Is the method appropriate? Does it fit the rest of the code?
2. **Tests.** Do they cover edge cases? Do the expected values come from somewhere independent?
3. **Readability.** Will a new lab member understand it in six months?
4. **Style.** Already handled by Layer 1. Leave it alone.

Working norms:

- **Respond within one business day.** Waiting, not reviewing, is what slows a team down.
- **Use [Conventional Comments](https://conventionalcomments.org/):** `issue (blocking):`, `suggestion (non-blocking):`, `question:`, `praise:`. The author can see at once what must change.
- **Ask the author to explain.** "Walk me through this part" is a fair review question for any change, and the most useful one for AI-written code.
- **Read by logical unit, not line by line,** when a change is large or generated.

After approval, **squash merge** so that one change is one entry in history and one step to undo. Say in the pull request how to roll it back if that is not obvious.

**Solo:** review the next morning with the [checklist](templates/review-checklist.md). For risky changes, ask a colleague for 30 minutes. See [Solo and team](docs/01-solo-vs-team.md).

---

## Layer 5 - Adversarial & PHI pass (sensitive code only)

**Stop asking "does it work?" and ask "how would I abuse this?"**

Required when a change touches **[PHI](GLOSSARY.md#health-data-terms) or other sensitive data, logins, permissions, de-identification, a secure computing environment, or the inputs and outputs of a machine-learning model.**

1. **Assign an attacker.** One person, other than the author, whose only job is to break it. Rotate the role.
2. **Ask the six [STRIDE-lite](docs/03-adversarial-review.md#stride-lite-the-six-questions) questions:** spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege.
3. **Check the data path:** no secrets, no PHI in code, logs, errors, URLs, or test data. [Synthetic data](GLOSSARY.md#health-data-terms) only. Least-privilege access. Encryption at rest and in transit.
4. **Assume generated code is insecure until shown otherwise.** Confirm that every new package exists, is the one you meant, and is pinned.
5. **Ask the defender's question:** if this happened, would our logs or alerts show it? If not, record a [detection gap](GLOSSARY.md#the-adversarial-redblue-team-terms).

**Solo:** set a timer for 15 minutes, play the attacker out loud on your own diff, then play the defender. For anything involving real patient data, also involve your institution's security or privacy office. That is not a step to do alone.

---

## Before you use an AI tool on a project

An agent or review bot sends what it reads to a service. Settle these first:

- **Is this tool approved for this kind of data?** Your institution decides, not the vendor's web page. If the code or its surroundings could contain PHI, you need written approval, and for a vendor that handles PHI a [business associate agreement](GLOSSARY.md#health-data-terms).
- **Does the data agreement allow it?** NIH, for example, [does not allow controlled-access genomic data to be shared with public generative AI tools](https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-081.html).
- **What can the agent reach?** Give it the project folder, not your home directory, your keys, or the data itself. See [Keep the agent in a box](docs/07-developing-with-ai.md#keep-the-agent-in-a-box).
- **Will you have to disclose it?** Many journals ask. See [Disclosure](docs/05-research-code.md#record-and-disclose).

---

## Adopting it, one step at a time

Do not switch everything on at once. Each step is useful by itself.

| Step | Add | Effort |
|---|---|---|
| 1 | Pull requests for every change, with the explain-it test | None |
| 2 | Pre-commit hooks | 15 minutes, once |
| 3 | CI and branch protection | 30 minutes, once |
| 4 | The review checklist and Conventional Comments | A habit |
| 5 | The attacker pass on sensitive changes | 15 minutes per change |

---

**Next:** the [tutorial](tutorial/), or go straight to [Working with AI agents](docs/07-developing-with-ai.md). Back to the [README](README.md).

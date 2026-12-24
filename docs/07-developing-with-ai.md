# Working with AI Agents, So That You Still Understand the Result

How to build with a coding agent so that the result is correct, reviewable, and still understood by a person. It applies to any agent, whichever vendor makes it. New words are in the [Glossary](../GLOSSARY.md#ai-coding-terms).

**The principle: aim for understanding first, and speed second.** Our position is that much of the time an agent saves should be spent on understanding and checking. A pipeline built in an afternoon that nobody can explain is not finished. It is a loan.

## Why understanding is the bottleneck

**[Comprehension debt](https://addyosmani.com/blog/comprehension-debt/)** is the gap between what your code does and what any person understands about it. The evidence is young, and much of it comes from novices and small studies, but it points one way:

- **You can finish without learning.** People who learned a new library with an AI assistant scored about 4 points lower on a 27-point quiz, with no significant time saved. Those who used the AI to ask conceptual questions did better than those who handed it the work ([Shen and Tamkin 2026](https://doi.org/10.48550/arXiv.2601.20245)).
- **Speed and understanding come apart.** With Copilot, 15 graduate students worked twice as fast and passed more tests, but did not understand the codebase any better ([Qiao et al. 2025](https://doi.org/10.48550/arXiv.2511.02922)).
- **Having to explain helps.** Of novices who had to explain AI code before using it, 62% could later repair their program. With unrestricted AI, 23% could ([Sankaranarayanan 2026](https://doi.org/10.48550/arXiv.2602.20206)).

**Does AI make you faster?** That depends, and it is changing. A 2025 trial found experienced developers 19% slower while they believed they were faster. [The 2026 follow-up](https://metr.org/blog/2026-02-24-uplift-update/) leaned toward a speedup, but its authors call the data unreliable. Measure your own work, and count the time you spend checking and fixing.

---

## The loop

| Step | You do | It prevents |
|---|---|---|
| **1. Specify** | Write the goal, the limits, what is out of scope, and how you will know that it is right. | Solving the wrong problem well |
| **2. Teach back** | Have the agent propose a plan and write no code. Read it, then restate it in your own words. | False confidence |
| **3. Build small** | One logical unit at a time. Commit each one. | Drift, and changes too large to review |
| **4. Trace** | Ask: "Where did you depart from the plan, and what did you decide on your own?" Match the plan to the diff. | Surprises hidden in clean code |
| **5. Verify** | Run it, and compare with an [independent check](05-research-code.md#six-independent-checks). | Silent errors |
| **6. Attack** | For sensitive code, do the [15-minute pass](03-adversarial-review.md#the-15-minute-pass). | Insecure defaults |
| **7. Explain, then merge** | Take the [explain-it test](../PROTOCOL.md#layer-2---author-self-review). | Merging what nobody understands |

Steps 1 and 2 are Layer 0 of the protocol, steps 3 to 5 and 7 are Layer 2, and step 6 is Layer 5. For a throwaway script, use steps 1, 3, and 5. For the code behind a paper, use all seven.

### Prompts to copy

**Plan:**
```
Goal: <what and why>. Constraints: <data, methods, packages>. Out of scope: <...>.
Done when: <a check that can pass or fail>.
Do not write code yet. Ask me what is unclear, then propose a short plan.
List every scientific assumption and default value that you intend to use.
```

**Build:**
```
Implement step 1 only. Run the tests and show me the command and its output.
Do not change existing tests or expected values. If one looks wrong, stop and tell me.
```

**Trace:**
```
Where did you depart from the plan? What did you decide without asking me?
Which part are you least sure about, and how could I check it?
```

**Fresh eyes** (in a new session):
```
Review this diff against <plan file>. Report only problems that affect correctness,
security, or the scientific result, each with the evidence. Skip style.
```

---

## Habits that make agents work better

**Give it a check that it can run.** This is the center of [Anthropic's](https://code.claude.com/docs/en/best-practices) advice, and [OpenAI's](https://learn.chatgpt.com/guides/best-practices) guide agrees: say what "done" means, and let the agent run the tests itself. Ask for evidence, meaning the command and its output, not "all tests pass".

**Guard the tests.** An agent under pressure to pass a test can change the test. Commit the tests first, and look at the test files first in the diff.

**Keep the instructions file short.** `AGENTS.md` or `CLAUDE.md` is read in every session. Include only what the agent cannot work out from the code: the exact test command, project decisions, and known traps. In one evaluation, [instruction files written by a model slightly lowered success and raised cost by about 20%, while files written by developers helped slightly](https://doi.org/10.48550/arXiv.2602.11988). Start from [our template](../templates/AGENTS.md.example).

**Keep sessions short.** Model performance [drops as the input grows](https://www.trychroma.com/research/context-rot). Use one session per task, and keep the plan and decisions in files so that a new session can pick them up. If you have corrected the same mistake twice, start again from a clean commit with a better prompt.

**Prefer simple setups.** One agent that writes and one that reviews is often enough. In a physics-code translation, that loop [finished a comparable number of files at about a third of the cost per file](https://doi.org/10.48550/arXiv.2610.09995) of a larger multi-agent workflow.

**Learn while you work.** Ask "why this and not that?" before you ask for the next feature. For something new to you, write the first version yourself and let the agent review it.

---

## Keep the agent in a box

An agent runs commands with your permissions, and it reads text that strangers wrote. Hidden instructions in a web page, an issue, or a package can try to steer it. This is called [prompt injection](../GLOSSARY.md#ai-coding-terms), and it is [first on the 2026 OWASP list](https://genai.owasp.org/llm2026/llm012026-prompt-injection/). Prompts alone do not stop it, so limit what a hijacked or mistaken agent could do:

- **Files:** open the agent in the project folder, not in your home directory. Use its sandbox, or a container.
- **Data:** keep sensitive data where the agent cannot read it. Give it a schema and synthetic rows.
- **Keys:** no passwords in the project or the environment. Use tokens with narrow rights that expire.
- **Actions:** require your approval for installing packages, deleting, pushing, and submitting jobs. On a shared cluster, the agent acts as *you*, with your allocation, so check the site's policy first.
- **Rules that matter:** enforce them with settings, hooks, and branch protection. An instruction is only a request.
- **Undo:** commit before each task.

Loosen the limits one at a time, as you gain trust: read only, then propose, then edit with approval, then run on its own inside the box. The [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/top-10-for-agentic-applications-2026/) covers the wider risks.

---

## Solo note

When you work alone, you play every part in this loop. The teach-back and the explain-it test stand in for a colleague who asks "wait, why does this work?" Keep a short `docs/decisions.md`, with one line per decision and the reason for it. In six months you will be the new person on the project.

---

Back to the [Protocol](../PROTOCOL.md) · Next: [Research code](05-research-code.md) · Practice: [Level 3](../tutorial/level-3-expert-and-ai.md)

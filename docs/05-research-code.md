# Checking Results in Research Code

Research code can run without errors and still give a wrong result, and a wrong result often looks like a correct one. This page is about catching that. New words are in the [Glossary](../GLOSSARY.md).

## Silent errors

A crash tells you, and the agent, that something is wrong. A silent error gives no such sign: the code runs and returns a believable number.

- On 296 biomedical R tasks, agents that could run their own code removed almost all crashes. Yet about a quarter of the runs that finished cleanly were still wrong ([Piao et al. 2026](https://doi.org/10.48550/arXiv.2612.02482)). The authors found that these errors come to light mainly when there is an **independent check**: a stated formula, a unit check, or a reference value.
- In a small case study in astrophysics, an agent returned physically impossible values and flagged none of them ([Rawat and Flek 2026](https://doi.org/10.48550/arXiv.2604.25345)).
- When national-laboratory researchers translated physics code from Fortran to C++ with agents, every run passed the benchmarks, although the runs handled numerical precision in different ways. The tests had missed the difference ([Dhruv et al. 2026](https://doi.org/10.48550/arXiv.2610.09995)).

## Six independent checks

An [oracle](../GLOSSARY.md#automation-the-tools-that-review-code-for-you) is a source of truth that does not come from the code under test. Use at least one for anything that ends up in a paper. The first three take minutes.

| Check | Ask | Example |
|---|---|---|
| **Hand-worked case** | Can I do a tiny version on paper? | A population that grows from 100 to 800 has doubled three times |
| **Units and limits** | Do the units work out? What happens at zero, or at very large values? | A probability above 1 is a bug |
| **Known answer** | Is there a published value or a textbook case? | Reproduce Table 2 before you extend it |
| **Property** | What must always be true? | Reordering the rows does not change the mean |
| **Second method** | Does another tool agree? | Compare with R, or with the old script |
| **Fake data** | If I plant a known effect, do I get it back? | Simulate a slope of 2, then fit it |

**Write the expected value before the code exists, and write it yourself.** If the agent writes both the code and the expected value, the test only confirms that the code does what it does.

**Then check that the test can fail.** Break the code on purpose, for example by changing a plus to a minus. If the test still passes, the test is not useful.

Practice this in the [silent-error exercise](../exercises/level-3-silent-error/TASK.md). It takes 10 minutes.

## Mistakes to look for in scientific code

- **Data leakage:** the same patient in both training and test sets, or scaling before splitting.
- **Wrong variant:** natural log or log base 10, sample or population standard deviation, degrees or radians.
- **Silent losses:** rows dropped by a join, missing values turned into zero.
- **Index and time errors:** off by one, time zones, dates read as month first.
- **Precision:** a float compared with `==`, or an unplanned change from 64-bit to 32-bit.
- **Hidden choices:** a default threshold, solver, or random seed that nobody picked. Ask the agent to list every default it relied on.

## Record and disclose

**To make the result reproducible:**

- Commit the plan, the code, the tests, and the exact environment (a [lockfile](../GLOSSARY.md#project-setup--structure) or container).
- Fix and record random seeds.
- Write decisions down in the repository ("we chose a 0.3 threshold because..."), because chat history gets lost.
- Never hand-edit a result. A script should be able to regenerate every figure.
- Archive the version behind a paper, for example with [Zenodo](https://zenodo.org), and cite it. The [FAIR principles for research software](https://doi.org/10.1038/s41597-022-01710-x) explain why.

**To disclose AI use:** the Journal of Open Source Software, for example, [requires a statement](https://joss.readthedocs.io/en/latest/policies.html) of which AI tools were used, for what, and confirmation that people reviewed and validated the output and made the main design decisions. Keep notes as you go. A sentence that you can adapt:

> *We used [tool, version] to draft [parts]. The authors designed the method, reviewed all generated code, and validated it against [independent check].*

Only write it if it is true.

## Rules written by researchers

- [Twelve quick tips for AI-assisted coding in science](https://doi.org/10.1371/journal.pcbi.1014428) (Bridgeford et al. 2026)
- [Ten simple rules for effective use of generative AI for code development in environmental science](https://doi.org/10.1371/journal.pcbi.1014627) (King et al. 2026)
- [Scientific Agentic Engineering](https://vweeks.github.io/scientific-agentic-engineering/framework/patterns/) (Weeks 2026), a catalog of patterns for scientific software teams
- [The Turing Way: code review for research](https://book.the-turing-way.org/reproducible-research/reviewing)

The first two are based on the authors' experience rather than on experiments. They agree on the essentials: know your domain, plan first, test independently, and stay in charge.

---

Back to the [Protocol](../PROTOCOL.md) | Next: [Reviewing AI code](02-reviewing-ai-code.md)

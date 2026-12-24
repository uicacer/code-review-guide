# Glossary

Plain-language definitions of the technical terms in this guide. Use it to look things up while you read.

---

## The basics: Git, branches, and pull requests

**Git**: The standard program for version control. It records every change to a folder, so that you can see what changed, who changed it, and go back.

**Repository (repo)**: A project folder that Git tracks, with its full history.

**GitHub**: A website that hosts repositories so that people can share and review code. GitLab and Bitbucket are alternatives.

**Commit**: One saved snapshot of your changes, with a short message. Like a save point in a game.

**Branch**: A parallel copy where you can work without disturbing the main version, which is usually called `main`.

**Remote / origin**: The copy of the repository on a server. `origin` is the usual name for the main one.

**Clone, push, pull**: Copy a repository to your computer; send your commits to the remote; fetch the newest commits from it.

**Diff**: The exact lines that were added (`+`) and removed (`-`). Reviewing code is mostly reading a diff.

**Pull request (PR)**: A proposal to merge a branch into `main`. It shows the diff and is the place where review happens.

**Merge, squash merge**: To accept a pull request into `main`. A *squash* merge turns the whole pull request into one commit, which is easy to read and easy to undo.

**README**: The front page of a repository: what it is, how to run it, and how to test it.

**LICENSE**: The file that says how others may use the code. Without one, they usually have no permission to reuse it.

**`.gitignore`**: A list of files that Git should never track, such as data, passwords, and temporary files.

---

## Project setup & structure

**Dependency**: Code written by others that your project needs, such as a package you install.

**Lockfile**: A file that records the exact version of every dependency, so that others can recreate the same environment.

**Virtual environment**: A separate set of installed packages for one project, so that projects do not disturb each other.

**Container**: A package that holds a program together with everything it needs to run, so that it behaves the same on another machine. Examples: Docker, Apptainer.

---

## Automation: the tools that review code for you

**Formatter**: Rewrites code into one consistent style. Example: `ruff format`.

**Linter**: Reads code without running it, and flags likely mistakes. Spell-check for code. Example: `ruff check`.

**Type checker**: Checks that each piece of data is of the expected kind, for example a number and not text. Example: `mypy`.

**Test (unit test)**: A small piece of code that runs your code on a known input and checks the answer.

**Test coverage**: The share of your code that runs during the tests. It shows what is *not* tested. It does not show that the rest is right.

**Oracle (test oracle)**: The source of truth that tells you whether an answer is correct, such as a hand-worked case or a published value. It is only useful if it is independent of the code under test.

**Property-based testing**: Testing a rule that must always hold, such as "sorting does not change the length", on many generated inputs.

**Pre-commit hook**: A check that runs by itself just before a commit is saved, and stops the commit if it fails. [pre-commit](https://pre-commit.com/) is the common tool for managing hooks.

**CI (continuous integration)**: A service that runs your checks on a clean server at every push or pull request, and shows a green or red mark. GitHub Actions is one example.

---

## Security terms

**Secret**: A password, key, or token that must stay private. If one was ever pushed, treat it as stolen and replace it.

**Secret scanner**: A tool that finds secrets in code and history. Example: `gitleaks`.

**SAST (static application security testing)**: A tool that reads source code and looks for known security weaknesses. Examples: `bandit`, CodeQL.

**Injection**: An attack in which input is treated as a command. For example, text typed into a search box that changes a database query.

**Least privilege**: Give every person and program only the access that they need, and nothing more.

**IAM (identity and access management)**: The system that decides who and what can use which cloud resources.

**Encryption at rest / in transit**: Data is scrambled while it is stored / while it travels over a network. TLS is the usual protection in transit.

**Audit log**: A protected record of who did what, and when.

**Defense in depth**: Several independent layers of protection, so that one failure is not enough to cause harm. This protocol is an example.

---

## The adversarial (red/blue team) terms

**Adversarial review**: Reviewing while thinking like an attacker: not "does it work?" but "how could someone abuse it?" Also called putting on the *attacker hat*.

**Threat modeling**: Listing what could go wrong on purpose, before it happens, and deciding what to do about it.

**STRIDE**: Microsoft's six kinds of threat: spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege. **STRIDE-lite** is our short version, with one question for each.

**Red team / blue team**: The people who play the attacker / the people who defend and detect.

**Security champion**: One person on a team who keeps the security view alive in everyday work.

**Detection gap**: A problem that could happen without any log or alert showing it.

---

## Health-data terms

**PHI (protected health information)**: Health information that can be linked to a person, held by an organization that HIPAA covers.

**HIPAA**: The US law that sets the rules for protecting PHI.

**Business associate agreement (BAA)**: The contract that HIPAA requires before an outside company may handle PHI for a covered organization.

**De-identification**: Removing the details that could identify a person, by one of the methods that HIPAA defines.

**FHIR**: A standard format for exchanging health records. Pronounced "fire".

**MRN (medical record number)**: The number a hospital uses to identify a patient. It is PHI.

**Synthetic data**: Invented data that looks realistic but describes no real person. Use it in tests and demonstrations.

---

## Machine-learning & reproducibility terms

**Reproducibility**: Getting the same result again from the same data and code.

**Seed**: A starting number that makes a "random" process repeat exactly.

**Data leakage**: When information from the test data slips into training, so that a model looks better than it is.

**Data poisoning**: An attack that corrupts training data to change what a model learns.

**Membership inference**: An attack that questions a model to find out whether a certain person was in its training data.

**Drift**: When real-world data changes over time and a model slowly gets worse.

**Model card / datasheet**: A short standard description of a model / a dataset: what it is for, how it was made, and its limits.

---

## Review culture & process terms

**Code health**: How easy the code is to understand, change, and trust over time.

**Blast radius**: How much would break if a change turned out to be wrong. It decides how deep a review should be.

**Bus factor**: How many people would have to leave before nobody understands the project. One is a risk.

**Conventional Comments**: A way to label review comments (`issue:`, `suggestion:`, `question:`) so that their weight is clear. See https://conventionalcomments.org/

**Blocking / non-blocking**: Must be settled before merging / up to the author.

**Rubber-stamping**: Approving without really reviewing.

**Branch protection**: GitHub settings that stop changes from reaching `main` unless they meet your rules.

**CODEOWNERS**: A file that names who must be asked to review which files.

**Rollback**: Undoing a change after it was merged.

---

## AI-coding terms

**LLM (large language model)**: The kind of AI behind coding assistants. It produces likely text and code, which is not the same as correct text and code.

**Agent (coding agent)**: An AI that works in steps on its own: it reads files, edits code, and runs commands.

**Prompt**: The instruction that you give to an AI.

**Context / context window**: Everything the AI can see at one time, and the limit on how much that can be. **Context rot** is the drop in quality as it fills up.

**Instructions file (`AGENTS.md`, `CLAUDE.md`)**: A file with standing instructions that an agent reads at the start of each session.

**Hallucination**: A confident, invented answer, such as a function or package that does not exist. Attackers can register invented package names and fill them with malware, which is called **slopsquatting**.

**Silent error**: Code that runs without complaint and gives a wrong result.

**Automation bias**: The tendency to trust a machine's answer more than we should.

**Comprehension debt**: The gap between what the code does and what any person understands about it.

**Teach-back**: Restating a plan or a piece of code in your own words, to test whether you understand it. Borrowed from medicine, where patients repeat instructions back.

**Explain-it test**: This guide's three questions before a merge. What does the change do, and why this way? What would make it wrong? How do I know that it is not?

**Vibe coding**: Accepting AI-written code without reading or understanding it. Acceptable for a throwaway experiment, but not for a research result.

**Prompt injection**: Hidden or hostile text, for example in a web page or an issue, that tries to make an AI follow someone else's instructions.

**Excessive agency**: Giving an AI more access or freedom than the task needs.

**Sandbox**: A closed-off space where a program can run without reaching the rest of your computer.

---

Back to the [README](README.md) | [Protocol](PROTOCOL.md)

# Adversarial Review for Small Teams

This is [Layer 5](../PROTOCOL.md#layer-5-adversarial--phi-pass-sensitive-code-only): a short security pass for changes that touch sensitive data or access. New words are in the [Glossary](../GLOSSARY.md).

A small research group does not need a red team. One person who spends 15 minutes looking for ways to abuse the change is enough for most cases.

## Terms

- **[Red team](../GLOSSARY.md#the-adversarial-redblue-team-terms):** plays the attacker and looks for the hole.
- **[Blue team](../GLOSSARY.md#the-adversarial-redblue-team-terms):** plays the defender and asks whether anyone would notice.
- **[Threat modeling](../GLOSSARY.md#the-adversarial-redblue-team-terms):** listing what could go wrong on purpose, before it does.

Someone looking for ways to break the code notices different things than someone checking that it works.

## STRIDE-lite: the six questions

[STRIDE](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats) is Microsoft's list of six kinds of threat. Ask one question for each:

| | Threat | Ask | Example in a research pipeline |
|---|---|---|---|
| **S** | Spoofing | Could someone pretend to be another user or service? | A shared account runs every job |
| **T** | Tampering | Could someone change data they should not? | Raw data is writable by the analysis script |
| **R** | Repudiation | Would a log show who did it? | No record of who exported the cohort |
| **I** | Information disclosure | Could this leak sensitive data? | A patient's name in an error message |
| **D** | Denial of service | Could someone crash or overload it? | One malformed file stops the whole run |
| **E** | Elevation of privilege | Could someone gain more access than intended? | A role with permission to do everything |

STRIDE covers general software. For systems that contain a model, also ask whether training data could be poisoned, and whether someone could query the model to learn [who was in the training set](../GLOSSARY.md#machine-learning--reproducibility-terms). The [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) lists the risks for applications built on language models.

## The 15-minute pass

1. **Name the asset** (1 min). What would hurt most if it leaked, changed, or disappeared?
2. **Attack** (8 min). Go through the six questions on the diff, out loud.
3. **Check the data path** (3 min). Secrets, logs, error messages, URLs, test files, notebook outputs.
4. **Defend** (3 min). For each hole: how do we fix it, and would our logs show it? If they would not, record a [detection gap](../GLOSSARY.md#the-adversarial-redblue-team-terms).

Write findings as [Conventional Comments](https://conventionalcomments.org/), and mark the blocking ones.

**On a team,** the attacker is not the author, and the role rotates. **Alone,** set a timer and speak out loud: attacker first, then defender.

## When the data is about patients

- **No real PHI in Git, ever:** not in code, tests, notebooks, or screenshots. Deleting the file later does not remove it from history.
- **If it happens, call your privacy or security office at once.** Under HIPAA, an impermissible disclosure is [presumed to be a breach](https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html) unless a formal risk assessment shows a low probability that the data was compromised. That assessment is not yours to make alone.
- **Least privilege.** The ingestion job writes to one table. It does not need the whole account.
- **Encrypt** at rest and in transit, and keep [audit logs](../GLOSSARY.md#security-terms) that somebody reads.
- **Test with [synthetic data](../GLOSSARY.md#health-data-terms).** De-identified data still needs approval to use and share.
- [NIST SP 800-66](https://csrc.nist.gov/pubs/sp/800/66/r2/final) explains how to put the HIPAA Security Rule into practice.

## Code written by AI, and systems built on AI

These are two separate things to review:

- **Code that AI wrote.** Review it at least as carefully as code written by hand. In a controlled study, people with an AI assistant [wrote less secure code and were more likely to believe that it was secure](https://doi.org/10.1145/3576915.3623157). That study used an early model, but [a vendor benchmark still found vulnerabilities in about 38% of coding tasks](https://www.veracode.com/blog/fall-2026-genai-code-security/) in October 2026.
- **A system that contains AI,** including your own coding agent. Here the attack can be plain text: a web page, an issue, or a file with hidden instructions for the agent. See [Limit what the agent can reach](07-developing-with-ai.md#limit-what-the-agent-can-reach).

---

Back to the [Protocol](../PROTOCOL.md) | Practice: [patient-data exercise](../exercises/level-3-ai-phi/TASK.md) | [Checklist](../templates/review-checklist.md)

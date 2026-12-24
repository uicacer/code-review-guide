# Review Checklist

Go from top to bottom. Settle the big things before the small ones. This page follows the [protocol](../PROTOCOL.md). New words are in the [Glossary](../GLOSSARY.md).

## Every change (Layer 4)

**Correctness and design**
- [ ] It solves the stated problem, and does nothing unrelated.
- [ ] The method is right: formula, units, assumptions, statistical test.
- [ ] I tried to break it: empty, zero, negative, missing, duplicated, very large.
- [ ] It fits the existing code and does not repeat it.

**Tests and proof**
- [ ] The tests cover the edge cases as well as the easy ones.
- [ ] Expected values come from an independent source. They were not copied from the code's output.
- [ ] No test was weakened or deleted to make CI pass.
- [ ] There is evidence that it ran: the command and its output.

**Understanding**
- [ ] The author can explain what it does, what could make it wrong, and how we know that it is not.
- [ ] A new lab member could follow it in six months.
- [ ] Non-obvious choices and constants have a reason or a source.

**AI-written parts**
- [ ] Every new package and function exists, is the one intended, and is pinned.
- [ ] The author said what the AI wrote and what they are least sure about.
- [ ] The defaults that the AI chose were listed and accepted.

**Size**
- [ ] Under about 400 changed lines. If not, ask for a split.

## Sensitive changes (Layer 5)

For PHI or other sensitive data, logins, permissions, de-identification, secure environments, and the inputs and outputs of models.

**STRIDE-lite, with the attacker hat on**
- [ ] **S**poofing: could someone pretend to be another user or service?
- [ ] **T**ampering: could someone change data they should not?
- [ ] **R**epudiation: would a log show who did what?
- [ ] **I**nformation disclosure: could sensitive data leak through logs, errors, URLs, or test files?
- [ ] **D**enial of service: could one bad input or a flood of requests bring it down?
- [ ] **E**levation of privilege: could someone gain more access than intended?

**Data and access**
- [ ] No secrets in the code or its history.
- [ ] Test data is synthetic. No real records.
- [ ] Permissions are the minimum needed, with no wildcards.
- [ ] Data is encrypted at rest and in transit (TLS 1.2 or newer), and audit logs are on.
- [ ] All outside input is checked before use, including text from a model.

**AI tools and agents**
- [ ] The tools used are approved for this kind of data.
- [ ] The agent could not read the sensitive data or any credentials.

**Defender**
- [ ] For each risk: would our logs or alerts show it? If not, a detection gap is recorded.

## If it trains or runs a model

- [ ] Training and test data are split by patient or subject, before any scaling or selection.
- [ ] Seeds, environment, data version, and model version are recorded.
- [ ] A [model card](https://arxiv.org/abs/1810.03993) and a [datasheet](https://arxiv.org/abs/1803.09010) exist, or are updated.
- [ ] Someone will notice if performance drifts after release.

## Solo quick pass

- [ ] Hooks and CI are green.
- [ ] I read my own diff after a break, from top to bottom of this list.
- [ ] I passed the explain-it test without looking at the code.
- [ ] I checked at least one result by hand.
- [ ] For sensitive changes: 15 minutes as the attacker, out loud, and the privacy or security office is involved.

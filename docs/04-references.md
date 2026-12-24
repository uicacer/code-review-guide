# Evidence and References

What the guide rests on, how strong each piece is, and where to read more. Last checked in December 2026. This field moves fast, so check again before you quote a number in a talk.

**How to read the "Kind" column:** a *controlled study* compares conditions, a *benchmark* tests models and not people, a *dataset study* looks at existing projects, and a *preprint* has not been marked as peer reviewed in the version we read.

---

## Research findings used in this guide

### AI and scientific code

| Source | What it found | Kind and limits |
|---|---|---|
| [Piao et al. 2026](https://doi.org/10.48550/arXiv.2612.02482), RBioBench | 296 biomedical R tasks. Running their own code let agents remove nearly all crashes (2.0% of clinical attempts or fewer), but silent errors stayed at 13 to 25%. | Benchmark, preprint. Some silent errors may come from conventions the task left unstated. |
| [O'Brien et al. 2026](https://doi.org/10.48550/arXiv.2609.22049) | 506 accounts of how researchers checked AI code: ran it 52.8%, read it 19.4%, compared with a benchmark 7.5%, tests 2.8%, colleague 2.0%. | Survey, preprint. Self-reported, one remembered task each, mostly US universities. |
| [O'Brien et al. 2025](https://doi.org/10.48550/arXiv.2512.19644) | 868 scientists who program. The best single predictor of *feeling* productive was how many generated lines they accepted at once. | Survey, preprint. Convenience sample. It did not measure code quality. |
| [Rawat and Flek 2026](https://doi.org/10.48550/arXiv.2604.25345) | An astrophysics agent produced implausible results on inference tasks without flagging them. | Case study, preprint. One framework, very few trials. |
| [Dhruv et al. 2026](https://doi.org/10.48550/arXiv.2610.09995) | Fortran to C++ translation. An author-reviewer loop cost about a third as much per file as a multi-agent workflow. The benchmarks missed differences in precision handling. | Case study, preprint. One codebase, 14 runs. |

### Understanding

| Source | What it found | Kind and limits |
|---|---|---|
| [Sankaranarayanan 2026](https://doi.org/10.48550/arXiv.2602.20206) | 78 novices. After building an app, they repaired it without AI: 69% succeeded after coding by hand, 23% after unrestricted AI, 62% after AI with a required explanation. | Controlled study, preprint. Novices, one session. It cannot fully separate explaining from being slowed down. |
| [Shen and Tamkin 2026](https://doi.org/10.48550/arXiv.2601.20245) | 52 people learning a library. The AI group scored 4.15 points lower on a 27-point quiz, with no significant difference in time. | Randomized study, preprint, by Anthropic-affiliated authors. One hour, chat tool only. |
| [Qiao et al. 2025](https://doi.org/10.48550/arXiv.2511.02922) | 15 graduate students. Half the time and more tests passed with Copilot. No significant difference in comprehension. | Small study, preprint. Everyone did the no-AI task first. |

### Review and security

| Source | What it found | Kind and limits |
|---|---|---|
| [Kaufman et al. 2026](https://doi.org/10.48550/arXiv.2607.08885) | 86 programmers judged AI-written assertions: 73.9% of correct ones recognized, 49.0% of incorrect ones caught, equal confidence. | Controlled study, preprint. Short functions, older model. |
| [Khalid et al. 2026](https://doi.org/10.48550/arXiv.2609.21020) | 100 participants chose among AI suggestions for C tasks. 88 of 400 submissions were fully secure. More editing went with fewer vulnerabilities. | Observational lab study, preprint. Small C tasks. |
| [Perry et al. 2023](https://doi.org/10.1145/3576915.3623157) | 47 participants. The AI group wrote less secure code on most tasks and was more likely to believe it was secure. | Controlled study, peer reviewed. Mostly students, a 2022 model. |
| [Veracode 2026](https://www.veracode.com/blog/fall-2026-genai-code-security/) | 18 models in October 2026, four languages, four kinds of weakness. The average security pass rate was 62%, up from 56% in July. | Benchmark by a company that sells security tools. |
| [Sabra et al. 2025](https://doi.org/10.48550/arXiv.2508.14727) | 5 models, 4,442 Java tasks. Passing more tests did not mean better quality or security. | Benchmark, preprint. |
| [Spracklen et al. 2025](https://doi.org/10.48550/arXiv.2406.10279) | 19.7% of 2.23 million recommended packages did not exist (5.2% for commercial models, 21.7% for open ones). 43% of the invented names came back in all ten repeats. | Benchmark. Models from 2024 and earlier. |
| [Duma et al. 2026](https://doi.org/10.48550/arXiv.2605.02273) | 33,596 AI-written pull requests. 61% had no recorded review. Within the same repositories, humans took part in about 30% of reviews for both AI and human work. | Dataset study, preprint. Silent approvals are not visible. |
| [Sadowski et al. 2018](https://doi.org/10.1145/3183519.3183525) | Code review at Google: median change of 24 lines, median of one reviewer, under 4 hours in total. | Case study, peer reviewed. One company. |
| [SmartBear and Cisco](https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/) | Source of the "200 to 400 lines, about an hour" advice. | Vendor study from 2006. A [2026 dataset study](https://doi.org/10.48550/arXiv.2609.22610) agrees that attention per file falls as changes grow, but finds that small changes are not automatically safer. |

### Working with agents

| Source | What it found | Kind and limits |
|---|---|---|
| [Gloaguen et al. 2026](https://doi.org/10.48550/arXiv.2602.11988) | Instruction files written by a model lowered success by 0.5 to 2% and raised cost by 20 to 23%. Files written by developers helped by about 4%. | Benchmark, preprint. |
| [Chroma 2025](https://www.trychroma.com/research/context-rot) | 18 models became less reliable as their input grew. | Vendor report. No fixed safe limit was found. |
| [METR, February 2026](https://metr.org/blog/2026-02-24-uplift-update/) | Follow-up to a 2025 trial that measured a 19% slowdown. New estimates lean toward a speedup (18% and 4%), but both intervals include zero. | METR itself calls the new data unreliable, because many developers would no longer work without AI. |

---

## Practice guides

**Agents**
- Anthropic, Claude Code best practices: https://code.claude.com/docs/en/best-practices
- OpenAI, Codex best practices: https://learn.chatgpt.com/guides/best-practices
- OpenSSF, Security-Focused Guide for AI Code Assistant Instructions: https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions
- GitHub, Review AI-generated code: https://docs.github.com/en/copilot/tutorials/review-ai-generated-code
- Addy Osmani, Comprehension Debt: https://addyosmani.com/blog/comprehension-debt/

**Research software**
- Bridgeford et al. 2026, Twelve quick tips for AI-assisted coding in science: https://doi.org/10.1371/journal.pcbi.1014428
- King et al. 2026, Ten simple rules for generative AI in environmental science code: https://doi.org/10.1371/journal.pcbi.1014627
- Weeks 2026, Scientific Agentic Engineering: https://vweeks.github.io/scientific-agentic-engineering/
- ADSA and US-RSE, Position Statement on Generative AI in the RSE Workplace: https://github.com/Academic-Data-Science-Alliance/rse-ai-position-statement/blob/main/RSE-AI-Final_Statement.md
- Barker et al. 2022, FAIR Principles for research software: https://doi.org/10.1038/s41597-022-01710-x
- Wilson et al. 2017, Good enough practices in scientific computing: https://doi.org/10.1371/journal.pcbi.1005510
- The Turing Way: https://book.the-turing-way.org/reproducible-research/reviewing
- Journal of Open Source Software, AI usage policy: https://joss.readthedocs.io/en/latest/policies.html

**Code review**
- Google Engineering Practices: https://google.github.io/eng-practices/review/
- Conventional Comments: https://conventionalcomments.org/
- GitHub Skills, Review pull requests: https://github.com/skills/review-pull-requests

**Security and health data**
- OWASP Top 10 for LLM Applications 2026: https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
- OWASP Top 10 for Agentic Applications 2026: https://genai.owasp.org/top-10-for-agentic-applications-2026/
- Microsoft, STRIDE: https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats
- HHS, De-identification methods: https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html
- HHS, Breach Notification Rule: https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html
- NIST SP 800-66 Rev. 2, HIPAA Security Rule: https://csrc.nist.gov/pubs/sp/800/66/r2/final
- NIH, Protecting human genomic data and generative AI: https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-081.html

**Machine-learning reproducibility**
- Mitchell et al. 2019, Model Cards: https://arxiv.org/abs/1810.03993
- Gebru et al. 2021, Datasheets for Datasets: https://arxiv.org/abs/1803.09010

---

Back to the [README](../README.md) | [Protocol](../PROTOCOL.md)

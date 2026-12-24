# Where Code Lives, and How It Is Organized

Review needs a shared place for the code and a layout that people can navigate. This page is the setup behind [Layer 0](../PROTOCOL.md#layer-0-plan--scope-small). New words are in the [Glossary](../GLOSSARY.md#the-basics-git-branches-and-pull-requests).

## Put it on GitHub

**New project:** on GitHub, choose **New repository**, make it **private**, and add a README, a `.gitignore`, and a license. Then:

```bash
git clone https://github.com/<you>/<repo>.git
```

**Existing folder:** create the `.gitignore` *before* the first `git add`, so that data and passwords never enter history. Then, with the [GitHub command-line tool](https://cli.github.com/):

```bash
cd my-project
git init -b main
git add .
git status          # read this list before you commit
git commit -m "Initial commit"
gh repo create <repo> --private --source=. --push
```

**Private or public?** Start private. You can make a repository public later, but you cannot take back something you already published. Before you do, scan the whole history for secrets as well as the current files.

## Protect `main`

In the repository settings, add a rule for `main`:

- Require a pull request before merging.
- Require status checks (your [CI](../templates/github-actions-ci.yml)) to pass.
- On a team, require one approval.

With these rules an agent can propose a change, but it cannot push one straight to `main` by mistake. Depending on your GitHub plan, protection may not be available for private repositories. In that case, follow the same steps without the automatic enforcement.

**Solo:** require the pull request and CI, but not an approval, because you cannot approve your own pull request.

## A standard layout

```
my-project/
├── README.md                 # what it is, how to run it, how to test it
├── LICENSE
├── CITATION.cff              # how to cite it
├── AGENTS.md                 # short instructions for coding agents
├── .gitignore
├── pyproject.toml            # dependencies and tool settings
├── .pre-commit-config.yaml   # Layer 1
├── .github/workflows/ci.yml  # Layer 3
├── src/mypackage/            # the code
├── tests/                    # mirrors src/
├── docs/                     # plan and decisions
└── data/                     # ignored by Git; the README says how to get it
```

A standard layout saves time. When the tests mirror the source, a reviewer can see right away that new code came without a test, and an agent finds files faster too.

## What stays out of Git

| Keep out | Do this instead |
|---|---|
| Passwords, keys, tokens | An ignored `.env` file or a secrets manager. If one was ever pushed, revoke it. |
| Real patient or restricted data | Approved storage only. Use synthetic data in tests. |
| Large data and results | Institutional storage or [DVC](https://dvc.org/), with instructions in the README |
| Notebook outputs | Strip them with `nbstripout`. Outputs can contain data. |

For environments, data management, and licensing in depth, see The Turing Way: https://book.the-turing-way.org/reproducible-research/reproducible-research

---

Back to the [Protocol](../PROTOCOL.md) | Tutorial: [Level 0](../tutorial/level-0-mechanics.md)

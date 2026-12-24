# Where Your Code Lives, and How It's Organized

> **This is the groundwork for [Layer 0](../PROTOCOL.md#layer-0---plan--scope-small).** Before you can plan a change, review a diff, or run a single hook, the code needs a *home* (a repository, hosted somewhere) and a *shape* (a predictable layout). This page covers both - in plain language, assuming you have only ever had code sitting loose in a folder on your laptop.
>
> **New to the terms** (repo, remote, `.gitignore`, branch protection)? Every word is in the [**Glossary**](../GLOSSARY.md#the-basics-git-branches-and-pull-requests). Never opened a pull request? Start with [**Tutorial Level 0**](../tutorial/level-0-mechanics.md).

Code review only works if there is a shared, reviewable place for the code to live and a layout people can navigate. A pile of scripts in `~/Desktop/final_v3_REAL/` cannot be branched, diffed, or reviewed. So this is step zero.

---

## Part A - Where code lives: hosting on GitHub

### Local repo vs. remote

A [**repository**](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) can exist in two places at once:
- **Local** - the copy on your laptop, where you actually edit.
- **Remote** - a copy hosted on a server (GitHub, GitLab, Bitbucket) that others can see and that survives your laptop dying.

The remote is what makes review possible: it is the single shared copy everyone opens pull requests against. The default remote is conventionally named [**`origin`**](../GLOSSARY.md#the-basics-git-branches-and-pull-requests). You [**push**](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) commits up to it and [**pull**](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) commits down from it.

```
your laptop (local repo)  ──push──▶   GitHub (remote: "origin")
                          ◀──pull──
```

### Putting a new project on GitHub

Two equally good paths.

**Path 1 - start on GitHub (simplest for a brand-new project):**
1. On GitHub, click **New repository**. Give it a name, choose **Private** (see below), and let GitHub add a `README`, `.gitignore`, and `LICENSE` for you.
2. [**Clone**](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) it to your laptop and start working:
   ```bash
   git clone https://github.com/<you>/<repo>.git
   cd <repo>
   ```

**Path 2 - you already have code in a local folder:**
```bash
cd my-project
git init                      # make the folder a Git repo
git add .                     # stage everything not excluded by .gitignore
git commit -m "Initial commit"
# create the empty remote (GitHub CLI), then push:
gh repo create <repo> --private --source=. --push
```
If you do not use the [`gh` CLI](../GLOSSARY.md#the-basics-git-branches-and-pull-requests), create the empty repo on the website first, then connect and push:
```bash
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main       # -u sets origin/main as the default upstream
```

> ⚠ **Before the very first `git add .`, make sure a `.gitignore` is in place** (next section). Otherwise you risk committing data files, secrets, or virtual-environment folders that are painful to remove from history later.

### Public or private?

- **Private by default for anything real.** You can always open it up later; you cannot un-leak what you pushed publicly.
- **Public** is appropriate for finished, shareable work (a published method, a teaching repo like this one) - and only once you are sure there are no secrets anywhere in its history.
- **For any repository that touches patient data (PHI): private, always, inside an organization with access controls** - and even then, **no real PHI ever goes into Git** (use [synthetic data](../GLOSSARY.md#health-data-terms)). Git history is forever; a PHI commit is a reportable breach even if you delete the file in the next commit. This is a [Layer 5](../PROTOCOL.md#layer-5---adversarial--phi-pass-sensitive-code-only) concern that starts here, at setup.

### The files every repo needs

| File | What it is | Why it matters for review |
|---|---|---|
| [`README.md`](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | The front page: what the project does, how to install and run it, how to run the tests | A reviewer (or future-you) orients here first. No README = every reviewer re-discovers the project from scratch. |
| [`LICENSE`](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | The legal terms for reuse | Without one, others (and often your own institution) legally cannot reuse the code. |
| [`.gitignore`](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | A list of paths Git should **never** track | Keeps data, secrets, caches, and `.venv/` out of history - the single best defense against accidentally committing something you shouldn't. |

A `.gitignore` for a Python project typically excludes `__pycache__/`, `*.pyc`, `.venv/`, `.env` (secrets!), and large data/output files. This repository's own [`.gitignore`](../.gitignore) is a reasonable starting point.

### Branch protection - where hosting meets the protocol

Creating a repo is not enough; you then **enforce** the protocol with repo settings. [**Branch protection**](../GLOSSARY.md#review-culture--process-terms) on `main` is what turns "we should review" into "`main` *cannot* be changed without review." Turn on, for `main`:

- **Require a pull request before merging** - no direct pushes to `main`. (This is how [Layer 4](../PROTOCOL.md#layer-4---human-review) becomes mandatory instead of optional.)
- **Require status checks to pass** - your [CI](../GLOSSARY.md#automation-the-tools-that-review-code-for-you) must be green before merge. (This enforces [Layer 3](../PROTOCOL.md#layer-3---ci-safety-net).)
- **Require approvals** (1 on a small team) and, for larger projects, a [`CODEOWNERS`](../GLOSSARY.md#review-culture--process-terms) file so the right people are auto-requested.

> **Solo?** You can still require a PR and passing CI on your own `main`. You approve your own PR after a disciplined self-review (see [Solo vs team](01-solo-vs-team.md)). Requiring the PR forces you to *look at your own diff* before it lands - which is the whole point.

### One repo per project

Keep **one logical project per repository**. Resist the urge to dump every unrelated script into one giant repo - it makes [blast radius](../GLOSSARY.md#review-culture--process-terms), ownership, and CI harder to reason about. (A single repo holding several related projects - a *[monorepo](../GLOSSARY.md#project-setup--structure)* - is a deliberate, advanced choice with its own tooling, not a default to drift into.)

---

## Part B - How code is organized inside a project

**Guiding principle: predictable beats clever.** A reviewer should be able to guess where a thing lives without being told. The payoff is concrete: when source, tests, and docs are in known places, a reviewer reading a [diff](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) can tell at a glance whether new logic came with new tests - one of the first things [Layer 4](../PROTOCOL.md#layer-4---human-review) checks.

Separate the four kinds of things a project contains:

1. **Source** - the actual code, in one package directory.
2. **Tests** - in their own `tests/` directory, mirroring the source.
3. **Docs** - longer-form documentation in `docs/`.
4. **Config & metadata** - dependency manifest, `.gitignore`, CI config, etc., at the top level.

### A concrete Python example

A small, conventional Python project (the "`src` layout", recommended by the Python Packaging Authority) looks like this:

```
my-project/
├── README.md                 # what it is, how to run it + the tests
├── LICENSE
├── .gitignore
├── pyproject.toml            # dependency manifest + tool config (ruff, black, pytest)
├── .pre-commit-config.yaml   # Layer 1 hooks  (copy from templates/)
├── .github/
│   └── workflows/
│       └── ci.yml            # Layer 3 CI     (copy from templates/)
├── src/
│   └── mypackage/
│       ├── __init__.py
│       └── stats.py          # the real code
├── tests/
│   └── test_stats.py         # tests mirror the source: stats.py → test_stats.py
└── docs/
    └── index.md
```

Why this shape:
- **`src/` layout** prevents a classic bug where your tests accidentally import the un-installed copy of your code from the current directory instead of the installed package. It forces you to test what you actually ship.
- **`tests/` mirrors `src/`** so a reviewer instantly knows where the tests for a given module should be - and notices when they are missing.
- **Tool config lives in `pyproject.toml`** so the linter, formatter, and test runner behave identically on your laptop and in CI. (Compare: this very repo's practice project in [`exercises/level-2-review/sample-project/`](../exercises/level-2-review/sample-project/) keeps `stats.py` and `test_stats.py` side by side - fine for a tiny teaching sample, but a real package would use the `src` layout above.)

The principles are language-agnostic - only the filenames change. A JavaScript project uses `package.json` instead of `pyproject.toml` and `src/` + `test/`; an R package uses `R/`, `tests/`, and `DESCRIPTION`. **Separate source / tests / docs / config; make locations predictable.**

### Naming conventions

- **Follow the language's standard**, because the [formatter and linter](../GLOSSARY.md#automation-the-tools-that-review-code-for-you) enforce it and your reviewer expects it. Python: `snake_case` for functions and variables, `PascalCase` for classes. JavaScript: `camelCase`.
- **Names should say what, not how.** `active_patients` beats `filtered_list`. A good name removes the need for a comment - and saves a [readability](../tutorial/level-2-systematic.md) comment in review.
- **File names match their main contents.** A module defining `PatientRecord` lives in `patient_record.py`.

### Where things must *not* go

- **Data and large files** - keep out of Git (`.gitignore` them). Git is for code and text, not datasets. Use data storage or [data versioning](../GLOSSARY.md#machine-learning--reproducibility-terms) (DVC) instead.
- **Secrets** - never in the repo. Use a `.env` file that is **git-ignored**, or a secrets manager. The [secret scanner](../GLOSSARY.md#security-terms) in Layer 1 is your backstop, not your first line of defense.
- **Real patient data (PHI)** - never, in any form, in any repo. Tests use [synthetic data](../GLOSSARY.md#health-data-terms) only.
- **Notebook outputs** - Jupyter notebooks store their output cells (which can contain data or PHI) in the file. Strip them (`nbstripout`) before committing.

---

## Solo note

Everything here applies solo, unchanged - you are setting up the stage on which your automated reviewers (hooks + CI) and your disciplined self-review perform. Create the repo private, add the README/LICENSE/`.gitignore`, turn on branch protection so even *you* go through a PR, and use the predictable layout so that when you come back in six months you can still navigate your own project. The structure is a gift to future-you, who is effectively a different person. See [Solo vs team](01-solo-vs-team.md).

---

## Where this fits

- **Protocol:** this is the setup that [Layer 0](../PROTOCOL.md#layer-0---plan--scope-small) assumes and that branch protection ties to [Layers 3–4](../PROTOCOL.md#layer-3---ci-safety-net).
- **Tutorial:** [Level 0](../tutorial/level-0-mechanics.md) teaches the git/PR mechanics; this page is the "set up the home for the code" companion to it.
- **Templates:** drop-in [`.pre-commit-config.yaml`](../templates/.pre-commit-config.yaml) and [CI workflow](../templates/github-actions-ci.yml) go in the locations shown in the example tree above.

---

*Part of the [Understand First guide](../README.md). Back to the [Protocol](../PROTOCOL.md).*

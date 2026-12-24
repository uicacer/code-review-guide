# Level 0 - Mechanics

**Goal:** know the words, and open and review one pull request. Skip this level if you already do that.

## The words you need

| Word | Meaning |
|---|---|
| [Repository](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | A project folder whose full history Git records |
| [Commit](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | One saved snapshot, with a message that says what changed and why |
| [Branch](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | A parallel copy where you can work without disturbing `main` |
| [Push and pull](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | Send commits to GitHub, and fetch them from it |
| [Diff](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | The exact lines added and removed. **Reviewing code means reading a diff.** |
| [Pull request](../GLOSSARY.md#the-basics-git-branches-and-pull-requests) | A proposal to merge your branch into `main`. This is where review happens. |

## The flow

```
branch → commit → push → open a pull request → review → fix → approve → merge
```

```bash
git switch -c fix-date-parsing        # new branch
# ...edit files...
git add parse.py
git commit -m "Parse four-digit years in dates"
git push -u origin fix-date-parsing
gh pr create                          # or use the button on GitHub
```

## What a reviewer sees

On the pull request, open **Files changed**:

```diff
  def parse_dob(value):
-     return datetime.strptime(value, "%m/%d/%y")
+     return datetime.strptime(value, "%m/%d/%Y")   # 4-digit year
```

Click a line to comment. Then finish the review with one of three choices: **Comment** (notes only), **Approve**, or **Request changes**.

GitHub offers three ways to merge. We use **squash and merge**, which turns the whole pull request into one commit on `main`. One change, one entry, easy to undo.

## Do it

1. On any practice repository, make a branch, change one line, push, and open a pull request with a short description.
2. Leave one comment on your own diff.
3. Want a guided version? GitHub's free courses walk you through each click: https://github.com/skills/introduction-to-github and then https://github.com/skills/review-pull-requests

**Solo note:** open pull requests to yourself. It is the easiest way to see your own change with fresh eyes. GitHub will not let you approve your own pull request, and you do not need to: review it, then merge.

**Starting a new project?** See [Where code lives, and how it is organized](../docs/06-hosting-and-structure.md).

---

**Next:** [Level 1 - Feedback](level-1-feedback.md) · Back to the [Protocol](../PROTOCOL.md)

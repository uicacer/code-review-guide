# Level 1: Giving and Receiving Feedback

**Goal:** write review comments that are clear, kind, and useful, and receive them well. Before this: [Level 0](level-0-mechanics.md).

## Say how serious it is

If a reviewer writes "This function is long", the author cannot tell whether it has to change. [Conventional Comments](https://conventionalcomments.org/) fix this with a label:

```
<label> (blocking | non-blocking): <what, why, and a way forward>
```

| Label | Use it for |
|---|---|
| `praise:` | Something genuinely good |
| `issue:` | A real problem |
| `suggestion:` | A concrete improvement |
| `question:` | You need to understand before you judge |
| `nitpick:` | Small and optional |
| `thought:` | An idea for later |
| `chore:` | A small task to do before merging |

**Blocking** means that it must be settled before merging. **Non-blocking** means that the author decides.

> Unclear: "This is messy and wrong."
>
> Better: `issue (blocking): parse_dob crashes on an empty string, which our clinic export contains. Could we return None and let the caller decide?`

## Giving feedback

- **Talk about the code.** Write "this function re-reads the file" instead of "you always do this".
- **Say why.** The author learns more from the reason than from the correction.
- **Ask when you are unsure.** The author may know something that you do not.
- **Big things first.** If the method needs to change, the variable names can wait.
- **Point out good work** when you see it.

For AI-written code, the most useful comment is often a question: `question (blocking): why log base 10 here? What does this give for a case we can work out by hand?` It checks the code and the author's understanding at the same time.

## Receiving feedback

- Review comments are about the code. Try not to take them personally.
- If a reviewer misread the code, the code can probably be clearer.
- Disagree with reasons. If you go around twice, talk in person or ask a third colleague.
- Answer every blocking comment, and say what you changed.
- If the AI wrote a part that you cannot explain, say so, and then find out.

## Do it

[Exercise: rewrite eight bad comments](../exercises/level-1-feedback/TASK.md) (10 minutes).

**Solo note:** write labeled comments on your own pull request. It switches you from author to reviewer, and it leaves notes for later.

---

**Next:** [Level 2: Systematic review](level-2-systematic.md) | Previous: [Level 0](level-0-mechanics.md) | Back to the [Protocol](../PROTOCOL.md)

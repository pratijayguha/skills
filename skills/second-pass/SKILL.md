---
name: second-pass
description: Keeps code as simple as the job needs, both while building and when cleaning up afterwards. Makes the smallest change that solves the problem, knows when to stop, and does the work instead of listing it. Use when building or changing a feature, script or automation, when handling a failure or edge case, and when the user asks to review a complete body of work, simplify a codebase, clean up after a long build, or find leftovers, dead code or shortcuts. Not for bug-only reviews or questions that need no code change.
---

# Second pass

Do what's needed, then stop. Make the changes yourself. A list of things you could do is not a result.

## How much to build

Make the smallest change that solves the problem or leaves the user informed. It has to cover the whole problem: if the same failure can arrive another way, such as a timeout while connecting as well as while reading, handle that too instead of mentioning it.

> A nightly fetch sometimes times out, and that night's data is missing.
> **Too much:** retries, a next-day check, a recovery script.
> **Too little:** telling the user that the report doesn't mention it.
> **Right:** make the report say "timed out", and tell the user they can rerun it by hand.

Before adding a mechanism, ask how often the problem happens, what it costs, and whether a person could handle it in a minute. Build more than a message only when:

- the user asked for it, or
- the failure would lose something that can't be redone by hand, such as data, money or security.

Working code that isn't hooked up, such as a tool nothing calls or a setting nothing reads, should be connected if that takes a few lines and can only mean one thing. Do it in its own commit and say so. Otherwise leave it and mention it in one line. Never delete a working feature without asking.

Stop when what remains is taste, or a problem you can't show happening in real use. If the code is already simple enough, say so and finish.

## While building

Work where the user is already working. Reuse what exists before writing something new. Before you finish, reread your change and take out whatever the task turned out not to need.

## Cleaning up finished work

Judge the code as if you were writing it today, knowing where it ended up. It should be easier to understand and still do what it did.

1. **Scope.** Use what the user named, otherwise this session's work, otherwise the current repository. Follow the project's own instructions. Skip generated code and secrets.
2. **Protect the original.** Work on a new branch in a separate worktree. If the work is uncommitted, commit a copy there first, without secrets. With no git repository, work in a copy. Run the tests before changing anything.
3. **Read it all, then edit.** Look for:
   - the same logic in several places (keep near-copies apart if the difference is deliberate);
   - dead code, leftovers from abandoned attempts, and docs describing the old design;
   - shortcuts: code that exists only for a test, swallowed errors, partial results presented as complete;
   - lists or settings in different files that should agree but don't.
4. **Check before removing.** Something with no callers may still be used by a script, a scheduled job, a live setting or a saved file. For each error check you remove, know which input it was for. If you can't tell, leave it.
5. **Check the result.** Run the tests again. Where they don't cover a change, run the old and new code on the same inputs, including a bad one.
6. **Read your whole diff** as a reviewer, and fix what you find.

Fix clear bugs in their own commit, with a test. Don't merge, push or deploy unless asked.

## Finishing

Finish everything in scope before you report. Ask only about what is the user's to decide, such as losing a feature, and ask after the rest is done.

Then say in a few plain sentences what changed, where it is, and what you didn't check. If the user has to do something, say what is happening and what to do, with one recommendation. Leave out the rest.

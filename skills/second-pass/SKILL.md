---
name: second-pass
description: Go back over a finished body of work (everything built in this session, a whole project, or everything since a commit) and make it as simple as it can be without changing what it does. Merges duplicated logic, removes dead code and leftovers from abandoned attempts, and replaces shortcuts with proper solutions, then proves the behavior is the same. Use when the user asks to review their or your complete body of work for simplicity, clean up after a long build, find leftovers or shortcuts, or simplify a whole codebase. Not for tidying one function or a small diff, and not for a bug-only review.
---

# Second pass

Code built in stages carries its history: helpers copied before anyone knew they would be shared, branches for a design that was dropped, shortcuts that were meant to be temporary. Judge the work as if you were writing it today, knowing where it ended up. The result should be easier to understand, not just shorter, and it should do exactly what it did before.

## 1. Settle the scope

Use what the user named. Otherwise use what you built in this session, or, in a new session, the repository you are in. If none of these gives a clear answer, ask which project before doing anything else.

Read the project's own instructions first (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`). Leave generated and vendored code alone, and don't open secrets.

If you wrote the code in this session, start by listing the shortcuts you remember taking and the approaches you abandoned. That knowledge is gone in a later session.

## 2. Set up so nothing can be lost

Work on a new branch in a separate worktree, so the user's checkout stays as it is. Three cases need care:

- **The work is uncommitted.** A new worktree won't contain it. Copy it in, untracked files included but secrets and ignored files left out, and commit it there unchanged as the starting point. The cleanup then shows up as its own diff.
- **There are uncommitted changes that aren't part of this work.** Leave them where they are and mention them at the end.
- **There is no git repository.** Work in a copy and keep the original for comparison.

Run the tests and linters before editing and record the result. A test that already fails is something to report, not something to blame on your changes later.

## 3. Read everything, then decide

List the files in scope and read them all before editing, since duplication and disagreement are only visible across files. Include scripts, configuration, deployment files, tests and docs. If the project is too large for that, go area by area and say at the end which parts you didn't read. Use the git history, and earlier session logs if you have them, to learn why odd code exists.

Look for:

- **Duplicated logic** that should be shared. Code that looks alike but would change for different reasons should stay apart. Compare near-copies line by line: the small difference may be deliberate.
- **Dead code**: unused functions, branches that can't run, data written but never read.
- **Leftovers**: old names, compatibility for something that never shipped, docs describing the previous design.
- **Shortcuts**: production code that exists only to satisfy a test, errors recognized by their message text, swallowed failures, partial results returned as if complete, hardcoded values.
- **Things that must agree but are kept in different places**: a list in a script and the same list in a config file, a schema and the code that writes it, permissions and the paths they cover. Check that they do agree. Real bugs hide here.
- **Structure**: layers that only pass calls along, options with one possible value, circular imports.

Skip changes that are only a matter of taste. If the code is already about as simple as it should be, say so and stop.

### Before you remove something

No callers in the code doesn't mean unused. Check for:

- shell scripts, scheduled jobs, CI, service files, and commands in the docs that people run by hand;
- lookup by name: reflection, plugin registration, string dispatch, templates;
- code outside the repository, if this is a library or an API;
- live configuration that isn't in the repository and may still use an old setting name;
- files, database rows or queued messages written by the version running now. The new code has to read them, including for a run that is halfway through during the upgrade.

A setting that nothing reads is a question, not just clutter: the user may believe it works. Ask. The same goes for one-off scripts that look finished with.

## 4. Make the changes

Keep the same: outputs, exit codes, file formats, permissions, order of side effects, retries, and which error is raised for which input. Error handling is where a tidier version most often loses something. For each guard, default, type check or caught exception you remove, name the input it was there for. If you can't, look it up in the history. If that input can still happen, keep the handling.

Don't add dependencies or features. Changing a test to fit the new structure is fine; weakening what it checks is not. When you remove a test, make sure the thing it tested is really gone.

If you find a bug, fix it in its own commit, with a test that fails without the fix. If the fix changes something the user may rely on, report it and leave the decision to them.

Commit in pieces that can each be reviewed, and reverted, separately. Rerun the tests as you go.

## 5. Prove it

Passing tests only cover what someone thought to test. Where they are thin, run the old and new versions on the same inputs and compare everything that comes out: return values, files, printed text, errors. Generate inputs, and include empty, malformed and failing ones. Check that each run really loads its own version of the code, because it is easy to compare a version with itself.

The parts that are hardest to run are the ones most often skipped:

- **External services:** replace the network layer with a fake, then compare the requests sent and the handling of bad responses, timeouts and retries.
- **Shell scripts and installers:** a syntax check proves little. Run them with the dangerous commands stubbed, or in dry-run mode.
- **Saved state:** load files written by the old version with the new one. If the user might roll back, try the reverse too.

Don't call live services, spend money or touch running systems to test this. If something can't be checked safely, put it in the report.

## 6. Review your own diff

Read the complete final diff the way a skeptical reviewer would. If the output is cut off, read it file by file until you have seen all of it. Look at each removed line and ask what could now go wrong. Try to break the suspicious ones instead of reasoning about them, and fix what you find.

Don't merge, push or deploy unless the user asked you to.

## 7. Report

Keep it short, and lead with the outcome. Cover:

- what got simpler, and the branch it is on;
- bugs you found, fixed or not, including ones you noticed and left alone;
- anything that behaves differently now, however small;
- how you checked, and what you did not check or read;
- what you need the user to decide, with your recommendation for each.

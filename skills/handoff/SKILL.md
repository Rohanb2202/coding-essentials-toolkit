---
name: handoff
description: Create or update docs/handoff.md as a compact transfer summary that lets a fresh session or the next person continue the current work. Use when the conversation has grown long and you want to continue in a fresh session, when pausing work, handing a project to someone else, ending a session, or asking what the next operator needs to know; leave out everything the standard docs already hold, and end with one actionable next step.
---

# Handoff

A handoff carries in-flight context from one session into the next. When a
conversation has grown long, it distills what a fresh session needs to continue
this work, and nothing else. It is not a journal, not a dump of the
conversation, and not a status page.

Three documents, three jobs:

- **handoff** — what a fresh session needs to continue this thread and the
  standard docs do not hold. Disposable: it stops being useful once the next
  session has started work.
- **status.md** — where the project is now. Overwritten, always current.
- **CHANGELOG.md** — why the project became what it is, including what was
  rejected. Append-only.

## Sort before you write

For each thing you are about to put in the handoff, decide where it belongs:

- **Lasting** — a limit or blocker, a fact behind a decision, a rejected
  option, how something works, open work, a finding from a review. Put it in
  its home (`status.md`, `design.md`, `CHANGELOG.md`, the README, `TODO.md` or
  the project's tracker) and leave it out of the handoff.
- **Findable** — already in those docs, in the code, in git, or in a test
  result. Point to it, or say nothing.
- **Only for the next session** — where you stopped, what you were about to do,
  what you tried and ruled out. Keep it.

If the project has no such docs yet, the handoff may carry a lasting fact. Say
so in the handoff, so the next session knows to move it.

## Inspect before writing

Read only the material needed to describe the current work:

- repository instructions (`AGENTS.md` and closer instructions);
- existing `docs/handoff.md`, if present;
- relevant design/status/TODO/progress docs;
- `git status`, the current branch, and recent commits;
- files and tests touched by the active work.

Separate observed facts from inferences. Do not claim a test passed unless you
ran it or can cite a recorded result.

## Write `docs/handoff.md`

Keep the document concise and update it in place. A section that has nothing to
add says "none", or points to the doc that holds the answer.

```markdown
# Handoff

Updated: YYYY-MM-DD

## Objective
What this thread is trying to achieve and how success will be recognized.

## Current state
Where you stopped: what is done, what is in progress, and what is intentionally
unchanged. Uncommitted changes and their intended scope. What you tried and
ruled out this session, so the next session does not repeat it.

## Decisions and constraints
Only decisions made this session that are not yet in the docs and that affect
the next operator's choices.

## Evidence
What you ran this session that is not recorded elsewhere, and the paths the
next action touches that you did not verify. Do not repeat what the standard
docs or test output already record.

## Next action
One concrete next step, with the relevant file or command.

## Blockers and risks
Only those not already in status.md.
```

Prefer links to repository files over copied paragraphs. Remove stale history,
superseded options, and narration: keep only context that changes what the next
operator should do.

## Safety rules

- Do not rewrite project history or discard work to make the handoff tidy.
- Do not mark work complete when tests, review, or user decisions remain.
- If the objective is unclear, record the uncertainty and the smallest safe
  clarification needed.
- If `docs/handoff.md` does not exist, create it; do not stop merely because
  the project has no prior handoff.

The handoff is a disposable checkpoint. After the next operator makes
meaningful progress, it may be deleted or replaced; regenerate it before the
next transfer so it describes the new state. Before you delete or replace one,
move anything lasting it still holds into the standard docs.

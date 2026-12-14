---
name: project-plan
description: Keep the plan of a project in its repository, as docs/plan.md. The plan holds the deliverables with an owner and a due date for each, every deviation recorded on the day it is found, the dependencies and risks with one owner each, and a record of real users using what was delivered. Use when a project starts or gets a deadline, when someone asks "what's the plan", "when will this be done", "are we on track", "what are the risks" or "who owns this", when a date is going to slip, when a dependency or a risk changes, or when a real user tried the system and the result needs a record.
---

# Project Plan

The plan holds the commitments of a project: what will be delivered, by when,
by whom, and what can stop it. A reviewer looks for four things in it, and
each one must be visible in the repository:

1. Deliverables with dates. Each deliverable has an owner and a due date.
2. Deviations, each recorded on the day it was found. A date that will slip is
   reported before the date passes, not after.
3. Dependencies and risks. Each one has an owner.
4. Use by real users. A record shows that a real user used what was delivered,
   and what happened.

A plan in a chat, a slide or the memory of one person is invisible to a
colleague and to an LLM. The plan goes in `docs/plan.md`.

## The file

```markdown
# Plan

Updated: YYYY-MM-DD

## Deliverables

| # | Deliverable | Done means | Owner | Due | Status |
|---|---|---|---|---|---|
| D1 | <what a user gets> | <a named kind of user does X and sees Y> | <name> | YYYY-MM-DD | planned |

Status is one of: planned, in progress, at risk, slipped to YYYY-MM-DD,
done YYYY-MM-DD, dropped YYYY-MM-DD.

## Deviations

Newest first. Each row is written on the day the deviation was found.

| Found | Deliverable | What changed | Why | New date | Who was told |
|---|---|---|---|---|---|

## Dependencies and risks

| # | Dependency or risk | Effect if it happens | Owner | Next action and its date | Status |
|---|---|---|---|---|---|

## Use by real users

| Date | Who | What they did | Result | Follow-up |
|---|---|---|---|---|
```

## The rules that make the plan useful

- A deliverable is something that a user gets, not a task. "A scientist
  exports the result table to CSV" is a deliverable. "Write the exporter" is a
  task, and tasks go in the TODO list of `docs/status.md`.
- "Done means" is a check that someone can run. It names a kind of user and a
  result that someone can observe. "Works well" is not a check.
- Every deliverable, dependency and risk has one named owner. A team, "us" or
  "TBD" is not an owner. A risk without an owner is the first risk to record.
- A deviation is recorded on the day it is known. Change the status and the
  date of the deliverable, and add a row to Deviations. Never overwrite the
  old date without that row, because the reviewer looks for the trail.
- The person who waits for a date is told. Write the deviation in the plan,
  and draft a short message for the person to send: what slips, why, the new
  date, and what was done about it. The agent drafts the message. The person
  sends it.
- A real user is not the developer and not the AI. A real user belongs to the
  audience that the vision names, and uses the delivered system for their own
  task. Record what they did and whether it worked for them, also when it did
  not. `acceptance-walk` is a rehearsal by the team. The table of real
  use records the real event.
- Never invent a date or an owner. Ask for them. People trust a plan, so a plan
  with invented dates does more harm than no plan.

## How to run it

Create. Start from what the project already says: the success criteria in
`docs/vision.md`, the Next section of `docs/design.md`, and the TODO list in
`docs/status.md`. Propose deliverables from them, then ask the person for the
owners and the dates. Write a deliverable into the file only when it has both,
or when the person agrees to mark it as waiting for one.

Check. When someone asks about progress, and at the start of a work session on
the project, compare each due date with today:

- A deliverable is past its date, and it is not done or recorded as slipped.
  Report it first.
- A deliverable is due soon and is not done. Ask whether it will be done by its
  date. If not, record the deviation now.
- The date of the next action on a risk passed. Ask the owner of the risk for
  its status.
- A delivered item has no row in Use by real users. Say that no real use is
  recorded yet.

Update. Record a change on the day it happens: a new date, a new risk, a risk
that happened, a dependency that arrived, a user who tried the system. Set
Updated to today.

## How the plan fits with the other documents

| Document | What it holds |
|---|---|
| `docs/vision.md` | Why the project exists and what success is. Each deliverable traces back to it. |
| `docs/plan.md` | What is committed, by when, by whom, and what threatens it |
| `docs/status.md` | Where the work is now. It links to the plan and does not copy its dates. |
| `CHANGELOG.md` | Why the project became what it is |

The plan changes when a commitment changes. The status changes when the work
moves. Keep the two documents apart, so that neither repeats the other.

When the `AGENTS.md` of the project has a Deeper section, propose this line for
it: `- Deliverables, dates, risks and real use: docs/plan.md`. `AGENTS.md`
belongs to the team, so wait for the person to agree before you write it.

## Report

After each run, report in a few lines: what is late or at risk, what changed in
the plan, and the one thing that the person needs to do next. Examples are a
date to confirm, a message to send, or a user to ask.

---
name: iteration-log
description: Record every feature iteration in the documents the project already keeps, so that nobody repeats a failed approach or argues a settled decision again. After each iteration it appends a CHANGELOG.md entry with what changed, why, the options rejected, what went well, what did not go well, and how the result was verified, updates docs/status.md, and updates docs/design.md when a decision changed. Before work on a feature it reads the log for what was tried before. Run it unprompted at the end of every iteration that adds, changes, fixes or abandons a feature, before saying that the work is done. Also use when someone says "update the docs", "log this decision", "record what we learned", "what went well", "lessons learned", "retro", or "what did we try last time".
---

# Iteration Log

Each iteration teaches something: a decision, an option that failed, a
surprise that took an afternoon. If nobody writes it in the repository, the
next person loses the same time again. So does the next AI session, which
starts with no memory of this one. A colleague or an LLM can use only what is
in git.

This skill records the lesson at the end of each iteration, in the documents
that the project already keeps. Before the next iteration on the same feature,
it reads the lesson back. The record takes minutes. A repeated mistake takes
hours.

## Three documents, three jobs

Use the documents that the project already has. Do not start a fourth.

| Document | Its job | How it changes |
|---|---|---|
| `CHANGELOG.md` | Why the project became what it is: what changed, why, what was rejected, what went well and what did not, how the result was verified | One entry is appended for each iteration. Old entries are never rewritten. |
| `docs/status.md` | Where the project is now: what works, what is in progress, the TODO list, and the known issues, each with the date it was found | The parts that changed are overwritten. |
| `docs/design.md` | The structural decisions, the options weighed, and their consequences | A decision is added or revised when an iteration makes, changes or reverses it. |

`preflight` and `handoff` use the same three documents for
the same jobs. A separate file for decisions, lessons or a journal is a
second place for the same fact, and the two copies drift apart. If the
project already keeps its decisions somewhere else, such as an ADR folder, use
that place and say so in the report.

## What counts as an iteration

An iteration is one pass at a feature that ends in a result. The change
landed, was revised, was fixed, or was abandoned. An abandoned iteration also
gets an entry, and it is often the most useful one, because it records what
does not work.

Skip trivial changes: typo fixes, formatting, comment edits, and dependency
bumps that change no behavior. `preflight` draws the same line
between meaningful and trivial changes.

## Before an iteration: read the log

When work starts on a feature that has history:

1. Search the log for the feature, in the words that the project uses for it:
   `grep -n -i "<feature words>" CHANGELOG.md docs/status.md docs/design.md`.
2. Read the Rejected and Did not go well fields of each entry that matches,
   and the matching decisions in `design.md`.
3. Tell the person in one or two lines what the log says about the feature, or
   that it says nothing.
4. If the plan repeats an approach that the log rejected, say so before you
   start. Quote the date and the reason of the entry, and ask whether
   something changed since then. A settled decision is reopened on purpose,
   never by accident.

## After an iteration: write it down

1. Collect the facts from the change, not from memory: `git diff --stat`
   against the start of the iteration, the commands and tests that were run
   and what they showed, the decisions made (also the ones made without
   asking), and the options that were tried and dropped. If the project is not
   in git yet, list the files that the session created or edited, and say in
   the entry that the list comes from the session.
2. Append the CHANGELOG entry in the format below.
3. Update `docs/status.md`: what works now, what is in progress, the TODO list
   (remove what is done, add what was found), and the known issues. Each known
   issue carries the date it was found and leaves the page when it is
   resolved.
4. Update `docs/design.md` when the iteration made, changed or reversed a
   structural decision. Examples are a new part, a new contract between parts,
   a new dependency that other code relies on, and a changed data shape. Use
   the decision format of that file: options, choice, consequences. When
   `design-doc` is installed, it owns that file and its sections.
5. Sort each remaining lesson to the document that owns it. A limit or a
   constraint goes to `design.md` or to the known issues in `status.md`. A
   fact about how to install, run or use the project goes to the README. Open
   work goes to the TODO list. The CHANGELOG entry keeps the story, and the
   other documents keep the facts.
6. Report what you recorded in two or three lines: the heading of the entry,
   what changed in `status.md`, and whether `design.md` changed. The person
   then knows what was recorded without opening the files.

## The CHANGELOG entry

Follow the heading format that the `CHANGELOG.md` of the project already uses.
For a new file, use the format below. The heading carries the date and the
name of the feature, so that a search for the feature finds every entry about
it.

```markdown
## YYYY-MM-DD: <feature>: <what changed, in a few words>

**What:** The change, as behavior that a user or a developer notices, and the
files that carry it.
**Why:** The request or the problem, and the evidence that decided the
approach.
**Rejected:** Each option that was considered, or tried and dropped, with the
reason. Write "None considered" only when it is true.
**Went well:** What to repeat: a tool, a test, an order of work, or a source of
information that saved time.
**Did not go well:** What took time or went wrong, and what to do differently
next time.
**Verified:** What was run and what it showed, as `command`: result. Also what
was not checked.
```

What, Why and Rejected are the fields that `preflight` checks for.
The last three fields are what this skill adds. The next iteration needs them
most, and a commit message cannot hold them.

Write each field so that a reader who was not there can act on it:

- Be specific. Write "`pytest -k parse`: 14 passed", not "tests pass". Write
  "The PubMed API returns 429 above 3 requests a second, so a rate limiter was
  added", not "had API issues".
- End each Did not go well item with its lesson: what to do differently.
- Name the cause, not a person. The log records how the work went, not who is
  to blame.
- Keep each field to one to four lines. A long story goes into its own
  document, and the field links to it.
- Write "None" in a field that has nothing to say. Never drop a field, because
  an empty field and a missing field mean different things.

Never edit or delete an old entry to make the history look better. If an entry
was wrong, append a new entry that corrects it and gives the date of the old
one.

## Make it run every time

A skill runs when its description matches the moment. At the end of a long
session, that match is easy to miss. Every session reads the `AGENTS.md` of
the project, so one rule line there makes the log run every time:

```markdown
- After every feature iteration (landed, revised, fixed or abandoned), record
  it with `iteration-log` before saying that the work is done: a
  CHANGELOG.md entry, docs/status.md, and docs/design.md if a decision changed.
```

`project-setup` allows a line like this for a convention that applies
when nobody asks for it. If the line is missing, offer to add it. `AGENTS.md`
belongs to the team, so show the line and wait for the person to agree before
you write it.

## When the documents do not exist yet

The first meaningful iteration earns `CHANGELOG.md` and `docs/status.md`.
Create them then, with only the sections that have content. Do not create
`design.md` for this purpose, because that is the job of
`design-doc`. Until `design.md` exists, a structural decision goes
into the Why and Rejected fields of the CHANGELOG entry.

## Do not

- Do not log an iteration that you did not see. If the person describes
  earlier work, record it as they describe it, and say so in the entry.
- Do not write a result in Verified that nobody ran.
- Do not let the CHANGELOG replace the other documents. The current state
  belongs in `status.md`, the decision in `design.md`, and the story in
  `CHANGELOG.md`.

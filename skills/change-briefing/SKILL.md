---
name: change-briefing
description: Explain to the person what was just built or changed, so that they can judge it and present it without reading the code. Covers the approach and why it was chosen, the components, packages and logic used, every file changed, how the result was checked and what was not, the decisions made on their behalf, and talking points for a manager or a team. Use when someone asks "what did you do", "explain the changes", "walk me through it", "brief me", "summarize this for my manager", "what packages did you use", "which files changed", or "how do I present this". Also run it unprompted at the end of every task that changed code or behavior, before saying that the work is done.
---

# Change Briefing

An AI now writes most of the code. The person who asked for the code still has
two jobs. They say what must be built, and they judge whether the result is
right. A person cannot judge a change that they do not understand, and they
must not have to read the code to understand it. This skill gives them that
understanding. After a change, it tells the person what was done, in the words
of their problem. It gives them the evidence to judge the change, in a form
that they can repeat to a manager or a team without notes.

A briefing answers four questions, in this order:

1. What changed, and why?
2. How was it done, and with what?
3. How do we know that it works, and what is still unknown?
4. What does the person need to decide?

A briefing is not a tour of the code and not a sales pitch. It is the shortest
account that answers the four questions.

## When to run it

Run it unprompted at the end of every task that changed code, configuration or
behavior, before you say that the work is done. The person must not have to
ask for it. Also run it on request, at any point, for the work so far.

Scale the briefing to the change:

| The change | Sections to write |
|---|---|
| A small fix: a few files, no new dependency, nothing that a user sees differently | In one line, Files changed, How it was checked, and the What and Status talking points |
| A feature, a change in behavior, or a new dependency | All sections |
| Work across several sessions or iterations | All sections. The Approach section names what earlier iterations tried and points to `CHANGELOG.md` for the detail. |

## Step 1: Collect the facts from the repository

Describe the change that exists, not the change that you planned or remember.

1. Pick the baseline, and name it in the briefing. Use the commit before the
   task began. On a branch, use `git merge-base HEAD main`. For work that is
   not committed, use `HEAD`. For one past commit, use its parent, `<commit>^`.
2. List every file. Run `git status --porcelain`, which also shows untracked
   files, and `git diff --stat <baseline>`. For commits made during the task,
   run `git log --oneline <baseline>..HEAD`. For one past commit, run
   `git diff --stat <commit>^ <commit>`.
3. Read the diff of each file that you will describe.
4. Read the diff of each dependency manifest and lock file, such as
   `package.json`, `pyproject.toml`, `requirements.txt` or `go.mod`. Note each
   package that was added, removed or upgraded, with its version.
5. Collect what was actually run during the task: test commands, manual runs,
   requests, and what each one showed. If nothing was run, the briefing says
   so.
   When you brief work that you did not do, such as a past commit, a pull
   request or the branch of a colleague, no record says what was run. Use the
   recorded results that exist, such as the CI checks of the pull request.
   Otherwise run the tests now in a copy, if you are allowed to, and say that you did. If
   you cannot, mark each check as inferred.
6. If the project is not in git, list the files that you created or edited in
   this session. Say that the list comes from the session and not from git.

## Step 2: Use the person's words first

The person must not have to learn the language of the code to understand their
own project. Open at the level of intent: what someone can do now, or what
behaves differently now, named in the words of the problem. Go into the
mechanics only as far as the person needs to judge the work.

- Name each thing by what it is in the problem, not by what it is in the code.
  Write "the export now includes the phase of each trial". Do not write "added
  `phase` to the `ExportRow` serializer".
- Put code names (files, functions, packages) in the tables, where the person
  can find them. Use a code name in prose only when the person will need to
  say it, and explain it in plain words at its first use.
- Write in the Plain mode of `plain-english` when that skill is
  installed.

Test the first three sections this way: the person reads them aloud to a
manager who never saw the code, and the manager understands them.

## Step 3: Write the briefing

Use this shape. Leave a section out only where the scale table allows it. If a
section has nothing to say, write "None" in it instead of filler.

```markdown
## Briefing: <the change, in the person's words>

In one line: <what someone can do now, or what behaves differently now>

### Why
<The request or the problem, and what was wrong or missing before. One to
three sentences.>

### Approach
<What was done, at the level of the idea, and why this way. Two to four
sentences.>

Considered and not taken: <option, and why not>. <option, and why not>.

### How it works
1. <What happens to the request, the data or the user's action, step by step,
   in plain words.>

<A Mermaid diagram only when three or more parts pass something between them.
Label each arrow with what crosses it.>

### Components and packages
| Name | New or existing | What it does here | Why this one |
|---|---|---|---|

### Files changed
<N files: A added, M modified, D deleted, +X and -Y lines, against <baseline>.>

| File | Change | What and why |
|---|---|---|

### How it was checked
| Check | Result | Evidence |
|---|---|---|
| <what was checked> | passed, failed or partly | tested: `<command>` and its result. Or verified: read <file>. Or inferred: <the check that settles it>. |

Not checked: <each case, path or environment that nobody exercised, and why>.

Known problems: <a failing test, an open review finding, a limit>.

### Decided for you: confirm or change
- <A choice made without asking: a default, a limit, a library, a cut in
  scope, an assumption about the data or the users. Name the alternative.>

### Try it yourself
1. <A command, a URL or a click path.>
2. <What you will see: the concrete output that shows that it works.>

### Talking points
- What: <one sentence that a manager understands>
- Why: <the problem that it solves, and for whom>
- How: <the approach in one sentence, and the main tool or package>
- Status: <what is shown to work, and what is not shown yet>
- Next: <the next step, or the decision that is needed>

Likely questions:
- <A question that a manager or a reviewer will likely ask>: <a short answer>
```

Notes on the sections:

- Components and packages covers three kinds of thing: modules of this project
  that the change used or changed, external packages, and services or APIs
  that it calls. Mark each external package as new, upgraded or already used.
  A new dependency always gets a reason. When `dependency-choice`
  recorded the choice, take the reason from that record.
- Files changed lists every file. When the list is too long to read in a
  minute, group the files by folder or purpose, and give each file that
  carries the logic its own row. Put generated files, such as lock files,
  snapshots and build output, in one row.
- Considered and not taken lists only the options that someone actually
  weighed. When you brief work that you did not do and nothing records the
  options, write "None recorded". Do not invent alternatives after the fact.
- How it was checked uses the evidence words of `two-pass-code-review`.
  Tested means that you ran something: say what you ran and what it showed.
  Verified means that you read the code path. Inferred means that you did
  neither: name the check that settles it. A new test that passes is stronger
  evidence when it also fails against the baseline code. When that run is
  cheap, do it and report both results.
- Try it yourself prefers a path that changes nothing, such as a read-only
  command, a page view or a dry run. If the only way to see the change also
  changes data or state, say so before that step. If the path needs access or
  data that the person does not have, give the test command as a second way.
- Decided for you is the section that stops the person from approving a change
  that they did not see. Every choice that the person did not ask for goes
  here, however small it seemed during the work.
- Likely questions: give two or three. Typical ones are why not the obvious
  alternative, how we know that it works, what happens when it fails, and what
  it costs to run.

## Step 4: Deliver it

Put the briefing in the reply. When the person asks for a file to share, write
the file where they say. If they want it in the repository and name no place,
propose `docs/briefings/YYYY-MM-DD-<topic>.md`. Tell them that a briefing is a
dated snapshot and that nobody will keep it current.

A briefing holds facts that last: the decision, the rejected options, and what
was verified. Those facts belong in the documents of the project. When
`iteration-log` is installed, run it before the briefing. It records
those facts in `CHANGELOG.md` and `docs/status.md`, and the briefing then lists
those documents among the changed files. Both skills use the same facts, so
collect the facts once.

When the person commits, `preflight` proposes the commit message. Its
subject and body are a short form of the What and Why of this briefing.

## Make it run every time

A skill runs when its description matches the moment. At the end of a long
session, that match is easy to miss. Every session reads the `AGENTS.md` of
the project, so one rule line there makes the briefing run every time:

```markdown
- At the end of every task that changed code or behavior, brief the person
  with `change-briefing` before saying that the work is done.
```

`project-setup` allows a line like this for a convention that applies
when nobody asks for it. If the line is missing, offer to add it. `AGENTS.md`
belongs to the team, so show the line and wait for the person to agree before
you write it.

## Do not

- Do not write "works", "fixed" or "tested" unless something that you ran
  showed it. A claim that you did not check is inferred, and the briefing says
  so.
- Do not leave "Not checked" empty unless every path that the change touches
  was exercised. An empty section is a claim too.
- Do not hide a failed attempt. If the approach changed during the work, say
  in one line what was tried first and why it was dropped.
- Do not pad. Write no praise, no words such as "robust", "seamless" or
  "production-ready", and no line-by-line retelling of the code.
- Do not describe a file whose diff you did not read.

`references/example.md` holds a complete briefing for a small feature.

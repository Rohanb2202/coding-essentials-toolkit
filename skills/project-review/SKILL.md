---
name: project-review
description: Review a whole internal project or repository — is it solving the right problem (including whether an LLM or agent-first approach would solve it differently), are its modules and abstractions sound and does the structure make change cheap, can a newcomer or an LLM agent understand and work on it from the repository alone, is the code and its test suite trustworthy, and is the work done in a healthy way — as a full staged review (the default) or a quick one, with Mermaid diagrams of the module structure and a written report per stage in docs/review/. Use when someone says "review this project", "project review", "quick project review", "review this repo", "audit this repo", "is this project in good shape", "are we solving the right problem", or picks up a repository to assess. Static by default and read-only, it changes nothing in the project except the review files and runs project code only if the owner allows it.
---

# Project Review

A staged, evidence-based review of a project. Each stage follows one loop —
**announce, do, show, record** — so the reader knows what is about to happen,
sees the result at once, and ends with a written trail in `docs/review/`.

The stages are organised by the question they answer, so that different
readers can go straight to theirs:

| Stage | Question | Mainly read by |
|---|---|---|
| 1 Premise | Is this the right problem, and is it solved the right way today? Where does it stand? | sponsor, owner |
| 2 Structure | Are the modules and abstractions right, and does the structure make change cheap? | owner, newcomer |
| 3 Legibility | Can a newcomer or an LLM agent understand and work on it from the repository alone? | newcomer, agent, owner |
| 4 Quality | Can the code and its tests be trusted? | owner, maintainer |
| 5 Practice | Is the project kept in order, and is the work done in a way that can deliver? | owner, sponsor |
| 6 Operations | Can it be deployed, updated, moved, recovered? (optional) | operator |

Stages 1–3 are carried out with `system-health` (its Step 5 for the
right-problem view, Step 6 for structure and diagrams, Step 7 for legibility,
Steps 2–3 for drift and dead code), Stage 4 with `two-pass-code-review`, and
Stage 6 with `acceptance-walk`. Call them in report-only mode, with
the mode, output path and execution boundary this review was given, and skip
`system-health` Step 4 (this review runs the code review itself in
Stage 4) and Step 8. Their method is theirs; this skill adds the order, the
reporting, and the stages they do not cover (status, hygiene, practice). If one
is not installed, do a lighter version yourself and say so in the file.

Their labels map onto this review's like this:

| This review | `two-pass-code-review` | `system-health` |
|---|---|---|
| high | Must | HIGH |
| medium | Should | MED |
| low | Consider | LOW |
| can-fix-now | Apply | `[REMOVE]`, fixes it would have made |
| needs-decision | Decide | `[FLAG]`, Requires discussion |
| needs-access | Escalate | Escalate |
| verdict: continue / reshape / rethink | it is fine / plan the work / stop and decide | — |

## Ground rules (these govern every stage)

**Read-only and distrustful of narrative.** A README, a status file or a green
badge is a claim, not evidence. Every finding names the file, command or URL behind it.
Anything that could not be checked is listed as *not verified*, never assumed
fine.

**Static by default.** Most reviews cannot run the code, and the review is
valid without doing so. Settle at Stage 0 whether anything may be run
(tests, build, containers, the application): take the answer from the caller
or the user, asking once only if nobody has said. Record it in
`00-index.md`; every later stage obeys it. If the answer is no or unclear,
read the code, tests, CI configuration and any existing coverage report
instead, and mark whatever only a run could show as *not verified*. When
running is allowed, only run commands the project documents, preferably in a
fresh scratch clone, and only for a repository the owner says is trusted.

Where a delegated skill would run something to confirm a finding, record the
finding as *inferred* and name the check that would confirm it.

**Never:** delete or prune branches, edit project files other than the review
files, push, comment on issues or PRs, change GitHub settings, or run
install/build/run commands without the permission above. Recommend; let the
owner act.

**Internal and private.** These projects are not published. Do not check
licence, public topics, badges or other public-facing metadata. Do check what
a private project still needs: where the source lives, secrets, who can
restore and release it.

**Layouts are free; information is not.** Projects solve different problems
and may be laid out differently. Do not mark a deviation from the
`project-setup` standard as a finding unless it causes one of the failures below. But insist
on the information a newcomer and an agent need (Stage 3): it can live
anywhere, it must exist, be findable from the entry documents, and be
current.

**Facts and opinion.** Stages 1, 2, 5 and parts of 3 call for judgement. Mark
every opinion *(opinion)* and put the measurement or file it rests on right
next to it. Measure first, then say what you make of it. Do not praise or
blame people; describe the practice and its effect.

**Do not compare** with repositories you have not read.

**Weigh severity against the project's own stated threat model and premise**
(for example "assume inexpertise, not malice"). Say when a finding is serious
only outside that premise.

**Leave generated files out of size and churn tables** (generated clients,
schemas, lock files, snapshots, anything the project names as generated) and
say that you did.

**Quote the project's own admissions** ("operations-ready: no" in its status
page) as evidence, labelled as the project's claim, instead of re-deriving them.

---

## The loop (every stage)

1. **Announce.** In a few lines: what this stage will do, which files and
   commands it will use, what it will not do.
2. **Do.** Run the checks, recording the file, command or URL behind each
   finding.
3. **Show.** Present the result in chat now (in a non-interactive run, put it
   in the stage's file and skip the chat step): a short table or list, then the
   finding block for anything notable. Do not hold results until the end.
4. **Record.** Write the stage file, update `00-index.md` (including the
   resume state), and say which file was written.
5. **Continue** unless a decision is needed. If so, stop and ask one specific
   question. The user can say "stop", "skip stage N" or "go deeper on X" at
   any point.

## Quick and full

Settle at Stage 0 which one is wanted (given by the caller, else asked once);
the default is full.

- **Quick** (about half an hour of work, a summary of roughly two to three
  pages; length is a guide, not a limit): Stages 1–5 at sampling depth, as in the table below. Skip Stage 6.
  Write only `00-index.md` and `99-summary.md`; findings go straight into the
  summary register, grouped by stage, and a finding may be a single line.

  | Stage | Quick does | Quick leaves out |
  |---|---|---|
  | 1 | purpose, status, `system-health` Step 5 headline | full requirement-opportunity pass |
  | 2 | Step 6 module diagram, abstractions at a glance, drift on the `AGENTS.md` map | change-cost measurement, dead-code search |
  | 3 | Step 7 ten-item matrix, one task trace | issues-versus-code beyond a sample |
  | 4 | `two-pass-code-review` short mode on the riskiest files, tests by count and shape | coverage and dependency detail |
  | 5 | secrets, branches, CI, and a pace headline (commits per month, active days, longest gap, authors, share with a body, issue median and 90th percentile, if the project uses issues) | history split, changelog, decisions, board |

  A short mode of a delegated skill that skips a step the table needs (the
  diagram, for example) does it anyway when this review asks.
- **Full:** every stage as described, one file per stage.

A quick review ends by offering the full review, or a deeper pass on any one
stage.

---

## Finding format

Use this for every notable finding, in chat and in the files:

```
### F<stage>.<n> <short title>        [severity] [action]
<What is wrong or missing, and the evidence: file:line, command or URL.>
Fix: <one concrete next step.>
Not verified: <only if something could not be confirmed, and why.>
```

One to three lines per finding below the heading, in every mode (what and
where; the fix; *Not verified* if it applies; fold *Not verified* into the fix
line when space is short). Add
the project's own claim only when the finding is the gap between claim and
delivery. A finding that needs more is two findings or a note in the stage
file, not a longer finding.

- **Severity:** `high` (blocks use, leaks something, or misleads people),
  `medium` (will cause trouble soon), `low` (untidy).
- **Action:** `can-fix-now` (a small change by the owner), `needs-decision`
  (a choice only the owner can make), `needs-access` (needs permissions or
  information the reviewer lacks).

Write *Not verified* whenever something could not be confirmed; leave it out
when everything was.

Every item a stage reports as a problem gets an ID in its stage, including
dead-code, drift and hygiene items from the delegated skills. Real strengths
(strong tests, clean boundaries) are listed in a short *Strengths* list in the
stage file and the summary, with the same file or command as evidence. "Missing" means
absent, or present with no way to tell whether it holds; present but weak is
`medium` at most.

---

## Review files

**Location:** `docs/review/` if the project has `docs/`; otherwise `review/`
at the top level. Create it if missing and tell the user which you chose.

| File | Content |
|---|---|
| `00-index.md` | Project, repo URL, commit reviewed, date, mode (quick/full), scope, execution boundary, stage checklist with links, **resume state** (stages done, open questions, constraints) |
| `01-premise-and-status.md` | Stage 1 |
| `02-structure.md` | Stage 2, with the diagrams |
| `03-legibility.md` | Stage 3 |
| `04-quality.md` | Stage 4 |
| `05-practice.md` | Stage 5 |
| `06-operations.md` | Stage 6 (only if run) |
| `99-summary.md` | Verdict, reading paths, findings register, next steps |

Each file starts with the stage name, date, commit SHA (or "not a git
repository"), and what was in and out of scope; then findings; then a short
"What I did not check" list. The resume state lets a new session continue from
the index with no recap — keep it current after every stage.

**Re-runs** read the previous register first (if the commit is unchanged,
re-verify each finding by its command instead of re-deriving it; a previous
quick review has only the index and summary to overwrite) and end the summary with a delta:
findings fixed, still open, new, and any that got worse. They overwrite the
stage files; the date and SHA in the header say
which review each holds. If the project is not under git, move the old files
to `review/archive/<date>/` first. Never delete a previous review without
saying so.

Write for someone who was not in the conversation: plain English, no "as
discussed above". Follow `doc-writing`.

---

## Stage 0 — Set up and orient

**Do**
- Confirm the target path and whether it is a git repository (top level,
  HEAD, remotes). If there is a GitHub remote, check whether `gh` is
  authenticated; if not, GitHub-side checks become *not verified*.
- Note languages, size and top-level layout.
- Ask, only for what is not already stated, in one message: quick or full;
  whole repo or one package; may anything be run; is the repo trusted. If the
  caller supplied the settings, or nobody can answer (a non-interactive run),
  take them as given or use the defaults (full, whole repo, nothing run) and
  record in `00-index.md` which were given and which assumed.
- Create the folder and `00-index.md`.

**Show:** a five-line project card (path, remote, commit, languages, scope)
and the choices made.

---

## Stage 1 — Premise and status

Goal: is this the right problem, solved the right way for today, and where
does it stand?

**Do — purpose and status (facts)**
- State the purpose and the "why" in two sentences from the vision or README.
  If you cannot, that is a finding.
- Status: separate what the documents say (status page, changelog, tags) from
  what activity shows (recent commits and PRs). Who uses it, and how you know
  (deployments, reporters, downloads); say so if there is no evidence of use.
  Judge how current the status documents are here, once; later stages cite it.
  Compare a document's header date with the last commit that touched it.
- Scope: what is in, what is explicitly out, any area unrelated to the vision.
- What next: is there a credible next step and is anyone on it?

**Do — the right problem (opinion, with evidence).** Run `system-health`
Step 5: what problem each major capability solves and for whom, which design
assumptions predate LLMs and agents, what an agent-first version would look
like, and where plain code is still right. Conclude with a verdict as a
recommendation, not a decision: **continue / reshape / rethink / pause / merge
into something else / retire**, with the evidence behind it.

**Show:** purpose, status, scope, next, and the right-problem view, each
labelled fact or opinion.
**Record:** `01-premise-and-status.md`.

---

## Stage 2 — Structure and abstractions

Goal: are the modules and abstractions right, and does the structure make
change cheap?

**Do.** Run `system-health` Step 6 (structure and abstractions,
diagrams, change cost) and Steps 2–3 (drift and dead code). Put the Mermaid
diagrams and their derivation notes in `02-structure.md`, and fold the findings
into the common format.

**Show:** the diagrams, then findings ranked by severity.
**Record:** `02-structure.md`.

---

## Stage 3 — Legibility: newcomer and agent

Goal: can a stranger, human or LLM, learn what this is, how it is built and
what to do next, from the repository alone?

**Do.** Run `system-health` Step 7: the ten required items (present,
findable, current), the stranger test, agent-readiness with its task trace, and
the issues-versus-code check. The project's layout is free; the information is
not. Fold the findings into the common format, and carry the headline into the
summary: could an agent complete a non-trivial task end to end — yes, partly, or
no.

**Show:** the ten-item matrix (present / findable / current), the stranger
test result, and the agent-readiness verdict, then findings.
**Record:** `03-legibility.md`.

---

## Stage 4 — Quality: code and tests

**Do**
- Choose a sample and say how: entry points; anything handling auth, input,
  money or deletion; the most-changed files; anything without tests. Invoke
  `two-pass-code-review` on it in report-only mode (short mode for the quick
  review, long for the full one, honouring the execution boundary) and fold its
  findings into the common format.
  List exactly which files were reviewed and which were not.
- Tests, read statically: which modules have tests and which do not; for the
  important behaviours, is there a test that could fail (look at what it
  asserts and what it fakes — a test that mocks the thing under test, or
  asserts nothing, cannot fail); what is important and untested.
- Coverage: use an existing report or CI configuration if there is one and
  quote its figure and date; do not invent a number. Say whether coverage is
  the right question here — for a data project or glue script it may not be.
- Only if running is allowed: run the project's own gate and the tests, and
  record the result.
- Dependencies: outdated, unmaintained, or custom code where a standard tool
  would do.

**Show:** findings ranked by severity.
**Record:** `04-quality.md`.

---

## Stage 5 — Practice: hygiene and how the work is done

Goal: is the project kept in order, and is the way it is worked on able to
deliver the next step? Measure first; labelled opinion follows.

**Do — hygiene**
- Location: is the source in the organisation's GitHub, not only on a laptop?
- Assets and secrets: large binaries, datasets, build output, `.env` files,
  local tool state, credentials in the tree. Scan history as well as the
  tree (`gitleaks` or `trufflehog` if installed, else targeted `git log -S`
  or `-G`; say plainly that a pattern search is thinner than a real scan).
  Never print a secret value; give the file, commit and kind only.
- Branches: list with last-commit date, author and merged status; flag
  merged-but-not-deleted, stale, long-divergent, and ownerless. Report only.
  Branches are listed once, here; `system-health` Step 3 points to
  this list.
- GitHub (needs `gh`): default branch; open PRs by age and size; CI exists,
  is green on the default branch, and runs the same gate as the local one;
  who can release — how many people could restore and ship this? Branch
  protection is not checked: the org does not use it. If the API refuses
  anything else, record *not verified: API refused*, not "absent".

**Do — development practice (a command behind every number)**
- **Pace.** Commits per week and month over the project's life, then the last
  8–12 weeks in detail: active days, longest gap, who commits, whether the
  team shrank. Compare with any dated ledger: work described on days with no
  commits may have sat unpushed. A quiet `git log` is not proof of inactivity.
- **History quality.** Subject and body quality, links to issues, reverts and
  WIP, commit size mix, merge style. Split figures at any visible change of
  practice and compare before and after; quote a few real subjects.
- **Changelog and releases.** Exists, versioned, matches tags and the version
  in the build manifest, records what was rejected.
- **Decisions.** Where recorded, with reason, owner and date; reversals
  recorded as reversals; log current (compare its newest entry with decisions
  mentioned in later notes). Who holds decision rights.
- **Project management.** Plan and state counts; milestones or a release
  target; work in progress; issue lifecycle (median and 90th percentile days
  to close, age of open ones); the project board if any (`gh project` needs
  the `read:project` scope; otherwise *not verified*).
- **How development is done.** One person or a team; use of agents and their
  roles; gates (spec, tests first, review, sign-off); amount of ceremony
  against what ships; rules the history breaks.

**Show:** a table of measures, findings, then a scorecard with a rating per
area (strong / adequate / weak), headed *(opinion)*.
**Record:** `05-practice.md`, opening with a one-paragraph overall view.

---

## Stage 6 — Operations (optional)

Run only when the project is deployed or about to be, and the user agrees.
Follow `acceptance-walk`: deploy from nothing, update and roll back,
read the running version, add and remove a user, back up and restore, move to
another machine.

Without a safe environment, do a desk review: list each drill as *not
walked*, say what a real walk would need, and give an order. Never guess.

**Record:** `06-operations.md`.

---

## Stage 7 — Verdict and summary

**Do**
- Recount first. Recompute every figure quoted in the stage files (counts,
  dates, sizes, line references; line numbers are the commonest error) by a
  second command or method, check mechanically that every finding ID in the
  stage files appears in the register, and recompute the summary's counts by
  severity and action from the register. Wrong numbers are the most common
  defect in a review. Counting commands differ by platform (macOS `grep -E`
  lacks `\b` and `\s`); distrust a surprising zero. Use `[[:space:]]` and `[[:<:]]` style classes, or
  `grep -P` where available, in place of `\s` and `\b`.
- Put the goals next to the delivery: for each stage, what was asked, what
  was checked, what remains *not verified*. List every unverified item as an
  open item.
- Rank all findings (high first), grouped by action: `can-fix-now`,
  `needs-decision`, `needs-access`.
- Restate the Stage 1 verdict, updated by later evidence, including whether
  the way of working (Stage 5) can deliver the next step.
- Propose at most seven next steps for the owner.

**`99-summary.md` opens with reading paths**, so each reader starts in the
right place:

| Reader | Start with |
|---|---|
| Sponsor | Verdict, Stage 1 (premise and right-problem view), Stage 5 scorecard |
| Owner | Findings register, then `can-fix-now` and `needs-decision` items |
| Newcomer | Stage 2 diagrams, Stage 3 information matrix |
| Agent or its configurer | Stage 3 agent-readiness, Stage 4 test findings |

**Show:** the summary in chat, in full but short, with links to each file.
**Record:** `99-summary.md`; update `00-index.md` with final status.

End by saying what was not reviewed and offering, as options, a deeper pass
on any stage. Do not change the project; the owner decides.

---

## Self-check before Stage 7

- [ ] Every stage was announced before it ran and its result shown in chat (or, in a non-interactive run, written to its file)
- [ ] The execution boundary was settled at Stage 0 and obeyed everywhere
- [ ] Every file written (the index and summary, in quick mode) starts with date and commit SHA
- [ ] Every finding names its evidence (file, command or URL) and is one to three lines
- [ ] Nothing is stated as fact that was only read from a README
- [ ] Every opinion is labelled and has a measurement or file beside it
- [ ] Every figure was recomputed a second way; IDs and summary counts checked against the register
- [ ] Strengths are listed with evidence, not only problems
- [ ] Diagrams were derived from the code, with the method stated
- [ ] No secret values appear in any file
- [ ] No project file other than the review files was modified
- [ ] Unverified items are in the summary, not hidden

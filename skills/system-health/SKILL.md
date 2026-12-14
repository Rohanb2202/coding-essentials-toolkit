---
name: system-health
description: Periodic whole-system audit for vision alignment, whether it is the right problem to solve today (including an agent-first view), drift, dead code, structure and abstractions with Mermaid diagrams, whether a newcomer or an LLM agent can understand it from the repository alone, simplification opportunities, and consistency. Explicitly invoked — not context-triggered. Run after a major feature lands, before a release, or whenever the system feels like it has accumulated weight. Reads the full system (long mode, the default) or a quick pass (short mode), surfaces issues in priority order, fixes what it can and leaves status.md and the AGENTS.md map accurate, or with report-only writes its findings to a file and changes nothing.
---

# System Health

A periodic checkpoint for the whole system. Not a pre-commit gate. A deliberate
audit that asks: does the system reflect our current understanding, and is it as
simple as it could be? It *delegates* the code-quality half to
`two-pass-code-review` (Step 4) and owns what that skill cannot see — vision,
drift, history, and time.

**When to run:**
- After a major feature lands
- Before a release
- Whenever the system feels heavy — too many special cases, too many layers, too much code for what it does
- Periodically (monthly or each sprint) as maintenance

**Posture:** simplification-biased. Complexity has a cost. Every line of code is a liability. The goal is a system that is exactly as complex as the problem requires — no more.

---

## Mode, action, output

Four settings change how an audit runs. With none given, this is a long audit
that fixes what it safely can and leaves `status.md` and the map accurate, as
before, now with Steps 5 to 7 added (the right problem, structure, legibility),
which only report.

**Mode.** *Long* (the default) runs every step. *Short* is a health check, for
a monthly look or a first pass: Step 1, the vision check and the `AGENTS.md`
map from Step 2, the top drift and dead-code items, the headline of Step 5,
and the information matrix of Step 7; skip Steps 4 and 6 and the rest. It fits
on a page. If a short pass finds more than a couple of HIGH items, say that a
long audit is warranted rather than stretching the short one.

**Action.** *Fix* (the default when this skill is run on its own) applies what
the steps below allow. *Report only* edits nothing: wherever a step says to
fix, remove, update or sync, list it instead, and skip Step 8's updates.

**Steps 5 to 7 recommend, never write.** Even when fixing, they do not
create or rewrite documents or restructure code: they report what to write,
where to link it, and what to change. Step 8's sync of `status.md` and the
map is the only documentation they feed.

**Brevity.** One to three lines per finding, in every mode: what, where
(file or command), what to do.

**Output.** Chat by default. If given a file path, write the full report there
and show only the summary in chat.

**Execution.** This audit runs nothing by default. If the target has to be run
to answer a question, ask first; if told not to, mark the point *not verified*.

**When another skill calls this one** (for example a whole-project review), the
caller sets the mode, action and output, may skip Step 4 if it reviews code
itself, and takes the findings back as they are written here, mapping the
labels to its own. State what was and was not read. Return findings only: skip
the final report block of Step 8. Asked for the module diagram (Step 6, "Draw
it") by a caller that is running a short pass, produce it even though short
mode otherwise skips Step 6.

---

## Step 1 — Orient

Read the system's context before touching anything:

- `docs/vision.md` — what is this system for? What does success look like?
- `AGENTS.md` — the map: what does the repo claim it contains?
- `docs/design.md` — what decisions have been made and why?
- `docs/mental-model.md` (if the project has one) — core concepts and invariants
- `docs/status.md` — what is the current state?

Then read the codebase structure: list packages, modules, and entry points. Read recent `git log` — last 2–4 weeks of commits — to understand what has changed.

Do not start diagnosing until you have oriented. Symptoms are only meaningful in context.

---

## Step 2 — Drift Audit

Check whether the docs, design, and code are consistent with each other. Drift is the gap between what is written and what is true.

**System vs vision — the first question:**
- Does what's built still serve `vision.md`? Building the wrong thing
  efficiently is a drift no other check below will catch.
- The success criteria: measurably closer, stalled, or quietly abandoned?
- Has an exit criterion fired? Say so plainly — that is a finding, not a
  failure of the audit.
- If the *mission* changed rather than the system, don't patch docs — route
  to a deliberate vision revision (the `vision` skill).

**Docs vs docs:**
- Does `design.md` reflect `mental-model.md` (where one exists)? Are the core concepts still the same?
- Does `status.md` reflect the current state of the system, or is it from a previous phase?
- Are there decisions in `design.md` whose recorded consequences are no longer accurate?

**Docs vs code:**
- Does the module structure match the Shape section of `design.md`?
- Are there modules, concepts, or layers in the code that are not mentioned in `design.md` or `mental-model.md`?
- Are there modules in `design.md` that no longer exist in the code?
- Does the public surface (exports from `index.ts` / `__init__.py`) match the contracts `design.md`'s Shape section says are exposed?
- Is the "Not doing" section of `design.md` still accurate, or have some of those things been done?
- **AGENTS.md map:** does every entry match the actual layout, is every
  module a newcomer would wonder about present, and is the file a size a
  reader and an agent will actually take in (around 60 lines is a good aim; a
  dense, current map that is longer is not drift)? A stale map actively misleads every agent
  session — treat map drift as HIGH.
- **Docs tier vs reality, both directions:** a non-trivial system missing a
  doc it has earned (no `design.md`), and stub padding — doc files that
  exist but were never filled in. Empty stubs teach readers the docs lie;
  fill them or remove them.
- **Half-migrated skills convention:** `.claude/skills/`/`.agents/skills/`
  present but not gitignored (stale, pre-`skills-lock.json` convention),
  or gitignored with no `skills-lock.json` committed (skills installed
  locally but never recorded — the next clone gets nothing). Either is a
  drift finding, not a style nit — a fresh clone silently ends up with no
  skills.

**Report drift clearly:**

```
Drift found:
  [HIGH] design.md describes a CacheLayer — no such module exists in code
  [HIGH] BatchProcessor is in code but not mentioned in design.md
  [MED]  status.md says "authentication is pending" — auth module is complete
  [LOW]  mental-model.md references "jobs" — code uses "tasks" throughout
```

Fix documentation drift in the same pass (report only: list it instead). Update `design.md`, `mental-model.md`, `status.md` to match reality. If a structural decision changed, add a new ADR entry with `Status: Supersedes <previous>`.

---

## Step 3 — Dead Code and Changed Assumptions

Find code that exists for assumptions that are no longer true.

**What to look for:**
- Code that handles a case no longer possible given the current design
- Abstraction layers whose only consumer is dead
- Feature flags, toggles, or conditional branches for features that shipped or were cut
- Compatibility shims for an integration that was removed
- Fallback paths for a failure mode the system no longer encounters
- Data transformations for a format no longer used

**Chesterton's Fence:** before removing anything, understand why it was there. Check git history and commit messages for the code in question. If the reason is not clear, ask:
> *"This code handles X. I cannot find a current path that needs it. Do you know if X is still possible in the system?"*

If the assumption is clearly gone, remove the code (report only: list it as `[REMOVE]` and leave it). If uncertain, flag it:

```
Dead code candidates:
  [REMOVE] src/core/csv_fallback.ts — CSV import was removed in commit abc123
  [REMOVE] legacy_auth_adapter.ts — third-party auth replaced 3 months ago
  [FLAG]   src/core/retry_queue.ts — unclear if async retry path is still reachable
```

Do not remove flagged items without confirmation.

**Stale branches are dead code too** (a caller that lists branches itself, as a
whole-project review does, passes that list in and this step points to it).
Run `git branch -a`. Merged branches →
delete. Unmerged branches older than a week → the `ship` doctrine applies:
ship it, split it, or delete it — flag which one fits. This audit is the
only place branch hygiene gets checked periodically; don't skip it.

---

## Step 4 — Code review, whole-system

Do not re-derive code-quality checks here. `two-pass-code-review` owns them —
fit, structure, boundaries, breakage, and quality — and it takes a path as a
target.

Run it against the repository root as a standing review, passing on the
action and the execution boundary you were given (a long audit runs it in
long mode; on a large repository a sampled short pass is better than a thin
long one, and the report says so). Then:

Every finding it returns carries a disposition. Route by that, not by pass:

- **Apply** — local and reversible. This audit is allowed to fix them; do so
  (report only: list them under what would be applied).
- **Decide** — carry into this report under *Requires discussion*. Structural
  changes are decisions, not fixes.
- **Escalate** — needs access or authority you do not have here: a credential to
  rotate, history to purge, infrastructure to change. Put these at the top of the
  report with the action and the person who has to take it. Never attempt them.

The division of labour, and the test for anything added later: **if a check can
be answered from the code alone, it belongs to code-review. If it needs git
history, the docs, or the passage of time, it belongs here.**

(This delegation is sound because both skills ship in this toolkit. If they are
ever installed apart, revisit it.)

---

## Step 5 — Requirement Opportunities, and is it the right problem?

This is the most valuable and most neglected part of a health check. Label
what follows as opinion, with the file or measurement it rests on beside it.

**Is it the right problem, solved the right way for today?** Designs fixed
before capable LLMs and agents existed often carry assumptions that no longer
hold: that a person performs this step, that every rule must be written out as
code, that inputs must be structured up front, that every case must be
anticipated, that users need a form or a dashboard instead of a conversation.
For each major capability ask:

- What problem does it solve, and for whom? Is it still a problem, or has it
  changed or gone away?
- Which assumptions in the design are now weak? What would it look like if an
  LLM or agent did the judgement-heavy part and plain code did the rest?
- Could it be *agent-first*: operated, extended or used by agents through
  well-described tools and interfaces, not only by people?
- Where is plain code still right — determinism, audit, cost, latency,
  safety? Do not recommend an LLM for its own sake.

State the result as a recommendation with its evidence: keep, reshape,
rethink, merge into something else, or retire.

**Requirement opportunities.**

Sometimes complexity in the code is not a code problem — it is a requirements mismatch. A small change in what the system is required to do can eliminate a large amount of code. (This is the post-hoc twin of `design-doc`'s bend-the-requirement lens — the same question, asked of code that already exists.)

**Scope — keep this distinct.** `two-pass-code-review`'s Fit check asks whether a
*change* was larger than its ticket. This asks whether a *subsystem* is larger
than its actual usage — which the code cannot answer, because it depends on who
really calls it and how often. Same lens, different scale, different evidence.

Look for:
- A translation layer that exists only to handle one edge case — would relaxing or removing that edge case allow deletion of the whole layer?
- A compatibility mode used by a small minority of callers — what if we migrated those callers instead of maintaining the compatibility?
- A complex flow that only exists because the system supports a feature that few or no users are using
- An abstraction maintained for a future that has not arrived and may not

When you find one, surface it clearly and frame it as a trade-off, not a mandate:

```
Requirement opportunity:
  The DataSource abstraction (src/core/data_source.ts) exists to support
  both PostgreSQL and SQLite. SQLite is only used in local development —
  production has always been PostgreSQL.

  If we standardized on PostgreSQL and used Docker for local dev,
  we could remove the abstraction entirely (~400 lines) and simplify
  five downstream modules.

  Trade-off: local dev setup becomes slightly heavier. Developer experience
  currently works without Docker.

  Worth discussing before the next release?
```

Do not act on requirement opportunities without confirmation. They are observations, not decisions.

---

## Step 6 — Structure and abstractions

Are the modules and abstractions right, and does the structure make change
cheap? Build the picture from the code, not the documents.

**Draw it.** Inventory the modules from directories, packages, build files and
imports, and work out what each is for and what depends on what. Draw it in
Mermaid:
- One diagram per concern, small enough to read (about fifteen nodes; group
  the rest into named subgraphs). Typically a *module map*, a *dependency
  direction* view if layers matter, and one or two *main flows* (a request, a
  pipeline run, a job) as a flowchart or sequence diagram.
- Under each diagram say how it was derived and what it leaves out. Mark any
  edge you inferred and could not confirm.
- Compare with the `AGENTS.md` map and `design.md`. A disagreement is a drift
  finding for Step 2.

**Judge the abstractions** *(opinion, with evidence)*:
- Do the boundaries and names match the concepts of the domain, or the history
  of how the code grew?
- Look for a module that knows too much, layers that only forward calls, the
  same idea built several times, generality never used, concepts with no home,
  leaky boundaries, dependency cycles.
- Are we losing opportunities? Where would a better abstraction or a standard
  tool (`dependency-choice`) make a part simpler, smaller or
  reusable, or turn a family of near-copies into one thing?

**Measure change cost.** Sample the last ten or so meaningful changes: how
many modules did each touch, and could the map have predicted them? From
history, find modules that change together without being neighbours; that is
a hidden coupling. Then take two or three changes the project will face next
(from its backlog) and trace, from the structure alone, where each would go and
what else it would disturb. Without git history, say *not verified*.

---

## Step 7 — Legibility: newcomer and agent

Can a stranger, human or LLM, learn what this is, how it is built and what to
do next, from the repository alone? Layouts may differ between projects. The
information may not be missing.

**Required information.** It may live anywhere, in any form. For each item
record **present**, **findable** (the README, `AGENTS.md`, `CLAUDE.md` or
equivalent leads to it) and **current** (it matches the code):

1. Why the project exists, for whom, and when it is done or should be stopped.
2. Success criteria, each with the test, metric or demo that shows it is met.
3. What is being worked on now, next, and what is blocked.
4. Where it stands today.
5. What is where: the module or feature map.
6. The design: the big picture, and decisions with the options rejected.
7. How a given feature is designed, and where it is implemented and tested.
8. What changed and what was rejected, over time.
9. How to set up, build, test, run, update, back up and move it.
10. The conventions and rules an agent must follow.

Missing or unfindable information is a finding whose fix says what to write and
where to link it. Items 1 and 2 missing is HIGH, whatever the layout. A
different layout is not a finding unless it causes one of these failures.

**The stranger test.** Before reading any code, answer the ten items using only
what the entry documents lead to, in the order a newcomer would follow them.
A reviewer who has already read the repository cannot do this blind: say so
and label the result a re-walk, or hand it to a reader who has not seen the code.
Record each that needed a search, a guess or a person. If the project keeps its
design elsewhere than `docs/design.md` (plans, a how-it-works page), say so and
map it; that is not a missing document.

**Agent-readiness.** Read the repository as an agent that cannot ask anyone:
- Is everything it needs inside the repository, or does knowledge live in
  chat, issues, personal drives or people's heads?
- Does the entry file say what the code cannot — how to run the right checks,
  what is expensive, what must not be touched, what is generated — and not
  restate the README or give generic advice? Is it short enough to be read?
- Is there a fast, local way to check its own work, and is it documented? Is
  a rule that must always hold enforced by a test, hook or permission, not
  only written in prose?
- Are modules and files sized and named so one fits in context and a search
  finds the right one? Are interfaces to other systems, configuration and
  needed credentials described?
- A task trace: take one small realistic change that crosses at least two
  modules, from the backlog if a suitable item exists and otherwise one you
  make up and name, and walk it as an agent would.
  Which files would it load, which commands would it run, where would it get
  stuck? Without running anything, say what the documents lead it to.

State the result plainly: could an agent complete a non-trivial task end to
end — yes, partly, or no — and what blocks it.

**What goes where.** The tracker is for short-lived bugs, requests and tasks.
Requirements, plans, design discussion, release notes and data records belong
in the repository, versioned with the code. Classify issues by function (a
sample if many), flag content in the wrong place and say where it belongs, and
flag knowledge needed to understand the code that lives only in issues or PR
comments. An issue closed as done whose work the code does not show is a
finding.

---

## Step 8 — Update and Sync

In report-only mode this step does not edit anything: skip the updates below,
and put the checklist summary and the details in the output file.

After the audit and fixes:

**Update `status.md`** to reflect current reality. A good `status.md` after a health check should answer:
- What is the current state of each major component?
- What is working, what is in progress, what is known-broken?
- What are the next planned changes?
- Any known limitations or constraints worth documenting?

**Verify docs are consistent:** re-read `design.md`, `mental-model.md` (if present), `status.md`, and the `AGENTS.md` map against the current code and each other. If you changed any code in this health check, update `design.md` in the same pass if any structural decisions changed.

**Check `llms.txt`:** if the public API surface changed — functions added, removed, or renamed in `index.ts` / `__init__.py` — update `llms.txt` to reflect the current API. It is consumed by LLMs and developers using this package; stale API docs are worse than none.

**Final report** — checklist summary first, then the details:

```
System Health — <date>

Summary:
  [✓] Vision — still serves it; success criteria progressing
  [✗] Drift — 2 HIGH findings (below)
  [✗] Dead code — 1 removal, 1 flagged for confirmation
  [✓] Branches — none stale
  [✓] Code review — 3 applied, 1 for discussion, 0 escalated
  [—] Requirement opportunities — none this pass
  [✓] Right problem — keep; two assumptions worth revisiting (opinion)
  [✓] Structure — diagrams drawn; one hidden coupling found
  [✗] Legibility — items 2 and 7 missing; an agent could do the task partly
  [✓] Docs synced — status.md and AGENTS.md map updated

Fixed:
  - Removed dead csv_fallback module (assumption gone since Jan)
  - Removed legacy_auth_adapter (replaced by current auth)
  - Merged three tiny utility functions into one
  - Fixed layer violation: api/handlers.ts was importing from cli/formatter.ts
  - Updated design.md: added ADR for task/job rename decision
  - Updated status.md: auth is complete, cache layer removed

Requires discussion:
  - DataSource abstraction may be removable (see Requirement Opportunities above)
  - retry_queue.ts purpose unclear — is async retry still reachable?

No action needed:
  - Public surface: looks intentional and matches design.md
  - Module boundaries: clean
  - Toolchain and dependencies: current
```

---

## What Good Looks Like

After a health check:

- Every module can be described in one phrase
- `design.md` describes what is actually built
- `status.md` reflects the current state
- There is no code for assumptions that have changed
- The layer boundaries are clean — no layer violations
- The public surface contains only what external callers need
- The simplest version of the system that solves the problem is the version that exists

- A newcomer, or an agent that cannot ask anyone, can find the ten items in Step 7 from the entry documents
- The structure lets the next likely change land in one place

The test: could a new developer read the docs and understand the code without being surprised by what they find?

In report-only mode the "Fixed" list of the final report becomes "Would fix", and nothing in the repository has changed.

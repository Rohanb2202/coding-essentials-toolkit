---
name: acceptance-walk
description: Check a program before it goes into use or production by running it as each kind of person who will use or operate it, and by doing the operations drills (add and remove people, update and roll back, read the version, deploy from nothing, move to another machine, recover from failure). Use when a feature or system is built and the tests pass, before release or handoff, or when someone asks "does it actually work", "is it ready for production", "try it as a user", or "can we operate this". Records what was done, what was not, and who accepted the risk.
---

# Acceptance Walk

Tests show that the parts work. A walk shows that the program works for the
people who use it and the people who run it. Reading code finds structure;
running it finds faults. This skill has two parts: walk the program as each
kind of user, then do the operations drills.

## How this skill works

**Calibrate to scope.** A new system gets every kind of user and every drill. A
small change gets only the users it touches. A drill that does not fit the
program is recorded as not applicable, with the reason. A library, a script,
and a batch job answer fewer drills than a service does.

**In an existing project,** use the deployment and release mechanisms already
there. If a design doc has an "Operating it" section, check each decision in it
and do not invent a different answer.

Run the walk where a failure does no harm: a copy, a test environment. Do not
run it against production data unless the person who owns that data agrees. A
command that says it only reads can still use the network and your credentials:
read what it does before you run it, and do not assume an empty home directory
or a test account isolates it.

## Part 1: Walk it as each kind of user

1. **Name the kinds of user.** Use the ones `vision.md` or the design doc
   already names. If there are none, list who runs it, who depends on its
   output, who operates it when it fails, and who extends it.
2. **Give each kind one realistic task.** Run the real program the way that
   person does: the real entry point, realistic inputs, their permissions and
   environment. Do not use a test harness.
3. **Include the unhappy paths:** a failure in the middle of the task, a
   restart, and bad input.
4. **When you find a fault,** reproduce it a second way before you report it,
   and give it a test (`testing-conventions`, when it is installed).

## Part 2: The operations drills

Each drill is something you do and record, not something you claim. The test
for every one: *a person who did not build the program can do it from the
program's own built-in help.* A drill that needs the author, tribal knowledge,
or the source code has failed.

| Drill | What you do | What it proves |
|---|---|---|
| **People** (if it has users) | Create the first admin from nothing. Add a user, change what they may do, disable them, delete them and see what happens to their data. Recover someone who is locked out. | Access is managed without editing the database by hand. |
| **Update** | Ship a change to a running instance that holds real data. Check that existing users are unaffected, or told. Roll it back. | A change is easy to push, and easy to undo. |
| **Version** | Ask a running instance for its version. Find the version at every location without logging in to each. Check that a bug report carries it. | You know what runs where. |
| **Help** | Every surface explains itself with no network: command help with examples, API documentation the program serves, guidance inside the app. Someone who has not seen the program does the first task using only that, and every question they ask is a defect in the help. | People find the answer without asking you. |
| **Support** | A user reports a bug with what you need: version, request id, what they did. The logs say what happened. A diagnose command names what is misconfigured and how to fix it. | A report becomes a fix without a back-and-forth. |
| **Failure** | Kill it in the middle of work and restart: nothing lost or duplicated. Restore from a backup. Take a dependency down and see that it says so and recovers. Check that someone would notice it is down. | A bad day is survivable. |
| **Configuration** | Change a setting without a rebuild. Rotate a secret. Start with nothing configured. Check that the whole configuration lives apart from the program, so it can be carried. | Operators can change it safely, and move it. |
| **Deploy** | On a clean machine, using only the deployment instructions, get it running and reachable. Record every step you had to guess. | Deployment is a procedure, not knowledge. |
| **Move** | Stop it on one machine, carry its configuration and data to another (a different operating system, size, or a cloud host), start it, and check it behaves the same with its data intact. The difference from running locally is settings only. | You can change machines. |
| **Retire** | Stop it cleanly. Remove an instance. Export or delete a person's data when they leave. | An ending is as easy as a start. |

**What a deployment is.** It is four things: the program (a version), its
configuration, its secrets, and its data. Each has a home. Configuration lives
apart from the program and can be kept in version control. Secrets live apart
from configuration and are never in it. Data has a backup and a restore.

**The version.** Its job is to identify the build, so that you know what runs
where and a bug report names the build it came from. It need not be a number to
match against: a project with no compatibility to negotiate still owes an
identity. A running instance reports its own version. The version is the
release tag (a package's own tag, in a monorepo) when the build was released, and otherwise the commit id it was
built from. It is stamped at build time, never typed by hand, and a build from
uncommitted changes says so. Make it reachable from the running program (a
version command, a health check, a line in the log at start) and from a bug
report. `makefile` shows how a build is stamped.

## Record what you did

One row per user task and per drill:

| Kind of user or drill | What was done | Result | Not walked: why, and who accepted it |
|---|---|---|---|

- A path you did not walk is an entry, never a blank. If you could not run it
  (no environment, no browser), say so in the last column.
- **A gap does not block production when a named person accepts the risk.**
  Write who accepted it and what the risk is. A gap nobody accepted means the
  program is not ready.
- Say who ran each row. Where you can, someone other than the author runs the
  drills, and the person who will operate the program signs off.
- End with one line: *operations-ready: yes or no*, and the open gaps.

Put the table where the next person will look: the handoff's evidence, the
status page, or the pull request.

## Nice-to-have

- **Keep the commands you used** next to the table, so the next walk repeats
  them, and run the walk again when a change touches how the program is run: a
  data migration, a new role, a new location.
- **A record of each location's version and configuration,** kept in version
  control, when the program runs in several places and you want one lookup.

## Do not

- Do not mark a drill done from reading the code or the documents. Run it.
- Do not leave the last column empty for a path you skipped.
- Do not call the program ready because the tests pass.

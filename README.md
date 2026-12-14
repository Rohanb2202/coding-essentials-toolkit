# coding-essentials-toolkit

A skill pack for AI coding agents. It makes an agent write code to one
consistent set of standards. It also makes sure that the human steps around
the code happen on every change: a vision before the work, a design before
non-trivial code, a review and a gate before each commit, a written record of
each iteration, and a briefing that tells the person what was built and how it
was checked.

The toolkit holds 28 skills in the Agent Skills format. The first table lists
the five skills that are new in this toolkit.

## What is inside

### Added by this toolkit

| Skill | What it does |
|---|---|
| `change-briefing` | After every change, explains to the person what was built and why, the components, packages and logic used, every file changed, how it was checked and what was not, what was decided on their behalf, and talking points for a manager or a team. The person can judge the work and present it without reading the code. |
| `iteration-log` | After every feature iteration, records what changed, why, what was rejected, what went well, what did not go well, and how it was verified, in `CHANGELOG.md`, `docs/status.md` and `docs/design.md`. Before the next iteration on the same feature, it reads that record back. |
| `project-plan` | Keeps `docs/plan.md`: deliverables with owners and due dates, each deviation on the day it is found, risks and dependencies with owners, and a record of real users using the system. |
| `reusable-module` | While a feature is designed or built, pinpoints the parts that can serve other use cases. Extracts a part only when it is fully reusable and closes a gap that existing components leave open, shown by a test or a documented limit. Publishes it to a public or a private registry after the person agrees. |
| `role-autopick` | Picks the working stance from each new request, and an answering style when the request asks for one, and switches to it with `role`. A role that the person chooses by name always wins. |

### The developer cycle

| Skill | What it does |
|---|---|
| `dev-cycle` | Teaches the cycle, and names the next step from the state of the project |
| `vision` | Writes `docs/vision.md`: who the project serves, its constraints, success and exit criteria |
| `design-doc` | Writes `docs/design.md`: decisions, options and consequences, before non-trivial code |
| `project-setup` | The standard repository shape: `AGENTS.md`, a README by audience, the Makefile, earned docs |
| `makefile` | The self-describing Makefile (`make help` lists every target) |
| `python-conventions` | Python rules, applied while the agent edits |
| `typescript-conventions` | TypeScript rules, applied while the agent edits |
| `cli-writing` | Command-line structure, output, help and AI-friendly design (Typer, Commander) |
| `testing-conventions` | Where a test enters the program, what it is allowed to fake, how it proves that it can fail |
| `dependency-choice` | A standard, a library or a built-in before hand-written code |
| `two-pass-code-review` | Reviews in two passes, structure and then detail. Reports what breaks first, then what is wrong in structure, then what is untidy |
| `acceptance-walk` | Runs the program as each kind of user, and does the operations drills |
| `preflight` | The gate before a commit: tests pass, and docs, Makefile and README match the code |
| `ship` | Main is always consistent: commit to main, or use a short-lived branch and squash-merge |
| `system-health` | Periodic audit: fit with the vision, drift, structure, and whether a newcomer can work from the repository |
| `project-review` | A staged review of a whole repository, with a verdict |
| `npm-publish` | Publishes a package to the public npm registry, with trusted publishing from CI |
| `pypi-publish` | Publishes a package to PyPI, with a rehearsal on TestPyPI and trusted publishing from CI |

### Writing, continuity and roles

| Skill | What it does |
|---|---|
| `doc-writing` | What a document must contain so that a reader can judge it |
| `plain-english` | Plain-English rules, in the spirit of ASD-STE100, for documents and replies |
| `handoff` | Writes `docs/handoff.md`, so that the next session or person can continue |
| `pickup` | Starts from the handoff and checks it against the repository |
| `role` | Switchable working roles: six stances (collaborator, skeptic, minimalist, architect, implementer, verifier) and three answering styles (concise, narrate, diagrams first) |

## How one change flows

```mermaid
flowchart LR
  vision["vision"] -- "docs/vision.md" --> design["design-doc"]
  design -- "docs/design.md" --> build["build, with the language,<br/>CLI and testing conventions"]
  build -- "the change" --> review["two-pass-code-review"]
  review -- "findings fixed" --> log["iteration-log"]
  log -- "CHANGELOG.md and status.md" --> brief["change-briefing"]
  brief -- "the person judges it" --> gate["preflight"]
  gate -- "a commit" --> ship["ship"]
  ship -- "main" --> health["system-health"]
  health -. "drift found" .-> design
```

`project-plan` runs beside the whole cycle, whenever a date, a risk or a real
user's result changes. `reusable-module` runs during design and build, whenever
a part can serve other use cases. `role` sets how the agent works at any
point, and `role-autopick` picks it for each new task.

## Using it

### Install into a project

With the [`skills`](https://skills.sh) CLI, from the project's root folder:

```bash
# every skill in the toolkit, for Claude Code and other agents
npx skills add Rohanb2202/coding-essentials-toolkit --skill '*' -y

# one skill
npx skills add Rohanb2202/coding-essentials-toolkit --skill change-briefing -y
```

The skills land in `.agents/skills/`, and the CLI links them into the folder of
each agent, such as `.claude/skills/` for Claude Code. It records each install
in `skills-lock.json`. Following `project-setup`, commit `skills-lock.json`,
gitignore the two skill folders, and restore the skills in a fresh clone with
`npx skills experimental_install`.

### Make the briefing and the log run every time

A skill runs when its description matches the moment, and late in a long
session the agent can miss that moment. Add these two lines to the Rules
section of the project's `AGENTS.md`, which every session reads:

```markdown
- After every feature iteration (landed, revised, fixed or abandoned), record
  it with `iteration-log` before saying that the work is done: a
  CHANGELOG.md entry, docs/status.md, and docs/design.md if a decision changed.
- At the end of every task that changed code or behavior, brief the person
  with `change-briefing` before saying that the work is done.
```

Each of the two skills offers to add its own line when the line is missing.

### Set up roles

In the project, tell the agent "set up roles here". The `role` skill reports
the changes that it wants to make to `AGENTS.md` and `.gitignore`, and makes
them after you agree. Then switch with phrases like "be my skeptic", "act as
an architect" or "keep answers short".

To let the agent pick the stance for each new task, say "auto-pick roles".
`role-autopick` adds its rule line to your own `CLAUDE.local.md`, so the pick
happens on every task, and a role that you name still wins.

## Developing it

```bash
make help   # every target
make test   # frontmatter, role components, discovery by the skills CLI
```

- A new skill goes in `skills/<name>/SKILL.md`, with no prefix. Its frontmatter
  `name` matches the folder name.
- Each meaningful change gets a `CHANGELOG.md` entry and an update to
  `docs/status.md`. This repository follows `iteration-log` itself.

The map for agents is in `AGENTS.md`. The expectations that each skill serves
are in `docs/org-expectations.md`.

## Sources

- Most of the workflow, writing, continuity and role skills began in the
  private skill registry of a software team. This toolkit adapts them for
  public use: it replaces names, branding and internal infrastructure with
  public equivalents.
- `plain-english` is a fork of `simple-english` from `aminblg/simpleenglish`,
  under the MIT license. Its license file is in its folder.

## License

MIT. See `LICENSE`.

---
name: project-setup
description: Set up a project or repository with the standard structure — monorepo layout, AGENTS.md/CLAUDE.md, audience-sectioned README, Makefile contract, and the earned-tiers docs stack. Language-agnostic; applies to TypeScript, Python, and mixed repos. Use when creating a new project or repo, adding a package to a monorepo, deciding whether something needs a new repo at all, or when someone asks to scaffold, initialise, or restructure a project. Also use to set up AGENTS.md or CLAUDE.md for an existing repo.
---

# Project Setup

A repo is set up for four outcomes, in this order:

1. **A newcomer finds their way around without a guide** — the map is at the
   front door, and every repo has the same skeleton.
2. **AI is the primary consumer; humans are the beneficiaries** — an agent
   should understand and operate the repo from AGENTS.md and the layout,
   without reading all the code. Predictability *is* the LLM feature.
3. **Automation works across every repo** — `make` is the contract; the same
   verbs do the same things everywhere.
4. **Few repos** — related things live together in a monorepo. A new repo is
   the exception, not the default.

## First question: does this need a new repo at all?

Default answer: **no — it's a package in an existing monorepo.** Create a new
repo only when one of these is true:

- **Different security boundary** — different people may access it.
- **Genuinely independent lifecycle** — it will be versioned, owned, and
  deployed by different people on a different rhythm.
- **Open-sourcing** — it leaves the private boundary entirely.

None true → find the monorepo it belongs in and add a package. When asked to
create a project, ask this question out loud before scaffolding.

## Layout

```
<repo>/
├── README.md                # front door for humans — audience-sectioned
├── AGENTS.md                # front door for agents — map + rules, ~60 lines max
├── CLAUDE.md                # one line: @AGENTS.md
├── Makefile                 # the automation contract (delegates in a monorepo)
├── docs/                    # earned tiers — see below
├── skills-lock.json         # recorded skill installs — committed
├── .claude/skills/          # project-local skills — gitignored, installed via the skills CLI
├── .agents/skills/          # same skills, cross-harness — gitignored, installed via the skills CLI
├── apps/                    # only if something is deployed: a service, a web app, a binary
│   └── <app>/               #   that composes packages
└── packages/                # everything else: libraries, tooling
    └── <package>/
        ├── README.md
        ├── Makefile
        ├── src/
        │   ├── core/    # the capability — pure logic, no I/O assumptions
        │   ├── cli/     # thin shells over core (only the ones that exist)
        │   ├── api/
        │   └── mcp/
        └── tests/
```

A package is a unit of code; an app is a thing you run or deploy. This is the
split the monorepo tools use (Turborepo's `apps/` and `packages/`, and `uv`
workspaces' `packages/`). A repo with nothing deployed has only `packages/`.
Apps depend on packages, never the reverse.

Single-package repo: the root *is* the package — same shape, no `packages/`.

Another layout is fine when `AGENTS.md` documents it: the map, and the rule for
which part may depend on which.

Everything a developer or agent is expected to edit is in the repo — AGENTS.md,
skills, prompts, config. No side channels: if editing it is part of the work,
it's in git.

Language specifics (package.json, tsconfig, pyproject.toml, src layout
details) belong to `typescript-conventions` and `python-conventions` — this
skill owns the shape that's true regardless of language.

## AGENTS.md — the agent's front door

AGENTS.md is the canonical agent-context file (the cross-tool standard —
Claude, Codex, and others all read it). CLAUDE.md contains exactly one line —
`@AGENTS.md` — so Claude Code imports it; never maintain content in both.

**Budget: ~60 lines.** It is prepended to every request; every line costs
context on every turn. The map, the rules, pointers — nothing else. If it
wants to grow, the overflow belongs in `docs/` with a pointer.

```markdown
# <repo name>

<One line: what this repo is.>

## Map

| Path | What it is |
|---|---|
| apps/<app>        | <one line> |
| packages/core     | <one line> |
| packages/cli      | <one line> |
| docs/             | vision, design, status |

## Rules

- Apps depend on packages, never the reverse. <Any other rule about which part
  may depend on which.>
- Agents may commit / push / merge: <when, or "only when asked">.
- <the few rules that matter in every session: build/test commands,
  things agents get wrong in this repo>
- <a conventions pointer, only when a skill's own triggering isn't enough —
  e.g. "Prose in docs and READMEs follows `doc-writing`.">

## Deeper

- Decisions and module contracts: docs/design.md
- Current state and TODO: docs/status.md
```

The map answers "what does each module do" for agent and human alike — one
line per entry a newcomer would wonder about. Keeping it current is part of
adding a package (and `preflight`'s docs-sync check will catch drift).

**Conventions pointers are the exception, not the pattern.** A skill with a
good description triggers on its own and needs no line here — most don't have
one and shouldn't. Spend a line only on a convention that applies when nobody
asked for it, where the skill has no moment to trigger on. Every pointer costs
context on every turn, against a 60-line budget.

## README — one front door, routed by audience

The README serves three different readers; give each a short section and a
path deeper, rather than one undifferentiated wall:

```markdown
# <name>

<What this is, in one or two sentences — the vision one-liner/analogy.>

## Using it        ← for consumers of the thing
<Install/access, one basic example. Library: an import; service: the URL/endpoint.>

## Developing it   ← for modifiers
<make install && make test. Map in AGENTS.md; decisions in docs/design.md.>

## Running it      ← for builders/deployers (only if it deploys)
<make run locally; how it's deployed. Docker targets if present.>
```

Keep it to one screen per audience. If a section needs more, it links into
`docs/` — the README routes, it doesn't lecture.

## Makefile — the contract

`make` is the single entry point for every operation, in every repo, so
automation and agents never guess. Every repo has one, and it is
**self-describing** — `make help` (the default goal) lists every target,
because every target carries a `## description`.

The standard verbs, same meaning everywhere: `help`, `install`,
`skills-install` (runs `npx skills experimental_install`), `build`, `test`, `run`
(services/apps), `clean` / `distclean`, `publish` (published packages),
`docker-build` / `docker-publish` (when a Dockerfile exists). A monorepo root
delegates to packages; content repos carry only the verbs that do real work;
`make install && make run` must work locally with no external services.

**The full Makefile treatment — the self-documenting `help` mechanism, the
verb→toolchain wiring, monorepo delegation, publish targets — is owned by the
`makefile` skill.** This skill owns only the Makefile's *place* in the
repo shape; how to write it lives there.

## docs/ — earned tiers, not a mandatory stack

A doc that exists must be worth keeping current. The tiers:

| Doc | Required when | Maintained by |
|---|---|---|
| `README.md` + `AGENTS.md` | Always — every repo | everyone; `preflight` checks |
| `vision.md` | The repo is a real system or product | `vision` skill; revised only if the mission changes |
| `design.md` | Any non-trivial system | `design-doc` skill |
| `status.md` + `CHANGELOG.md` | Anything that evolves | `preflight` keeps them honest |
| `mental-model.md` | Only when the concepts are numerous or subtle enough to earn it | `design-doc` (Step 2) |
| `llms.txt` | Published libraries only | updated when the public API changes |

**Packages inherit the root docs.** A package gets its own `docs/` only if it
is independently published (then: own README and llms.txt at minimum). Don't
stamp five stub files into every package — a stub that never fills in is
worse than absence, because it teaches readers the docs lie.

## Skills — gitignored, recorded by lock file

Project-local skills live in `.claude/skills/` and `.agents/skills/` (that's
where `npx skills add` puts them) but are **gitignored** — same pattern as
`node_modules/` or `.venv/`. What's committed is `skills-lock.json`, which
`npx skills add` writes automatically (each skill's source, its path in that
source, and a hash of its content). A fresh clone runs `make skills-install`
(`npx skills experimental_install`) before working, rather than getting skills
for free from `git clone`. `npx skills update` moves the recorded skills to
their latest versions. `-g` global installs are for personal preference, not
project conventions.

## Checklist (on creating a project or package)

Report each as `[✓]` / `[✗]`:

- [ ] New-repo question asked — and answered with a reason, not a default
- [ ] Layout is documented in AGENTS.md (the map and the dependency rule) and matches it: core + thin interfaces, tests present
- [ ] AGENTS.md exists, has the map, is under ~60 lines
- [ ] CLAUDE.md is exactly `@AGENTS.md`
- [ ] README has the audience sections that apply
- [ ] `make help` works; standard verbs present and real
- [ ] `make install && make test` succeeds from a fresh clone
- [ ] Docs tier matches what the project has earned — no stub padding
- [ ] `.claude/skills/` and `.agents/skills/` gitignored; `skills-lock.json` committed
- [ ] `make skills-install` present and runs `npx skills experimental_install`

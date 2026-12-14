# coding-essentials-toolkit

A skill pack for AI coding agents: a developer workflow with its coding
conventions, plus three skills that keep the person informed and the
project's records current.

## Map

| Path | What it is |
|---|---|
| `skills/<name>/SKILL.md` | One skill per folder. The frontmatter `name` matches the folder. |
| `skills/role/assets/` | The role switcher (`roles.py`) with its stances and answering styles |
| `tests/validate.sh` | Integrity checks (`make test`) |
| `docs/org-expectations.md` | Which skill produces the evidence for each expectation that the toolkit serves |
| `docs/status.md` | Current state, TODO, known issues |

## Rules

- Skill names carry no prefix. A name that collides with a well-known skill
  gets a distinct name instead (`two-pass-code-review`, `plain-english`).
- The toolkit is public and generic. Skills and docs name no company, internal
  host, private repository or internal tool.
- Each skill has a description that says when the skill fires. A skill refers
  to another skill by name and defers to it, and does not copy its content.
- Prose in skills and docs follows `doc-writing` and `plain-english`.
- Run `make test` after adding or renaming a skill, or changing a role
  component.
- After every meaningful change, record it with `iteration-log`: a
  `CHANGELOG.md` entry (What, Why, Rejected, Went well, Did not go well,
  Verified) and `docs/status.md`.
- Agents may commit / push / merge: only when asked.

## Deeper

- What each skill does, how to install, how a change flows: `README.md`
- The expectations that the toolkit serves, mapped to skills and evidence: `docs/org-expectations.md`
- Current state and open work: `docs/status.md`

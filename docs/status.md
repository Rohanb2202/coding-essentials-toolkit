# Status

Updated: 2026-12-14

## Current state

- 28 skills, all maintained here, with no name prefix. 5 are new in this
  toolkit: `change-briefing`, `iteration-log`, `project-plan`,
  `reusable-module` and `role-autopick`. The other 23 began in a private team
  registry, and this repository adapts them for public use.
- `npm-publish` and `pypi-publish` publish to the public registries, or to a
  private registry whose address comes from the project's configuration.
- `make test` passes, and the `skills` CLI discovers every skill.
- The repository is in git, and `main` is on GitHub at
  `Rohanb2202/coding-essentials-toolkit`, which is public.

## TODO

- Choose a license for the repository. Without one, the public repository
  gives others no clear right to use or change the skills.
- Write `docs/vision.md` with `vision`. It needs the owner's answers: who uses
  the toolkit, what they use today, the constraints, and the success and exit
  criteria.
- Route `dev-cycle` to the five new skills.
- Shorten the description of `plain-english` below 1,024 characters (see Known
  issues).
- Run `project-plan`, `iteration-log`, `reusable-module` and `role-autopick`
  on a real project, and record what was unclear.

## Known issues

- (2026-12-14) The description of `plain-english` is 1,129 characters. The
  Agent Skills format allows 1,024, so a harness that enforces the limit can
  cut or reject the skill. The `skills` CLI accepts it.
- (2026-12-14) Improvements in the private registry that most skills came from
  do not reach this repository by themselves. Each one needs a port by hand,
  without its internal names.
- (2026-12-14) `role-autopick` is not yet tried in a live session. Its
  examples table is reasoning, not a recorded run.

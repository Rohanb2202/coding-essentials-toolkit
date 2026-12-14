# Expectations, mapped to skills

This toolkit serves four expectations that a team can hold of each person who
builds software with an AI agent. A reviewer looks for evidence of each in the
repository. This page maps each expectation to the skill that produces the
evidence, and to the file where the evidence ends up.

The reason behind the whole toolkit: an LLM now writes most of the code. The
person's work is to define what to build and why, and to judge whether the
result is right. The skills below make the agent produce what the person needs
for both jobs, on every change.

## 1. Functional expertise

| Expectation | Evidence a reviewer looks for | Skill | Where the evidence is |
|---|---|---|---|
| Know who uses the system, what they use today, and what value it adds | The vision names the users, what they do, the alternatives and the value | `vision` | `docs/vision.md` |
| Explain the technical and domain basis in your own words | You explain the work in a review without notes | `change-briefing` for each change, `design-doc` for the whole | The briefing, `docs/design.md` |
| Automated tests that run with one command | The tests run | `testing-conventions`, `makefile`, `preflight` | `make test` |
| Write down a better approach as a proposal | Proposals exist in writing | `design-doc` (it questions the requirement itself), `doc-writing` | `docs/design.md`, proposal documents |

## 2. Ownership and execution

| Expectation | Evidence a reviewer looks for | Skill | Where the evidence is |
|---|---|---|---|
| A plan with deliverables and dates, and each deviation reported before the date passes | The plan is in the project, and each deviation carries the day it was found | `project-plan` | `docs/plan.md` |
| Dependencies and risks, each with an owner | The risk list has owners | `project-plan` | `docs/plan.md` |
| A real user used the delivered system, and the result is recorded | The use is recorded | `project-plan` records it, `acceptance-walk` rehearses it first | `docs/plan.md` |

## 3. AI adoption and adaptability

| Expectation | Evidence a reviewer looks for | Skill | Where the evidence is |
|---|---|---|---|
| The whole project in git: code, documents, vision, constraints, decisions | A newcomer or an agent can start from the repository alone | `project-setup`, `iteration-log`, `handoff`, `pickup`, `system-health` | `AGENTS.md`, `README.md`, `docs/` |
| A vision that states the goal, the constraints and the choices, not only the problem | The vision has the constraints and the choices | `vision`, `design-doc` | `docs/vision.md`, the Decisions in `docs/design.md` |
| A consistent main branch, and few short-lived branches | The branch list is short and current | `ship`, `system-health` | The branch list |
| Project capabilities offered as tools and skills | Tools and skills for the project are published | `reusable-module` finds them while a feature is built, `cli-writing`, `npm-publish`, `pypi-publish` | Published packages and CLIs |
| Check the AI's output against expected results, and record how | Recorded checks show how the output was verified | `change-briefing` (How it was checked), `iteration-log` (the Verified field), `two-pass-code-review` (tested, verified or inferred), `acceptance-walk` | The Verified fields in `CHANGELOG.md` |

## 4. Contribution beyond the project

| Expectation | Evidence a reviewer looks for | Skill | Where the evidence is |
|---|---|---|---|
| Publish what you learn as write-ups | Write-ups that colleagues can find | `doc-writing` for the writing | Not covered: no skill here publishes a write-up |
| Build tools and skills that other projects reuse | Tools or skills that others use | `reusable-module`, which extracts only what is fully reusable and better than what exists, and this toolkit | Packages in the public or private registries, with their gap statements, and this repository |
| Try each new practice, and report what worked and what did not | A written report on each practice | `iteration-log` covers a practice used in an iteration (Went well, Did not go well) | Partly covered: no skill writes a report on a practice by itself |
| Propose a change when a standard does not work | Proposals raised | `design-doc` for the proposal itself | Issues and pull requests where the standard lives |

## Design principle: the person's language first

When an AI operates a system on a person's behalf, the person can work at the
level of intent, not of files, forms and menus. Two skills apply this principle
to the work of an agent:

- `change-briefing` opens with what changed in the words of the problem, and
  goes into files and packages only as far as the person needs to judge the
  work.
- `cli-writing` designs command-line tools that an agent can discover and
  operate.

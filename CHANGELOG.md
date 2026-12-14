# Changelog

## 2026-12-14: license: MIT

**What:** The repository has an MIT `LICENSE` file, and the README names it.
`docs/status.md` drops the license item from its TODO list.

**Why:** The owner chose MIT. Without a license, the public repository gave
others no right to use or change the skills.

**Rejected:** *Apache 2.0*: the owner asked for MIT, which matches the license
of `plain-english`.

**Went well:** `plain-english` keeps its own MIT license file, so both licenses
agree.

**Did not go well:** The first push went out without a license.

**Verified:** `make test` passes with 28 skills.

## 2026-12-14: reusable-module: who counts as a user, and when to skip the registry

**What:** Check 3 of the reuse gate now says what a user is: code that will
call the module, such as another project, another app, or another feature of
the same project, from any team. A person or a team is not a user. The agent
names each user, and points to the code that does the same job today, where it
exists. Step 1 uses the same definition. Step 5 publishes only when at least
one user is in another repository. When every user is in this repository, the
package from step 4 serves them all without a registry. The example now says
that its two users are in other repositories.

**Why:** The owner asked whether "two named users" meant users from other
teams. The skill did not say, so an agent that reads it had the same doubt.
Step 5 also published every extracted package, even one that only its own
repository uses.

**Rejected:** *Counting only users from other teams*: two features of one
project that need the same logic gain from one shared module as well.
*Publishing every extracted package*: a registry adds a release step and
versions to maintain, with no gain when every user is in the same repository.

**Went well:** The question came up while the owner reviewed the decisions,
before the first push, so the first public version carries the clear text.

**Did not go well:** The first version of the skill did not define a user, and
its step 1 listed teams as users.

**Verified:** `make test` passes with 28 skills. The prose check of the
changed files finds only the quoted trigger phrases.

## 2026-12-14: skills: role-autopick and reusable-module, and private registries

**What:** Two new skills. `role-autopick` picks the working stance from each
new request, and an answering style when the request asks for one. It reads
the description and the Restrictions section of each installed stance, so a
stance of the project competes on equal terms. It switches with the script of
`role`, says the pick and its reason in one line, and never changes the
identity or picks full intensity. A role that the person names stops it for
the session. A rule line in `CLAUDE.local.md` makes it run on every task.
`reusable-module` pinpoints the parts of a feature that can serve other use
cases, and puts each one through two gates. The reuse gate has six checks,
among them two named users besides the feature. The better-than-existing gate
needs a gap statement with tested or verified evidence. Each candidate gets one
verdict: reuse, extend, contribute, extract or keep local. An extracted package
goes out through `npm-publish` or `pypi-publish` after the person agrees. Those
two skills gained a section on private registries, whose address comes from
the configuration of the project, never from the skill.

**Why:** The owner asked for a skill that picks roles and stances from the
prompt. The owner also asked for a skill that finds reusable components while
a feature is built, and that can push them to the private npm and PyPI
registries of the organization. Such a component must be fully reusable, and
it must solve a problem that existing components do not solve.

**Rejected:** *Writing the registry addresses of the organization into the
publish skills*: the toolkit is public, so each project keeps the addresses in
its own configuration, which stays private. *A hook that classifies every
prompt with a script*: it works in one harness only, and keyword rules pick
worse than the model reading the stance descriptions. *A state file for
auto-pick*: a rule line turns it on, and the conversation holds a pin for the
session. *Letting auto-pick change the identity*: an identity takes effect
only after `/clear`, and it is a long-term choice of the person. *A second
comparison of existing options inside `reusable-module`*: `dependency-choice`
already owns that comparison. *Reasoning alone as proof that a new module is
better*: the gate needs a test, a measurement or a documented limit.

**Went well:** The Restrictions sections of the six stances already said when
each stance fits, so the pick table quotes them instead of inventing rules.
`roles.py set` worked in a project without any role setup, so auto-pick needs
no setup step before its first switch.

**Did not go well:** The first draft of the private-index sections exempted
private packages from the license. That was wrong: a private package still
declares a license, a proprietary one. Lesson: check each "does not apply"
claim against the checklist that it exempts.

**Verified:** `make test`: OK, 28 skills, and the `skills` CLI discovers all
28. The CLI flags that the new text relies on exist in the installed tools:
`uv publish --index`, `--publish-url` and the `UV_PUBLISH_*` variables,
`gh search code --owner`, and `npm whoami` against a registry. The script path
that `role-autopick` uses resolves from its folder, and `set` in a project
without roles exits 0 and writes only the personal files. Not checked: the
picks of `role-autopick` in a live session, and `reusable-module` on a real
feature (inferred: the example tables are reasoning). The private-registry
sections against a real private registry.

## 2026-12-14: toolkit: public version, no prefix and no internal infrastructure

**What:** No skill name carries a prefix any more. Two names changed further,
to avoid collisions: the code review is now `two-pass-code-review`, because
Claude Code ships a built-in `code-review`, and the writing standard is now
`plain-english`, because its MIT original is named `simple-english`. The three
role styles lost the prefix too. The 23 adapted skills are now maintained
here. Internal registries, sign-in tools, package scopes, the internal skill
installer and the name of an internal project in an example gave way to public
equivalents or neutral placeholders. `npm-publish` and `pypi-publish` now
publish to npmjs.com and pypi.org, with trusted publishing from CI.
`project-setup`, `makefile` and `system-health` now use the public `skills`
CLI and `skills-lock.json`. The role switcher writes a `roles` marker and a
`roles` output style, and it still reads the older prefixed markers. The sync
machinery (the copy list, the sync script, `make check-upstream` and
`make sync-upstream`) and the pack file are gone. `README.md`, `AGENTS.md` and
`docs/org-expectations.md` name no internal source.

**Why:** The owner wants a public toolkit, not an internal one, and no prefix
on the names. A copy that stays in step with a private registry cannot be
public: each sync brings the internal content back, and its install paths need
access that outside users do not have.

**Rejected:** *Keeping the repository private*: the owner wants it public.
*Deleting the two publish skills*, which only served internal registries: the
request said that publishing has to be public, and public-registry versions
keep the workflow complete. *The plain names `code-review` and
`simple-english`*: each collides with a skill that many users already have,
and the agent then loads the wrong one. *Keeping the sync script as a
read-only comparison*: it names the private registry and needs access to it.
*Keeping the first entry below word for word*: it named private repositories
and an internal project. Nothing was published yet, so it now uses neutral
terms.

**Went well:** A dry run of the rename script on a scratch copy listed every
prefixed name without a mapping, so the hand edits started from a complete
list. The edit script checked the count of each replacement before it wrote
anything, and all 62 counts matched on the first run. Two small changes kept
old projects working with the role switcher: a prefix match for the managed
block in `AGENTS.md`, and a substring match for the selection marker.

**Did not go well:** The first version copied internal content before anyone
decided where to publish the repository, so this second pass undid part of
the first. Lesson: settle where a toolkit is published before copying
private content into it. zsh expanded an unquoted `--include=*.md` in one
search, and the search failed. The lesson of the first entry still applies:
run such commands under `bash`.

**Verified:** `make test`: OK, 26 skills, and the `skills` CLI discovers all
26. A search of the whole repository for the organization name, its hosts, its
tools and its project names: no hits. The role switcher in two scratch
projects: a fresh setup, `set`, `status`, `list` and `clear --all` all exit 0,
and a second `refresh` leaves one managed block. In a project with the older
prefixed markers, the selection carried over and the old block was replaced,
not duplicated. An identity writes the `roles` output style, and
`clear --all` removes it from the settings again. A lint of the prose written
in this pass for em-dashes, semicolons, banned modals, contractions and the
present perfect: clean, except quoted error messages and the rule-line wording
of `AGENTS.md`. Not checked: an install from GitHub with
`npx skills add Rohanb2202/coding-essentials-toolkit`, because nothing is
pushed yet. The two publish skills against the real registries, because that
needs a real package and an account.

## 2026-12-14: toolkit: first version, 23 copied skills and 3 new ones

**What:** The repository held 26 skills. 23 were copies, without changes, of
the private skill registry of a software team: the whole developer-workflow
set, the role switcher, and the four writing and continuity skills that the
workflow relies on. Three were new: `change-briefing`, `iteration-log` and
`project-plan`. A copy list recorded the registry commit that the copies came
from, and a sync script refreshed them and reported local edits. The validator
came from the same registry, adapted to this repository. A pack file installed
the whole set. Every skill name carried the prefix of the organization.

**Why:** The owner asked for one toolkit that carries the team's best-practice
skills and roles, plus two skills. The first explains each change, so that the
person can judge it and present it without reading the code. The second
records the decisions and lessons of every iteration. The third new skill
covers the one expectation area that no copied skill covers: a plan with
dates, deviations, risks with owners, and real use.

**Rejected:** *Copying from a local cache of the registry*: it was 17 commits
behind the registry, and two of the copied skills changed in that time. *A new
decisions or lessons file for the iteration log*: it repeats the job of
`CHANGELOG.md`, which already records what, why and rejected options. The log
adds three fields to that entry instead. *Editing the copied `dev-cycle` to
route to the new skills*: a local edit to a copy was lost on the next sync.
*Copying the registry's own tooling skills* (a migration helper, and skills
that find, install and publish skills): they operate the registry and are not
coding practice.

**Went well:** The registry's conventions (layout, `make test`, CHANGELOG
fields) carried over, and its validator worked here after two small changes.
Running the new briefing skill on a real commit of another project found four
gaps that reading the skill did not find.

**Did not go well:** Twice, zsh did not split a variable into words the way
bash does. The first time, the copy command failed and wrote nothing. The
second time, the prose lint printed "none" for every check, because grep
never read the files. A check that passes when its input is missing is worse
than no check. Lesson: run loops over word lists under `bash`, as the scripts
here do, and make a check prove that it read its input. The first draft of
the briefing assumed that the agent that writes the briefing also did the
work, so it had no rule for a past commit or the branch of a colleague, and
its Try it yourself section allowed a command that changes state. Lesson: also
test a skill on work that someone else did.

**Verified:** `make test`: OK, 26 skills and 2 packs, and the `skills` CLI
discovered all 26. A copy with four seeded defects (a name that does not match
its folder, invalid YAML in a description, a pack entry for a missing skill, a
malformed pin): `tests/validate.sh` reported all four and exited 1. The sync
check against the registry: every copy matched the pinned commit. On a scratch
copy, the check reported a local edit to a copied skill (exit 1), and the sync
restored it. With the pin moved 17 commits back, the check listed exactly the
two skills that changed since then. `change-briefing` on a real commit of
another project: the tests of the commit passed (19), and the same tests
failed against the parent commit (5 failed). Not checked: `project-plan` on a
real project, because a plan needs owners and dates that only the owner can
give. A lint of the new prose for em-dashes, semicolons, the banned modals,
contractions and the present perfect: clean, except quoted phrases and the
rule-line wording of the `AGENTS.md` template.

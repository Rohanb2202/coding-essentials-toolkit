---
name: reusable-module
description: Pinpoints the parts of a feature that can become a reusable module or package for other use cases, and extracts one only when it is fully reusable and closes a gap that existing components leave open. Use while designing or building a feature, when the same logic shows up in a second place, or when someone asks "can we reuse this", "should this be a library", "extract this into a package", "make this a shared module" or "publish this for other projects". Searches the codebase, the organization's repositories and private registry, and the public registries for something that already solves the problem, and publishes through npm-publish or pypi-publish, to a public or a private registry, only after the person agrees.
---

# Reusable module

A reusable module saves work only when two things hold. It is reusable as it
is, with nothing tied to the feature that produced it. And it does something
that no existing component does. A module that is half tied to one feature
costs more than a copy. A module that repeats an existing library gives every
project one more thing to maintain and one more choice to make.

This skill finds candidates while a feature is designed or built, puts each one
through two gates, and extracts only what passes both.

## When to run it

- **During design.** Before code exists, look at the parts that `design-doc`
  plans.
- **During the build.** Run it when you write logic that names nothing from the
  domain of the feature, when the same logic shows up a second time, or when you
  are about to write a helper that "every project needs".
- **On request.** "Can we reuse this", "should this be a library", "extract
  this", "publish this for other projects".

Skip one-off glue code, and code that the rules of the feature shape.

## Step 1: Pinpoint the candidates

Read the code or the design of the feature. A part is a candidate when its code
still makes sense with every domain word removed. Typical candidates:

- reading and writing a file format or a message format
- retry with backoff, pagination, rate limiting, caching
- validation of a common input, such as a date range or an identifier scheme
- a client for a service that several projects call
- a command-line scaffold, or a UI element (a table, a filter, an upload)
  without the data of the feature

For each candidate, find where the same logic already lives, and who else needs
it:

```bash
git grep -n -i "<words that name the job>"                 # this repository
gh search code "<words that name the job>" --owner <org>    # the other repositories of the organization
```

Name the other users: the projects, apps or features that will call it, from
any team. A user that nobody can name does not count.

| Candidate | What it does, without domain words | Where it lives now | Other users, by name |
|---|---|---|---|

## Step 2: The reuse gate

A candidate is reusable only when all six checks hold. A candidate that fails
one check stays in the feature, as it is.

1. **Independent.** It imports nothing from the application. It reads no
   global state, no environment variable and no configuration file by itself.
   The caller passes everything in.
2. **A general interface.** Its inputs and outputs are general types. Domain
   rules come in as parameters or callbacks. No name in its API comes from the
   feature, the client or the team.
3. **Two named users besides this feature.** A user is code that will call
   the module: another project, another app, or another feature of the same
   project, from any team. A person or a team is not a user. Name each user,
   and point to the code that does the same job today, where it exists. A
   user that already has its own copy of the logic is the strongest case,
   because the extraction removes that copy. The current feature makes the
   third user. Plans to "maybe reuse it later" do not count.
4. **One job.** It does one thing, and one kind of change touches it.
5. **Tested alone.** Its tests run without the application, and they cover the
   cases of the other users, not only the cases of this feature.
6. **A small, stable surface.** Callers use only what it exports, and that
   surface is small enough to follow semantic versioning.

## Step 3: The better-than-existing gate

Extract a module only when it closes a gap that existing components leave
open. Look in this order, and say where you looked:

1. The standard library and the platform.
2. This repository and the other repositories of the organization. An internal
   package that is already in use is the strongest competitor.
3. The private registry of the organization, if it has one. For npm, run
   `npm search --registry <registry-url> <words>`, if the registry supports
   search. A PyPI-compatible index lists every project on its simple page:
   `curl -s --netrc https://pypi.example.internal/simple/ | grep -i <word>`.
4. The public registries: `npm search <words>` for npm, and the search page of
   pypi.org for Python.

Compare the candidate with the two or three closest options.
`dependency-choice` owns that comparison: maintenance, users, what each option
brings in, license, known vulnerabilities, and fit with the way the program
ships. Then write the gap statement:

> `<existing option>` does not `<capability>`. This module does, shown by
> `<evidence>`.

The evidence uses the same words as `two-pass-code-review` and
`change-briefing`:

| Evidence | What it is | Enough to extract? |
|---|---|---|
| tested | A test or a measurement that the existing option fails and the candidate passes: a missing behavior, a wrong result, a difference in speed or size | Yes |
| verified | A documented limit: the option's own documentation, an open issue, a license that the organization cannot accept, a project that nobody maintains | Yes |
| inferred | Reasoning only | No. Present it to the person as a guess, recommend against extraction, and let them decide. |

Then give each candidate one verdict:

| Verdict | When | Next step |
|---|---|---|
| Reuse | An existing option does the job, or its gap is not core | Adopt it through `dependency-choice`, and delete the local version |
| Extend | An internal package almost fits | Add the missing capability to that package in a new minor version, instead of a second package |
| Contribute | A maintained public library almost fits | Propose the change to its maintainers, and keep a thin adapter at your own boundary until the change lands |
| Extract | Both gates passed, with tested or verified evidence | Steps 4 and 5 |
| Keep local | The reuse gate failed | Leave it in the feature, and record that it was considered and why it stays |

## Step 4: Extract

- **Where.** A package under `packages/` of the monorepo, by default. A new
  repository only when the new-repository question of `project-setup` says so.
- **Name.** Name it for what it does, not for the feature or the team.
- **Move, do not copy.** The feature imports the new package, so the feature is
  its first user, and the logic lives in one place.
- **Tests.** Move the tests, and add tests for the cases of the other named
  users.
- **Conventions.** Follow `python-conventions` or `typescript-conventions`: the
  `src/` layout, and a core that no interface layer leaks into.
- **Docs.** Write a README with "When to use it" and "When not to use it". The
  second section names the existing options and repeats the gap statement. Add
  the `llms.txt` from step 5 of `npm-publish` or `pypi-publish`.
- **Version.** Start at `0.1.0`, and follow semantic versioning.
- **Record.** Write the verdict and the gap statement as a Decision in
  `docs/design.md` (`design-doc`), and the iteration in `CHANGELOG.md`
  (`iteration-log`).

## Step 5: Publish

Publish only when at least one user is in another repository. When every user
is in this repository, the package from step 4 serves them all without a
registry, so skip this step and say so in the report.

Otherwise, choose the registry:

| Registry | When |
|---|---|
| Public: npmjs.com or pypi.org | The code holds nothing private: no client data, no internal host names, no method that the organization keeps to itself. The organization allows open source, and the package has a license. |
| The private registry of the organization | Everything else |

The address of a private registry comes from the project, never from memory:
`publishConfig.registry` or a scope line in the project's `.npmrc` for npm, a
`[[tool.uv.index]]` entry in `pyproject.toml` for Python, or the project's
`AGENTS.md` or README. If none of them names one, ask the person. Never guess a
registry address.

Then follow `npm-publish` or `pypi-publish`. Other people see a published
version at once, and npmjs.com and pypi.org never accept the same version
number twice. So publish only after the person agrees in the current
conversation.

## Step 6: Report

Give one row per candidate, and pass each extracted package to
`change-briefing` for its components table:

| Candidate | Verdict | The gap it closes, or the option that wins | Evidence | Next step |
|---|---|---|---|---|

`references/example.md` shows a complete report.

## Do not

- Do not extract on a first use with no named second user.
- Do not publish a second package for a problem that an existing package
  solves. Extend it or contribute to it.
- Do not leave a copy of the extracted code in the feature.
- Do not put names from the feature, the client or the team into the API of the
  module.
- Do not publish anything to a public registry that holds internal names,
  addresses, data or credentials.
- Do not publish without the person's agreement in the current conversation.
- Do not call a module "better" without the gap statement and its evidence.

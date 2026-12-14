---
name: dependency-choice
description: Choose a standard, a library, or a built-in before writing your own, for any program. Activates when adding a dependency, replacing a hand-written helper, evaluating or upgrading a package, or when someone asks "is there a library for this", "which library should we use", or "should we build this ourselves". Starts by asking whether a standard exists and whether the requirement can bend, then compares candidates and records the choice.
---

# Dependency Choice

Every dependency is code you do not own and must keep working. Every
hand-written helper is code you own for as long as the program lives. Choose
on purpose: push back on the requirement first, then compare candidates, then
record why.

## How this skill works

**In an existing codebase:** follow the libraries and conventions already
there. Do not reopen an established choice without a reason. If a design doc
already decided the question, point to it and do not ask again.

**Must-have rules** apply when you add or replace a dependency. When a request
would break one, say so and ask before proceeding. **Nice-to-have rules** are
applied by default and flagged once per project. Never block: surface the
tension, let the developer decide, move on.

Language-specific details (registry, package age check, version pinning)
belong to the language-convention skills. This skill owns what is true for any
program.

## Must-have

### Start with what you are trying to do

Write the need in one sentence, as an outcome and not a mechanism. "Let
operators change settings without a rebuild" leaves room for a standard.
"Read our settings file" invites a custom format.

### Look for a standard

Is there an established standard for this: a format, a protocol, an algorithm?
Prefer it to inventing your own. A standard comes with documentation, people
who already know it, and tools you do not have to write.

Say how close it is: "it covers everything except Y."

### Push back on the requirement

Ask whether Y is core, and whether the requirement can move so that a standard
or a well-tested library covers it. A small change to a requirement that lets
you adopt something well designed is usually worth making.

- **The person you are working with decides.** Put the question to them with
  your recommended answer first.
- **If the change is too small to need a decision, make it and tell them** what
  changed and why, so they can reverse it.
- **A change is small when everything it touches can absorb it:** nothing that
  depends on the current behavior has to change, or the change only adds.
- Protect only what is core to the project's purpose. Diverge from a standard
  only when your way is better and you will own the difference for as long as
  the program lives.

### List every maintained candidate

Do not take the first one you find. Include what the platform already
provides, and writing it yourself. Say where you looked.

If another program must accept what you produce (an installer that reads your
file, a service that reads your message), that program is a candidate too, and
often the best: ask it, by running its own checker or discovery, before you write
or choose a parser for the same rules.

### Compare on facts you can look up

Answer each question for each candidate, from its release history, its
repository, and the projects that use it. These are questions, not thresholds.

- Is it maintained, and will it still be next year?
- Who depends on it?
- What does it bring in with it?
- Is its license acceptable to us?
- Does it have known vulnerabilities that are not fixed?
- Does it work the way this program ships?

Drop a small package with no future.

### Use it through its documented options

When a library leaves a gap, record the gap. Do not write code that patches
around its behavior: that makes you the owner of a fork nobody reviews. A thin
adapter at your own boundary is fine for a part that is likely to change, so
the rest of the program does not depend on the library's shape.

### Record the choice

One row per candidate and the fact that decided it, then the one you chose and
why, and what changed in the requirement, if anything, and who agreed. Put it
in `design.md`'s Decisions when others will follow the choice, and in the
commit message when they will not.

If no candidate fits even after the requirement has bent, building it yourself
is the fallback. Say why, because you then own it.

## Nice-to-have

- **Run the finalists on your real inputs, in your real environment,** including
  the way the program ships (compiled, containerised, bundled). Keep one line
  of result for each.
- **Date each fact you measured** and note that it should be checked again
  before anyone relies on it. Packages change.
- **Look twice at a very new package or version.** The language-convention
  skills carry the one-week rule and the package-manager setting that enforces it.

## Do not

- Do not take the first search result.
- Do not hide a library's gap with a wrapper or patch.
- Do not change a requirement without telling the person who decides, even when
  the change is small.

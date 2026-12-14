---
name: testing-conventions
description: Apply testing conventions when writing, reviewing, or fixing tests for any program. Activates when adding or editing tests, fixing a bug, adding behavior that needs coverage, or when someone asks "how should we test this", "what tests do we need", or "why is this test flaky". Covers where a test enters the program, what it may fake, what it may read from the machine, and how a test proves it can fail.
---

# Testing Conventions

A test exists to tell you that behavior someone depends on still works. Every
rule below serves that: a test that survives a refactor and fails on a real
regression is worth keeping, and any other test is a cost.

## How this skill works

**In an existing codebase:** read the tests already there and follow their
tooling, layout, and style. Apply these rules to new tests and to the tests
you change. Do not rewrite a working suite to match.

**Must-have rules** apply to new tests. When a request would break one, say so
and ask before proceeding. **Nice-to-have rules** are applied by default and
flagged once per project. Never block: surface the tension, let the developer
decide, move on.

Language-specific details (runner, assertion library, file layout) belong to
the language-convention skills. This skill owns what is true for any program.

## Must-have

### Enter and leave through the public boundary

Find the boundary: what a real user or caller of this program touches. Drive
the test in through it, and assert on what comes out of it. Do not assert on
how the inside is arranged.

The question to ask of any test: *if I rewrite the inside and the behavior
stays the same, does this test still pass?* If not, it tests structure, and it
will fail for reasons no user cares about.

When you must test a part below the boundary, say why the boundary cannot
reach it.

### Run your own parts for real

Do not replace a part of your own program with a stand-in. A stand-in checks
that the test and the stand-in agree, not that the program works. Replace only
what you do not control: the network, the clock, randomness, a third party's
system, a hardware device.

When you do replace something, replace it as far out as possible, at the edge
where your program meets it, and keep the replacement as small as you can.

### Depend on nothing outside the test

A test passes or fails on what it sets up itself. It reads nothing from the
machine it runs on: no home directory, no environment variable it did not set,
no network, no leftover file, no particular time of day. Give it its own
temporary space and remove it afterward.

A test that passes only on a clean machine, or only on yours, is a bug in the
test.

### Each test proves something no other test proves

Before you add a test, find the existing test that covers the same path. If
one exists, extend it or leave it. Prefer one test across a whole path to
several that each cover a piece of it.

### Run every test from the project's one test command

Find the command the project and its automation use to run the tests, and make
sure it runs yours. A test that command does not run does not count: it can fail
without anyone seeing it. When you add a test file, check that the command picks
it up, and when you find one it does not, say so.

### A fix comes with a test that fails without it

Write the test first, watch it fail for the reason the bug exists, then make
the fix. If you cannot make it fail, you have not reproduced the bug.

### A test can fail

A test that cannot go red is not a test. Check it once: break the behavior it
covers, or revert the fix, and confirm it fails. Do the breaking in a copy of
the code, or revert it afterwards, so the program is left as it was. Common ways
a test passes for the wrong reason: an assertion that never runs, an error
swallowed in a handler, an expected value computed by the code under test, a
check that holds for any input.

### Use inputs that look like real inputs

Build test data from what the program really receives: real shapes, real
sizes where it matters, and the awkward cases a real source produces: empty,
missing, malformed, very large, unusual encodings. A tidy invented example
proves the tidy case.

## Nice-to-have

- **Name a test for the behavior it proves**, so a failure reads as a sentence
  about the program, not about a function.
- **Keep a test fast enough to run on every change.** Mark the slow ones and
  run them separately, and say so in the project's test command.
- **Record expected output in a file** when the output is large or structured,
  review the file when it changes, and never regenerate it without reading the
  difference.
- **Count your tests honestly.** When you report a result, say how many ran,
  how many passed, and how many were skipped, and why.

## Do not

- Do not cast away a type, silence a warning, or skip a check to make a test
  compile or pass. The broken seam is the finding.
- Do not leave a skipped or placeholder test without a note saying what blocks
  it.
- Do not test the framework or the language.

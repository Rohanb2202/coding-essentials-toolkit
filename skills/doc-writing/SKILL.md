---
name: doc-writing
description: Write, review, or revise a project document so a reader can understand and judge it — plain, direct English through plain-english, plus the content a reader needs to judge the proposal. Use when writing or editing any prose document (proposals, design docs, specs, READMEs, guides, reports, notes to a team), when someone says "write this up", "review this doc", "edit this document", "make this clearer", or before sending a document to readers. Also applies while drafting prose inside a document another skill owns — that skill decides the sections, this one decides the writing.
---

# Doc Writing

A document works when its reader can say where it fits, what it provides, how
people use or extend it, and whether it is good enough. This skill decides what
the document must contain: the questions a reader needs answered. The writing
comes from `plain-english`, which ships with this skill, plus the four rules
below.

## How this runs

- **Create:** write the document from notes or a brief, where the request or the
  owning skill says it goes.
- **Review:** check an existing document. List what is missing or unclear, one
  line each, and revise only after the author agrees. Keep the author's
  decisions: fix the writing, not the position.
- **In passing:** a paragraph inside a document nobody asked you to write. Apply
  the writing rules only. Do not run the questions, and do not
  restructure the document.

Scale the questions to the document:

| Document | Treatment |
|---|---|
| Proposal, design doc, vision, spec | every question |
| README, guide, runbook | what it is, who reads it, and one scenario |
| A note answering one narrow question | the writing rules only |

## The writing

Load `plain-english` and apply it in Plain mode, with its scope table
and its rule on who reads the text. For most project documents, the reader is a
colleague who knows the field and whose first language may not be English. Write
the way an experienced engineer explains something to that colleague. Use a
technical term exactly when it is the right term, and never simplify the
content. When the reader is outside the field, such as an investor or a
customer, define terms as that skill says. If `plain-english` is not
installed, install it from this toolkit before you write.

Then apply these rules, which `plain-english` does not cover:

1. **No figures of speech.** No idioms: a file does not "live" in a repository,
   and a fix is not "hard-fought". A component does not ask, know, or meet. Name
   who or what acts, with a concrete verb: reads, stores, sends, checks. Avoid an
   abstract noun as the subject ("access control is zero-trust"). Use the
   word of the field for each thing. Do not describe arithmetic as buying,
   paying, or spending unless the subject is money: the reader cannot tell the
   real budget from the decoration.
2. **State a requirement as a requirement,** with "must" or "can", not as an
   observation of what the system does.
3. **Cut asides, keep reasoning.** Delete an "X, not Y" aside that denies
   something nobody assumed. Keep every word that carries reasoning: a
   condition, a limit, a trade-off.
4. **Draw the shape, write the reasoning.** Use a diagram for topology, sequence,
   or state (Mermaid renders on GitHub), and label every arrow with what crosses
   it. Keep the *because*, the conditions, and the trade-offs in sentences.

`references/examples.md` has real before-and-after pairs.

## What a reader needs to judge a document

Open with what the document proposes, who reads it, and what decision it
supports. Then answer each question that applies, or say why it does not. Keep
common structure brief and give most of the document to what distinguishes this
system.

1. **Who uses it?** List the kinds of user (who adopts it, uses it daily, extends
   it, operates it, approves it) and give each one scenario: a named person, a
   real moment, actual counts. Does one system serve all of them?
2. **What passes between the parts, and in what form?** For every pair that works
   together, name what crosses: a record, a report, a file.
3. **How does it meet the outside?** For each input and output, say how it
   arrives or leaves (typed, uploaded, pushed, fetched), and whether what the
   system knows is declared, discovered, or derived.
4. **What does it remember?** *New*, *changed*, *since*, *again* each claim a
   memory. Say what is kept, where, and whose it is.
5. **What stands behind each claim?** For *scalable*, *extensible*, *reliable*,
   name the claim, then give the mechanism in the next sentence. A verb such as
   *decides*, *compares*, or *identifies* names what it reads. If you cannot say,
   delete the claim.
6. **What exactly is it, and how do people adopt it?** Name the artifact (a
   library, a service, a command, a process) and the way in: import, run, edit,
   follow.
7. **Whose work changes?** What people do today, what is slow, what they do
   instead, who is better off. No user means no proposal.
8. **Where does it fit?** What comes before and after it, what it owns, and what
   it leaves unchanged.
9. **What is unresolved, and what should the reader do next?** Assumptions, open
   decisions, limits, risks. Then the next action: approve, answer a named
   question, compare two options, or build a defined part.

## Who owns the structure

When another skill owns the document (`design-doc` for design.md,
`vision` for vision.md, `handoff` for handoff.md), it decides
the sections and their order, and this skill decides the writing. Those skills
may not be installed here. When none is present, use the questions above as the
sections. Where the two disagree about structure, the owning skill wins.

## Not covered

- **Blog posts and published writing:** a different voice. Until someone decides
  otherwise, this skill does not govern `blogs/`.
- **Prose inside code:** comments, docstrings, commit messages. The language
  skills and `two-pass-code-review` own those.
- **Persuasive documents:** the rules assume the reader is evaluating, not being
  sold.
- **Text that must pass a strict controlled-language check,** such as an
  aerospace-style procedure: run `plain-english` in Strict mode
  instead of this skill.

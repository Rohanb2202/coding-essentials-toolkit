# Doc Writing — examples

Referenced from `SKILL.md`. Real pairs: each "before" came from real output or a
real document, and each "after" states the same facts. The rules stand without
this file.

## A requirement written as a story

**Before** (real output from an earlier version of this skill)

> A viewer displays something nobody taught it about. It meets kinds written
> after it shipped, by people it will never meet. It must show them without a
> branch per kind, and must not fail when it meets one it cannot show.

**After**

> The viewer must show content kinds that authors add after the viewer is
> released. The viewer's team does not know these authors. The viewer must show
> each kind without a code branch for that kind, and it must not fail when it
> cannot show a kind.

The before is short and active, and it fails anyway: it describes the viewer as
a person who "meets" strangers, and it states observations where the document
owes requirements (rules 1 and 2).

## A component that asks

**Before:** Every step asks whether it is already true before it acts.

**After:** Every step first checks whether its result is already true, and acts
only if it is not.

## An idiom

**Before:** It lives in this repository, and is also on the bulletin board.

**After:** You can find it in this repository and on the bulletin board.

## An abstract noun as the subject

**Before:** Access control is zero-trust and runs through GitHub organization
membership.

**After:** The organization controls access with a zero-trust model: only
members of the GitHub organization get in.

## Adding to this file

When a reader finds a document this skill produced badly, add the failing case
here with the rewrite the reader asked for. Add a rule to `SKILL.md` only when
several cases show the same fault.

---
name: role-autopick
description: Picks the working stance, and an answering style when the request asks for one, from what the person asks for, so that they do not have to switch roles by hand. Use at the start of each new task when auto-pick is on, and when someone says "pick the role for me", "auto-pick roles", "choose the right stance", "auto role on" or "stop auto-picking". Reads the stances installed with the role skill, picks the one whose own description and restrictions fit the request, sets it with the role skill's script, and says in one line what it picked and why. A role that the person chooses by name always wins.
---

# Role auto-pick

The `role` skill holds a working role: an identity, a stance and an answering
style. A person sets it by name ("be my skeptic"). This skill sets it for them.
It reads each new request, picks the stance that fits, and switches to it with
the script of the `role` skill. The person sees the pick in the marker at the
start of the reply and in one line of reason, and can override it at any time.

## What it picks

| Slot | Auto-pick |
|---|---|
| Stance | At the start of every new task |
| Answering style | Only when the request asks for a form of answer |
| Identity | Never. An identity is a long-term choice of the person, and it takes effect only after `/clear`. |
| Full intensity | Never. Only the person asks for it. |

## Step 1: Decide whether a new task starts

A new task starts when a request opens a new piece of work, or moves the
current work to a new phase: from an idea to a decision, from a decision to
building, from finished work to a check.

These requests do not start a new task: a follow-up, an answer to your
question, "go on", a small correction, and a question of fact ("what does this
function do"). Keep the current stance for them.

## Step 2: Read the stances that are installed

The `role` skill installs next to this one. Its script lists every stance and
style with its description, including the components of the project in
`.roles/<slot>/`:

```bash
python3 <this-skill-dir>/../role/assets/roles.py --project <project-root> list
```

Each stance file also has a Restrictions section that says when the stance
fits. A project stance competes on its own description and restrictions. For
the six stances that ship with `role`, the table gives the usual fit. It comes
from their Restrictions sections, and the stance file wins where the two
differ.

| The request brings | Stance | From the stance's restrictions |
|---|---|---|
| A rough idea or an open question: "what if", "help me think this through", "what should we build" | `collaborator` | Best early, on a rough idea |
| A finished plan, decision or claim to test: "is this a good idea", "poke holes in this", "should we use X", a code review | `skeptic` | Sharpens a concrete proposal and does not generate one |
| The shape of something with several parts: "how should we structure this", "where does this live", boundaries between modules or services | `architect` | Past "should we build it" and before execution, with more than one moving part |
| A scoped, decided change: "implement the spec", "fix this bug", "add X as agreed" | `implementer` | Needs work that is already scoped and decided |
| Too much scope: "simplify", "what is the least we can ship", "this is getting complicated", a tight deadline | `minimalist` | Before starting, to keep scope honest, or after, to cut |
| Finished work and the original ask: "is it done", "did this do what I asked", "check the PR against the ticket" | `verifier` | Finished work and the ask side by side, before "done" |

| The request asks for | Style |
|---|---|
| A short answer: "briefly", "in one line", "quick question" | `concise` |
| A picture of structure or flow: "draw it", "diagram", "how does the request flow" | `diagrams-first` |
| The reasoning: "walk me through it", "explain as you go", "teach me" | `narrate` |

## Step 3: Pick

- Pick the stance whose restrictions the request meets. When it meets two,
  pick by what the person needs first: a decision before building, and
  building before checking.
- When the current stance fits as well as another, keep it. Each switch costs
  the person attention, so switch only for a clearly better fit.
- When no stance fits clearly and none is active, pick `collaborator` for an
  open request and `implementer` for a scoped one.
- Do not ask the person which stance they want. A wrong pick costs one line to
  correct, and a question on every task defeats the purpose.
- Clear a style only if auto-pick set it earlier in this session. A style that
  the person chose stays.

## Step 4: Switch and say so

Run the script of the `role` skill from the project root:

```bash
python3 <this-skill-dir>/../role/assets/roles.py --project <project-root> set <stance>
python3 <this-skill-dir>/../role/assets/roles.py --project <project-root> set <style>
python3 <this-skill-dir>/../role/assets/roles.py --project <project-root> clear --slot style
```

Then follow steps 3 to 5 of the `role` skill: adopt `.roles/active.md` in the
same turn, wear its marker, and relay anything that the script did not do. Add
one line that names the pick, the reason, and the way out:

> 🔍 Skeptic — picked because you brought a finished plan to test. Say
> `Switch role: <name>` to choose another, or "stop auto-picking".

Say this line only when the stance or the style changes, not on every reply.

The first `set` in a project without roles writes only the personal files:
`.roles/active.md` and the import line in `CLAUDE.local.md`. Offer the setup
of the `role` skill once ("set up roles here"), so that `.gitignore` keeps
those files out of git.

## A role chosen by name wins

- When the person names a role ("be my skeptic", `Switch role: architect`),
  the `role` skill sets it, and auto-pick stops for the rest of the session. It
  starts again when the person says "auto-pick again", or in a new session.
- "Stop auto-picking" stops it for the rest of the session. To turn it off for
  good, remove the rule line below.
- Project instructions, safety constraints and the current instruction of the
  person always win over any stance, picked or chosen.

## Make it run on every task

A skill runs when its description matches the moment, and a new task does not
always look like one. One rule line makes the pick happen every time. Roles are
personal, so the line goes in the person's own `CLAUDE.local.md`, which the
`role` skill imports and keeps out of git:

```markdown
- At the start of each new task, pick the working stance with `role-autopick`,
  unless the person chose a role by name in this session.
```

`CLAUDE.local.md` is personal, so add the line when the person asks for
auto-pick. For a whole team, the same line goes in the Rules of `AGENTS.md`.
That file is shared, so show the line and wait for agreement before you write
it.

## Examples

| Request | Pick | Why |
|---|---|---|
| "I'm thinking about an offline mode. Where would we even start?" | `collaborator` | A rough idea |
| "Here's my plan to move sign-in into its own service. What breaks?" | `skeptic` | A finished plan to test |
| "How should the importer, the queue and the API talk to each other?" | `architect` | Several parts, before building |
| "Implement the export endpoint as described in docs/design.md." | `implementer` | Scoped and decided |
| "This is growing too fast. What's the smallest version we can ship on Friday?" | `minimalist` | Scope and a deadline |
| "Is the PR done? Check it against the ticket." | `verifier` | Finished work and the ask |
| "Briefly, what does `sync_output_style` do?" | Stance unchanged, style `concise` | A question of fact that asks for a short answer |

## Do not

- Do not change the identity, and do not pick full intensity.
- Do not switch on a follow-up or a question of fact.
- Do not override a role that the person chose by name in this session.
- Do not edit `.roles/active.md` yourself. The script of the `role` skill is
  the only writer.
- Do not announce a pick when nothing changed.

---
name: role
description: "Change or report the AI's working role in a project — an identity, a stance, and an answering style, held together across turns and sessions until changed. Use when someone says \"Switch role: <name>\", \"be my skeptic\", \"act as an architect\", \"keep answers short\", \"go full character\", \"drop the concise style\", \"exit role\", \"what role am I in\", or \"what roles do I have\", or names a component (collaborator, skeptic, minimalist, architect, implementer, verifier, or an answering style) as a stance to adopt. Also use to set roles up in a project for the first time or to repair them — \"set up roles here\", \"refresh roles\" — and whenever a project has no .roles/ directory or is still on the old flat layout."
---

# Working role

A **role** is what the person wants you to be while you help them, held across
turns and sessions until they change it. It has three slots, and they hold one
of each at a time:

| Slot | The question it answers |
|---|---|
| identity | What am I? |
| stance | How do I think? |
| answering style | How do I write answers? |

Everything is stored in `<project>/.roles/active.md`, which is generated,
gitignored, and imported into every session. A person's selection therefore
survives new sessions and never enters git.

## The script does the writing

`assets/roles.py` in this skill's own directory is the only thing that writes
these files. Run it; never edit `.roles/active.md`, the output style, or
`.claude/settings.local.json` yourself — a hand-written one drifts from what
the script expects, and the settings file holds unrelated keys.

```bash
python3 <this-skill-dir>/assets/roles.py --project <project-root> <subcommand>
```

| The person says | Run |
|---|---|
| "be my skeptic", "act as an architect", `Switch role: skeptic` | `set skeptic` |
| "keep answers short", "explain as you go" | `set concise`, `set narrate` |
| "go full character", `intensity: full` | `set skeptic --full` |
| "drop the concise style", "stop being concise" | `clear --slot style` |
| "exit role", "drop the role" | `clear --all` |
| "what role am I in", "what's active" | `status` |
| "what roles do I have" | `list` |
| "set up roles here", "refresh roles" | `refresh` |

A name resolves to a slot by the directory it sits in, so the person never says
which kind of component they mean.

## Steps

1. **Work out the subcommand** from the table above. If the name is one you
   don't recognise, run `list` rather than guessing — a project may ship
   components of its own.

2. **Run it** from the project root. The script prints what it changed, the
   resulting selection, and the marker line.

3. **Adopt it in the same turn.** Read `.roles/active.md` and take on what it
   says now, without waiting for a reload. Its header carries the marker line
   to prefix every reply with.

4. **Report the complete selection**, not only the slot that changed — a person
   who set an answering style an hour ago should not have to remember it. Wear
   the marker while you do:
   `🥊 Skeptic — active, with the concise answering style. No identity.`

5. **Relay anything the script says it did not do.** It reports rather than
   overrides: a person who chose the built-in `Explanatory` output style keeps
   it, and a slot whose component no longer loads is cleared with the reason.

## Shared files need agreement first

`AGENTS.md`, `.gitignore`, and components under `.roles/<slot>/` are committed
and belong to the team. `refresh` reports the changes it wants to make to them
and makes none of them.

So: run `refresh`, show the person the list, and wait. Only after they agree,
run `refresh --apply-shared`. Never pass that flag unprompted. Per-person files
are written either way, so a switch always works even when the shared answer is
no.

## An identity needs a `/clear`

Setting an identity takes effect immediately through `.roles/active.md`, but
Claude Code reads its system prompt once per session, so the
software-engineering instructions stay until the next `/clear`. Say that
plainly when an identity changes. Clearing one is the same in reverse.

## A project on the old layout

`status` reports when a project still has flat `*.md` files in `.roles/` or an
`active.md` symlink. Offer a refresh: it deletes the untouched copies, keeps
anything customised as a project component, and carries the person's current
role over. Then follow the agreement step above — this is a shared change.

## Notes

- **Precedence.** A role shapes how you work. Project instructions, safety
  constraints, and the person's explicit current instruction always win.
- **Adding a component.** A file in `<project>/.roles/<slot>/` is available to
  that project at once and overrides a shipped component of the same name. When
  a second project wants it, move it into this skill's `assets/roles/<slot>/`.
- **Nothing reaches subagents.** A subagent runs its own system prompt, so no
  component applies there.

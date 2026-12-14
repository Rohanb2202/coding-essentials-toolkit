#!/usr/bin/env python3
"""Compose and switch working roles for a project.

This is the only thing that writes the roles system's files. The skill that
calls it interprets what a person said, runs a subcommand, reads the result
and adopts it; it never edits these files itself.

Three slots combine: an identity (what Claude is), a stance (how it thinks)
and an answering style (how it writes). A component is a Markdown file with
frontmatter, and the directory it sits in decides which slot it fills.

Shared files (AGENTS.md, .gitignore, and components under .roles/<slot>/) are
committed and belong to the team, so nothing writes them without
--apply-shared. Per-person files (.roles/active.md, the output style, the
outputStyle key) are gitignored and are written without asking.
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

SLOTS = ("identities", "stances", "styles")
SLOT_OF = {"identities": "identity", "stances": "stance", "styles": "style"}
ORDER = ("identity", "stance", "style")
SLOT_DIR = {"identity": "identities", "stance": "stances", "style": "styles"}

OUTPUT_STYLE_NAME = "roles"
# A prefix of the block's first line, so that a block written by an older
# version, with a different suffix, is still found and replaced.
BEGIN = "<!-- BEGIN role-switching"
END = "<!-- END role-switching -->"

GITIGNORE_ENTRIES = (
    "CLAUDE.local.md",
    ".roles/active.md",
    ".claude/output-styles/",
    ".claude/settings.local.json",
)

# Claude Code's own output styles. If one of these is selected, someone chose
# it deliberately and we report the clash rather than taking the slot.
BUILTIN_STYLES = ("Default", "Proactive", "Concise", "Explanatory", "Learning")

# Transitional: sha256 of every v1 role file, so a refresh can tell an
# untouched copy (safe to delete — the same text now ships with the skill)
# from one a project customised (kept as a local override). Comparing against
# the *current* components would not work, because v2 rewrote them: every file
# would look customised and every project would end up shadowing the new
# components with stale copies. Delete this table once the projects that were
# on v1 have refreshed.
V1_HASHES = {
    "3bb45644bc6ce18652c29bb036b65522254198e31d4f848ad6071338d1b472b0": "architect",
    "b6c03589771d389261b1e6dd27c33ad27ff5b83b13d1dd1ed12bd8a16ae12d33": "collaborator",
    "f5075ce0d4ee57ee5f96bf3f9620e1a113d66a6e42f23703066df1e21a325b20": "implementer",
    "d20dded4de4b17161d80c596b970acca1d5210fed3fc3347d7b5e856022574ce": "mentor",
    "44aae66c0f9ebd1f0058843f86ab1063c18e2918a6bc78659ac33c53a15737d0": "minimalist",
    "884991d746d2f6f61aded62a5d50b2e7cd6b4b28b82f704a4e6676e01e5b1687": "none",
    "0aca21fc7e6a6a14712e14903aefabd2a51fcfd342d4f9f165bc3c025c81f8c8": "skeptic",
    "75e1c7ffc51ae7907d3b2ff146c054ae0dc7f4d823bcc1581744c1a069dab181": "verifier",
}
# v1 roles that do not survive as themselves.
V1_RENAMED = {"mentor": ("skeptic", True), "none": (None, False)}

HEADER = """# Active working role

The components below shape how you work. Project instructions, safety
constraints, and the user's explicit current instruction always take
precedence over them. Where two of them conflict about how to present an
answer, the later one wins."""


class RolesError(Exception):
    pass


# --------------------------------------------------------------------------
# locating things


def find_project_root(start=None):
    here = Path(start or os.getcwd()).resolve()
    for d in [here] + list(here.parents):
        if (d / ".git").exists() or (d / "AGENTS.md").exists() or (d / "CLAUDE.md").exists():
            return d
    return here


def shipped_root():
    return Path(__file__).resolve().parent / "roles"


# --------------------------------------------------------------------------
# components


def parse_frontmatter(text, path):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise RolesError("%s: missing frontmatter (the file must open with ---)" % path)
    meta, body_start = {}, None
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            body_start = i + 1
            break
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise RolesError("%s: frontmatter line is not 'key: value': %s" % (path, line))
        key, value = line.split(":", 1)
        value = value.split("#")[0].strip() if key.strip() == "keep-coding-instructions" else value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        meta[key.strip()] = value
    if body_start is None:
        raise RolesError("%s: frontmatter is never closed with ---" % path)
    return meta, "\n".join(lines[body_start:]).strip()


def load_component(path, slot):
    meta, body = parse_frontmatter(path.read_text(encoding="utf-8"), path)
    name = path.stem
    if meta.get("name") != name:
        raise RolesError(
            "%s: frontmatter name %r does not match filename %r"
            % (path, meta.get("name"), name)
        )
    if not meta.get("description"):
        raise RolesError("%s: missing or empty description" % path)
    if slot == "styles":
        if meta.get("marker"):
            raise RolesError("%s: an answering style must not declare a marker" % path)
    elif not meta.get("marker"):
        raise RolesError("%s: missing marker (identities and stances need one)" % path)
    if slot != "identities" and "keep-coding-instructions" in meta:
        raise RolesError("%s: keep-coding-instructions belongs only on an identity" % path)
    return {"name": name, "slot": slot, "path": path, "meta": meta, "body": body}


def catalogue(root):
    """slot -> {name: (path, origin)}; a project component hides a shipped one."""
    found = {s: {} for s in SLOTS}
    for base, origin in ((shipped_root(), "shipped"), (root / ".roles", "project")):
        for slot in SLOTS:
            d = base / slot
            if not d.is_dir():
                continue
            for f in sorted(d.glob("*.md")):
                found[slot][f.stem] = (f, origin)
    return found


def resolve(root, name, slot=None):
    """Find one component by name. The directory it sits in decides its slot."""
    found = catalogue(root)
    slots = [SLOT_DIR[slot]] if slot else list(SLOTS)
    for candidate in (name,):
        hits = [(s, candidate) for s in slots if candidate in found[s]]
        if len(hits) == 1:
            s, n = hits[0]
            path, _ = found[s][n]
            return load_component(path, s)
        if len(hits) > 1:
            raise RolesError(
                "%r is ambiguous: %s. Say which slot."
                % (candidate, ", ".join("%s/%s" % (s, n) for s, n in hits))
            )
    known = ", ".join(sorted(n for s in slots for n in found[s])) or "nothing installed"
    raise RolesError("no component named %r. Available: %s" % (name, known))


# --------------------------------------------------------------------------
# selection state


def active_path(root):
    return root / ".roles" / "active.md"


def read_selection(root):
    sel = {k: None for k in ORDER}
    full = {k: False for k in ORDER}
    p = active_path(root)
    if not p.is_file() or p.is_symlink():
        return sel, full
    first = p.read_text(encoding="utf-8").splitlines()[:1]
    # A substring test, so that an older, prefixed marker still reads.
    if not first or "roles:" not in first[0]:
        return sel, full
    body = first[0].split("roles:", 1)[1].replace("-->", "").strip()
    for token in body.split():
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        if key not in sel or value == "none":
            continue
        if value.endswith(":full"):
            value, full[key] = value[: -len(":full")], True
        sel[key] = value
    return sel, full


def marker_line(components, full):
    marks = []
    for slot in ORDER:
        c = components.get(slot)
        if not c:
            continue
        m = c["meta"].get("marker-full") if full.get(slot) else None
        m = m or c["meta"].get("marker")
        if m:
            marks.append(m)
    return " · ".join(marks) + " —" if marks else ""


def load_selected(root, sel, full=None, messages=None):
    """Load the selected components.

    When `messages` is given, a component that no longer loads clears its slot
    and is reported, rather than raising. Regenerating from stored state must
    never fail on a file someone edited or removed; an explicit request for a
    broken component still raises.
    """
    out = {}
    for slot in ORDER:
        name = sel.get(slot)
        if not name:
            continue
        try:
            out[slot] = resolve(root, name, slot)
        except RolesError as exc:
            if messages is None:
                raise
            messages.append("cleared %s=%s — %s" % (slot, name, exc))
            sel[slot] = None
            if full is not None:
                full[slot] = False
    return out


def render_active(sel, full, components):
    tokens = []
    for slot in ORDER:
        name = sel.get(slot)
        tokens.append("%s=%s" % (slot, "none" if not name else name + (":full" if full.get(slot) else "")))
    parts = ["<!-- roles: %s -->" % " ".join(tokens), "", HEADER]
    line = marker_line(components, full)
    if line:
        parts += ["", "Begin every reply with: `%s`" % line,
                  "Keep it on every turn until the selection changes."]
    else:
        parts += ["", "No role is active. Work normally under the project's own rules,",
                  "and do not prefix replies with a marker."]
    if components.get("identity"):
        parts += ["", "This identity is also written into Claude Code's output style, so it sits",
                  "in the system prompt until the next `/clear`. Editing this file by hand does",
                  "not clear it — use the `role` skill, which owns both."]
    for slot in ORDER:
        c = components.get(slot)
        if not c:
            continue
        note = " (full intensity)" if full.get(slot) else ""
        parts += ["", "---", "", "<!-- %s: %s%s -->" % (slot, c["name"], note), "", c["body"]]
    return "\n".join(parts).rstrip() + "\n"


def write_active(root, sel, full, messages=None):
    components = load_selected(root, sel, full, messages)
    p = active_path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.is_symlink():
        p.unlink()
    p.write_text(render_active(sel, full, components), encoding="utf-8")
    return components


# --------------------------------------------------------------------------
# the Claude Code adapter
#
# Always written, never conditional on detecting a harness: all three files
# are gitignored and inert wherever they are not read, so detection would only
# add a branch and a way to wire a project wrongly.


def tracked_by_git(root, relpath):
    """Is this path committed? Adding it to .gitignore does not untrack it."""
    if not (root / ".git").exists():
        return False
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "--error-unmatch", relpath],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except (OSError, ValueError):
        return False
    return result.returncode == 0


SETTINGS_TRACKED = (
    "WARNING .claude/settings.local.json is tracked by git, so this choice "
    "would be committed and reach the rest of the team. Run: "
    "git rm --cached .claude/settings.local.json")


def settings_path(root):
    return root / ".claude" / "settings.local.json"


def read_settings(root):
    p = settings_path(root)
    if not p.is_file():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RolesError("%s: not valid JSON (%s)" % (p, exc))


def write_settings(root, data):
    p = settings_path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def sync_output_style(root, identity, messages):
    """Generate the style file from the identity, and own the settings key."""
    style_file = root / ".claude" / "output-styles" / ("%s.md" % OUTPUT_STYLE_NAME)
    settings = read_settings(root)
    current = settings.get("outputStyle")

    if identity is None:
        if current == OUTPUT_STYLE_NAME:
            settings.pop("outputStyle", None)
            write_settings(root, settings)
            messages.append("cleared outputStyle; Claude Code's coding instructions return after /clear")
        return

    keep = identity["meta"].get("keep-coding-instructions", "false")
    text = "\n".join([
        "---",
        "name: %s" % OUTPUT_STYLE_NAME,
        "description: Working role — %s" % identity["name"],
        "keep-coding-instructions: %s" % keep,
        "---",
        "",
        identity["body"],
        "",
    ])
    style_file.parent.mkdir(parents=True, exist_ok=True)
    if not style_file.is_file() or style_file.read_text(encoding="utf-8") != text:
        style_file.write_text(text, encoding="utf-8")
        messages.append("wrote %s" % style_file)

    if current in (None, OUTPUT_STYLE_NAME):
        if current != OUTPUT_STYLE_NAME:
            settings["outputStyle"] = OUTPUT_STYLE_NAME
            write_settings(root, settings)
            messages.append("set outputStyle=%s; takes effect after /clear" % OUTPUT_STYLE_NAME)
            if tracked_by_git(root, ".claude/settings.local.json"):
                messages.append(SETTINGS_TRACKED)
    else:
        where = "built-in" if current in BUILTIN_STYLES else "custom"
        messages.append(
            "NOT changing outputStyle: it is set to the %s style %r. "
            "The identity is active through .roles/active.md, but the coding "
            "instructions stay until that setting changes." % (where, current)
        )


def ensure_claude_local(root, messages):
    p = root / "CLAUDE.local.md"
    line = "@.roles/active.md"
    existing = p.read_text(encoding="utf-8") if p.is_file() else ""
    if line in existing.split():
        return
    p.write_text((existing.rstrip() + "\n" + line + "\n").lstrip(), encoding="utf-8")
    messages.append("added %s to CLAUDE.local.md" % line)


# --------------------------------------------------------------------------
# shared files


def agents_block():
    return (shipped_root().parent / "protocol.md").read_text(encoding="utf-8").strip()


def plan_agents_md(root):
    p = root / "AGENTS.md"
    block = agents_block()
    text = p.read_text(encoding="utf-8") if p.is_file() else ""
    if BEGIN in text and END in text:
        head, rest = text.split(BEGIN, 1)
        _, tail = rest.split(END, 1)
        new = head + block + tail
        if new == text:
            return None
        return {"kind": "write", "path": p, "text": new,
                "desc": "replace the managed block in AGENTS.md"}
    new = (text.rstrip() + "\n\n" + block + "\n").lstrip()
    return {"kind": "write", "path": p, "text": new,
            "desc": "add the managed block to AGENTS.md"}


def plan_gitignore(root):
    p = root / ".gitignore"
    text = p.read_text(encoding="utf-8") if p.is_file() else ""
    present = set(text.split())
    missing = [e for e in GITIGNORE_ENTRIES if e not in present]
    if not missing:
        return None
    new = (text.rstrip() + "\n" + "\n".join(missing) + "\n").lstrip()
    note = ""
    if ".claude/settings.local.json" in missing and tracked_by_git(root, ".claude/settings.local.json"):
        note = " (it is already tracked, so also run: git rm --cached .claude/settings.local.json)"
    return {"kind": "write", "path": p, "text": new,
            "desc": "add to .gitignore: %s%s" % (", ".join(missing), note)}


# --------------------------------------------------------------------------
# the v1 layout


def v1_state(root):
    """Flat *.md files and a symlinked active.md are what v1 left behind."""
    d = root / ".roles"
    if not d.is_dir():
        return [], None
    flat = sorted(f for f in d.glob("*.md") if f.name != "active.md" and f.is_file())
    p = active_path(root)
    link = os.readlink(str(p)) if p.is_symlink() else None
    return flat, link


def plan_v1_cleanup(root):
    flat, _ = v1_state(root)
    remove, keep = [], []
    for f in flat:
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        (remove if digest in V1_HASHES else keep).append(f)
    return remove, keep


def convert_v1_component(text, name):
    """Rewrite a v1 role file as a v2 component, or return None if it cannot.

    v1 stated the marker in prose and repeated the precedence rule in every
    file. Both now come from the header this script writes, so a customised
    file carried forward needs its marker lifted into frontmatter and those two
    sections removed — the same edit the shipped components were given. Without
    it the file survives the refresh but cannot be selected, which costs the
    role to the one person invested enough to have customised it.
    """
    marker = None
    for line in text.splitlines():
        if "Begin every reply" in line and "`" in line:
            marker = line.split("`")[1].strip().rstrip("—").strip()
            break
    if not marker:
        return None
    out, state, skipping = [], "pre", False
    for line in text.splitlines():
        if line.startswith("<!-- role:"):
            continue
        if state == "pre":
            out.append(line)
            if line.startswith("# "):
                state = "intro"
            continue
        if state == "intro":
            if not line.startswith("## "):
                continue
            state = "body"
            if out and out[-1].strip():
                out.append("")
        if line.startswith("## "):
            skipping = line.lower().startswith("## the tell")
            if skipping:
                continue
        elif skipping:
            continue
        out.append(line)
    front = [
        "---",
        "name: %s" % name,
        "description: Carried over from the v1 roles system — replace this description",
        'marker: "%s"' % marker,
        "---",
        "",
    ]
    return "\n".join(front + out).strip() + "\n"


def selection_from_v1_link(link):
    if not link:
        return None, False
    stem = Path(link).stem
    if stem in V1_RENAMED:
        return V1_RENAMED[stem]
    return stem, False


# --------------------------------------------------------------------------
# commands


def plan_v1_move(f, dst):
    """Decide how a customised v1 file should be carried forward."""
    text = f.read_text(encoding="utf-8")
    try:
        parse_frontmatter(text, f)
        return {"kind": "move", "src": f, "dst": dst,
                "desc": "move %s to .roles/stances/ (differs from the shipped component — kept as a project override)" % f.name}
    except RolesError:
        pass
    converted = convert_v1_component(text, f.stem)
    if converted:
        return {"kind": "convert", "src": f, "dst": dst, "text": converted,
                "desc": "convert %s to a v2 component and move it to .roles/stances/ "
                        "(your edits are kept; its description is a placeholder to replace)" % f.name}
    return {"kind": "move", "src": f, "dst": dst,
            "desc": "move %s to .roles/stances/ (kept as a project override) — its marker could not be "
                    "found, so add name, description and marker before selecting it" % f.name}


def apply_action(action):
    kind = action["kind"]
    if kind == "delete":
        action["path"].unlink()
    elif kind == "write":
        action["path"].write_text(action["text"], encoding="utf-8")
    elif kind == "move":
        action["dst"].parent.mkdir(parents=True, exist_ok=True)
        action["src"].replace(action["dst"])
    elif kind == "convert":
        action["dst"].parent.mkdir(parents=True, exist_ok=True)
        action["dst"].write_text(action["text"], encoding="utf-8")
        if action["src"] != action["dst"]:
            action["src"].unlink()


def do_refresh(root, apply_shared, messages):
    shared = []

    flat, link = v1_state(root)
    if flat or link:
        remove, keep = plan_v1_cleanup(root)
        for f in remove:
            shared.append({"kind": "delete", "path": f,
                           "desc": "delete %s (unmodified v1 copy; the same text now ships with the skill)" % f.name})
        for f in keep:
            shared.append(plan_v1_move(f, root / ".roles" / "stances" / f.name))

    for planned in (plan_agents_md(root), plan_gitignore(root)):
        if planned:
            shared.append(planned)

    if shared and not apply_shared:
        messages.append("Shared files need %d change(s). Nothing was written to them:" % len(shared))
        for action in shared:
            messages.append("  - %s" % action["desc"])
        messages.append("Re-run with --apply-shared once the person agrees.")
    else:
        for action in shared:
            apply_action(action)
            messages.append(action["desc"])

    return link


def cmd_refresh(root, args):
    messages = []
    sel, full = read_selection(root)
    link = do_refresh(root, args.apply_shared, messages)
    if link is not None and not any(sel.values()):
        name, is_full = selection_from_v1_link(link)
        if name:
            sel["stance"], full["stance"] = name, is_full
            messages.append("carried the v1 role %r over as stance=%s%s"
                            % (Path(link).stem, name, ":full" if is_full else ""))
    ensure_claude_local(root, messages)
    components = write_active(root, sel, full, messages)
    sync_output_style(root, components.get("identity"), messages)
    messages.append("wrote %s" % active_path(root))
    report(root, sel, full, components, messages)


def cmd_set(root, args):
    messages = []
    sel, full = read_selection(root)
    component = resolve(root, args.name, args.slot)
    slot = SLOT_OF[component["slot"]]
    if args.full and slot == "style":
        raise RolesError("an answering style has no full-intensity register")
    sel[slot], full[slot] = component["name"], bool(args.full)
    ensure_claude_local(root, messages)
    components = write_active(root, sel, full, messages)
    sync_output_style(root, components.get("identity"), messages)
    report(root, sel, full, components, messages)


def cmd_clear(root, args):
    messages = []
    sel, full = read_selection(root)
    slots = ORDER if args.all else (args.slot,)
    for slot in slots:
        sel[slot], full[slot] = None, False
    components = write_active(root, sel, full, messages)
    sync_output_style(root, components.get("identity"), messages)
    report(root, sel, full, components, messages)


def cmd_status(root, args):
    sel, full = read_selection(root)
    flat, link = v1_state(root)
    if flat or link:
        print("This project is still on the v1 layout. Run: roles.py refresh")
    messages = []
    components = load_selected(root, sel, full, messages)
    check_output_style_sync(root, sel, messages)
    report(root, sel, full, components, messages)


def cmd_list(root, args):
    found = catalogue(root)
    for slot in SLOTS:
        print("%s:" % slot)
        if not found[slot]:
            print("  (none)")
        for name in sorted(found[slot]):
            path, origin = found[slot][name]
            try:
                desc = load_component(path, slot)["meta"]["description"]
            except RolesError as exc:
                print("  %-26s INVALID — %s" % (name, exc))
                continue
            tag = " [project override]" if origin == "project" else ""
            print("  %-26s %s%s" % (name, desc, tag))


def check_output_style_sync(root, sel, messages):
    """Report an output style that disagrees with the selection.

    The script writes both together, so it cannot desync itself. A person who
    edits active.md by hand becomes a second writer, and the output style is
    left pinning an identity nobody selected — the one way the generated
    duplication can drift.
    """
    current = read_settings(root).get("outputStyle")
    identity = sel.get("identity")
    if identity and current != OUTPUT_STYLE_NAME:
        messages.append(
            "outputStyle is %s, so the %s identity is not reaching the system prompt. "
            "Run refresh." % ("unset" if current is None else repr(current), identity))
    elif not identity and current == OUTPUT_STYLE_NAME:
        messages.append(
            "outputStyle still pins an identity that is no longer selected. "
            "Run refresh to clear it.")


def report(root, sel, full, components, messages):
    for m in messages:
        print(m)
    parts = []
    for slot in ORDER:
        name = sel.get(slot)
        parts.append("%s=%s" % (slot, "none" if not name else name + (":full" if full.get(slot) else "")))
    print("selection: %s" % " ".join(parts))
    line = marker_line(components, full)
    print("marker: %s" % (line or "(none — no role active)"))
    print("active: %s" % active_path(root))


# --------------------------------------------------------------------------


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project", help="project root (default: nearest ancestor with .git, AGENTS.md or CLAUDE.md)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="report the current selection")
    sub.add_parser("list", help="list available components by slot")

    p_set = sub.add_parser("set", help="select a component; its directory decides the slot")
    p_set.add_argument("name")
    p_set.add_argument("--full", action="store_true", help="use the full-intensity register")
    p_set.add_argument("--slot", choices=list(ORDER), help="force a slot when a name appears in more than one")

    p_clear = sub.add_parser("clear", help="clear one slot or all three")
    group = p_clear.add_mutually_exclusive_group(required=True)
    group.add_argument("--slot", choices=list(ORDER))
    group.add_argument("--all", action="store_true")

    p_refresh = sub.add_parser("refresh", help="check the wiring and regenerate what is generated")
    p_refresh.add_argument("--apply-shared", action="store_true",
                           help="also write the shared, committed files")

    args = parser.parse_args(argv)
    root = find_project_root(args.project)
    handler = {"status": cmd_status, "list": cmd_list, "set": cmd_set,
               "clear": cmd_clear, "refresh": cmd_refresh}[args.command]
    try:
        handler(root, args)
    except RolesError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

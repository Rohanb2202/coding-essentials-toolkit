---
name: cli-writing
description: Apply CLI conventions when building a command-line interface in TypeScript or Python. Activates when creating a new CLI, adding commands to an existing CLI, or designing CLI output and error handling. Covers structure, output formatting, help text with examples, flags, configuration, and AI-friendly design. TypeScript uses Commander; Python uses Typer.
---

# CLI Writing

A CLI is a thin shell over core logic: command handlers parse input, call core functions, and format output — business logic lives in `src/core/`, never in handlers. One CLI per project, git-like subcommands, designed for humans and AI agents alike. Reference: [clig.dev](https://clig.dev).

**In existing CLIs:** follow the structure, parser, and output conventions already there. Apply these rules to new CLIs and to new commands in CLIs that already follow them. If a request conflicts with a rule, surface the tension, let the developer decide, and move on — never block.

## Structure

Subcommand structure: `<cli> <group> <command> [flags]`

```
mycli
  auth        login | logout | status
  data        import | export | list
  dev         seed | reset | inspect
```

- A CLI that keeps local state gets a `dev` group for developer operations (seed, reset, inspect, debug). A CLI that only calls a remote service and keeps no state of its own has nothing to seed or reset, so it needs no `dev` group.
- Groups are nouns. No catch-all shortcuts or prefix abbreviations — they block future commands without breaking existing scripts.

**TypeScript** — entry point `src/cli/index.ts`, parse with **Commander**:

```json
{ "bin": { "mycli": "./src/cli/index.ts" } }
```

**Python** — entry point `src/<package>/cli/main.py`, parse with **Typer**:

```toml
[project.scripts]
mycli = "<package>.cli.main:app"
```

```python
app = typer.Typer(no_args_is_help=True)
app.add_typer(auth.app, name="auth")   # each group is its own Typer in its own module
```

Both: add a `make run` target (`bun run src/cli/index.ts` / `uv run mycli`), with a `## description` like every target — see `makefile`.

## Help: Every Command Shows Examples

Help must work at every level — `mycli --help`, `mycli auth --help`, `mycli auth login --help` — and **every command's help includes an `Examples:` section** with real, copy-pasteable invocations. Users and AI agents read examples, not flag descriptions; a command without examples in its help is incomplete.

```
Usage: mycli auth login --token-file <path> [options]

Authenticate with the registry.

Options:
  --token-file <path>   Path to file containing token [$MYCLI_TOKEN]
  -h, --help            Display help

Examples:
  $ mycli auth login --token-file ~/.mycli/token
  $ MYCLI_TOKEN=abc mycli auth login
```

**Commander** has no built-in examples support — attach them with `addHelpText`:

```typescript
program
  .command("login")
  .description("Authenticate with the registry.")
  .option("--token-file <path>", "Path to file containing token [$MYCLI_TOKEN]")
  .addHelpText("after", `
Examples:
  $ mycli auth login --token-file ~/.mycli/token
  $ MYCLI_TOKEN=abc mycli auth login`)
  .action(handle_login);
```

**Typer** renders the command docstring as help, but re-wraps paragraphs — protect the examples block with `\b` (the Click no-rewrap marker) or put it in `epilog`:

```python
@app.command()
def login(token_file: Path = typer.Option(..., help="Path to file containing token [$MYCLI_TOKEN]")) -> None:
    """Authenticate with the registry.

    \b
    Examples:
      mycli auth login --token-file ~/.mycli/token
      MYCLI_TOKEN=abc mycli auth login
    """
```

**The usage line shows what you must type.** List the arguments, then each required flag, then `[options]`. Write a choice as `{--owner <owner> | --shared}` and a value that can repeat as `<file>...`. A description never says "Required": the usage line already does. Commander and Typer print required flags under the options by default, so build the usage line yourself when a flag is required.

**A description says what the value is.** Do not restate its type or default; the help already shows both. When another place already describes the same fact (an API field, a config key, a doc page), use its words, so there is one wording to maintain. A command's summary is a short title.

**One concept, one flag name** in every command and every program of the project. If an admin tool and a client tool both take a group, both call it `--group`. This extends the rule against synonyms for the standard flags below to the project's own flags.

**Root help shows each command's signature when the name alone doesn't.** Commander's and Typer's default root `--help` both render a bare name + one-liner table (or, in Python's stdlib `argparse`, an even terser `{cmd1,cmd2,...}` brace list) — no indication of which commands take a required argument versus an optional one. When a user can't tell from that list which commands need arguments, override the root help with an explicit `Commands:` block showing each subcommand's own signature:

```
Usage: mycli <command> [options]

Commands:
  login <token>       Authenticate with the registry.
  status [project]     Show sync status. Without a project, shows all.
  logout               Clear stored credentials.

Global options:
  -h, --help
  -v, --version
```

**Commander** — override at the root program with `addHelpText`:

```typescript
program.addHelpText("beforeAll", `
Commands:
  login <token>       Authenticate with the registry.
  status [project]     Show sync status. Without a project, shows all.
  logout               Clear stored credentials.`);
```

**Typer** — set `epilog` on the root callback rather than relying on the auto-generated command list.

**Verify before finishing:** actually run `--help` at the root, at one group, and at one leaf command, and confirm the examples render as separate lines. Help frameworks silently re-wrap or swallow formatting; running it is the only check that counts.

## Output

Two modes, always both supported:

| Mode | Behaviour |
|---|---|
| *(default)* | Human-readable, coloured only if stdout is a TTY |
| `--json` | Machine-readable JSON to stdout, no colour |

- **Streams:** results → stdout; errors, warnings, progress, debug → stderr, in both modes.
- **Colour and layout:** strip colour automatically when piped (`isTTY` / `isatty()`) or when `NO_COLOR` is set; also honour `--no-color`. In a terminal a list may be a table or an indented, wrapped listing. Piped, it is one record per line with no title, header, indentation, or wrapping, and a record with several fields separates them with tabs, so `grep`, `cut`, and `awk` work. Only the result goes to stdout, so `$(mycli …)` captures just the result.
- **A closed pipe is a normal end.** `mycli list | head` exits quietly with `0`, not with an error or a stack trace.
- **`--json` shape follows the backend:**
  - **A command that calls an API** prints the API's response unchanged. The API's documentation then describes the CLI's output too, and a field added to the API appears with no CLI change.
  - **Every other command** prints a JSON object documented in its help. A CLI with no API at all wraps every result so all commands look alike:
    ```json
    { "data": { ... } }
    ```
  - **Failures** have one shape in every CLI: printed to stderr, with the exit code telling success from failure.
    ```json
    { "error": { "code": "NOT_FOUND", "message": "...", "hint": "..." } }
    ```
    `message`, `code`, and `hint` are the minimum. Add fields such as a request id when the backend gives one.
- **State changes:** when a command modifies something, say what changed — `✓ Created project @example/my-project`, `✗ Failed to publish — version 1.0.1 already exists`.
- **Responsiveness:** show progress for anything long enough that the CLI would look frozen.

In Typer, make `--json` a global option on the root callback and stash it in `ctx.obj`; subcommands read it from `ctx`:

```python
@app.callback()
def main(ctx: typer.Context, json_output: bool = typer.Option(False, "--json")) -> None:
    ctx.ensure_object(dict)
    ctx.obj["json"] = json_output
```

## Flags

Use the standard names — do not invent synonyms:

| Flag | Short | Meaning |
|---|---|---|
| `--help` | `-h` | Show help |
| `--version` | | Show the stamped build version (`mycli/v0.3.1` for a release, the commit id for any other build; see `makefile`) |
| `--json` | | Machine-readable output |
| `--quiet` | `-q` | Hide messages and progress, never the result |
| `--dry-run` | | Preview without executing |
| `--no-color` | | Disable colour |
| `--no-input` | | Disable all prompts — fail if input is missing |
| `--output` | `-o` | Output file path |
| `--debug` | `-d` | Verbose debug output to stderr |

- **No secrets in flags** — they leak into `ps` and shell history. Take tokens via environment variables or `--token-file`, never `--token abc123`.
- Document environment-variable equivalents in help: `--token-file <path>   ... [$MYCLI_TOKEN]`.

## Non-Interactive by Default

These CLIs are called by scripts and AI agents. If a required argument or flag is missing, do not prompt — print `Error: --token-file is required` to stderr, then the brief usage line (not the full help), and exit `2`. With `--json`, print the usage error in the same failure shape as any other error, with the usage line as its `hint`. Support `--no-input` as an explicit contract that prompting is disabled.

Exception: explicitly interactive developer setup flows (`mycli init`, first-run config) may prompt. Keep prompting commands clearly separate from scriptable ones.

**Reading stdin is not prompting.** A `-` means stdin (or stdout) wherever a command takes or produces a file: `mycli data import -`. Read from stdin even when it is a TTY — the user may type and press Ctrl+D to end the input. Do not check `process.stdin.isTTY` / `sys.stdin.isatty()` to block or throw; that breaks piped and interactive use alike.

## Exit Codes

| Code | Meaning |
|---|---|
| `0` | Success |
| `1` | Runtime error (operation failed) |
| `2` | Usage error (wrong arguments, missing flags) |

Scripts and agents branch on these — always exit with the right one. In Typer, `raise typer.Exit(code=2)`.

## Configuration Precedence

Highest wins: **CLI flags → environment variables → project config (`.env`, `app.yaml`) → user config (`~/.config/<tool>/config.yaml`) → defaults.**

## Errors

Expected errors: plain language plus a suggested action. Say what happened in one sentence. The hint names the rule that was broken and a command that gets the user out, not a guess:

```
Error: Cannot write to output.json
  The file is read-only. Make it writable: chmod +w output.json
```

`"bob" is not your namespace. Yours is "alice".` helps; `Forbidden` does not.

Unexpected errors (bugs): short message, exit `1`, full stack trace only under `--debug`. In Python, catch at the top level in `main.py`.

## Thin Shell Over Core

A command handler does three things — validate input, call core, format output:

```typescript
// src/cli/commands/data_import.ts
import { importData } from "../../core/data_import.js";

export async function handle_data_import(file: string, opts: ImportOptions) {
  if (!file) {
    process.stderr.write("Error: file argument is required\n");
    process.exit(2);
  }
  const result = await importData(file, opts);          // core does the work
  if (opts.json) {
    // A CLI with no API behind it: the envelope. With an API, print its response as is.
    console.log(JSON.stringify({ data: result }));
  } else {
    console.log(`✓ Imported ${result.count} records`);
  }
}
```

Python is identical in shape: the Typer command function validates, calls `<package>.core.*`, prints. If a handler grows an `if`-tree of business rules, that logic belongs in core.

## Nice-to-Have

- **Suggest next steps** after multi-step operations: `✓ Project initialised.` then `Next: mycli auth login · mycli dev seed`.
- **`--dry-run`** on anything that deletes, overwrites, or modifies persistent state.
- **Additive changes only:** add flags and commands; never rename or change the behaviour of existing ones — scripts depend on them. Warn before removing.
- **Keep help and examples honest.** Help wraps to the terminal's width, so a snapshot test of it differs between a wide terminal and CI: pin the width in the test. Better still, run the examples in a test, so they cannot rot.
- **Extra exit codes only when a script needs to branch on them.** `0`, `1`, and `2` keep their meanings. Document any other code in the help, and reuse an existing convention where one exists (`124` for a timeout, as GNU `timeout` does).

## Checklist Before Finishing

Run through this against the actual built CLI, not from memory:

- [ ] `--help` works at every level, and **every command's help shows an `Examples:` section** (verified by running it)
- [ ] Root `--help` shows each command's signature (`<required>` / `[optional]`) wherever the name alone doesn't say which commands need arguments
- [ ] The usage line shows every required argument and flag
- [ ] Missing required argument → error on stderr + usage line + exit `2` (no prompt)
- [ ] `--json` supported everywhere, in the shape that matches the backend (API response as is, or the envelope), with failures in one shape on stderr
- [ ] Errors and progress go to stderr; results go to stdout
- [ ] Piped, or with `NO_COLOR` set: no colour, and a list is one record per line with no title, header, or wrapping
- [ ] No secrets accepted via flags
- [ ] No business logic in command handlers

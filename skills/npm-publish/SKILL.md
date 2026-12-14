---
name: npm-publish
description: Wires up a TypeScript or JavaScript package for publishing to the public npm registry (npmjs.com) or to an organization's private npm registry. Use this skill whenever someone creates a new npm package, wants to make an existing package publishable, or asks about publishing to npm, to an npm scope or to a private registry. Also use when someone sets up a TypeScript library, SDK or utility that other projects will depend on, even if they do not mention publishing. Also use when npm publish fails with E401, E402, E403, E404, E422 or EOTP, or when someone says "publish to npm", "npm login", "scoped package", "private registry" or "provenance". The fixes are covered here.
---

# npm Publish Setup

This skill sets up a TypeScript or JavaScript package for publishing to the
public npm registry, `https://registry.npmjs.org/`, or to the private registry
of an organization (see Publishing to a private registry). Work through the
steps in order. Each step builds on the previous one.

---

## Step 1: Verify registry access

```bash
npm whoami
```

If it prints your npm user name, you are signed in. If it fails with `E401` or
`ENEEDAUTH`, run `npm login` first. It signs you in to npmjs.com in the browser
and stores a token in `~/.npmrc`.

To publish under an organization scope (`@your-org/...`), your account must be
a member of that npm organization, with permission to publish. Your own scope
(`@your-user/...`) needs nothing more.

Turn on two-factor authentication for the account. Then `npm publish` asks for
a one-time code or a confirmation in the browser.

---

## Step 2: Check and fix the package name

Use lowercase kebab-case. npm refuses new names with capital letters.

- `@your-org/data-utils` ✓ (the scope is your npm user name, or an npm organization that you belong to)
- `data-utils` ✓ only if nobody owns it yet
- `@your-org/DataUtils` ✗ (capital letters)
- `data_utils` ✗ when `data-utils` exists (npm refuses a new name that differs from an existing one only in punctuation)

Check that an unscoped name is free:

```bash
npm view data-utils   # an E404 error means that the name is free
```

A scoped name saves the search for a free name. Name the package for what it
does, not for who made it.

---

## Step 3: Wire up package.json

Read the existing file first, and merge these fields into it. Do not overwrite
unrelated fields.

```json
{
  "name": "@your-org/your-package-name",
  "version": "0.1.0",
  "description": "What this package does",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/<owner>/<repo>.git"
  },
  "private": false,
  "publishConfig": {
    "access": "public",
    "registry": "https://registry.npmjs.org/"
  },
  "files": [
    "dist",
    "README.md",
    "llms.txt"
  ],
  "main": "./dist/index.js",
  "types": "./dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js"
    }
  },
  "scripts": {
    "prepublishOnly": "bun run build"
  }
}
```

**Why each field matters:**

- `"license"`: the SPDX identifier of the license in your `LICENSE` file. A
  public package without a license gives others no clear right to use it.
- `"repository"`: links the npm page to the source. When you publish with
  provenance, npm also checks it against the GitHub repository that built the
  package (see Publishing from CI).
- `"private": false`: permits publishing explicitly. If `"private": true` is
  set, npm refuses to publish.
- `"publishConfig.access": "public"`: a scoped package is restricted by
  default, and a restricted package needs a paid npm plan. This field makes the
  first publish public. An unscoped package is always public.
- `"publishConfig.registry"`: sends `npm publish` to npmjs.com, even when a
  project or user `.npmrc` points `registry` at a mirror or a company registry.
- `"files"`: the allow list of what gets published. Only `dist/`, `README.md`
  and `llms.txt` go to the registry, and npm always adds `package.json` and the
  license file. Source files, tests, configuration and secrets stay out. What
  is not listed here does not ship.
- `"exports"`: TypeScript reads the conditions in order, so `types` goes first.
- `"prepublishOnly"`: builds the package before every publish, so a stale or
  missing `dist/` never ships.

Adjust `main`, `types` and `exports` to the actual output of your build tool.
If you also emit CommonJS, add `"require": "./dist/index.cjs"` inside
`exports["."]`.

---

## Step 4: Add a Makefile publish target

Add a `publish` target to the `Makefile`. It depends on `build`, so the package
is always compiled fresh. Like every target, it carries a `## description`, so
`make help` stays complete (the self-describing Makefile rule, owned by
`makefile`):

```makefile
publish: build ## Publish to the npm registry
	npm publish
```

If no `Makefile` exists yet, create one with `makefile`: the standard verbs
wired to Bun, with the self-describing `help` as the default goal.

```makefile
.DEFAULT_GOAL := help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install all dependencies
	bun install

build: ## Type-check and emit dist/
	bun run build

test: ## Run all tests
	bun test

publish: build ## Publish to the npm registry
	npm publish
```

We use `bun` for everything except `npm publish`. The npm CLI is the reference
client for the registry: sign-in, two-factor prompts, provenance and trusted
publishing all work with it.

Also make sure that `package.json` has a `build` script that produces `dist/`.
The `build` target of the Makefile calls it:

```json
"scripts": {
  "build": "tsc",
  "prepublishOnly": "bun run build"
}
```

Replace `tsc` with your build tool (`tsup`, `vite build` and so on).

---

## Step 5: Add llms.txt

`llms.txt` is the file that an LLM, or a developer in a hurry, reads to *use*
your package without reading its source. The test: can an LLM read this file
alone and correctly write code that calls your API? Put it at the package
root. It ships with the package through `files` above.

```
# <package-name>

> <One sentence: what this package does.>

## Install

npm install <package-name>

## Key Concepts

- <Concept>: <one-line definition, only the concepts needed to use the API>

## API

<function/class>(<typed signature>): <return type>
  <One-line description.>

## Examples

<One or two complete, runnable examples covering the main use cases.>
```

Leave out the vision, the design decisions and the internal architecture. None
of them helps a caller use the API. Update the file in the same change whenever
the public API changes (`preflight` checks this).

---

## Step 6: Pre-publish checklist

Before the first publish, verify:

- [ ] The package name is lowercase kebab-case, and it is free or under a scope that you control
- [ ] `bun run build` produces `dist/`: run it and confirm that `ls dist/` shows output
- [ ] `npm pack --dry-run` lists only what you mean to ship
- [ ] `README.md` exists and describes what the package does. npm shows it on the package page.
- [ ] `LICENSE` exists, and `license` in `package.json` names it
- [ ] `repository` in `package.json` points at the source repository
- [ ] `llms.txt` exists and matches the current public API
- [ ] `version` in `package.json` is set (start at `0.1.0` for a new package)
- [ ] `npm whoami` prints your user name
- [ ] No project-level `.npmrc` with credentials exists in the repository. Check with `cat .npmrc 2>/dev/null`. If one exists, add `.npmrc` to `.gitignore` at once. Credentials belong in `~/.npmrc` or in a CI secret, never in the repository.

---

## Publishing

```bash
# Bump the version before every publish
npm version patch    # bug fixes
npm version minor    # new features, backwards compatible
npm version major    # breaking changes

# Build and publish
make publish
```

In a single-package repository, `npm version` does three things: it updates
`version` in `package.json`, commits that change, and creates a git tag
(`v0.1.1`). Start from a clean working tree, and push the tag afterwards:

```bash
git push --follow-tags
```

In a monorepo (npm workspaces), it does not commit or tag.
`npm version patch -w <package-dir>` only edits the `package.json` of that
package. Commit and tag yourself, and name the tag after the package, so that
two packages released at the same version never collide:

```bash
npm version patch -w packages/foo
NAME=$(node -p "require('./packages/foo/package.json').name")
VERSION=$(node -p "require('./packages/foo/package.json').version")
git commit -am "Release $NAME@$VERSION"
git tag -a "$NAME@$VERSION" -m "Release $NAME@$VERSION"
git push --follow-tags
```

The tag is the version that a running program reports (`makefile` explains the
stamp).

`make publish` runs `build` and then `npm publish`. The `prepublishOnly`
script adds a second safety net: the build always runs.

A published version is permanent. npm never accepts the same version number
again, even after `npm unpublish`. Look at `npm pack --dry-run` before each
first publish of a version.

### Publishing from CI

Prefer trusted publishing to a stored token. On npmjs.com, open the settings of
the package and add your GitHub Actions workflow as its trusted publisher. The
workflow then needs permission to request an identity token, and
`npm publish` needs no token. npm also attaches provenance: a signed statement
of the repository and the workflow that built the package.

```yaml
permissions:
  contents: read
  id-token: write
```

A trusted publisher belongs to a package, so publish the first version of a new
package from your machine. If you cannot use trusted publishing, store a
granular access token with publish permission as a CI secret, with the
shortest expiry that works.

---

## Publishing to a private registry

The private npm registry of an organization holds packages that must not be
public. The steps above stay the same, with these changes.

**Find the address in the project.** The registry address and the scope come
from the project, never from memory: `publishConfig.registry` in
`package.json`, a scope line in the project's `.npmrc`, or the project's
`AGENTS.md` or README. If none of them names one, ask the person. Never guess
an address.

**Use the scope of the organization.** Anyone can register an unscoped name on
npmjs.com, and an install can then fetch their package instead of yours. A
scope that maps to the private registry prevents that.

**Point the package at the registry**, in `package.json`:

```json
"publishConfig": {
  "registry": "https://npm.example.internal/"
}
```

This field keeps the package away from npmjs.com, even when an `.npmrc` points
elsewhere. Check it before the first publish: a private package that reaches
npmjs.com is public at once.

**Map the scope for installs.** A project `.npmrc` that holds only the scope
line, and no token, can be committed. Every project that installs the package
needs the same line:

```ini
@your-org:registry=https://npm.example.internal/
```

The token goes in `~/.npmrc` under the host of the registry
(`//npm.example.internal/:_authToken=...`), or the sign-in tool of the
organization writes it there. Never commit it.

**Sign in.** `npm whoami --registry https://npm.example.internal/` prints your
user name when you are signed in. If it fails, sign in the way the
organization says: `npm login --registry <url>`, or its own sign-in tool.

**Use `npm publish`.** `bun publish` does not work reliably against registries
that use HTTP Basic Auth.

**License.** For a package that is only for the organization, set
`"license": "UNLICENSED"`. Trusted publishing and provenance from npmjs.com,
and the `LICENSE` item of the checklist, do not apply to a private registry.
The rest of the checklist does.

---

## Common issues

**"This package has been marked as private"**: remove `"private": true` from
`package.json`, or set it to `false`.

**E402 Payment Required, on the first publish of a scoped package**: scoped
packages are restricted by default. Set `publishConfig.access` to `"public"`.

**E403 Forbidden**: someone else owns the name, your account cannot publish to
the scope, or the version already exists. Choose another name, ask an owner of
the organization for publish permission, or bump the version.

**E404 Not Found, on publish**: the scope does not exist, or you are not a
member of it. npm answers 404 when you have no access.

**EOTP, or "This operation requires a one-time password"**: the account needs
two-factor authentication to publish. Run `npm publish --otp <code>` with a
code from your authenticator app.

**E401 Unauthorized, or ENEEDAUTH**: you are not signed in, or your token
expired or was revoked. Run `npm login` again. For a private registry, sign in
again the way the organization says.

**E404 when another project installs a private package**: that project has no
scope line for the private registry in its `.npmrc`, so npm looks on
npmjs.com.

**E422, when publishing with provenance**: `repository.url` in `package.json`
does not match the GitHub repository that ran the workflow. Correct the field.

**Published to the wrong registry**: `publishConfig.registry` is missing, and an
`.npmrc` points `registry` elsewhere. That field is what routes `npm publish`
to npmjs.com.

**`dist/` is empty or missing**: `bun run build` failed or never ran. Fix the
build first. `prepublishOnly` catches this on later publishes.

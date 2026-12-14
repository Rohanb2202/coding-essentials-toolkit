---
name: pypi-publish
description: Wires up a Python package for publishing to the public Python Package Index (pypi.org), with a rehearsal on TestPyPI, or to an organization's private package index. Use this skill whenever someone creates a new Python package, wants to make an existing package publishable, or asks about publishing to PyPI or to a private index. Also use when someone sets up a Python library or utility that other projects will depend on, even if they do not mention publishing. Also use when uv publish or twine fails with 403 Forbidden, "File already exists" or a name that is too similar to another, or when someone says "publish to PyPI", "TestPyPI", "trusted publishing", "PyPI token" or "internal PyPI". The fixes are covered here.
---

# PyPI Publish Setup

This skill sets up a Python package for publishing to the Python Package
Index, `pypi.org`, or to the private index of an organization (see Publishing
to a private index). Work through the steps in order.

---

## Step 1: Verify registry access

PyPI accepts an upload with an API token or through trusted publishing, never
with your password.

1. Create an account on `pypi.org`, and turn on two-factor authentication.
   PyPI requires it.
2. For rehearsals, create an account on `test.pypi.org`. TestPyPI is a
   separate index, with separate accounts and separate tokens.
3. To upload from your machine, create an API token in the account settings.
   The first upload of a new project needs a token for the whole account.
   After that upload, replace it with a token for the one project.
4. Give the token to `uv publish` through the environment variable
   `UV_PUBLISH_TOKEN`. Read it from your password manager. Never commit it, and
   never put it in `pyproject.toml`.

To upload from CI, use trusted publishing instead (see Publishing from CI). It
needs no token.

---

## Step 2: Check and fix the package name

The distribution name must be free on PyPI. Open
`https://pypi.org/project/<name>/`. A "Not Found" page means that no project
uses the name. PyPI treats case, `-`, `_` and `.` as the same, so `Data_Utils`
and `data-utils` are one name. An upload still fails if the name is reserved
or too similar to an existing project.

Use lowercase kebab-case:

- `data-utils` ✓
- `DataUtils` ✗ (camelCase)

The import name, which Python code uses, has underscores: `data_utils`. Both
names refer to the same package. The index uses the hyphenated form, and
Python imports use the underscore form.

---

## Step 3: Wire up pyproject.toml

Use `pyproject.toml` as the single source of truth: no `setup.py`, no
`setup.cfg`. Use `hatchling` as the build backend. It is fast and needs no
configuration for standard layouts.

```toml
[build-system]
requires = ["hatchling>=1.27"]
build-backend = "hatchling.build"

[project]
name = "your-package"
version = "0.1.0"
description = "What this package does"
readme = "README.md"
requires-python = ">=3.11"
license = "MIT"
license-files = ["LICENSE"]
authors = [{ name = "Your Name" }]
dependencies = []

[project.urls]
Source = "https://github.com/<owner>/<repo>"
Issues = "https://github.com/<owner>/<repo>/issues"

[tool.hatch.build.targets.wheel]
packages = ["src/your_package"]

[tool.hatch.build.targets.sdist]
exclude = [
  "tests/",
  "docs/",
  "scripts/",
  ".github/",
  ".venv/",
]
```

**Why each section matters:**

- `[build-system]`: tells uv and pip how to build the package. Version 1.27 is
  the first hatchling that reads the `license` expression below.
- `[project]`: the metadata that PyPI shows. The `readme` becomes the project
  page.
- `license` and `license-files`: the SPDX expression of your license, and the
  file that holds its text. A public package without a license gives others no
  clear right to use it.
- `[project.urls]`: the links in the sidebar of the project page.
- `[tool.hatch.build.targets.wheel]`: the allow list of what gets published.
  Only the source package goes in. Tests, scripts and configuration stay out.
- `[tool.hatch.build.targets.sdist]`: keeps development-only directories out of
  the source distribution too.

**Source layout:** put the package code under `src/your_package/`. Libraries
use this layout because it prevents an accidental import of the uninstalled
package during development.

```
your-project/
├── src/
│   └── your_package/
│       ├── __init__.py
│       └── ...
├── tests/
├── LICENSE
├── pyproject.toml
└── README.md
```

---

## Step 4: Add a Makefile publish target

The `publish` target depends on `build`. Like every target, it carries a
`## description`, so `make help` stays complete (the self-describing Makefile
rule, owned by `makefile`):

```makefile
build: ## Build the distribution
	uv build

publish: build ## Publish to PyPI
	uv publish
```

If no `Makefile` exists yet, create one with `makefile`: the standard verbs
wired to uv, with the self-describing `help` as the default goal.

```makefile
.DEFAULT_GOAL := help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install all dependencies
	uv sync

build: ## Build the distribution
	uv build

test: ## Run all tests
	uv run pytest

publish: build ## Publish to PyPI
	uv publish
```

`uv publish` reads the token from `UV_PUBLISH_TOKEN`. In GitHub Actions, it
uses trusted publishing when the workflow can request an identity token.

---

## Step 5: Add llms.txt

`llms.txt` is the file that an LLM, or a developer in a hurry, reads to *use*
your package without reading its source. The test: can an LLM read this file
alone and correctly write code that calls your API? Put it at the project
root, next to `README.md`.

```
# <package-name>

> <One sentence: what this package does.>

## Install

pip install <package-name>

## Key Concepts

- <Concept>: <one-line definition, only the concepts needed to use the API>

## API

<function/class>(<typed signature>) -> <return type>
  <One-line description. Import from <package_name>.>

## Examples

<One or two complete, runnable examples covering the main use cases.>
```

Leave out the vision, the design decisions and the internal architecture. None
of them helps a caller use the API. Update the file in the same change whenever
the public API changes (`preflight` checks this).

---

## Step 6: Pre-publish checklist

- [ ] The package name is lowercase kebab-case, and no project on PyPI uses it
- [ ] `src/your_package/__init__.py` exists
- [ ] `README.md` exists and describes what the package does. PyPI shows it as the project page.
- [ ] `LICENSE` exists, and `license` in `pyproject.toml` names it
- [ ] `llms.txt` exists and matches the current public API
- [ ] `version` in `pyproject.toml` is set (start at `0.1.0`)
- [ ] `uv build` succeeds and produces files in `dist/`
- [ ] `uvx twine check dist/*` passes. It finds a README that PyPI cannot render.
- [ ] A token is in `UV_PUBLISH_TOKEN`, or a trusted publisher is set up

---

## Publishing

```bash
# Bump the version before every publish
uvx hatch version patch   # bug fixes
uvx hatch version minor   # new features, backwards compatible
uvx hatch version major   # breaking changes

# Commit and tag the release, then push the tag
VERSION=$(uvx hatch version)
git commit -am "Release v$VERSION"
git tag -a "v$VERSION" -m "Release v$VERSION"
git push --follow-tags

# Build and publish
make publish
```

`uvx hatch version` updates `version` in `pyproject.toml` in place. It is the
Python counterpart of `npm version`. Unlike npm, it does not commit or tag, so
you do both. The tag matters: it is the version that a running program reports
for a release build (`makefile` explains the stamp). Make it annotated (`-a`),
so that `git push --follow-tags` pushes it, and start from a clean working
tree.

In a monorepo, name the tag after the package, `<package>@$VERSION` instead of
`v$VERSION`, so that two packages released at the same version never collide.

`make publish` runs `uv build` and then `uv publish`. Always bump the version
first. PyPI refuses a file that it already holds, and it never accepts the same
file name again, even after you delete a release.

**Rehearse the first release on TestPyPI.** Upload with a TestPyPI token, then
install the package from TestPyPI in a fresh virtual environment, and import
it:

```bash
UV_PUBLISH_TOKEN=<TestPyPI token> uv publish --publish-url https://test.pypi.org/legacy/
python3 -m venv /tmp/try-your-package
/tmp/try-your-package/bin/pip install --index-url https://test.pypi.org/simple/ \
  --extra-index-url https://pypi.org/simple/ your-package
/tmp/try-your-package/bin/python -c "import your_package"
```

### Publishing from CI

Use trusted publishing. It needs no stored token. On pypi.org, open the
publishing settings of the project and add a trusted publisher: the GitHub
repository, the workflow file and, if you use one, the environment. For a
project that does not exist yet, add a pending publisher from the publishing
page of your account. The first upload from the workflow then creates the
project. The workflow needs permission to request an identity token, and
`uv publish` finds the credentials by itself.

```yaml
permissions:
  contents: read
  id-token: write
```

---

## Installing your package in another project

Once published, other projects add it as a dependency:

```bash
uv add your-package
```

uv resolves it from PyPI. No index configuration is needed.

---

## Publishing to a private index

The private package index of an organization holds packages that must not be
public. The steps above stay the same, with these changes.

**Find the address in the project.** The index address comes from the
project, never from memory: a `[[tool.uv.index]]` entry in `pyproject.toml`,
or the project's `AGENTS.md` or README. If none of them names one, ask the
person. Never guess an address.

**Name the index in `pyproject.toml`**, with one address for installs and one
for uploads:

```toml
[[tool.uv.index]]
name = "internal"
url = "https://pypi.example.internal/simple"
publish-url = "https://pypi.example.internal/"
```

**Publish to it by name**, in the Makefile:

```makefile
publish: build ## Publish to the private index
	uv publish --index internal
```

**Keep the credentials out of the repository.** `uv publish` reads them from
`UV_PUBLISH_TOKEN`, from `UV_PUBLISH_USERNAME` and `UV_PUBLISH_PASSWORD`, or
from `~/.netrc`. The sign-in tool of the organization can write them there.
Never commit them, and never put them in `pyproject.toml`.

**Install it in other projects.** Add the same `[[tool.uv.index]]` entry,
without `publish-url`, and run `uv add your-package`. uv looks in the indexes
in the order that `pyproject.toml` lists them, before PyPI, and it stops at the
first index that has the package. So a public package with the same name does
not replace yours.

For a package that is only for the organization, set
`license = "LicenseRef-Proprietary"`, and keep `license-files` only if a file
in the repository holds the terms. The TestPyPI rehearsal, trusted publishing
from pypi.org and the `LICENSE` item of the checklist do not apply to a
private index. The rest of the checklist does.

---

## Common issues

**403 Forbidden**: the token is wrong or revoked, or it belongs to the other
index. A TestPyPI token does not work on PyPI, and a PyPI token does not work
on TestPyPI. A token for one project does not work for another project. If the
message says that you are not allowed to upload to the project, someone else
owns the name. Choose another name.

**400 "File already exists"**: the index already holds that version, or
`dist/` still holds files from an earlier build. Bump the version, delete
`dist/`, and build again.

**400 "is too similar to an existing project"**: choose another name.

**401 or 403 from a private index**: the credentials expired or were revoked.
Sign in again the way the organization says.

**404 on upload to a private index**: some PyPI-compatible servers expect
uploads at `/legacy/`. Set `publish-url` to
`https://pypi.example.internal/legacy/` and try again.

**400 "The description failed to render"**: PyPI cannot render the README. Run
`uvx twine check dist/*` to see why.

**Package not found right after publishing**: the index can take a short time
to show a new release. Run `uv pip install your-package --refresh` to bypass
the cache.

**Import fails after install**: the `packages` path in
`[tool.hatch.build.targets.wheel]` does not match the actual directory name
(underscores, not hyphens).

#!/usr/bin/env bash
# Toolkit integrity checks: skill frontmatter, role components, and whether
# the real 'skills' CLI discovers every skill here. Run via `make test`.
# Exits non-zero on any failure.
set -euo pipefail
cd "$(dirname "$0")/.."

fail=0

# Every authored SKILL.md under skills/, at any depth. Install targets are
# outputs, not sources.
skill_files=$(find skills -name SKILL.md -not -path '*/.claude/*' -not -path '*/.agents/*' | sort)

# Skills: frontmatter name matches its folder, description present.
while IFS= read -r f; do
  [[ -n "$f" ]] || continue
  dir=$(dirname "$f")
  name=$(basename "$dir")
  fm_name=$(awk -F': ' '/^name:/ {print $2; exit}' "$f")
  if [[ "$fm_name" != "$name" ]]; then
    echo "FAIL  $name: frontmatter name '$fm_name' does not match folder ($dir)"
    fail=1
  fi
  desc=$(awk -F': ' '/^description:/ {print $2; exit}' "$f")
  if [[ -z "$desc" ]]; then
    echo "FAIL  $name: missing or empty description"
    fail=1
  fi
done <<<"$skill_files"

local_skills=$(while IFS= read -r f; do
  [[ -n "$f" ]] && basename "$(dirname "$f")"
done <<<"$skill_files" | sort -u)

# Role components: every Markdown file under a skill's assets/roles/<slot>/ is a
# behavioural component the roles script loads at switch time.
component_files=$(find skills -path '*/assets/roles/*/*.md' | sort)
while IFS= read -r f; do
  [[ -n "$f" ]] || continue
  slot=$(basename "$(dirname "$f")")
  name=$(basename "$f" .md)
  case "$slot" in
    identities | stances | styles) ;;
    *)
      echo "FAIL  $f: unknown component slot '$slot' (expected identities, stances or styles)"
      fail=1
      continue
      ;;
  esac
  fm_name=$(sed -n 's/^name: //p' "$f" | head -1)
  if [[ "$fm_name" != "$name" ]]; then
    echo "FAIL  $f: frontmatter name '$fm_name' does not match filename '$name'"
    fail=1
  fi
  desc=$(sed -n 's/^description: //p' "$f" | head -1)
  if [[ -z "$desc" ]]; then
    echo "FAIL  $f: missing or empty description"
    fail=1
  elif [[ "$desc" == *": "* && "$desc" != \"* && "$desc" != \'* ]]; then
    echo "FAIL  $f: description contains an unquoted ': ' — quote it or rephrase"
    fail=1
  fi
  marker=$(sed -n 's/^marker: //p' "$f" | head -1)
  if [[ "$slot" == "styles" && -n "$marker" ]]; then
    echo "FAIL  $f: an answering style must not declare a marker"
    fail=1
  elif [[ "$slot" != "styles" && -z "$marker" ]]; then
    echo "FAIL  $f: missing marker (identities and stances must declare one)"
    fail=1
  fi
  if [[ "$slot" != "identities" ]] && grep -q '^keep-coding-instructions:' "$f"; then
    echo "FAIL  $f: keep-coding-instructions belongs only on an identity"
    fail=1
  fi
done <<<"$component_files"

# Ground truth: ask the real 'skills' CLI which skills it discovers here. This
# catches silent drops the checks above cannot, such as frontmatter that is
# invalid YAML (an unquoted colon-space in a description).
if command -v skills >/dev/null 2>&1; then
  discovered=$(skills add . --list --full-depth 2>&1 | awk '/^│    [A-Za-z0-9]/ {sub(/^│    /, ""); print}')
  if [[ -z "$discovered" ]]; then
    echo "FAIL  ground-truth discovery returned nothing — 'skills add . --list --full-depth' output format may have changed; check tests/validate.sh"
    fail=1
  else
    while IFS= read -r f; do
      [[ -n "$f" ]] || continue
      name=$(basename "$(dirname "$f")")
      if ! grep -qxF "$name" <<<"$discovered"; then
        echo "FAIL  $name: not discovered by the 'skills' CLI (run 'skills add . --list --full-depth' to see why)"
        fail=1
      fi
    done <<<"$skill_files"
  fi
else
  echo "SKIP  ground-truth discovery check: 'skills' CLI not on PATH"
fi

if [[ $fail -eq 0 ]]; then
  echo "OK: $(grep -c . <<<"$local_skills") skills validated"
fi
exit $fail

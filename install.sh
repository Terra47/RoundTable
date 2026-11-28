#!/usr/bin/env bash
# Installs RoundTable into a project folder (macOS, Linux, Git Bash).
#
# Copies the core and the modules of one language into <target>/roundtable,
# then creates or extends CLAUDE.md (and optionally AGENTS.md and the Cursor
# rule) so the AI reads the core once per session. It never overwrites an
# existing file unless you pass --force, uses no network and deletes nothing.
#
# Usage: ./install.sh [--lang en|pt-br|es] [--target DIR] [--tools claude,agents,cursor|all]
#                     [--dry-run] [--force]

set -euo pipefail

target="$PWD"
lang="en"
tools="claude"
dry=0
force=0

while [ $# -gt 0 ]; do
  case "$1" in
    --lang) lang="${2:-}"; shift 2 ;;
    --target) target="${2:-}"; shift 2 ;;
    --tools) tools="${2:-}"; shift 2 ;;
    --dry-run) dry=1; shift ;;
    --force) force=1; shift ;;
    -h|--help) sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

case "$lang" in en|pt-br|es) ;; *) echo "Language must be en, pt-br or es." >&2; exit 1 ;; esac
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
src="$here/$lang"
[ -f "$src/CORE.md" ] || { echo "Language folder not found: $src" >&2; exit 1; }
[ -d "$target" ] || { echo "Target folder not found: $target" >&2; exit 1; }
target="$(cd "$target" && pwd)"
[ "$tools" = "all" ] && tools="claude,agents,cursor"
has_tool() { case ",$tools," in *",$1,"*) return 0 ;; *) return 1 ;; esac; }

say() { printf '%s\n' "$1"; }
write_lf() { # write_lf <source file> <destination file>
  [ "$dry" = 1 ] && return 0
  mkdir -p "$(dirname "$2")"
  tr -d '\r' < "$1" > "$2"
}

[ "$dry" = 1 ] && say "Dry run: nothing will be written."

# 1) core and modules
dest="$target/roundtable"
if [ -d "$dest" ] && [ "$force" = 0 ]; then
  say "roundtable/ already exists and was left as it is (use --force to update it)."
else
  count=0
  while IFS= read -r f; do
    rel="${f#"$src"/}"
    write_lf "$f" "$dest/$rel"
    count=$((count + 1))
  done < <(find "$src" -type f ! -path "$src/adapters/*" | sort)
  say "roundtable/ installed ($lang, $count files)."
fi

# 2) adapters
add_pointer() { # add_pointer <destination file> <adapter file>
  file="$1"; adapter="$2"; name="$(basename "$file")"
  if [ -f "$file" ]; then
    if grep -q 'roundtable/CORE.md' "$file"; then say "$name already points to RoundTable."; return 0; fi
    if [ "$dry" = 0 ]; then
      body="$(grep -v '^# ' "$adapter" | tr -d '\r' | sed '/./,$!d')"
      [ -n "$(tail -c1 "$file")" ] && printf '\n' >> "$file"
      printf '\n%s\n' "$body" >> "$file"
    fi
    say "$name existed: the RoundTable lines were added at the end."
  else
    write_lf "$adapter" "$file"
    say "$name created."
  fi
}

has_tool claude && add_pointer "$target/CLAUDE.md" "$src/adapters/CLAUDE.md"
has_tool agents && add_pointer "$target/AGENTS.md" "$src/adapters/AGENTS.md"
if has_tool cursor; then
  rule="$target/.cursor/rules/roundtable.mdc"
  if [ -f "$rule" ] && [ "$force" = 0 ]; then
    say "Cursor rule already exists and was left as it is."
  else
    write_lf "$src/adapters/cursor/roundtable.mdc" "$rule"
    say "Cursor rule created."
  fi
fi

say ""
say "Done. Open your AI tool in this folder and work as usual: it reads roundtable/CORE.md once per session."

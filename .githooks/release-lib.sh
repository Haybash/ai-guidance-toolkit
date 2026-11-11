# Shared definitions for the release scripts in this folder; sourced, not run.

# Repository-only paths, outside the release content (see AGENTS.md). Every
# other tracked file is release content: a release's annotated tag vX.Y.Z fixes
# it, and main must match the tag of the release its release.json declares.
repo_only="AGENTS.md CLAUDE.md .gitignore .githooks"

# Releases made before tags became the release record. Their history is in
# versioning.md, they have no SKILL.md or CHANGELOG.md, and their tagged commits
# keep their source archives under releases/<version>/. Never add to this list.
legacy_releases="1.0.0 1.0.1 1.1.0"

fail() { echo "${0##*/}: $*" >&2; exit 1; }

# Succeeds for a three-part X.Y.Z version without leading zeros.
valid_version() {
  printf '%s\n' "$1" | grep -Eq '^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$'
}

# Prints a top-level string field of the release.json text on standard input.
manifest_field() { sed -n "s/^ *\"$1\": *\"\\([^\"]*\\)\".*/\\1/p" | head -n 1; }

# same_content <commit> <commit>: succeeds when both have identical release
# content, that is, identical tracked files apart from the repository-only paths.
same_content() {
  a=$1 b=$2
  set -- ':/'
  for p in $repo_only; do set -- "$@" ":(top,exclude)$p"; done
  git diff --quiet "$a" "$b" -- "$@"
}

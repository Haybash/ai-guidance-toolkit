# Shared definitions for the release scripts in this folder; sourced, not run.

# Repository-only paths, outside the release content (see .agent-rules/release.md). Every
# other tracked file is release content, which from 2.0.0 is the skill folder,
# README.md and the root copy of LICENSE: a release's
# annotated tag vX.Y.Z fixes it, and main must match the tag of the release its
# release.json declares.
repo_only="AGENTS.md CLAUDE.md .gitignore .gitattributes .githooks tests/ .agent-rules/ docs/"

# The skill folder, which holds the kit's files from 2.0.0 on.
skill_dir="skills/ai-guidance-toolkit"

# Releases whose files sit at the repository root, made before the skill folder.
# Never add to this list.
root_layout_releases="1.0.0 1.0.1 1.1.0 1.2.0"

# Releases made before tags became the release record. Their history is in
# versioning.md, they have no SKILL.md or CHANGELOG.md, and their tagged commits
# keep their source archives under releases/<version>/. Never add to this list.
legacy_releases="1.0.0 1.0.1 1.1.0"

# Operating-system metadata that CHECKSUMS neither lists nor counts as unlisted.
os_noise=".DS_Store Thumbs.db desktop.ini"

top=$(git rev-parse --show-toplevel 2>/dev/null)

fail() { echo "${0##*/}: $*" >&2; exit 1; }

# Succeeds for a three-part X.Y.Z version without leading zeros.
valid_version() {
  printf '%s\n' "$1" | grep -Eq '^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$'
}

# Sorts X.Y.Z versions, one per line, oldest first.
sort_versions() { sort -t. -k1,1n -k2,2n -k3,3n; }

# version_lt <a> <b>: succeeds when version a is older than version b.
version_lt() {
  [ "$1" != "$2" ] && [ "$(printf '%s\n%s\n' "$1" "$2" | sort_versions | head -n 1)" = "$1" ]
}

# Prints a top-level string field of the release.json text on standard input.
manifest_field() { sed -n "s/^ *\"$1\": *\"\\([^\"]*\\)\".*/\\1/p" | head -n 1; }

# Prints the SHA-256 of standard input as lowercase hex.
sha256() {
  if command -v sha256sum >/dev/null 2>&1; then sha256sum | cut -d ' ' -f 1
  elif command -v shasum >/dev/null 2>&1; then shasum -a 256 | cut -d ' ' -f 1
  else openssl dgst -sha256 -r | cut -d ' ' -f 1
  fi
}

# A release source is a commit, or WORKTREE for the files on disk.
src_has() {
  if [ "$1" = WORKTREE ]; then [ -f "$top/$2" ]; else git cat-file -e "$1:$2" 2>/dev/null; fi
}
src_cat() {
  if [ "$1" = WORKTREE ]; then cat "$top/$2"; else git cat-file blob "$1:$2" 2>/dev/null; fi
}

# Prints where a source keeps its release files: "$skill_dir/", or nothing for
# the root layout of releases up to 1.2.0.
kit_dir() { if src_has "$1" "$skill_dir/release.json"; then echo "$skill_dir/"; fi; }

# Prints the source's release.json, and the release it declares.
manifest_of() { src_cat "$1" "$(kit_dir "$1")release.json"; }
release_of() { manifest_of "$1" | manifest_field release; }

# same_content <commit> <commit>: succeeds when both have identical release
# content, that is, identical tracked files apart from the repository-only paths.
same_content() {
  a=$1 b=$2
  set -- ':/'
  for p in $repo_only; do set -- "$@" ":(top,exclude)$p"; done
  git diff --quiet "$a" "$b" -- "$@"
}

# Prints the files of the source's skill folder that CHECKSUMS covers, relative
# to the folder and sorted: every file except CHECKSUMS and operating-system
# metadata. On disk it also skips Python bytecode, so committing it leaves an
# unlisted file when using the generated CHECKSUMS.
skill_files() {
  if [ "$1" = WORKTREE ]; then
    (cd "$top/$skill_dir" && find . -name __pycache__ -prune -o -type f ! -name '*.pyc' -print | sed 's#^\./##')
  else
    git ls-tree -r --name-only "$1" -- "$skill_dir/" | sed "s#^$skill_dir/##"
  fi | awk -F/ -v noise=" $os_noise " '
    $0 != "CHECKSUMS" && index(noise, " " $NF " ") == 0' | LC_ALL=C sort
}

# Prints the CHECKSUMS text for the source: "<sha256>  <path>" per file, in the
# format that shasum -a 256 -c and sha256sum -c read.
checksums_text() {
  skill_files "$1" | while IFS= read -r f; do
    printf '%s  %s\n' "$(src_cat "$1" "$skill_dir/$f" | sha256)" "$f"
  done
}

# Prints "Rnn revision status" for each rule in the source's release.json.
rule_entries() {
  manifest_of "$1" |
    sed -n 's/^ *"\(R[0-9][0-9]*\)": *{.*"revision": *\([0-9][0-9]*\).*"status": *"\([a-z]*\)".*/\1 \2 \3/p'
}

# rule_text <commit> <Rnn>: prints the rule's section of the commit's
# bootstrap.md, from its heading to the next heading of level 1 to 3, without
# trailing blank lines.
rule_text() {
  src_cat "$1" "$(kit_dir "$1")bootstrap.md" | awk -v id="$2" '
    index($0, "### " id " — ") == 1 { p = 1 }
    p && n > 0 && /^(#|##|###) / { exit }
    p { line[++n] = $0 }
    END { while (n > 0 && line[n] == "") n--; for (i = 1; i <= n; i++) print line[i] }'
}

# rule_digest <commit> <Rnn>: prints the SHA-256 of the rule's text (rule_text,
# each line ending in LF), or nothing when the source has no section for it.
rule_digest() {
  t=$(rule_text "$1" "$2")
  if [ -n "$t" ]; then printf '%s\n' "$t" | sha256; fi
}

# rule_records <source> <release>: prints "Rnn revision digest release source"
# for each rule of the source that has a section in its bootstrap.md.
rule_records() {
  rule_entries "$1" | while read -r id rev _; do
    d=$(rule_digest "$1" "$id")
    if [ -n "$d" ]; then echo "$id $rev $d $2 $1"; fi
  done
}

# Prints rule-history.md for the source. Its index lists every distinct rule text
# released up to the source's release, current ones included: rule, revision,
# text digest and the releases it appeared in. Its entries hold the full text of
# every one that is not current: earlier revisions, and earlier wordings of a
# revision kept after an editorial change. Texts come from the source itself and
# from the older release tags in its history: tags on an ancestor commit that
# declares the tagged release. Later tags, such as a patch to an older release,
# never change a release's rebuilt history.
rule_history_text() {
  rel=$(release_of "$1")
  tab=$(printf '\t')
  head=$1
  [ "$head" = WORKTREE ] && head=HEAD
  records=$(
    for v in $(git tag -l 'v[0-9]*' | sed 's/^v//' | sort_versions); do
      valid_version "$v" && version_lt "$v" "$rel" || continue
      tagged=$(git rev-parse "v$v^{commit}")
      [ "$(release_of "$tagged")" = "$v" ] || continue
      git merge-base --is-ancestor "$tagged" "$head" 2>/dev/null || continue
      rule_records "$tagged" "$v"
    done
    rule_records "$1" "$rel"
  )
  # One line per distinct text, in rule and revision order, then by first
  # release: rule, revision, digest, releases, a source holding it, current (1/0).
  table=$(printf '%s\n' "$records" |
    ACTIVE=$(rule_entries "$1" | awk '$3 == "active" {print $1}') REL=$rel awk '
      BEGIN { n = split(ENVIRON["ACTIVE"], a, "\n"); for (i = 1; i <= n; i++) active[a[i]] = 1 }
      NF == 0 { next }
      {
        key = $1 " " $2 " " $3
        if (!(key in rels)) { order[key] = ++k; rels[key] = $4; src[key] = $5 }
        else rels[key] = rels[key] ", " $4
        if ($4 == ENVIRON["REL"] && ($1 in active)) cur[key] = 1
      }
      END {
        for (key in rels) {
          split(key, f, " ")
          printf "%s %08d %08d\t%s\t%s\t%s\t%s\t%s\t%d\n", f[1], f[2], order[key], f[1], f[2], f[3], rels[key], src[key], (key in cur)
        }
      }' | LC_ALL=C sort | cut -f 2-)
  printf '%s\n' "# Rule history" "" \
    "Earlier rule revisions for updates. Not current rules." "" \
    "Each entry below is the full text of one earlier rule text: an earlier revision," \
    "or an earlier wording of a revision that an editorial change replaced. The index" \
    "lists every rule text the kit has released, current ones included, with its" \
    "SHA-256 and the releases it appeared in. A target's lock file records the digest" \
    "of the text each rule was reconciled against; an update finds that text here, or" \
    "in [bootstrap.md](bootstrap.md#rule-catalog--adapt-do-not-paste-wholesale) when" \
    "it is current, as the previous source of the" \
    "[three-way reconciliation](versioning.md#reconciliation-procedure). A text digest" \
    "covers a rule's section from its heading line to the line before the next" \
    "heading of level 1 to 3, without trailing blank lines, each line ending in LF." \
    "The kit's release script generates this file from the release tags; do not edit" \
    "it." "" "## Index" "" \
    "| Rule | Revision | Text SHA-256 | Releases | Text |" \
    "| --- | --- | --- | --- | --- |"
  printf '%s\n' "$table" | while IFS=$tab read -r id rev d rels src cur; do
    rev=$((rev + 0))
    if [ "$cur" = 1 ]; then
      where="Current, in [bootstrap.md](bootstrap.md)"
    else
      where="[Below](#$(printf '%s' "$id" | tr 'A-Z' 'a-z')-revision-$rev-text-$(printf '%s' "$d" | cut -c 1-12))"
    fi
    printf '| %s | %s | `%s` | %s | %s |\n' "$id" "$rev" "$d" "$rels" "$where"
  done
  if ! printf '%s\n' "$table" | awk -F "$tab" '$6 == 0 {found = 1} END {exit !found}'; then
    printf '\n%s\n' "No rule has an earlier text yet."
    return
  fi
  printf '%s\n' "$table" | while IFS=$tab read -r id rev d rels src cur; do
    [ "$cur" = 1 ] && continue
    printf '\n## %s revision %s, text %s\n\n' "$id" "$((rev + 0))" "$(printf '%s' "$d" | cut -c 1-12)"
    printf 'Releases: %s. Text SHA-256: `%s`.\n\n' "$rels" "$d"
    rule_text "$src" "$id"
  done
}

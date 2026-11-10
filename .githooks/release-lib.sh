# Shared definitions for the release scripts in this folder; sourced, not run.

# The release set: the five toolkit source files, in archive order. Each
# release's SHA256SUMS lists them; its source.tar.gz holds them plus SHA256SUMS.
release_files="README.md bootstrap.md release.json remediation.md versioning.md"

# Releases built before build-release existed. They are final, so the strict
# archive-format checks skip them (1.0.1 carries macOS extended attributes).
# Never add to this list: a listed release silently loses those checks.
legacy_releases="1.0.0 1.0.1"

fail() { echo "${0##*/}: $*" >&2; exit 1; }

# Succeeds for a three-part X.Y.Z version without leading zeros.
valid_version() {
  printf '%s\n' "$1" | grep -Eq '^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$'
}

# Prints a top-level string field of the release.json text on standard input.
manifest_field() { sed -n "s/^ *\"$1\": *\"\\([^\"]*\\)\".*/\\1/p" | head -n 1; }

if command -v shasum >/dev/null 2>&1; then
  digest() { shasum -a 256 | cut -d' ' -f1; }
elif command -v sha256sum >/dev/null 2>&1; then
  digest() { sha256sum | cut -d' ' -f1; }
else
  fail "neither shasum nor sha256sum is available"
fi

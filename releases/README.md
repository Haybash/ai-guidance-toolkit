# AI Guidance Toolkit — preserved release index

**Kit author:** Aneez Bashorun. See [authorship and licensing](../README.md#authorship-and-licensing).

The public name and folder name are AI Guidance Toolkit; the current source
identifier is `ai-guidance-toolkit`.

For maintainers locating exact source baselines used by deployments. The
[manifest](../release.json) owns live release/rule/component metadata; the
[versioning workflow](../versioning.md) owns release and reconciliation procedures.
This index owns only preserved package locators, integrity pins and preparation
evidence. It is not another rulebook or proof of adoption in a target repository.

## 1.1.0 — minor release: rule refinements and diagnostic logging

- Kit identity: `ai-guidance-toolkit`.
- Source package: [1.1.0/source.tar.gz](1.1.0/source.tar.gz).
- File inventory: [1.1.0/SHA256SUMS](1.1.0/SHA256SUMS).
- Pinned inventory SHA-256:
  `c6763a98cde996cb4383e1660a7c2ff4cf013a25874eee6eefe266d8eb6555a9`.
- Pinned archive SHA-256:
  `36ef8947465d875a7cb7d41ac72cbb368fe869cfdadff4a4d468049004ae0d8e`.

Finalized on 2026-11-09. Adds R19 (diagnostic logging, split from R05) and
moves twelve rules and the bootstrap, remediation and versioning components to
revision 2; see the [release history](../versioning.md#release-history). Built
with `.githooks/build-release` as plain ustar without filesystem metadata
(uid/gid 0, mode 0644, times 2026-11-09 00:00 UTC, `gzip -n -9`), using bsdtar
3.5.3 (libarchive 3.5.3, zlib 1.2.12) and Apple gzip 448.80.1. A byte-identical
rebuild needs the same tools; the pinned digests are what verify the package.

## 1.0.1 — editorial patch: usage examples

- Kit identity: `ai-guidance-toolkit`.
- Source package: [1.0.1/source.tar.gz](1.0.1/source.tar.gz).
- File inventory: [1.0.1/SHA256SUMS](1.0.1/SHA256SUMS).
- Pinned inventory SHA-256:
  `92ca538244a13f89317d31c7e170d3bf4f9751bd0ea089c0820b7da57a440dad`.
- Pinned archive SHA-256:
  `ca0c9e46a5eb3f021de6febaa6469b6acaff44f13ace2baa0ad625da5323c501`.

Finalized on 2026-11-08. Adds the mode and remediation combinations quick
reference to the deployment guide; all rule/component revisions and the schema
remain 1. bootstrap.md and remediation.md are byte-identical to 1.0.0. Same
archive layout as 1.0.0. See the [release history](../versioning.md#release-history).

## 1.0.0 — initial production release

- Kit identity: `ai-guidance-toolkit`.
- Source package: [1.0.0/source.tar.gz](1.0.0/source.tar.gz).
- File inventory: [1.0.0/SHA256SUMS](1.0.0/SHA256SUMS).
- Pinned inventory SHA-256:
  `2de8ab64af6e03a49b5e1e065ac42bfa0ec2d6413e6a95ebfbfd9a5a0f0025dc`.
- Pinned archive SHA-256:
  `05cc77ceebc7665669b54bd431f10a72248b1db3b4dc08078860b6078869d60c`.

Finalized on 2026-11-08 as the first production source baseline. All eighteen rule
groups, four workflow/components and the metadata schema begin at revision/schema
1. The source archive contains the five finalized source files and this release's
inventory at its root; the inventory excludes itself. Future releases follow the
[versioning workflow](../versioning.md) and retain their exact source baselines.

## Integrity and preparation limits

This index records no target deployments. Production is the maintainer's
release designation, not deployment, client-loading or adherence evidence;
preparing a release does not publish it remotely.

Integrity pins are not publisher authentication, policy
approval or security guarantees; retain an approved provenance/reference when
distributing or adopting the package. Files are write-once by maintenance
convention, not OS-immutable. Inspect/verify archives without executing content
or automatically extracting them into a target.

The 1.0.1 archive also stores macOS extended attributes in pax headers:
`com.apple.provenance` on all six members, and `com.apple.quarantine` (flags, a
timestamp and a random identifier; no names, paths or URLs) on bootstrap.md and
remediation.md. macOS `tar` restores them on extraction. They do not change
member contents or the pinned digests. Archives from 1.1.0 on are built without
filesystem metadata.

Static Markdown/metadata/integrity checks and document-based selective-update
scenario review are preparation evidence only. No external target deployment,
fresh-client loading test, repository-wide adherence audit or application
remediation is asserted. Merged releases are tagged `vX.Y.Z` in the toolkit's
own repository; no launcher, updater or target-side tool or gate is created.

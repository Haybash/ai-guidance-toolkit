"""Check a release archive and print the SHA-256 of each true member.

Usage: python3 -I inspect-archive.py [--strict --released-on YYYY-MM-DD] NAME...
       < source.tar.gz

Python's tarfile lists every member, including AppleDouble "._" files that
macOS tar hides from its listings. On success this prints "<sha256>  <name>"
for each member. Otherwise it prints the problem and exits 1. The members must
be exactly the given names, all regular files. --strict also requires what
build-release produces: no extended (pax) headers, uid/gid 0 with empty owner
names, mode 0644, every timestamp at the release date's 00:00 UTC, and a gzip
header without a file name, comment, extra field or timestamp.
"""
import calendar
import hashlib
import io
import sys
import tarfile
import time
import zlib

# gzip header flags that carry metadata: FEXTRA, FNAME and FCOMMENT.
GZIP_METADATA_FLAGS = 0x04 | 0x08 | 0x10


def strict_problem(data, archive, members, released_on):
    """Return how the archive differs from build-release output, or None."""
    if archive.pax_headers or any(m.pax_headers for m in members):
        return "archive has extended (pax) headers, such as macOS metadata"
    odd = [m.name for m in members
           if (m.uid, m.gid, m.uname, m.gname, m.mode) != (0, 0, "", "", 0o644)]
    if odd:
        return ("members not owned by uid/gid 0 with empty owner names and mode "
                "0644: " + " ".join(odd))
    stamp = calendar.timegm(time.strptime(released_on, "%Y-%m-%d"))
    off = [m.name for m in members if m.mtime != stamp]
    if off:
        return f"members not timestamped {released_on} 00:00 UTC: " + " ".join(off)
    if data[3] & GZIP_METADATA_FLAGS or int.from_bytes(data[4:8], "little"):
        return "gzip header keeps a file name, comment, extra field or timestamp"
    return None


def inspect(data, expected, strict, released_on):
    """Return (lines, problem) for the gzip-compressed tar archive in data."""
    try:
        archive = tarfile.open(fileobj=io.BytesIO(data), mode="r:gz")
        members = archive.getmembers()
        names = [m.name[2:] if m.name.startswith("./") else m.name for m in members]
        if sorted(names) != sorted(expected):
            return None, "archive members are: " + " ".join(names)
        irregular = [m.name for m in members if not m.isreg()]
        if irregular:
            return None, "members that are not regular files: " + " ".join(irregular)
        problem = strict and strict_problem(data, archive, members, released_on)
        if problem:
            return None, problem
        lines = [f"{hashlib.sha256(archive.extractfile(m).read()).hexdigest()}  {name}"
                 for m, name in zip(members, names)]
    except (tarfile.TarError, OSError, EOFError, zlib.error) as err:
        return None, f"cannot read the archive: {err}"
    return lines, None


def main(args):
    strict, released_on, expected = False, "", []
    rest = iter(args)
    for arg in rest:
        if arg == "--strict":
            strict = True
        elif arg == "--released-on":
            released_on = next(rest, "")
        else:
            expected.append(arg)
    if strict:
        try:
            time.strptime(released_on, "%Y-%m-%d")
        except ValueError:
            print("--strict needs --released-on YYYY-MM-DD")
            return 2
    lines, problem = inspect(sys.stdin.buffer.read(), expected, strict, released_on)
    if problem:
        print(problem)
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

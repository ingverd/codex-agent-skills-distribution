#!/usr/bin/env python3
"""Build a reviewable diff from an explicit list of committed source files."""
import argparse
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ALLOWLIST = ROOT / "tools" / "allowlist.txt"
MARKERS = {
    "credential-shaped token": r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|ASIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-[A-Za-z0-9-]{15,}|ya29\.[A-Za-z0-9_-]{20,}|[0-9]{7,12}:[A-Za-z0-9_-]{30,})\b",
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    "absolute home path": r"(?:/(?:Users|home|root)/[A-Za-z0-9_.-]+|[A-Z]:[\\/]+Users[\\/]+[^\s\"'\\/]+)",
    "literal private IP": r"\b(?:192\.168\.\d{1,3}\.\d{1,3}|10\.(?:\d{1,3}\.){2}\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b",
    "credential assignment": r"\b(?:password|passwd|secret|api[_-]?key|access[_-]?token|client[_-]?secret|auth[_-]?token|refresh[_-]?token|bearer)\s*[:=]\s*[\"']?[A-Za-z0-9+/_=-]{12,}",
}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
EXAMPLE_DOMAINS = {"example.com", "example.org", "example.net", "users.noreply.github.com"}

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.PIPE)

def safe_relative(value):
    p = PurePosixPath(value)
    if p.is_absolute() or len(p.parts) < 2 or any(
        item in ("", ".", "..") or item.startswith(".") for item in p.parts
    ) or "\\" in value or str(p) != value:
        raise ValueError(f"unsafe allowlist path: {value}")
    return p

def inspect_text(text, deny):
    found = [label for label, pattern in MARKERS.items() if re.search(pattern, text, re.I)]
    if any(email.rsplit("@", 1)[1].lower() not in EXAMPLE_DOMAINS for email in EMAIL.findall(text)):
        found.append("non-example email")
    if any(term.casefold() in text.casefold() for term in deny if term):
        found.append("local deny term")
    return found

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Local Git checkout containing the reviewed source")
    parser.add_argument("--ref", default="HEAD", help="Committed source revision (default HEAD)")
    parser.add_argument("--apply", action="store_true", help="Write approved files after the complete validation pass")
    parser.add_argument("--deny", action="append", default=[], metavar="LITERAL",
                        help="Additional private identifier to reject; never printed or stored")
    args = parser.parse_args()
    source = args.source.resolve()
    if source == ROOT or ROOT in source.parents or source in ROOT.parents:
        raise ValueError("use a separate source checkout")
    if args.ref.startswith("-"):
        raise ValueError("invalid source revision")
    ref = git(source, "rev-parse", "--verify", args.ref + "^{commit}").decode().strip()
    paths = [line.strip() for line in ALLOWLIST.read_text(encoding="utf-8").splitlines()
             if line.strip() and not line.startswith("#")]
    if len(set(paths)) != len(paths):
        raise ValueError("duplicate allowlist entry")
    candidates = []
    failures = []
    for path in paths:
        relative = safe_relative(path)
        # Read only normal tracked blobs at the resolved commit; never follow source symlinks.
        record = git(source, "ls-tree", "-z", ref, "--", path)
        if not record or record.count(b"\0") != 1:
            failures.append(f"{path}: missing or ambiguous tracked file")
            continue
        meta, name = record.rstrip(b"\0").split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        if kind != "blob" or mode not in ("100644", "100755") or name.decode() != path:
            failures.append(f"{path}: not a regular tracked file")
            continue
        data = git(source, "cat-file", "blob", oid)
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            failures.append(f"{path}: non-UTF-8 content")
            continue
        if "\0" in text:
            failures.append(f"{path}: binary content")
            continue
        issues = inspect_text(text, args.deny)
        if issues:
            failures.append(f"{path}: {', '.join(issues)}")
            continue
        dest = ROOT.joinpath(*relative.parts)
        if any(p.is_symlink() for p in (dest, *dest.parents) if p != ROOT):
            failures.append(f"{path}: destination contains a symlink")
            continue
        old = dest.read_bytes() if dest.is_file() else None
        if old != data:
            candidates.append((path, dest, data, mode == "100755"))
    if failures:
        for fail in failures:
            print(f"REVIEW REQUIRED: {fail}", file=sys.stderr)
        return 2
    print(f"{len(paths)} allowlisted files reviewed; {len(candidates)} changed.")
    for path, dest, _, _ in candidates:
        print(f"{'UPDATE' if dest.exists() else 'ADD'} {path}")
    if not args.apply:
        print("Dry run: no files written.")
        return 0
    if candidates:
        # Keep a clean public baseline so this cannot overwrite an unpublished edit.
        # An empty repository has no HEAD for the initial import.
        try:
            git(ROOT, "rev-parse", "--verify", "HEAD")
        except subprocess.CalledProcessError:
            pass
        else:
            dirty = git(ROOT, "status", "--porcelain", "--", *[row[0] for row in candidates])
            if dirty:
                print("REVIEW REQUIRED: destination contains uncommitted changes", file=sys.stderr)
                return 2
    for _, dest, data, executable in candidates:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        os.chmod(dest, 0o755 if executable else 0o644)
    print("Files prepared locally. Review the diff before committing; nothing was published.")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        # Do not echo raw subprocess output or source content.
        print(f"Import stopped: {type(exc).__name__}", file=sys.stderr)
        sys.exit(2)

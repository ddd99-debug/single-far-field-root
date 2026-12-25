"""A strict, in-memory reader for one unified diff hunk. No path is opened."""
from hashlib import sha256
import re


def digest(data):
    return sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def spans(patch):
    """Return a one-based line and exact before/after bytes, including line endings."""
    require(b"\r" not in patch, "LF required")
    lines = patch.splitlines(keepends=True)
    require(len(lines) > 3 and lines[0].startswith(b"--- ") and
            lines[1].startswith(b"+++ "), "file headers")
    match = re.fullmatch(rb"@@ -([1-9]\d*),([1-9]\d*) \+([1-9]\d*),([1-9]\d*) @@\n", lines[2])
    require(match, "hunk header")
    start, n, dest, m = map(int, match.groups())
    require(start == dest, "position change")
    old, new = [], []
    for line in lines[3:]:
        tag = line[:1]
        require(tag in (b" ", b"+", b"-") and line.endswith(b"\n"), "hunk format")
        if tag != b"+":
            old.append(line[1:])
        if tag != b"-":
            new.append(line[1:])
    require((len(old), len(new)) == (n, m), "hunk counts")
    require(old != new, "no change")
    return start, b"".join(old), b"".join(new)


def apply_checked(source, patch, *, original, change, revised):
    """Check three independently supplied identities. Never write a file or search for a fit."""
    require(digest(source) == original, "source identity")
    require(digest(patch) == change, "patch identity")
    start, old, new = spans(patch)
    lines = source.splitlines(keepends=True)
    pos = start - 1
    stop = pos + len(old.splitlines())
    require(b"".join(lines[pos:stop]) == old, "context at specified lines")
    result = b"".join(lines[:pos] + [new] + lines[stop:])
    require(digest(result) == revised, "result identity")
    return result


def coverage(receipts, subject, roles):
    """Return observed roles for this exact subject. Exclude all other versions."""
    seen, matched = set(), set()
    for stage, role, target, report in receipts:
        require(report not in seen, "duplicate receipt")
        seen.add(report)
        if target != subject:
            continue
        require((stage, role) in roles, "unexpected scope")
        require((stage, role) not in matched, "duplicate role")
        matched.add((stage, role))
    return matched

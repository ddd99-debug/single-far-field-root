"""Audit a public excerpt. Supply an authorized full preimage for a local end-to-end test."""
from argparse import ArgumentParser
from pathlib import Path
import csv
import json

from .core import CASE, FINGERPRINT, REQUIRED, validate
from .revision import apply_checked, coverage, digest, require, spans

ROOT = Path(__file__).resolve().parents[1]
PATCH = ROOT / "examples" / "line-1364.diff.txt"
RECORD = ROOT / "examples" / "revision.json"
PIN = "02d413380b1a1b75c8bc90239cdd489d7ac004b71002a1c925a176e09e9d7a92"


TABLES = {
    "edits.tsv": "4ebf975a2320ee5e96aaa72e17f7c5fc51b579fe531a8cb85fdc0861a80ee3aa",
    "editions.tsv": "c4e3cfbc3b55e801200d6751283757f12d09c924dc661d5f047142956e00e2c7",
}


def read_table(name, content):
    require(digest(content) == TABLES[name], "table identity " + name)
    return list(csv.DictReader(content.decode("utf-8").splitlines(), delimiter="\t"))


def tables(name):
    return read_table(name, (ROOT / "history" / name).read_bytes())


def controls(case):
    raw = (ROOT / "examples" / "limits.json").read_bytes()
    require(digest(raw) == "08b785fc6e9d27128450152bcc4074802f703a1661f55c1f04eab4fca95f67dc", "control record")
    data = json.loads(raw)
    require(data["configuration"]["auto_redispatch"] is False, "redispatch policy")
    require(data["preflight"]["proof"] == case["submitted"], "preflight subject")
    require(data["preflight"]["sent"] == 0, "preflight count")
    actual = data["execution"]["observed"]
    require(actual == {"dispatched": 1, "completed": 1, "pending": 0}, "execution counts")
    require(data["terminal"]["automatic_next_stage"] is False, "automatic continuation")
    require(data["owner"]["C094"]["external_distribution"] is False, "distribution scope")
    return actual


def edition(expected):
    files = tables("editions.tsv")
    edits = tables("edits.tsv")
    inventory = {p.relative_to(ROOT).as_posix(): p for p in (ROOT / "paper").rglob("*.tex")}
    require(len(files) == len(inventory) and {r["path"] for r in files} == set(inventory),
            "edition membership")
    sequence = "".join(r["v003_sha256"] + "\n" for r in sorted(files, key=lambda r: r["path"]))
    require(digest(sequence.encode("ascii")) == expected, "v003 aggregate")
    changed = set()
    for row in files:
        path = row["path"]
        require(digest(inventory[path].read_bytes()) == row["reader_sha256"], "reader bytes")
        if row["v003_sha256"] != row["reader_sha256"]:
            changed.add(path)
    require({r["path"] for r in edits} == changed, "unlisted editorial change")
    for row in edits:
        lines = inventory[row["path"]].read_bytes().splitlines(keepends=True)
        start, end = int(row["new_start"]), int(row["new_end"])
        require(0 < start <= end <= len(lines), "line range")
        require(digest(b"".join(lines[start-1:end])) == row["new_sha256"], "changed passage")
    return {"sources": len(files), "verbatim": len(files) - len(changed), "edits": len(edits)}


def audit(source=None, patch=PATCH):
    raw = CASE.read_bytes()
    require(digest(raw) == FINGERPRINT, "record identity")
    case = json.loads(raw)
    validate(case)
    meta = RECORD.read_bytes()
    require(digest(meta) == PIN, "revision record")
    rec = json.loads(meta)
    diff = Path(patch).read_bytes()
    require(digest(diff) == rec["diff"] == case["delta"], "patch identity")
    start, a, b = spans(diff)
    require([start, len(a.splitlines())] == case["finding"]["source_hunk"], "audit location")
    require((start, len(a.splitlines()), len(b.splitlines())) ==
            (rec["source_line"], rec["source_lines"], rec["replacement_lines"]), "extent")
    require((digest(a), digest(b)) == (rec["original_span"], rec["corrected_span"]), "passages")
    line = case["finding"]["at_line"]
    require(digest(a.splitlines(keepends=True)[line - start]) ==
            case["finding"]["line_sha256"], "reported line")
    require(rec["submitted"] == case["submitted"] and rec["corrected"] == case["fixed"],
            "revision endpoints")
    if source is not None:
        apply_checked(Path(source).read_bytes(), diff, original=rec["submitted"],
                      change=rec["diff"], revised=rec["corrected"])
    roles = {(s, r) for s, rs in REQUIRED.items() for r in rs}
    counts = {key: len(coverage(case["reviews"], case[key], roles))
              for key in ("submitted", "fixed", "v003")}
    return {"line": line, "hunk": [len(a.splitlines()), len(b.splitlines())],
            "full_input_checked": source is not None, "reports_by_exact_target": counts,
            "selected_reports": len(case["reviews"]), "edition": edition(case["v003"]),
            "execution": controls(case)}


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--source", type=Path, help="optional authorized original submission")
    cli.add_argument("--patch", type=Path, default=PATCH, help="check a copy of the recorded patch")
    cli.add_argument("--json", action="store_true")
    args = cli.parse_args()
    try:
        res = audit(args.source, args.patch)
    except (ValueError, KeyError, IndexError, OSError, TypeError) as exc:
        cli.exit(1, "FAIL  " + ("unreadable input" if isinstance(exc, OSError) else str(exc)) + "\n")
    if args.json:
        print(json.dumps(res, sort_keys=True))
        return
    print("Line %d matched, including LF. Hunk %d -> %d lines." % (res["line"], *res["hunk"]))
    print("Full preimage:", "verified in memory" if res["full_input_checked"] else "not supplied")
    print("Dispatch: {dispatched} sent, {completed} completed, {pending} pending.".format(
        **res["execution"]))
    print("Exact targets in %d selected reports" % res["selected_reports"])
    for key, count in res["reports_by_exact_target"].items():
        print("  %-12s %d" % (key, count))
    print("Reader edition: {sources} sources, {verbatim} verbatim, {edits} changed passages.".format(
        **res["edition"]))
    print("These counts measure attachment to a version. They do not measure proof quality.")


if __name__ == "__main__":
    main()

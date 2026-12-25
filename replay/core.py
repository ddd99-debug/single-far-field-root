"""Validate the shape, version references and ordering of a research record."""
from collections import Counter
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json
import re

CASE = Path(__file__).resolve().parents[1] / "examples" / "c093.json"
FINGERPRINT = "713975f9ed0c5a0f919dda671b905aa8a2630516ea9909174d5b44f9bc7ddb71"
REQUIRED = {
    "C093": ("analysis", "physics", "fresh"),
    "C094": ("matrix", "section", "torus", "degree", "terminal"),
    "C095": ("equivalence", "package"),
}
ORDER = ("notice", "search", "request", "delivery", "dispatch", "response",
         "C093-head", "C093-comment", "C094-head", "C094-comment", "C095-head", "C095-comment")


def need(flag, explanation):
    if not flag:
        raise ValueError(explanation)


def check_events(events, order):
    names = [row[0] for row in events]
    need(len(set(names)) == len(names), "duplicate event")
    need(tuple(names) == tuple(order), "event order or coverage")
    times = [datetime.fromisoformat(x[1]) for x in events]
    need(all(t.tzinfo for t in times) and all(a < b for a, b in zip(times, times[1:])), "chronology")
    for name, _, value in events:
        size = 40 if name.endswith("-head") else 64
        need(re.fullmatch("[a-f0-9]{%d}" % size, value), "invalid reference " + name)


def check_reviews(reviews, required, targets):
    found = Counter()
    for stage, role, subject, report in reviews:
        need(stage in required and role in required[stage], "unknown review")
        need(subject == targets[stage], "stale review " + role)
        need(re.fullmatch("[a-f0-9]{64}", report), "report digest")
        found[stage, role] += 1
    need(found == Counter((s, r) for s in required for r in required[s]), "review coverage")
    need(len({r[3] for r in reviews}) == len(reviews), "same report reused")


def validate(d):
    need(d["id"] == "c093" and d["version"] == 1, "case schema")
    check_events(d["events"], ORDER)
    need(d["staged"] == d["manifest"], "input bytes")
    need(d["scope_observed"] == "E1-E3/F" and d["scope_requested"] == "G001-G004", "label record")
    if d["scope_requested"] != d["scope_observed"]:
        need(d["scope_disposition"] == "exclude", "same bytes, wrong scope")
    parts = d["antecedents"]
    need([k for k, _, _ in parts] == ["D%02d" % i for i in range(1, 37)], "delivery coverage")
    need(all(n > 0 and re.fullmatch("[a-f0-9]{64}", h) for _, n, h in parts), "delivery record")
    need(len(set(row[2] for row in parts)) == len(parts), "duplicate input")
    need([k for k, n, _ in parts if n == 181220] == [d["embedded"]], "embedded dependency")
    need(d["revision_input"] == d["submitted"], "revision base")
    need(len({d["submitted"], d["fixed"], d["v003"]}) == 3, "versions collapsed")
    check_reviews(d["reviews"], REQUIRED,
                  {"C093": d["submitted"], "C094": d["submitted"], "C095": d["v003"]})
    need(d["events"][5][2] == next(t[3] for t in d["reviews"] if t[1] == "fresh"), "return binding")
    finding = d["finding"]
    first, length = finding["source_hunk"]
    need(finding["subject"] == d["submitted"] and finding["patch"] == d["delta"], "finding version")
    need(first <= finding["at_line"] < first + length, "finding outside patch")
    need(re.fullmatch("[a-f0-9]{64}", finding["line_sha256"]), "line digest")
    expected = {role: report for stage, role, _, report in d["reviews"]
                if stage == "C094" and role in ("section", "terminal")}
    need(finding["reports"] == expected, "finding reports")
    return [
        "C080  bytes match  |  requested G001-G004  |  observed E1-E3/F  |  EXCLUDED",
        "C035  %d/36 inputs  |  %s embedded (181220 bytes)" % (len(parts), d["embedded"]),
        "C093  two full readings + one service return on " + d["submitted"][:12],
        "C094  five first reports on the same submission  |  historical finding at line %d" % finding["at_line"],
        "C095  one correction -> " + d["fixed"][:12] + "  |  two editorial reports on v003",
        "PASS  %d scoped records, %d ordered events" % (len(d["reviews"]), len(d["events"])),
        "OPEN  specialist assessment, connected material, full formalization",
    ]


def replay(path=CASE):
    raw = Path(path).read_bytes()
    result = validate(json.loads(raw))
    need(sha256(raw).hexdigest() == FINGERPRINT, "fixture fingerprint")
    return "\n".join(result)

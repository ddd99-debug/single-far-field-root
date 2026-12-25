"""Verify the internal consistency of the chronology. No network or private inputs."""
from datetime import datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SUMMARY = "055cf7b99688ffb95403d2a6ed74cf956281fd25b544d9d8a52e9b7c3c098d24"
CUTOFF = "2026-12-23T03:54:23Z"
ANCHORS = (
    ("C093", "b4967d7ef36138eab49376563c45348ac0b0be41", 5934505518, 5),
    ("C094", "97593d915cfe8ff095c889f64cd5d113aa6d0c26", 5937818669, 5),
    ("C095", "d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5", 5940523434, 4),
)


def require(ok, label):
    if not ok:
        raise ValueError(label)


def utc(value):
    result = datetime.fromisoformat(value)
    require(result.utcoffset() == timedelta(0) and value.endswith("Z"), "UTC expected")
    return result


def read_summary(root=ROOT):
    source = (root / "history/evidence.json").read_bytes()
    require(sha256(source).hexdigest() == SUMMARY, "changed chronology")
    return json.loads(source)


def check(data, root=ROOT):
    require(data["format"] == 1 and data["clock"] == "UTC", "format")
    require(data["comparison"] == {"work": "arXiv:2612.38266v1", "submitted": CUTOFF},
            "comparison version")
    stages = data["stages"]
    parent = "bc5ec5afbf79fedc87d6ca4133f171bd894f7f01"
    previous = None
    log_digests = {data["lead_zstd_sha256"]}
    run_ids = set()
    report = []
    for row, (stage, commit, number, expected) in zip(stages, ANCHORS, strict=True):
        require((row["stage"], row["commit"], row["parent"]) == (stage, commit, parent),
                "commit sequence")
        require(row["issue"] == 89 and row["comment_id"] == number, "comment identity")
        start, end = map(utc, row["native_window"])
        require(start <= utc(row["lead_event"]) <= end, "lead entry")
        require(previous is None or previous < start, "round order")
        require(len(row["children"]) == expected, "child count")
        for child in row["children"]:
            require(start <= utc(child["first"]) <= utc(child["last"]) <= end,
                    "child outside stage")
            require(child["events"] > 0 and child["sha256"] not in log_digests, "child identity")
            log_digests.add(child["sha256"])
        require(len(row["workflow"]) == 2, "run count")
        posted = utc(row["comment_created"])
        for run in row["workflow"]:
            require(run["head"] == commit and run["run"] not in run_ids, "workflow head")
            run_ids.add(run["run"])
            require(end < utc(row["authored"]) <= utc(row["committed"]) <
                    utc(run["created"]) <= posted < utc(CUTOFF), "time order")
        parent, previous = commit, posted
        first = min(item["created"] for item in row["workflow"])
        report.append(f"{stage}  {commit[:12]}  first run {first}  #89/{number} {row['comment_created']}")
    require(len(log_digests) == 15 and all(re.fullmatch("[0-9a-f]{64}", s)
                                          for s in log_digests), "native digests")
    sub, audit, revision = [r["artifacts"] for r in stages]
    require(sub["submission"] == audit["frozen_input"], "frozen input")
    versions = json.loads((root / "examples/revision.json").read_bytes())
    patch = (root / "examples/line-1364.diff.txt").read_bytes()
    require(sub["submission"]["sha256"] == versions["submitted"] and
            revision["corrected"]["sha256"] == versions["corrected"] and
            revision["patch"]["sha256"] == versions["diff"] == sha256(patch).hexdigest(),
            "version chain")
    pdf = sha256((root / "paper/main.pdf").read_bytes()).hexdigest()
    require(data["edition"]["pdf_sha256"] == pdf != revision["original_pdf"]["sha256"],
            "reader PDF")
    require(data["edition"]["date"] == "2026-12-25", "edition date")
    return report


def main():
    try:
        print("\n".join(check(read_summary())))
        print("PASS  summary consistency, patch and reader PDF")
        print("Private originals and server times require authorized inspection.")
    except (ValueError, KeyError, OSError, TypeError) as error:
        raise SystemExit(f"Timeline check failed: {error}") from None


if __name__ == "__main__":
    main()

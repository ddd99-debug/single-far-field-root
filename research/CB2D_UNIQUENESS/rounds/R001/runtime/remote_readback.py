"""Run under the existing WSL Python/gh to read every published byte at a SHA."""
import concurrent.futures
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

R = Path(__file__).resolve().parent
REPO = R.parents[4]
COMMIT = sys.argv[1]
assert re.fullmatch(r"[0-9a-f]{40}", COMMIT), "An exact commit is required."
PATHS_FILE = Path(sys.argv[2]) if len(sys.argv) > 2 else R / "PUBLICATION_PATHS.txt"
OUTFILE = Path(sys.argv[3]) if len(sys.argv) > 3 else R.parent / "delivery/REMOTE_READBACK.json"
paths = PATHS_FILE.read_text(encoding="utf-8").splitlines()
prefix = "research/CB2D_UNIQUENESS/rounds/R001/"
assert paths and all(p.startswith(prefix) and ".." not in p.split("/") for p in paths)


def now():
    return datetime.now(timezone.utc).isoformat()


def read_one(path):
    expected = subprocess.check_output(["git", "show", COMMIT + ":" + path], cwd=REPO)
    endpoint = "repos/ddd99-debug/single-far-field-root/contents/" + quote(path, safe="/") + "?ref=" + COMMIT
    response = subprocess.run(["gh", "api", endpoint, "-H", "Accept: application/vnd.github.raw+json"], capture_output=True, timeout=75)
    actual = response.stdout
    return {"path": path, "commit": COMMIT, "requested_endpoint": endpoint, "read_at_utc": now(),
            "gh_exit_code": response.returncode, "expected_bytes": len(expected), "remote_bytes": len(actual),
            "expected_sha256": hashlib.sha256(expected).hexdigest(), "remote_sha256": hashlib.sha256(actual).hexdigest(),
            "byte_equal": response.returncode == 0 and actual == expected,
            "error": response.stderr.decode("utf-8", errors="replace") if response.returncode else None}


started = now()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    pending = {pool.submit(read_one, path): path for path in paths}
    for future in concurrent.futures.as_completed(pending):
        try:
            results.append(future.result())
        except Exception as exc:
            results.append({"path": pending[future], "byte_equal": False, "error": str(exc)})
        if len(results) % 25 == 0:
            print(json.dumps({"readback_completed": len(results), "total": len(paths)}), flush=True)
results.sort(key=lambda item: item["path"])
output = {"task": "CB2D-R001-20261016", "commit": COMMIT, "started_at_utc": started, "finished_at_utc": now(),
          "method": "Authenticated read-only GitHub Contents raw response at exact commit; byte-for-byte compared with git show of that commit",
          "all_byte_equal": all(item["byte_equal"] for item in results), "files": results}
OUTFILE.parent.mkdir(parents=True, exist_ok=True)
OUTFILE.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"commit": COMMIT, "files": len(results), "all_byte_equal": output["all_byte_equal"], "receipt": str(OUTFILE)}), flush=True)
raise SystemExit(0 if output["all_byte_equal"] else 1)

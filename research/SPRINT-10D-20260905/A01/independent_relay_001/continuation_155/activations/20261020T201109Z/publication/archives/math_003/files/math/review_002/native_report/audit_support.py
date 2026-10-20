"""Local persistence using the repository's unchanged verification functions."""
from pathlib import Path
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
RUN = "20261020T210505Z_7bec539f6614"
spec = importlib.util.spec_from_file_location("workspace_verification", ROOT / "mcp/server.py")
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)

def append_file(filename, channel):
    records = json.loads(Path(filename).read_text(encoding="utf-8"))
    for record in records:
        api.memory_append(RUN, channel, record)
        for severity in ("critical_errors", "gaps"):
            for finding in record.get(severity, []):
                api.memory_append(RUN, "failed_checks", {"severity": severity, **finding})
    print(json.dumps({"channel": channel, "appended": len(records)}))

if __name__ == "__main__":
    append_file(sys.argv[1], sys.argv[2])

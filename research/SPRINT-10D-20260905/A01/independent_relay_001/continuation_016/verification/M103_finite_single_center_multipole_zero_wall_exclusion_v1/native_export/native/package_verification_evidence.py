"""Package completed verifier evidence inside this run; no original source writes."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
workspace = root.parent.parent
run_id = root.name
memory = workspace / "memory" / run_id
assert memory.is_relative_to(workspace)
dest = root / "memory_snapshot"
dest.mkdir(exist_ok=False)
for p in sorted(memory.iterdir()):
    if p.is_file():
        with (dest / p.name).open("xb") as out:
            out.write(p.read_bytes())
bindings = json.loads((root / "source_binding_recovered_lf/SOURCE_BINDINGS.json").read_bytes())
inventory = {"run_id": run_id, "reading_basis": "Complete user-provided markdown, original author proof first, all supplements directly; recovered source bytes mechanically checked.",
             "source_count": len(bindings["files"]), "source_files": bindings["files"],
             "assembly_metadata": "source_binding_recovered_lf/SOURCE_BINDINGS.json",
             "runtime_instruction_files": ["AGENTS.md", ".codex/config.toml", ".agents/skills/verify-sequential-statements/SKILL.md",
                                          ".agents/skills/check-referenced-statements/SKILL.md", ".agents/skills/synthesize-verification-report/SKILL.md"],
             "external_original_files_opened": [], "historical_verdicts_used_as_premise": False}
with (root / "SOURCES_READ.json").open("x", encoding="utf8", newline="\n") as out:
    json.dump(inventory, out, indent=2, ensure_ascii=False)
    out.write("\n")
with (root / "RESULT.md").open("a", encoding="utf8", newline="\n") as out:
    out.write("\nComplete source inventory (every listed text was read; all bindings freshly checked after recorded LF recovery)\n\n")
    out.write("| ID | Logical original | Bytes | SHA256 |\n|---|---|---:|---|\n")
    for row in bindings["files"]:
        out.write(f'| {row["id"]} | {row["logical_path"]} | {row["bytes"]} | {row["sha256"]} |\n')
    out.write("\nSOURCE_BINDINGS.json and the two complete repeated review-boundary sections were also read. Source historical locations were not opened. Runtime instruction/configuration files are listed in SOURCES_READ.json.\n")
excluded = {"CHECKSUMS.sha256", "reproduction_check.log", "log.md"}
paths = [p for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.relative_to(root).as_posix() not in excluded]
lines = []
for p in sorted(paths):
    lines.append(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.relative_to(root).as_posix())
with (root / "CHECKSUMS.sha256").open("x", encoding="utf8", newline="\n") as out:
    out.write("\n".join(lines) + "\n")
print(json.dumps({"packaged_files": len(paths), "source_count": len(bindings["files"]),
                  "checksum_exclusions": sorted(excluded)}, indent=2))


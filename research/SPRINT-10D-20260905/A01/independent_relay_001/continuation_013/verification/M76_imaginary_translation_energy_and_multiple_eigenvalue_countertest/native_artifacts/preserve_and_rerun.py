"""Preserve and rerun the user-supplied standard-library arithmetic artifact.
No proof statements are segmented or evaluated by this packaging script.
"""
from pathlib import Path
import hashlib, json, subprocess, sys

root=Path(__file__).resolve().parent
packet=(root/"INPUT_PACKET.md").read_text(encoding="utf-8")
marker="# Complete accompanying file: check_exact_energy.py"
start=packet.index("```python",packet.index(marker))+len("```python")
end=packet.index("\n```",start)
source=packet[start:end].lstrip("\r\n")+"\n"
(root/"check_exact_energy.py").write_text(source,encoding="utf-8")
marker="# Complete accompanying file: check_exact_energy.log.txt"
start=packet.index("```text",packet.index(marker))+len("```text")
end=packet.index("\n```",start)
(root/"supplied_check_exact_energy.log.txt").write_text(packet[start:end].lstrip("\r\n")+"\n",encoding="utf-8")
marker="# Complete accompanying file: SOURCES_AND_PROVENANCE.md"
start=packet.index("```text",packet.index(marker))+len("```text")
end=packet.index("\n```",start)
(root/"SUPPLIED_SOURCES_AND_PROVENANCE.md").write_text(packet[start:end].lstrip("\r\n")+"\n",encoding="utf-8")
process=subprocess.run([sys.executable,str(root/"check_exact_energy.py")],capture_output=True,text=True,cwd=root)
(root/"rerun_check_exact_energy.stdout.txt").write_text(process.stdout,encoding="utf-8")
(root/"rerun_check_exact_energy.stderr.txt").write_text(process.stderr,encoding="utf-8")
metadata={"interpreter":sys.executable,"python_version":sys.version,"returncode":process.returncode,"stdout_matches_supplied":process.stdout.replace("\r\n","\n")== (root/"supplied_check_exact_energy.log.txt").read_text(encoding="utf-8"),"source_sha256":hashlib.sha256((root/"check_exact_energy.py").read_bytes()).hexdigest(),"scope":"Exact rational algebra only. Analytic claims independently reviewed."}
(root/"rerun_metadata.json").write_text(json.dumps(metadata,indent=2)+"\n",encoding="utf-8")
print(process.stdout,end="")
print(json.dumps(metadata,indent=2))
raise SystemExit(process.returncode)


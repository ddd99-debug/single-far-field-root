from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
prompt=(ROOT/"prompt.md").read_text(encoding="utf-8")
start=prompt.index("# Complete accompanying file: check_exact_algebra.py")
m=re.search(r"```python\r?\n(.*?)\r?\n```",prompt[start:],re.S)
# The author file hash is reproduced by the supplied code with its original
# two trailing LF bytes. The first extractor assumed one; preserve that attempt.
code=m.group(1).rstrip("\r\n")+"\n\n"
aux=ROOT/"arithmetic_rerun_v2"
aux.mkdir(exist_ok=True)
source=aux/"check_exact_algebra.py"
source.write_text(code,encoding="utf-8",newline="\n")
digest=hashlib.sha256(source.read_bytes()).hexdigest()
expected="0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47"
assert digest==expected
proc=subprocess.run([sys.executable,str(source)],capture_output=True,text=True,encoding="utf-8")
(aux/"EXACT_ALGEBRA.stdout.log").write_text(proc.stdout,encoding="utf-8",newline="\n")
(aux/"EXACT_ALGEBRA.stderr.log").write_text(proc.stderr,encoding="utf-8",newline="\n")
assert proc.returncode==0,(proc.returncode,proc.stderr)
actual=json.loads(proc.stdout)
start=prompt.index("# Complete accompanying file: EXACT_ALGEBRA.json")
m=re.search(r"```text\r?\n(.*?)\r?\n```",prompt[start:],re.S)
supplied=json.loads(m.group(1))
assert actual==supplied
start=prompt.index("# Complete accompanying file: EXACT_ALGEBRA.stdout.log")
m=re.search(r"```text\r?\n(.*?)\r?\n```",prompt[start:],re.S)
assert json.loads(m.group(1))==actual
record={
"source":"Supplied code with historical two trailing LF bytes recovered and verified",
"source_sha256":digest,
"all_16_check_records_match":actual["checks"]==supplied["checks"],
"full_json_record_matches_supplied":actual==supplied,
"check_count":actual["check_count"],
"all_equal":actual["all_equal"],
"python_executable":sys.executable,
"return_code":proc.returncode,
"scope":"Exact rational arithmetic only; no analytic claim delegated to this program",
"first_attempt":"Preserved under arithmetic_rerun/; preflight failed solely because one trailing LF was omitted"
}
(aux/"RERUN_COMPARISON.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
print(json.dumps(record,indent=2))


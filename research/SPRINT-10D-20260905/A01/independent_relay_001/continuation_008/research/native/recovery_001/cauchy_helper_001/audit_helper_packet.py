"""Read-only packet checks plus new local audit/manifest output; no certificate reruns."""
from pathlib import Path
from hashlib import sha256
import json

base=Path(__file__).resolve().parent
frozen=base.parent.parent/"cauchy_helper"

def text(path):
    raw=path.read_bytes()
    encoding="utf-16" if raw.startswith((b"\xff\xfe",b"\xfe\xff")) else "utf-8-sig"
    return raw.decode(encoding).replace("\r\n","\n")

proof=text(base/"blueprint.md")
statement=text(base/"SCOPED_STATEMENT.md").strip()
head="# theorem thm:nonzero-actual-obstacle-relative-kernel"
assert proof.count(head)==1
last=proof.split(head,1)[1]
actual=last.split("## statement\n",1)[1].split("\n## hypotheses and dependencies",1)[0].strip()
assert actual==statement
assert "EXACT_CODE_AND_OUTPUT" not in proof
old=text(frozen/"blueprint.md")
old_carry=old.split("# definition def:angular-grid",1)[1].split("# theorem thm:actual-obstacle-atomic-relative-kernel",1)[0].strip()
new_carry=proof.split("# definition def:angular-grid",1)[1].split("# definition def:nonzero-common-scattering",1)[0].strip()
assert old_carry==new_carry
copies=[
    ("check_constants.py","check_constants_v1_source.py"),
    ("check_constants_raw.json","check_constants_v1_actual.json"),
]
copy_checks={}
for old_name,new_name in copies:
    old_hash=sha256((frozen/old_name).read_bytes()).hexdigest()
    new_hash=sha256((base/new_name).read_bytes()).hexdigest()
    assert old_hash==new_hash
    copy_checks[new_name]=new_hash
new_log=json.loads(text(base/"check_constants_nonzero_raw.json"))
assert all(new_log["checks"].values())
report={
    "packet_check":"passed",
    "complete_final_statement_exactly_matches_input":True,
    "carrying_six_lemmas_match_frozen_v1_text":True,
    "placeholder_absent":True,
    "frozen_v1_copies_sha256":copy_checks,
    "new_rational_checks_all_true":True,
    "prior_certificates_rerun":False,
    "helper_verifier_called":False,
    "blueprint_sha256":sha256((base/"blueprint.md").read_bytes()).hexdigest(),
}
(base/"PACKET_AUDIT.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
files=sorted(p for p in base.rglob("*") if p.is_file() and p.name!="CHECKSUMS.sha256")
manifest="\n".join(sha256(p.read_bytes()).hexdigest()+"  "+p.relative_to(base).as_posix() for p in files)+"\n"
(base/"CHECKSUMS.sha256").write_text(manifest,encoding="utf-8")
print(json.dumps(report,indent=2))


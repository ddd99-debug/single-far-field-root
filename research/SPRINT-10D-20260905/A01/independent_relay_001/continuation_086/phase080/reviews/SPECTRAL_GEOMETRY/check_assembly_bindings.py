"""Read-only module binding check for frozen C086 S/P."""
from pathlib import Path
import hashlib, json

root=Path("results/c018_original/C018_NATIVE_LEAD_001/phase_080")
carrying=Path("staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md")
def text(p):
    return p.read_text(encoding="utf-8-sig").replace("\r\n","\n")
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
p=root/"P.md"
assembled=text(p)
old=text(carrying)
items=[
 ("R4 full V2 proof",root/"tasks/R4/PROOF_V2.md",None),
 ("R1 full proof",root/"tasks/R1/PROOF.md",None),
 ("R1 exact code",root/"tasks/R1/exact_phase_certificate.py",None),
 ("R1 actual output JSON",root/"tasks/R1/exact_phase_certificate.json",None),
 ("Old complete Module0a",carrying,
  old[old.index("# Module 0a:"):old.index("# Module 0b:")]),
 ("Old complete B4 foundations",carrying,
  old[old.index("# Exact complete B4 carrying foundations"):old.index("# Module 1:")]),
 ("Old complete rough-defect lemma",carrying,
  old[old.index("## Lemma 1. Rough bounded defects and their real eigenspaces"):
      old.index("## Lemma 2. Common density cannot vanish on an open patch")]),
]
rows=[]
for label,source,part in items:
    candidate=text(source) if part is None else part
    candidate=candidate.strip()
    count=assembled.count(candidate)
    assert count==1, (label,count)
    rows.append({"module":label,"source":source.as_posix(),
      "source_sha256":sha(source),"comparison":"complete text, newline-normalized and outer whitespace stripped only",
      "normalized_module_sha256":hashlib.sha256(candidate.encode()).hexdigest(),
      "characters":len(candidate),"occurrences":count})
result={"statement_sha256":sha(root/"S.md"),"proof_sha256":sha(p),
        "all_complete_modules_present_unchanged":True,"modules":rows}
Path(__file__).with_name("ASSEMBLY_MODULE_BINDING_ACTUAL.json").write_text(
 json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))


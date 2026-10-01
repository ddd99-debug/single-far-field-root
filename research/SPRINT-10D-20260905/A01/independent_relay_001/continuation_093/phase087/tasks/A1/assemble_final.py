"""Assemble a standalone author packet solely from A1-owned current files."""
from pathlib import Path
import hashlib,json
from datetime import datetime,timezone

p=Path(__file__).resolve().parent
for name in ['FINAL_STATEMENT.md','FINAL_PROOF.md','FINAL_BINDING.json']:
    src=p/name
    backup=p/(src.stem+'_v1'+src.suffix)
    if src.exists() and not backup.exists(): backup.write_bytes(src.read_bytes())
statement=(p/'ZERO_TENSOR_STATEMENT.md').read_text(encoding='utf-8')
(p/'FINAL_STATEMENT.md').write_text(statement,encoding='utf-8')
tech=(p/'FINAL_TECHNICAL_LEMMAS.md').read_text(encoding='utf-8')
old=(p/'PROOF_OR_ATTEMPT.md').read_text(encoding='utf-8')
def section(n):
    mark=f'## {n}. '
    start=old.index(mark)
    end=old.find('\n## ',start+len(mark))
    return old[start:end if end>=0 else len(old)]
parts=[]
for n in [2,4,5,6,7]:
    s=section(n)
    s=s.replace(f'## {n}.',f'## P{n}.',1)
    for m in range(9,0,-1):
        s=s.replace(f'Section{m}',f'calculation P{m}')
        s=s.replace(f'Section {m}',f'calculation P{m}')
    s=s.replace('This proves claim3.','This proves the complete local expansion used in the connected construction below.')
    s=s.replace('This proves claim2 and refutes L.','This proves failure of universal componentwise positivity for this physical quadratic flux; it is an auxiliary negative-sign test, not a claim of equal data.')
    s=s.replace('calculation P4–5','calculations P4 and P5')
    parts.append(s)
body=(p/'ZERO_TENSOR_PROOF.md').read_text(encoding='utf-8')
intro='This proof uses the exact original k,d,unit plane throughout. It carries the complete derivations in PROOF_OR_ATTEMPT.md Sections2,4-7, reproduced in the precise form needed below. No original full theorem is claimed.'
body=body.replace(intro,'This construction uses the exact original k,d,unit plane throughout. Foundations F1-F6 and calculations P2,P4-P7 above supply its complete analytic prerequisites within this SAME file. No old project theorem, prior verdict or external unproved carrying file is a mathematical premise.')
body=body.replace('# Proof candidate: exact zero tensor, finite connected material, unequal full data','## Construction of the finite connected example',1)
body=body.replace('The same argument with a smooth compactly supported lifting','The same argument with a smooth compactly supported lifting')
# Keep exact source-scope discussion and computation provenance, but no external
# script or old author result is needed for the mathematical implication.
header='''# Standalone final author proof candidate\n\n+RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra/ultra; effective backend UNKNOWN. No verifier or independent nonauthor result is claimed. This file contains all proof ingredients for FINAL_STATEMENT.md. The original single-plane same-data problem remains UNRESOLVED. The conclusion concerns exact integrated fluxes and explicitly unequal full far fields.\n\n+'''.replace('\n+','\n')
final=header+tech+'\n\n# Complete sphere calculations\n\n'+'\n\n'.join(parts)+'\n\n# Connected exact-zero-tensor construction\n\n'+body
final+='\n\n# Main diagnostic theorem\n\n## Statement\n\n'+statement+'\n\n## Proof conclusion\n\nFoundations F1-F6 justify all outgoing maps, full harmonic bounds, analytic feedback and partial Dirichlet recovery. Calculations P2 and P4-P7 establish the precise physical local tensor and its full remainder. Construction Sections1-8 choose finite positive geometries, solve the exact six equations before and after connecting tubes, and prove the complete far fields unequal. These prove the stated diagnostic theorem only. No complete original equal-data pair or original full-class uniqueness theorem follows.\n'
(p/'FINAL_PROOF.md').write_text(final,encoding='utf-8')
names=['FINAL_STATEMENT.md','FINAL_PROOF.md']
binding={'role':'C093_A1','actual_utc':datetime.now(timezone.utc).isoformat(),'evidence':'AUTHOR_PROOF_PENDING_INDEPENDENT_REVIEW','original':'UNRESOLVED','terminal_axis':'DIAGNOSTIC','files':{n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in names}}
(p/'FINAL_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
print(json.dumps(binding))

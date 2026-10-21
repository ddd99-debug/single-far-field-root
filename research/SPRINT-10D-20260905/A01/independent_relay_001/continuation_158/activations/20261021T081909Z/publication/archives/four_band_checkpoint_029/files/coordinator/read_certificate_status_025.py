"""Read-only summary of actual continuous certificates, without promoting acceptance."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime,timezone
import json
A=Path(__file__).resolve().parents[1];O=A/'native/generation/results/c158'
def lo6(x):return str((x.numerator*10**6)//x.denominator/10**6)
rows=[]
for c in range(11,17):
    p=O/f'certificate_013/PHYSICAL_CERTIFICATE_018_{c}.json'
    if not p.exists():rows.append({'centre':c,'complete':False});continue
    d=json.loads(p.read_bytes());m=F(*d['strict_margin'])
    rows.append({'centre':c,'complete':True,'margin_positive_exact':m>0,'margin_lower_6dp':lo6(m),
                 'G_diagnostic':float(F(*d['G_upper'])),'T_diagnostic':float(F(*d['T_upper'])),'independently_accepted':d.get('independently_accepted')})
l=json.loads((O/'COVERAGE_LEDGER.json').read_bytes())
print(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'certificates':rows,'ledger_revision':l['revision'],'counts':l['counts'],'ledger_complete':l['author_all_leaf_certificates_complete']},indent=2))


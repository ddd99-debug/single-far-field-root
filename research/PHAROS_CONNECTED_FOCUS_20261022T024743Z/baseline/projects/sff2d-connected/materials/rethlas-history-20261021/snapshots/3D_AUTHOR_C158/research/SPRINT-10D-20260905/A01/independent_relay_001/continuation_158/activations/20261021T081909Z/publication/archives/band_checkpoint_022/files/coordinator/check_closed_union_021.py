"""Separate exact endpoint/midpoint coverage reconstruction; not native acceptance."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from datetime import datetime,timezone
import json,hashlib,sys
A=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[1]));O=A/'native/generation/results/c158'
source=O/sys.argv[1];target=A/'coordinator'/sys.argv[2]
assert source.parent==O and target.parent==A/'coordinator' and not target.exists()
sha=lambda b:hashlib.sha256(b).hexdigest()
rat=lambda v:F(*v) if isinstance(v,list) else F(v)
raw=source.read_bytes();d=json.loads(raw);base=json.loads((O/'COVERAGE_LEDGER_001.json').read_bytes())
assert [x['id'] for x in d['leaves']]==[x['id'] for x in base['leaves']]
bands=[]
for c in d['certificates']:
    b=(O/c['path']).read_bytes();q=json.loads(b)
    assert sha(b)==c['sha256'] and sha((O/c['source_input']).read_bytes())==q['input_sha256']==c['input_sha256']
    assert c['interval']==q['physical_use_kappa_interval'] and c['rho']==q['rho']
    assert rat(c['margin'])==rat(q['strict_margin'])>0
    assert rat(c['interval'][1])<=F(50,3)
    bands.append((c['id'],*map(rat,c['rho']),*map(rat,c['interval'])))
counts=Counter();paid=[];unpaid=[]
for old,new in zip(base['leaves'],d['leaves']):
    for k in ('id','rho','k','kappa','endpoints'):assert old[k]==new[k]
    a,b=map(F,new['rho']);k,l=map(F,new['k']);lo=a*k;hi=b*l
    assert list(map(F,new['kappa']))==[lo,hi]
    if old['responsibility']!='UNCOVERED':
        assert new['responsibility']==old['responsibility'];counts['carried']+=1;continue
    applicable=[(label,L,H) for label,r,s,L,H in bands if r<=a and b<=s and L<=hi and H>=lo]
    cuts=sorted({lo,hi}|{z for _,L,H in applicable for z in (L,H) if lo<=z<=hi})
    probes=cuts+[(x+y)/2 for x,y in zip(cuts,cuts[1:])]
    full=all(any(L<=z<=H for _,L,H in applicable) for z in probes)
    declared=new.get('coverage_status')=='AUTHOR_CERTIFIED_WHOLE_LEAF'
    assert declared==full,(new['id'],declared,full)
    if full:paid.append(new['id']);counts['new_whole']+=1
    else:unpaid.append(new['id']);counts['remaining']+=1
    assert new.get('independently_accepted') is False
assert counts['carried']==581 and counts['new_whole']+counts['remaining']==541
assert d['author_all_leaf_certificates_complete']==(counts['remaining']==0)
record=dict(at=datetime.now(timezone.utc).isoformat(),status='AUTHOR_SIDE_EXACT_INTERFACE_AUDIT_NOT_NATIVE_ACCEPTANCE',ledger=source.name,ledger_sha256=sha(raw),script_sha256=sha(Path(__file__).read_bytes()),counts=dict(counts),whole_leaf_ids=paid,unpaid_leaf_ids=unpaid,method='Independent rational endpoint and interval-midpoint cell decomposition; exact certificate/input byte binding',does_not_reprove_physical_certificate=True,native_calls=0)
target.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(ledger=source.name,counts=dict(counts),native_acceptance=False)))

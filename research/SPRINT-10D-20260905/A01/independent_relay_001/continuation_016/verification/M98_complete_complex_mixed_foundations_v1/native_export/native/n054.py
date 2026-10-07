"""Certify all low-degree y denominators for the exact radial multiplier."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import hashlib,json
import certify_blocks as c
a,sa=c.root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
b,sb=c.root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
_,ya,_=c.bessel(a,128);_,yb,_=c.bessel(b,128)
rows=[]
for l in range(1,129):
    assert ya[l].lo>0 or ya[l].hi<0
    quotient=yb[l]/ya[l]
    rows.append({'degree':l,'y_a':ya[l].out(),'y_b':yb[l].out(),'Q':quotient.out()})
out={'kind':'EXACT_INTEGER_INTERVAL_RADIAL_HEAD','scale':str(c.Q),'degrees':[1,128],
     'rows':rows,'root_signs':[sa,sb],
     'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'certificate_module_sha256':hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest(),
     'scope':'No low-degree y_a zero; tail nonvanishing has a separate analytic proof.'}
dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/radial_head_check.json'
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))

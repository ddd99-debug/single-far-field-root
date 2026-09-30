"""Checks parsing never changes any carrying decimal-rational input."""
from pathlib import Path
from fractions import Fraction
import json,hashlib
O=Path(__file__).resolve().parent
p=O/'ADJOINT_PROBE.json';raw=p.read_bytes()
ordinary=json.loads(raw)
exact=json.loads(raw,parse_float=Fraction)
count=0
def walk(a,b,path):
 global count
 if isinstance(b,Fraction):
  assert Fraction(str(a))==b,(path,str(a),str(b));count+=1
 elif isinstance(b,dict):
  for k in b:walk(a[k],b[k],path+'/'+k)
 elif isinstance(b,list):
  for i,v in enumerate(b):walk(a[i],v,path+'/'+str(i))
walk(ordinary,exact,'')
o={'status':'EXACT_RATIONAL_BINDING_PASS','decimal_count':count,'input_sha256':hashlib.sha256(raw).hexdigest(),'interpretation':'Every JSON decimal token equals Fraction(str(value)) used by executed certificate, checked against parse_float=Fraction.'}
(O/'DECIMAL_BINDING.json').write_text(json.dumps(o,indent=2));print(json.dumps(o,indent=2))

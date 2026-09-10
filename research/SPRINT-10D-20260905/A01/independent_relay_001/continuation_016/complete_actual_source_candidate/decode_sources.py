"""Decode every complete M97 source byte into a NEW reproduction tree; do not execute."""
from pathlib import Path
import argparse,base64,hashlib,json

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError('Duplicate JSON key: '+k)
        out[k]=v
    return out
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--bundle',type=Path,required=True)
ap.add_argument('--new-root',type=Path,required=True)
a=ap.parse_args()
v=json.loads(a.bundle.read_bytes().decode('utf-8-sig'),object_pairs_hook=unique)
assert v['format']=='COMPLETE_RAW_SOURCE_BASE64_V1'
required={"certify_blocks.py","matched_source.py","quadratic_base.py","algebra_checks.py"}
assert {x['name'] for x in v['files']}==required and len(v['files'])==4
raws={}
for x in v['files']:
    b=base64.b64decode(x['base64'],validate=True)
    assert base64.b64encode(b).decode('ascii')==x['base64']
    assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']
    raws[x['name']]=b
root=a.new_root.resolve()
assert not root.exists(), 'Never overwrite an author directory, existing output or previous attempt'
dst=root/'results/relay001/continuation_016_actual_source'
logs=root/'logs/relay001/continuation_016_actual_source'
dst.mkdir(parents=True);logs.mkdir(parents=True)
for name,b in raws.items():
    with (dst/name).open('xb') as f:f.write(b)
    assert (dst/name).read_bytes()==b
print(json.dumps({'decoded':[{'name':k,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for k,b in raws.items()],'new_root':str(root),'source_executed':False},indent=2))

"""Exact endpoint norms using only the selected compact coefficient fixture."""
from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent;src=p/'minimal_width4_directional_norm_certificate.py'
exec(compile(src.read_text().split('record={')[0],str(src),'exec'),globals())
rows=[{'case':0,'trial_f_norm':Rnorm.record()},{'case':1,'trial_f_norm':(4*pi*normpair(np,nm)).record()}]
record={'scope':'Exact all-angle endpoint trial norms from the minimal selected width-4 fixture, physical error separate.','records':rows,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [src,p/'MINIMAL_WIDTH4_INPUT.json']}}
(p/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json').write_text(json.dumps(record,indent=2),encoding='utf-8');print(json.dumps(record,indent=2))

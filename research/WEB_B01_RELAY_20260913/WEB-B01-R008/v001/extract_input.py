#!/usr/bin/env python3
"""Copy already-certified coefficient norm bounds. No old solver is executed."""
import hashlib, json
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[1]
source=root/'WEB-B01-R007/v002/run3/matched_geometry.json'
b=source.read_bytes(); d=json.loads(b)
rows=[r for r in d['annulus_bounds']
      if r['annulus_weight'][0] in ['10','10.5','11']
      and r['derivative_order'] in [4,12]]
out={'origin_path':str(source.relative_to(root)),
     'origin_sha256':hashlib.sha256(b).hexdigest(),
     'status':'Bounds imported from a previous candidate; not a new certification of their source',
     'Q':d['Q'],
     'annulus_bounds':[{'annulus_weight':r['annulus_weight'],
                       'derivative_order':r['derivative_order'],
                       'rho_Xi_bound':r['rho_Xi_bound']} for r in rows]}
(here/'INPUT_BOUNDS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(out['origin_sha256'])

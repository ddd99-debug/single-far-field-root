"""Required finite-head completion for B001's all-n tail beginning at18.
Same degree32/33 sections, same arithmetic/error mechanism; no order scan.
The original twelve-mode certificate is immutable.
"""
from angular_certificate import mode, OUT
import json
import hashlib
import traceback
from datetime import datetime, timezone

try:
    start=datetime.now(timezone.utc).isoformat()
    records=[]
    for n in range(12,18):
        r=mode(n)
        records.append(r)
        (OUT/('MODE_'+str(n).zfill(2)+'.json')).write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
        brief={k:r[k] for k in ('n','full_eigenvalue_decimal','full_residual_upper_decimal','endpoint_decimal')}
        brief['projections']={z:d['decimal'] for z,d in r['actual_original_plane_projections'].items()}
        line=json.dumps(brief)
        with (OUT/'angular_extension_12_17.actual.jsonl').open('a',encoding='utf-8') as f: f.write(line+'\n')
        print(line,flush=True)
    payload={'status':'AUTHOR_RESEARCH_NOT_REVIEWED','reason':'B001 all-n bound starts at18, requiring this finite-head completion','same_fixed_degree':True,'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'modes':records}
    path=OUT/'ANGULAR_EXTENSION_12_17.json'
    path.write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
    print('OUTPUT_SHA256 '+hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
except BaseException:
    (OUT/'angular_extension_12_17.error.txt').write_text(traceback.format_exc(),encoding='utf-8')
    raise

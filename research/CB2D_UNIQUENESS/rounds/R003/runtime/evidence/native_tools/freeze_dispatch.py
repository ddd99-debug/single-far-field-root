"""Freeze an already written visible prompt BEFORE a native agent dispatch."""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
P=argparse.ArgumentParser()
P.add_argument('path');P.add_argument('--role',required=True);P.add_argument('--target',required=True)
P.add_argument('--mechanism',required=True);P.add_argument('--ledger',default='runtime/DISPATCH_LEDGER.jsonl')
a=P.parse_args();root=Path(__file__).resolve().parents[1];source=(root/a.path).resolve();ledger=(root/a.ledger).resolve()
assert source.is_relative_to(root) and ledger.is_relative_to(root)
b=source.read_bytes(); b.decode('utf-8')
entry={'round':'CB2D-R003-20261016','role':a.role,'target':a.target,'parent_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','pre_dispatch_at_utc':datetime.now(timezone.utc).isoformat(),'prompt_path':source.relative_to(root).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'mechanism':a.mechanism}
ledger.parent.mkdir(parents=True,exist_ok=True)
with ledger.open('a',encoding='utf-8') as f:f.write(json.dumps(entry,ensure_ascii=False)+'\n')
print(json.dumps(entry,ensure_ascii=False))

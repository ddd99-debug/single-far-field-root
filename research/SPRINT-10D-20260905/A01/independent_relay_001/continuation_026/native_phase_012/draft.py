from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
P=(p/'P2.md').read_text()
P=P.replace('\nThroughout the source appendices, E_l=(2l+1)!!, a_*=5a/4 and c_*=3b/4.\n','').replace('raw log `test.log`','raw log `angle.log`')
assert hashlib.sha256(P.encode()).hexdigest()=='864fd0b3e738b31d6d8c915b0b206037a1acd5eac353aae0fc7f634d577c9710'
q=json.dumps({'statement':(p/'S2.md').read_text(),'proof':P},ensure_ascii=False,indent=2)
assert hashlib.sha256(q.encode()).hexdigest()=='6d21bc79e284861fe19b706215365b29160149cff4403b832e0a6895484e5b37'
(p/'P2d.md').write_bytes(P.encode())
(p/'req2d.json').write_bytes(q.encode())
(p/'DRAFT.md').write_bytes(b'P2d.md and req2d.json preserve the exact UNsubmitted first materialization of request2. They were deterministically reconstructed from the two subsequent notation/path edits and match the SHA256 values printed at that first materialization. Actual request2 is req2.json, with the explicit a_*,c_*,E_l definitions and correct current raw-log path. No verdict belongs to req2d.\n')
print('unsubmitted first draft recovered with exact recorded byte hashes; actual request unchanged')

"""Bind the existing private-only publication guards to this exact new stage.
No approval, Git object, upload or mathematical acceptance is produced here.
"""
from pathlib import Path
from datetime import datetime,timezone
import ast,hashlib,json

H=Path(__file__).resolve().parent
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
OLD=R/'continuation_123/CB_NEXT_01/runtime/publication'
changes=[('1bc1f1b5c3f710a6e8e904b095733426ce0031ef','5efdebc2ad91c9ddda75912f0191c081dcde437f'),('continuation_123/CB_NEXT_01','continuation_124/CB_NEXT_02'),('cb_next_01','cb_next_02'),('cb-next-01','cb-next-02'),('CB-NEXT-01','CB-NEXT-02'),('CB_NEXT_01','CB_NEXT_02'),('topology_T028','topology_T029')]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
rows=[]
for name,newname in [('cb_next_01_contract.py','cb_next_02_contract.py'),('publish_private_ref.py','publish_private_ref.py'),('curate_cb_next_01.py','curate_cb_next_02.py'),('review_exact_whitespace.py','review_exact_whitespace.py')]:
    src=OLD/name;raw=src.read_bytes();code=raw.decode('utf-8');applied=[]
    for before,after in changes:
        count=code.count(before)
        if count:code=code.replace(before,after);applied.append({'before':before,'after':after,'occurrences':count})
    ast.parse(code);dst=H/newname;assert not dst.exists(),str(dst)
    dst.write_text(code,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':sha(raw),'adapted':newname,'adapted_sha256':sha(dst.read_bytes()),'changes':applied})
receipt={'observed_utc':datetime.now(timezone.utc).isoformat(),'stage':'CB-NEXT-02','sources':rows,'existing_privacy_scope_C064_exclusions_original_author_guards_preserved':True,'new_Goal_or_native_platform':False,'remote_writes':0,'approval_generated':False,'mathematical_verdict':False}
f=H/'PUBLICATION_ADAPTATION.json';assert not f.exists();f.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'sources_adapted':len(rows),'remote_writes':0,'approval_generated':False,'math_parent':'5efdebc2ad91c9ddda75912f0191c081dcde437f','original_author_HEAD_preserved':True}))

"""Preserve first setup failure; use shorter immutable-source aliases only."""
from pathlib import Path
from datetime import datetime,timezone
import ast,hashlib,json
I=Path(__file__).resolve().parent
old=I/'setup_stage.py';new=I/'setup_stage_v002.py'
raw=old.read_bytes();s=raw.decode('utf-8')
replacements={
"assert not f.exists(),str(f);f.parent.mkdir(parents=True,exist_ok=True)":"if f.exists():\n+        assert json.loads(f.read_bytes())==v,str(f);return\n+    f.parent.mkdir(parents=True,exist_ok=True)",
"raw=src.read_bytes();assert not dest.exists(),str(dest)":"raw=src.read_bytes()\n+    if dest.exists():\n+        assert dest.read_bytes()==raw,str(dest)\n+        return {'source':str(src),'destination':str(dest),'bytes':len(raw),'sha256':sha(raw)}",
"assert not B.exists() and not P.exists() and not REF.exists(),'Stage occupied: observe, do not duplicate'":"assert B.exists() and P.exists() and REF.exists()\n+assert not (B/'BOUNDARY.json').exists() and not (B/'runtime/launch_native.py').exists(),'Never duplicate or revive a started mathematical entry'\n+assert json.loads((B/'TASK_BYTES_VALIDATED.json').read_bytes())['TASK_sha256']=='f20c93b949363d94c1b24d1f3651851b74189718b508e3283a6392c4b4716c5f'",
"B.mkdir(parents=True);(B/'runtime').mkdir();P.mkdir(parents=True);REF.mkdir(parents=True)":"B.mkdir(parents=True,exist_ok=True);(B/'runtime').mkdir(exist_ok=True);P.mkdir(parents=True,exist_ok=True);REF.mkdir(parents=True,exist_ok=True)",
"copy(Path(__file__),B/'runtime/setup_stage.py')":"copy(Path(__file__),B/'runtime/setup_stage_v002.py')",
"for name in required:":"for position,name in enumerate(required,1):",
"dest=REF/'c122_math_baseline'/name;":"dest=REF/'sources'/(str(position).zfill(2)+'_'+Path(name).name);"
}
for a,b in replacements.items():
    b=b.replace('\n+','\n')
    assert s.count(a)==1,a;s=s.replace(a,b)
ast.parse(s);assert not new.exists();new.write_text(s,encoding='utf-8',newline='\n')
record={'at':datetime.now(timezone.utc).isoformat(),'actual_setup_v001_exit':1,'actual_error':'FileNotFoundError at the long Windows native dependency destination for P001','math_request_started':False,'old_source_bytes_changed':False,'repair':'New short source aliases with full original immutable repository paths and hashes in DEPENDENCY_INPUTS. Existing partial input copies only reused after exact byte comparison. No configuration or long-path permission change.','original_script_sha256':hashlib.sha256(raw).hexdigest(),'repaired_script_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'T0_not_reset':True}
dest=I/'SETUP_ERROR_AND_REPAIR.json';assert not dest.exists();dest.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(record,ensure_ascii=False,indent=2))

from pathlib import Path
import hashlib,json
B=Path(__file__).resolve().parents[1]
src=B/'runtime/stage_native_actual_002.py'
s=src.read_text(encoding='utf-8').replace('operation_source_read_002','operation_source_read_003').replace('p.WRITE=False\n','p.WRITE=False\np.api(\'pulls/91\')  # Existing supported GET initializes the private credential; never printed.\n')
out=B/'runtime/stage_native_actual_003.py';assert not out.exists();out.write_text(s,encoding='utf-8',newline='\n')
f=B/'runtime/STAGING_ERROR_AND_REPAIR_002.json';assert not f.exists();f.write_text(json.dumps({'first_source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'failure':'Existing raw readback method needs prior ordinary guarded GET to initialize its credential; None concatenation occurred before network request','original_failure_preserved':True,'repair':'one supported read-only PR91 GET, then exact same explicit baseline raw reads','permission_or_policy_changes':False,'remote_writes':0},indent=2)+'\n',encoding='utf-8')
exec(compile(s,str(out),'exec'))

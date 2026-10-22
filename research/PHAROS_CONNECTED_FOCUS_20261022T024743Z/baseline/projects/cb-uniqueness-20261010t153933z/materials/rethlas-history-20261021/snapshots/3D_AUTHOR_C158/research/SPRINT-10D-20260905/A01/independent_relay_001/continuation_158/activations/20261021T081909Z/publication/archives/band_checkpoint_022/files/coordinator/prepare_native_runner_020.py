"""Preserve runner001; add post-review frozen-input and actual-newline binding."""
from pathlib import Path
from datetime import datetime,timezone
import ast,json,hashlib
A=Path(__file__).resolve().parents[1];p=A/'runtime/native_review_owned_001.py';q=A/'runtime/native_review_owned_002.py'
assert not q.exists();s=p.read_text(encoding='utf8')
needle="        (P/'ACTUAL_VERIFICATION.json').write_bytes(vp.read_bytes())"
more="""
        frozen_checks=[]
        for row in json.loads((P/'FILE_MANIFEST.json').read_bytes())['files']:
            fb=Path(row['frozen_path']).read_bytes()
            frozen_checks.append({'path':row['relative_path'],'bytes_equal':len(fb)==row['bytes'] and sha(fb)==row['sha256']})
        saved_bytes=saved.read_bytes()
        save(P/'POST_REVIEW_INPUT_BINDING.json',{'at':now(),'run_id':rid,
            'files':frozen_checks,'all_frozen_input_bytes_preserved':all(x['bytes_equal'] for x in frozen_checks),
            'actual_stdin_sha256':sha(stdin),'saved_prompt_sha256':sha(saved_bytes),
            'saved_prompt_raw_equals_stdin':saved_bytes==stdin,
            'saved_prompt_lf_normalized_equals_stdin':saved_bytes.replace(b'\\r\\n',b'\\n')==stdin.replace(b'\\r\\n',b'\\n'),
            'root_acceptance_requires_valid_binding':True})
"""
assert needle in s;s=s.replace(needle,needle+more);ast.parse(s);q.write_text(s,encoding='utf8')
(A/'runtime/verifier_gate/RUNNER_BINDING_REVISION_020.json').write_text(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),preserved=str(p),preserved_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected=str(q),selected_sha256=hashlib.sha256(q.read_bytes()).hexdigest(),model_requests=0,native_requests=0,status='PREPARED_NOT_DISPATCHED'),indent=2)+'\n',encoding='utf8')
print('Runner002 prepared; native requests zero.')

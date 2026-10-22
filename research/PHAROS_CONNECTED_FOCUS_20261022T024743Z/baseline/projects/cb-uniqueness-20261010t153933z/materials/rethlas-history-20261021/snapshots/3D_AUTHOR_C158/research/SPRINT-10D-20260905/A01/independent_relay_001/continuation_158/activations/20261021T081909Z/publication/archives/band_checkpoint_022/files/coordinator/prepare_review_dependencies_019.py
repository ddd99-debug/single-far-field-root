"""Repair018's Windows long-path spelling, checking every existing partial byte."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[1]))
S=A/'native/generation/data/c158.refs';V=A/'native/verification/data/c158_carried_sources'
assert V.exists() and not (V/'MANIFEST.json').exists()
rows=[];reused=0
for folder in ('dependencies','external'):
    s=S/folder;assert s.exists(),s
    for p in sorted(s.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts:continue
        rel=p.relative_to(S);b=p.read_bytes();q=V/rel;q.parent.mkdir(parents=True,exist_ok=True)
        if q.exists():assert q.read_bytes()==b;reused+=1
        else:q.write_bytes(b)
        assert q.read_bytes()==b
        rows.append(dict(relative_path=rel.as_posix(),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),source_path=str(p),review_copy=str(q),private_archive_full_bytes_allowed=folder!='external'))
record=dict(at=datetime.now(timezone.utc).isoformat(),activation_id='C158_20261021T081909Z',model_requests=0,native_requests=0,files=rows,all_bytes_equal=True,partial_files_reused_after_exact_check=reused,external_copyright_full_text_for_local_review_only=True,repair='018 failed at >260-character output path, FileNotFoundError errno2; existing bytes verified and preserved; extended path spelling only; no approval or permission change')
(A/'runtime/verifier_gate/CARRIED_DEPENDENCY_COPY_019.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(V/'MANIFEST.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(files=len(rows),bytes=sum(r['bytes'] for r in rows),all_bytes_equal=True,reused=reused,model_requests=0)))

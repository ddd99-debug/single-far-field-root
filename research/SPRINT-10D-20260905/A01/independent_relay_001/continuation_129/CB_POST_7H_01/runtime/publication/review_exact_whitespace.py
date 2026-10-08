"""Root review of actual CURRENT diagnostic bytes; unchanged publisher guard must pass.
No inherited whitespace exception, remote action, proof edit or rule relaxation.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re
H=Path(__file__).resolve().parent; REPO=Path('G:/RH_A01_20260908_001/publication')
load=lambda p:json.loads(p.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
rec=load(H/'PREPARED.json'); allow=load(H/'ALLOWLIST.json')
assert rec['policy_exit']==0
if rec['diff_exit']==0:
    print(json.dumps({'policy_exit':0,'diff_exit':0,'adjudication_needed':False}))
    raise SystemExit(0)
assert rec['diff_exit']==2 and not (H/'WHITESPACE_RECEIPT.json').exists()
operation=Path(rec['operation_dir']).resolve()
assert operation.is_relative_to(H.resolve())
stdout=(operation/'DIFF_CHECK.stdout.txt').read_bytes()
stderr=(operation/'DIFF_CHECK.stderr.txt').read_bytes()
assert not stderr
by_path={r['path']:r for r in allow['files']}
rows=[]; previous=None; current=None
lines=stdout.decode('utf-8').split('\n'); assert lines[-1]==''
for raw in lines[:-1]:
    line=raw.removesuffix('\r')
    match=re.fullmatch(r'(.+):(\d+): (new blank line at EOF|trailing whitespace)\.',line)
    if match:
        path,number,kind=match.groups(); number=int(number)
        assert path in by_path and path.startswith(allow['prefix'])
        b=(REPO/path).read_bytes(); assert sha(b)==by_path[path]['sha256']
        assert 1<=number<=len(b.split(b'\n'))
        source_line=b.decode('utf-8').split('\n')[number-1]
        if kind=='new blank line at EOF':
            assert not ''.join(b.decode('utf-8').split('\n')[number-1:]).strip()
        else:
            assert source_line.endswith((' ','\t','\r'))
        rows.append({'path':path,'line':number,'kind':kind,'archive_sha256':by_path[path]['sha256']})
        previous=kind; current=source_line
    else:
        assert previous=='trailing whitespace' and line.startswith('+')
        assert line[1:]==current.removesuffix('\r') or raw[1:]==current
        previous=None; current=None
assert rows
receipt={'schema':'cb-post-7h-01-whitespace-adjudication-v1','reviewed_by':'root_adjudicator',
    'observed_utc':datetime.now(timezone.utc).isoformat(),'head':rec['head'],
    'decision':'PRESERVE_EXACT_FROZEN_WHITESPACE',
    'reason':'Every current diagnostic is trailing whitespace or a blank final line in an exact pinned CB-POST-7H-01 archive blob. Frozen mathematical/source/prompt bytes and intentional source-version provenance are preserved rather than silently normalized. Current exact line/context checks passed. No other diagnostics or inherited exceptions.',
    'other_diagnostic_count':0,'actual_diff_exit':rec['diff_exit'],'actual_policy_exit':0,
    'diff_stdout_sha256':sha(stdout),'diff_stderr_sha256':sha(stderr),
    'diagnostic_count':len(rows),'rows':rows}
(H/'WHITESPACE_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'head':rec['head'],'current_whitespace_diagnostics':len(rows),
    'kinds':sorted({r['kind'] for r in rows}),'other_diagnostics':0,
    'archive_blob_bytes_changed':False,'rules_changed':False}))

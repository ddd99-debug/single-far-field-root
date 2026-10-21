"""Additive four-band checkpoint; no new model request or acceptance."""
from pathlib import Path
from datetime import datetime,timezone
import json,runpy
A=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[1]))
P=A/'publication';O=A/'native/generation/results/c158'
runpy.run_path(str(P/'prepare_selection_022.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='c158_select_028')
sel=json.loads((P/'PUBLISH_SELECTION.json').read_bytes())
items={x['logical']:x for x in sel['files']}
def add(p,logical):
    assert p.is_file();items[logical]=dict(source=p.relative_to(A).as_posix(),logical=logical)
for n in ('freeze_native_packet_024.py','read_certificate_status_025.py','CLOSED_UNION_AUDIT_027.json'):
    add(A/'coordinator'/n,'coordinator/'+n)
for n in ('PUBLISHED.json','REMOTE_READBACK.json'):
    add(P/'snapshots/band_checkpoint_022'/n,'publication/prior_band_checkpoint_022/'+n)
add(P/'prepare_selection_028.py','publication/prepare_selection_028.py')
add(P/'prepare_selection_029.py','publication/prepare_selection_029.py')
add(P/'SELECTION_FAILURE_028.json','publication/SELECTION_FAILURE_028.json')
ledger=json.loads((O/'COVERAGE_LEDGER.json').read_bytes())
assert ledger['counts']['C158_AUTHOR_CERTIFICATE_UNION']==304
assert ledger['counts']['UNCOVERED']==237
sel.update(at=datetime.now(timezone.utc).isoformat(),
           mathematical_status='CHECKPOINT_ACTIVE: first four complete broad-band physical certificates; 304 new whole leaves paid and 237 unpaid; full A158 and independent acceptance pending',
           files=list(items.values()))
(P/'PUBLISH_SELECTION.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(logical_files=len(items),new_whole_leaves=304,unpaid=237,native_requests=0)))


"""Current-stage copies of the established private additive archive helpers.
No Goal/model/service/Git/API mutation and no change to an old helper.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

H=Path(__file__).resolve().parent
R=H.parents[2]
PREV=R/'continuation_102/runtime/publication'
BASE='b599fe11b39db1be34a4dedc92e6807c8d256107'
OLD_BASE='d24fb6b1fbf98b1dd0aaa837fd24e159042a67d6'

def sha(raw):return hashlib.sha256(raw).hexdigest()

records=[]
for old,new in [('publish_stage.py','publish_stage.py'),
                ('c102_contract.py','c103_contract.py'),
                ('curate_stage.py','curate_stage.py')]:
    source=PREV/old;raw=source.read_bytes();text=raw.decode('utf-8')
    text=text.replace(OLD_BASE,BASE).replace('continuation_102','continuation_103')
    text=text.replace('T007','T008').replace('c102','c103').replace('C102','C103')
    text=text.replace('stage102.index','stage103.index')
    if new=='publish_stage.py':
        text=text.replace("old_tail='<!-- A01-C101-T -->\\nC101: #89; CB/SC UNRESOLVED.'",
                          "old_tail='<!-- A01-C102-T -->\\nC102: #89; CB/SC UNRESOLVED.'")
        text=text.replace('Archive C103 complete infinite-tail research and actual-source countertests',
                          'Archive C103 zero-control research and complete source-center mirror-route exclusion')
    destination=H/new
    assert not destination.exists(),destination
    destination.write_text(text,encoding='utf-8',newline='\n')
    records.append({'source':str(source),'source_sha256':sha(raw),
                    'destination':str(destination),'adapted_sha256':sha(destination.read_bytes())})

destination=H/'HELPER_ADAPTATION.json';assert not destination.exists()
destination.write_text(json.dumps({'schema':'c103-existing-private-archive-adaptation-v1',
 'at_utc':datetime.now(timezone.utc).isoformat(),'baseline':BASE,'files':records,
 'scope':'Existing alternate index, sole-parent additive commit, exact private PR/Issue flow and immutable HTTPS readback.',
 'current_curation_adjudication_still_required':True,
 'mathematical_or_remote_request':False,'old_helpers_changed':False,
 'new_platform_or_service':False},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'helpers_copied':len(records),'new_platform':False,'Git_or_API_mutation':False}))

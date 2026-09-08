"""Hash static publication sources and minimal local metadata; never execute them."""
from pathlib import Path
from datetime import datetime, timezone
import ast,hashlib,json
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
rows=[]
for rel in ['.runtime/github_continuation008.py','.runtime/build_c008_reports.py']:
    b=(RELAY/rel).read_bytes(); s=b.decode('utf-8-sig'); ast.parse(s)
    rows.append({'path':rel,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
old=json.loads((RELAY/'.runtime/publication/continuation008/old_comment.json').read_text(encoding='utf-8-sig'))
entry=json.loads((RELAY/'continuation_008/inputs/CURRENT_INPUT.json').read_text(encoding='utf-8-sig'))
record={'observed_utc':datetime.now(timezone.utc).isoformat(),
        'status':'STATIC_PREFLIGHT_ONLY_NOT_FINAL_PUBLICATION_BINDING',
        'sources':rows,'publisher_executed':False,'remote_calls':False,
        'old_comment_id':old['id'],
        'old_body_ci_marker_count':old['body'].count('本次 HEAD 的 CI 最终状态待检查回填。'),
        'entry_comment_count':len(entry['comments']),
        'publication_outcome_observed':False,
        'history_wording_objection':'WITHDRAWN_AFTER_READING_ACTUAL_SAME_COMMENT_PUBLISHER'}
dst=HERE/'PUBLISHER_DRAFT_OBSERVATION.json'
assert not dst.exists(),'Preserve earlier observations; write a new version.'
dst.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))

"""Document current assembly adaptation; read hashes, never mutate old helpers."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];R=A.parent;H=A/'runtime/publication'
def row(file):
    b=file.read_bytes()
    return {'path':str(file),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
out={'schema':'c107-current-archive-assembly-scope-v1',
    'observed_utc':datetime.now(timezone.utc).isoformat(),
    'prior_assembly_sources_read':[row(R/'continuation_106/runtime/publication'/name)
        for name in ('curate_stage.py','finalize_root.py')],
    'current_assembly_sources':[row(H/name)for name in ('curate_stage.py','finalize_stage.py')],
    'changes':['Current baseline/labels only in the existing publish/contract helper; exact adaptation receipt remains separate.',
        'Post-close assembly binds actual role counts, current proof-read coverage and scoped novelty gate instead of inheriting C106 three-author/two-reviewer/one-fresh assertions.',
        'No mature claim permits zero nonauthor reviews and zero fresh, explicitly recorded as NOT_DISPATCHED/NOT_SUBMITTED.',
        'Exact metadata shards and mathematical JSONL text aliases comply with the unchanged 1 MB author policy; caches, raw API responses, configurations and private native transcripts remain LOCAL_ONLY.',
        'Same actual Goal readbacks, counters, owned child closes, process exit and old-boundary hash audit are mandatory before curation.'],
    'old_helpers_changed':False,'policy_changed':False,'services_or_models_started':False,
    'Git_or_network_mutations':False,'assembly_executed':False}
dest=A/'runtime/ARCHIVE_ASSEMBLY_SCOPE.json';assert not dest.exists()
dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({key:value for key,value in out.items()if key not in ('changes','prior_assembly_sources_read','current_assembly_sources')}))

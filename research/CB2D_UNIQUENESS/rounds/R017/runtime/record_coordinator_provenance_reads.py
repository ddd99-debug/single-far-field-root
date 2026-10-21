"""Record actual post-compaction provenance reads; no retroactive evidence."""
from pathlib import Path
import datetime, hashlib, json

root = Path(__file__).resolve().parents[1]
scopes = {
    'results/frozen/C_001/C001/SOURCE_VERSION_HISTORY.md': 'FULL. Earlier numerical sources are explicitly reconstructed from visible patches, not contemporaneously frozen snapshots. The current final-step source is separately bound.',
    'results/frozen/C_001/C001/SOURCES.md': 'FULL applicability and primary special-function source scope. This read does not independently validate numerical code or continuous errors.',
    'results/frozen/C_001/C001/EVENTS.md': 'FULL live author chronology, initial symmetry-screen correction, source-version gap, original response recomputation and numerical limitations.',
    'TASK.md': 'FULL reread of exact R017 contract, especially the actual-confluence/nonleading-challenge gate for an early CHECKPOINT.',
    'input/prompts/R_003.md': 'FULL currently dispatched nonleading-challenge prompt; no author feedback sent before its FIRST_REPORT.',
}
rows = []
for rel, scope in scopes.items():
    data = (root / rel).read_bytes()
    rows.append({'path': rel, 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data), 'scope': scope})
payload = {
    'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'reader': 'coordinator/root', 'independent_acceptance': False,
    'readings': rows,
    'provenance_limit': 'C001 v1/v2 reconstruction is retained as reconstruction. No missing historical hash, prompt, execution or review is retroactively supplied.',
    'read_error': 'A guessed helper filename record_coordinator_reads4.py was absent; rg then located record_coordinator_second_draft_reads.py. No mutation or permission failure.',
}
dest = root / 'results/COORDINATOR_READ_LEDGER_005.json'
with dest.open('x', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)
    f.write('\n')
print(json.dumps({'files': len(rows), 'record': str(dest)}))

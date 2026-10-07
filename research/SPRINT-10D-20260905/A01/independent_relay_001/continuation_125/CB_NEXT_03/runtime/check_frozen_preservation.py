"""Read-only exact preservation check at the observed safe boundary.

No old text is exported. Hash checking does not assert semantic novelty.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess

B = Path(__file__).resolve().parents[1]
REPO = Path('G:/RH_A01_20260908_001/publication')
BASE = '1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36'
baseline = json.loads((B / 'PRESERVATION_BASELINE.json').read_bytes())
out = B / 'execution_evidence/FROZEN_PRESERVATION_RECEIPT.json'
assert not out.exists()
assert (B / 'runtime/native_execution_001/PROCESS_EXIT.json').is_file()

def git(*args):
    return subprocess.run(['git', '-c', 'core.longpaths=true', '-c', 'core.fsmonitor=false', *args],
                          cwd=REPO, capture_output=True, check=True).stdout

def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

failures = []
for row in baseline['dependencies']:
    file = REPO / row['repository_path']
    if not file.is_file() or file.stat().st_size != row['bytes'] or digest(file) != row['sha256']:
        failures.append({'scope': 'required_frozen_start', 'path': row['repository_path']})

old_curation_path = ('research/SPRINT-10D-20260905/A01/independent_relay_001/'
                     'continuation_124/CB_NEXT_02/ARCHIVE_CURATION.json')
old_raw = git('show', BASE + ':' + old_curation_path)
old = json.loads(old_raw)
count = 0
for row in old['copies_byte_exact']:
    file = Path(row['source']).resolve()
    assert file.is_relative_to(REPO.resolve()), 'Old source mapping outside actual project'
    if not file.is_file() or file.stat().st_size != row['bytes'] or digest(file) != row['sha256']:
        failures.append({'scope': 'old_exact_archive_sources', 'archive': row['archive']})
    count += 1

index_text = git('rev-parse', '--git-path', 'index').decode('utf-8').strip()
index = Path(index_text)
if not index.is_absolute():
    index = REPO / index
receipt = {
    'schema': 'cb-next-03-frozen-preservation-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'required_frozen_start_count': len(baseline['dependencies']),
    'old_archive_exact_source_count': count,
    'old_curation_commit': BASE, 'old_curation_sha256': hashlib.sha256(old_raw).hexdigest(),
    'changed_or_missing_count': len(failures),
    'all_checked_old_sources_byte_unchanged': not failures,
    'HEAD_unchanged': git('rev-parse', 'HEAD').decode().strip() == baseline['head'],
    'branch_unchanged': git('branch', '--show-current').decode().strip() == baseline['branch'],
    'original_index_unchanged': digest(index) == baseline['index_sha256'],
    'C064_and_244_exclusions': 'Separately checked by unchanged publisher tree guard before push/readback',
    'old_private_contents_exported': False,
    'hashes_are_not_semantic_reading_or_novelty_evidence': True,
    'out_of_scope_old_live_streams_checked': False}
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8', newline='\n')
print(json.dumps(receipt, indent=2))
if failures:
    (B / 'runtime/FROZEN_PRESERVATION_FAILURES_LOCAL.json').write_text(
        json.dumps(failures, indent=2)+'\n', encoding='utf-8', newline='\n')
assert not failures, 'Actual preservation discrepancies saved locally; not silently repaired'
assert all(receipt[x] for x in ('HEAD_unchanged', 'branch_unchanged', 'original_index_unchanged'))

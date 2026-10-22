"""Bind full personal reads to the final original-main stage; no review promotion."""
from pathlib import Path
import datetime, hashlib, json

root = Path(__file__).resolve().parents[1]
base = root / 'results/frozen/MAIN_003/MAIN003'
seen = {
    'PERSONAL_ADJUDICATION.md': 'c4c1de500b38025697143e8551df24a8ea351fdb0dcbcb02855ea82edea1fa35',
    'ATTRIBUTION_CORRECTION.md': 'b3f8ff0144cccc1f6850e253ce28afead4499c6322886a8372641cb391ba12d1',
    'FAILURES_AND_PROVENANCE.md': '759bad9155f7ea207c5e42b90b93abd7669181d00049c5b55db8f86d89cf4de6',
    'RESULT.md': '63f4aa8779c2f354502bc8143aab9a4bc221bc5581ac43b1704f9ed0a1f10430',
}
rows = []
for name, sha in seen.items():
    p = base / name; b = p.read_bytes()
    assert hashlib.sha256(b).hexdigest() == sha, 'A read target changed: reread before recording'
    rows.append({'path': p.relative_to(root).as_posix(), 'sha256': sha, 'bytes': len(b),
                 'scope': 'FULL body read in current turn; subsequent completed-stage freeze bytes match the hash of the actually read file'})
old = root / 'results/frozen/MAIN_002'
new = root / 'results/frozen/MAIN_003'
previous = json.loads((old / 'FROZEN_MANIFEST.json').read_text())
for x in previous['files']:
    assert (old / x['path']).read_bytes() == (new / x['path']).read_bytes()
out = {'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
       'reader': 'coordinator/root', 'independent_acceptance': False,
       'readings': rows,
       'personal_checks': ['Original-plane and full radiation factors in the one-obstacle commutator',
                           'Off-root outer remainder sign, J=exterior DtN(T), all tangential and original-source cross terms',
                           'Finite-weight unknowns versus eventual large-weight compatibility',
                           'Complete source susceptibility and isolated-root versus exclusion distinction',
                           'Provenance correction does not repair a missing source proof or modify frozen bytes'],
       'all_previous_main_frozen_files_unchanged': True, 'previous_main_files': len(previous['files']),
       'decision': 'Adopt original-main bounded CHECKPOINT; no further mathematical research or model review planned.',
       'not_exhaustion': True,
       'review_limits': 'R003 addendum and MAIN003 new expansion remain author work; no fresh terminal acceptance.',
       'finalization_delta': 'FAILURES_AND_PROVENANCE was first read at e80f2dd04fd5afdf36ac372a603bc4c9a19512942091650379a525b7202aacec. During author finalization it gained the actual pre-tool JavaScript delimiter error entry. The final 759bad... body was reread in full after immutable freeze; mathematical adjudication/correction/result hashes were unchanged.',
       'display_correction': 'A Select-Object query initially chose absent summary properties and displayed null. Reading actual header showed packet_files_checked=90, packet_mismatches=0, old_files_checked=18, old_file_mismatches=0. The null display was not a failed hash comparison; only header scope read for that metadata.',
       'control_not_yet_inferred': 'Fixed publication/readback and actual Goal pause/owned lifecycle are separate obligations.'}
with (root / 'results/COORDINATOR_READ_LEDGER_007.json').open('x', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2); f.write('\n')
print(json.dumps({'full_read_files': len(rows), 'previous_main_files_unchanged': len(previous['files']), 'decision': 'CHECKPOINT'}))

"""Read-only source binding and freeze of the new annular gauge candidate."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent
assert OUT.name == 'analytic_gauge_precheck' and OUT.parent.name == 'continuation_009'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def info(data):
    return {'bytes': len(data), 'sha256': digest(data)}

def write_new(name, data):
    p = OUT / name
    assert p.parent.resolve() == OUT and not p.exists(), 'Preserve prior output: ' + str(p)
    p.write_bytes(data)

def write_json(name, obj):
    write_new(name, (json.dumps(obj, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))

rows = [
    ('continuation_009/NEXT_RESEARCH_INPUT.md', None,
     'Exploratory root proposal; not an established theorem'),
    ('continuation_009/local_spectral_realization/PROOF.md',
     '4830f81d064f97048cd2a981d5c6e958568c3633c44e76342fb6f19ebbc03ab6',
     'Complete earlier spectral construction, independently read; needed machinery rederived in new proof'),
    ('continuation_009/borel_actual_instance/PROOF.md', None,
     'Exact designated consistent canonical prefix; no Borel conclusion used'),
    ('continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md',
     'd970b94fd797fc595a023d5809c8b273c5ab77813f99938eb6d24081237d00b0',
     'Complete fixed seed and n>=4 rule; full prior read and exact key formulas re-read'),
    ('continuation_008/third_order_attack/PROOF.md',
     'c0d6043285cafe9310278588a39539326a84e924e116fb82f3273104a773847e',
     'Complete actual third total field and graph coefficient; read'),
    ('continuation_008/curved_incident_test/PROOF.md',
     '47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab',
     'Complete actual second total field and interpolation graph coefficient; prior full read and exact formulas re-read'),
    ('continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
     '7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11',
     'Complete canonical first-order definition; prior author participation disclosed'),
    ('continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md',
     '3b133ba1f8296a2cfdf2080db3a544ff746b7cb11ad8032f118139a4fd4bc41b',
     'Full 533337-byte carrying packet for later complete fresh input; no numerical replay or verdict premise'),
]
when = datetime.now(timezone.utc).isoformat()
records, checks = [], []
for relative, expected, role in rows:
    path = RELAY / relative
    raw = path.read_bytes()
    stable = raw == path.read_bytes()
    ok = stable and (expected is None or digest(raw) == expected)
    records.append({'source': relative, **info(raw), 'expected_sha256': expected,
                    'stable_read': stable, 'role': role})
    checks.append({'check': 'Exact stable source: ' + relative, 'passed': ok})
    if relative.endswith('/NEXT_RESEARCH_INPUT.md'):
        write_new('OBSERVED_NEXT_RESEARCH_INPUT.md', raw)

old = (RELAY / rows[-1][0]).read_bytes().decode('utf-8-sig').replace('\r\n', '\n').strip()
for relative, _, _ in rows[3:7]:
    text = (RELAY / relative).read_bytes().decode('utf-8-sig').replace('\r\n', '\n').strip()
    checks.append({'check': 'Complete canonical source in carrying M48 proof: ' + relative,
                   'passed': text in old})
passed = all(row['passed'] for row in checks)
write_json('SOURCE_BINDING.json', {
    'created_at_utc': when, 'new_result_status': 'UNVERIFIED_NEW_COMPLETE_CANDIDATE',
    'sources': records, 'checks': checks, 'all_binding_checks_pass': passed,
    'native_verdicts_used_as_premises': False, 'new_numerical_replay': False,
    'external_source_retrieval': False, 'original_goal_completed': False,
    'scope': 'Analytic bounded-annular realization of the complete fixed canonical TOTAL jet only',
})
assert passed, 'Preserve failed binding record; no source changes permitted.'
write_json('PRECHECK_OUTCOME.json', {
    'recorded_at_utc': datetime.now(timezone.utc).isoformat(),
    'status': 'Complete new proof candidate prepared; independent fresh check pending',
    'verified_by_author_derivation': [
        'Actual n>=4 outer zero, inner five-real-quadratic span, total regular l=1 zero',
        'Actual total U2 and U3 regular l=1 zero; incident coefficients must not substitute',
        'Complete direct third graph h_R retained in cubic seed',
        'Positive Wronskian Cauchy sign and G0=sqrt(4pi/3)/sqrt(H) times identity',
        'Fixed-middle-band analytic frame trace; alternative full cofactor integral',
        'Five symmetric constraints, Hadamard rank and analytic IFT',
        'Exact all-order comparison including beta first three coefficients zero',
        'Same physical germ under alternate cutoffs gives compact Eulerian analyticity',
    ],
    'corrected_proposal_limits': [
        'Off-constraint cluster columns are not scalar Helmholtz solutions; use surface invariance only after Bc=0',
        'Only multiplicity at least two; base multiplicity is three',
    ],
    'unproved': [
        'Global entire-incident/outgoing convergence or Cauchy range membership',
        'Exact coefficient-one-plane physical pair',
        'Parameter continuation to one',
        'Original unrestricted uniqueness Goal',
    ],
    'actions_not_taken': ['native request', 'numerical replay', 'Git', 'publication', 'Goal', 'B',
                          'installation', 'account reset or purchase', 'recursive worker'],
})
files = {p.name: info(p.read_bytes()) for p in sorted(OUT.iterdir()) if p.is_file()}
write_json('FREEZE_MANIFEST.json', {
    'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'New analytic gauge theorem for the complete fixed canonical annular jet',
    'status': 'COMPLETE_AUTHOR_CANDIDATE_PENDING_FRESH_VERIFICATION',
    'files': files, 'all_source_checks_pass': passed,
    'old_frozen_source_writes': False, 'native_request_by_worker': False,
    'new_numerical_experiment': False, 'original_goal_status': 'UNRESOLVED',
})
write_new('CHECKSUMS.sha256', ('\n'.join(digest(p.read_bytes()) + '  ' + p.name
    for p in sorted(OUT.iterdir()) if p.is_file()) + '\n').encode('ascii'))
print(json.dumps({'status': 'FROZEN', 'source_checks': len(checks), 'all_checks_pass': passed,
                  'statement': info((OUT / 'STATEMENT.md').read_bytes()),
                  'proof': info((OUT / 'PROOF.md').read_bytes()),
                  'manifest': info((OUT / 'FREEZE_MANIFEST.json').read_bytes())}, indent=2))

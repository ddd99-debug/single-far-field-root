"""Freeze R1 scope-repair evidence without touching any prior artifact."""
import datetime
import hashlib
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent
ROOT = OUT.parents[5]
PRIOR = OUT.parent
PACKET = ROOT / 'results/c018_topology/T038/review_packet002'
OLD = ROOT / 'results/c018_topology/T038/review_packet001'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_new(name, content):
    path = OUT / name
    assert path.parent == OUT
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(content)

def json_new(name, data):
    write_new(name, json.dumps(data, indent=2, ensure_ascii=False) + '\n')

def artifact(path):
    return {'path': path.relative_to(ROOT).as_posix(),
            'bytes': path.stat().st_size, 'sha256': digest(path)}

inventory = json.loads((OUT / 'INVENTORY_AND_REUSE.json').read_text(encoding='utf-8'))
logs = [json.loads(line) for line in (OUT / 'READ_LOG.jsonl').read_text(encoding='utf-8').splitlines()]
prior_scope = json.loads((PRIOR / 'READ_SCOPE.json').read_text(encoding='utf-8'))
prior_binding_path = PRIOR / 'INITIAL_BINDING.json'
assert digest(prior_binding_path) == '2176690cda6c6cbec68e561a1f38dde05d161e17dc5ba515023d4c0cce50770a'
prior_binding = json.loads(prior_binding_path.read_text(encoding='utf-8'))
preserved = []
for entry in prior_binding['artifacts']:
    path = ROOT / entry['path']
    assert path.is_relative_to(PRIOR) and not path.is_relative_to(OUT)
    assert digest(path) == entry['sha256']
    assert path.stat().st_size == entry['bytes']
    preserved.append({**entry, 'unchanged': True})
assert digest(PRIOR / 'INITIAL_REPORT.md') == 'dea6a180a8a258018ddac1b99902cd03c02d7a279c9a6192a31a3af4137fc4bd'

application = {
    'packet001/STATEMENT.md': 'Prior theorem scope only; its different family is not the repaired target.',
    'packet001/PROOF.md': 'Whole uniform response chain reconstructed; n_new-specific final payments replaced by packet002 old-a payments.',
    'packet001/FAMILY_FREEZE.json': 'Compared for exact n_new discrepancy; not used to choose or enlarge the old radius.',
    'packet001/OLD_THRESHOLD_BINDING_PROOF.md': 'Uniform constants and threshold formulas only; its historical-instantiation assertion is corrected from new old-source bytes.',
    'packet001/CLAIM_DIFFERENCE.md': 'Compared-prior scope metadata; no acceptance label is a premise.',
    'packet001/MODULE_DICTIONARY_001.md': 'Scalar K versus B angular -Delta/2 versus C angular -Delta kept distinct.',
    'packet001/modules/A003_RIGOROUS_LINEAR_ALL_ROOT.md': 'Generic exact Hankel/Gaunt, derivative-of-defect and disk estimates reapplied at old bands; source and ell costs recomputed at a>8M.',
    'packet001/modules/B002_COMPLETE_QUADRATIC_K.md': 'Complete quadratic identity and source-sensitive gain uniform at old band; cost weakened to 1/800.',
    'packet001/modules/C001_FIXED_OUTPUT_GREEN_GAIN.md': 'Whole physical correction and both Green terms on actual current wall; cost weakened to 3/8.',
    'packet001/modules/C002_COMPLETE_CUBIC_QUARTIC_GAIN.md': 'Complete noncommuting cubic and quartic identities at old bands; costs rechecked without pi savings.',
    'packet001/old/P2_COMPLETE_WALL.md': 'Same exact Cstar recursion, full infinite source, bilateral collar, nonlinear wall trace and correction; old radius meets every premise.',
    'packet001/old/P3_UNIFORM_ASYMPTOTIC.md': 'Generic finite-product defect and derivative majorants; real inverse and actual Newton center rechecked at old a.',
    'packet001/old/P4_HANKEL_AND_OUTGOING.md': 'Exact Hankel/outgoing conventions and full all-mode transfer; old a remains an integer multiple of pi.',
    'packet001/old/PULLBACK_MASS_001.md': 'One mass determinant, full outer DtN and original nonzero load retained for continuity.',
    'packet001/old/PROOF.md': 'Complete integrated old analytic/geometric chain; not treated as revoking the newly staged earlier explicit instance.',
    'packet001/old/STATEMENT.md': 'Compared for complete old statement and geometry; no presumed revocation of the earlier explicit integer.',
    'packet001/priors/A008_NEXT_OUTPUT_TEST_AND_CORRECTIONS.md': 'Precise prior delta only: upper bound/proposed row versus signed every-root exclusion.',
}

scope = []
for entry in inventory:
    rel = entry['packet_relative_path']
    path = PACKET / rel
    assert digest(path) == entry['sha256'] and path.stat().st_size == entry['bytes']
    reads = [x for x in logs if x['packet_relative_path'] == rel]
    assert all(x['sha256'] == entry['sha256'] for x in reads)
    prior_full = entry.get('prior_semantic_status') == 'FULL'
    if rel.startswith('packet001/'):
        assert path.read_bytes() == (OLD / rel[len('packet001/'):]).read_bytes()
        assert entry['sha256'] == entry['prior_sha256']
    total = reads[0]['total_lines'] if reads else entry.get('total_lines')
    intervals = sorted((x['start'], x['end']) for x in reads)
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    fresh_full = bool(total) and merged == [[1, total]]
    fresh_status = 'FULL' if fresh_full else 'PARTIAL' if merged else 'NONE'
    status = 'FULL' if fresh_full or prior_full else 'HASH_ONLY' if not merged else 'PARTIAL'
    assert status != 'PARTIAL', rel
    if status == 'HASH_ONLY':
        assert '/exact_checks/' in '/' + rel
        applicability = 'Noncarrying author check artifact; hash-only; contents not read and result not used.'
    else:
        applicability = application.get(rel, 'Full new evidence or exact-byte source/dependency metadata; statements and provenance distinguished in REPORT.md.')
    scope.append({
        'path': path.relative_to(ROOT).as_posix(), 'packet_relative_path': rel,
        'bytes': entry['bytes'], 'sha256': entry['sha256'],
        'overall_semantic_status': status, 'total_lines': total,
        'fresh_read_status': fresh_status, 'fresh_ranges': merged,
        'prior_semantic_status': entry.get('prior_semantic_status', 'NONE'),
        'prior_ranges': entry.get('prior_ranges'),
        'prior_sha256': entry.get('prior_sha256'),
        'prior_packet_byte_equality_rechecked': entry.get('equal_to_prior_packet_bytes', False),
        'applicability_checked': applicability,
    })

counts = {
    'packet_files': len(scope),
    'fresh_FULL': sum(x['fresh_read_status'] == 'FULL' for x in scope),
    'fresh_PARTIAL_reread_plus_prior_FULL': sum(x['fresh_read_status'] == 'PARTIAL' and x['prior_semantic_status'] == 'FULL' for x in scope),
    'prior_FULL_without_fresh_reread': sum(x['fresh_read_status'] == 'NONE' and x['prior_semantic_status'] == 'FULL' for x in scope),
    'overall_FULL': sum(x['overall_semantic_status'] == 'FULL' for x in scope),
    'overall_PARTIAL': sum(x['overall_semantic_status'] == 'PARTIAL' for x in scope),
    'HASH_ONLY_noncarrying': sum(x['overall_semantic_status'] == 'HASH_ONLY' for x in scope),
}
assert counts == {'packet_files':49, 'fresh_FULL':12, 'fresh_PARTIAL_reread_plus_prior_FULL':5,
                  'prior_FULL_without_fresh_reread':17, 'overall_FULL':34, 'overall_PARTIAL':0,
                  'HASH_ONLY_noncarrying':15}, counts
json_new('READ_SCOPE.json', {'schema':'independent-scope-read-record-v1', 'counts':counts, 'files':scope})
md = ['# R1 exact read scope — packet002', '',
      'FULL means semantic reading, including exact-byte prior FULL reuse where stated. Hash-only is not semantic reading. Every carrying mathematical text is FULL overall; no carrying PARTIAL read remains. Twelve files were read freshly FULL. Five copied files received partial fresh rereads in addition to prior FULL reading; seventeen other copied files retain verified prior FULL coverage. Fifteen noncarrying author check files were hashed only.', '',
      'All 33 packet001 copies were byte-compared to the original packet and matched the hashes in R1\'s immutable prior READ_SCOPE.json. The prior verdict is not a premise. REPORT.md rechecks their precise uniform applicability at the original old radius and replaces every n_new-dependent payment.', '',
      '| Packet-relative file | SHA256 | Lines | Fresh read ranges/status | Prior FULL ranges | Overall |',
      '|---|---|---:|---|---|---|']
for x in scope:
    fresh = ', '.join(f'{s}-{e}' for s,e in x['fresh_ranges']) or 'none'
    prior = x['prior_ranges'] if x['prior_semantic_status'] == 'FULL' else 'none'
    md.append(f"| {x['packet_relative_path']} | {x['sha256']} | {x['total_lines'] or 'not read'} | {fresh}; {x['fresh_read_status']} | {prior} | {x['overall_semantic_status']} |")
md += ['', '## Applicability record', '']
for x in scope:
    if x['overall_semantic_status'] == 'FULL':
        md.append(f"- `{x['packet_relative_path']}`: {x['applicability_checked']}")
md += ['', '## Own evidence and authority exposure', '',
       'The original T038.md and its USER_TASK.md had prior FULL authority coverage in this same role; the current user instruction specifies the scope-repair target and restricted output path. No external source or new authority was fetched. My own prior INITIAL_BINDING.json and READ_SCOPE.json were read for preservation and coverage, and my own current report/check/read metadata were inspected. These do not supply an independent acceptance premise. The raw fresh packet-read log is READ_LOG.jsonl. See EXPOSURE.md for status labels and mentions of excluded records.', '']
write_new('READ_SCOPE.md', '\n'.join(md))

exact = json.loads((OUT / 'EXACT_RETURN.json').read_text(encoding='utf-8'))
assert len(exact['checks']) == 39 and exact['all_passed']
assert all(x['pass'] for x in exact['checks'])
assert len(exact['packet_hashes']) == 48 and all(x['matches'] for x in exact['packet_hashes'])
time = datetime.datetime.now(datetime.timezone.utc).isoformat()
json_new('COMPLETION.json', {
    'at_utc':time, 'status':'COMPLETE', 'verdict':'PROVED',
    'scope':'one independent audit of packet002 at the original old instance',
    'report':'REPORT.md', 'binding':'BINDING.json', 'first_unsupported_arrow':'NONE',
    'peer_discussion_occurred':False, 'author_repair_content_by_R1':False,
    'owned_descendants':0, 'owned_pending_requests_at_normal_return':0,
    'normal_return_requested':True, 'self_close_performed':False,
    'memory':'NOT_INITIALIZED', 'search':'NOT_SUBMITTED', 'verification_service':'NOT_SUBMITTED',
    'general_CB_SC':'UNRESOLVED', 'new_physical_state_count':0,
})
binding = {
    'schema':'independent-scope-repair-binding-v1', 'frozen_at_utc':time,
    'role':'R1', 'problem_id':'c018_topology/T038', 'RH_MODE':'RETHLAS_ONLY',
    'requested_model':'gpt-6-astra', 'requested_reasoning_effort':'ultra',
    'fork_context':False, 'actual_backend':'UNKNOWN',
    'packet':PACKET.relative_to(ROOT).as_posix(),
    'packet_checksums_sha256':digest(PACKET/'CHECKSUMS.sha256'),
    'statement_sha256':digest(PACKET/'STATEMENT.md'),
    'proof_sha256':digest(PACKET/'PROOF.md'),
    'old_family_identification_sha256':digest(PACKET/'OLD_FAMILY_IDENTIFICATION.json'),
    'report_sha256':digest(OUT/'REPORT.md'),
    'verdict':'PROVED', 'supports_declared_theorem':True,
    'verdict_scope':'old-instance fixed-family exclusion, one independent NONAUTHOR review only',
    'first_unsupported_arrow':'NONE', 'author_repair_content':False,
    'historical_instantiation_supported_by_staged_bytes':True,
    'old_constants_exactly_equal_M':True, 'old_instance_revocation_presumed':False,
    'prior_initial_verdict_is_premise':False,
    'prior_binding_sha256':digest(prior_binding_path),
    'prior_bound_artifacts_preserved':preserved,
    'before_any_peer_discussion':True, 'peer_report_read':False,
    'ROOT_or_stage_verdict_read':False, 'author_check_contents_read':False,
    'remote_source_attestation_performed':False,
    'carrying_read_coverage':'FULL', 'coverage_counts':counts,
    'independent_new_exact_checks':39,
    'memory':'NOT_INITIALIZED', 'search':'NOT_SUBMITTED', 'verification_service':'NOT_SUBMITTED',
    'owned_descendants':0, 'owned_pending_requests_at_normal_return':0,
    'packet_files':[{k:x[k] for k in ('packet_relative_path','bytes','sha256')} for x in inventory],
    'artifacts':[artifact(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name not in {'CHECKSUMS.sha256','FREEZE_RAW.log'}],
}
json_new('BINDING.json', binding)
result = {'at_utc':time, 'packet_files_unchanged':len(inventory), 'packet001_copies_byte_equal':33,
          'prior_bound_artifacts_unchanged':len(preserved), 'prior_binding_unchanged':True,
          'coverage_counts':counts, 'new_exact_checks':39, 'all_passed':True,
          'report_sha256':digest(OUT/'REPORT.md'), 'binding_sha256':digest(OUT/'BINDING.json'),
          'first_unsupported_arrow':'NONE', 'pending_at_normal_return':0}
json_new('FREEZE_RETURN.json', result)
write_new('CHECKSUMS.sha256', ''.join(f'{digest(p)}  {p.name}\n' for p in sorted(OUT.iterdir())
                                    if p.is_file() and p.name not in {'CHECKSUMS.sha256','FREEZE_RAW.log'}))
print(json.dumps(result, indent=2))

"""Read-only source checks; write only this synthesis directory's binding."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent

EXPECTED = {
    'continuation_008/curved_incident_test/PROOF.md': '47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab',
    'continuation_008/curved_incident_test/STATEMENT.md': '982211459ab41295e284ff4eecdf28aab3ba2c0407937e895aeb8fcb268ae581',
    'continuation_008/verification/M47_entire_curved_incident_actual_agreement/proof.md': 'f33d046790045becb776266121b188d0b01cb7fc04a96a73ac52d8f8582eb2b4',
    'continuation_008/verification/M46_actual_contrast_and_all_first_velocities/proof.md': '33d77fd9d070692ce8db6bf64dad14e21c9c7d6d42216f9bc2eb66b9124a2464',
    'continuation_009/M50_COMBINED_STATEMENT.md': '39ee3d2e6aeaff79bc6c16f61d0314879006e81e3b68433363df66a26d8f37b8',
    'continuation_009/herglotz_curvature/ACTUAL_HERGLOTZ_OBSTRUCTION.md': '16a6b857ed79b0e7587474d9a089a650a5ae085c6b17848eddbb186dfce57c1a',
    'continuation_009/herglotz_curvature/PROOF.md': 'e74c5bcc1f6e8a10fe98d5e7a9b93ec59ea94826642cb3ac179b3b7a443291ab',
    'continuation_009/physical_ray_stokes/PROOF.md': '972c07742f0607579bd657dfadb6651502739852fe25862cdf8b0a56b7c72f14',
    'continuation_009/verification/M50_actual_ray_and_distribution_Herglotz_obstruction/proof.md': '30e0a5539a36a52e6057d6f633c03a73df3b700b3801e1ffb8fa933934551e36',
    'continuation_009/root_incident_topology/PROOF.md': 'c27072c68e29a281a5881e31b44d2d19d35db6e209a4c05ad18f1d3294a4078e',
    'continuation_009/root_incident_topology/STATEMENT.md': '4fa7530484c66865a1240f5b02594966d1738950419513aec457dd3ba7f06f05',
    'continuation_009/root_incident_topology/EXPLICIT_ESCAPE_EXAMPLE.md': 'bdc3cd5133f5e7a5168f494cb0a5fab02423761e1b9d14a10ffb0987bf43caed',
    'continuation_009/verification/M51_distribution_jets_and_local_Herglotz_escape/proof.md': 'c3dff0bbd2b86cf6e0c6a097be31fc1cdc75b519a42959882ee309aabf8b7719',
}
MAPS = [
    'continuation_008/curved_incident_test/SOURCE_BINDING.json',
    'continuation_009/herglotz_curvature/SOURCE_BINDING.json',
    'continuation_009/physical_ray_stokes/SOURCE_BINDING.json',
]
P47 = 'continuation_008/verification/M47_entire_curved_incident_actual_agreement/'
P50 = 'continuation_009/verification/M50_actual_ray_and_distribution_Herglotz_obstruction/'
P51 = 'continuation_009/verification/M51_distribution_jets_and_local_Herglotz_escape/'

def raw(path):
    target = (RELAY / path).resolve()
    assert target.is_relative_to(RELAY.resolve())
    return target.read_bytes()

def text(path):
    # Source inclusion concerns complete text; independent byte hashes below
    # preserve and distinguish original BOM / physical newline encodings.
    return raw(path).decode('utf-8-sig').replace('\r\n', '\n').replace('\r', '\n')

def record(path, role, expected=None):
    data = raw(path)
    result = dict(path=path, bytes=len(data), sha256=sha256(data).hexdigest(), role=role)
    if expected is not None:
        result['expected_sha256'] = expected
        result['matches_expected'] = result['sha256'] == expected
    return result

records = {p: record(p, 'complete mathematical source or complete carrying proof packet', h)
           for p, h in EXPECTED.items()}
map_checks = []
map_entries = {}
for name in MAPS:
    records[name] = record(name, 'source-hash metadata, not a theorem premise')
    source_map = json.loads(text(name))
    map_entries[name] = source_map['sources']
    for source in source_map['sources']:
        p = source['path']
        rec = record(p, 'mapped source; consult complete packet for mathematical role', source['sha256'])
        check = dict(source_map=name, path=p, expected_sha256=source['sha256'],
                     actual_sha256=rec['sha256'], matches_expected=rec['matches_expected'])
        if 'bytes' in source:
            check['expected_bytes'] = source['bytes']
            check['bytes_match'] = source['bytes'] == rec['bytes']
        map_checks.append(check)
        if p in records:
            assert records[p]['sha256'] == rec['sha256']
        else:
            records[p] = rec

embedded_checks = []
def embedded(packet, source):
    embedded_checks.append(dict(packet=packet, source=source,
                                complete_text_contained=text(source).strip() in text(packet)))

embedded(P47+'proof.md', 'continuation_008/curved_incident_test/PROOF.md')
for source in map_entries[MAPS[0]]:
    embedded(P47+'proof.md', source['path'])
for source in [
    'continuation_009/herglotz_curvature/ACTUAL_HERGLOTZ_OBSTRUCTION.md',
    'continuation_009/herglotz_curvature/PROOF.md',
    'continuation_009/physical_ray_stokes/PROOF.md',
    'continuation_008/verification/M46_actual_contrast_and_all_first_velocities/proof.md',
]:
    embedded(P50+'proof.md', source)
for source in map_entries[MAPS[1]]:
    embedded(P50+'proof.md', source['path'])
for source in [
    'continuation_009/root_incident_topology/PROOF.md',
    'continuation_009/root_incident_topology/EXPLICIT_ESCAPE_EXAMPLE.md',
    P47+'proof.md',
]:
    embedded(P51+'proof.md', source)

statement_checks = []
for packet, source in [
    (P47+'statement.md', 'continuation_008/curved_incident_test/STATEMENT.md'),
    (P50+'statement.md', 'continuation_009/M50_COMBINED_STATEMENT.md'),
    (P51+'statement.md', 'continuation_009/root_incident_topology/STATEMENT.md'),
]:
    records[packet] = record(packet, 'complete exact public statement')
    statement_checks.append(dict(packet=packet, author_source=source,
                                 complete_text_equal=text(packet).strip() == text(source).strip()))

shared = sorted(set(s['path'] for s in map_entries[MAPS[0]]) &
                set(s['path'] for s in map_entries[MAPS[1]]))
passed = (all(r.get('matches_expected', True) for r in records.values())
          and all(c['matches_expected'] and c.get('bytes_match', True) for c in map_checks)
          and all(c['complete_text_contained'] for c in embedded_checks)
          and all(c['complete_text_equal'] for c in statement_checks))
result = dict(
    created_at_utc=datetime.now(timezone.utc).isoformat(),
    relay_root=str(RELAY),
    contract='A_INDEPENDENT_RELAY_V1_20260908', device='A',
    requested_model='GPT-6 Astra / ultra', effective_backend='UNVERIFIED',
    purpose='M47/M50/M51 complete-proof compatibility and actual v2 non-tempered corollary',
    original_goal_solved=False, new_native_request=False, numerical_replay='NOT_RUN',
    git_operations='NOT_RUN', source_files_modified=False,
    byte_hashing='SHA256 of exact original bytes',
    text_comparison='UTF-8-sig decode, universal newlines, outer whitespace stripped only',
    sources=sorted(records.values(), key=lambda x:x['path']),
    original_source_map_checks=map_checks,
    shared_M47_M50_source_paths=shared,
    complete_embedded_source_checks=embedded_checks,
    exact_public_statement_checks=statement_checks,
    all_binding_checks_pass=passed,
    limitations='This is source binding, not a native verdict or an independent rerun of carrying certificates. No M53 premise.',
)
(OUT/'SOURCE_BINDING.json').write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
print(json.dumps(dict(all_binding_checks_pass=passed, sources=len(records),
                     map_checks=len(map_checks), embedded_checks=len(embedded_checks),
                     statement_checks=len(statement_checks),
                     failed_embeddings=[x for x in embedded_checks if not x['complete_text_contained']]), indent=2))
raise SystemExit(0 if passed else 1)

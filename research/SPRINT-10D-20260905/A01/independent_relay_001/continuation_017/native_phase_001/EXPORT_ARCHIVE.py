"""One-time, byte-preserving export of the frozen C017 native phase-one record.

This is archival tooling, not a mathematical computation or a verifier.
It refuses to overwrite any artifact. No native research code is executed.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import shutil

DEST = Path(__file__).resolve().parent
RELAY = DEST.parent.parent
REPO = RELAY.parents[3]
GEN = RELAY / '.runtime/c017_native_lead_001/generation'
SOURCE = GEN / 'results/c017_original/C017_NATIVE_LEAD_001'
BASELINE = RELAY / '.runtime/c017_native_lead_001/resume_002/FIRST_PHASE_OUTPUT_BASELINE.json'
assert DEST == RELAY / 'continuation_017/native_phase_001'
assert {p.name for p in DEST.iterdir()} == {'EXPORT_ARCHIVE.py'}, 'Refusing an existing export'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def relative(path):
    return path.relative_to(RELAY).as_posix()

def write_new(path, data):
    path.resolve().relative_to(DEST)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(data)

def write_json(name, obj):
    write_new(DEST / name, (json.dumps(obj, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))

raw_names = {
    'native_initial.json', 'native_virial.json', 'web_background.json',
    'search_crossing.json', 'search_outputs.json', 'search_arxiv_1.json',
    'search_arxiv_2.json', 'search_arxiv_3.json', 'search_web_1.json',
}
secret_patterns = {
    'private_key': r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
    'openai_token': r'\bsk-(?:proj-)?[A-Za-z0-9_-]{30,}',
    'github_token': r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})',
    'aws_access_key': r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
    'authorization_header': r'(?i)authorization\s*[:=]\s*["\x27]?(?:bearer|basic)\s+[A-Za-z0-9+/_.=-]{12,}',
    'credential_value': r'(?i)["\x27](?:api_key|access_token|refresh_token|client_secret)["\x27]\s*:\s*["\x27][A-Za-z0-9_./+=-]{12,}',
}
platform_patterns = {
    'session_jsonl': r'"type"\s*:\s*"(?:session_meta|response_item|event_msg)"',
    'raw_jsonrpc': r'"jsonrpc"\s*:\s*"2\.0"',
}
checked = []
def inspect(path, data):
    assert len(data) <= 1_000_000, path
    assert b'\x00' not in data, path
    text = data.decode('utf-8-sig')
    for label, pattern in {**secret_patterns, **platform_patterns}.items():
        assert not re.search(pattern, text), f'{label} requires review in {path}'
    if path.suffix == '.json':
        json.loads(text)
    checked.append(path.name)
    return text

baseline_bytes = BASELINE.read_bytes()
baseline = json.loads(baseline_bytes.decode('utf-8-sig'))
selected = []
excluded = []
for entry in baseline:
    src = Path(entry['path'])
    rel = src.relative_to(SOURCE)
    assert 'phase_002' not in rel.parts
    if 'downloads' in rel.parts:
        reason = 'Downloaded third-party PDF or its full-text extraction; not native mathematical output.'
    elif src.name in raw_names:
        reason = 'Raw theorem-search/web-search response; excluded from compact mathematical record.'
    elif src.name == 'CHECKSUMS.sha256':
        reason = 'Original full native inventory includes excluded raw sources. Replaced here by export-only checksums; original inventory hash retained.'
    else:
        reason = None
    if reason:
        excluded.append({'source': relative(src), 'sha256': entry['sha256'], 'bytes': entry['length'], 'reason': reason})
        continue
    data = src.read_bytes()
    assert digest(data) == entry['sha256'] and len(data) == entry['length'], f'Frozen phase-one source changed: {rel}'
    inspect(src, data)
    selected.append((src, rel, data, 'phase_one_frozen_baseline'))

original = GEN / 'data/c017_original/C017_NATIVE_LEAD_001.md'
original_bytes = original.read_bytes()
assert digest(original_bytes) == '842743f38b9623da11fbfd14577aced17d6bbc5c34be78e94111ab6fd5d26011'
assert original_bytes == (GEN / 'data/c017_original/C017_NATIVE_LEAD_001.refs/ORIGINAL_STATEMENT.md').read_bytes()
inspect(original, original_bytes)
selected.append((original, Path('ORIGINAL_STATEMENT.md'), original_bytes, 'original_task_statement'))

# Check the composite blueprint without running its writing/assembly script.
lead = (SOURCE / 'general_physical_20260912/LEAD_RESEARCH.md').read_text(encoding='utf-8')
surface = (SOURCE / 'general_physical_20260912/EXACT_SURFACE_ENERGY.md').read_text(encoding='utf-8')
blueprint = (SOURCE / 'blueprint.md').read_text(encoding='utf-8')
assert lead in blueprint and surface in blueprint and original_bytes.decode('utf-8') in blueprint
assert blueprint.startswith('# Incomplete working blueprint')
assert 'Not established. No exact admissible pair for alternative B has been constructed.' in blueprint
assert '## proof' in blueprint and 'CHECKPOINT' in blueprint
assert not (SOURCE / 'blueprint_verified.md').exists()

mapping = []
for src, rel, data, pin in selected:
    target = DEST / rel
    write_new(target, data)
    assert target.read_bytes() == data == src.read_bytes()
    mapping.append({'source': relative(src), 'export': relative(target), 'sha256': digest(data), 'bytes': len(data), 'pin_basis': pin, 'byte_identical': True})

scope = '''# C017 native phase-one mathematical record

Terminal verdict: CHECKPOINT. Evidence scope: AUTHOR_ONLY.

This directory preserves the completed first native research phase, which ended on 2026-09-12 at 04:04:14.8960381 UTC with process exit code 0. A successful process exit is not a mathematical verdict. The original coefficient-one, fixed-direction, fixed-frequency physical obstacle problem remains unresolved. No complete original proof or exact admissible counterpair was produced in this phase, and no phase-one result was submitted to the independent native verifier. Local derivations and exact computations retain their stated auxiliary scope; this export performs no mathematical promotion or independent audit.

The native configuration was gpt-6-astra with ultra reasoning. Backend identity is UNVERIFIED. RH_MODE was RETHLAS_ONLY. This archive contains the author's own first-phase output and its exact original task statement. It does not import Device B positions or later phase-two research.

## Preserved material

- ORIGINAL_STATEMENT.md preserves the entire exact native mathematical target. blueprint.md preserves the incomplete full-target proof object, including its explicit first open implication.
- RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd and RESEARCH_CHECKPOINT.md preserve the native lane's own final state and dependencies.
- general_physical_20260912 contains the full LEAD_RESEARCH, complete EXACT_SURFACE_ENERGY derivation, support comparison, exact test scripts, actual JSON/stdout outputs, and historical assembly/validation tools and their output.
- support_mismatch_20260912 contains the full mismatch argument, crossing argument, state and dependencies, including the small actual extraction failure/success log.
- support_radiation_20260912 contains the final radiation argument, original rejected-sign version, state and dependencies, exact successful standard-library check, and the failed Sympy script and stderr. Both historical names of the identical Sympy script are retained.

All native files and the original statement were copied as original bytes. EXPORT_MAP.json provides the source-to-export SHA256 map. Every copied result matched the pre-continuation FIRST_PHASE_OUTPUT_BASELINE.json, then matched its source again after copying. Native wording such as a locally proved auxiliary claim remains an author assertion; AUTHOR_ONLY governs the evidence status of this export.

## Negative results and limits

The surface-energy examples do not satisfy both physical plane-wave reproduction conditions and are not original-problem counterpairs. The rejected radiation report contains the original incorrect layer-potential sign; the final RESULT corrects it. Its historical claim that an empty stdout log was retained is also preserved verbatim; no missing log was invented. Failed Sympy and pypdf attempts are recorded, with no dependency installation performed for this archive. Research checkpoint and rejected mechanisms remain visible.

Only native mathematical narrative, code, actual small computational outputs, and necessary evidence metadata are included. EXCLUDED_SOURCE_FILES.json accounts for omitted raw search JSON, downloaded PDFs/full-text extractions, and original inventories covering those files. References in unchanged native documents to those omitted sources still point into the private native generation workspace. Platform sessions, memory, raw tool-call streams, and all phase_002 files are excluded. No raw platform transcript or downloaded third-party article is part of this export.

## Reproduction and archive checks

The exact mathematical scripts and their actual outputs are preserved together. Run copies of exact_tests.py, exact_surface_energy.py, and exact_checks_stdlib.py in a separate scratch directory to preserve this archive; the first two write output JSON beside themselves. The historical Sympy script requires Sympy and originally failed because that dependency was absent. assemble_blueprint.py and build_research_manifest.py are archived native-layout assembly tools, not standalone export runners; they expect the original generation data/results layout and must not be run against this frozen export. EXPORT_ARCHIVE.py records the one-time selective copying/checking procedure and refuses to overwrite an existing export. No mathematical scripts were rerun as part of export validation.

CHECKSUMS.sha256 covers every other file in this directory. The support-directory checksums cover only their exported files. These are newly generated export inventories, not the original native inventories. JSON parsing, UTF-8/binary/size checks, source equality and targeted credential/platform-raw scans are archival validation only. Manual content review found no credentials or platform-raw records in the selected native mathematical files; this is not an exhaustive security certification.

## Monitor boundary

During preparation, the root's cross-agent poll of managed execution 72797 returned Unknown process id. The owning operational agent then polled that same execution successfully: it returned session_id 72797 after approximately five seconds with no new stdout. A concurrent process check found the native Codex PID 28000 and wrapper PID 15056 alive, both created at 04:14:59 UTC. The then-current resume_003 receipt stated AUTHORIZED_NATIVE_RESUME_RUNNING, with no finished timestamp or terminal exit code. This difference is consistent with managed-execution ownership and is not evidence that native research stopped. This paragraph records that observation only; it is not a live status service. No second lead, restart, or intervention occurred during export. Active phase-two material was not copied or edited.
'''
write_new(DEST / 'AUTHOR_ONLY.md', scope.encode('utf-8'))
write_json('EXPORT_MAP.json', {
    'scope': 'AUTHOR_ONLY', 'original_goal': 'UNRESOLVED',
    'source_baseline': relative(BASELINE), 'source_baseline_sha256': digest(baseline_bytes),
    'path_base': 'independent_relay_001/', 'byte_copies': mapping,
})
write_json('EXCLUDED_SOURCE_FILES.json', {
    'path_base': 'independent_relay_001/', 'baseline_entry_count': len(baseline),
    'excluded_baseline_files': excluded,
    'excluded_whole_categories_outside_baseline': ['active phase_002', 'generation platform logs/session transcripts', 'generation memory', 'generation top-level downloaded literature'],
    'excluded_bytes_not_loaded_into_export': True,
})

for support in ('support_mismatch_20260912', 'support_radiation_20260912'):
    folder = DEST / support
    lines = [f'{digest(p.read_bytes())}  {p.relative_to(folder).as_posix()}' for p in sorted(folder.rglob('*')) if p.is_file()]
    write_new(folder / 'CHECKSUMS.sha256', ('\n'.join(lines) + '\n').encode('ascii'))

json_count = 0
for p in DEST.rglob('*'):
    if p.is_file():
        blob = p.read_bytes()
        assert len(blob) <= 1_000_000 and b'\x00' not in blob
        blob.decode('utf-8-sig')
        if p.suffix == '.json':
            json.loads(blob.decode('utf-8-sig'))
            json_count += 1
assert len(selected) - 1 + len(excluded) == len(baseline)
assert not any('phase_002' in p.relative_to(DEST).parts or p.suffix == '.pdf' or p.name in raw_names for p in DEST.rglob('*'))
assert all((RELAY / row['source']).read_bytes() == (RELAY / row['export']).read_bytes() for row in mapping)

write_json('EXPORT_VALIDATION.json', {
    'created_at_utc': datetime.now(timezone.utc).isoformat(),
    'operation': 'byte_preserving_archive_only', 'terminal_verdict': 'CHECKPOINT', 'scope': 'AUTHOR_ONLY',
    'root_agent_contract': 'AGENTS.md', 'root_agent_contract_sha256': digest((REPO / 'AGENTS.md').read_bytes()),
    'native_baseline_files': len(baseline), 'copied_native_baseline_files': len(selected) - 1,
    'copied_original_statements': 1, 'excluded_baseline_files': len(excluded),
    'copied_files': len(mapping), 'copied_bytes': sum(row['bytes'] for row in mapping),
    'copied_source_hash_match': True, 'post_copy_source_and_destination_equal': True,
    'all_exported_files_utf8_no_nul_under_one_million_bytes': True,
    'json_files_parsed_before_this_validation_file': json_count,
    'selected_native_credential_or_platform_raw_scan_findings': [],
    'manual_selected_native_content_review': 'Completed; no credentials, platform raw or full downloaded third-party text found.',
    'complete_blueprint_contains_reviewed_lead_surface_and_exact_original_statement': True,
    'phase_one_verifier_submission': False, 'independent_mathematical_audit_performed': False,
    'mathematical_scripts_rerun': False, 'active_phase_two_touched': False,
    'git_stage_commit_push_or_publication_performed': False,
    'new_export_metadata': ['AUTHOR_ONLY.md', 'EXPORT_ARCHIVE.py', 'EXPORT_MAP.json', 'EXCLUDED_SOURCE_FILES.json', 'EXPORT_VALIDATION.json', 'CHECKSUMS.sha256', 'support_mismatch_20260912/CHECKSUMS.sha256', 'support_radiation_20260912/CHECKSUMS.sha256'],
})
all_files = sorted(p for p in DEST.rglob('*') if p.is_file())
write_new(DEST / 'CHECKSUMS.sha256', ('\n'.join(f'{digest(p.read_bytes())}  {p.relative_to(DEST).as_posix()}' for p in all_files) + '\n').encode('utf-8'))
print(json.dumps({'destination': str(DEST), 'copied_files': len(mapping), 'copied_bytes': sum(row['bytes'] for row in mapping), 'excluded_baseline_files': len(excluded), 'total_export_files': len(all_files) + 1, 'status': 'ARCHIVE_COMPLETE_AUTHOR_ONLY'}, indent=2))

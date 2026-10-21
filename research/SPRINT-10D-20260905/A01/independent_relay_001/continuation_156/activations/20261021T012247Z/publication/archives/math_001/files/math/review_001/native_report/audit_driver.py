"""Use the repository's verification functions without writing outside this workspace."""
import importlib.util
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent.name
spec = importlib.util.spec_from_file_location('workspace_verification', ROOT / 'mcp/server.py')
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)
assert server.RESULTS_ROOT.resolve() == (ROOT / 'results').resolve()

if sys.argv[1] == 'init':
    prompt = (ROOT / 'results' / RUN / 'prompt.md').read_text(encoding='utf-8')
    statement = prompt.split('Statement: ', 1)[1].split('. Proof:\n', 1)[0]
    result = server.memory_init(RUN, meta={
        'statement': statement, 'input_shape': 'proof_markdown_text',
        'RH_MODE': 'AUDIT_RH', 'history_visibility': 'supplied frozen proof and its embedded dependencies only',
        'model': 'gpt-6-astra', 'reasoning_effort': 'ultra',
        'model_evidence': 'run log header and local .codex/config.toml; backend identity beyond that is not independently attested',
        'persistence': 'workspace mcp/server.py functions; configured remote stdio instance points to a different filesystem root'
    })
elif sys.argv[1] == 'append':
    records = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
    for item in records:
        server.memory_append(RUN, item['channel'], item['record'])
    result = {'appended': len(records)}
elif sys.argv[1] == 'finalize':
    payload = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
    result = server.validate_verification_output(payload)
    if not result['valid']:
        raise ValueError(result)
    server.memory_append(RUN, 'verification_reports', payload)
    result = server.write_verification_output(RUN, payload)
elif sys.argv[1] == 'check_and_hash':
    outdir = ROOT / 'results' / RUN
    statements = server.memory_query(RUN, 'statement_checks', limit=10000, reverse=False)['items']
    references = server.memory_query(RUN, 'reference_checks', limit=10000, reverse=False)['items']
    assert len(statements) == 68
    assert [e['record']['sequence'] for e in statements] == list(range(1,69))
    payload = json.loads((outdir / 'verification.json').read_text(encoding='utf-8'))
    for key in ('critical_errors', 'gaps'):
        findings = [f for e in statements+references for f in e['record'].get(key, [])]
        assert findings == payload['verification_report'][key]
    assert server.validate_verification_output(payload)['valid']
    assert payload == json.loads((outdir / 'report_payload.json').read_text(encoding='utf-8'))
    prompt = outdir / 'prompt.md'
    binding = {'input': str(prompt.relative_to(ROOT)).replace('\\','/'),
               'bytes': prompt.stat().st_size,
               'sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(),
               'scope': 'Binds the complete locally supplied prompt only; no claim of upstream file or commit verification.'}
    (outdir / 'INPUT_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
    files = sorted([p for p in outdir.rglob('*') if p.is_file() and p.name not in ('CHECKSUMS.sha256','log.md')]
                   +[p for p in (ROOT / 'memory' / RUN).rglob('*') if p.is_file()])
    lines = [hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(ROOT)).replace('\\','/') for p in files]
    (outdir / 'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    for line in lines:
        digest, relpath = line.split('  ',1)
        assert hashlib.sha256((ROOT / relpath).read_bytes()).hexdigest() == digest
    result = {'status':'verified', 'statement_records':len(statements), 'reference_records':len(references),
              'critical_errors':0, 'gaps':0, 'checksum_entries':len(lines),
              'output_path':str(outdir / 'verification.json')}
else:
    raise ValueError('unknown action')
print(json.dumps(result, ensure_ascii=False, indent=2))

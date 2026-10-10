"""Read-only fact/DAG and verifier-binding checks; not a mathematical review."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path('/home/ddd/src/Pharos')
OPS = ROOT / 'runtime/ops/20261010T153933Z'
S = json.loads((OPS / 'stage.json').read_text())
P = Path(S['project_dir'])
sys.path.insert(0, str(ROOT))
from pharos.core.factgraph import parse_frontmatter, section_of
from pharos.core.schema import compute_fact_id

def norm(text):
    return re.sub(r'\s+', ' ', text).strip()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def objects(value):
    if isinstance(value, dict):
        yield value
        for item in value.values():
            yield from objects(item)
    elif isinstance(value, list):
        for item in value:
            yield from objects(item)

responses = {}
for root in [P / 'results', P / 'delivery']:
    if not root.exists():
        continue
    for f in root.rglob('*.json'):
        if f.is_symlink():
            continue
        try:
            value = json.loads(f.read_text())
        except (UnicodeDecodeError, json.JSONDecodeError):
            continue
        for obj in objects(value):
            if obj.get('accepted') is True and obj.get('fact_id') and 'verify_log' in obj:
                responses.setdefault(obj['fact_id'], []).append((f, obj))

facts = {}
readbacks = OPS / 'fact-readbacks'
readbacks.mkdir(exist_ok=True)
for file in sorted((P / 'fact_graph/facts').glob('*.md')):
    raw = file.read_text()
    meta = parse_frontmatter(raw)
    statement, proof = section_of(raw, 'statement'), section_of(raw, 'proof')
    payload = {'project': S['project'], 'fact_id': file.stem, 'with_proof': True}
    cmd = [str(ROOT / 'runtime/venv/bin/pharos'), 'mcp-call', 'fact_get', '--json', json.dumps(payload)]
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=30, check=True)
    envelope = json.loads(result.stdout)
    returned = envelope.get('structuredContent', {}).get('result', envelope)
    (readbacks / (file.stem + '.json')).write_text(result.stdout)
    calculated = compute_fact_id(problem_id=S['project'], predecessors=meta['predecessors'],
                                 glossary_introduces=meta['glossary_introduces'],
                                 statement=statement, proof=proof)
    bindings = []
    for response_file, response in responses.get(file.stem, []):
        log = Path(response['verify_log']) if response.get('verify_log') else None
        if log is not None:
            log = (log if log.is_absolute() else P / log).resolve()
        binding = {'response_file': str(response_file.relative_to(P)),
                   'response_file_sha256': sha(response_file.read_bytes()),
                   'accepted': response['accepted'], 'fact_id': response['fact_id'],
                   'no_write_error': not response.get('write_error'),
                   'verify_log': response.get('verify_log')}
        if log and log.is_file() and log.is_relative_to(P / 'verifier/runs'):
            text = norm(log.read_text(errors='replace'))
            binding.update({'log_exists': True, 'log_sha256': sha(log.read_bytes()),
                            'statement_in_trace': norm(statement) in text,
                            'proof_in_trace': norm(proof) in text})
            traces = []
            for t in log.parent.glob('*.json'):
                try:
                    data = json.loads(t.read_text())
                except (UnicodeDecodeError, json.JSONDecodeError):
                    continue
                if isinstance(data, dict) and 'verdict' in data:
                    traces.append({'path': str(t.relative_to(P)), 'sha256': sha(t.read_bytes()),
                                   'verdict': data['verdict']})
            binding['verdict_traces'] = traces
            binding['correct_trace_exists'] = any(t['verdict'] == 'correct' for t in traces)
        else:
            binding['log_exists'] = False
        bindings.append(binding)
    facts[file.stem] = {
        'fact_id': file.stem, 'fact_file_sha256': sha(file.read_bytes()),
        'content_id_matches': calculated == file.stem,
        'fact_get_exact_statement': returned.get('statement') == statement,
        'fact_get_exact_proof': returned.get('proof') == proof,
        'fact_get_exact_predecessors': returned.get('predecessors') == meta['predecessors'],
        'predecessors': meta['predecessors'], 'external_refs': meta['external_refs'],
        'submission_bindings': bindings,
    }

missing = [{'fact': fid, 'missing_predecessor': pred} for fid, f in facts.items()
           for pred in f['predecessors'] if pred not in facts]
cycles = []
def visit(fid, stack, done):
    if fid in stack:
        cycles.append(stack + [fid]); return
    if fid in done or fid not in facts:
        return
    for pred in facts[fid]['predecessors']:
        visit(pred, stack + [fid], done)
    done.add(fid)
done = set()
for fid in facts:
    visit(fid, [], done)

checks = ['content_id_matches', 'fact_get_exact_statement', 'fact_get_exact_proof', 'fact_get_exact_predecessors']
binding_checks = ['accepted', 'no_write_error', 'log_exists', 'statement_in_trace', 'proof_in_trace', 'correct_trace_exists']
for fact in facts.values():
    fact['mechanical_checks_pass'] = (
        all(fact[k] for k in checks)
        and any(all(b.get(k) is True for k in binding_checks) for b in fact['submission_bindings']))
all_pass = bool(facts) and not missing and not cycles and all(f['mechanical_checks_pass'] for f in facts.values())

result = {'at': dt.datetime.now(dt.timezone.utc).isoformat(), 'project': S['project'],
          'scope': 'Mechanical content, actual fact_get, existence and trace binding only; mathematical applicability requires independent reviews.',
          'fact_count': len(facts), 'all_mechanical_checks_pass': all_pass, 'facts': list(facts.values()),
          'missing_predecessors': missing, 'cycles': cycles,
          'no_goal_theorem_inferred_from_fact_count': True}
(OPS / 'fact-mechanical-audit.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'fact_count': len(facts), 'missing_predecessors': missing, 'cycles': cycles,
                  'all_mechanical_checks_pass': all_pass, 'audit_path': str(OPS / 'fact-mechanical-audit.json')}))
if not all_pass:
    raise SystemExit('Mechanical fact checks did not all pass; inspect saved audit.')

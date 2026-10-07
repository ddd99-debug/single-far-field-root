from pathlib import Path
import datetime, hashlib, json, subprocess

workspace = Path.cwd().resolve()
extended = lambda p: Path('\\\\?\\' + str(p.resolve()))
restored = extended(workspace / 'm101_restored')
owned = extended(workspace / 'm101_compute')
owned.mkdir(exist_ok=False)
lane = Path('generation/results/relay001/continuation_016_endpoint_residual')
logs = Path('generation/logs/relay001/continuation_016_endpoint_residual')
(owned / lane).mkdir(parents=True)
(owned / logs).mkdir(parents=True)
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipts = []
interpreter = 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe'
for name, args in [('certify_blocks.py', ['02']), ('exact_checks.py', [])]:
    raw = (restored / lane / name).read_bytes()
    target = owned / lane / name
    target.write_bytes(raw)
    assert target.read_bytes() == raw
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    result = subprocess.run([interpreter, '-Xutf8', '-B', str(target), *args], capture_output=True, cwd=str(owned))
    ended = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for suffix, value in [('stdout', result.stdout), ('stderr', result.stderr)]:
        (owned / logs / (name + '.' + suffix)).write_bytes(value)
    receipts.append({'source': name, 'sha256': sha(raw), 'argv': [interpreter, '-Xutf8', '-B', str(target), *args], 'start_utc': started, 'end_utc': ended, 'exit_code': result.returncode, 'stdout_bytes': len(result.stdout), 'stdout_sha256': sha(result.stdout), 'stderr_bytes': len(result.stderr), 'stderr_sha256': sha(result.stderr)})
    print(json.dumps(receipts[-1]), flush=True)
    assert result.returncode == 0, result.stderr.decode('utf-8', errors='replace')

bundle = json.loads((workspace / 'results/20260910T191437Z_b0a8c46c42a6/packet/SOURCE_BYTES.json').read_text())
by_id = {item['id']: item for item in bundle['files']}
comparisons = []
for id, fresh in [('L_block_02_certificate_json', owned / logs / 'block_02_certificate.json'), ('L_exact_checks_stdout_json', owned / logs / 'exact_checks.py.stdout')]:
    original = (restored / by_id[id]['restore_path']).read_bytes()
    new = fresh.read_bytes()
    old_value, new_value = json.loads(original), json.loads(new)
    differences = []
    def compare(a, b, path=''):
        if type(a) is not type(b): differences.append({'path': path, 'old': a, 'new': b}); return
        if isinstance(a, dict):
            assert a.keys() == b.keys()
            for key in a: compare(a[key], b[key], path + '/' + key)
        elif isinstance(a, list):
            assert len(a) == len(b)
            for i, (x, y) in enumerate(zip(a, b)): compare(x, y, path + '/' + str(i))
        elif a != b: differences.append({'path': path, 'old': a, 'new': b})
    compare(old_value, new_value)
    comparisons.append({'id': id, 'all_bytes_equal': original == new, 'original_bytes': len(original), 'new_bytes': len(new), 'original_sha256': sha(original), 'new_sha256': sha(new), 'complete_value_differences': differences})
report = {'executions': receipts, 'full_report_comparisons': comparisons}
(owned / 'REPRODUCTION.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(comparisons, indent=2))

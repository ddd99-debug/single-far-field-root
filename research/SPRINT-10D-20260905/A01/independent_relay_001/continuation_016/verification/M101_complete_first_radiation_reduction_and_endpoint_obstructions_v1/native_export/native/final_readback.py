from pathlib import Path
import hashlib, json

workspace = Path.cwd().resolve()
extended = lambda p: Path('\\\\?\\' + str(p.resolve()))
run = extended(workspace / 'results/20260910T191437Z_b0a8c46c42a6')
restored = extended(workspace / 'm101_restored')
owned = extended(workspace / 'm101_compute')
bundle = json.loads((run / 'packet/SOURCE_BYTES.json').read_bytes())
by_id = {v['id']: v for v in bundle['files']}
sha = lambda raw: hashlib.sha256(raw).hexdigest()
def raw(id): return (restored / by_id[id]['restore_path']).read_bytes()
checks = []
for item in bundle['files']:
    value = raw(item['id'])
    assert len(value) == item['bytes'] and sha(value) == item['sha256']
checks.append({'check': 'all84_originals_unchanged_at_final_readback', 'passed': True})
original = raw('R_archive_certify_blocks_original_py')
adapted = raw('R_certify_blocks_py')
old = b'continuation_016_mellin_borel'
new = b'continuation_016_endpoint_residual'
assert original.count(old) == 1
assert original.replace(old, new) == adapted
checks.append({'check': 'certify_code_exactly_one_lane_path_adaptation', 'passed': True, 'original_sha256': sha(original), 'adapted_sha256': sha(adapted)})
logdir = owned / 'generation/logs/relay001/continuation_016_endpoint_residual'
for id, filename in [('L_m02_stdout_txt','certify_blocks.py.stdout'), ('L_m02_stderr_txt','certify_blocks.py.stderr'), ('L_exact_checks_stdout_json','exact_checks.py.stdout'), ('L_exact_checks_stderr_txt','exact_checks.py.stderr')]:
    value = (logdir / filename).read_bytes()
    assert value == raw(id)
    checks.append({'check': 'complete_raw_stream_equal', 'id': id, 'bytes': len(value), 'sha256': sha(value), 'passed': True})
proof = (run / 'packet/PROOF.md').read_text(encoding='utf-8')
assert sha(proof[:bundle['proof_characters']].encode()) == bundle['proof_normalized_utf8_sha256']
checks.append({'check': 'complete_bound_proof_prefix', 'characters': bundle['proof_characters'], 'sha256': bundle['proof_normalized_utf8_sha256'], 'passed': True})
(run / 'FINAL_READBACK.json').write_text(json.dumps(checks, indent=2)+'\n', encoding='utf-8')
print(json.dumps(checks, indent=2))

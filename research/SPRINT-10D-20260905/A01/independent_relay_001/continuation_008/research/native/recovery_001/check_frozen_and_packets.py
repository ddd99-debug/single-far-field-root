from pathlib import Path
import argparse, hashlib, json

root = Path(__file__).resolve().parent
workspace = root.parents[4]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def save(path, value):
    assert not path.exists(), f'Refusing overwrite: {path}'
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')

parser = argparse.ArgumentParser()
parser.add_argument('--mode', choices=['baseline','packets'], required=True)
args = parser.parse_args()

if args.mode == 'baseline':
    reports = []
    for baseline in [root.parent/'FROZEN_BASELINE.json', root/'RECOVERY_FROZEN_BASELINE.json']:
        data = json.loads(baseline.read_text(encoding='utf-8-sig'))
        bad = []
        for rel, expected in data['files'].items():
            p = (workspace/rel).resolve()
            assert p.is_relative_to(workspace), f'Out of workspace: {rel}'
            actual = sha(p) if p.is_file() else None
            if actual != expected:
                bad.append({'path':rel,'expected':expected,'actual':actual})
        reports.append({'baseline':str(baseline.relative_to(workspace)),
                        'baseline_sha256':sha(baseline),
                        'checked_files':len(data['files']), 'mismatches':bad})
    result = {'all_frozen_files_unchanged':all(not r['mismatches'] for r in reports), 'checks':reports}
    save(root/'FROZEN_VERIFICATION.json', result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    assert result['all_frozen_files_unchanged']
else:
    result = {'scope':'Only the two new complete scoped theorem submissions; not the original goal', 'packets':[]}
    for name in ['amplitude_complete_v2','kernel_complete_v1']:
        d = root/name
        q = json.loads((d/'verification_request.json').read_text(encoding='utf-8-sig'))
        raw = json.loads((d/'verification_raw.json').read_text(encoding='utf-8-sig'))
        r = json.loads((d/'verification.json').read_text(encoding='utf-8-sig'))
        assert raw['structuredContent'] == r, 'Structured report changed'
        assert q['proof'] == (d/'blueprint.md').read_text(encoding='utf-8-sig'), 'Proof/request mismatch'
        assert q['statement'] == (d/'statement.md').read_text(encoding='utf-8-sig'), 'Statement/request mismatch'
        assert r['statement'] == q['statement'], 'Returned statement mismatch'
        assert r['endpoint'] == 'http://127.0.0.1:8093/verify'
        assert r['verdict'] == 'correct'
        assert r['verification_report']['critical_errors'] == []
        assert r['verification_report']['gaps'] == []
        verified = d/'blueprint_verified.md'
        assert not verified.exists(), 'Refusing overwrite of verified file'
        verified.write_bytes((d/'blueprint.md').read_bytes())
        p = {'packet':name,'statement_characters':len(q['statement']), 'proof_characters':len(q['proof']),
             'verdict':r['verdict'], 'critical_errors':0, 'gaps':0, 'endpoint':r['endpoint'],
             'request_matches_normalized_file_text':True, 'unchanged_structured_report':True,
             'verified_copy_byte_identical':verified.read_bytes()==(d/'blueprint.md').read_bytes(),
             'sha256':{f:sha(d/f) for f in ['blueprint.md','blueprint_verified.md','statement.md','verification_request.json','verification_raw.json','verification.json']}}
        save(d/'VERIFICATION_AUDIT.json',p)
        result['packets'].append(p)
    result['not_submitted'] = ['amplitude_complete_v1: pre-submission wording correction, retained unchanged',
                               'atomic_phase_statement.md and atomic_phase_proof.md: supplementary derivation, no native acceptance asserted',
                               'cauchy_helper_001 and positive_shell_audit_001: author-side sources; carrying construction fully embedded in kernel_complete_v1']
    save(root/'VERIFICATION_INDEX.json',result)
    print(json.dumps(result, ensure_ascii=False, indent=2))

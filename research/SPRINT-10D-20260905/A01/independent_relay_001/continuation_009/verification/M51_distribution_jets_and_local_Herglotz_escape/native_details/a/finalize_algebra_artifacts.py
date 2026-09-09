"""Finalize this helper's audit artifacts without touching canonical state."""
from pathlib import Path
import hashlib
import json

out = Path(__file__).resolve().parent
report_path = out / 'algebra_audit.json'
report = json.loads(report_path.read_text(encoding='utf-8'))
for check in report['statement_checks']:
    if check['location'] == 'M47 proof.md §4, (4.4)':
        check['status'] = 'checked_dependency_resolved'
        check['steps'].append('The root independently checked the full normalized J/U series and all three U remainder contributions against the supplied proof and DLMF 10.53; the required fixed-radius limits and eventual bounds are confirmed. This resolves the audit interface.')
    if check['status'] == 'checked_conditional_on_normalized_limits':
        check['status'] = 'checked'
report['statement_checks'].append({
    'location': 'Exact computational artifact comparison',
    'status': 'checked',
    'steps': [
        'The independently replayed certificate JSON equals the complete supplied original and supplied replay as full JSON objects.',
        'All 128 inverse row strings and all four rational root endpoints match exactly.',
        'The transcribed executable source equals the supplied source after trailing-newline normalization.',
        'An initial manually transcribed representative row omitted digits; the verifier-only transcription error was corrected against the user text. The initial input/comparison/log remain preserved as transcription_v1. No source or certificate defect was found.'
    ],
    'critical_errors': [],
    'gaps': []
})
report['replay']['full_comparison'] = 'full_replay_comparison.json'
report['replay']['full_comparison_status'] = 'MATCH'
report['first_open_review_arrow'] = 'checked algebra and normalized Bessel bounds -> root synthesis with the physical and distribution/local-field audits'
report_path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')

result_path = out / 'RESULT.md'
result = result_path.read_text(encoding='utf-8')
result = result.replace('The root retains responsibility for the final five-item verdict, the normalized J/U limits, the distribution/local-field arguments, reference matching, and physical uniform estimates.', 'The root independently confirmed the normalized J/U series and all three U remainder contributions, resolving that dependency. The root retains responsibility for the final five-item verdict, the distribution/local-field arguments, reference matching, and physical uniform estimates.')
result = result.replace('The normalized J_l(R),U_l(R) limits are explicitly delegated to the root\'s independent audit of ACTUAL_BESSEL_SYMBOLS_v3.md §3.', 'The normalized J_l(R),U_l(R) limits were independently checked by the root from the full ACTUAL_BESSEL_SYMBOLS_v3.md §3 proof; all three U remainder contributions and the fixed-radius eventual bounds are confirmed.')
result = result.replace('**checked carrying algebra and finite/infinite inverse → independent confirmation of the normalized Bessel limits and physical uniform solution estimates by the root and physical reviewer**', '**checked carrying algebra and normalized Bessel bounds → root synthesis with the physical and distribution/local-field audits**')
result += '\n## Full replay comparison\n\nThe complete replay JSON equals both the user-supplied original certificate and supplied replay JSON. All 128 inverse row strings and all four rational endpoints match exactly. The executable source equals the supplied source after trailing-newline normalization. See `full_replay_comparison.json` and its source/log. An initial verifier hand-transcription of one representative row omitted digits; its input, comparison and log are preserved as `transcription_v1`, and the corrected representative comparison also matches. This was not a proof or certificate error.\n'
result_path.write_text(result, encoding='utf-8')

state_path = out / 'STATE_DELTA.json'
state = json.loads(state_path.read_text(encoding='utf-8'))
state['first_open_arrow'] = report['first_open_review_arrow']
state['artifacts'] = sorted(p.name for p in out.iterdir() if p.is_file() and p.name != 'CHECKSUMS.sha256') + ['CHECKSUMS.sha256']
state['normalized_bessel_dependency'] = 'Resolved by root independent mathematical review.'
state['certificate_full_comparison'] = 'MATCH'
state_path.write_text(json.dumps(state, indent=2) + '\n', encoding='utf-8')

hashes = []
for path in sorted(out.iterdir(), key=lambda p: p.name):
    if path.is_file() and path.name != 'CHECKSUMS.sha256':
        hashes.append(hashlib.sha256(path.read_bytes()).hexdigest() + '  ' + path.name)
(out / 'CHECKSUMS.sha256').write_text('\n'.join(hashes) + '\n', encoding='utf-8')
print(json.dumps({'statement_records': len(report['statement_checks']), 'critical_errors': len(report['critical_errors']), 'gaps': len(report['gaps']), 'certificate_replay': report['replay']['status'], 'full_comparison': report['replay']['full_comparison_status'], 'checksum_files': len(hashes)}, indent=2))

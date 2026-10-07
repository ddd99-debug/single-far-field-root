"""Read the new finite scan; compare supplied summaries and normalized engine."""
from pathlib import Path
import sys,json,hashlib,difflib
from flint import arb,ctx
out=Path(__file__).resolve().parent
scan=out/'audit/scan_1024'
data=json.loads((scan/'RESCALED_DEFECT_SCAN.json').read_text())
summ=json.loads((scan/'SCAN_ANALYSIS.json').read_text())
submitted=json.loads((scan/'SUBMITTED_SCAN_ANALYSIS.json').read_text())
oldhash=submitted.pop('source_sha256'); newhash=summ.pop('source_sha256')
assert submitted==summ
assert data['N']==1024 and data['precision_bits']==12288 and data['last_mode']==700
assert [r['l'] for r in data['rows']]==list(range(2,701))
assert [r['l'] for r in data['ratios']]==list(range(100,699))
ctx.prec=512
assert all(r['defect_excludes_zero'] and not arb(r['defect']).contains(0) for r in data['rows'])
assert all(r['available'] and abs(arb(r['Q_signed_factorial_ratio']))>1 for r in data['ratios'])
negative=[r for r in data['ratios'] if arb(r['Q_signed_factorial_ratio'])<0]
assert [r['l'] for r in negative]==[560]
assert all(50<arb(r['Q_signed_factorial_ratio'])<100 for r in data['ratios'] if r['l']%2)
assert all(arb('2e-16')<(-1)**((r['l']+1)//2)*arb(r['regular_coefficient_v'])/arb(r['l'])**15<arb('4e-16') for r in data['rows'] if 101<=r['l']<=699 and r['l']%2)
original=(scan/'SUBMITTED_DERIVED_FINITE_ENGINE.py').read_text()
fresh=(scan/'DERIVED_FINITE_ENGINE.py').read_text()
diff=''.join(difflib.unified_diff(original.splitlines(keepends=True),fresh.splitlines(keepends=True),fromfile='submitted_engine',tofile='fresh_private_engine'))
(out/'SCAN_ENGINE_DIFF.diff').write_text(diff)
def normalize(source): return '\n'.join(s for s in source.splitlines() if not s.startswith('base=Path(')).rstrip()
assert normalize(original)==normalize(fresh)
report={'independent_reproduction':True,'finite_modes':[2,700],'N':1024,'precision_bits':12288,
 'all_699_new_rows_inspected':True,'all_599_new_ratios_inspected':True,'all_supplied_analysis_math_fields_exactly_identical':True,
 'negative_Q_560':negative[0],'all_odd_saved_Q_strictly_between_50_and_100':True,
 'all_saved_abs_Q_gt_1':True,'odd_101_699_signed_v_over_l15_between_2e_16_and_4e_16':True,
 'derived_engine_diff':'Only private base path and one final blank line; full diff preserved',
 'historical_scan_hash_as_supplied':oldhash,'fresh_scan_hash':newhash,
 'elapsed_seconds':data['elapsed_seconds'],
 'scope':'Fresh reconstruction of supplied source window only. Historical full scan object was absent and was not read. Every supplied analysis interval/boolean reproduces exactly. No conclusion about degrees above700.',
 'prior_checker_failure':'replay_scan.py completed solver, analyzer, all summary and row assertions, then rejected one final blank-line difference in engine comparison. This metadata-comparison failure is preserved, and only this comparison was repaired. The solver was not rerun.'}
(out/'SCAN_COMPARISON.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2),flush=True)

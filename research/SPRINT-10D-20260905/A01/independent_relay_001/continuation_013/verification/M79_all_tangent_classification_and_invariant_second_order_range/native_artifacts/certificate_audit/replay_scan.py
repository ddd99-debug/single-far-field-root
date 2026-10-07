"""Replay precisely the submitted finite window; no scan extension or old scan access."""
from pathlib import Path
import sys,subprocess,shutil,json,hashlib
from flint import arb,ctx
out=Path(__file__).resolve().parent
scan=out/'audit/scan_1024'; scan.mkdir(parents=True,exist_ok=False)
lines=(out.parent/'prompt.md').read_text(encoding='utf-8').splitlines()
for name,start,end in [('scan_rescaled_defect.py',7178,7315),('analyze_scan.py',7440,7480),('SUBMITTED_SCAN_ANALYSIS.json',6954,7132),('SUBMITTED_DERIVED_FINITE_ENGINE.py',7322,7433)]:
    target=scan/name
    target.write_text('\n'.join(lines[start-1:end])+'\n',encoding='utf-8')
    if target.suffix=='.py': compile(target.read_text(),str(target),'exec')
    if target.suffix=='.json': json.loads(target.read_text())
snap=scan/'snapshot/c006'; snap.mkdir(parents=True)
shutil.copyfile(out/'audit/second_order/probe_second_order.py',scan/'snapshot/probe_second_order.py')
shutil.copyfile(out/'data/relay001/continuation_013_central_range.refs/c006/complex_dipole_certificate.json',snap/'complex_dipole_certificate.json')
runs=[]
for name in ['scan_rescaled_defect.py','analyze_scan.py']:
    command=[sys.executable,'-B',str(scan/name)]
    cp=subprocess.run(command,cwd=scan,capture_output=True)
    (out/'logs'/('scan_'+Path(name).stem+'.stdout.txt')).write_bytes(cp.stdout)
    (out/'logs'/('scan_'+Path(name).stem+'.stderr.txt')).write_bytes(cp.stderr)
    runs.append({'command':command,'exit_code':cp.returncode})
    (out/'SCAN_REPLAY_RUNS.json').write_text(json.dumps(runs,indent=2)+'\n')
    assert cp.returncode==0,cp.stderr.decode(errors='replace')
    print(name,cp.returncode,flush=True)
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
engine=(scan/'DERIVED_FINITE_ENGINE.py').read_text().splitlines()
orig=(scan/'SUBMITTED_DERIVED_FINITE_ENGINE.py').read_text().splitlines()
assert [s for s in engine if not s.startswith('base=Path(')]==[s for s in orig if not s.startswith('base=Path(')]
report={'independent_reproduction':True,'finite_modes':[2,700],'N':1024,'precision_bits':12288,
 'all_699_new_rows_inspected':True,'all_599_new_ratios_inspected':True,'all_supplied_analysis_math_fields_exactly_identical':True,
 'negative_Q_560':negative[0],'all_odd_saved_Q_strictly_between_50_and_100':True,
 'all_saved_abs_Q_gt_1':True,'odd_101_699_signed_v_over_l15_between_2e_16_and_4e_16':True,
 'derived_engine_diff_only_private_base_path':True,'historical_scan_hash_as_supplied':oldhash,'fresh_scan_hash':newhash,
 'scope':'Fresh reconstruction of supplied source window only. The historical full scan object was absent and was not read; comparing its hash would be meaningless because source path and elapsed time differ. Every supplied analysis interval/boolean reproduces exactly. No conclusion about degrees above700.'}
(out/'SCAN_COMPARISON.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2),flush=True)

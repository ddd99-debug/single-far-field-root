"""Read and summarize the one retained scan; does not rerun its solver."""
from pathlib import Path
from hashlib import sha256
import json, sys
from flint import arb, ctx
sys.stdout.reconfigure(encoding="utf-8")
ctx.prec=256
root=Path(__file__).resolve().parent
source=root/'RESCALED_DEFECT_SCAN.json'
data=json.loads(source.read_text(encoding='utf-8'))
rows={r['l']:r for r in data['rows']}
ratios=data['ratios']
def br(x): return x.str(18)
summary={
 'source_sha256':sha256(source.read_bytes()).hexdigest(),
 'scope':'Postprocessing the retained interval enclosures, finite window only.',
 'all_modes_2_through_700_defect_excludes_zero':all(r['defect_excludes_zero'] for r in data['rows']),
 'all_ratios_available':all(r['available'] for r in ratios),
 'negative_Q_rows':[r for r in ratios if r['available'] and arb(r['Q_signed_factorial_ratio'])<0],
 'Q_not_above_one_rows':[r for r in ratios if not r.get('Q_gt_1',False)],
 'z_growth_not_above_one_rows':[r for r in ratios if not r.get('z_two_step_growth_gt_1',False)],
}
for parity,name in [(0,'even'),(1,'odd')]:
 rr=[r for r in ratios if r['l']%2==parity]
 qs=[abs(arb(r['Q_signed_factorial_ratio'])) for r in rr if r['available']]
 summary[name+'_absolute_Q_all_gt_1']=all(q>1 for q in qs)
 summary[name+'_absolute_Q_all_gt_10']=all(q>10 for q in qs)
 summary[name+'_absolute_Q_all_gt_30']=all(q>30 for q in qs)
 summary[name+'_absolute_Q_all_gt_50']=all(q>50 for q in qs)
 summary[name+'_absolute_Q_all_lt_100']=all(q<100 for q in qs)
summary['normalized_regular_odd_candidates']=[]
for l in [101,151,201,251,301,351,401,451,501,551,601,651,699]:
 v=arb(rows[l]['regular_coefficient_v'])
 normalized=(-1)**((l+1)//2)*v/arb(l)**15
 summary['normalized_regular_odd_candidates'].append({'l':l,'signed_v_over_l15':br(normalized)})
oddnorm=[(-1)**((l+1)//2)*arb(r['regular_coefficient_v'])/arb(l)**15 for l,r in rows.items() if 101<=l<=699 and l%2]
summary['odd_101_699_normalization_finite_enclosure_2e_16_to_4e_16']=all(arb('2e-16')<v and v<arb('4e-16') for v in oddnorm)
summary['near_even_sign_change']=[r for r in ratios if r['l']%2==0 and r['available'] and not (arb(r['Q_signed_factorial_ratio'])>50 and arb(r['Q_signed_factorial_ratio'])<80)]
(root/'SCAN_ANALYSIS.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))


"""Summarize retained observations only; no numerical or certificate replay."""
from pathlib import Path
import json
from decimal import Decimal as D
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
out={'scope':'NONCERTIFYING actual finite computations; step tolerance is not whole-wall equality','runs':[]}
for name in ['n48_tiny','n64_full','n80_sensitivity','n64_source_repair','n64_residual_repair']:
    f=p/(name+'.json')
    if not f.exists():continue
    r=json.loads(f.read_text());z={'name':name,'N':r['N'],'M':r['M'],'precision':r['precision'],'events':len(r['events']),'criterion':'step_and_weighted_residual' if name=='n64_residual_repair' else 'step_only','step_tolerance_points':[]}
    for e in r['events']:
        if 'independent' in e:
            k=e['independent'];z['step_tolerance_points'].append({key:val for key,val in {'t':e['t'],'u':k['u'],'theta':k['theta'],'max_h':k['max_h'],'independent_inner_max':k['independent_inner_max'],'outer_transverse_sample_max':k['outer_raw_max'],'unforced_mean':k['projected_row0'],'weighted_projected_max':k['weighted_residual_max']}.items()})
    last=r['events'][-1]
    z['last']={key:last.get(key) for key in ['t','iteration','error','stop_reason','weighted_residual_max','outer_raw_max','max_h']}
    out['runs'].append(z)
(p/'NUMERICAL_SUMMARY.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))

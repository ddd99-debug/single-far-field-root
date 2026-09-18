from pathlib import Path
import json,datetime
p=Path(__file__).resolve().parent
rows=[]
for name in ['joint_a','tangent_b','tangent_c']:
    d=json.loads((p/(name+'.json')).read_text());r=d['report'];rows.append({'name':name,'iterations':len(d['history']),'status':d['status'],'config':d['config'],'independent_inner_max':r['inner_max'],'independent_common_max':r['common_max'],'independent_target_max':r['target_max'],'independent_target_rms':r['target_rms'],'mass_quadrature':r['mass'],'volume_quadrature':r['volume'],'elapsed':d['elapsed'],'last_reported_gradient_inf':d['history'][-1]['gradient_inf']})
ind=json.loads((p/'tangent_c_independent.json').read_text())
release=json.loads((p/'RELEASE.json').read_text())
trials=[v for v in release['trials'] if 'meta' in v]
unique={tuple(v['x']) for v in trials}
data={'runs':rows,'independent_refits':[v['brief'] for v in ind['records']],'release_evaluations':len(trials),'release_distinct_parameters':len(unique),'release_best_target_max':min(v['meta']['target_max'] for v in trials),'release_gradient_inf':release['gradient_inf'],'status':'FINITE_FLOATING_DIAGNOSTICS_ONLY','physical_solution_certified':False,'new_verifier_requests':0}
(p/'NUMERICAL_SUMMARY.json').write_text(json.dumps(data,indent=2))
text='# Executed phase053 numerical tests\n\nAll values are finite floating diagnostics, not exact PDE, trace or geometry certificates.\n\n|Run|Iterations|Inner sample max|Common sample max|Target sample max|Mass quadrature|\n|---|---:|---:|---:|---:|---:|\n'
for r in rows:text+=f"|{r['name']}|{r['iterations']}|{r['independent_inner_max']:.8g}|{r['independent_common_max']:.8g}|{r['independent_target_max']:.8g}|{r['mass_quadrature']:.8g}|\n"
text+='\nIndependent fixed-geometry refits at the final tangent_c parameters:\n\n|Inner/common rings; azimuthal points|Inner sample max|Common sample max|Target sample max|Perpendicular radial-correction RMS|\n|---|---:|---:|---:|---:|\n'
for r in data['independent_refits']:
    c=r['config'];text+=f"|{c['ni']}/{c['nc']}; {c['nphi']}|{r['inner_max']:.9g}|{r['common_max']:.9g}|{r['target_max']:.9g}|{r['perpendicular_angular_sample_rms']:.9g}|\n"
text+=f"\nThe final release test contains {len(trials)} evaluation rows at {len(unique)} distinct parameter vectors; the two lambda1 caps coincide because the full step is already below both caps. The best sampled target maximum is {data['release_best_target_max']:.9g}. These tests show further finite descent directions, not a controlled near-root or stationarity. No failure of the entire family is claimed.\n"
text+='\nThe final refined pointwise real radial correction has maximum magnitude about27.35 and a minimum proposed inner gap about-23.72; it is not an admissible wall. Its perpendicular complex component remains about0.332 in the stated angular sample RMS. Target-only shifted-azimuth comparisons are at floating roundoff for the tested shifts. Neither is a whole-boundary norm or an angular-tail certificate.\n'
text+='\nThe old enclosing-sphere sufficient bound in the independent report is negative; the actual axial-repair search uses its separately recorded positive axial bound. This is not contact. Coarse mass/volume constraints and refined quadratures are deliberately distinguished. The numerical source representation, whole physical scattering solution and all-mode real-wall inverse remain different objects.\n'
(p/'NUMERICAL_SUMMARY.md').write_text(text,encoding='utf-8');print(json.dumps(data,indent=2))

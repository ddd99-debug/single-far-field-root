"""Compare finite actual-recurrence truncations; agreement is not a certificate."""
import json
from pathlib import Path

base=Path('logs/relay001/continuation_010_second_pass')
paths=['highest_probe_mp_n18_l160_v5.json','highest_probe_mp_n24_l256_v5.json','highest_probe_mp_n24_l384_v5.json']
runs=[json.loads((base/p).read_text(encoding='utf8')) for p in paths]
rows=[]
for i,r in enumerate(runs[-1]['records']):
    ref=complex(*r['alpha_min_degree'])
    row={'n':r['n'],'normalized_alpha_root':r['root_alpha_min_degree'],'normalized_incident_root':r['root_incident_min_degree'],'outgoing_to_alpha':abs(complex(*r['outgoing_min_degree']))/abs(ref),'largest_retained_degree_boundary_ratio':r['tail_boundary_ratio']}
    for run in runs[:-1]:
        if i<len(run['records']):
            value=complex(*run['records'][i]['alpha_min_degree'])
            row['relative_difference_L'+str(run['L'])]=abs(value-ref)/max(1.,abs(ref))
    rows.append(row)
result={'status':'FINITE_EXPLORATORY_AGREEMENT_NOT_CERTIFIED','input_files':paths,'limitations':['JSON values are rounded to binary64 for readable reporting.','No rigorous infinite seed, quadrature, spectral or n-tail remainder is provided.','Tiny boundary coefficient ratio does not bound a complete spectral tail.','Finite nth-root observations cannot establish an all-order limsup.'],'comparison':rows}
dest=Path('results/relay001/continuation_010_second_pass/highest_probe_comparison.json')
with dest.open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))

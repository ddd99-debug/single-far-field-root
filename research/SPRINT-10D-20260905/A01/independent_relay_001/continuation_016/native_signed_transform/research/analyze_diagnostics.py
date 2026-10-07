"""Compare cutoffs and inspect actual finite full-transform Borel coefficients."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from decimal import Decimal as D, getcontext
from math import factorial
import json,hashlib
import quadratic_base as q
HERE=Path(__file__).resolve().parent
LOG=HERE.parents[2]/'logs/relay001/continuation_016_signed_transform'
inputs=[LOG/name for name in sys.argv[1:]]
reports=[json.loads(p.read_text(encoding='utf-8')) for p in inputs]
getcontext().prec=max(r['precision'] for r in reports)
rows=[];borels=[]
for i,r in enumerate(reports):
    if i:
        for old,new in zip(reports[i-1]['rows'],r['rows']):
            x,y=D(old['full_mismatch']),D(new['full_mismatch'])
            rows.append({'N_old':reports[i-1]['N'],'N_new':r['N'],'w':new['w'],
                         'relative_cutoff_change':str(abs(x-y)/max(abs(y),D('1e-9999')))})
    g=[D(x) for x in r['raw']['rotated_mismatch']]
    ps=q.poly_basis(len(g))
    for n in (20,40,60,80,100,128,160,200,240,280,320,400):
        if n+30>=r['N']:continue
        coeff=sum((g[l]*q.fd(abs(ps[l][n+1]))*D(n+1) for l in range(n+1,len(g),2)),D(0))
        val=coeff*D(factorial(n))
        borels.append({'N':r['N'],'Taylor_degree':n,'normalized_Borel_coefficient':format(val,'.90E'),
                       'abs_nth_root':str((abs(val).ln()/n).exp()) if val else None})
out={'kind':'ROUNDED_CUTOFF_AND_BOREL_DIAGNOSTICS','input_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
     'cutoff_comparisons':rows,'borel_rows':borels,
     'scope':'All are finite rounded actual-source diagnostics, not infinite asymptotics or enclosures.',
     'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
dest=LOG/('analysis_'+'_'.join(str(r['N']) for r in reports)+'.json')
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))

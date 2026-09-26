"""Exact rational Bessel-series sign checks; no simulation/model/API/package call.
Analytic dependency: integer Bessel integral gives |J_n'|,|J_n''|<=1.
The alternating-tail bound is used only after terms decrease.
This certifies signs for the proposed diagnostic, not a physical unit-plane pair.
"""
from fractions import Fraction as F
from pathlib import Path
import json,datetime

def bounds(n,x,N=64):
    t=(x/2)**n
    for j in range(2,n+1):t/=j
    total=t
    for m in range(1,N+1):
        t*=-x*x/F(4*m*(m+n));total+=t
    nxt=t*(-x*x/F(4*(N+1)*(N+1+n)))
    assert x*x<F(4*(N+1)*(N+1+n))
    return min(total,total+nxt),max(total,total+nxt)

def decimal_interval(pair):return [float(pair[0]),float(pair[1])]
point_results={}
for text in ['3.83','3.84','7.01','7.02','5.7525','10.5225']:
    b=bounds(1,F(text));point_results[text]=decimal_interval(b)
assert bounds(1,F('3.83'))[0]>0 and bounds(1,F('3.84'))[1]<0
assert bounds(1,F('7.01'))[1]<0 and bounds(1,F('7.02'))[0]>0
derivatives={}
for lo,hi,sign in [('3.83','3.84',-1),('7.01','7.02',1)]:
    mid=(F(lo)+F(hi))/2;rad=(F(hi)-F(lo))/2
    j0,j2=bounds(0,mid),bounds(2,mid)
    db=((j0[0]-j2[1])/2-rad,(j0[1]-j2[0])/2+rad)
    assert db[1]<0 if sign<0 else db[0]>0
    derivatives[lo+','+hi]=decimal_interval(db)

cover=[]
def negative_cover(lo,hi,depth=0):
    mid=(lo+hi)/2;rad=(hi-lo)/2;b=bounds(1,mid)
    if b[1]+rad<0:
        cover.append({'lo':str(lo),'hi':str(hi),'center_upper_plus_radius':str(b[1]+rad)})
        return
    assert depth<20,'No certificate at requested refinement'
    negative_cover(lo,mid,depth+1);negative_cover(mid,hi,depth+1)
negative_cover(F('3.84'),F('7.01'))
corners={}
for lo,hi in [('5.745','5.760'),('10.515','10.530')]:
    mid=(F(lo)+F(hi))/2;rad=(F(hi)-F(lo))/2;b=bounds(1,mid)
    assert b[1]+rad<0
    corners[lo+','+hi]={'upper_with_lipschitz':float(b[1]+rad),'strict_rational_upper':str(b[1]+rad)}
result={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'status':'EXACT_RATIONAL_SIGNS_CERTIFIED','series_terms':65,
 'points_display_only':point_results,'root_bracket_derivatives_display_only':derivatives,
 'interior_negative_cover':cover,'corner_intervals':corners,
 'scope':'Two unique simple J1 roots in specified brackets, J1 negative between them, perturbation negative at all four toroidal meridian corners. Analytic contour gluing and physical scope still require proof/review.',
 'analytic_dependencies':['integer Bessel integral representation','J1 prime=(J0-J2)/2','alternating series remainder after monotonicity threshold']}
out=Path(__file__).with_suffix('.json')
with out.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps({'status':result['status'],'negative_cover_cells':len(cover),'corner_bounds':{k:v['upper_with_lipschitz'] for k,v in corners.items()},'output':str(out)},indent=2))

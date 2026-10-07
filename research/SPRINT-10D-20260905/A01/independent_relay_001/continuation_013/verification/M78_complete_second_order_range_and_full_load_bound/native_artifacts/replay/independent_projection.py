"""Independent weighted monomial integration check of the finite mode-200 load.

The supplied finite script uses triangular elimination. Here the same finite
field is projected by the defining integral, without its elimination routine.
This is an arithmetic cross-check, separate from the analytic tail proof.
"""
from pathlib import Path
import runpy, sys, json
from flint import acb, acb_poly, arb
out=Path(__file__).resolve().parent
sys.argv=[str(out/'probe_second_order.py'),'--degree','448','--bits','4096',
          '--max-mode','200','--output',str(out/'INDEPENDENT_PROJECTION_FINITE.json')]
n=runpy.run_path(str(out/'probe_second_order.py'),run_name='__main__')
P=n['P']; Y=n['Y']; X=n['X']; ha=n['ha']; ss=acb_poly([1,0,-1]); l=200
def conjugate(p): return acb_poly([v.conjugate() for v in p.coeffs()])
def add_terms(terms):
    result=acb_poly([])
    for term in terms: result+=term
    return result
rows=[]
for ri,(h,hd,jd) in enumerate([(ha,n['hda'],n['jda']),(n['hb'],n['hdb'],n['jdb'])]):
    K=add_terms(h[j]/ha[j]*Y[j]*P[j].derivative().derivative() for j in range(2,449))
    L=add_terms(hd[j]/ha[j]*Y[j]*P[j].derivative().derivative() for j in range(2,449))
    radial=add_terms(((2*j+1)*acb(0,1)**j*jd[j]+X[j]*hd[j]/ha[j])*P[j] for j in range(449))
    complete=K*radial+ss*conjugate(K)*L
    product=ss*complete*P[l].derivative()
    integral=sum((product[j]*(acb(2)/(j+1)) for j in range(0,product.degree()+1,2)),acb(0))
    projected=integral.imag*(arb(2*l+1)/(l*(l+1)*jd[1]))
    elimination=n['loads'][ri][0][l].real
    assert (projected-elimination).contains(0)
    assert projected.rad()<arb(10)**-570
    rows.append({'radius':'a' if ri==0 else 'b',
                 'direct_integral_projection':str(projected),
                 'triangular_projection':str(elimination),
                 'difference_contains_zero':True,
                 'direct_arithmetic_radius_less_than':'10^-570'})
(out/'INDEPENDENT_PROJECTION.json').write_text(json.dumps({'rows':rows,'passed':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'direct_projection_crosscheck':'PASS','radii':['a','b'],'mode':l}))

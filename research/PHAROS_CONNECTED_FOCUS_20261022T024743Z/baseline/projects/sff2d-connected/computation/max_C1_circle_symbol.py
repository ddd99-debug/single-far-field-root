"""Finite diagnostic of the exact-circle desmoothed real phase symbol.
No interval arithmetic and no claim of a continuous winding certificate.
Underlying symbols use all-mode Bessel/Hankel formulas; only evaluation
uses the displayed finite tails. One fixed pair a=2,b=6 is compared under
the historical actual-outer normal and the actual-inner trace normal.
"""
import json
import pathlib
import numpy as np
from scipy.special import hankel1, h1vp, jv, jvp

def diagnostic(order, samples):
    a,b=2.,6.;ell=np.log(b/a)
    n=np.arange(-order,order+1);m=np.abs(n)
    theta=2*np.pi*np.arange(samples)/samples
    plane=1j**m
    qi=-2j*plane/(np.pi*a*hankel1(m,a))
    qo=-2j*plane/(np.pi*b*hankel1(m,b))
    qt=plane*(jvp(m,b)-jv(m,a)*h1vp(m,b)/hankel1(m,a))
    ex=np.exp(1j*np.outer(theta,n))
    inner=ex@qi
    result={}
    for name,q in [('actual_outer',qo),('inner_trace_normal',qt)]:
        shift=ex@(q*np.exp(n*ell))
        star_shift=ex@(np.conj(q[::-1])*np.exp(n*ell))
        symbol=(star_shift*inner-shift*np.conj(inner))/(2j)
        ratios=np.roll(symbol,-1)/symbol
        winding=np.sum(np.angle(ratios))/(2*np.pi)
        result[name]=dict(sampled_winding=float(winding),sampled_min_abs=float(np.min(np.abs(symbol))),
            sampled_max_abs=float(np.max(np.abs(symbol))),
            maximum_adjacent_phase=float(np.max(np.abs(np.angle(ratios)))),
            source_min_abs=float(np.min(np.abs(ex@q))),
            symbol_head=[[float(z.real),float(z.imag)] for z in symbol[::samples//16]])
    return result

out=pathlib.Path(__file__).with_suffix('.json')
data=dict(status='DISCOVERY_ONLY_NO_CERTIFIED_WINDING_OR_TAIL',a=2,b=6,
          tests={f'N{n}_grid{g}':diagnostic(n,g) for n,g in [(48,2048),(72,4096)]})
out.write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({k:{kk:{x:y for x,y in vv.items() if x!='symbol_head'} for kk,vv in v.items()}
                  for k,v in data['tests'].items()},indent=2))

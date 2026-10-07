"""Pole-adapted diagnostics and finite-point ball enclosures, not a root certificate."""
import math, json, time
from fractions import Fraction
from pathlib import Path
from scan import coefficients, value, newton
from flint import arb, acb, ctx

OUT=Path(__file__).resolve().parent

def enclosure(a_text,t_text=None,mu_text=None):
    # a,t are exactly specified decimal rationals; mu=cos(t/a).
    N=math.ceil(2*float(Fraction(a_text))+80)
    ctx.prec=4*N+256
    a=arb(a_text)
    mu=arb(mu_text) if mu_text is not None else (arb(t_text)/a).cos()
    s0=acb(1); s1=1/a-acb(0,1)
    p0=arb(1); p1=mu
    g=acb(1)+3*acb(0,1)*p1/s1
    b=3*a
    for n in range(1,N):
        s0,s1=s1,(2*n+1)*s1/a-s0
        p0,p1=p1,((2*n+1)*mu*p1-n*p0)/(n+1)
        g+=(2*n+3)*(acb(0,1)**(n+1))*p1/s1
        b=b*a*(2*n+3)/((2*n+1)**2)
    # b is the positive leading-modulus bound for degree N.
    bnext=b*a*(2*N+3)/((2*N+1)**2)
    ratio=a*(2*N+5)/((2*N+3)**2)
    assert ratio < 1 and ratio > 0
    tail=bnext/(1-ratio)
    # Add an outward ball for the unknown complex tail, each component <= tail.
    gfull=g+acb(arb(0,tail),arb(0,tail))
    assert gfull.is_finite() and tail.is_finite() and tail > 0
    return {'a':a_text,'t':t_text,'input_mu':mu_text,'N':N,'precision_bits':ctx.prec,
            'mu':mu.str(35),'g_partial':g.str(35),'tail_upper_ball':tail.str(8),
            'g_full_enclosure':gfull.str(30),'absolute_value_enclosure':abs(gfull).str(30),
            'zero_excluded_at_this_point':not gfull.contains(0)}

def main():
    start=time.time(); mins=[]; traces=[]
    for a in range(100,1501,5):
        c=coefficients(a)
        grid=[(abs(value(c,math.cos(t/a))),t) for t in [j*.1 for j in range(301)]]
        mag,t=min(grid)
        row={'a':a,'t':t,'mu':math.cos(t/a),'scaled_magnitude':mag}; mins.append(row)
        if a%100==0:
            print('MIN',json.dumps(row),flush=True)
            traces.append({'start':[a,row['mu']],'trace':newton(a,row['mu'])})
    cert=[]
    for a in [100,500,1000,1500]:
        row=next(r for r in mins if r['a']==a)
        e=enclosure(str(a),str(row['t']));cert.append(e)
        print('POINT_BALL',json.dumps(e),flush=True)
    ans={'kind':'diagnostic grid and exact-input finite-point Arb enclosures; no domain coverage',
         'parameters':{'a_min':100,'a_max':1500,'a_step':5,'t_min':0,'t_max':30,'t_step':.1},
         'minima':mins,'newton_traces':traces,'point_enclosures':cert,'seconds':time.time()-start}
    (OUT/'highfreq_diagnostic.json').write_text(json.dumps(ans,indent=2))
    print('DONE seconds',time.time()-start,flush=True)

if __name__=='__main__':main()

"""Complete n=-1 parameter residue of accepted E_n.
All physical coefficient correlations are retained symbolically.
This is a finite exact audit; no parameter here is a physical origin.
DEFAULT-tier pharos compute only.
"""
from pathlib import Path
base=Path(__file__).with_name('stage11a_round04_highcoeff.py').read_text()
exec(base.split('# Full marked-origin constant freedom')[0])
OUT=Path(__file__).with_name('stage11a_round04_residue')

def TT(A):
    O={}
    for q,(cc,ss) in A.items():
        O[q]=(add(der(cc),scale(cc,l),scale(ss,-tau*(q-1))),
              add(der(ss),scale(ss,l),scale(cc,tau*(q-1))))
    return O
oldDD=DD
@lru_cache(None)
def DD(j,q,h):
    return {0:sum(c*(-1)**p for p,c in oldDD(j,q,h).items())}

VL={0:({}, {0:s.Integer(1)})}
Vs=[{},{}]
start=time.time()
for j in range(2,6):
    Gj=arrscale(arradd(*(QQ(Vs[j-2-aa],aa) for aa in range(j-1))),-1)
    edge=arrscale(QQ(VL,j-2),-1)
    Vj={}
    for q in range(2-j,j,2):
        cc,ss=Gj.get(q,({},{}))
        if q==2-j:
            assert not cc and not ss, (j,q,cc,ss)
            ec,es=edge.get(q,({},{}))
            Vj[q]=(scale(ec,s.Rational(1,2*(j-q))),scale(es,s.Rational(1,2*(j-q))))
        else:
            den=(j-q)*(-2+j+q)
            Vj[q]=(scale(cc,s.Rational(1,den)),scale(ss,s.Rational(1,den)))
    U1=wallU(1,j,Vs);U2=wallU(2,j,Vs)
    hc=scale(add(U1,*(cc for cc,ss in Vj.values())),-1)
    if j%2: hs=scale(add(U2,*(scale(ss,sin[q%4]) for q,(cc,ss) in Vj.items())),-sin[j%4])
    elif j==2: hs={0:2*J}
    else: hs={}
    Vj[j]=(hc,hs)
    Vs.append(Vj)
    print('residue row',j,'seconds',round(time.time()-start,2),'terms',sum(len(s.Add.make_args(z)) for pair in Vj.values() for co in pair for z in co.values()),flush=True)
GG=arrscale(arradd(*(QQ(Vs[4-aa],aa) for aa in range(5))),-1)
edge=arrscale(QQ(VL,4),-1)
EN=add(wallU(1,6,Vs),wallU(2,6,Vs),scale(edge.get(-4,({},{}))[0],s.Rational(1,10)),
       scale(GG.get(0,({},{}))[0],s.Rational(1,12)),scale(GG.get(4,({},{}))[0],s.Rational(1,8)))
R=s.expand(EN.get(0,0))
OUT.with_suffix('.txt').write_text('Res_(n=-1) E_n =\n'+str(s.collect(R,[J,s.Symbol('J1'),s.Symbol('J2')]))+'\n')
OUT.with_suffix('.json').write_text(json.dumps({'residue_E':str(R),'seconds':time.time()-start,'term_count':len(s.Add.make_args(R))},indent=2))
print('DONE',len(s.Add.make_args(R)),len(str(R)),round(time.time()-start,2),flush=True)

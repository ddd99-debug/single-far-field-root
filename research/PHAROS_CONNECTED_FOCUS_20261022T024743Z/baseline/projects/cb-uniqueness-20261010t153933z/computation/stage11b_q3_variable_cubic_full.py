"""Exact all-n coefficient audit of the complete normalized Q=3 block.

Question: x=y=a=e=0, tau=t, delta=-1/6, f1=(-1/12-eta*t)*r^3, f2=(-1/12+eta*t)*r^3. Compute the ENTIRE eta polynomial of C_n, for indeterminate n. Degree cap six exceeds the full normal-advance bound; no angular or Laurent truncation. All signed angular tags and negative powers are kept.
Only pharos compute default tier may run this script.
"""
from pathlib import Path
from functools import lru_cache
import json
import sympy as sp

n,k2=sp.symbols('n k2')
alpha=(n-2)/6
zero=sp.S.Zero

# key: (signed frequency offset, cosine/sine index, t power, a,e,S degrees)
def simp(x): return sp.cancel(x)
def clean(p):
    return {key:v for key,c in p.items() if (v:=simp(c)) != 0}
def plus(*ps):
    d={}
    for p in ps:
        for key,c in p.items(): d[key]=d.get(key,zero)+c
    return clean(d)
def scale(p,c): return clean({key:c*v for key,v in p.items()})
def scalar(z,q,cs):
    return {(q,cs,*key):c for key,c in z.items()}
def scalplus(*ps): return plus(*ps)

def D(p):
    out={}
    for (q,cs,r,a,e,s),c in p.items():
        key=(q,cs,r-1,a,e,s)
        out[key]=out.get(key,zero)+(alpha+r)*c
        key=(q,1-cs,r+1,a,e,s)
        out[key]=out.get(key,zero)+(1 if cs==0 else -1)*(n+q)*c
    return clean(out)
def bulk(p): return scale(plus(D(D(p)),scale(p,k2)),-1)
def lapinv(p,j):
    return clean({key:c/((j-key[0])*(2*n+j+key[0]))
                  for key,c in p.items()})

def cos4(j): return (1,0,-1,0)[j%4]
def sin4(j): return (0,1,0,-1)[j%4]

def smul(p,q):
    out={}
    for (r,a,e,s),c in p.items():
        for (rr,aa,ee,ss),d in q.items():
            if a+aa<=6 and e+ee<=0 and s+ss<=0:
                key=(r+rr,a+aa,e+ee,s+ss)
                out[key]=out.get(key,zero)+c*d
    return clean(out)

@lru_cache(None)
def compositions_wall(i,m,h):
    # coefficient of r^m in (f_i/r)^h; finite scalar parameter ring.
    if h==0: return {(0,0,0,0):sp.S.One} if m==0 else {}
    walls=[(2,{(0,0,0,0):-sp.Rational(1,12),(1,1,0,0):sp.Integer(-1 if i==1 else 1)})]
    return plus(*(smul(compositions_wall(i,m-a,h-1),w)
                  for a,w in walls if m>=a))

def binpoly(c,v):
    return sp.prod(n+c-i for i in range(v))/sp.factorial(v)
@lru_cache(None)
def wallD(j,q,h):
    c=sp.Rational(j+q,2); b=(j-q)//2
    return simp(sum((-1)**(h-v)*binpoly(c,v)*sp.binomial(b,h-v)
                    for v in range(h+1)))

def wall(states,target,i):
    out={}
    for j,state in states.items():
        if j>=target: continue
        m=target-j
        for (q,cs,r,a,e,s),c in state.items():
            for h in range(1,m+1):
                angle=h if i==1 else q+h
                trig=cos4(angle) if cs==0 else sin4(angle)
                if not trig: continue
                wd=wallD(j,q,h)*trig*c
                if wd==0: continue
                value={(r,a,e,s):wd}
                out=plus(out,smul(value,compositions_wall(i,m,h)))
    return out

def build(free,terminal):
    states={0:{(0,1,0,0,0,0):sp.S.One}}
    rows={}
    for j in range(1,terminal+1):
        particular=lapinv(bulk(states.get(j-2,{})),j) if j>=2 else {}
        u1=wall(states,j,1); u2=wall(states,j,2)
        first={}
        for (q,cs,r,a,e,s),c in particular.items():
            if cs==0:
                key=(r,a,e,s); first[key]=first.get(key,zero)+c
        section=plus(particular,scalar(scale(plus(u1,first),-1),j,0))
        if j%2:
            second={}
            for (q,cs,r,a,e,s),c in particular.items():
                if cs==1:
                    key=(r,a,e,s); second[key]=second.get(key,zero)+sin4(q)*c
            section=plus(section,scalar(scale(plus(u2,second),-sin4(j)),j,1))
        else:
            second={}
            for (q,cs,r,a,e,s),c in particular.items():
                if cs==0:
                    key=(r,a,e,s)
                    second[key]=second.get(key,zero)+(1-cos4(j)*cos4(q))*c
            rows[j]=plus(u1,scale(u2,-cos4(j)),second)
            section=plus(section,scalar(free.get(j,{}),j,1))
        states[j]=section
    return states,rows

def inverse(g,l):
    return clean({key:c/(key[0]-sp.Rational(l,3)) for key,c in g.items()})
def encode(poly):
    return {','.join(map(str,key)):str(sp.factor(c)) for key,c in sorted(poly.items())}

def main():
    _,row1=build({},4)
    assert not row1[2],encode(row1[2])
    z1=scale(inverse(row1[4],1),-(n+3)/(n+2))
    print('first complete inverse collected',flush=True)
    _,row2=build({2:z1},6)
    assert not row2[4],encode(row2[4])
    z2=scale(inverse(row2[6],2),-(n+5)/(n+4))
    print('second complete inverse collected',flush=True)
    states,row3=build({2:z1,4:z2},8)
    assert not row3[4],encode(row3[4])
    assert not row3[6],encode(row3[6])
    C={key[1:]:simp(c/n) for key,c in row3[8].items() if key[0]==1}
    mixed=sp.factor(C.get((1,0,0),zero))
    out={'status':'symbolic computational evidence only; no physical construction',
         'question':__doc__,'linear_variable_cubic':str(mixed),
         'C_parameter_coefficients':encode(C),
         'z1':encode(z1),'z2':encode(z2),'final_resonant_source':encode(
             {key:c for key,c in row3[8].items() if key[0]==1}),
         'all_negative_powers_retained':True,'lower_row_residuals_zero':True,
         'all_n_symbolic':True, 'all_eta_degrees_through_six_retained':True, 'states':{str(j):encode(v) for j,v in states.items()}}
    def selected(z): return {str(a):str(sp.factor(z.get((1,a,0,0),zero)/n)) for a in range(7)}
    groups={}
    for j in (0,2,4,6):
        groups['wall_degree_'+str(j)]=selected(plus(wall({j:states[j]},8,1),scale(wall({j:states[j]},8,2),-1)))
    source=bulk(states[6])
    for q in (2,6):
        val={key[2:]:c/((8-q)*(n+(8+q)//2)) for key,c in source.items() if key[0]==q and key[1]==0}
        groups['bulk_tag_'+str(q)]=selected(val)
    out['complete_residue_contributions']=groups
    print(json.dumps(groups),flush=True)

    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'linear_variable_cubic':str(mixed),'C':out['C_parameter_coefficients']}),flush=True)

if __name__=='__main__': main()

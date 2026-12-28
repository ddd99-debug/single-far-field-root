"""Generate proposals for endpoint enclosures. The kernel checks every test."""
from finite import *
def jfun(r,n):
    z=B(-2*S,2*S)
    for m in reversed(range(25)):
        z=b(1)-r*r/b((2*m+2)*(2*n+2*m+3))*z
    w=b(1)
    for i in range(n):
        w=w*r/b(2*i+3)
    return w*z
def head(mod):
    return header.replace("SFF.RadialCache","SFF."+mod).replace("finite.py","endpoints.py")
jra=[jfun(ra,n) for n in range(41)]
jrb=[jfun(rb,n) for n in range(41)]
o=head('Horner')
for name,items,r in [('jaBox',jra,'ra'),('jbBox',jrb,'rb')]:
    o+=deftable(name,items)
    o+=f"theorem {name}_eq : Equal41 {name} (js {r}) := by decide +kernel\n\n"
save("JTable",o+"end SingleWave.Box\n")

def load(i):
    f=b(2*i+1)*(jrb[i]-rs[i]*jra[i])
    g=b(2*i+1)*(-is_[i]*jra[i])
    return [(f,g),(-g,f),(-f,-g),(g,-f)][i%4]
xr,xi=map(list,zip(*(load(i) for i in range(41))))
def band(v,r):
    return sum((a*v[l] for l,a in muls(r).items()),b(0))
def rhs(u,o,r):
    x,y=(xr,xi) if not o else (xi,[-t for t in xr])
    return (-(ra*ra))*(alpha*y[r]+u*beta*band(y,r)-p*beta*band(x,r))
def wall(u,v,r):
    e=lambda j:rs[j]*v[j]
    i=lambda j:is_[j]*v[j]
    j=lambda l:is_[l]*band(v,l)
    w=lambda f:sum((a*f(l) for l,a in muls(r).items()),b(0))
    return alpha*i(r)+p*(alpha*(rs[r]*band(v,r))-beta*w(e))+u*(alpha*j(r)+beta*w(i))+(u*u+p*p)*beta*w(j)
def trial(v,ph):
    u=b(v)/b(100)
    inv=invert(mat(u))
    g=[rhs(u,ph,n+3)/block(b(0),n,n) for n in range(32)]
    V=[B(sum((inv[i][j]*(g[j].lo+g[j].hi) for j in range(32)))//(S*2)) for i in range(32)]+[b(0)]*9
    e=[(rhs(u,ph,i+3)-wall(u,V,i+3))/block(b(0),i,i) for i in range(32)]
    return g,V,e
def mag(x):return max(-x.lo,x.hi)
names=['lc','ls','rcx','rsx']
data=[trial(v,ph) for v in [8,9] for ph in range(2)]
noise=[max(mag(e[i]) for g,V,e in data) for i in range(32)]
assert max(mag(y) for g,V,e in data for y in g) < 10**21*S
def diff(i,k):
    lo=hi=(S*S if i==k else 0)
    for j in range(32):
        y=table[j][k];z=R[i][j]
        lo-=max(z*y.lo,z*y.hi)
        hi-=min(z*y.lo,z*y.hi)
    return max(hi,-lo)
E=[[diff(i,k) for k in range(41)] for i in range(32)]
w=[sum(abs(t)*e for t,e in zip(row,noise))*S for row in R]
def prop(r):
    return [(sum(a*b for a,b in zip(row,r))+y+S*S-1)//(S*S) for row,y in zip(E,w)]+[10**22*S]*9
r=[10**22*S]*41
for _ in range(40):r=prop(r)
assert all(x<=y for x,y in zip(prop(r),r))
for i,(g,V,e) in enumerate(data):
    v=[z+B(-y,y) for z,y in zip(V,r)]
    u=b(8+i//2)/b(100)
    C=[wall(u,v,j)-rhs(u,i%2,j) for j in [1,2]]
    print(names[i],[(z.lo/S,z.hi/S) for z in C])
o=head("Propagation")+deftable('radii',r,'ℤ')+deftable("noise",noise,"ℤ")
o+="theorem radii_ok : all (fun k => decide (0 ≤ radii k)) 41 = true := by decide +kernel\n\n"
o+="theorem radii_tail : all (fun k => decide (32 ≤ k → 10^22*S ≤ radii k)) 41 = true := by decide +kernel\n\n"
o+=''.join(f"theorem dom{i} : Dominates radii noise {i} := by decide +kernel\n" for i in range(32))
o+="\ntheorem dominates (i : ℕ) (h : i < 32) : Dominates radii noise i := by\n  interval_cases i\n"
o+=''.join(f"  · exact dom{i}\n" for i in range(32))
save("RadiiTable",o+"\nend SingleWave.Box\n")

ranges=['240 241 (-873) (-871)','262 263 (-730) (-729)','202 203 (-407) (-406)','317 318 (-843) (-842)']
o=head('Trial')
for i,(_,V,_) in enumerate(data):
    name=names[i]
    o+=deftable(name,[x.lo for x in V[:32]],'ℤ')
    u=['lower','upperU'][i//2]
    ph=['false','true'][i%2]
    o+=f"theorem {name}_tested : Tests {u} {ph} {name} {ranges[i]} := by decide +kernel\n\n"
save("EndpointData",o+"end SingleWave.Box\n")

"""Macroscopic common-background probe with complete block interaction.
Every source coefficient is recomputed on BOTH old components. Diagnostic only.
"""
from response_search import *
d=json.loads((ROOT/'peak_c.json').read_text());x=d['x'];L=d['L'];m=Model(L,44,113,65,128,.8,1e-16)
inner_sources=m.sources(x);inner_nodes=[]
for mu in m.fit:
    r=m.radii(x,mu)[0];inner_nodes.append((r*math.sqrt(max(0,1-mu*mu)),r*mu))
mus=[-1+2*j/512 for j in range(513)];Rsample=max(m.radii(x,mu)[1] for mu in mus)
Rbox=Rsample+.2 # deliberately separated from a containing sampled sphere; diagnostic geometry
def rowpoint(rho,z,sources):
    out=[]
    for rh,zz in sources:
        aa=rho*rho+rh*rh+(z-zz)**2;bb=2*rho*rh;v=0j
        for cp in m.cos:
            s=math.sqrt(aa-bb*cp);v+=cmath.exp(1j*s)/s
        out.append(v/m.nphi)
    return out
cases=[]
for sign,b,extra in [(-1,1.,.5),(-1,2.,.5),(-1,4.,.5),(-1,6.,.5),(-1,4.,2.),(1,2.,.5),(1,4.,.5)]:
    center=sign*(Rbox+b+extra)
    src=inner_sources+[(.7*b*math.sin(PI*(j+.5)/24),center+.7*b*math.cos(PI*(j+.5)/24)) for j in range(24)]
    ball_nodes=[(b*math.sin(PI*j/64),center+b*math.cos(PI*j/64)) for j in range(65)]
    nodes=inner_nodes+ball_nodes;A=[rowpoint(rho,z,src) for rho,z in nodes];rhs=[-cmath.exp(1j*z) for rho,z in nodes]
    c,qd,cs=qrsolve(A,rhs,1e-16)
    def val(rho,z):return cmath.exp(1j*z)+sum(a*b for a,b in zip(rowpoint(rho,z,src),c))
    vi=[];vo=[];vb=[]
    for mu in [-1+2*j/256 for j in range(257)]:
        sa=math.sqrt(max(0,1-mu*mu));a,r=m.radii(x,mu)
        vi.append(val(a*sa,a*mu));vo.append(val(r*sa,r*mu));vb.append(val(b*sa,center+b*mu))
    mass=0.
    for j in range(32):
        mu=-1+(j+.5)/16;sa=math.sqrt(1-mu*mu);a,r=m.radii(x,mu)
        for q in range(8):
            rr=a+(r-a)*(q+.5)/8;mass+=2*PI/16*(r-a)/8*rr*rr*abs(val(rr*sa,rr*mu))**2
    row={'center':center,'radius':b,'extra':extra,'inner_max':max(map(abs,vi)),'common_wall_max':max(map(abs,vb)),'target_max':max(map(abs,vo)),'target_rms':math.sqrt(sum(abs(v)**2 for v in vo)/len(vo)),'mass_quadrature':mass,'qr_min_diag':qd,'scaled_coef_max':cs}
    cases.append(row);print(json.dumps(row),flush=True)
    (ROOT/'COMMON_BALL.json').write_text(json.dumps({'geometry':'peak_c.json','k':1,'d':'e3','incident_coefficient':1,'inner_rings':44,'common_rings':24,'nphi':128,'sampled_containing_radius':Rsample,'Rbox':Rbox,'cases':cases,'status':'finite coupled response diagnostics, no actual whole-boundary solution certificate; star-shaped estimate NOT applied'},indent=2))

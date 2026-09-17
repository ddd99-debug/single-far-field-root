from pathlib import Path
import json,importlib.util
r=Path('/mnt/data/goal20_round11_work')
def f(n,p):return next((r/f'r{n:02d}').rglob(p))
s=importlib.util.spec_from_file_location('ar',f(10,'interval_helpers_original.py'));ar=importlib.util.module_from_spec(s);s.loader.exec_module(ar)
I,C=ar.I,ar.C
iv=lambda o:I(int(o['lo_integer']),int(o['hi_integer']),raw=True)
j=lambda n,p:json.loads(f(n,p).read_text())
co=j(10,'constants_original.json')['constants'];a,b,al,be,q,s0=[iv(co[x]) for x in ['a','b','alpha','beta','q','s0']]
mt=j(10,'material_refined_original.json');en=j(10,'energy_original.json');ep=j(10,'true_endpoint_original.json');cand=j(10,'candidate_M256_original.json');du,dx,dy=map(iv,mt['joint_source_du_dx_dy']);u=I(cand['unknowns'][64])+du;z=C(I(cand['unknowns'][65])/I('1e17')+dx,I(cand['unknowns'][66])/I('1e17')+dy);v=I('.1');c=C(u,v);uc=I('1.545345')
A=j(6,'current_a_source.json')['source_a_corrections'];S=j(6,'current_sources.json');BB=S['source_b_corrections'];PP=S['source_p_corrections'];JF=j(8,'joint_fields.json');V=JF['outgoing_first_geometry'];Q=JF['outgoing_second_joint']
def cc(xs,n):return C(*xs[n]) if n<len(xs) else C()
w=[cc(A,n)+c*cc(BB,n)+z*cc(PP,n)+cc(V,n)+cc(Q,n) for n in range(512)]
wa=[(x.r.ab()+x.i.ab()).upper() for x in w]
d0,d1,d2=map(iv,mt['unit_parameter_family']['family_d0_d1_d2']);Rb=a+d0;Rlo=a-d0
si=I('1.0006');sphi=I('1.003');eps=I('.002');assert (si*ar.expi(eps)).hi<sphi.lo
Mr=iv(en['endpoint_inner_defect_upper']);Kphi=iv(en['families']['unit_parameter_family']['density_inverse']);Mp=Mr*Kphi
pi=I('355/113');zL=2*d0/a+(d0/a)**2+(pi*d1/(2*a))**2;zD=2*d0/a+(d0/a)**2+(d1/a)**2
Dmin=a*(1-zD).sqrt();Dmax=a*(1+zD).sqrt();area=Rb*Dmax;eL=zL/(1+(1-zL).sqrt());dD=a*zD/(1+(1-zD).sqrt());es=(pi*d1*d1/4+Rb*pi*pi*(d2+d1)/8)/(Dmin*a*a*(1-zL))+dD/(2*a*Dmin);lam=1/(2*a);ex=ar.expi(2*a*eL)
Is=area*ex/(a*(1-zL).sqrt());Kd=area*ex*(lam+es)*(1+1/(a*(1-zL).sqrt()))
gi=(1+d1*d1/(Dmin*Dmin))/(Rlo*Rlo);yb=Rb+d1;y2=Rb+2*d1+d2;nb=yb/Dmin
Np=(Rb+2*d1+d2)/Dmin+yb*(Rb*d1+d1*d2)/(Dmin**3)
phig=2*yb*gi*Mp/eps;philap=8*gi*Mp/eps**2+16*gi*gi*yb*y2*Mp/eps
Sg=4*Np*gi*Mp/eps
T=Is*(nb*nb*(philap+Mp)+nb*Sg)+Kd*nb*phig
Wnu=T+lam*(I('.5')+Kd)*Mp
Wr=Rb/Dmin*Wnu+d1/(Dmin*Dmin)*2*Mr/eps

def phi_second(rbase,d,l,slope):
 rl=rbase-d
 bp=slope.ab()/(1-2*d/rl-d*d*(1+I(l*(l+1))/(rl*rl)))
 return (2/rl+(1+I(l*(l+1))/(rl*rl))*d)*bp
p3=lambda R:I('5/16')*(R**3+(1/R)**3)+I('3/16')*(R+1/R)
inner_out=sum((wa[n]*ar.expi(a+2*d0)*(a/Rlo)**(n+1)*(2+I(n+1)/Rlo)*si**n for n in range(512)),I(0))
inner_aux=(phi_second(a,d0,0,s0)+(u.ab()+v)*p3(si)*phi_second(a,d0,3,s0))*d0
mi=(si+1/si)/2
inner_plane=(z.r.ab()+z.i.ab())*mi*ar.expi(Rb*mi)
inner_error=inner_out+inner_aux+inner_plane+Wr
print('a,b,q,be',a.approx(),b.approx(),q.approx(),be.approx())
for name,x in [('d0',d0),('d1',d1),('d2',d2),('Mr',Mr),('Mp',Mp),('Is',Is),('Kd',Kd),('phi grad',phig),('phi lap',philap),('Wr',Wr),('inner_out',inner_out),('inner_aux',inner_aux),('inner_error',inner_error)]:print(name,x.approx())
# Actual phase K remains previous one, no width change.
K=I('1.0003')/a;Am=K*a;Ap=K*b;diskm=I('.00005');diskp=I('.000001');wmhi=Am+diskm;wmlo=Am-diskm;wphi=Ap+diskp;wplo=Ap-diskp
outer_h=iv(ep['endpoint_actual_root_norm']);rl=b-outer_h
outer_out=sum((wa[n]*ar.expi(b+2*outer_h)*a/rl*(a*wphi/rl)**n*(2+I(n+1)/rl) for n in range(512)),I(0))
outer_aux=(phi_second(b,outer_h,0,al)+(u.ab()+v)*p3(wphi)*phi_second(b,outer_h,3,be))*outer_h
mp=(wphi+1/wplo)/2
outer_plane=(z.r.ab()+z.i.ab())*mp*ar.expi((b+outer_h)*mp)
Mc=iv(ep['endpoint_current_complete_Dirichlet_correction']);outer_corr=Mc/I('.0001')/(1-outer_h/I('.0001'))**2
outer_error=outer_out+outer_aux+outer_plane+outer_corr
mum=(wmhi+1/wmlo)/2;muerrm=(1+1/wmlo**2)/2*diskm;muerrp=(1+1/wplo**2)/2*diskp
mump=(wphi+1/wplo)/2
coordm=s0.ab()*(u.ab()+v)*(I('7.5')*mum*mum+I('1.5'))*muerrm
coordp=be*(u.ab()+v)*(I('7.5')*mump*mump+I('1.5'))*muerrp
EM=inner_error+coordm;EP=outer_error+coordp
bm0=s0.ab()*(1+(u.ab()+v)*p3(Am));bp0=al.ab()+be*(u.ab()+v)*p3(Ap)
# Laurent reference determinant lower
A3=s0*v*I('5/16')*(be*Ap**3-al*Am**3)
A1=s0*v*I('3/16')*(be*Ap-al*Am)
AN1=s0*v*I('3/16')*(be/Ap-al/Am)
AN3=s0*v*I('5/16')*(be/(Ap**3)-al/(Am**3))
lead=A3.ab();ref_rest=A1.ab()+AN1.ab()+AN3.ab();ref_lower=lead-ref_rest
Derr=EM*bp0+EP*bm0+EM*EP
for name,x in [('K',K),('Ap',Ap),('outer_out',outer_out),('outer_plane',outer_plane),('outer_corr',outer_corr),('outer_error',outer_error),('coordm',coordm),('coordp',coordp),('bm0',bm0),('bp0',bp0),('Dreflead',lead),('Dref_rest',ref_rest),('Drefmin',ref_lower),('Derr',Derr),('Dmin',ref_lower-Derr)]:print(name,x.approx())
# frame transport bound, derivatives on contour using Laurent Cauchy
H=I('9.92');G=iv(ep['new_full_phase_norm_upper'])
xdermin=(1-1/wplo**2)/2
# each term T_n'(x(w)) = n/2 * (w^(n-1)-w^(-n-1))/x'(w)
fder=(1/(2*wplo*(1-wphi/H))+1/(2*wplo*(1-1/(wplo*H))))/xdermin
# first sum n r^n max <=1/(1-r), second similar safe
Gp=G*fder;Rplusprime=outer_h*fder;Sp=(wphi+1/wplo)/2
chi=Sp/(b-outer_h-Sp*Rplusprime)
Hc_min=al.ab()*v-be*v*(I(uc)-u).ab()*p3(wphi)
Pubm=(s0/al).ab()+(1+u.ab()/v)/al.ab()*inner_error
transport=(al*v).ab()/Hc_min*chi*Gp*Pubm
for name,x in [('g_derivative',Gp),('Hc_min',Hc_min),('Pu_bm',Pubm),('chi',chi),('transport',transport),('normalised_symbol_lower',ref_lower-Derr-transport)]:print(name,x.approx())

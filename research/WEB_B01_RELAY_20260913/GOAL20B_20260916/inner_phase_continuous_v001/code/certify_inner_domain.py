#!/usr/bin/env python3
"""Full annular geometry, complete finite-function majorants and two-sided Fourier tails.
No physical endpoint, previous root, density or finite inverse is recomputed.
"""
from common import *
import argparse

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ar=ap.parse_args();outdir(ar.out)
 p,hs=inputs(ar.web_root,['generator','source192','X','xf','b1','b5','b10_domain'])
 _,_,g,b5,a,b,alpha,sc=scalar_params(ar.web_root)
 dom10=load(p['b10_domain']); b1=load(p['b1'])
 # Direct hashes bind these majorants to the same exact generator and source.
 for rel,h in hs.items():
  for parent in [dom10,b1]:
   hp=parent.get('input_sha256',{}).get(rel)
   if hp is not None and hp!=h:raise ValueError('parent mismatch '+rel)
 sigma=F(11,10);outer=F(219,200);inner=1/outer;ball=F(1,500);A=F(10003,10000);v=F(1,10)
 kap=g[7:];delta=R(sum(abs(x)*sigma**n for n,x in enumerate(kap))).upper();d1=R(sum(n*abs(x)*sigma**n for n,x in enumerate(kap))).upper()
 # Relating x(w) to the filled Bernstein ellipse needs BOTH radial sides.
 wm=A*inner-ball;wp=A*outer+ball;Klo=A/a.upper();Khi=A/a.lower()
 L=Khi*outer*d1/wm;image=Khi*outer*delta;rl=a.lower()-delta
 gates=[]
 def lt(name,l,r):
  l,r=F(l),F(r);ok=l<r;gates.append({'name':name,'lhs':show(l),'rhs':show(r),'passed':ok})
  if not ok:raise ArithmeticError(name)
 lt('inner_annulus_excludes_zero',0,wm);lt('inner_w_above_inverse_ellipse',1/sigma,wm);lt('outer_w_below_ellipse',wp,sigma)
 lt('phase_map_self_image',image,ball);lt('phase_map_contraction',L,F(1,20));lt('positive_radial_product_domain',0,rl)
 # Exact polynomial derivative majorants; no high-mode asymptotic is used for low modes.
 ea=R(expup(a.upper())); e2=R(expup(2*delta)); V0=1+ea*(e2-1);V1=2*ea*e2;V2=4*ea*e2; rrlo=R(rl); factor=R(a.upper())/rrlo; ratio=R(a.upper())*sigma/(A*rrlo)
 modes=[]
 for n in range(256):
  pref=R(F(2*n+1,2)).sqrt()*factor;factor=factor*ratio
  m0=pref*V0;m1=pref*(V1+(n+1)*V0/rrlo);m2=pref*(V2+2*(n+1)*V1/rrlo+(n+1)*(n+2)*V0/rrlo.sq())
  mu=F(n*(n+1),2)*m0;rmu=F(n*(n+1),2)*m1
  modes.append([x.upper() for x in [m0,m1,m2,mu,rmu]])
 u=F(g[4]);c=C(u,v);z=C(g[5],g[6]);cm=c.upperabs();zm=z.upperabs();s0up=1/a.lower()**2
 j0=1-2*delta/rl-delta**2;j3=1-2*delta/rl-delta**2*(1+12/rl**2)
 lt('auxiliary0_integral_denominator',0,j0);lt('auxiliary3_integral_denominator',0,j3)
 J0=1/j0;J3=1/j3;P3=sigma**3;P3prime=6*sigma**3;Xsig=(sigma+1/sigma)/2
 plane=expup((a.upper()+delta)*Xsig)
 bcoef=[row[0]+c*row[1]+z*row[2] for row in sc]
 bc=[t.upperabs() for t in bcoef]
 Bb=s0up*(J0+cm*J3*P3)+sum(q*modes[n][1] for n,q in enumerate(bc))+zm*Xsig*plane
 Br=s0up*((2/rl+delta)*J0+cm*P3*(2/rl+delta*(1+12/rl**2))*J3)+sum(q*modes[n][2] for n,q in enumerate(bc))+zm*Xsig**2*plane
 Bmu=cm*s0up*J3*P3prime+sum(q*modes[n][4] for n,q in enumerate(bc))+zm*(1+(a.upper()+delta)*Xsig)*plane
 basis=[]
 for mul in [cm,F(1)]:
  basis += [[mul*m[0],mul*m[1],mul*m[3]] for m in modes]
 basis += [[s0up*delta*J3*P3,s0up*J3*P3,s0up*delta*J3*P3prime],
           [F(1,10**17)*plane,F(1,10**17)*Xsig*plane,F(1,10**17)*(a.upper()+delta)*plane],
           [F(1,10**17)*plane,F(1,10**17)*Xsig*plane,F(1,10**17)*(a.upper()+delta)*plane]]
 X=rmat(p['X']);xf=[q[0] for q in rmat(p['xf'])]
 if len(X)!=256 or any(len(row)!=259 for row in X) or len(xf)!=256:raise ValueError('trial dimension')
 weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
 q=[F(0)]*515;qf=[F(0)]*515
 for n in range(128):q[n]=8;q[256+n]=1
 for n in range(256):
  ix=(128+n if n<128 else 256+n)
  q[ix]=sum(weights[j]*abs(X[n][j]) for j in range(259));qf[ix]=abs(xf[n])
 q[512:]=weights[256:]
 T=[sum(qn*bb[k] for qn,bb in zip(q,basis)) for k in range(3)]
 Tf=[sum(qn*bb[k] for qn,bb in zip(qf,basis)) for k in range(3)]
 MG=Bb*T[0]/v; MGr=(Br*T[0]+Bb*T[1])/v;MGmu=(Bmu*T[0]+Bb*T[2])/v
 MGF=Bb*Tf[0]/v;MGrF=(Br*Tf[0]+Bb*Tf[1])/v;MGmuF=(Bmu*Tf[0]+Bb*Tf[2])/v
 MG,MGr,MGmu,MGF,MGrF,MGmuF=[R(xx).upper() for xx in [MG,MGr,MGmu,MGF,MGrF,MGmuF]]
 alias_outer=R(outer);alias_inner=R(inner);alias_den=1-alias_outer**(-1024)
 coeff_alias=[((alias_outer**(-m-1024)+alias_inner**(1024-m))/alias_den).upper() for m in range(256)]
 # Every row has 256 inner testing coefficients, so l1 <=16*l2.
 rows=[];mx=F(0)
 for row in b1['preconditioned_inner_phase_rows']:
  Pi=rat(row['inner_phase_l2_upper']);qi=16*Pi*MG*max(coeff_alias);qif=16*Pi*MGF*max(coeff_alias)
  mx=max(mx,qi);rows.append({'row':row['row'],'inner_test_l2_upper':show(Pi),'inner_test_l1_upper':show(16*Pi),'full_two_sided_quadrature_upper':show(qi),'xf_two_sided_quadrature_upper':show(qif)})
 lt('full_fixed_trial_inner_quadrature_budget',mx,F(1,10**10))
 obj={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':11,'version':VERSION,'scope':'FIXED_259_TRIALS_INNER_CONTINUOUS_FUNCTIONS; NOT_ARBITRARY_HIGH_INPUT_FEEDBACK',
 'input_sha256':hs,'source_intervals':b5['source_intervals'],'sigma':show(sigma),'phase_annulus':{'inner':show(inner),'outer':show(outer),'w_disk_radius':show(ball),'w_min':show(wm),'w_max':show(wp),'complete_height_majorant':show(delta),'complete_w_derivative_numerator':show(d1),'contraction':show(L),'map_image':show(image),'K_lower':show(Klo),'K_upper':show(Khi)},
 'full_product_domain':{'r_minus_a_bound':show(delta),'radial_lower':show(rl),'background_radial_Bb':show(Bb),'background_second_radial_Br':show(Br),'background_radial_angle_Bmu':show(Bmu),'full_plane_bound':show(plane)},
 'all256_mode_majorants':[[show(t) for t in rr] for rr in modes],'all515_basis_value_radial_angle_bounds':[[show(t) for t in rr] for rr in basis],
 'all515_weighted_absolute_trial_coefficients':[show(t) for t in q],'all515_xf_absolute_coefficients':[show(t) for t in qf],
 'weighted_trial_bounds':{'value':show(T[0]),'radial':show(T[1]),'angle':show(T[2]),'inner_function':show(MG),'inner_function_radial':show(MGr),'inner_function_angle':show(MGmu)},
 'xf_bounds':{'value':show(Tf[0]),'radial':show(Tf[1]),'angle':show(Tf[2]),'inner_function':show(MGF),'inner_function_radial':show(MGrF),'inner_function_angle':show(MGmuF)},
 'all256_two_sided_alias_factors':[show(t) for t in coeff_alias],'all259_preconditioned_quadrature_rows':rows,'max_fixed_trial_quadrature_before_rankone':show(mx),'strict_gates':gates,'all_listed_gates_pass':True,
 'new_physical_zero':False,'true_physical_geometry_extended':False,'comparison_polynomial_phase_extended':True,'input_high_tail_deleted':False}
 (ar.out/'inner_domain_certificate.json').write_text(json.dumps(obj,indent=2)+'\n')
 print('INNER_PHASE_ANNULUS',inner,outer);print('CONTRACTION',show(L)['decimal_display']);print('FULL_INNER_QUADRATURE',show(mx)['decimal_display']);print('STRICT_GATES',len(gates))
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Direct full-function inner-phase rows on saved nodes, with certified phase-root recovery.
All515 retained basis values are enclosed, including both analytic Schwarz partners.
It does not solve any previous PDE, density, bifurcation, or finite inverse.
"""
from common import *
import argparse

DATA_BITS=192

def complex_phi(coef,d,radius,majorant):
 degree=len(coef)-1;val=C(0);der=C(0)
 for k in range(degree,-1,-1):
  val=val*d+coef[k]
  if k:der=der*d+k*coef[k]
 t=R(d.upperabs())/radius
 if t.hi>=S:raise ArithmeticError('radial series outside Cauchy disk')
 vt=(majorant*t**(degree+1)/(1-t)).upper();dt=(majorant/radius*t**degree*((degree+1)-degree*t)/(1-t)**2).upper()
 return val.widen(vt),der.widen(dt)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--bounds',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--start',type=int,required=True);ap.add_argument('--count',type=int,required=True);ar=ap.parse_args();outdir(ar.out)
 if not 0<=ar.start<ar.start+ar.count<=1024:raise ValueError('label range')
 p,hs=inputs(ar.web_root,['generator','source192','inner_nodes','b5']);bd=load(ar.bounds)
 if bd['version']!=VERSION or not bd['all_listed_gates_pass']:raise ValueError('unaccepted domain')
 for rel,h in hs.items():
  if rel in bd['input_sha256'] and bd['input_sha256'][rel]!=h:raise ValueError('domain/input mismatch')
 _,_,g,b5,a,b,alpha,sc=scalar_params(ar.web_root);kap=[R(x) for x in g[7:]]
 u=R(g[4]);v=R(F(1,10));c=C(u,v);z=C(g[5],g[6]);A=R(F(10003,10000));K=A/a
 coef=[row[0]+c*row[1]+z*row[2] for row in sc];cofr=[xx.conj() for xx in coef]
 nodes=cmat(p['inner_nodes'])
 if len(nodes)!=1024 or any(len(row)!=7 for row in nodes):raise ValueError('inner node shape')
 L=rat(bd['phase_annulus']['contraction']);wm=rat(bd['phase_annulus']['w_min']);wp=rat(bd['phase_annulus']['w_max']);drange=rat(bd['full_product_domain']['r_minus_a_bound'])
 s0=-1/a.sq();radius=F(1,100);rlo=a.lower()-radius;den=1-2*radius/rlo-radius**2*(1+12/rlo**2)
 if den<=0:raise ArithmeticError('full auxiliary radial disk')
 maj=R(radius/den);co0=phi_coeff(0,a);co3=phi_coeff(3,a)
 pa=[C(1),C(1)-I*a];pma=[C(1),C(1)+I*a]
 for n in range(1,255):
  pa.append(pa[n]-a.sq()*pa[n-1]/((2*n-1)*(2*n+1)))
  pma.append(pma[n]-a.sq()*pma[n-1]/((2*n-1)*(2*n+1)))
 pai=[1/x for x in pa];pmai=[1/x for x in pma];roots=[R(F(2*n+1,2)).sqrt() for n in range(256)]
 records=[];values=[];maxer=F(0);maxew=F(0);maxemu=F(0)
 for ix in range(ar.start,ar.start+ar.count):
  rr=C(*nodes[ix][0]);ww=C(*nodes[ix][1]);mu=(ww+1/ww)/2
  lp=[C(1),mu]
  for n in range(1,511):lp.append(((2*n+1)*mu*lp[n]-n*lp[n-1])/(n+1))
  kk=C(0)
  for cc,pol in zip(kap,lp):kk=kk+cc*pol
  zz=exp_pi(a,b,ix);phase_def=(ww-K*zz*rr).upperabs();geom_def=(rr-a-kk).upperabs()
  # The common analytic root already exists on the whole annulus. Residual bound gives its distance from this saved point.
  if not wm<ww.lowerabs() or not ww.upperabs()<wp:raise ArithmeticError('node outside common annulus')
  if not (rr-a).upperabs()<drange:raise ArithmeticError('saved radial node outside full product domain')
  centre_dist=(ww-A*zz).upperabs()
  if not centre_dist<rat(bd['phase_annulus']['w_disk_radius']):raise ArithmeticError('node outside contraction disk')
  ew=(phase_def+K.upper()*geom_def)/(1-L);er=(ew+phase_def)/K.lower();emu=(1+1/wm**2)*ew/2
  maxew=max(maxew,ew);maxer=max(maxer,er);maxemu=max(maxemu,emu)
  d=rr-a;f0,f0r=complex_phi(co0,d,radius,maj);f3,f3r=complex_phi(co3,d,radius,maj)
  pp=[C(1),C(1)-I*rr];pm=[C(1),C(1)+I*rr]
  for n in range(1,255):
   pp.append(pp[n]-rr*rr*pp[n-1]/((2*n-1)*(2*n+1)))
   pm.append(pm[n]-rr*rr*pm[n-1]/((2*n-1)*(2*n+1)))
  eplus=expc(I*d);eminus=expc(-I*d)
  # Pair radial/angular growth before interval evaluation.
  ivw=1/ww;w2=ivw*ivw;muw=(1+w2)/2
  Ln=[C(1),muw]
  for n in range(1,255):Ln.append(((2*n+1)*muw*Ln[n]-n*w2*Ln[n-1])/(n+1))
  pref=a/rr;step=a*ww/(A*rr);mp=[];mm=[];bgp=C(0);bgm=C(0)
  for n in range(256):
   common=pref*roots[n]*Ln[n];fp=common*eplus*pai[n];fm=common*eminus*pmai[n]
   qp=fp*pp[n];qm=fm*pm[n];mp.append(qp);mm.append(qm)
   if n<192:
    dp=rr*pp[n-1]/(2*n-1) if n else I
    dm=rr*pm[n-1]/(2*n-1) if n else -I
    bgp=bgp+coef[n]*fp*(dp-(n+1)*pp[n]/rr)
    bgm=bgm+cofr[n]*fm*(dm-(n+1)*pm[n]/rr)
   pref=pref*step
  plane=expc(I*rr*mu);planem=expc(-I*rr*mu);P3=(5*mu**3-3*mu)/2
  bgp=bgp+s0*f0r+c*s0*f3r*P3+z*I*mu*plane
  bgm=bgm+s0*f0r+c.conj()*s0*f3r*P3-z.conj()*I*mu*planem
  # Im_#(b_# V)/v=(b_# V-b V_#)/(2iv). Never take pointwise conjugates of complex evaluation coordinates.
  vy=[];vx=[]
  for qp,qm in zip(mp,mm):
   ap=bgm*qp;am=bgp*qm;xx=(ap-am)*C(0,-5)
   vx.append(xx);vy.append(u*xx+(ap+am)/2)
  vals=vy+vx
  qu=s0*f3*P3; scale=F(1,10**17)
  vals.append((bgm-bgp)*qu*C(0,-5))
  vals.append(scale*(bgm*plane-bgp*planem)*C(0,-5))
  vals.append(scale*(bgm*plane+bgp*planem)*5)
  values.append([scaled_dump(t,DATA_BITS) for t in vals])
  records.append({'label':ix,'phase_equation_residual':show(phase_def),'geometry_equation_residual':show(geom_def),'distance_to_phase_disk_centre':show(centre_dist),'true_phase_root_w_error':show(ew),'true_radial_node_error':show(er),'true_angle_node_error':show(emu),
    'full_background_radial_outgoing_partner':scaled_dump(bgp,DATA_BITS),'full_background_radial_Schwarz_partner':scaled_dump(bgm,DATA_BITS),
    'stored_mu_versus_x_w':show((C(*nodes[ix][2])-mu).upperabs()),'full_auxiliary_tail_retained':True})
  if (ix+1)%8==0:print('DIRECT_INNER_NODE',ix+1,flush=True)
 obj={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':11,'version':VERSION,'scope':'COMPLETE_FIXED_515_BASIS_FUNCTIONS_AT_SAVED_INNER_NODES_WITH_PHASE_ROOT_ERROR',
 'input_sha256':hs,'bounds_sha256':sha(ar.bounds),'label_range':[ar.start,ar.start+ar.count],'working_bits':BITS,'stored_value_bits':DATA_BITS,'basis_order':'y0..255,x0..255,dotu,dotxi,doteta; xi/eta source scale1e-17',
 'interval_encoding':'each complex=[Re_lower_integer,Re_upper_integer,Im_lower_integer,Im_upper_integer] times2^-stored_value_bits',
 'all_records':records,'all_complete_basis_values':values,'maximum_w_error':show(maxew),'maximum_r_error':show(maxer),'maximum_mu_error':show(maxemu),
 'whole_root_existence_source':'inner_domain_certificate.json uniform analytic contraction; this stage supplies exact residuals',
 'all_node_domain_checks_passed':True,'node_roots_iterated':False,'full_515_basis_values_directly_evaluated':True,'density_solved':False,'physical_point_updated':False}
 (ar.out/'inner_nodes.json').write_text(json.dumps(obj,separators=(',',':'))+'\n')
 print('MAX_W_ERROR',show(maxew)['decimal_display']);print('MAX_R_ERROR',show(maxer)['decimal_display']);print('COMPLETE_INNER_LABELS',ar.count)
if __name__=='__main__':main()

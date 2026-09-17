#!/usr/bin/env python3
"""Apply the complete v019 hybrid inverse to ONE true geometric-column error.
All high modes, low rows, and adjoint errors remain. This is a necessary norm
test, not a full current Jacobian inverse or a nonlinear zero test.
"""
from pathlib import Path
import argparse,importlib.util,json
from fractions import Fraction as F
ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--analytic',type=Path,required=True);ap.add_argument('--real',type=Path,required=True);ap.add_argument('--approx',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
D=args.input;R=D/'dependencies/WEB-B01-R026';base=R/'v018_goal20_flux_bordered_step'
s=importlib.util.spec_from_file_location('ar',base/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(s);s.loader.exec_module(ar)
I,S=ar.I,ar.SCALE;iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper();Z=I(0)
def mn(a,b):return I(min(a.lo,b.lo),min(a.hi,b.hi),raw=True)
def add_err(a,e):return I(a.lo-e.hi,a.hi+e.hi,raw=True)
hi=json.loads(args.analytic.read_text());re=json.loads(args.real.read_text());apx=json.loads(args.approx.read_text());co=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];old=json.loads((base/'run1/flux_border_certificate.json').read_text());aprx=json.loads((base/'data/border_approximants.json').read_text());old4=json.loads((base/'inputs/round04_certificate_original.json').read_text());hy=json.loads((D/'run1/border/current_source_border_certificate.json').read_text())
q=iv(co['q']);rho=I('1.002');H=I('9.95');sigma=I('1e17');t=rho/(q*H);DD=512;NN=220;names=['difference','actual']
hp=[I(1)];tp=[I(1)]
for n in range(DD+1):hp.append(hp[-1]/H);tp.append(tp[-1]*t)
arr={};eH={};e0={};ll={};yy={}
for name,key in [('difference','actual_minus_frozen_geometry_column'),('actual','actual_geometry_phase_column')]:
 a=hi[key];b=re[key];ma=list(map(int,a['midpoint_integers']));mb=list(map(int,b['midpoint_integers']));L=max(len(ma),len(mb));ma+=[0]*(L-len(ma));mb+=[0]*(L-len(mb))
 eH[name]=I(int(a['global_weighted_l1_error_integer'])+sum(map(abs,ma[DD:])),raw=True)
 ee=I(int(b['global_C0_error_integer']),raw=True)
 for n in range(L):ee+=(I(ma[n],raw=True)*hp[n]-I(mb[n],raw=True)).ab()
 e0[name]=ub(ee);arr[name]=ma[:DD];ll[name]=[Z,Z,Z];yy[name]=[Z]*(DD-3)
rows=[[F(1)],[F(0),F(1)]]
for m in range(DD):
 if m>=2:
  cur=[F(0)]*(m+1)
  for n,x in enumerate(rows[-1]):
   cur[n+1]+=2*x*F(n+1,2*n+1)
   if n:cur[n-1]+=2*x*F(n,2*n+1)
  for n,x in enumerate(rows[-2]):cur[n]-=x
  rows.append(cur)
 for name in names:
  gm=I(arr[name][m] if m<len(arr[name]) else 0,raw=True)
  if gm.lo==gm.hi==0:continue
  for l in range(1,min(2,m)+1):
   if rows[m][l]:ll[name][l]+=gm*I(rows[m][l])*hp[m]*q**(2-l)
  for l in range(3,m+1):
   if rows[m][l]:yy[name][l-3]+=gm*I(rows[m][l])*tp[l-3]*hp[m-l]/(q*H**3)
 if m%128==0:print('FULL_COEFFICIENT_CONVERSION',m,flush=True)
Cnorm=(2/(1-t)+7)/(q*H**3);inverseG=iv(old4['full_high_pre_correction']['full_frozen_high_inverse_norm'])
adj=[[I(x) for x in r] for r in aprx['adjoints']];adje=[iv(x) for x in old['adjoint_functional_error_bounds']];ib=[[iv(x) for x in row] for row in hy['inverse']]
result={'arithmetic':'512-bit outward dyadic with complete coefficient and adjoint tails','scope':'specific finite xi input, actual geometric derivative; current source columns fixed to v019; no full new inverse assertion','directions':{},'independent_audit':'NOT_RUN','local_RH_action':'NONE','new_F_zero':False}
xi=[I(x) for x in apx['direction_legendre_coefficients']];xinorm=ub(ar.maximum(*[x.ab()*rho**n for n,x in enumerate(xi)]));result['input_xi_X_rho_upper']=xinorm.dump();result['amplitude_input']='xi_36=0 exactly'
for name in names:
 whole=ub(ar.maximum(*[x.ab() for x in yy[name]])+Cnorm*eH[name]);mom=[]
 for j in range(3):
  val=sum((adj[n][j]*yy[name][n]/rho**n for n in range(NN)),Z);er=adje[j]*whole
  for n in range(NN):
   l=n+3;ce=(2*l+1)*mn(e0[name]*(1/q)**(l-2),eH[name]/(q*H**3)*(1/(q*H))**n);er+=adj[n][j].ab()*ce
  mom.append(add_err(val,ub(er)))
 lows=[];rhs=[]
 for j,l in enumerate([1,2]):
  er=(2*l+1)*q**(2-l)*mn(e0[name],eH[name]/H**l);low=add_err(ll[name][l],ub(er));lows.append(low);rhs.append(sigma*(low-mom[j]))
 rhs.append(mom[2]);out=[sum((ib[i][j]*rhs[j] for j in range(3)),Z) for i in range(3)]
 minabs=max(0,min(abs(out[2].lo),abs(out[2].hi))) if out[2].lo*out[2].hi>0 else 0
 lower=I(F(minabs,xinorm.hi))
 if name=='difference':assert lower.lo>I('5983').hi
 result['directions'][name]={'real_error_about_analytic_polynomial':e0[name].dump(),'analytic_error':eH[name].dump(),'whole_normalized_high_norm':whole.dump(),'complete_projected_moments':[x.dump() for x in mom],'low_normalized_rows':[x.dump() for x in lows],'hybrid_inverse_source_rhs':[x.dump() for x in rhs],'hybrid_inverse_source_output_scaled_z_and_u':[x.dump() for x in out],'necessary_relative_norm_lower_interval':lower.dump(),'complete_normalized_weighted_high_midpoint_polynomial':[x.dump() for x in yy[name]]}
 print('ACTION',name,'HIGH',whole.approx(),'SOURCE_OUTPUT',[x.approx() for x in out],'RATIO',lower.approx(),flush=True)
args.out.mkdir(parents=True,exist_ok=False);(args.out/'geometry_border_action_certificate.json').write_text(json.dumps(result,indent=2))

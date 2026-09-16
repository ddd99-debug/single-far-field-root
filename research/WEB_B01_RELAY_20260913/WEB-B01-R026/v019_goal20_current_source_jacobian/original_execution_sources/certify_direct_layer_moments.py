#!/usr/bin/env python3
"""All-degree direct regular-wave moments of the CURRENT non-spherical layer potential.
Avoids a second analytic continuation via a near observation sphere. No quadrature is used.
"""
from pathlib import Path
import importlib.util,json,argparse
R=Path('/mnt/data/round06_work/WEB_B01_RELAY_20260913/WEB-B01-R026');base=R/'v018_goal20_flux_bordered_step/inputs'
s=importlib.util.spec_from_file_location('ar',base/'interval_helpers_original.py');ar=importlib.util.module_from_spec(s);s.loader.exec_module(ar)
I,S=ar.I,ar.SCALE;iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper()
def cm(x):return ub(x.r.ab()+x.i.ab())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--field-cert',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);aa=ap.parse_args();aa.out.mkdir(parents=True,exist_ok=False)
 old=json.loads((base/'round04_certificate_original.json').read_text());co=json.loads((base/'auxiliary_constants_certificate_original.json').read_text())['constants'];can=json.loads((base/'candidate_M256_original.json').read_text());sc=json.loads(aa.field_cert.read_text())
 a,b=[iv(co[k]) for k in ('a','b')];rot=I('1.02');H=I('9.95');disk=I('.01');rlo=b-disk;rhi=b+disk
 B=ub(a+iv(old['geometry']['d0']));D=iv(old['geometry']['Dmax']);la=1/(2*a);mu=(rot+1/rot)/2
 Rp=ub(sum((I(can['unknowns'][n]).ab()*n*(n+1)/2*rot**(n-1) for n in range(1,64)),I(0)))
 inv=iv(old['geometry']['complex_boundary_inverse']);t=H*B/(rlo*rot);assert t.hi<I(1).lo
 Ccoeff=2/(1-1/rot);N=192;full=[]
 for n in range(N):
  # The Legendre coefficient of a function bounded by M on E_rot is bounded by
  # 2 sqrt(2n+1) M rot^-n/(1-rot^-1), proved by polynomial approximation and L2 orthogonality.
  J=ar.expi(B*B/(2*(2*n+3)))
  hn=ub(ar.expi(disk)*(cm(ar.pol(n,b))+disk*ar.expi(rhi)))
  aa_n=B*(n+B*B/(2*n+3))+la*B*D+n*mu*Rp
  bb_n=I(0) if n==0 else (2*n+1)/(I(2*n-1))*rot*n*Rp*((2*n-1)/I(2*n+1)).sqrt()
  bound=ub(hn*J*Ccoeff/(rlo*(2*n+1))*(I(2*n+1).sqrt())*t**n*(aa_n+bb_n))
  full.append(bound)
 # For n>=N, the normalized Hankel polynomial at real b is bounded by exp(b²/(n+1)).
 hn=ub(ar.expi(disk)*(ar.expi(b*b/(N+1))+disk*ar.expi(rhi)))
 tailbr=ub(B/2+B**3/((2*N+1)*(2*N+3))+la*B*D/(2*N+1)+mu*Rp/2+rot*Rp*N/(2*N-1))
 sqsum=ub(t**N*((2*N+1)/(1-t)**2+2*t/(1-t)**3).sqrt())
 tail=ub(hn*ar.expi(B*B/(2*(2*N+3)))*Ccoeff/rlo*tailbr*sqsum)
 per_density=ub(sum(full,I(0))+tail);per_boundary=ub(inv*per_density)
 result={'arithmetic':'512-bit outward dyadic','analytic_density_input':'same current-layer inverse on complete complex rotation strip 1.02','radial_disk':disk.dump(),'H':H.dump(),'R_max_complex':B.dump(),'Rprime_mu_bound':Rp.dump(),'normal_D_bound':D.dump(),'geometric_ratio':t.dump(),'per_density_weighted_mode_bounds':[x.dump() for x in full],'complete_mode_tail':tail.dump(),'entire_layer_map_A_H_per_rotated_density':per_density.dump(),'entire_layer_map_A_H_per_rotated_boundary_defect':per_boundary.dump(),'base_field_W_bound':ub(per_boundary*iv(old['defect']['rotated_full_inner_defect'])).dump(),'source_fields':{},'quadrature_executed':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 for name in ['b_inc','plane']:
  result['source_fields'][name]=ub(per_boundary*iv(sc[name]['inner_rotated_full_trace_upper'])).dump()
 print('DIRECT_MOMENT_OPERATOR',per_density.approx(),per_boundary.approx(),flush=True)
 print('COMPLETE_W_BOUND',iv(result['base_field_W_bound']).approx(),'TAIL',tail.approx(),flush=True)
 for name,d in result['source_fields'].items():print('SOURCE',name,iv(d).approx(),flush=True)
 (aa.out/'direct_layer_moment_certificate.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()

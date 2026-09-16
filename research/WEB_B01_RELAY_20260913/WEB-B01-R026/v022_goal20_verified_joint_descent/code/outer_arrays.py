from common import *
import argparse,time
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);assert args.out.resolve()==RUN.resolve(), 'Set GOAL20_RUN_DIR to --out'
P,CP=setup('9.92');H=I('9.92');H0=I('9.95');J=6;mat=json.loads((RUN/'material_refined.json').read_text());dat=json.loads((V/'data/generated/joint_fields.json').read_text())
def rescale(p):
 t=I(1);rat=H/H0;aa=[];err=0
 for x in p.a:
  y=I(x,raw=True)*t;mid=(y.lo+y.hi)//2;aa.append(mid);err+=max(mid-y.lo,y.hi-mid);t=t*rat
 return P(aa,err+p.e)
old={};major={}
for name in ('current','b_inc','plane'):
 dd=json.loads((D/f'run1/jac_H/{name}_assembled.json').read_text());old[name]=[CP(rescale(read_cp(x).r),rescale(read_cp(x).i)) for x in dd['arrays']];major[name]=iv(dd['major'])
assert all(len(x)==J+1 for x in old.values())
M=512;pa=[];pb=[];arr={s:[CP() for _ in range(J+1)] for s in ('V','Q')};vv=[C(*x) for x in dat['outgoing_first_geometry']];qq=[C(*x) for x in dat['outgoing_second_joint']];powq=I(1);last=None;start=time.monotonic()
for n in range(M):
 aa=ar.pol(n,a);bb=ar.pol(n,b);pa.append(aa);pb.append(bb);rat=bb/aa*q*powq
 der=rat*C(-1/b,1) if n==0 else last*(a*H/(2*n-1))*(pa[n-1]/aa)-rat*((n+1)/b)
 rad=w.radial(n,b,rat,der,J);bas=w.normalized_legendre(n)
 for name,cs in [('V',vv),('Q',qq)]:
  for j,x in enumerate(rad):
   cx=cs[n]*x;arr[name][j]=arr[name][j]+CP(bas.scale(cx.r),bas.scale(cx.i))
 last=rat;powq=powq*(q*H)
 if n%128==0:print('MODES',n,'elapsed',round(time.monotonic()-start,2),flush=True)
arr.update(old);major.update({'V':iv(mat['Vfirst_external_bound']),'Q':iv(mat['V2_external_bound'])})
dd={'H':H.dump(),'J':J,'arrays':{n:[cp_dump(x) for x in xs] for n,xs in arr.items()},'majorants':{n:x.dump() for n,x in major.items()},'majorant_radii':{'current':'.01','b_inc':'.01','plane':'.01','V':'.0001','Q':'.0001'},'inputs':{str(p.relative_to(V)):fhash(p) for p in [V/'data/generated/joint_fields.json',V/'run1/joint_material/joint_material_certificate.json']}}
(args.out/'outer_arrays.json').write_text(json.dumps(dd));print('OUTER_ARRAYS_COMPLETE',flush=True)

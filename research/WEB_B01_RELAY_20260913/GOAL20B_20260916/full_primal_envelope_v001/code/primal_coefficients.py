#!/usr/bin/env python3
"""New positive-frequency residual bands from ORIGINAL verified node intervals.

Only the fixed original J=[I;-X] and x_f are evaluated. No old root/field
solver is executed. Continuous alias, position, background and physical
transfer errors are separate and are NOT zeroed by this program.
"""
from __future__ import annotations
import argparse, hashlib, json, math, sys
from fractions import Fraction as F
from pathlib import Path
import fft_intervals as fi
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
BITS=128; SCALE=1<<BITS
VERS={'inner':'inner_phase_continuous_v001','outer':'outer_table_machine_v001'}
BANDS={'inner':(128,512),'outer':(131,896)}
CAMPAIGN='WEB-B01-GOAL20B-20260916'

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def dump(p,o):Path(p).write_text(json.dumps(o,separators=(',',':'))+'\n')
def fresh(p):
 if p.exists() and any(p.iterdir()):raise FileExistsError(p)
 p.mkdir(parents=True,exist_ok=True)
def rat(o):
 if isinstance(o,dict):return F(int(o['numerator']),int(o['denominator']))
 return F(o)
def matrix(p):
 ts=Path(p).read_text().split();m,n=map(int,ts[:2]);v=list(map(F,ts[2:]));
 if len(v)!=m*n:raise ValueError('matrix length')
 return [v[i*n:(i+1)*n] for i in range(m)]
def compress(lo,hi):
 # Input endpoints scaled2^192. Return enclosing midpoint/radius scaled2^128.
 if lo>hi:raise ValueError('reversed endpoints')
 sh=fi.BITS-BITS; m=((lo+hi)//2)//(1<<sh)
 r=max(-((-(hi-m*(1<<sh)))//(1<<sh)), -((-(m*(1<<sh)-lo))//(1<<sh)))
 assert (m-r)*(1<<sh)<=lo<=hi<=(m+r)*(1<<sh)
 return m,r

def fourier(args):
 root=args.web_root;ver=VERS[args.channel];base=root/'GOAL20B_20260916'/ver
 acpath=base/'run1/acceptance'/('inner_phase_continuous_certificate.json' if args.channel=='inner' else 'outer_table_machine_certificate.json')
 ac=load(acpath);nodefiles=ac['node_block_sha256'];values={};readhash={}
 leaf='inner_nodes.json' if args.channel=='inner' else 'table_nodes.json'
 cols=515 if args.channel=='inner' else 516
 if not 0<=args.start<args.start+args.count<=cols:raise ValueError('basis range')
 for rel,expected in nodefiles.items():
  p=base/'run1'/rel
  if sha(p)!=expected:raise ValueError('node bytes differ: '+str(p))
  d=load(p);lo,hi=d['label_range']
  if d['stored_value_bits']!=192:raise ValueError('node scale')
  if len(d['all_complete_basis_values'])!=hi-lo:raise ValueError('record length')
  for k,row in enumerate(d['all_complete_basis_values']):
   if lo+k in values:raise ValueError('duplicate label')
   if len(row)!=cols:raise ValueError('incomplete original basis')
   values[lo+k]=[[int(x) for x in a] for a in row[args.start:args.start+args.count]]
  readhash[str(p.relative_to(root))]=expected
 if args.channel=='inner':
  if set(values)!=set(range(513)):raise ValueError('missing direct inner nodes')
  for l in range(513,1024):values[l]=[fi.conj(v) for v in values[1024-l]]
 elif set(values)!=set(range(1024)):raise ValueError('missing outer nodes')
 refpath=base/'run1/fourier_000_063'/('inner_fourier.json' if args.channel=='inner' else 'outer_table_fourier.json')
 rf=load(refpath);expected=ac['fourier_block_sha256'][str(refpath.relative_to(base/'run1'))]
 if sha(refpath)!=expected:raise ValueError('twiddle reference bytes')
 tw=list(map(int,rf.get('full_twiddle_root_interval',rf.get('exact_unit_root_enclosure'))))
 # This is the SAME original exact unit-root enclosure, not a host floating root.
 lo,hi=BANDS[args.channel]; records=[]
 for k in range(args.count):
  ft=fi.fft([values[l][k] for l in range(1024)],tw)
  cr=[compress(ft[m][0],ft[m][1]) for m in range(lo,hi)]
  records.append({'basis':args.start+k,'mid':[str(a) for a,b in cr],'rad':[str(b) for a,b in cr]})
  if (k+1)%16==0:print('NEW_RESIDUAL_BAND',args.channel,args.start+k+1,flush=True)
 fresh(args.out)
 dump(args.out/'fourier_band.json',dict(campaign_id=CAMPAIGN,campaign_round=14,scope='SAVED_INTERVALS_FIXED_TRIAL_NEW_FREQUENCY_BANDS_ONLY',channel=args.channel,positive_band=[lo,hi],basis_range=[args.start,args.start+args.count],scale_bits=BITS,node_sha256=readhash,acceptance_sha256=sha(acpath),twiddle_reference_sha256=sha(refpath),root_enclosure_192=list(map(str,tw)),basis_records=records,continuous_alias_included=False,physical_transfer_included=False,new_node_evaluation=False))
 print('BLOCK_COMPLETE',args.channel,args.start,args.count,flush=True)

def assemble(args):
 root=args.web_root;lo,hi=BANDS[args.channel]
 if not lo<=args.start<args.start+args.count<=hi:raise ValueError('frequency band')
 sr=root/'WEB-B01-R026/v031_goal20_schur_feedback/run1/feedback256'
 X=matrix(sr/'schur_X.txt'); xf=[r[0] for r in matrix(sr/'schur_xf.txt')]
 if len(X)!=256 or any(len(r)!=259 for r in X) or len(xf)!=256:raise ValueError('original trial dimensions')
 # Exact decimal common denominator; no approximate matrix products.
 den=1
 for r in X:
  for x in r:den=math.lcm(den,x.denominator)
 for x in xf:den=math.lcm(den,x.denominator)
 Xi=[[int(v*den) for v in r] for r in X];xfint=[int(v*den) for v in xf]
 col_abs=[den+sum(abs(Xi[n][j]) for n in range(256)) for j in range(259)]
 W=[8]*128+[1]*128+[10**6,100,10]
 rec={};hs={}
 for p in sorted(args.fourier_root.glob(args.channel+'_fft_*/fourier_band.json')):
  d=load(p)
  if d['channel']!=args.channel or d['positive_band']!=[lo,hi] or d['scale_bits']!=BITS:raise ValueError('band binding')
  hs[str(p.relative_to(args.fourier_root))]=sha(p)
  for r in d['basis_records']:
   n=r['basis']
   if n in rec:raise ValueError('duplicate basis')
   rec[n]=(list(map(int,r['mid'])),list(map(int,r['rad'])))
 need=515 if args.channel=='inner' else 516
 if set(rec)!=set(range(need)):raise ValueError('missing Fourier basis')
 high=list(range(128,256))+list(range(384,512));low=list(range(128))+list(range(256,384))+[512,513,514]
 rows=[];sum2=F(0);sum2f=F(0);maxrad=0
 for k in range(args.start,args.start+args.count):
  i=k-lo; mids=[rec[n][0][i] for n in range(need)];rad=max(rec[n][1][i] for n in range(need));maxrad=max(maxrad,rad)
  centres=[mids[n]*den for n in low]
  for j,n in enumerate(high):
   c=mids[n]
   if c:
    xrow=Xi[j]
    centres=[v-c*x for v,x in zip(centres,xrow)]
  # one max radius is a valid outward bound for each primitive in this row
  out_m=[];out_r=[]
  for j,v in enumerate(centres):
   m=v//den;e=rad*col_abs[j]+abs(v-m*den)
   rr=-((-e)//den)
   out_m.append(m);out_r.append(rr)
  row_sum=sum(w*(abs(m)+e) for w,m,e in zip(W,out_m,out_r))
  a=F(row_sum,SCALE);sum2+=a*a
  fv=(mids[515]*den if args.channel=='outer' else 0)-sum(mids[n]*x for n,x in zip(high,xfint))
  fm=fv//den;fr=(rad*(den if args.channel=='outer' else 0)+rad*sum(abs(v) for v in xfint)+abs(fv-fm*den))
  fr=-((-fr)//den);af=F(abs(fm)+fr,SCALE);sum2f+=af*af
  rows.append({'frequency':k,'all259_mid':list(map(str,out_m)),'all259_rad':list(map(str,out_r)),'weighted_absolute_row_sum_integer':str(row_sum),'rhs_mid':str(fm),'rhs_rad':str(fr)})
 fresh(args.out)
 dump(args.out/'primal_band.json',dict(campaign_id=CAMPAIGN,campaign_round=14,channel=args.channel,frequency_range=[args.start,args.start+args.count],scale_bits=BITS,original_X_sha256=sha(sr/'schur_X.txt'),original_xf_sha256=sha(sr/'schur_xf.txt'),fourier_band_sha256=hs,all_rows=rows,primal_squared_sum={'numerator':str(sum2.numerator),'denominator':str(sum2.denominator)},rhs_squared_sum={'numerator':str(sum2f.numerator),'denominator':str(sum2f.denominator)},maximum_primitive_radius_integer=str(maxrad),interval_products='exact integer multiplication by exact saved-decimal common denominator',physical_or_continuous_claim=False))
 print('NEW_PRIMAL_BAND',args.channel,args.start,args.count,'max_radius',maxrad,flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=['fourier','assemble']);p.add_argument('--web-root',type=Path,required=True);p.add_argument('--channel',choices=list(VERS),required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--start',type=int,required=True);p.add_argument('--count',type=int,required=True);p.add_argument('--fourier-root',type=Path)
 a=p.parse_args(); {'fourier':fourier,'assemble':assemble}[a.stage](a)

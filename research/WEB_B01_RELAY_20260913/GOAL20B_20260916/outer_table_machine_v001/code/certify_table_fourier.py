#!/usr/bin/env python3
"""Complete fixed-family exact-table DFT against the original outer machine rows.
Unlike prior half-circle computations, all1024 saved table labels are evaluated directly.
"""
from common import *
import argparse
import fft_intervals as fi

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--nodes-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--start',type=int,required=True);ap.add_argument('--count',type=int,required=True);ar=ap.parse_args();outdir(ar.out)
 if not 0<=ar.start<ar.start+ar.count<=516:raise ValueError('basis range')
 p,hs=inputs(ar.web_root,['matrix','rhs','b5','b11_domain','old_data','generator']);src=load(p['b5'])['source_intervals'];a,b=[from_record(src[k]) for k in ('a','b')]
 domain=load(p['b11_domain']);q=[rat(x) for x in domain['all515_weighted_absolute_trial_coefficients']];qf=[rat(x) for x in domain['all515_xf_absolute_coefficients']]
 vals={};nh={}
 for f in sorted(ar.nodes_root.glob('nodes_*/table_nodes.json')):
  ob=load(f);nh[str(f.relative_to(ar.nodes_root))]=sha(f)
  if ob['version']!=VERSION or ob['stored_value_bits']!=192:raise ValueError('node version/encoding')
  for alias in ('b5','old_data','generator'):
   rel=str(p[alias].relative_to(ar.web_root))
   if ob['input_sha256'].get(rel)!=sha(p[alias]):raise ValueError('node actual input identity '+alias)
  lo,hi=ob['label_range']
  if len(ob['all_records'])!=hi-lo or len(ob['all_complete_basis_values'])!=hi-lo:raise ValueError('node shape')
  for j in range(lo,hi):
   if j in vals or ob['all_records'][j-lo]['label']!=j:raise ValueError('duplicate/mislabelled node')
   row=ob['all_complete_basis_values'][j-lo]
   if len(row)!=516:raise ValueError('node basis count')
   vals[j]=[[int(v) for v in a] for a in row[ar.start:ar.start+ar.count]]
 if set(vals)!=set(range(1024)):raise ValueError('incomplete1024-table coverage')
 root=list(map(int,scaled_dump(expc(-I*(b-a)/1024),192)))
 # Select original exterior rows1..258: absolute machine rows384..641.
 rows=[]
 with p['matrix'].open() as f:
  if tuple(map(int,next(f).split()))!=(771,771):raise ValueError('machine dimension')
  for k in range(642):
   line=next(f)
   if k>=384:
    row=list(map(F,line.split()))
    if len(row)!=771:raise ValueError('machine row shape')
    rows.append(row)
 rhs=rmat(p['rhs'])
 if len(rhs)!=771 or any(len(t)!=1 for t in rhs):raise ValueError('machine RHS shape')
 origcols=list(range(256))+list(range(384,640))+[768,769,770]
 sums=[F(0)]*258;sumsf=[F(0)]*258;rhs_errors=[F(0)]*258;maxerr=F(0);maxrhs=F(0);recs=[]
 for ix in range(ar.start,ar.start+ar.count):
  ff=fi.fft([vals[k][ix-ar.start] for k in range(1024)],root);co=[]
  for j in range(258):
   k=j+1;exact=rows[j][origcols[ix]] if ix<515 else rhs[384+j][0]
   lo=F(ff[k][0],fi.S)-exact;hi=F(ff[k][1],fi.S)-exact;err=max(abs(lo),abs(hi))
   if ix<515:
    sums[j]+=q[ix]*err;sumsf[j]+=qf[ix]*err;maxerr=max(maxerr,err)
   else:rhs_errors[j]=err;maxrhs=max(maxrhs,err)
   co.append([str(v) for v in ff[k]])
  recs.append({'basis':ix,'original_machine_column':origcols[ix] if ix<515 else None,'kind':'outer_operator' if ix<515 else 'recorded_negative_g_RHS','all258_complex_Fourier_intervals':co})
  if (ix+1)%16==0:print('COMPLETE_OUTER_TABLE_FOURIER',ix+1,flush=True)
 ob={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':12,'version':VERSION,'scope':'EXACT_TABLE_TO_ORIGINAL_MACHINE_FIXED_TRIAL_CHANNEL',
 'input_sha256':hs,'node_block_sha256':nh,'direct_table_labels':1024,'reflected_labels':0,'basis_range':[ar.start,ar.start+ar.count],
 'Fourier_length':1024,'stored_value_bits':192,'complex_interval_encoding':'[re_lo,re_hi,im_lo,im_hi]*2^-192',
 'exact_unit_root_enclosure':list(map(str,root)),'complete_basis_coefficient_records':recs,
 'all258_weighted_trial_error_partial_sums':[show(x) for x in sums],'all258_xf_operator_error_partial_sums':[show(x) for x in sumsf],
 'all258_recorded_RHS_error_sums':[show(x) for x in rhs_errors],
 'maximum_primitive_operator_entry_error':show(maxerr),'maximum_primitive_recorded_RHS_error':show(maxrhs),
 'infinite_high_input_sampling_claimed':False,'new_physical_zero':False}
 (ar.out/'outer_table_fourier.json').write_text(json.dumps(ob,separators=(',',':'))+'\n')
 print('BASIS_COUNT',ar.count);print('MAX_OPERATOR_ENTRY_ERROR',show(maxerr)['decimal_display']);print('MAX_RHS_ENTRY_ERROR',show(maxrhs)['decimal_display'])
if __name__=='__main__':main()

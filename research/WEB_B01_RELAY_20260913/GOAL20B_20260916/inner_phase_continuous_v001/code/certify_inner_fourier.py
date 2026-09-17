#!/usr/bin/env python3
"""Complete finite-family Fourier evaluation and direct ORIGINAL machine entry comparison.
All negative DFT frequencies participate. Only the256 testing coefficients are exported.
No statement here extends sampled evaluation to arbitrary infinite inputs.
"""
from common import *
import argparse
import fft_intervals as fi

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--nodes-root',type=Path,required=True);ap.add_argument('--bounds',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--start',type=int,required=True);ap.add_argument('--count',type=int,required=True);ar=ap.parse_args();outdir(ar.out)
 if not 0<=ar.start<ar.start+ar.count<=515:raise ValueError('basis range')
 p,hs=inputs(ar.web_root,['matrix','b5']);bd=load(ar.bounds);a=from_record(bd['source_intervals']['a']);b=from_record(bd['source_intervals']['b'])
 found={};nh={};allvals={};rec={}
 for f in sorted(ar.nodes_root.glob('nodes_*/inner_nodes.json')):
  obj=load(f)
  if obj['bounds_sha256']!=sha(ar.bounds) or obj['stored_value_bits']!=192 or obj['version']!=VERSION:raise ValueError('node evidence binding')
  lo,hi=obj['label_range'];nh[str(f.relative_to(ar.nodes_root))]=sha(f)
  if hi-lo!=len(obj['all_records']) or hi-lo!=len(obj['all_complete_basis_values']):raise ValueError('node evidence shape')
  for i in range(lo,hi):
   if i in found:raise ValueError('duplicate node label')
   if obj['all_records'][i-lo]['label']!=i:raise ValueError('record label')
   found[i]=True;rec[i]=obj['all_records'][i-lo]
   allvals[i]=[[int(x) for x in v] for v in obj['all_complete_basis_values'][i-lo][ar.start:ar.start+ar.count]]
 if set(found)!=set(range(513)):raise ValueError('need exactly0..512 direct labels')
 # New integration representatives: original0..512 and their exact reflected positions.
 # f_g has real coefficients. Original second-half positions need not agree bytewise.
 for i in range(513,1024):allvals[i]=[fi.conj(v) for v in allvals[1024-i]]
 root=[int(v) for v in scaled_dump(expc(-I*(b-a)/1024),192)]
 # Read only the actual finite matrix; all numbers treated as exact saved decimals.
 rows=[]
 with p['matrix'].open() as f:
  m,n=map(int,next(f).split())
  if (m,n)!=(771,771):raise ValueError('original matrix shape')
  for j in range(256):
   vals=list(map(F,next(f).split()))
   if len(vals)!=771:raise ValueError('matrix row')
   rows.append(vals)
 original_columns=list(range(256))+list(range(384,640))+[768,769,770]
 q=[rat(o) for o in bd['all515_weighted_absolute_trial_coefficients']];qf=[rat(o) for o in bd['all515_xf_absolute_coefficients']]
 partial=[F(0)]*256;partialf=[F(0)]*256;records=[];maxerr=F(0)
 for ix in range(ar.start,ar.start+ar.count):
  fc=fi.fft([allvals[i][ix-ar.start] for i in range(1024)],root)
  details=[]
  for k in range(256):
   exact=rows[k][original_columns[ix]];lo=F(fc[k][0],fi.S)-exact;hi=F(fc[k][1],fi.S)-exact;err=max(abs(lo),abs(hi))
   partial[k]+=q[ix]*err;partialf[k]+=qf[ix]*err;maxerr=max(maxerr,err)
   # Stored dyadic Fourier intervals plus exact decimal machine values suffice to recover every difference, without lossy displays.
   details.append([str(xx) for xx in fc[k]])
  records.append({'basis':ix,'original_machine_column':original_columns[ix],'all256_complex_Fourier_intervals':details})
  if (ix+1)%8==0:print('FULL_INNER_FOURIER_BASIS',ix+1,flush=True)
 out={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':11,'version':VERSION,'scope':'FIXED_FAMILY_ORIGINAL_INNER_MACHINE_ENTRY_COMPARISON',
 'input_sha256':hs,'bounds_sha256':sha(ar.bounds),'node_block_sha256':nh,'direct_labels':513,'reflected_labels':511,
 'node_representatives':'saved labels0..512 plus exact reflections; all continuous-root position errors paid separately',
 'basis_range':[ar.start,ar.start+ar.count],'Fourier_length':1024,'stored_value_bits':192,'full_twiddle_root_interval':list(map(str,root)),
 'complex_interval_encoding':'[re_lo,re_hi,im_lo,im_hi] times2^-192','complete_basis_coefficient_records':records,
 'all256_weighted_trial_coefficient_difference_partial_sums':[show(x) for x in partial],
 'all256_xf_coefficient_difference_partial_sums':[show(x) for x in partialf],
 'max_retained_primitive_real_entry_error':show(maxerr),'machine_data_only_precision_claim':False,'infinite_sampled_extension_claimed':False}
 (ar.out/'inner_fourier.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
 print('FULL_PRIMITIVE_MACHINE_ERROR',show(maxerr)['decimal_display']);print('BASIS_COUNT',ar.count)
if __name__=='__main__':main()

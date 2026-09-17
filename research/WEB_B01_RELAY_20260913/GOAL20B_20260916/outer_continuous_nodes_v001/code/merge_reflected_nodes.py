#!/usr/bin/env python3
"""Assemble all 1024 labels from 513 certified labels and exact Schwarz symmetry."""
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,json,sys
from dyadic import R,C,from_record,rat
from certify_outer_nodes import cmat,show,sha,upper
sys.set_int_max_str_digits(0)
def loadc(x):return C(from_record(x['real']),from_record(x['imag']))
def main():
 p=argparse.ArgumentParser();p.add_argument('--web-root',type=Path,required=True);p.add_argument('--blocks',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 base=Path(__file__).resolve().parents[1];spec=json.loads((base/'INPUT_FILES.json').read_text());paths={}
 for row in spec['files']:
  q=a.web_root/row['web_relative_path']
  if sha(q)!=row['sha256'] or q.stat().st_size!=row['bytes']:raise ValueError('input changed')
  paths[row['alias']]=q
 nodes,data=cmat(paths['old_nodes']),cmat(paths['old_data']);found={};bb={};reference=None
 for f in sorted(a.blocks.glob('*.json')):
  o=json.loads(f.read_text())
  if not o['all_listed_gates_pass']:raise ValueError('unaccepted block')
  if reference is None:reference=o
  if o['input_sha256']!=reference['input_sha256'] or o['global_bounds']!=reference['global_bounds']:raise ValueError('inconsistent block')
  bb[f.name]=sha(f)
  for rec in o['all_nodes']:
   i=rec['node']
   if i in found:raise ValueError('overlap '+str(i))
   found[i]=rec
 if sorted(found)!=list(range(513)):raise ValueError('direct nodes must exactly be 0..512')
 result=[]
 for i in range(1024):
  if i<=512:
   q=dict(found[i]);q['method']='DIRECT_FULL_FUNCTION_AND_REMAINDER_EVALUATION';q['direct_node']=i
  else:
   j=1024-i;parent=found[j];d=parent['exact_projected_root_data_enclosures'];ex={k:loadc(v).conj() for k,v in d.items()}
   ew=upper(rat(parent['root_w_error_upper'])+(nodes[i][1]-nodes[j][1].conj()).upperabs())
   er=upper(rat(parent['root_radial_error_upper'])+(nodes[i][0]-nodes[j][0].conj()).upperabs())
   dif={k:upper((ex[k]-data[i][col]).upperabs()) for k,col in [('m',2),('d',3),('hc',4),('mr',5),('transport',6),('g',7)]}
   q={'node':i,'method':'EXACT_SCHWARZ_REFLECTION_WITH_SAVED_NODE_ASYMMETRY_INCLUDED','direct_node':j,'exact_unit_phase_enclosure':loadc(parent['exact_unit_phase_enclosure']).conj().dump(),'root_w_error_upper':show(ew),'root_radial_error_upper':show(er),'exact_projected_root_data_enclosures':{k:v.dump() for k,v in ex.items()},'saved_background_data_error_upper':{k:show(v) for k,v in dif.items()},'saved_R_reflection_defect':show((nodes[i][0]-nodes[j][0].conj()).upperabs()),'saved_w_reflection_defect':show((nodes[i][1]-nodes[j][1].conj()).upperabs())}
  result.append(q)
 maxima={'root_w':max(rat(x['root_w_error_upper']) for x in result),'root_radius':max(rat(x['root_radial_error_upper']) for x in result)}
 errors={k:max(rat(x['saved_background_data_error_upper'][k]) for x in result) for k in ['m','d','hc','mr','transport','g']}
 gates={'all1024_labels_covered_once':len(result)==1024,'all_exact_projected_root_residual_enclosures_include_zero':all(all(int(x['exact_projected_root_data_enclosures']['projected_residual'][c]['lo_integer'])<=0<=int(x['exact_projected_root_data_enclosures']['projected_residual'][c]['hi_integer']) for c in ['real','imag']) for x in result),'node_w_error_below_1e_minus30':maxima['root_w']<F('1e-30'),'node_radius_error_below_1e_minus30':maxima['root_radius']<F('1e-30')}
 if not all(gates.values()):raise ValueError('node acceptance failed')
 out={'campaign_id':reference['campaign_id'],'campaign_round':6,'version':reference['version'],'scope':'PROJECTED_BACKGROUND_ROOT_NODES_AND_DATA_NOT_COMPLEX_ZERO','input_sha256':reference['input_sha256'],'direct_block_sha256':bb,'direct_evaluations':513,'reflected_labels':511,'all_original_labels':1024,'global_bounds':reference['global_bounds'],'node_coordinate_bounds':{k:show(v) for k,v in maxima.items()},'background_data_error_bounds':{k:show(v) for k,v in errors.items()},'all_nodes':result,'strict_gates':gates,'old_scalar_data_errors_are_upper_bounds_not_nonzero_lower_bounds':True,'true_physical_endpoint_updated':False,'continuous_quadrature_error_certified':False,'physical_Schur_inverse':False,'new_F_zero':False,'publish_status':'PUBLISH_PENDING','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 a.out.mkdir(parents=True,exist_ok=True);(a.out/'all_outer_nodes.json').write_text(json.dumps(out,indent=2)+'\n')
 for k,v in maxima.items():print(k,show(v)['decimal_display'])
 for k,v in errors.items():print(k,show(v)['decimal_display'])
 print('513_DIRECT_511_REFLECTED_ALL_1024_LABELS_NO_NEW_PHYSICAL_ZERO')
if __name__=='__main__':main()

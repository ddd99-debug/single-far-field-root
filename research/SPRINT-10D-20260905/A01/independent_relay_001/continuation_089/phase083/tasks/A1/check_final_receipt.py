"""Check every selected displayed outer bound against its exact dyadic endpoints."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,datetime
p=Path(__file__).resolve().parent
physical=p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json';angular=p/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json'
r=json.loads(physical.read_text());a=json.loads(angular.read_text())
def endpoints(d):return F(int(d['lo_num']),2**d['denominator_power_two']),F(int(d['hi_num']),2**d['denominator_power_two'])
claims={'R_current':('181.53871580','181.53873368'),'R_updated':('180.21723578','180.21745610'),'Jnorm':('19.16364653','19.17497249'),'Cnorm':('10.86629599','10.87195897'),'linear_residual_norm':('181.10066210','181.11200594'),'slope_Re_RJ':('-263.16161349','-261.10517178'),'finite_nonlinear_remainder_norm':('2.53149140','2.54305556')}
for name,(lo,hi) in claims.items():
    x,y=endpoints(r[name]);assert F(lo)<x<=y<F(hi),(name,x,y)
for name,bound in [('actual_ratio_upper','0.992721885'),('total_J_point_error','0.001597497'),('total_C_point_error','0.000798749')]:assert endpoints(r[name])[1]<F(bound)
for row,lo,hi,tail in zip(a['records'],['553.5448','261.3989'],['557.6945','263.4737'],['0.000123712','0.000061856']):
    x,y=endpoints(row['actual_H2_norm']);assert F(lo)<x<=y<F(hi)
    cut=next(x for x in row['tails'] if x['global_angular_cutoff']==128)
    assert endpoints(cut['actual_tail_upper'])[1]<F(tail)
assert r['strict_actual_decrease'] and r['strict_first_order_descent']
o=json.loads((p/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json').read_text());assert o['both_intervals_strictly_negative']
files=[p/'SELECTED_FOUNDATION.md',p/'FINAL_DEPARTURE_PROOF.md',p/'MINIMAL_WIDTH4_INPUT.json',physical,angular,p/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json']
receipt={'verdict':'CHECKPOINT','original_target':'UNRESOLVED','completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'no_pending_author_computation':True,'minimal_rerun_complete':True,'all_stated_mathematical_outer_enclosures_unchanged':True,'exact_rational_bound_checks_pass':True,'author_only':'Independent final acceptance and root adjudication are separate.','first_open_arrow':'Uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder throughout a nondegenerate neighborhood.','hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in files}}
(p/'FINAL_RECEIPT.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(json.dumps(receipt,indent=2))

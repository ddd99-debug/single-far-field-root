const fs=require('fs'),crypto=require('crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex'),read=p=>fs.readFileSync(p,'utf8');
const dir='results/c150/review_003',acc=JSON.parse(read(dir+'/ACCEPTANCE.json')),at=new Date().toISOString();
const checks=[['STATEMENT.md',acc.frozen_statement_sha256],['PROOF.md',acc.frozen_proof_sha256],['REQUEST.json',acc.request_sha256],['ACTUAL_RESPONSE.json',acc.actual_response_sha256]].map(([name,expected])=>{const hash=sha(fs.readFileSync(dir+'/'+name));return{name,sha256:hash,match:hash===expected};});
if(checks.some(c=>!c.match))throw Error('Review003 exact-byte binding failed');
fs.writeFileSync('results/c150/REVIEW003_RETURN_BYTE_CHECK.json',JSON.stringify({utc:at,scope:'Byte binding only; no re-verification',checks},null,2)+'\n');
const rp='results/c150/READ_SCOPE.json',r=JSON.parse(read(rp));
for(const p of [dir+'/ACTUAL_RESPONSE.json',dir+'/NATIVE_RETURN_BINDING.json',dir+'/ACCEPTANCE.json','data/c150.refs/COORDINATOR_SMOOTH_MISSING_LEAF_TEST_010.md']){const b=fs.readFileSync(p);r.additional=r.additional.filter(e=>e.path!==p);r.additional.push({path:p,bytes:b.length,sha256:sha(b),read:'FULL',scope:p.includes('TEST_010')?'Exact mechanism test only; no original Q-zero or physical counterexample':'Actual response and exact acceptance scope'});}
r.updated_utc=at;fs.writeFileSync(rp,JSON.stringify(r,null,2)+'\n');
const lp='results/c150/CYCLE_AND_BRANCH_LEDGER.json',l=JSON.parse(read(lp));
l.accepted_source_scope=['R: whole-M physical lift and preendpoint Q-open zero labels','G: Pa!=0 seeds including chi=0','H: Pa=0,chi!=0 seeds, all finite contact orders and no Pb condition','F: aligned folds with strict corrected Schur test','X: all original-quartic aligned endpoints with Paa=0','E/L: finite aligned set and compact same-leaf K_E covers for E subset M_paid'];
l.first_open_arrow='Actual ambient seed or exact physical exclusion at required aligned folds with |1-A*(Pss-Pas^2/Paa)/Pb|<=1';
l.root_types.find(x=>x.id==='physical_tau_polynomial').unpaid=l.first_open_arrow;
l.accepted_history='C149 original C0!=0 short carrying history only; C150 reviews001/002/003 add exactly R/G/H/F/X/E and compact source consequences';
l.author_aligned_work=['NONSTRICT_FOLD_AXIS_ELIMINATION.md','NONSTRICT_FOLD_BALANCED_DIRECTION_REDUCTION.md','ALIGNED_JOINT_FOLD_OPERATOR.md','ALIGNED_ENDPOINT_RAMIFIED_SMOOTH_DESCENT.md'];
l.review_003={run:acc.native_run_id,status:'RETHLAS_VERIFIED',scope:acc.accepted_scope,excluded:acc.excluded_scope};
fs.writeFileSync(lp,JSON.stringify(l,null,2)+'\n');
const dp='results/c150/STATE_DELTA.json',d=JSON.parse(read(dp));
d.updated_utc=at;d.accepted_reviews=d.accepted_reviews.filter(x=>x.id!=='review_003');d.accepted_reviews.push({id:'review_003',run:acc.native_run_id,scope:acc.accepted_scope});
d.review_003={status:'RETHLAS_VERIFIED',statement_sha256:acc.frozen_statement_sha256,proof_sha256:acc.frozen_proof_sha256,scope:acc.accepted_scope,excluded:acc.excluded_scope};
d.new_actual_source_information='Actual ambient seeds at all nonaligned physical endpoints, aligned strict folds, and all higher aligned contacts; finite possible residual feet; compatible compact K_E cover within M_paid';
d.first_open_arrow=l.first_open_arrow;d.author_only=l.author_aligned_work;
d.diagnostic_failure='PDE, smooth endpoint and compatible neighboring-foot charts together do not fill an exceptional leaf without actual Q-zero input or a paid Hartogs circle/core (notes009/010).';
fs.writeFileSync(dp,JSON.stringify(d,null,2)+'\n');
const ap='results/c150/ACCEPTED_SCOPE_MAP.md';let a=read(ap);a=a.slice(0,a.indexOf('## Later author work'));
a+='## C150 review_003 actual independent acceptance\n\nNative run '+acc.native_run_id+' returned correct at 11:33:33Z with empty critical_errors and gaps. Its complete actual response and binding were read. Statement SHA256 '+acc.frozen_statement_sha256+' and proof SHA256 '+acc.frozen_proof_sha256+' match the frozen bytes.\n\nAccepted F supplies the full actual seed at aligned folds satisfying |1-A*(P_ss-P_as^2/P_aa)/P_b|>1. Accepted X supplies all original-quartic aligned higher contacts P_aa=0, using the proved nonzero mixed derivative. Accepted E proves the finite possible aligned point/foot set and, with the exact same-leaf construction, finite compatible K_E coverage for compact E contained in M_paid. The full circle, nonempty core, finite budgets and actual open overlaps are included.\n\nExcluded: aligned non-strict folds, M_paid=M, whole K_M, new Xi connection/carrying, useful middle, T_QN and general CB. The only accepted carrying history is still the original C149 C0!=0 short history.\n\n## Later author work\n\nThe axial exclusion and balanced-direction reduction are later author results; neither inherits review003. Model smooth descent, the joint operator and coordinator countertests also remain diagnostic author work. The first open source arrow is an actual seed or exact physical exclusion at the remaining aligned non-strict folds. Backend attestation remains UNKNOWN; no Lean or terminal claim is made.\n';
fs.writeFileSync(ap,a);
for(const name of ['SEED_ATLAS.md','HARTOGS_OR_ENDPOINT_OBSTRUCTION.md','CARRYING_CLASS_TRANSPORT.md']){
 const p='results/c150/'+name;
 const note='> Live update '+at+': review003 F/X/E is independently accepted at its exact frozen scope. The paid source classes now include nonaligned endpoints, aligned strict folds using the full Schur correction, and all aligned higher contacts. Only aligned non-strict folds remain unpaid among these endpoint classes. Compact K_E is paid within M_paid; whole M/K_M and every new Xi/carrying/middle assertion remain unresolved. Historical stages below retain their original scopes.\n\n';
 fs.writeFileSync(p,note+read(p));
}
fs.appendFileSync('memory/c150/events.jsonl',JSON.stringify({utc:at,event:'REVIEW003_ACTUAL_ACCEPTANCE_CONSUMED',run:acc.native_run_id,scope:acc.accepted_scope,excluded:acc.excluded_scope,checks,post_freeze_drafts_inherit:false})+'\n');
console.log(JSON.stringify({updated:true,checks,frozen_packets_modified:false}));

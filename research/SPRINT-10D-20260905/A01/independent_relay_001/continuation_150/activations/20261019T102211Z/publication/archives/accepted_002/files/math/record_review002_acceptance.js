const fs=require('fs'),crypto=require('crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const dir='results/c150/review_002',a=JSON.parse(fs.readFileSync(dir+'/ACCEPTANCE.json','utf8'));
const checks=[['STATEMENT.md',a.frozen_statement_sha256],['PROOF.md',a.frozen_proof_sha256],['REQUEST.json',a.request_sha256],['ACTUAL_RESPONSE.json',a.actual_response_sha256]].map(([name,expected])=>{const hash=sha(fs.readFileSync(dir+'/'+name));return {name,sha256:hash,match:hash===expected};});
if(checks.some(x=>!x.match))throw Error('Frozen review002 binding mismatch');
const now=new Date().toISOString();
fs.writeFileSync('results/c150/REVIEW002_RETURN_BYTE_CHECK.json',JSON.stringify({at:now,scope:'Byte binding only',checks},null,2)+'\n');
const rpath='results/c150/READ_SCOPE.json',r=JSON.parse(fs.readFileSync(rpath,'utf8'));
for(const path of [dir+'/ACTUAL_RESPONSE.json',dir+'/NATIVE_RETURN_BINDING.json',dir+'/ACCEPTANCE.json','data/c150.refs/COORDINATOR_ALIGNED_BUDGET_TEST_007.md','results/c150/coordinator/ALIGNED_CURVATURE_CERTIFICATE_002.md','.agents/skills/construct-toy-examples/SKILL.md']){const b=fs.readFileSync(path);r.additional.push({path,bytes:b.length,sha256:sha(b),read:'FULL',scope:path.includes('CURVATURE')?'Markdown mathematical statement only; exact program and JSON not rerun or independently consumed':'Exact displayed text'});}
for(const id of ['DERIVATION_004_FULL_ATLAS_TEST_OF_CARRYING_FACE','DERIVATION_005_ORIGINAL_WITNESS_COMPARISON']){const d=r.restored_dependencies.find(x=>x.id===id);d.mathematical_read='FULL';d.consumed='Source-payment and retained-Xi tests only; author research, no inherited verdict.';}
r.updated_utc=now;fs.writeFileSync(rpath,JSON.stringify(r,null,2)+'\n');
const lp='results/c150/CYCLE_AND_BRANCH_LEDGER.json',l=JSON.parse(fs.readFileSync(lp,'utf8'));
l.new_author_candidate.status='RETHLAS_VERIFIED review_002 H/L_H exact frozen scope';
l.accepted_source_scope=['R whole-M physical root lift and preendpoint Q-open zero labels','G Pa!=0 seeds including chi=0','H Pa=0,chi!=0 seeds, contact 2/3/4, no Pb assumption','L/L_H compact same-leaf and compact E subset M_seed K_E cover'];
l.root_types.find(x=>x.id==='physical_tau_polynomial').unpaid='endpoint ambient seed if Pa=chi=0';
l.first_open_arrow='actual ambient seed at every required original aligned residual endpoint Pa=chi=0';
l.author_aligned_work=['ALIGNED_STRICT_FOLD_CORRIDOR.md','ALIGNED_FINITE_RESIDUAL_SET.md','ALIGNED_JOINT_FOLD_OPERATOR.md'];
fs.writeFileSync(lp,JSON.stringify(l,null,2)+'\n');
const delta={problem_id:'c150',updated_utc:now,round_status:'ACTIVE',RH_MODE:'RETHLAS_ONLY',backend_attestation:'UNKNOWN',T0:'2026-10-19T10:22:11Z',hard_end:'2026-10-19T20:22:11Z',accepted_reviews:[{id:'review_001',run:'20261019T105038Z_28bdc16d1b91',scope:'R/G/L exact frozen scope'},{id:'review_002',run:a.native_run_id,scope:a.accepted_scope}],new_actual_source_information:'Full-field seeds at all physically labelled nonaligned endpoints, including Pa=0,chi!=0; compact K_E covers for compact E subset M_seed',whole_M_seed_closure:false,whole_K_M:false,new_Xi_connection:false,new_carrying_interval:false,new_middle:false,T_QN:'UNRESOLVED',general_CB:'UNRESOLVED',first_open_arrow:l.first_open_arrow,author_only:l.author_aligned_work,frozen_packets_modified:false,canonical_changed:false,verifier_submitted_by_author:false};
fs.writeFileSync('results/c150/STATE_DELTA.json',JSON.stringify(delta,null,2)+'\n');
fs.appendFileSync('memory/c150/events.jsonl',JSON.stringify({utc:now,event:'REVIEW002_ACTUAL_ACCEPTANCE_CONSUMED',run:a.native_run_id,scope:a.accepted_scope,excluded:a.excluded_scope,frozen_binding_checks:checks})+'\n');
console.log(JSON.stringify({updated:true,checks}));

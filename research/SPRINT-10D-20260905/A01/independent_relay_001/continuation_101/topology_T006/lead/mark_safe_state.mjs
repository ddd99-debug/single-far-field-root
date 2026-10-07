import fs from 'node:fs';
import path from 'node:path';
const stage=path.resolve('results/c018_topology/T006');
const read=p=>JSON.parse(fs.readFileSync(path.join(stage,p),'utf8'));
const i=read('evidence/FINAL_INTEGRITY.json'),r=read('evidence/FINAL_REVIEW_INTEGRITY.json'),v=read('verification01/FINAL_BINDING.json');
for(const key of ['old_unchanged','all_freezes_unchanged','mathematical_alias_byte_exact','c095_bytes_unchanged','initial_inputs_unchanged','task_unchanged','unified_boundary_unchanged'])if(i[key]!==true)throw Error('integrity '+key);
if(r.review_checks.some(x=>!x.all_match)||r.R2_original_and_copy_checks.some(x=>!x.original_unchanged||!x.stage_copy_unchanged))throw Error('review integrity');
if(v.literal_service_verdict!=='correct'||v.actual_service_pending!==0||!v.exact_request_matches_frozen_bytes.statement||!v.exact_request_matches_frozen_bytes.proof)throw Error('service gate');
for(const file of ['AUTHOR_A_CLOSE.json','AUTHOR_B_CLOSE.json','AUTHOR_C_CLOSE.json','REVIEW_R1_CLOSE.json','REVIEW_R2_CLOSE.json']){
 const c=read('evidence/'+file),response=c.return??c.response;
 if(!response?.previous_status?.completed)throw Error('closure receipt '+file);
}
const s=read('STATE_DELTA.json');if(s.owned_requests_pending!==0||s.verification_service_pending!==0)throw Error('pending requests');
s.runtime_state='MATH_COMPLETE_SAFE_FOR_ROOT_PAUSE';s.safe_to_pause=true;s.final_integrity='evidence/FINAL_INTEGRITY.json';s.final_review_integrity='evidence/FINAL_REVIEW_INTEGRITY.json';s.ready_state_utc=new Date().toISOString();
fs.writeFileSync(path.join(stage,'STATE_DELTA.json'),JSON.stringify(s,null,2)+'\n');
console.log(JSON.stringify({safe_math_state:true,all_five_close_receipts_checked:true,owned_pending:0,goal_status:'Not attested; root-owned',remaining:'Checksums and FINAL_READY only'}));

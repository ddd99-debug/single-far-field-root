import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const b='results/c018_topology/T004',sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const read=p=>fs.readFileSync(p),json=p=>JSON.parse(read(p));
if(fs.existsSync(b+'/FINAL_READY.json'))throw Error('readiness already exists; never overwrite');
const registry=json(b+'/ROLE_REGISTRY.json'),delta=json(b+'/STATE_DELTA.json');
if(registry.roles.length!==5||registry.roles.some(x=>x.status!=='RETURNED_AND_CLOSED'))throw Error('all five exact roles must really be closed first');
if(delta.phase!=='SAFE_FINITE_BOUNDARY'||delta.owned_pending_requests.length||delta.fresh_service_requests!==0||delta.nonauthors_closed!==2)throw Error('runtime is not a safe recorded boundary');
const check=json(b+'/evidence/FINAL_BYTE_CHECK.json');
if(!check.old_protected_all_match||!check.input_and_prior_scope_all_match||!check.task.ok||!check.packet_all_match)throw Error('byte guard failed');
const reviewCheck=json(b+'/evidence/FINAL_REVIEW_BINDINGS_CHECK.json');
if(!reviewCheck.all_match)throw Error('final review binding check failed');
const reports=['reviews/R1/REPORT.md','reviews/R2/REPORT.md'].map(p=>({path:p,bytes:read(b+'/'+p).length,sha256:sha(read(b+'/'+p))}));
for(const r of registry.roles)if(!fs.existsSync(b+'/evidence/CLOSE_'+(r.kind==='AUTHOR'?'AUTHOR_':'REVIEWER_')+r.role+'.json'))throw Error('missing actual close receipt '+r.role);
const manifest=read(b+'/review_packet01/MANIFEST.json');
if(sha(manifest)!=='168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f')throw Error('original review packet changed');
function walk(p){return fs.readdirSync(p,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(p+'/'+e.name):[p+'/'+e.name]);}
const files=walk(b).filter(p=>!p.endsWith('/CHECKSUMS.sha256')||p!==b+'/CHECKSUMS.sha256').filter(p=>p!==b+'/FINAL_READY.json'&&p!==b+'/ARTIFACT_INVENTORY.json');
const inventory=files.sort().map(p=>{const v=read(p);return{path:p.slice(b.length+1),bytes:v.length,sha256:sha(v),archive_scope:p.includes('/downloads/')?'LOCAL_ONLY_PUBLIC_SOURCE':p.endsWith('.jsonl')?'ORIGINAL_LOCAL_STREAM_SEE_MATHEMATICAL_ALIASES':'ROOT_GUARDED_CURATOR_DECIDES'};});
fs.writeFileSync(b+'/ARTIFACT_INVENTORY.json',JSON.stringify({utc:new Date().toISOString(),scope:'local full evidence inventory, not a publication action',excluded_from_this_inventory:['ARTIFACT_INVENTORY.json','CHECKSUMS.sha256','FINAL_READY.json'],files:inventory},null,2)+'\n',{flag:'wx'});
const checksumFiles=[...files,b+'/ARTIFACT_INVENTORY.json'].sort();
const checksums=checksumFiles.map(p=>sha(read(p))+'  '+p.slice(b.length+1)).join('\n')+'\n';
fs.writeFileSync(b+'/CHECKSUMS.sha256',checksums,{flag:'wx'});
const ready={stage:'C099',problem_id:'c018_topology/T004',ready:true,ready_for_supported_root_pause:true,created_utc:new Date().toISOString(),same_native_context:'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',same_existing_topology_goal:true,goal_id:'ROOT_OWNED_NOT_QUERIED',goal_actions_by_math_roles:'NONE',goal_pause_status:'ROOT_TO_PERFORM_AND_READ_BACK',terminal_verdict:'CHECKPOINT',terminal_contribution:'NO_NEW_TERMINAL_BRIDGE',CB:'UNRESOLVED',SC:'UNRESOLVED',authors_returned_closed:3,nonauthors_returned_closed:2,owned_pending_requests:[],owned_running_computations:[],hidden_upstream_queues:'UNKNOWN',fresh_service_status:'NOT_SUBMITTED',fresh_service_actual_requests:0,formalization:'NOT_FORMALIZED',model_requested:'gpt-6-astra',reasoning_effort_requested:'ultra',backend_execution_identity:'UNKNOWN',public_papers_and_complete_extracts:'LOCAL_ONLY',archive_owner:'outer root; no publication by mathematical roles',automatic_C100:false,first_open_arrow:delta.first_open_arrow,next_decision_only:delta.next_decision_only,review_reports:reports,review_addenda:reviewCheck.addenda.map(x=>({role:x.role,path:x.path,sha256:x.sha256})),original_review_manifest_sha256:sha(manifest),clarification_manifest_sha256:reviewCheck.clarification_manifest_sha256,checksums_path:'CHECKSUMS.sha256',checksums_sha256:sha(Buffer.from(checksums)),checksum_scope:'all listed local artifacts; excludes CHECKSUMS.sha256 itself and this FINAL_READY.json to avoid a cycle; publication filtering is root-owned',result_sha256:sha(read(b+'/RESULT.md')),state_delta_sha256:sha(read(b+'/STATE_DELTA.json')),final_byte_check_sha256:sha(read(b+'/evidence/FINAL_BYTE_CHECK.json'))};
// This MUST be the last filesystem mutation of this script. All work/roles are already closed.
fs.writeFileSync(b+'/FINAL_READY.json',JSON.stringify(ready,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({ready_path:b+'/FINAL_READY.json',ready_sha256:sha(read(b+'/FINAL_READY.json')),files_checksummed:checksumFiles.length,checksums_sha256:ready.checksums_sha256,terminal_verdict:ready.terminal_verdict,contribution:ready.terminal_contribution}));

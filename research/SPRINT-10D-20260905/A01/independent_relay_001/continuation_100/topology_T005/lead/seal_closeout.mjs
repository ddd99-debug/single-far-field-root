import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base='results/c018_topology/T005';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const hash=p=>sha(fs.readFileSync(p));
function put(n,v){fs.writeFileSync(base+'/'+n,typeof v==='string'?v:JSON.stringify(v,null,2)+'\n',{flag:'wx'});}
if(fs.existsSync(base+'/FINAL_READY.json')||fs.existsSync(base+'/CHECKSUMS.sha256'))throw Error('Preserve existing seal');
const integrity=JSON.parse(fs.readFileSync(base+'/evidence/FINAL_INTEGRITY.json'));
if(integrity.status!=='PASS')throw Error('Integrity not passed');
const state=JSON.parse(fs.readFileSync(base+'/STATE_DELTA.json'));
if(state.service.requests!==0||state.owned_pending_requests.length||state.roles.length!==5)throw Error('Unsafe request state');
for(const r of state.roles){const c=JSON.parse(fs.readFileSync(base+'/'+r.close_receipt)),v=c.response??c.actual_result??c.result;if(!Object.hasOwn(v?.previous_status??{},'completed'))throw Error('Unclosed role '+r.role);}
for(const f of integrity.frozen){if(hash(f.manifest)!==f.sha256)throw Error('Frozen manifest changed');for(const x of f.checks){if(hash(path.join(path.dirname(f.manifest),x.path))!==x.sha256)throw Error('Frozen payload changed '+x.path);}}
for(const f of integrity.mathematical_aliases)if(hash(base+'/'+f.path)!==f.sha256)throw Error('Mathematical alias changed');
function list(dir){const out=[];for(const n of fs.readdirSync(dir).sort()){const p=path.join(dir,n),s=fs.lstatSync(p);if(s.isSymbolicLink())throw Error('Unexpected symlink');if(s.isDirectory())out.push(...list(p));else out.push(p.replaceAll('\\','/'));}return out;}
const localOnly=list(base).filter(p=>p.includes('/downloads/')||p.endsWith('.pdf')).map(p=>({path:p,bytes:fs.statSync(p).size,sha256:hash(p),classification:'LOCAL_ONLY_PUBLIC_SOURCE_OR_DOWNLOAD_RECORD'}));
put('ARCHIVE_SCOPE.json',{utc:new Date().toISOString(),owner:'root',archive_actions_by_math_role:0,public_full_sources:localOnly,mathematical_output_aliases:'mathematical_outputs/ALIAS_BINDINGS.json',raw_private_stream_aliases:0,notes:['All full downloaded public papers/extractions and copies remain LOCAL_ONLY.','This is a packaging scope index, not an archive or upload command.','CHECKSUMS.sha256 is local integrity over current result files; curated archive has its own root-owned guard and readback.']});
put('REQUEST_STATE.json',{utc:new Date().toISOString(),stage:'C100',owned_roles:state.roles.map(r=>({role:r.role,id:r.id,status:r.status,close_receipt:r.close_receipt})),all_owned_roles_returned_and_closed:true,pending_children:[],pending_service_requests:[],known_running_background_shell_sessions:[],verify_proof_service:state.service,final_bookkeeping:'Synchronous seal command; no ongoing mathematical, child or external request. Native lead turn returns normally after readback.',upstream_hidden_queues:'UNKNOWN',goal_action:'NONE',same_goal_owner:'root',automatic_C101:false});
const exclusions=['CHECKSUMS.sha256','FINAL_READY.json','evidence/SEAL_RETURN.json'];
const files=list(base).filter(p=>!exclusions.includes(p.slice(base.length+1))).map(p=>({path:p.slice(base.length+1),bytes:fs.statSync(p).size,sha256:hash(p)}));
put('CHECKSUMS.sha256',files.map(f=>f.sha256+'  '+f.path).join('\n')+'\n');
for(const f of files)if(hash(base+'/'+f.path)!==f.sha256)throw Error('Readback mismatch '+f.path);
const ready={utc:new Date().toISOString(),stage:'C100',problem_id:'c018_topology/T005',native_thread:'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',same_goal:true,ready:true,safe_to_pause:true,readiness_scope:'Mathematical work and owned requests safely complete at researched boundary; root alone performs supported same-Goal pause/readback.',terminal_verdict:'CHECKPOINT',contribution:'NO_NEW_TERMINAL_BRIDGE',CB:'UNRESOLVED',SC:'UNRESOLVED',selected_object:'review_packet01',independent_nonauthor_reviews:2,all_five_owned_children_returned_and_closed:true,pending_owned_requests:[],verifier:'NOT_SUBMITTED',actual_verifier_requests:0,formalization:'NOT_FORMALIZED',first_open_arrow:state.first_open_arrow,next_decision:state.next_decision,integrity:{path:'evidence/FINAL_INTEGRITY.json',sha256:hash(base+'/evidence/FINAL_INTEGRITY.json'),old_files_unchanged:1492,initial_pins_unchanged:38,packet_payload_unchanged:64,all_review_bindings_match:true},checksum_manifest:{path:'CHECKSUMS.sha256',sha256:hash(base+'/CHECKSUMS.sha256'),entries:files.length,exclusions},result_sha256:hash(base+'/RESULT.md'),state_delta_sha256:hash(base+'/STATE_DELTA.json'),goal_action_by_math_role:false,goal_pause_status:'NOT_CLAIMED_ROOT_ACTION_PENDING',archive_status:'NOT_PERFORMED_BY_MATH_ROLE_ROOT_OWNS',backend:'UNKNOWN',upstream_queues:'UNKNOWN',automatic_C101:false};
put('FINAL_READY.json',ready);
const readback=JSON.parse(fs.readFileSync(base+'/FINAL_READY.json'));
if(!readback.ready||hash(base+'/CHECKSUMS.sha256')!==readback.checksum_manifest.sha256)throw Error('Readiness readback failed');
console.log(JSON.stringify({status:'READY',path:base+'/FINAL_READY.json',ready_sha256:hash(base+'/FINAL_READY.json'),manifest_entries:files.length,manifest_sha256:readback.checksum_manifest.sha256,public_local_only_files:localOnly.length,all_roles_closed:true,owned_pending_requests:0,goal_pause_not_performed:true}));

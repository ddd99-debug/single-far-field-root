// Operational final seal only. Execute once from the generation workspace.
// No mathematical replay, Goal, Git, network, configuration or service action.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),rel='results/c018_topology/T010',stage=path.resolve(root,rel);
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(path.join(root,p));
const hash=p=>sha(read(p));
const json=p=>JSON.parse(read(p).toString('utf8').replace(/^\uFEFF/,''));
const now=new Date().toISOString();
function write(p,b,exclusive=true){const full=path.resolve(root,p);if(!full.startsWith(stage+path.sep))throw Error('Write outside stage');fs.writeFileSync(full,typeof b==='string'||Buffer.isBuffer(b)?b:JSON.stringify(b,null,2)+'\n',{flag:exclusive?'wx':'w'});}
function walk(dir){return fs.readdirSync(path.join(root,dir),{withFileTypes:true}).flatMap(e=>{if(e.isSymbolicLink())throw Error('Unexpected symbolic link');const p=dir+'/'+e.name;return e.isDirectory()?walk(p):[p];});}
if(fs.existsSync(path.join(stage,'FINAL_READY.json'))||fs.existsSync(path.join(stage,'CHECKSUMS.sha256')))throw Error('Already sealed');
const integrity=json(rel+'/execution_evidence/FINAL_INTEGRITY.json');
if(!integrity.passed||integrity.mismatches.length||integrity.nonlocal_packaging_exceptions.length)throw Error('Integrity gate failed');
const request=json(rel+'/REQUEST_RECORD.json');
if(request.owned_open_children||request.owned_pending_service_requests||request.service.actual_calls!==1||request.service.returned!==1)throw Error('Owned work pending');
const oldState=read(rel+'/STATE_DELTA.json'), state=JSON.parse(oldState.toString('utf8'));
const bindings={statement:'packet03/STATEMENT.md',proof:'packet03/PROOF.md',dependencies:'packet03/DEPENDENCIES.md',service_proof:'verification01/PROOF_WITH_DEPENDENCIES.md',actual_arguments:'verification01/ACTUAL_ARGUMENTS.json',actual_return:'verification01/ACTUAL_RETURN.json',R1:'reviews/R1/REPORT.md',R2:'reviews/R2/REPORT.md'};
for(const [key,p]of Object.entries(bindings))if(hash(rel+'/'+p)!==state.hashes[key])throw Error('Binding changed: '+p);
const oldLocal=read(rel+'/LOCAL_ONLY_INVENTORY.json'), local=JSON.parse(oldLocal.toString('utf8'));
write(rel+'/execution_evidence/LOCAL_ONLY_INVENTORY_INITIAL.json',oldLocal);
local.final_updated_utc=now;
local.note='Native memory hashes refreshed after final append-only records; earlier inventory retained. No full public corpus or raw native stream copied for archive.';
for(const e of local.entries){e.bytes=read(e.path).length;e.sha256=hash(e.path);}
write(rel+'/LOCAL_ONLY_INVENTORY.json',local,false);
write(rel+'/execution_evidence/STATE_DELTA_BEFORE_SEAL.json',oldState);
state.updated_utc=now;state.safe_to_pause=true;state.remaining_safety_gate=null;
state.integrity={passed:true,record:'execution_evidence/FINAL_INTEGRITY.json',sha256:hash(rel+'/execution_evidence/FINAL_INTEGRITY.json'),mismatches:0,protected_old_entries:2768,original_manifest_entries:126,supplement_entries:1};
state.goal_status='NOT_QUERIED_OR_CHANGED_BY_MATH_LEAD; root owns supported pause/readback';
write(rel+'/STATE_DELTA.json',state,false);
const ca=rel+'/COMPUTATION_ACCOUNT.md';
write(ca,read(ca).toString('utf8')+'\nFinal readback: all2768 protected old entries,126 original manifest entries,1 supplement,24 packet-source bindings and all frozen packet/reviewer checksum lists matched with zero discrepancies. This was operational byte inspection only; no mathematical certificate replay. Necessary reviewer integrity outputs are already retained as text/JSON, with six exact bindings in FINAL_INTEGRITY.json. No nonlocal artifact requires splitting or a log alias.\n',false);
const excluded=new Set(local.entries.map(e=>e.path));
const files=walk(rel).filter(p=>!excluded.has(p)&&p!==rel+'/CHECKSUMS.sha256'&&p!==rel+'/FINAL_READY.json').sort();
const lines=files.map(p=>hash(p)+'  '+p.slice(rel.length+1));
write(rel+'/CHECKSUMS.sha256',lines.join('\n')+'\n');
for(let i=0;i<files.length;i++)if(hash(files[i])!==lines[i].slice(0,64))throw Error('Seal changed during readback: '+files[i]);
const ready={written_utc:new Date().toISOString(),stage:'C105',problem_id:'c018_topology/T010',predecessor:'c018_topology/T009',same_native_goal_reference:state.same_native_goal_reference,baseline:'724f7f4d465281220a0c88c1a54769d794265854',safe_to_pause:true,terminal_verdict:'CHECKPOINT',selected_packet:'packet03',scope:'G1: complete selected analytic section, ramified auxiliary-incident zero-control branch and finite protected local step, all within OLD SECTION. No original-plane endpoint or new protected range beyond that section.',G1:'ESTABLISHED_AT_EXACT_REVIEWED_SERVICE_SCOPE',G2:'NOT_ESTABLISHED',G3:'NOT_ESTABLISHED',CB:'UNRESOLVED',SC:'UNRESOLVED',terminal_contribution:'NO_NEW_TERMINAL_BRIDGE',formalization:'NOT_FORMALIZED',first_open_arrow:'Protected actual zero-control continuation beyond old SECTION with complete operator, width, source and geometry/cost bounds.',one_next_decision:'Require a genuinely new protected-range estimate before further affine-route continuation.',hashes:state.hashes,checksum_manifest:{path:'CHECKSUMS.sha256',sha256:hash(rel+'/CHECKSUMS.sha256'),entries:files.length,excludes:['CHECKSUMS.sha256','FINAL_READY.json','LOCAL_ONLY corpus/raw stream files (identified separately)']},integrity:{path:'execution_evidence/FINAL_INTEGRITY.json',sha256:hash(rel+'/execution_evidence/FINAL_INTEGRITY.json'),mismatches:0,protected_old_entries:2768,staged_input_entries:127,selected_source_bindings:24},current_state_sha256:hash(rel+'/STATE_DELTA.json'),request_record_sha256:hash(rel+'/REQUEST_RECORD.json'),metadata_correction_sha256:hash(rel+'/execution_evidence/DEPENDENCY_SCOPE_METADATA_CORRECTION_001.json'),local_only_inventory_sha256:hash(rel+'/LOCAL_ONLY_INVENTORY.json'),actual_process:{authors_returned_closed:3,reviewers_returned_closed:2,owned_open_children:0,service_calls:1,service_returned:1,service_pending:0,service_verdict:'correct',critical_errors:0,gaps:0,owned_pending_requests:[],backend:'UNKNOWN',hidden_global_queue:'UNKNOWN'},goal_actions:0,git_actions:0,root_handoff:'Root alone performs supported SAME Goal pause/readback and authorized private archive/readback. This file does not attest Goal state or publication.',automatic_next_stage:false};
write(rel+'/FINAL_READY.json',ready);
console.log(JSON.stringify({safe_to_pause:true,checksum_entries:files.length,checksum_sha256:ready.checksum_manifest.sha256,final_ready_sha256:hash(rel+'/FINAL_READY.json'),owned_pending:0,selected_packet:'packet03',G1:ready.G1,G2:ready.G2,CB:ready.CB,SC:ready.SC},null,2));

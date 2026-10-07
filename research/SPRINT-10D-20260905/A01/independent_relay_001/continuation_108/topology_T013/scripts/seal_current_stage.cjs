// Seal only current T013 research artifacts after all owned work returned.
// This does not perform a Goal, archive, Git or service operation.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const workspace=path.resolve(process.cwd()),stage=path.resolve(workspace,'results/c018_topology/T013');
function checked(root,p){const r=path.relative(root,p);if(r.startsWith('..')||path.isAbsolute(r))throw new Error('path escape');return p;}
function at(p){return checked(stage,path.resolve(stage,p));}
function read(p){return fs.readFileSync(at(p));}
function sha(b){return crypto.createHash('sha256').update(b).digest('hex');}
function put(p,o){fs.writeFileSync(at(p),JSON.stringify(o,null,2)+'\n',{flag:'wx'});}
if(fs.existsSync(at('FINAL_READY.json'))||fs.existsSync(at('CHECKSUMS.sha256')))throw new Error('Already sealed; do not overwrite');
const roles=JSON.parse(read('ROLE_REGISTRY.json')),life=JSON.parse(read('requests/FINAL_LIFECYCLE_RECEIPTS.json'));
if(roles.authors_closed!==3||roles.owned_pending_requests!==0||roles.reviewers_created!==0||roles.verification_calls!==0)throw new Error('owned process not safe');
if(life.actual_close_returns.length!==3||life.actual_close_returns.some(x=>!x.response.previous_status.completed))throw new Error('actual finals/closures absent');
const integrity=JSON.parse(read('evidence/PRESEAL_INTEGRITY.json'));
for(const x of integrity.preservation)if(sha(read(x.file))!==x.expected)throw new Error('preserved object changed '+x.file);
const author=JSON.parse(read('evidence/AUTHOR_CHECKSUM_VERIFICATION.json'));
for(const a of author.authorChecks)for(const r of a.rows)if(sha(read(r.file))!==r.expected)throw new Error('author bytes changed '+r.file);
const initialInputs=JSON.parse(read('evidence/INPUT_INTEGRITY.json'));
const memory=checked(workspace,path.resolve(workspace,'memory/c018_topology/T013'));
const memoryFiles=fs.readdirSync(memory,{withFileTypes:true}).filter(x=>x.isFile()).map(x=>{
 const p=checked(memory,path.resolve(memory,x.name)),b=fs.readFileSync(p);
 return {path:'memory/c018_topology/T013/'+x.name,bytes:b.length,sha256:sha(b),content_copied:false};
});
put('evidence/MEMORY_HASH_INVENTORY.json',{scope:'Current native append-only memory metadata only; not a proof substitute or raw-model-stream alias',files:memoryFiles});
const required=integrity.required_files.concat(['SOURCE_READ_COVERAGE.md','evidence/MATH_ALIAS_BINDING.json','evidence/LOCAL_ONLY_INVENTORY.json']);
for(const p of required)if(!fs.existsSync(at(p)))throw new Error('missing '+p);
put('evidence/FINAL_INTEGRITY.json',{created_utc:new Date().toISOString(),status:'PASS',scope:'artifact integrity and owned-process safety, not mathematical acceptance',required_files_present:required.length,author_bound_files_checked:author.authorChecks.reduce((s,x)=>s+x.rows.length,0),preserved_objects_checked:integrity.preservation.length,input_integrity_source:'evidence/INPUT_INTEGRITY.json',input_replayed:false,owned_authors_completed_and_closed:3,reviewers:0,verification_calls:0,owned_pending:0,goal_actions:0,hidden_global_queue:'UNKNOWN',no_new_carrying_object:true});
function walk(dir){let out=[];for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=checked(stage,path.resolve(dir,e.name));if(e.isDirectory())out.push(...walk(p));else if(e.isFile())out.push(p);else throw new Error('nonregular stage entry');}return out;}
const files=walk(stage).filter(p=>!['CHECKSUMS.sha256','FINAL_READY.json'].includes(path.relative(stage,p).replace(/\\/g,'/'))).sort();
const lines=files.map(p=>sha(fs.readFileSync(p))+'  '+path.relative(stage,p).replace(/\\/g,'/'));
fs.writeFileSync(at('CHECKSUMS.sha256'),lines.join('\n')+'\n',{flag:'wx'});
for(const line of lines){const hash=line.slice(0,64),file=line.slice(66);if(sha(read(file))!==hash)throw new Error('seal readback mismatch '+file);}
put('FINAL_READY.json',{
 problem_id:'c018_topology/T013',stage:'C108',same_goal_native_reference:'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',created_utc:new Date().toISOString(),
 safe_to_pause:true,terminal_verdict:'CHECKPOINT',research_outcome:'NO_NEW_TERMINAL_BRIDGE',CB:'UNRESOLVED',SC:'UNRESOLVED',
 scope:'P small anchored-star exclusion is old-method application; H actual normalized structure remains AUTHOR/M, not H1. No new carrying object.',
 actual_owned_authors:{issued:3,returned:3,closed:3,pending:0},reviewers:{issued:0,status:'NOT_DISPATCHED'},verification:{issued:0,returned:0,pending:0,status:'NOT_SUBMITTED'},formalization:'NOT_FORMALIZED',
 owned_pending_requests:0,owned_running_shell_sessions:0,hidden_backend_queue:'UNKNOWN',backend_execution_identity:'UNKNOWN',
 result_sha256:sha(read('RESULT.md')),recommendation_clarification_sha256:sha(read('RECOMMENDATION_CLARIFICATION_001.md')),lifecycle_receipts_sha256:sha(read('requests/FINAL_LIFECYCLE_RECEIPTS.json')),checksums_sha256:sha(read('CHECKSUMS.sha256')),bound_files:files.length,
 first_open_arrow:'actual full-source response -> attainable real all-mode correction with a protected legal nonlinear region',
 next_decision:'Stop automatic C109; future separately authorized finite discovery may explore the actual beyond-SECTION collar without a prevalidated inverse or near-root.',
 goal_status:'NOT_QUERIED_OR_CHANGED_BY_MATH_LEAD; root owns supported pause/readback',publication:'NOT_PERFORMED_BY_MATH_ROLES',automatic_C109:false
});
const ready=JSON.parse(read('FINAL_READY.json'));
if(ready.checksums_sha256!==sha(read('CHECKSUMS.sha256'))||!ready.safe_to_pause)throw new Error('marker readback failed');
console.log(JSON.stringify({status:'SEALED',bound_files:files.length,checksums_sha256:ready.checksums_sha256,final_ready_sha256:sha(read('FINAL_READY.json')),safe_to_pause:true,owned_pending:0,goal_action_performed:false,mathematical_acceptance:false}));

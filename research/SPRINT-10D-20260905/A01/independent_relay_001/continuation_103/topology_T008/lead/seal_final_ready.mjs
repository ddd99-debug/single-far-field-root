import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root=path.resolve('.'),base=path.resolve('results/c018_topology/T008');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const readj=p=>JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''));
const marker=path.join(base,'FINAL_READY.json');if(fs.existsSync(marker))throw Error('FINAL_READY already exists');
const required=['BASELINE_DOMAIN.md','EXACT_ZERO_CONTROL_SET.md','CORE_RANK_AND_CROSSING.md','FULL_TAIL_AND_GEOMETRY_BUDGET.md','RESULT.md','STATEMENT.md','PROOF.md','DEPENDENCY_SCOPE.md','REUSE_MAP.md','ATTEMPTS_AND_FAILURES.md','REVIEW_COVERAGE.md','COMPUTATION_ACCOUNT.md','RESUME.md','PAUSE_HANDOFF.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.md','ROLE_EXPOSURE.md','REQUEST_RECORD.md'];
for(const n of required)if(!fs.existsSync(path.join(base,n)))throw Error('Missing required '+n);
for(const role of ['A','B','C','R1','R2']){const r=readj(path.join(base,'evidence',role+'_CLOSE_RETURN.json'));if(!Object.hasOwn(r.return.previous_status,'completed'))throw Error('Role not terminal/closed '+role);}
const ev=readj(path.join(base,'evidence/FINAL_EVIDENCE_BINDING.json'));
const raw=readj(path.join(base,'evidence/SERVICE01_RAW_RETURN.json'));const v=raw.structuredContent;
if(raw.isError||v.verdict!=='correct'||v.verification_report.critical_errors.length||v.verification_report.gaps.length)throw Error('Service scope not accepted');
for(const n of ['STATEMENT.md','PROOF.md'])if(!fs.readFileSync(path.join(base,n)).equals(fs.readFileSync(path.join(base,'submission02',n))))throw Error('Alias mismatch '+n);
for(const packet of ['submission01','submission02'])for(const f of readj(path.join(base,packet,'BINDING.json')).files){const b=fs.readFileSync(path.join(base,packet,f.path));if(sha(b)!==f.sha256||b.length!==f.bytes)throw Error('Frozen packet changed '+packet+'/'+f.path);}
const initial=readj(path.join(base,'evidence/INITIAL_INPUT_CHECK.json'));
const protectedRows=readj(path.join(base,'evidence/OLD_BOUNDARY_HASHES.json')).files;
for(const f of protectedRows){const b=fs.readFileSync(path.resolve(f.path));if(sha(b)!==f.sha256||b.length!==f.bytes)throw Error('Protected old byte changed '+f.path);}
for(const f of initial.checks){const b=fs.readFileSync(path.resolve(f.staged_path));if(sha(b)!==f.sha256||b.length!==f.bytes)throw Error('Initial input changed '+f.staged_path);}
const task=fs.readFileSync(path.join(root,'data/c018_topology/T008.refs/USER_TASK.md'));
if(sha(task)!==initial.task_sha256)throw Error('Task changed');
if(!fs.readFileSync(path.join(root,'data/c018_topology/T008.md'),'utf8').endsWith(task.toString('utf8')))throw Error('Problem/task mismatch');
for(const r of ev.reports)if(sha(fs.readFileSync(path.join(base,'reviews',r.role,'REPORT.md')))!==r.sha256)throw Error('First report changed '+r.role);
const state=readj(path.join(base,'STATE_DELTA.json'));
if(state.runtime.service_requests_pending!==0||state.runtime.reviewers_closed!==2||state.runtime.authors_returned_and_closed!==3||!state.safe_to_pause)throw Error('Unsafe runtime');
delete state.final_ready_marker_written;state.final_ready_marker_path='results/c018_topology/T008/FINAL_READY.json';state.seal_utc=new Date().toISOString();
fs.writeFileSync(path.join(base,'STATE_DELTA.json'),JSON.stringify(state,null,2)+'\n');
const walk=p=>fs.readdirSync(p).sort().flatMap(n=>{const f=path.join(p,n);return fs.statSync(f).isDirectory()?walk(f):[f];});
const localReason=rel=>{
 if(rel.includes('/downloads/'))return 'Full public source or extraction: LOCAL_ONLY';
 if(/\.jsonl$/i.test(rel))return 'Raw append/read stream: LOCAL_ONLY';
 if(/SEARCH_.*\.json$|RETRIEVAL_RAW_CAPTURE\.json$|TOOL_RETURNS\.json$|EXECUTION_RECORDS_\d+\.json$/i.test(rel))return 'Raw retrieval/source-read corpus: LOCAL_ONLY; math execution extracted separately';
 if(fs.statSync(path.join(base,rel)).size>1000000)return 'Over archive size guard; mathematical necessity checked separately';
 return null;
};
const local=walk(base).map(f=>({f,rel:path.relative(base,f).replaceAll('\\','/')})).map(({f,rel})=>({path:rel,reason:localReason(rel),bytes:fs.statSync(f).size,sha256:sha(fs.readFileSync(f))})).filter(x=>x.reason);
fs.writeFileSync(path.join(base,'evidence/LOCAL_ONLY_ARTIFACTS.json'),JSON.stringify({scope:'Identifiers and hashes only; listed full bytes remain LOCAL_ONLY and are not intended for archive',files:local},null,2)+'\n',{flag:'wx'});
const checks=walk(base).filter(f=>{const rel=path.relative(base,f).replaceAll('\\','/');return rel!=='CHECKSUMS.sha256'&&rel!=='FINAL_READY.json'&&!localReason(rel);}).map(f=>({path:path.relative(base,f).replaceAll('\\','/'),sha256:sha(fs.readFileSync(f)),bytes:fs.statSync(f).size}));
const checkText=checks.map(f=>f.sha256+'  '+f.path).join('\n')+'\n';
fs.writeFileSync(path.join(base,'CHECKSUMS.sha256'),checkText,{flag:'wx'});
for(const f of checks)if(sha(fs.readFileSync(path.join(base,f.path)))!==f.sha256)throw Error('Final hash readback failed '+f.path);
const ready={stage:'C103',problem_id:'c018_topology/T008',same_native_goal_reference:'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',created_utc:new Date().toISOString(),safe_to_pause:true,terminal_verdict:'CHECKPOINT',original_target_contribution:'NO_NEW_TERMINAL_BRIDGE',CB:'UNRESOLVED',SC:'UNRESOLVED',selected_packet:'submission02',selected_scope:'Complete near-seed axial mirror-wall exclusion for all real source centers, all0<t<=1, original u interval and each prescribed compact positive-v interval; no numerical delta or unrestricted continuation cost',statement_sha256:ev.statement_sha256,proof_sha256:ev.proof_sha256,evidence_grade:'TWO_FRESH_NONAUTHOR_RECONSTRUCTIONS_PLUS_ACTUAL_SERVICE_CORRECT',service_calls:1,service_returned:1,repair_calls:0,service_raw_return_sha256:ev.service_raw_return_sha256,formalization:'NOT_FORMALIZED',owned_authors_returned_and_closed:3,owned_reviewers_returned_and_closed:2,owned_pending_requests:[],hidden_upstream_global_queue:'UNKNOWN',backend_execution_identity:'UNKNOWN',requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',goal_actions_by_math_roles:0,goal_status_attested:false,root_handoff:'Root alone performs supported SAME Goal pause/readback and private additive archive/readback',first_open_arrow:state.first_open_arrow,one_next_decision:'Seek an actual reflection-breaking protected zero-control state set with full source/tail/core and cumulative analytic/geometry budgets; no automatic next stage',protected_old_files_verified:protectedRows.length,initial_input_files_verified:initial.checks.length,stage_archive_intended_checksum_entries:checks.length,checksums_sha256:sha(Buffer.from(checkText)),local_only_inventory:'evidence/LOCAL_ONLY_ARTIFACTS.json',no_automatic_C104:true};
fs.writeFileSync(marker,JSON.stringify(ready,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({final_ready_written:true,path:marker,safe_to_pause:ready.safe_to_pause,checksums_sha256:ready.checksums_sha256,checksum_entries:checks.length,local_only_files:local.length,protected_old_files:protectedRows.length,initial_inputs:initial.checks.length,owned_pending:0,service_verdict:v.verdict,first_open_arrow:ready.first_open_arrow},null,2));

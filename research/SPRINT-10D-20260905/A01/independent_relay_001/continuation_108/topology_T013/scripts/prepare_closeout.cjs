// Current-stage bookkeeping only. No mathematical solver or source replay.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const workspace=path.resolve(process.cwd());
const stage=path.resolve(workspace,'results/c018_topology/T013');
function inside(root,p){const r=path.relative(root,p);if(r.startsWith('..')||path.isAbsolute(r))throw new Error('outside allowed root: '+p);return p;}
function at(p){return inside(stage,path.resolve(stage,p));}
function sha(b){return crypto.createHash('sha256').update(b).digest('hex');}
function bytes(p){return fs.readFileSync(at(p));}
function save(p,o){const out=at(p);fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(o,null,2)+'\n',{flag:'wx'});}
const aliases=[];
for(const [source,alias] of [
 ['authors/H/seed_bound_exact_output.json','evidence/math_aliases/H_python_failed_request_return.txt'],
 ['authors/H/seed_bound_exact_powershell_output.json','evidence/math_aliases/H_exact_rational_request_return.txt']
]){
 const b=bytes(source);fs.mkdirSync(path.dirname(at(alias)),{recursive:true});fs.writeFileSync(at(alias),b,{flag:'wx'});
 aliases.push({source,alias,bytes:b.length,source_sha256:sha(b),alias_sha256:sha(bytes(alias)),byte_exact:Buffer.compare(b,bytes(alias))===0,scope:'tiny seed Laurent/rational check only; no infinite-tail or physical certificate'});
}
save('evidence/MATH_ALIAS_BINDING.json',{aliases,concatenation_required:false,all_under_1000000_bytes:aliases.every(x=>x.bytes<1000000),raw_model_streams_aliased:false});
const authorChecks=[];
for(const role of ['P1','P2','H']){
 const rel='authors/'+role+'/CHECKSUMS.sha256';
 const rows=bytes(rel).toString('utf8').replace(/^\uFEFF/,'').trim().split(/\r?\n/).map(line=>{
  const m=line.match(/^([a-fA-F0-9]{64})\s+\*?(.+)$/);if(!m)throw new Error('bad checksum line: '+line);
  const file='authors/'+role+'/'+m[2].replace(/\\/g,'/');const b=bytes(file);
  return {file,expected:m[1].toLowerCase(),actual:sha(b),match:m[1].toLowerCase()===sha(b)};
 });
 authorChecks.push({role,count:rows.length,all_match:rows.every(x=>x.match),rows});
}
save('evidence/AUTHOR_CHECKSUM_VERIFICATION.json',{authorChecks,all_match:authorChecks.every(x=>x.all_match)});
if(authorChecks.some(x=>!x.all_match))throw new Error('author checksum mismatch');
const localOnly=[
 'retrieval/LOCAL_ONLY/search001_request_return.json',
 'authors/P1/REQUEST_OUTPUT_RECEIPTS.json',
 'authors/P1/MEMORY_P1_SNAPSHOT.json',
 'authors/P2/SEARCH_ARXIV_RESPONSE_001.json',
 'authors/P2/WEB_RESPONSE_001.json'
].filter(p=>fs.existsSync(at(p))).map(p=>{const b=bytes(p);return{path:p,bytes:b.length,sha256:sha(b),reason:'conservative LOCAL_ONLY retrieval/transport or native-memory bundle; not a mathematical proof substitute'};});
save('evidence/LOCAL_ONLY_INVENTORY.json',{policy:'No full public paper, corpus or raw private model event stream is intended for archive. Current mathematical proof/code/scoped report and exact arithmetic outputs remain intended evidence. Root owns curation.',files:localOnly});
const required=['START_SCOPE_AND_STATE.md','C107_DISPOSITION.md','P_MECHANISM_DERIVATION.md','H_OPERATOR_DERIVATION.md','MECHANISM_SELECTION.md','PRIOR_COMPARISON.md','ATTEMPTS_AND_LIMITS.md','RESULT.md','RESUME.md','ROUTE_SELF_REVIEW.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','ROLE_EXPOSURE.md','REQUEST_RECORD.json','COMPUTATION_ACCOUNT.md','PAUSE_HANDOFF.md','RECOMMENDATION_CLARIFICATION_001.md','requests/FINAL_LIFECYCLE_RECEIPTS.json'];
const missing=required.filter(p=>!fs.existsSync(at(p)));if(missing.length)throw new Error('missing '+missing.join(','));
const registry=JSON.parse(bytes('ROLE_REGISTRY.json')),lifecycle=JSON.parse(bytes('requests/FINAL_LIFECYCLE_RECEIPTS.json'));
if(registry.authors_closed!==3||registry.owned_pending_requests!==0||lifecycle.actual_close_returns.length!==3)throw new Error('lifecycle count');
if(lifecycle.actual_close_returns.some(x=>!x.response.previous_status.completed))throw new Error('child not naturally completed');
const preservation=[
 ['authors/H/revisions/H_OPERATOR_DERIVATION_v001_FAILED_SEED_BOUND.md','49587dc52b71e33fc63cdb598508f677ead25b1b6128b205beb2c48ae77afa8d'],
 ['authors/P2/REMOTE_NODE_FOLLOWTHROUGH_004.md','486e94dcab88118a73a2ed3928ea61bf940ba8c2b8ccf448f4ec6eb8c19e985f'],
 ['authors/P2/REMOTE_NODE_ADDENDUM_005.md','266fbbc58d383a871e6938fce332fbcd70f97146b54577f3448a7961adaab9ed'],
 ['revisions/RESULT_v001_BEFORE_RECOMMENDATION_CLARIFICATION.md','32e4a7a29aa78ca157a4229dde966be94a3b1e32ced564ac2ae82673f221b1c1']
].map(([file,expected])=>({file,expected,actual:sha(bytes(file)),match:sha(bytes(file))===expected}));
if(preservation.some(x=>!x.match))throw new Error('preservation mismatch');
save('evidence/PRESEAL_INTEGRITY.json',{created_utc:new Date().toISOString(),required_files:required,required_present:true,author_checksums_match:true,preservation,owned_children_closed:3,owned_pending:0,reviewers:0,verification_calls:0,goal_status_not_attested:true,mathematical_acceptance:false});
console.log(JSON.stringify({status:'PASS',required_files:required.length,author_checks:authorChecks.map(x=>({role:x.role,count:x.count,all_match:x.all_match})),math_aliases:aliases.length,preserved_objects:preservation.length,owned_pending:0,new_mathematical_execution:false}));

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const cwd=path.resolve('.');
const stage=path.resolve('results/c018_topology/T007');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function within(p,base=cwd){const q=path.resolve(p),r=path.relative(base,q);if(r.startsWith('..')||path.isAbsolute(r))throw new Error('Outside boundary: '+p);return q;}
const bytes=p=>fs.readFileSync(within(p));
const json=p=>JSON.parse(bytes(p).toString('utf8').replace(/^\uFEFF/,''));
const out=(p,o)=>fs.writeFileSync(within(path.join(stage,p),stage),JSON.stringify(o,null,2)+'\n',{flag:'wx'});
const rel=p=>path.relative(cwd,p).replaceAll('\\','/');
const hashRecord=p=>({path:rel(within(p)),bytes:bytes(p).length,sha256:sha(bytes(p))});
function check(p,expected,expectedBytes){try{const b=bytes(p),h=sha(b);return {path:p,sha256:h,bytes:b.length,match:h===expected.toLowerCase()&&(expectedBytes===undefined||b.length===expectedBytes)};}catch(e){return {path:p,match:false,error:String(e)};}}
function files(p){if(!fs.existsSync(p))return [];if(fs.statSync(p).isFile())return[p];return fs.readdirSync(p).sort().flatMap(n=>files(path.join(p,n)));}

const initial=json(path.join(stage,'evidence/INPUT_MANIFEST_INITIAL.json'));
const inputs=initial.entries.map(x=>check(x.staged_path,x.sha256,x.bytes));
const old=json(path.join(stage,'evidence/OLD_BOUNDARY_HASHES.json'));
const protectedChecks=old.files.map(x=>check(x.path,x.sha256,x.bytes));
const manifestUnchanged=bytes('INPUT_MANIFEST_C102.json').equals(bytes(path.join(stage,'evidence/INPUT_MANIFEST_INITIAL.json')));
const boundaryUnchanged=bytes('BOUNDARY_C102.json').equals(bytes(path.join(stage,'evidence/BOUNDARY_INITIAL.json')));
const rootIncrement=check('inputs/c102/ROOT_PHYSICAL_PROJECTION_TEST_001.md','b4d3db5d5bbe3940747b51c0188e5c24a701c8a3fb4429937bde15a4ceabee38');
const authors={};
for(const role of ['A','B','C']){
 const dir=path.join(stage,'authors',role);
 const lines=bytes(path.join(dir,'CHECKSUMS.sha256')).toString('utf8').replace(/^\uFEFF/,'').split(/\r?\n/).filter(x=>x.trim());
 const checks=lines.map(line=>{const m=line.match(/^([a-fA-F0-9]{64})\s+(.+)$/);if(!m)return{match:false,error:'Invalid checksum line',line};const file=within(path.resolve(dir,m[2].replace(/^\*/,'')),dir);return check(file,m[1]);});
 const close=json(path.join(stage,'evidence',`AUTHOR_${role}_CLOSE.json`));
 const previous=(close.actual_return??close.return)?.previous_status;
 authors[role]={checksums:checks.length,all_match:checks.every(x=>x.match),checks,actual_final_and_close_returned:!!previous&&typeof previous==='object'&&Object.hasOwn(previous,'completed'),close_receipt:hashRecord(path.join(stage,'evidence',`AUTHOR_${role}_CLOSE.json`))};
}
const aliasBinding=json(path.join(stage,'evidence/math_text_aliases/BINDING.json'));
const aliases=aliasBinding.binding.map(x=>{const a=bytes(path.join(stage,x.original_path)),b=bytes(path.join(stage,x.alias_path));return{...x,actual_sha256:sha(b),match:a.equals(b)&&sha(a)===x.sha256&&a.length===x.bytes,under_guard_limit:b.length<1000000};});
const required=['RESULT.md','STATEMENT.md','PROOF.md','ACTUAL_INFINITE_STATE.md','TAIL_AND_CORE.md','DEPENDENCY_SCOPE.md','REUSE_MAP.md','CONSTANTS_AND_ENDPOINT_BUDGET.md','ATTEMPTS_AND_FAILURES.md','REVIEW_COVERAGE.md','COMPUTATION_ACCOUNT.md','RESUME.md','PAUSE_HANDOFF.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.md','ROLE_EXPOSURE.md','REQUEST_RECORD.md','ARCHIVE_BOUNDARY.json','FINAL_SCOPE_CLARIFICATION_001.md'];
const requiredChecks=required.map(p=>({path:p,present:fs.existsSync(path.join(stage,p)),nonempty:fs.existsSync(path.join(stage,p))&&fs.statSync(path.join(stage,p)).size>0}));
const state=json(path.join(stage,'STATE_DELTA.json'));
const accountDraft=check(path.join(stage,'evidence/COMPUTATION_ACCOUNT_precorrection_001.md'),'c3897aa16d28e2f7987729c6a6a8528c347a742feea37f7e259373620f8b05dc');
const currentAccount=hashRecord(path.join(stage,'COMPUTATION_ACCOUNT.md'));
const memory=files(within('memory/c018_topology/T007')).map(hashRecord);
out('evidence/MEMORY_BINDING.json',{utc:new Date().toISOString(),scope:'Local append-only memory hashes only; no stream alias or publication',files:memory});
out('evidence/ACCOUNT_CORRECTION_BINDING.json',{utc:new Date().toISOString(),preserved_draft:accountDraft,current_account:currentAccount,correction:'B had one native theorem search and one public generic web query, both unused as theorem imports; lead had no public research query. No mathematics or acceptance change.'});
const counts={pinned_inputs:inputs.length,protected_old_files:protectedChecks.length,authors:Object.fromEntries(Object.entries(authors).map(([k,v])=>[k,v.checksums])),memory_files:memory.length};
const pass=inputs.every(x=>x.match)&&protectedChecks.every(x=>x.match)&&manifestUnchanged&&boundaryUnchanged&&rootIncrement.match&&Object.values(authors).every(x=>x.all_match&&x.actual_final_and_close_returned)&&aliases.every(x=>x.match&&x.under_guard_limit)&&requiredChecks.every(x=>x.present&&x.nonempty)&&accountDraft.match&&state.verifier_calls===0&&state.fresh_nonauthor_contexts===0&&state.owned_pending_requests.length===0;
const report={utc:new Date().toISOString(),command:'node results/c018_topology/T007/lead/final_integrity.mjs',scope:'Filesystem integrity, byte preservation and recorded owned-process completion, not mathematical verification or Goal status',pass,counts,manifestUnchanged,boundaryUnchanged,inputs,protected_checks:protectedChecks,rootIncrement,authors,aliases,required:requiredChecks,state_checks:{verifier_calls:state.verifier_calls,fresh_nonauthor_contexts:state.fresh_nonauthor_contexts,owned_pending_requests:state.owned_pending_requests},accountDraft,backend:'UNKNOWN',hidden_upstream_queue:'UNKNOWN'};
out('evidence/FINAL_INTEGRITY.json',report);
const summary={pass,counts,manifestUnchanged,boundaryUnchanged,root_increment_match:rootIncrement.match,author_hash_mismatches:Object.values(authors).flatMap(x=>x.checks).filter(x=>!x.match).length,protected_mismatches:protectedChecks.filter(x=>!x.match).length,input_mismatches:inputs.filter(x=>!x.match).length,all_author_close_returns:Object.values(authors).every(x=>x.actual_final_and_close_returned),math_aliases_exact:aliases.every(x=>x.match),required_files_present:requiredChecks.every(x=>x.present&&x.nonempty)};
fs.writeFileSync(within(path.join(stage,'evidence/FINAL_INTEGRITY.stdout.txt'),stage),JSON.stringify(summary,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(summary));
if(!pass)process.exitCode=1;

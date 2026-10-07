// Readback/seal only. Writes confined to current T012 results; no Git or service calls.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),stage=path.resolve(root,'results/c018_topology/T012');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const rel=p=>path.relative(stage,p).replaceAll('\\','/');
const within=(p,base)=>{const q=path.resolve(base,p);if(!q.startsWith(base+path.sep))throw Error('path outside permitted base');return q;};
const out=(name,b)=>fs.writeFileSync(within(name,stage),b,{flag:'wx'});
const json=p=>JSON.parse(fs.readFileSync(p,'utf8'));
function walk(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(x=>x.isDirectory()?walk(path.join(dir,x.name)):[path.join(dir,x.name)]);}
const required=['RESULT.md','ACTUAL_GEOMETRY_AND_SOURCE.md','FULL_RESPONSE_AND_REACHABILITY.md','NEW_CLAIM_VS_PRIORS.md','ATTEMPTS_AND_FAILURES.md','DEPENDENCY_SCOPE.md','REVIEW_COVERAGE.md','COMPUTATION_ACCOUNT.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','ROLE_EXPOSURE.md','REQUEST_RECORD.json','CORPUS_PRIORITY_ADOPTION_001.md','evidence_aliases/ALIAS_BINDINGS.json'];
for(const p of required)if(!fs.existsSync(within(p,stage)))throw Error('missing '+p);
const role=json(within('ROLE_REGISTRY.json',stage)),state=json(within('STATE_DELTA.json',stage));
if(role.roles.length!==3||role.roles.some(r=>r.status!=='CLOSED'||!r.final_received||r.close_return!=='completed'))throw Error('roles not closed');
if(role.service_pending!==0||state.owned_pending_requests!==0||state.verification!=='NOT_SUBMITTED')throw Error('pending/service state');
const nr=json(within('requests/N_FINAL_AND_CLOSE_003.json',stage));
if(!nr.actual_close_return.previous_status.completed)throw Error('N missing completed close');
const ar=json(within('requests/PA_FINAL_AND_CLOSE_004.json',stage));
if(ar.returns.length!==2||ar.returns.some(r=>!r.result.previous_status.completed))throw Error('P/A missing completed close');
const oldSeal=[];
for(const [dir,name] of [['authors/A','CHECKSUMS.sha256'],['authors/P','CHECKSUMS.sha256'],['corpus_gate','CHECKSUMS_v003.sha256']]){
 const base=within(dir,stage),cp=within(name,base);let n=0;
 for(const line of fs.readFileSync(cp,'utf8').split(/\r?\n/)){if(!line.trim())continue;const m=line.match(/^([a-f0-9]{64})\s+(.+)$/);if(!m)throw Error('checksum syntax '+line);const b=fs.readFileSync(within(m[2],base));if(hash(b)!==m[1])throw Error('changed owned report '+dir+'/'+m[2]);n++;}
 oldSeal.push({path:rel(cp),sha256:hash(fs.readFileSync(cp)),checked_entries:n,all_match:true});
}
const ib=json(within('lead/INPUT_IDENTITY_001.json',stage));
const checks=ib.entries.map(e=>{const b=fs.readFileSync(within(e.path,root));const actual=hash(b);if(actual!==e.expected_sha256)throw Error('input changed '+e.path);return {path:e.path,sha256:actual,bytes:b.length};});
const ep='data/c018_topology/T012.refs/CORPUS_PRIORITY_ERRATUM_001.json',eb=fs.readFileSync(within(ep,root));if(hash(eb)!=='273e9fc30d64d07f4eb6d5a0dba1c4315c372f113b48bc1ffc7ecb9fdef5e379')throw Error('erratum changed');
checks.push({path:ep,sha256:hash(eb),bytes:eb.length});
const aliases=json(within('evidence_aliases/ALIAS_BINDINGS.json',stage));
for(const a of aliases.alias_records){const b=Buffer.concat(a.parts_in_exact_order.map(p=>fs.readFileSync(within(p.path,root))));if(hash(b)!==a.concatenated_sha256)throw Error('alias mismatch');}
const isLocal=(p,size)=>size>1000000||/(^|\/)(logs|log|raw|\.public_local_only)(\/|$)/i.test(p)||/PUBLIC_RETRIEVAL|GENERIC_(THEOREM|WEB)_SEARCH|THEOREM_SEARCH_001|DIRECTED_READ_BATCH|N_(NODE|SCREEN|SCRIPT|BUILD|TARGET_BUILD)_REQUEST_OUTPUT|N_ALL_UNADJUDICATED|N_MANDATORY_ENTRANCE|N_TARGET_SEARCH|N_RELEVANT_ROUTE_SCREEN|MEMORY_|BRANCH_(START|HANDBACK|CLOSEOUT)/.test(p);
const inventory=walk(stage).map(p=>{const b=fs.readFileSync(p),r=rel(p);return {path:r,bytes:b.length,sha256:hash(b),packaging_scope:isLocal(r,b.length)?'LOCAL_ONLY':'STAGE_ARTIFACT_ROOT_CURATES'};});
out('LOCAL_ONLY_INVENTORY.json',JSON.stringify({utc:new Date().toISOString(),note:'No publication performed. Whole readonly corpus_text, original input indexes and native runtime memory are also LOCAL_ONLY outside this current-result inventory. No full public papers are copied. Necessary manual math JSONL records have exact txt aliases.',items:inventory.filter(x=>x.packaging_scope==='LOCAL_ONLY')},null,2)+'\n');
out('INPUT_READBACK_FINAL.json',JSON.stringify({utc:new Date().toISOString(),manifest_bound_entries:ib.entries.length,inputs:checks,all_match:true,old_owned_seals:oldSeal,aliases_checked:aliases.alias_records.length,math_or_certificate_reexecuted:false},null,2)+'\n');
const paths=walk(stage).sort((a,b)=>rel(a).localeCompare(rel(b),'en'));
const entries=paths.map(p=>{const b=fs.readFileSync(p);return {path:rel(p),bytes:b.length,sha256:hash(b)};});
const checksum=entries.map(e=>e.sha256+'  '+e.path).join('\n')+'\n';
out('CHECKSUMS.sha256',checksum);
for(const e of entries)if(hash(fs.readFileSync(within(e.path,stage)))!==e.sha256)throw Error('stage readback mismatch '+e.path);
const report={utc:new Date().toISOString(),scope:'All current result files existing at seal, including preserved owned reports and local-only artifacts; excludes this receipt, its returned tool record, CHECKSUMS itself and later FINAL_READY to avoid self-reference',checked_files:entries.length,all_matches:true,checksum_sha256:hash(Buffer.from(checksum)),required_artifacts_present:required.length,old_owned_seals:oldSeal,inputs_checked:checks.length,owned_children_closed:3,owned_pending_requests:0,verification:'NOT_SUBMITTED',reviewers:0,hidden_global_queue:'UNKNOWN',goal_status:'NOT_ATTESTED',safe_process_boundary:true};
out('FINAL_INTEGRITY.json',JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));

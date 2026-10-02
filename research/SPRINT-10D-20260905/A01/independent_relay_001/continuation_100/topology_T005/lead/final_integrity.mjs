import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base='results/c018_topology/T005',sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(p),hash=p=>sha(read(p));
const protectedOld=JSON.parse(read(base+'/evidence/OLD_BOUNDARY_HASHES.json')).files;
const originalManifest=JSON.parse(read(base+'/evidence/INPUT_MANIFEST_INITIAL.json'));
function checkEntry(p,bytes,digest){try{const b=read(p);return{path:p,bytes:b.length,sha256:sha(b),match:b.length===bytes&&sha(b)===digest};}catch(e){return{path:p,match:false,error:e.code??String(e)};}}
const old=protectedOld.map(f=>checkEntry(f.path,f.bytes,f.sha256));
const inputs=originalManifest.inputs.map(f=>checkEntry(f.native_path,f.bytes,f.sha256));
const task=checkEntry('data/c018_topology/T005.refs/USER_TASK.md',originalManifest.task_bytes,originalManifest.task_sha256);
const rootBindings=[['INPUT_MANIFEST_C100.json','INPUT_MANIFEST_INITIAL.json'],['BOUNDARY_C100.json','BOUNDARY_INITIAL.json']].map(([p,s])=>({path:p,sha256:hash(p),match:hash(p)===hash(base+'/evidence/'+s)}));
function manifest(dir){const p=dir+'/CHECKSUMS.sha256';const checks=read(p).toString().trim().split(/\r?\n/).map(line=>{const m=line.match(/^([a-fA-F0-9]{64})\s+(.+)$/);if(!m)throw Error('Invalid hash line '+line);const rel=m[2].replace(/^\*/,''),target=path.resolve(dir,rel);if(!target.startsWith(path.resolve(dir)+path.sep))throw Error('Manifest escapes scope');return{path:rel,sha256:hash(target),match:hash(target)===m[1].toLowerCase()};});return{manifest:p,sha256:hash(p),checks,all_match:checks.every(c=>c.match)};}
const frozen=[manifest(base+'/review_packet01'),manifest(base+'/reviews/R1'),manifest(base+'/reviews/R2')];
const aliases=['STATEMENT.md','PROOF.md','GLOBAL_RETURN_OR_OBSTRUCTION.md','REUSE_MAP.md'].map(n=>({path:n,sha256:hash(base+'/'+n),match:hash(base+'/'+n)===hash(base+'/review_packet01/'+n)}));
const outputAliases=JSON.parse(read(base+'/mathematical_outputs/ALIAS_BINDINGS.json')).files.map(f=>({source:f.source,target:f.target,bytes:read(f.target).length,sha256:hash(f.target),match:hash(f.source)===f.sha256&&hash(f.target)===f.sha256&&read(f.target).length===f.bytes}));
const registry=JSON.parse(read(base+'/ROLE_REGISTRY.json'));
const roles=registry.roles.map(r=>{const c=JSON.parse(read(base+'/'+r.close_receipt)),v=c.response??c.actual_result??c.result;return{role:r.role,context:r.id,close_receipt:r.close_receipt,completed_prior_status:Object.hasOwn(v?.previous_status??{},'completed')};});
const required=['RESULT.md','REUSE_MAP.md','GLOBAL_RETURN_OR_OBSTRUCTION.md','STATEMENT.md','PROOF.md','ATTEMPTS_AND_FAILURES.md','DEPENDENCY_SCOPE.md','REVIEW_COVERAGE.md','COMPUTATION_ACCOUNT.md','ROLE_REGISTRY.md','ROLE_EXPOSURE.md','RESUME.md','PAUSE.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','FINAL_SCOPE_AND_PROVENANCE_NOTE.md'];
const requiredChecks=required.map(n=>({path:n,exists:fs.existsSync(base+'/'+n),bytes:fs.existsSync(base+'/'+n)?read(base+'/'+n).length:0}));
const pass=old.every(x=>x.match)&&inputs.every(x=>x.match)&&task.match&&rootBindings.every(x=>x.match)&&frozen.every(x=>x.all_match)&&aliases.every(x=>x.match)&&outputAliases.every(x=>x.match)&&roles.every(x=>x.completed_prior_status)&&requiredChecks.every(x=>x.exists&&x.bytes>0);
const report={utc:new Date().toISOString(),status:pass?'PASS':'FAIL',scope:'Exact artifact integrity and owned role completion only; not mathematical correctness or Goal/archive state',old_protected_count:old.length,old_protected_all_match:old.every(x=>x.match),initial_input_count:inputs.length,initial_inputs_all_match:inputs.every(x=>x.match),task,rootBindings,frozen,mathematical_aliases:aliases,reviewer_output_aliases:outputAliases,roles,required:requiredChecks,old_protected_checks:old,input_checks:inputs,upstream_queues:'UNKNOWN'};
fs.writeFileSync(base+'/evidence/FINAL_INTEGRITY.json',JSON.stringify(report,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({status:report.status,protected:old.length,protected_match:report.old_protected_all_match,pins:inputs.length,pins_match:report.initial_inputs_all_match,frozen:frozen.map(x=>({manifest:x.manifest,entries:x.checks.length,all_match:x.all_match})),roles_completed:roles.filter(x=>x.completed_prior_status).length,alias_count:outputAliases.length}));
if(!pass)process.exitCode=2;

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const stage=path.resolve('results/c018_topology/T006');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const old=JSON.parse(fs.readFileSync(path.join(stage,'evidence','OLD_BOUNDARY_HASHES.json'),'utf8'));
const oldChecks=old.files.map(x=>{try{const b=fs.readFileSync(x.path);return {path:x.path,match:b.length===x.bytes&&sha(b)===x.sha256};}catch(e){return {path:x.path,match:false,error:String(e)};}});
const freezes=[];
for(const name of fs.readdirSync(stage).filter(n=>/^submission\d+$/.test(n))){
 const p=path.join(stage,name,'FREEZE_BINDING.json');
 const b=JSON.parse(fs.readFileSync(p,'utf8'));
 freezes.push({name,files:b.files.map(x=>{const raw=fs.readFileSync(path.join(stage,name,x.path));return {path:x.path,match:raw.length===x.bytes&&sha(raw)===x.sha256};})});
}
const aliases=JSON.parse(fs.readFileSync(path.join(stage,'evidence','B_MATH_ALIAS_BINDING.json'),'utf8'));
const aliasMatch=sha(fs.readFileSync(aliases.source))===aliases.sha256&&sha(fs.readFileSync(aliases.alias))===aliases.sha256;
const c095=JSON.parse(fs.readFileSync('inputs/c101/C095_v003/DEPENDENCY_BINDING.json','utf8').replace(/^\uFEFF/,''));
const depChecks=c095.files.map(x=>{const raw=fs.readFileSync(x.staged_path);return {path:x.staged_path,match:raw.length===x.bytes&&sha(raw)===x.sha256};});
const initial=JSON.parse(fs.readFileSync(path.join(stage,'evidence','INPUT_MANIFEST_INITIAL.json'),'utf8'));
const inputs=initial.entries.map(x=>{const raw=fs.readFileSync(x.staged_path);return {path:x.staged_path,match:raw.length===x.bytes&&sha(raw)===x.sha256};});
const taskMatch=sha(fs.readFileSync('data/c018_topology/T006.refs/USER_TASK.md'))===initial.input_task_sha256;
const boundaryMatch=sha(fs.readFileSync('BOUNDARY_C101.json'))===sha(fs.readFileSync(path.join(stage,'evidence','BOUNDARY_INITIAL.json')));
const report={utc:new Date().toISOString(),protected_old_files:oldChecks.length,old_unchanged:oldChecks.every(x=>x.match),old_failures:oldChecks.filter(x=>!x.match),freezes,all_freezes_unchanged:freezes.every(x=>x.files.every(y=>y.match)),mathematical_alias_byte_exact:aliasMatch,c095_dependency_files:depChecks.length,c095_bytes_unchanged:depChecks.every(x=>x.match),c095_failures:depChecks.filter(x=>!x.match),initial_input_files:inputs.length,initial_inputs_unchanged:inputs.every(x=>x.match),initial_input_failures:inputs.filter(x=>!x.match),task_unchanged:taskMatch,unified_boundary_unchanged:boundaryMatch,goal_status:'Not queried or changed by mathematical lead; root-owned',hidden_upstream_queue:'UNKNOWN'};
const target=path.join(stage,'evidence','FINAL_INTEGRITY.json');
fs.writeFileSync(target,JSON.stringify(report,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(report,null,2));
if(!report.old_unchanged||!report.all_freezes_unchanged||!aliasMatch||!report.c095_bytes_unchanged||!report.initial_inputs_unchanged||!taskMatch||!boundaryMatch)process.exitCode=1;

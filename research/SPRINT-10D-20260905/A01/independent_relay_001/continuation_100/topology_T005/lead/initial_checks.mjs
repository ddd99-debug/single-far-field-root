import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';
const b='results/c018_topology/T005',sha=x=>crypto.createHash('sha256').update(x).digest('hex');fs.mkdirSync(b+'/evidence',{recursive:true});
const raw=fs.readFileSync('INPUT_MANIFEST_C100.json'),m=JSON.parse(raw);
const checks=m.inputs.map(f=>{const v=fs.readFileSync(f.native_path);return{path:f.native_path,bytes:v.length,sha256:sha(v),ok:v.length===f.bytes&&sha(v)===f.sha256};});
const task=fs.readFileSync('data/c018_topology/T005.refs/USER_TASK.md'),old=[];
function walk(p){if(!fs.existsSync(p))return;const s=fs.lstatSync(p);if(s.isSymbolicLink())return;if(s.isDirectory()){for(const n of fs.readdirSync(p))walk(path.join(p,n));}else{const v=fs.readFileSync(p);old.push({path:p.replaceAll('\\','/'),bytes:v.length,sha256:sha(v)});}}
for(const t of ['T001','T002','T003','T004'])for(const prefix of ['results/c018_topology/','memory/c018_topology/'])walk(prefix+t);
for(const p of ['.codex','.agents','AGENTS.md','FINAL_READY.json','.mcp.json'])walk(p);
for(const [name,v] of [['INPUT_MANIFEST_INITIAL.json',raw],['BOUNDARY_INITIAL.json',fs.readFileSync('BOUNDARY_C100.json')],['INPUT_CHECK.json',JSON.stringify({utc:new Date().toISOString(),checks,all_match:checks.every(x=>x.ok),task:{bytes:task.length,sha256:sha(task),ok:task.length===m.task_bytes&&sha(task)===m.task_sha256}},null,2)+'\n'],['OLD_BOUNDARY_HASHES.json',JSON.stringify({utc:new Date().toISOString(),files:old},null,2)+'\n']])fs.writeFileSync(b+'/evidence/'+name,v,{flag:'wx'});
console.log(JSON.stringify({pins:checks.length,all_match:checks.every(x=>x.ok),task_match:task.length===m.task_bytes&&sha(task)===m.task_sha256,protected_files:old.length}));
if(checks.some(x=>!x.ok)||task.length!==m.task_bytes||sha(task)!==m.task_sha256)process.exitCode=2;

import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';
const base='results/c018_topology/T006',sha=b=>crypto.createHash('sha256').update(b).digest('hex');
fs.mkdirSync(base+'/evidence',{recursive:true});
const raw=fs.readFileSync('INPUT_MANIFEST_C101.json'),manifest=JSON.parse(raw);
const checks=manifest.entries.map(f=>{const b=fs.readFileSync(f.staged_path);return{path:f.staged_path,bytes:b.length,sha256:sha(b),match:b.length===f.bytes&&sha(b)===f.sha256};});
const task=fs.readFileSync('data/c018_topology/T006.refs/USER_TASK.md');
const old=[];function walk(p){if(!fs.existsSync(p))return;const s=fs.lstatSync(p);if(s.isSymbolicLink())return;if(s.isDirectory())for(const n of fs.readdirSync(p))walk(path.join(p,n));else{const b=fs.readFileSync(p);old.push({path:p.replaceAll('\\','/'),bytes:b.length,sha256:sha(b)});}}
for(const t of ['T001','T002','T003','T004','T005'])for(const p of ['results/c018_topology/','memory/c018_topology/'])walk(p+t);
for(const p of ['.codex','.agents','AGENTS.md','FINAL_READY.json','.mcp.json'])walk(p);
for(const [n,b] of [['INPUT_MANIFEST_INITIAL.json',raw],['BOUNDARY_INITIAL.json',fs.readFileSync('BOUNDARY_C101.json')],['INPUT_CHECK.json',JSON.stringify({utc:new Date().toISOString(),baseline:manifest.baseline,checks,all_match:checks.every(x=>x.match),task:{bytes:task.length,sha256:sha(task),match:sha(task)===manifest.input_task_sha256},git_state:'Not read or operated; baseline is root-pinned provenance, not a math-role live Git attestation'},null,2)+'\n'],['OLD_BOUNDARY_HASHES.json',JSON.stringify({utc:new Date().toISOString(),files:old},null,2)+'\n']])fs.writeFileSync(base+'/evidence/'+n,b,{flag:'wx'});
console.log(JSON.stringify({pins:checks.length,all_match:checks.every(x=>x.match),task_match:sha(task)===manifest.input_task_sha256,protected_files:old.length}));
if(checks.some(x=>!x.match)||sha(task)!==manifest.input_task_sha256)process.exitCode=2;

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const stage=path.resolve('results/c018_topology/T008');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const manifest=JSON.parse(fs.readFileSync('INPUT_MANIFEST_C103.json','utf8').replace(/^\uFEFF/,''));
const checks=manifest.entries.map(x=>{const b=fs.readFileSync(x.staged_path);return {...x,actual_bytes:b.length,actual_sha256:sha(b),match:b.length===x.bytes&&sha(b)===x.sha256};});
const task=fs.readFileSync('data/c018_topology/T008.refs/USER_TASK.md'),problem=fs.readFileSync('data/c018_topology/T008.md');
const files=[];function visit(p){if(!fs.existsSync(p))return;if(fs.statSync(p).isDirectory()){for(const n of fs.readdirSync(p).sort())visit(path.join(p,n));}else{const b=fs.readFileSync(p);files.push({path:p.replaceAll('\\','/'),bytes:b.length,sha256:sha(b)});}}
for(const p of ['.codex','.agents','AGENTS.md','.mcp.json','FINAL_READY.json'])visit(p);
for(let n=1;n<=7;n++){visit('results/c018_topology/T00'+n);visit('memory/c018_topology/T00'+n);}
const report={utc:new Date().toISOString(),input_files:checks.length,all_input_match:checks.every(x=>x.match),task_sha256:sha(task),task_matches_manifest:sha(task)===manifest.input_task_sha256,problem_contains_entire_task_as_suffix:problem.toString('utf8').endsWith(task.toString('utf8')),checks};
for(const [name,value]of [['INITIAL_INPUT_CHECK.json',report],['OLD_BOUNDARY_HASHES.json',{utc:report.utc,files}]])fs.writeFileSync(path.join(stage,'evidence',name),JSON.stringify(value,null,2)+'\n',{flag:'wx'});
for(const [s,d]of [['INPUT_MANIFEST_C103.json','INPUT_MANIFEST_INITIAL.json'],['BOUNDARY_C103.json','BOUNDARY_INITIAL.json']])fs.writeFileSync(path.join(stage,'evidence',d),fs.readFileSync(s),{flag:'wx'});
console.log(JSON.stringify({input_files:checks.length,all_input_match:report.all_input_match,task_matches_manifest:report.task_matches_manifest,problem_contains_entire_task_as_suffix:report.problem_contains_entire_task_as_suffix,protected_files:files.length}));
if(!report.all_input_match||!report.task_matches_manifest||!report.problem_contains_entire_task_as_suffix)process.exitCode=1;

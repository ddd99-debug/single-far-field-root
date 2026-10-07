// Current-stage operational byte inventory only; never a mathematical replay.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),stage='results/c018_topology/T011';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(path.join(root,p));
function walk(dir){if(!fs.existsSync(path.join(root,dir)))return [];return fs.readdirSync(path.join(root,dir),{withFileTypes:true}).flatMap(e=>{const p=dir+'/'+e.name;if(e.isSymbolicLink())throw Error('Symlink:'+p);return e.isDirectory()?walk(p):[p];});}
fs.mkdirSync(path.join(root,stage,'execution_evidence'),{recursive:true});
function write(p,o){fs.writeFileSync(path.join(root,stage,p),JSON.stringify(o,null,2)+'\n',{flag:'wx'});}
const manifest=JSON.parse(read('INPUT_MANIFEST_C106.json').toString());
const mismatches=manifest.entries.flatMap(e=>{const b=read(e.staged_path);return b.length===e.bytes&&hash(b)===e.sha256?[]:[{path:e.staged_path,bytes:b.length,sha256:hash(b)}];});
write('execution_evidence/INPUT_CHECK_001.json',{utc:new Date().toISOString(),manifest_sha256:hash(read('INPUT_MANIFEST_C106.json')),entries:manifest.entries.length,mismatches,task_sha256:hash(read('data/c018_topology/T011.md')),refs_task_sha256:hash(read('data/c018_topology/T011.refs/USER_TASK.md')),boundary_sha256:hash(read('BOUNDARY_C106.json'))});
const prior=[...walk('results/c018_topology').filter(p=>!p.startsWith(stage+'/')),...walk('memory/c018_topology').filter(p=>!p.startsWith('memory/c018_topology/T011/')),...walk('.agents'),...walk('.codex'),...['AGENTS.md','FINAL_READY.json'].filter(p=>fs.existsSync(path.join(root,p)))];
write('execution_evidence/PROTECTED_INITIAL.json',{utc:new Date().toISOString(),scope:'Prior topology results/memory, local .agents/.codex, AGENTS and old root marker; hashes only',entries:[...new Set(prior)].sort().map(p=>({path:p,bytes:read(p).length,sha256:hash(read(p))}))});
console.log(JSON.stringify({input_entries:manifest.entries.length,mismatches,protected_entries:prior.length,mathematical_computations:0}));

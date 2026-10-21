// Local byte/readback checks only; not a mathematical or native verification.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=process.cwd(),base='results/c156/';
function inside(r){const p=path.resolve(root,r),q=path.relative(root,p);
  if(q==='..'||q.startsWith('..'+path.sep)||path.isAbsolute(q))throw Error('outside workspace');return p;}
const read=r=>fs.readFileSync(inside(r));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const json=r=>JSON.parse(read(r).toString('utf8').replace(/^\uFEFF/,''));
const writeNew=(r,b)=>fs.writeFileSync(inside(r),b,{flag:'wx'});
function assert(p,m){if(!p)throw Error(m);}
const findings=[];
const sources=json('data/c156.refs/FIXED_SOURCE_MAP.json');
for(const s of sources){const b=read(s.local);assert(b.length===s.bytes&&sha(b)===s.sha256,'source mismatch '+s.local);}
assert(sources.length===53,'unexpected source count');
findings.push('53/53 fixed source objects retain exact lengths and SHA-256.');
const old=read(base+'PRE_FOLLOWTHROUGH.sha256').toString('utf8').trim().split(/\r?\n/);
for(const line of old){const match=line.match(/^([0-9a-f]{64})\s+(.+)$/);assert(match,'bad preserved manifest');
  assert(sha(read(match[2]))===match[1],'changed initial artifact '+match[2]);}
assert(old.length===5,'unexpected preserved count');
findings.push('5/5 initial mathematical artifacts remain byte-identical.');
const assembly=json(base+'FROZEN_ASSEMBLY.json');
for(const item of assembly.embedded_bodies){
  const container=read(item.container),body=read(item.path);
  assert(body.length===item.bytes&&sha(body)===item.sha256,'changed embedded source '+item.path);
  assert(container.subarray(item.offset,item.offset+item.bytes).equals(body),'non-verbatim body '+item.path);
}
for(const item of assembly.outputs)assert(sha(read(item.path))===item.sha256,'changed assembled output');
findings.push(assembly.embedded_bodies.length+' embedded bodies are raw-byte equal, including the complete original target.');
const required=['PHYSICAL_EQUIVALENCE.md','BLOCK_AND_FORCING.md','DEFECT_CONSTRUCTION.md',
  'NONZERO_CERTIFICATE.md','CALIBRATION.md','FOLLOWTHROUGH_RADIATION_DUAL.md',
  'STATEMENT.md','PROOF.md','DEPENDENCIES.md','SCOPE.md','FIRST_UNPROVED.md',
  'RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','OPERATIONS.md',
  'scripts/exact_checks.js','scripts/exact_checks.py','logs/exact_checks.log','logs/python_attempt.md'];
required.forEach(r=>assert(read(base+r).length>0,'missing/empty '+r));
assert(!fs.existsSync(inside(base+'blueprint_verified.md')),'unapproved verified artifact exists');
const delta=json(base+'STATE_DELTA.json');
assert(delta.terminal_verdict==='CHECKPOINT'&&!delta.main_target_resolved&&delta.nonzero_certificate==='NONE','status mismatch');
assert(delta.independent_verification.required&&!delta.independent_verification.author_verifier_launched,'verification status mismatch');
assert(read(base+'SCOPE.md').toString('utf8').includes('coordinator will arrange distinct native verification after author completion.'),'status clarification missing');
findings.push('Required packet objects present; no verified blueprint; no new physical exclusion claimed.');
const meta=json('memory/c156/meta.json');
assert(path.resolve(meta.workspace)===path.resolve(root),'memory workspace mismatch');
const memDir=inside('memory/c156'),memFiles=fs.readdirSync(memDir).filter(n=>fs.statSync(path.join(memDir,n)).isFile()).sort();
const memSnapshot={observed_utc:new Date().toISOString(),workspace:root,problem_id:'c156',
  files:memFiles.map(n=>{const r='memory/c156/'+n,b=read(r);return {path:r,bytes:b.length,sha256:sha(b)};})};
writeNew(base+'MEMORY_SNAPSHOT.json',JSON.stringify(memSnapshot,null,2)+'\n');
findings.push('Native memory path matches the current workspace; final channel hashes snapshotted.');
const rb={observed_utc:new Date().toISOString(),kind:'BYTE_READBACK_ONLY_NOT_PROOF_VERIFICATION',
  passed:true,findings,source_objects:53,preserved_initial_artifacts:5,
  original_statement_raw_byte_equal:true,terminal_verdict:'CHECKPOINT',
  native_verification:'NOT_RUN_IN_AUTHOR_ONLY_TURN; coordinator will arrange after author completion'};
writeNew(base+'READBACK.json',JSON.stringify(rb,null,2)+'\n');
const log=findings.map(s=>'PASS: '+s).join('\n')+'\nSCOPE: byte integrity and packet completeness only.\n';
writeNew(base+'logs/final_readback.log',log);
function walk(r){return fs.readdirSync(inside(r),{withFileTypes:true}).flatMap(e=>{
  const s=r+'/'+e.name;return e.isDirectory()?walk(s):[s];});}
const files=walk(base.slice(0,-1)).filter(r=>r!==base+'CHECKSUMS.sha256').sort();
const manifest=files.map(r=>sha(read(r))+'  '+r).join('\n')+'\n';
writeNew(base+'CHECKSUMS.sha256',manifest);
for(const line of read(base+'CHECKSUMS.sha256').toString('utf8').trim().split('\n')){
  const m=line.match(/^([0-9a-f]{64})  (.+)$/);assert(m&&sha(read(m[2]))===m[1],'manifest readback');
}
process.stdout.write(log+'PASS: '+files.length+' result files hashed and manifest read back; manifest excludes itself.\n');

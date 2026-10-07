import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import readline from 'node:readline';
const root=process.cwd();
const rel='results/c018_topology/T012/authors/A';
const out=path.resolve(root,rel);
const inside=(p,base)=>p===base||p.startsWith(base+path.sep);
const resolveRead=p=>{const a=path.resolve(root,p);if(!inside(a,root))throw Error('read escapes workspace');return a;};
const write=(p,s)=>{const a=path.resolve(out,p);if(!inside(a,out))throw Error('write escapes A');fs.writeFileSync(a,s);};
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const sources=[
  ['data/c018_topology/T012.md','FULL_TASK'],
  ['data/c018_topology/T012.refs/USER_TASK.md','FULL_TASK'],
  ['BOUNDARY_C107.json','FULL_TASK'],
  ['INPUT_MANIFEST_C107.json','FULL_INPUT_MANIFEST'],
  ['inputs/c107/continuation_106/RESUME.md','FULL_CONTEXT_ONLY'],
  ['results/c018_topology/T012/ACTUAL_GEOMETRY_AND_SOURCE.md','FULL_FIXED_OBJECT'],
  ['results/c018_topology/T012/lead/PHYSICAL_OBJECT_FOR_SCREEN_001.md','FULL_FIXED_OBJECT'],
  ['results/c018_topology/T012/lead/TARGETED_SCOPE_001.md','FULL_PRIOR_SCREEN'],
  ['results/c018_topology/T012/corpus_gate/C106_NOVELTY_MATRIX.md','FULL_PRIOR_SCREEN'],
  ['results/c018_topology/T012/corpus_gate/CORPUS_GATE_STATUS.json','FULL_PRIOR_SCREEN'],
  ['results/c018_topology/T012/corpus_gate/N_RELEVANT_ROUTE_SCREEN_v001.json','FULL_PRIOR_SCREEN'],
  ['results/c018_topology/T012/corpus_gate/TARGETED_PHYSICAL_SCREEN_001.md','FULL_PRIOR_SCREEN'],
  ['results/c018_topology/T012/corpus_gate/TARGETED_PHYSICAL_SCREEN_002.md','FULL_PRIOR_SCREEN'],
  ['inputs/c107/corpus_text/5f6e47367109f450317b7f412056abcd9f21c665.txt','FULL_C069_STATEMENT'],
  ['inputs/c107/corpus_text/c81550f7d2eacffa95bd38a15c73a9ef4ba989ba.txt','FULL_C069_PROOF_AND_FOUNDATIONS'],
  ['inputs/c107/corpus_text/e5084759b41dcde310426fb3d23b3cbde9c2b432.txt','FULL_C072_STATEMENT_SCOPE_COMPARISON'],
  ['inputs/c107/corpus_text/454d5d9a18e35c4a1317fa79e98e3da115726c41.txt','FULL_C072_PROOF_SCOPE_COMPARISON'],
  ['inputs/c107/corpus_text/af09427b0c5d05e6d16cfdc7d7c0c1fbaf3f4977.txt','FULL_C065_PROOF_AND_FOUNDATION'],
  ['inputs/c107/corpus_text/65193456052491e784c691736dfb1d08453a4251.txt','FULL_B_ACTUAL_TORUS_ATTEMPT_SCOPE'],
  ['inputs/c107/corpus_text/44b10807ff5f6416dce4922fb053477d3c82c2bf.txt','FULL_B_AUXILIARY_SEED_SCOPE'],
  ['inputs/c107/corpus_text/6087d9999eeb63da885cc7bc75feabc4d4fc7cc0.txt','FULL_C099_SOURCE_ANNIHILATOR_COMPARISON'],
  ['inputs/c107/corpus_text/65d9288b3bc168e004cf5577084035f2cf162f92.txt','FULL_C099_REAL_RANGE_PROOF'],
  ['inputs/c107/C033/EXPOSED_COMPONENT_COMPLETE.md','FULL_C033_SCOPE_COMPARISON'],
  ['.agents/skills/obtain-immediate-conclusions/SKILL.md','FULL_LOCAL_SKILL'],
  ['.agents/skills/construct-counterexamples/SKILL.md','FULL_LOCAL_SKILL'],
  ['.agents/skills/search-math-results/SKILL.md','FULL_LOCAL_SKILL'],
  ['results/c018_topology/T012/authors/P/SHARED_WITH_LEAD_AND_A_001.md','FULL_AFTER_INDEPENDENT_ATTACK_PEER_EXPOSURE']
];
const wanted=new Set(sources.filter(([p])=>p.includes('/corpus_text/')).map(([p])=>path.basename(p,'.txt')));
const aliases=new Map();
const input=readline.createInterface({input:fs.createReadStream(resolveRead('inputs/c107/BLOB_INDEX.jsonl')),crlfDelay:Infinity});
for await(const line of input){if(!line.trim())continue;const r=JSON.parse(line);if(wanted.has(r.blob_oid))aliases.set(r.blob_oid,r);}
const records=sources.map(([p,read_level])=>{const bytes=fs.readFileSync(resolveRead(p));const sha256=hash(bytes);const oid=p.includes('/corpus_text/')?path.basename(p,'.txt'):null;const a=oid?aliases.get(oid):null;if(a&&a.sha256!==sha256)throw Error('input hash mismatch '+p);return {path:p,read_level,sha256,bytes:bytes.length,lines:bytes.toString('utf8').split(/\r?\n/).length,blob_oid:oid,aliases:a?.aliases??[],minimal_locatable_commits:a?.minimal_locatable_commits??[],source_read_is_not_acceptance:true};});
write('SOURCE_EXPOSURE.json',JSON.stringify({role:'A_C107_AUTHOR',captured_utc:new Date().toISOString(),sources:records,scope_limit:'Only these sources read in full by A. N coverage is not A coverage; C104/legacy source bodies were not independently read by A and are not imported proofs. No whole-corpus audit or novelty certificate.',corpus_index:'Read as metadata to bind only explicitly selected source blobs; no corpus code executed.',peer_exposure:'Current P shared001 only, after independent initial derivations; not eligible for fresh review.'},null,2)+'\n');
const walk=d=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);
const excluded=new Set(['CHECKSUMS.sha256','SEAL_RECEIPT.json']);
const files=walk(out).filter(p=>!excluded.has(path.relative(out,p).replaceAll('\\','/'))).sort();
const rows=files.map(p=>({file:path.relative(out,p).replaceAll('\\','/'),sha256:hash(fs.readFileSync(p))}));
write('CHECKSUMS.sha256',rows.map(r=>`${r.sha256}  ${r.file}`).join('\n')+'\n');
for(const r of rows){if(hash(fs.readFileSync(path.join(out,r.file)))!==r.sha256)throw Error('readback mismatch '+r.file);}
const receipt={role:'A_C107_AUTHOR',utc:new Date().toISOString(),source_bindings:records.length,artifact_files:rows.length,all_artifact_hashes_read_back:true,checksum_file_sha256:hash(fs.readFileSync(path.join(out,'CHECKSUMS.sha256'))),pending_requests:0,children:0,verification:'NOT_SUBMITTED',status:'CHECKPOINT',root_or_parent_lifecycle_actions_performed:false};
write('SEAL_RECEIPT.json',JSON.stringify(receipt,null,2)+'\n');
console.log(JSON.stringify(receipt,null,2));

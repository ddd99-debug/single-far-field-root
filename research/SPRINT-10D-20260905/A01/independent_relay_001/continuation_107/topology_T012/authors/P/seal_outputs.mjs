import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root=process.cwd();
const out=path.resolve(root,'results/c018_topology/T012/authors/P');
const expected='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T012/authors/P';
if(out.replaceAll('\\','/').toLowerCase()!==expected.toLowerCase())throw Error('wrong output boundary');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const excluded=new Set(['CHECKSUMS.sha256','HASH_READBACK.json','evidence/SEAL_REQUEST_OUTPUT.json']);
function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>{const p=path.join(d,e.name);if(e.isSymbolicLink())throw Error('no symlink traversal');return e.isDirectory()?walk(p):[p];});}
const rows=walk(out).map(p=>({path:path.relative(out,p).replaceAll('\\','/'),abs:p})).filter(e=>!excluded.has(e.path)).sort((a,b)=>a.path.localeCompare(b.path)).map(e=>({...e,sha256:sha(fs.readFileSync(e.abs))}));
const seal=rows.map(e=>e.sha256+'  '+e.path).join('\n')+'\n';
fs.writeFileSync(path.join(out,'CHECKSUMS.sha256'),seal);
const readback=fs.readFileSync(path.join(out,'CHECKSUMS.sha256'),'utf8').trim().split('\n').map(line=>{const [hash,...rest]=line.split('  ');const rel=rest.join('  ');const abs=path.resolve(out,rel);if(!abs.startsWith(out+path.sep))throw Error('invalid checksum target');return {path:rel,matches:sha(fs.readFileSync(abs))===hash};});
if(readback.some(e=>!e.matches))throw Error('checksum readback mismatch');
const report={utc:new Date().toISOString(),role:'P_C107_AUTHOR',file_count:rows.length,all_matches:true,checksum_file_sha256:sha(Buffer.from(seal)),excluded_from_recursive_seal:[...excluded],required_artifacts:['RESULT.md','STATE_DELTA.json','ROLE_REGISTRY.json','DERIVATION_001.md','DEPENDENCY_GRAPH.mmd','EXPOSURE_MANIFEST.json'].map(p=>({path:p,present:fs.existsSync(path.join(out,p))})),readback};
fs.writeFileSync(path.join(out,'HASH_READBACK.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify({utc:report.utc,file_count:rows.length,all_matches:true,checksum_file_sha256:report.checksum_file_sha256,owned_pending_requests:0,lifecycle:'Parent to join/close; no Goal action'},null,2));


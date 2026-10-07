import fs from 'node:fs';import crypto from 'node:crypto';
const base='results/c018_topology/T004/evidence',sha=v=>crypto.createHash('sha256').update(v).digest('hex');
const name='INPUT_INCREMENT_C099_003_OPTICAL.json',raw=fs.readFileSync(name),m=JSON.parse(raw);
const checks=m.files.map(f=>{const b=fs.readFileSync(f.native_path);return{path:f.native_path,bytes:b.length,sha256:sha(b),ok:b.length===f.bytes&&sha(b)===f.sha256};});
const prior=['STATEMENT.md','PROOF.md','SOURCES_AND_NOVELTY.md'].map(n=>{const p='results/c018_topology/T002/authors/B/'+n,b=fs.readFileSync(p);return{path:p,bytes:b.length,sha256:sha(b),use:'read-only directed historical scope comparison; author-only original, no inherited acceptance'};});
fs.writeFileSync(base+'/'+name,raw,{flag:'wx'});
fs.writeFileSync(base+'/INCREMENT_CHECK_003_AND_PRIOR_B.json',JSON.stringify({utc:new Date().toISOString(),manifest_sha256:sha(raw),all_match:checks.every(x=>x.ok),checks,prior},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({pins:checks.length,all_match:checks.every(x=>x.ok),prior_scope_files:prior.length}));

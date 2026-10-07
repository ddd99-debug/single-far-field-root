import fs from 'node:fs';import crypto from 'node:crypto';
const b='results/c018_topology/T004/evidence',sha=v=>crypto.createHash('sha256').update(v).digest('hex');
const results=[];
for(const name of ['INPUT_INCREMENT_C099_001_MATH004.json','INPUT_INCREMENT_C099_002_ROTATIONAL.json']){
 const raw=fs.readFileSync(name),m=JSON.parse(raw);
 const checks=m.files.map(f=>{const v=fs.readFileSync(f.native_path);return{path:f.native_path,bytes:v.length,sha256:sha(v),ok:v.length===f.bytes&&sha(v)===f.sha256};});
 results.push({name,manifest_sha256:sha(raw),checks,all_match:checks.every(x=>x.ok)});
 fs.writeFileSync(b+'/'+name,raw,{flag:'wx'});
}
fs.writeFileSync(b+'/INCREMENT_CHECK_001_002.json',JSON.stringify({utc:new Date().toISOString(),results},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(results.map(r=>({name:r.name,count:r.checks.length,all_match:r.all_match}))));
if(results.some(r=>!r.all_match))process.exitCode=2;

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const roles=process.argv.slice(2);
if(!roles.length||roles.some(r=>!['A','B','C'].includes(r))) throw Error('Explicit author roles required');
const out=[];
for(const role of roles){
 const base=path.resolve('results/c018_topology/T006/authors',role);
 const lines=fs.readFileSync(path.join(base,'CHECKSUMS.sha256'),'utf8').trim().split(/\r?\n/);
 const checks=lines.map(line=>{const m=line.match(/^([a-f0-9]{64})\s+(.+)$/i);if(!m)throw Error('bad checksum line');const file=path.resolve(base,m[2]);if(!file.startsWith(base+path.sep))throw Error('outside role');return {path:m[2],match:sha(fs.readFileSync(file))===m[1].toLowerCase()};});
 out.push({role,checked:checks.length,all_match:checks.every(x=>x.match),checks});
}
const result={utc:new Date().toISOString(),roles:out};
const name='results/c018_topology/T006/evidence/ROLE_HASH_CHECK_'+roles.join('')+'.json';
fs.writeFileSync(name,JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(out.map(({role,checked,all_match})=>({role,checked,all_match}))));

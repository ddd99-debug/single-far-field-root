// Lossless mathematical-certificate aliases, never raw model/config streams.
// node this.mjs OUTPUT_SUBDIRECTORY INPUT_MATH_LOG [INPUT_MATH_LOG ...]
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root=path.resolve('results/c018_topology/T003');
const [destination,...sources]=process.argv.slice(2);
if(!destination||!sources.length)throw Error('destination and explicit mathematical log inputs required');
const within=p=>{const q=path.resolve(p);if(q!==root&&!q.startsWith(root+path.sep))throw Error('outside T003');return q;};
const out=within(destination);fs.mkdirSync(out,{recursive:true});
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const manifest={purpose:'byte-exact mathematical certificate aliases; no model/private event streams',part_limit_bytes:900000,created_utc:new Date().toISOString(),files:[]};
for(const source of sources){
 const p=within(source),b=fs.readFileSync(p),base=path.basename(p).replace(/\.jsonl$/,'');
 const parts=[];
 for(let start=0,index=1;start<b.length;start+=900000,index++){
  const bytes=b.subarray(start,Math.min(start+900000,b.length));
  const name=`${base}.part${String(index).padStart(3,'0')}.txt`;
  fs.writeFileSync(path.join(out,name),bytes,{flag:'wx'});
  parts.push({order:index,file:name,offset:start,bytes:bytes.length,sha256:hash(bytes)});
 }
 const joined=Buffer.concat(parts.map(v=>fs.readFileSync(path.join(out,v.file))));
 if(!joined.equals(b))throw Error('alias concatenation mismatch');
 manifest.files.push({original_path:path.relative(process.cwd(),p).split(path.sep).join('/'),original_bytes:b.length,original_sha256:hash(b),concatenation:'raw binary concatenation of parts in ascending order; no inserted separators or newline changes',parts});
}
fs.writeFileSync(path.join(out,'MATHEMATICAL_LOG_BINDINGS.json'),JSON.stringify(manifest,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(manifest,null,2));

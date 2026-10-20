'use strict';
const fs=require('fs'), path=require('path'), crypto=require('crypto');
const root=path.resolve(__dirname,'../../..');
const entries=JSON.parse(fs.readFileSync(path.join(root,'data/c155.refs/FIXED_SOURCE_MAP.json'),'utf8'));
const digest=(a,b)=>crypto.createHash(a).update(b).digest('hex');
const out=entries.map(e=>{
 const p=path.resolve(root,e.local);
 if(!p.startsWith(root+path.sep)) throw Error('outside workspace');
 const b=fs.readFileSync(p), sha=digest('sha256',b);
 const blob=digest('sha1',Buffer.concat([Buffer.from(`blob ${b.length}\0`),b]));
 return {id:e.id,local:e.local,commit:e.commit,source_path:e.path,bytes:b.length,
  sha256:sha,git_blob_sha1:blob,matches:b.length===e.bytes&&sha===e.sha256&&blob===e.git_blob_sha1};
});
const result={at:new Date().toISOString(),kind:'identity only; not reading or proof verification',
 workspace:root,all_match:out.every(e=>e.matches),entries:out};
fs.writeFileSync(path.join(root,'results/c155/INPUT_BYTE_AUDIT.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({objects:out.length,all_match:result.all_match}));
if(!result.all_match) process.exitCode=1;

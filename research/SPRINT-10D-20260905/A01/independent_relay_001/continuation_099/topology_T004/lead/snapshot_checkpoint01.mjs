import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';
const root='results/c018_topology/T004',dest=root+'/checkpoints/research01',sha=x=>crypto.createHash('sha256').update(x).digest('hex');
fs.mkdirSync(dest,{recursive:true});const files=[];
for(const role of ['A','B','C']){
 const dir=root+'/authors/'+role;
 for(const n of fs.readdirSync(dir).sort()){
  if(!n.endsWith('.md')||!fs.statSync(path.join(dir,n)).isFile())continue;
  const source=dir+'/'+n,v=fs.readFileSync(source),target=dest+'/'+role+'/'+n;
  fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v,{flag:'wx'});
  files.push({source,target,bytes:v.length,sha256:sha(v)});
 }
}
fs.writeFileSync(dest+'/BINDING.json',JSON.stringify({utc:new Date().toISOString(),status:'MUTABLE_AUTHOR_DRAFT_SNAPSHOT_NOT_SUBMISSION',files},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({saved:files.length,status:'author-research snapshot; not a theorem freeze'}));

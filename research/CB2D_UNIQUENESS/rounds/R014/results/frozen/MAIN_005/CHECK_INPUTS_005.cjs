'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=process.cwd(),out=path.join(root,'results/R014_MAIN');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const records=[];
for(const packet of ['C_004','P_004','R_004','R_005']){
  const dir=path.join(root,'input/inbox',packet);
  const manifest=fs.readFileSync(path.join(dir,'FROZEN_MANIFEST.json'));
  const obj=JSON.parse(manifest);
  const files=obj.files.map(e=>{
    const p=path.resolve(dir,e.path);
    if(!p.startsWith(dir+path.sep))throw Error('manifest path outside packet');
    const b=fs.readFileSync(p),sha=hash(b);
    if(sha!==e.sha256||b.length!==e.bytes)throw Error('binding mismatch '+p);
    return {path:path.relative(root,p).replaceAll('\\','/'),sha256:sha,bytes:b.length};
  });
  records.push({packet,manifest_sha256:hash(manifest),files});
}
const own=fs.readdirSync(out).filter(n=>!n.includes('005')).map(n=>{
  const p=path.join(out,n); if(!fs.statSync(p).isFile())return null;
  const b=fs.readFileSync(p);return {path:n,bytes:b.length,sha256:hash(b)};
}).filter(Boolean);
const result={utc:new Date().toISOString(),status:'ALL_FOUR_PACKET_MANIFESTS_MATCH',
  evidence:'Byte verification only, not full proof reading or independent mathematical acceptance.',
  packets:records,prior_own_files:own,
  p005_present:fs.existsSync(path.join(root,'input/inbox/P_005'))};
fs.writeFileSync(path.join(out,'INPUT_CHECKS_005.json'),JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({status:result.status,packets:records.map(x=>({packet:x.packet,files:x.files.length})),
  prior_files:own.length,p005_present:result.p005_present}));

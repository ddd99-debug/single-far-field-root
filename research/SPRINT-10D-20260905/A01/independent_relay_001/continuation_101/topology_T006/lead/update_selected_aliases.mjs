import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const packet=process.argv[2];
if(!/^submission\d+$/.test(packet||''))throw Error('explicit selected packet required');
const stage=path.resolve('results/c018_topology/T006');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const binding=JSON.parse(fs.readFileSync(path.join(stage,packet,'FREEZE_BINDING.json'),'utf8'));
const files=[];
for(const name of ['STATEMENT.md','PROOF.md']){
 const raw=fs.readFileSync(path.join(stage,packet,name)), pin=binding.files.find(x=>x.path===name);
 if(!pin||pin.bytes!==raw.length||pin.sha256!==sha(raw))throw Error('frozen source mismatch');
 fs.writeFileSync(path.join(stage,name),raw);
 files.push({alias:name,source:packet+'/'+name,bytes:raw.length,sha256:sha(raw),transformation:'byte-exact'});
}
const output={utc:new Date().toISOString(),selected_packet:packet,scope:'Restricted local physical exclusion only; evidence status is separate in EVIDENCE_STATUS.md',files};
fs.writeFileSync(path.join(stage,'evidence','SELECTED_ALIAS_BINDING.json'),JSON.stringify(output,null,2)+'\n');
console.log(JSON.stringify(output));

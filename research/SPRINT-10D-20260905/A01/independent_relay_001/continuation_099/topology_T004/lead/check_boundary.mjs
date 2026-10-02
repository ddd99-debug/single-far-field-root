import fs from 'node:fs';
import crypto from 'node:crypto';
const base='results/c018_topology/T004';
const phase=process.argv[2];if(!/^[A-Z0-9_]+$/.test(phase||''))throw Error('explicit new output phase required');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const json=p=>JSON.parse(fs.readFileSync(p));
function check(f){try{const b=fs.readFileSync(f.path);return{path:f.path,bytes:b.length,sha256:sha(b),ok:b.length===f.bytes&&sha(b)===f.sha256};}catch(e){return{path:f.path,ok:false,error:e.code};}}
const old=json(base+'/evidence/OLD_BOUNDARY_HASHES.json').files.map(check);
const initial=json(base+'/evidence/INPUT_CHECK.json').checks;
const increments=json(base+'/evidence/INCREMENT_CHECK_001_002.json').results.flatMap(r=>r.checks);
const third=json(base+'/evidence/INCREMENT_CHECK_003_AND_PRIOR_B.json');
const objects=[];function gather(x){if(Array.isArray(x)){for(const v of x)gather(v);}else if(x&&typeof x==='object'){if(x.path&&x.bytes!==undefined&&x.sha256)objects.push(x);else for(const v of Object.values(x))gather(v);}}
gather(third);
const inputs=[...new Map([...initial,...increments,...objects].map(x=>[x.path,x])).values()].map(check);
const manifest=json(base+'/review_packet01/MANIFEST.json');
const packet=manifest.entries.map(x=>check({...x,path:base+'/review_packet01/'+x.path}));
const taskManifest=json(base+'/evidence/INPUT_MANIFEST_INITIAL.json');
const task=check({path:'data/c018_topology/T004.refs/USER_TASK.md',bytes:taskManifest.task_bytes,sha256:taskManifest.task_sha256});
const out={utc:new Date().toISOString(),phase,scope:'actual read-only byte comparison, not mathematical verification',old_protected_count:old.length,old_protected_all_match:old.every(x=>x.ok),input_and_prior_scope_count:inputs.length,input_and_prior_scope_all_match:inputs.every(x=>x.ok),task,packet_manifest_sha256:sha(fs.readFileSync(base+'/review_packet01/MANIFEST.json')),packet_file_count:packet.length,packet_all_match:packet.every(x=>x.ok),old,inputs,packet};
fs.writeFileSync(base+'/evidence/'+phase+'_BYTE_CHECK.json',JSON.stringify(out,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({utc:out.utc,old_count:old.length,old_all_match:out.old_protected_all_match,input_count:inputs.length,input_all_match:out.input_and_prior_scope_all_match,task_match:task.ok,packet_files:packet.length,packet_all_match:out.packet_all_match,failures:[...old,...inputs,...packet,task].filter(x=>!x.ok)}));
if([...old,...inputs,...packet,task].some(x=>!x.ok))process.exitCode=2;

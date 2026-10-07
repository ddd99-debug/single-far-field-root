import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';
const base='results/c018_topology/T003',sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const original=JSON.parse(fs.readFileSync(base+'/evidence/OLD_BOUNDARY_HASHES.json','utf8'));
const check=f=>{try{const b=fs.readFileSync(f.path);return{path:f.path,ok:b.length===f.bytes&&sha(b)===f.sha256,bytes:b.length,sha256:sha(b)};}catch(e){return{path:f.path,ok:false,error:String(e)};}};
const old=original.files.map(check),inputs=JSON.parse(fs.readFileSync('INPUT_MANIFEST_C098.json','utf8')).map(f=>check({path:f.destination,bytes:f.bytes,sha256:f.sha256}));
const packet=base+'/submission01_equator',binding=JSON.parse(fs.readFileSync(packet+'/BINDING.json','utf8'));
const frozen=binding.files.map(f=>check({...f,path:packet+'/'+f.path}));
const authorChecks=[];
for(const role of ['A','B','C']){const dir=base+'/authors/'+role;const m=JSON.parse(fs.readFileSync(dir+(role==='B'?'/BYTE_BINDING.json':'/BINDING.json'),'utf8'));for(const f of m.files||m.carrying_files)authorChecks.push(check({...f,path:dir+'/'+f.path}));}
const out={checked_utc:new Date().toISOString(),purpose:'byte preservation only; no model/config test',old_frozen_count:old.length,all_old_frozen_unchanged:old.every(x=>x.ok),all_input_pins_unchanged:inputs.every(x=>x.ok),all_submission01_files_unchanged:frozen.every(x=>x.ok),all_author_bound_files_unchanged:authorChecks.every(x=>x.ok),old,inputs,frozen,authorChecks};
const name=process.argv[2]||base+'/evidence/PRESERVATION_CHECK_01.json';
if(!path.resolve(name).startsWith(path.resolve(base)+path.sep))throw Error('output outside T003');
fs.writeFileSync(name,JSON.stringify(out,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({checked_utc:out.checked_utc,old_frozen_count:old.length,all_old_frozen_unchanged:out.all_old_frozen_unchanged,all_input_pins_unchanged:out.all_input_pins_unchanged,all_submission01_files_unchanged:out.all_submission01_files_unchanged,all_author_bound_files_unchanged:out.all_author_bound_files_unchanged,failed:[...old,...inputs,...frozen,...authorChecks].filter(x=>!x.ok)}));
if([...old,...inputs,...frozen,...authorChecks].some(x=>!x.ok))process.exitCode=2;

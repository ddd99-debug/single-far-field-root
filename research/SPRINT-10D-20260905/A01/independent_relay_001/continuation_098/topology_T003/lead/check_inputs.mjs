import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base='results/c018_topology/T003';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const manifest=JSON.parse(fs.readFileSync('INPUT_MANIFEST_C098.json','utf8'));
const inputs=manifest.map(f=>{const b=fs.readFileSync(f.destination);return{path:f.destination,bytes:b.length,sha256:sha(b),ok:b.length===f.bytes&&sha(b)===f.sha256};});
if(inputs.some(x=>!x.ok))throw Error('C098 input mismatch');
function walk(p){if(!fs.existsSync(p))return[];if(fs.statSync(p).isDirectory())return fs.readdirSync(p).flatMap(f=>walk(path.join(p,f)));return[p];}
const frozen=['.codex','AGENTS.md','FINAL_READY.json','GOAL_BINDING.json','results/c018_topology/T001','results/c018_topology/T002','memory/c018_topology/T001','memory/c018_topology/T002'].flatMap(walk).map(p=>{const b=fs.readFileSync(p);return{path:p.replaceAll('\\','/'),bytes:b.length,sha256:sha(b)};});
fs.writeFileSync(base+'/evidence/INPUT_CHECK.json',JSON.stringify({checked_at_utc:new Date().toISOString(),inputs},null,2)+'\n');
fs.writeFileSync(base+'/evidence/OLD_BOUNDARY_HASHES.json',JSON.stringify({captured_at_utc:new Date().toISOString(),purpose:'immutability audit only, no model/config retest',files:frozen},null,2)+'\n');
console.log(JSON.stringify({input_entries:inputs.length,all_input_pins_match:inputs.every(x=>x.ok),old_frozen_files_hashed:frozen.length},null,2));

import fs from 'node:fs';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
const out='results/c018_topology/T012/corpus_gate',base='inputs/c107';
const pattern=process.argv[2],label=process.argv[3];
if(!/^[A-Za-z0-9_]+$/.test(label))throw Error('label');
const argv=['-n','-i','--no-heading','--',pattern,base+'/corpus_text'];
const r=spawnSync('rg',argv,{encoding:'utf8',maxBuffer:64*1024*1024});
if(r.error)throw r.error;
const blobs=fs.readFileSync(base+'/BLOB_INDEX.jsonl','utf8').split(/\r?\n/).filter(Boolean).map(JSON.parse),map=new Map(blobs.map(b=>[b.blob_oid,b]));
const groups=new Map();
for(const line of r.stdout.split(/\r?\n/).filter(Boolean)){const m=line.match(/([a-f0-9]{40})\.txt:(\d+):(.*)$/);if(!m)continue;const [,id,no,s]=m;if(!groups.has(id))groups.set(id,[]);groups.get(id).push({line:Number(no),text:s});}
const records=[...groups].map(([id,matches])=>({oid:id,aliases:map.get(id)?.aliases,lines:map.get(id)?.line_count,matches,level:'MACHINE_TEXT_HIT_NOT_PROOF_READ'}));
const receipt={utc:new Date().toISOString(),script:'n_target_find_v001.mjs',request:{executable:'rg',argv},exit_code:r.status,stderr:r.stderr,stdout:r.stdout,records};
fs.writeFileSync(out+'/N_TARGET_SEARCH_'+label+'.json',JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({label,matched_blobs:records.length,matched_lines:records.reduce((n,r)=>n+r.matches.length,0),machine_only:true}));
for(const r of records.slice(0,70))console.log(JSON.stringify({oid:r.oid,lines:r.lines,paths:r.aliases?.slice(0,2).map(a=>a.path),matches:r.matches.slice(0,3).map(m=>({line:m.line,text:m.text.slice(0,230)}))}));

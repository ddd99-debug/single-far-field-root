'use strict';
const fs=require('fs'),path=require('path'),cp=require('child_process'),crypto=require('crypto');
const own=__dirname,run=path.join(own,'reproduction01'),output=path.join(run,'fresh_certificate.jsonl');
const write=(n,b)=>fs.writeFileSync(path.join(run,n),b,{flag:'wx'});
const events=path.join(run,'runtime_events.jsonl');
fs.writeFileSync(events,JSON.stringify({event:'start',utc:new Date().toISOString(),output})+'\n',{flag:'wx'});
const record=x=>fs.appendFileSync(events,JSON.stringify({...x,utc:new Date().toISOString()})+'\n');
if(fs.existsSync(output))throw Error('fresh path already exists');
let results=[];
for(const [name,script] of [['certificate','equator_certificate.cjs'],['coverage','check_coverage.cjs']]){
 const args=[path.join(run,'code',script),output];record({event:'spawn',name,executable:process.execPath,args});
 const r=cp.spawnSync(process.execPath,args,{encoding:'utf8',maxBuffer:8*1024*1024});
 write(name+'.stdout.txt',r.stdout||'');write(name+'.stderr.txt',r.stderr||'');
 const rr={name,status:r.status,signal:r.signal,error:r.error?String(r.error):null};results.push(rr);record({event:'returned',...rr});
 if(r.status!==0)throw Error('child failure '+JSON.stringify(rr));
}
const old=fs.readFileSync(path.join(run,'original_reassembled.jsonl')),fresh=fs.readFileSync(output);
const norm=b=>b.toString('utf8').trimEnd().split('\n').map(s=>{const r=JSON.parse(s);delete r.utc;return JSON.stringify(r);});
const a=norm(old),b=norm(fresh);if(a.length!==b.length)throw Error('row-count mismatch');
const differences=[];for(let i=0;i<a.length;i++)if(a[i]!==b[i])differences.push(i+1);
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const report={rows:a.length,differing_rows_after_removing_only_top_level_utc:differences,original_bytes:old.length,fresh_bytes:fresh.length,original_sha256:sha(old),fresh_sha256:sha(fresh),normalized_original_sha256:sha(a.join('\n')+'\n'),normalized_fresh_sha256:sha(b.join('\n')+'\n'),process_results:results,pending_processes:[]};
write('REPRODUCTION_COMPARISON.json',JSON.stringify(report,null,2)+'\n');record({event:'all_returned',pending:[],differences:differences.length});
console.log(JSON.stringify(report));if(differences.length)process.exitCode=1;

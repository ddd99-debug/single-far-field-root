import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const stage=path.resolve('results/c018_topology/T006');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const included=[],excluded=[];
function walk(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true}).sort((a,b)=>a.name.localeCompare(b.name))){
 const p=path.join(dir,e.name),r=path.relative(stage,p).replaceAll('\\','/');
 if(e.isDirectory()){if(e.name==='downloads'){excluded.push({path:r+'/',reason:'full public papers/extractions LOCAL_ONLY'});continue;}walk(p);continue;}
 if(r==='CHECKSUMS.sha256'||r==='FINAL_READY.json'||r==='evidence/ARCHIVE_SCOPE_INVENTORY.json')continue;
 if(/\.(jsonl|log)$/i.test(e.name)||r.split('/').includes('logs')){excluded.push({path:r,reason:'raw/log stream excluded; any necessary math requires separately bound text alias'});continue;}
 const b=fs.readFileSync(p);
 if(b.length>1000000){excluded.push({path:r,reason:'over archive byte limit; inspect and split if carrying mathematics'});continue;}
 included.push({path:r,bytes:b.length,sha256:sha(b)});
}}
walk(stage);
const inv=path.join(stage,'evidence','ARCHIVE_SCOPE_INVENTORY.json');
const report={utc:new Date().toISOString(),scope:'Local inventory only; no publication performed',excludes_checksum_itself_and_final_ready:true,included,excluded};
fs.writeFileSync(inv,JSON.stringify(report,null,2)+'\n');
const own='evidence/ARCHIVE_SCOPE_INVENTORY.json';
const prior=included.findIndex(x=>x.path===own);if(prior>=0)included.splice(prior,1);
const b=fs.readFileSync(inv);included.push({path:own,bytes:b.length,sha256:sha(b)});
included.sort((a,b)=>a.path.localeCompare(b.path));
fs.writeFileSync(path.join(stage,'CHECKSUMS.sha256'),included.map(x=>x.sha256+'  '+x.path).join('\n')+'\n');
console.log(JSON.stringify({files:included.length,excluded,checksum_sha256:sha(fs.readFileSync(path.join(stage,'CHECKSUMS.sha256')))}));

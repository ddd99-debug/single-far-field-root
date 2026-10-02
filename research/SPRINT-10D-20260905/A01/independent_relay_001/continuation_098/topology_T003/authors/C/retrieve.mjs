import fs from 'node:fs';
import path from 'node:path';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const dir=path.join(base,'downloads'); fs.mkdirSync(dir,{recursive:true});
const jobs=process.argv.slice(2).map(s=>{const [name,...rest]=s.split('=');return {name,url:rest.join('=')};});
for(const job of jobs){
 const start=new Date().toISOString();
 try {const r=await fetch(job.url,{signal:AbortSignal.timeout(25000)}); const b=Buffer.from(await r.arrayBuffer()); fs.writeFileSync(path.join(dir,job.name),b);const log={...job,start,status:r.status,final_url:r.url,content_type:r.headers.get('content-type'),bytes:b.length};fs.appendFileSync(path.join(base,'retrieval.jsonl'),JSON.stringify(log)+'\n');console.log(JSON.stringify(log));}
 catch(e){const log={...job,start,error:String(e)};fs.appendFileSync(path.join(base,'retrieval.jsonl'),JSON.stringify(log)+'\n');console.log(JSON.stringify(log));}
}

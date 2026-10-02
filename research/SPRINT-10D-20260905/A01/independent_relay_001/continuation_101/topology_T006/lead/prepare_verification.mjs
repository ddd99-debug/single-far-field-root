import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const [packet,requestName]=process.argv.slice(2);
if(!/^submission\d+$/.test(packet||'')||!/^verification\d+$/.test(requestName||''))throw Error('explicit packet and request directory required');
const stage=path.resolve('results/c018_topology/T006');
const source=path.join(stage,packet), dest=path.join(stage,requestName);
if(fs.existsSync(dest))throw Error('request exists; never overwrite');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const binding=JSON.parse(fs.readFileSync(path.join(source,'FREEZE_BINDING.json'),'utf8'));
const raw={};
for(const n of ['STATEMENT.md','PROOF.md']){
 raw[n]=fs.readFileSync(path.join(source,n));
 const pin=binding.files.find(x=>x.path===n);
 if(!pin||pin.bytes!==raw[n].length||pin.sha256!==sha(raw[n]))throw Error('frozen bytes changed');
}
const args={statement:raw['STATEMENT.md'].toString('utf8'),proof:raw['PROOF.md'].toString('utf8')};
for(const n of ['STATEMENT.md','PROOF.md'])if(!Buffer.from(args[n==='STATEMENT.md'?'statement':'proof'],'utf8').equals(raw[n]))throw Error('UTF8 roundtrip');
fs.mkdirSync(dest);
fs.writeFileSync(path.join(dest,'REQUEST.json'),JSON.stringify(args,null,2)+'\n',{flag:'wx'});
fs.writeFileSync(path.join(dest,'REQUEST_BINDING.json'),JSON.stringify({prepared_utc:new Date().toISOString(),packet,actual_tool:'mcp__reasoning_agent__verify_proof_service',arguments:['statement','proof'],transport_timeout:'existing 3600 seconds; unchanged; no fabricated timeout argument',actual_call_issued:false,files:binding.files.filter(x=>['STATEMENT.md','PROOF.md'].includes(x.path))},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({prepared:true,packet,requestName,statement_bytes:raw['STATEMENT.md'].length,proof_bytes:raw['PROOF.md'].length,actual_call_issued:false}));

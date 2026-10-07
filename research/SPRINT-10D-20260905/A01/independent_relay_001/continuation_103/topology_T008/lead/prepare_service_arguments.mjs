import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base=path.resolve('results/c018_topology/T008');
const dir=path.join(base,'submission02');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const binding=JSON.parse(fs.readFileSync(path.join(dir,'BINDING.json'),'utf8'));
for(const f of binding.files){const b=fs.readFileSync(path.join(dir,f.path));if(sha(b)!==f.sha256||b.length!==f.bytes)throw Error('Frozen byte mismatch '+f.path);}
const args={statement:fs.readFileSync(path.join(dir,'STATEMENT.md'),'utf8'),proof:fs.readFileSync(path.join(dir,'PROOF.md'),'utf8')};
const bytes=Buffer.from(JSON.stringify(args,null,2)+'\n');
const dest=path.join(base,'evidence/PREPARED_SERVICE01_ARGUMENTS.json');
if(fs.existsSync(dest)){if(!fs.readFileSync(dest).equals(bytes))throw Error('Prepared arguments differ');}
else fs.writeFileSync(dest,bytes,{flag:'wx'});
const receipt={status:'PREPARED_ONLY_NOT_A_SERVICE_CALL',utc:new Date().toISOString(),arguments_sha256:sha(bytes),statement_utf8_sha256:sha(Buffer.from(args.statement)),proof_utf8_sha256:sha(Buffer.from(args.proof)),argument_keys:Object.keys(args),transport:'Existing3600 setting unchanged; no invented timeout argument'};
if(process.argv.includes('--emit'))console.log(JSON.stringify(args));
else{const p=path.join(base,'evidence/PREPARED_SERVICE01_RECEIPT.json');if(!fs.existsSync(p))fs.writeFileSync(p,JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify(receipt,null,2));}

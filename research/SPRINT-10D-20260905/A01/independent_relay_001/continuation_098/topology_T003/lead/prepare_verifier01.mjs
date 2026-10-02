import fs from 'node:fs';import crypto from 'node:crypto';
const base='results/c018_topology/T003',packet=base+'/submission02_equator',out=base+'/verifier01';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex'),binding=JSON.parse(fs.readFileSync(packet+'/BINDING.json','utf8'));
for(const f of binding.files){const b=fs.readFileSync(packet+'/'+f.path);if(b.length!==f.bytes||hash(b)!==f.sha256)throw Error('freeze mismatch '+f.path);}
const statementBytes=fs.readFileSync(packet+'/STATEMENT.md'),proofBytes=fs.readFileSync(packet+'/PROOF.md');
if(hash(statementBytes)!=='ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d'||hash(proofBytes)!=='f835fd0446aec157d8ecc8dcb340b77c02c058a3f4aa682b556975b6379b90e2')throw Error('wrong exact target');
const payload={statement:statementBytes.toString('utf8'),proof:proofBytes.toString('utf8')};
for(const f of ['equator_certificate.cjs','check_coverage.cjs']){const code=fs.readFileSync(packet+'/code/'+f,'utf8');if(!payload.proof.includes('```javascript\n'+code+'```'))throw Error('code fence is not exact '+f);}
if(!payload.proof.includes(payload.statement))throw Error('statement not included in proof');
fs.mkdirSync(out,{recursive:true});
fs.writeFileSync(out+'/PREPARED_PAYLOAD.json',JSON.stringify(payload),{flag:'wx'});
fs.writeFileSync(out+'/PREPARED_STATEMENT.md',statementBytes,{flag:'wx'});fs.writeFileSync(out+'/PREPARED_PROOF.md',proofBytes,{flag:'wx'});
fs.writeFileSync(out+'/PREPARATION_BINDING.json',JSON.stringify({prepared_utc:new Date().toISOString(),status:'PREPARED_ONLY; NOT_YET_CALLED',statement_sha256:hash(statementBytes),proof_sha256:hash(proofBytes),payload_sha256:hash(Buffer.from(JSON.stringify(payload))),statement_bytes:statementBytes.length,proof_bytes:proofBytes.length,method:'existing mcp__reasoning_agent__verify_proof_service',exposed_arguments:['statement','proof'],transport_policy:'existing3600-second transport unchanged; no timeout argument exists in this tool schema',required_gate:'both same-reviewer exact submission02 addenda must return before call'},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({prepared_only:true,statement_sha256:hash(statementBytes),proof_sha256:hash(proofBytes),proof_bytes:proofBytes.length}));

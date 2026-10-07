'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const root=__dirname,packet=path.resolve(root,'../../evidence/submission01_shifted');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const reads=JSON.parse(fs.readFileSync(path.join(root,'READ_HASHES.json')));
for(const f of reads.files){const p=path.resolve(packet,f.path);assert(p.startsWith(packet+path.sep));const b=fs.readFileSync(p);assert.equal(b.length,f.bytes);assert.equal(sha(b),f.sha256,'packet changed: '+f.path);}
const files=fs.readdirSync(root).filter(f=>!['BINDING.json','CHECKSUMS.sha256'].includes(f)).sort().map(f=>{const p=path.join(root,f);assert(fs.statSync(p).isFile());const b=fs.readFileSync(p);return{path:f,bytes:b.length,sha256:sha(b)};});
const binding={role:'NONAUTHOR_R2',RH_MODE:'AUDIT_RH',requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend:'UNKNOWN',fork:'none',terminal_verdict:'PROVED',scope:'independent scoped informal mathematical review of the exact frozen packet; not a verifier-service result or general CB/SC resolution',frozen_packet:'results/c018_topology/T002/evidence/submission01_shifted',packet_unchanged:true,reviewed_statement_sha256:reads.files.find(f=>f.path==='STATEMENT.md').sha256,reviewed_proof_sha256:reads.files.find(f=>f.path==='PROOF.md').sha256,reviewed_request_sha256:reads.files.find(f=>f.path==='REQUEST.json').sha256,other_reviewer_work_read:false,shared_memory_search:false,verifier_called:false,other_model_calls:false,pending_owned_requests:[],sealed_at_utc:new Date().toISOString(),files};
fs.writeFileSync(path.join(root,'BINDING.json'),JSON.stringify(binding,null,2)+'\n');
const bindingBytes=fs.readFileSync(path.join(root,'BINDING.json'));
const checks=[...files,{path:'BINDING.json',sha256:sha(bindingBytes)}].sort((a,b)=>a.path.localeCompare(b.path)).map(f=>f.sha256+'  '+f.path).join('\n')+'\n';
fs.writeFileSync(path.join(root,'CHECKSUMS.sha256'),checks);
for(const line of checks.trim().split('\n')){const [h,f]=line.split('  ');assert.equal(sha(fs.readFileSync(path.join(root,f))),h);}
console.log(JSON.stringify({sealed_at_utc:binding.sealed_at_utc,review_sha256:files.find(f=>f.path==='REVIEW.md').sha256,binding_sha256:sha(bindingBytes),checksums_sha256:sha(Buffer.from(checks)),bound_file_count:files.length,packet_unchanged:true,all_bound_hashes_verified:true,pending_owned_requests:[]},null,2));

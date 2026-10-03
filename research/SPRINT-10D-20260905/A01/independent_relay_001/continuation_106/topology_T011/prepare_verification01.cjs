// Exact input preparation only. This script does not call a service.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const stage=path.resolve('results/c018_topology/T011'),p=path.join(stage,'packet02');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const binding=JSON.parse(fs.readFileSync(path.join(p,'BINDING.json')));
for(const f of binding.files){const b=fs.readFileSync(path.join(p,f.path));if(b.length!==f.bytes||sha(b)!==f.sha256)throw Error('Packet mismatch '+f.path);}
const reviews=['R1','R2'].map(r=>{const f=path.join(stage,'reviews',r,'REVISED_PACKET02_REPORT.md'),b=fs.readFileSync(f);return {role:r,path:path.relative(stage,f).replaceAll('\\','/'),bytes:b.length,sha256:sha(b)};});
const s=fs.readFileSync(path.join(p,'STATEMENT.md')),q=fs.readFileSync(path.join(p,'FULL_PROOF.md'));
if(sha(s)!=='33c80298592b2b733a296db831a53b494d01a8dad3dde3a0647667f73d0d7d60'||sha(q)!=='66fe4ae0b08686269e3e3ec97fd5b30260e601f55125352e06957c343e727291')throw Error('Unexpected exact object');
const dir=path.join(stage,'verification01');if(fs.existsSync(dir))throw Error('Existing request directory');fs.mkdirSync(dir);
const args={statement:s.toString('utf8'),proof:q.toString('utf8')};
const json=JSON.stringify(args,null,2)+'\n';fs.writeFileSync(path.join(dir,'EXACT_ARGUMENTS.json'),json,{flag:'wx'});
const record={status:'PREPARED_NOT_YET_CALLED',created_utc:new Date().toISOString(),tool:'mcp__reasoning_agent__verify_proof_service',actual_parameter_keys:Object.keys(args),transport_timeout_seconds:3600,transport_changed:false,packet:'packet02',statement:{bytes:s.length,sha256:sha(s)},proof:{bytes:q.length,sha256:sha(q)},arguments:{bytes:Buffer.byteLength(json),sha256:sha(json)},reviews,public_full_papers_included:false,review_or_service_verdict_in_proof:false,scope:'Three specified full physical exclusions only; original CB/SC unresolved; NOT_FORMALIZED'};
fs.writeFileSync(path.join(dir,'PREPARED_BINDING.json'),JSON.stringify(record,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(record,null,2));

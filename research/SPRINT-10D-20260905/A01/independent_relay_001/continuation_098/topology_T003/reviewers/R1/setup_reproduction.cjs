'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),packet=path.join(root,'results/c018_topology/T003/submission01_equator'),own=__dirname;
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const write=(p,b)=>fs.writeFileSync(p,b,{flag:'wx'});
const run=path.join(own,'reproduction01');fs.mkdirSync(run);
fs.mkdirSync(path.join(run,'code'));
const binding=JSON.parse(fs.readFileSync(path.join(packet,'BINDING.json')));
const checks=binding.files.map(x=>{const b=fs.readFileSync(path.join(packet,x.path));const got=sha(b);if(got!==x.sha256||b.length!==x.bytes)throw Error('binding mismatch '+x.path);return {...x,matched:true};});
const copied=[];
for(const name of ['equator_certificate.cjs','check_coverage.cjs']){
 const src=fs.readFileSync(path.join(packet,'code',name));const dest=path.join(run,'code',name);write(dest,src);
 const got=fs.readFileSync(dest);if(!got.equals(src))throw Error('copy mismatch');copied.push({file:'code/'+name,source_sha256:sha(src),copied_sha256:sha(got),bytes:src.length});
}
const parts=['equator_certificate_v3.part001.txt','equator_certificate_v3.part002.txt'].map(n=>fs.readFileSync(path.join(packet,'certificates',n)));
const original=Buffer.concat(parts),expected='d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145';
if(original.length!==1101447||sha(original)!==expected)throw Error('original concatenation failed');
write(path.join(run,'original_reassembled.jsonl'),original);
const statement=fs.readFileSync(path.join(packet,'STATEMENT.md')),proof=fs.readFileSync(path.join(packet,'PROOF.md'));
const s=statement.toString('utf8').trim(),p=proof.toString('utf8');
const embedded=p.split('## 7. Theorem: complete fixed-source exclusion')[1].split('### Statement')[1].split('### Proof')[0].trim();
if(embedded!==s)throw Error('literal embedded statement mismatch');
const blocks=[...p.matchAll(/```javascript\r?\n([\s\S]*?)```/g)].map(x=>x[1]);
const inline=blocks.map((b,i)=>({file:copied[i].file,sha256:sha(Buffer.from(b)),equals_copied_bytes:Buffer.from(b).equals(fs.readFileSync(path.join(run,copied[i].file)))}));
write(path.join(run,'INPUT_BINDING.json'),JSON.stringify({utc:new Date().toISOString(),packet_binding_sha256:sha(fs.readFileSync(path.join(packet,'BINDING.json'))),files:checks,copied,original:{bytes:original.length,sha256:sha(original)},statement_sha256:sha(statement),proof_sha256:sha(proof),embedded_statement_equal_after_outer_whitespace_trim:true,inline_code:inline,node_version:process.version},null,2)+'\n');
write(path.join(own,'EXPOSURE.md'),`# R1 exposure and authority declaration\n\nRequested role: fresh NONAUTHOR R1, fork none, gpt-6-astra / ultra; backend execution identity UNKNOWN. The runtime exposed no independently attestable model identity or effort setting. No model helper, nested agent, verifier, Goal, Git, service, configuration, account, database or install action was issued. RH_MODE=RETHLAS_ONLY.\n\nUnavoidable ambient user instructions exposed the C097/topology_T002 authorization, preceding c018_topology/T001, same root-owned topology Goal/thread 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611, C096 frozen repaired T/P/G/F, C095 manuscript, C064/canonical preservation, candidate E and author A/B/C route descriptions, C098 no-automatic-continuation label, and generic verdict vocabulary. None supplies a mathematical premise. No historical verdict about the present theorem was supplied or read.\n\nThe allowed packet itself exposes C033/C096/C095 nondependency labels, V1/V2/V3 repair narrative, historical author/B default paths in both code files, a source_author_binding hash, and an alias manifest listing V1/V2 and diagnostic logs. Only V3 mathematical evidence in this packet is used. Those outside paths and historical artifacts were not opened. No other review, stage RESULT/RESUME, author directory, memory record or verifier output was read.\n\nReads are confined to the allowed packet and R1 directory (plus tool-provided metadata/runtime version, not external file content). Initial file inventory also revealed the packet CHECKSUMS.sha256 filename; its contents were not read. All writes are under R1. The unavailable Python version probe returned exit 1 and no version text; Node v24.21.0 is available and will be used. No process was left by the version probe. This tooling failure is preserved here and does not affect the mathematics.\n`);
console.log(JSON.stringify({run,original_bytes:original.length,original_sha256:sha(original),copied,inline,statement_sha256:sha(statement),proof_sha256:sha(proof),packet_files_matched:checks.length}));

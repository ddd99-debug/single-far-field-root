// Bind this author packet only. Does not operate Goal, Git, remote archive, or control.
'use strict';const fs=require('fs'),path=require('path'),crypto=require('crypto');
const base=path.resolve('results/c018_topology/T003/authors/B'),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function info(rel){let b=fs.readFileSync(path.join(base,rel));return {path:rel,bytes:b.length,sha256:hash(b)};}
const carrying=['STATEMENT.md','PROOF.md','REPORT.md','RESULT.md','DEPENDENCY_SCOPE.md','ATTEMPTS_AND_FAILURES.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','code/equator_certificate.cjs','code/check_coverage.cjs','raw/equator_certificate_v3.jsonl','raw/coverage_check_v3.json','evidence/REPAIR_DIFF.json','evidence/INPUT_HASH_CHECK.json','archive_text/ALIAS_MANIFEST.json'];
const aliases=JSON.parse(fs.readFileSync(path.join(base,'archive_text/ALIAS_MANIFEST.json'),'utf8'));for(const e of aliases.entries)for(const p of e.parts)carrying.push(p.path);
const binding={utc:new Date().toISOString(),role:'author_B',problem_id:'c018_topology/T003',state:'AUTHOR_CANDIDATE_FROZEN_FOR_LEAD',model_request:'gpt-6-astra',effort_request:'ultra',backend:'UNKNOWN',RH_MODE:'RETHLAS_ONLY',claim:'Re U_40(t,0)<0 for every 0<t<40; no enclosing inner whole zero wall for this fixed source',acceptance:'not independently reviewed or service submitted by this author',owned_pending_processes:0,owned_pending_requests:0,carrying_files:carrying.map(info)};
fs.writeFileSync(path.join(base,'BYTE_BINDING.json'),JSON.stringify(binding,null,2)+'\n');
const ready={utc:binding.utc,role:'author_B',packet_binding:info('BYTE_BINDING.json'),owned_pending_processes:0,owned_pending_requests:0,verifier:'NOT_SUBMITTED',next_arrow:'lead exact-byte reconstruction and independent nonauthor review',scope:'Author return only, not a root Goal pause/archive flag'};
fs.writeFileSync(path.join(base,'RETURN_READY.json'),JSON.stringify(ready,null,2)+'\n');
function walk(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>{let p=path.join(dir,e.name);return e.isDirectory()?walk(p):[p];});}
const files=walk(base).map(p=>path.relative(base,p).split(path.sep).join('/')).filter(p=>p!=='CHECKSUMS.sha256').sort();
fs.writeFileSync(path.join(base,'CHECKSUMS.sha256'),files.map(p=>info(p).sha256+'  '+p).join('\n')+'\n');
for(const c of carrying){const actual=info(c),expected=binding.carrying_files.find(e=>e.path===c);if(actual.sha256!==expected.sha256)throw Error('binding changed');}
console.log(JSON.stringify({binding:info('BYTE_BINDING.json'),statement:info('STATEMENT.md'),proof:info('PROOF.md'),code:info('code/equator_certificate.cjs'),certificate:info('raw/equator_certificate_v3.jsonl'),checksums:info('CHECKSUMS.sha256'),total_bound_files:files.length,owned_pending:0}));

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const manifest=JSON.parse(fs.readFileSync('INPUT_MANIFEST_C098.json','utf8'));
const sourceCheck=manifest.map(m=>({path:m.destination,expected:m.sha256,observed:hash(m.destination),bytes:fs.statSync(m.destination).size}));
if(sourceCheck.some(r=>r.expected!==r.observed))throw Error('staged source byte mismatch');
fs.writeFileSync(path.join(base,'DEPENDENCY_CHECK.json'),JSON.stringify({status:'PASS',checked:sourceCheck.length,sourceCheck},null,2)+'\n');
const carrying=['STATEMENT.md','PROOF.md','equator-certificate-v2.mjs','equator-certificate-v2.json','equator-certificate-v2.log','check-certificate.mjs','certificate-check.json','certificate-check.log','LITERATURE_SCOPE.md','DEPENDENCY_SCOPE.md','REPORT.md','STATE_DELTA.json','DEPENDENCY_CHECK.json'];
const binding={binding_id:'C098-T003-author-C-equator-v2',frozen_utc:new Date().toISOString(),role:'author_C',status:'AUTHOR_COMPUTER_ASSISTED_PROOF',terminal_verdict:'CHECKPOINT',verifier:'NOT_SUBMITTED',nonauthor_review:'NOT_RUN_BY_AUTHOR',formalization:'NOT_FORMALIZED',requested_model:'gpt-6-astra',requested_effort:'ultra',backend:'UNKNOWN',owned_requests_pending:0,owned_computations_pending:0,files:carrying.map(f=>({path:f,bytes:fs.statSync(path.join(base,f)).size,sha256:hash(path.join(base,f))}))};
fs.writeFileSync(path.join(base,'BINDING.json'),JSON.stringify(binding,null,2)+'\n');
function walk(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(dir,e.name)):[path.join(dir,e.name)]);}
const files=walk(base).filter(p=>path.basename(p)!=='CHECKSUMS.sha256').sort();
fs.writeFileSync(path.join(base,'CHECKSUMS.sha256'),files.map(p=>hash(p)+'  '+path.relative(base,p).replaceAll('\\','/')).join('\n')+'\n');
console.log(JSON.stringify({frozen_utc:binding.frozen_utc,input_hashes_checked:sourceCheck.length,files_bound:binding.files.length,checksum_files:files.length,statement_sha256:binding.files[0].sha256,proof_sha256:binding.files[1].sha256,certificate_sha256:binding.files[3].sha256,owned_pending:0},null,2));

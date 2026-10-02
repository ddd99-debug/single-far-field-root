import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const b='results/c018_topology/T004',dst=b+'/review_packet02',sha=v=>crypto.createHash('sha256').update(v).digest('hex');
if(fs.existsSync(dst))throw Error('immutable clarification object exists');
const names=['RESULT.md','REAL_PAIR_AND_FIELDS.md','SECOND_PHASE_MECHANISM.md','ATTEMPTS_AND_FAILURES.md','DEPENDENCY_SCOPE.md','STATEMENT.md','PROOF.md','RESUME.md'];
fs.mkdirSync(b+'/evidence/pre_clarification02',{recursive:true});
const changes=[];
for(const name of names){
 const p=b+'/'+name,old=fs.readFileSync(p);fs.writeFileSync(b+'/evidence/pre_clarification02/'+name,old,{flag:'wx'});
 let text=old.toString('utf8');
 if(name==='SECOND_PHASE_MECHANISM.md')text=text.replace('An actual finite nonspherical pair must admit enough COMPLETE second-phase correction','For the selected strict-nested construction route, an actual finite nonspherical pair must admit enough COMPLETE second-phase correction').replace('No current candidate supplies that arrow. CB and SC remain UNRESOLVED separately.','No current candidate supplies that route-local arrow. It is not an equivalence or reduction of the original all-class targets. CB and SC remain UNRESOLVED separately.');
 if(name==='RESULT.md')text=text.replace('**First unproved arrow:** attain','**First unproved arrow, for the selected strict-nested construction route:** attain');
 if(name==='STATEMENT.md')text=text.replace('First unproved arrow: attainable','First unproved arrow for the selected strict-nested construction route: attainable');
 if(name==='DEPENDENCY_SCOPE.md')text=text.replace('The first unsupported implication is actual source-specific','For the selected strict-nested construction route, the first unsupported implication is actual source-specific');
 if(name==='RESUME.md')text=text.replace('First open arrow: complete','First open arrow for the selected strict-nested construction route: complete');
 text+='\n## Final clarification binding\n\nFINAL_CLARIFICATIONS.md governs the route-local first arrow, nonconstant patch residual, exact-ring versus numerical-quadrature distinction, original polynomial-path scope and superseded candidate wording. It adds no carrying theorem and changes no original target quantifier. The initial frozen object and original author records remain unchanged.\n';
 fs.writeFileSync(p,text);changes.push({path:name,before_sha256:sha(old),after_sha256:sha(Buffer.from(text)),before_bytes:old.length,after_bytes:Buffer.byteLength(text),before_copy:'evidence/pre_clarification02/'+name});
}
fs.mkdirSync(dst,{recursive:true});
const entries=[];
for(const name of ['FINAL_CLARIFICATIONS.md','REAL_PAIR_AND_FIELDS.md','SECOND_PHASE_MECHANISM.md','ATTEMPTS_AND_FAILURES.md','DEPENDENCY_SCOPE.md','STATEMENT.md','PROOF.md']){const v=fs.readFileSync(b+'/'+name);fs.writeFileSync(dst+'/'+name,v,{flag:'wx'});entries.push({source:b+'/'+name,path:name,bytes:v.length,sha256:sha(v)});}
const guide=`# Exact clarification object 02\n\nThis object consists of immutable review_packet01 (manifest SHA256 168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f) together with FINAL_CLARIFICATIONS.md and the exact updated lead documents listed here. It is a boundary-audit clarification, NOT a proof-service submission. No original packet or original report was edited. No peer verdict is provided. Independently inspect the exact clarification and its affected scope against the original complete proofs. Retain the original report and issue a separately named addendum with exact byte bindings. Do not add a carrying theorem or treat the clarification as an accepted proof. Public-paper packaging is operational only.\n`;
fs.writeFileSync(dst+'/README.md',guide,{flag:'wx'});entries.push({source:'new guide',path:'README.md',bytes:Buffer.byteLength(guide),sha256:sha(Buffer.from(guide))});
fs.writeFileSync(dst+'/CHANGE_BINDINGS.json',JSON.stringify({created_utc:new Date().toISOString(),changes,scope:'explicit literal/scope/operational clarifications; no proof repair, new carrying lemma, or physical certificate'},null,2)+'\n',{flag:'wx'});
const diff=fs.readFileSync(dst+'/CHANGE_BINDINGS.json');entries.push({source:'exact before/after binding',path:'CHANGE_BINDINGS.json',bytes:diff.length,sha256:sha(diff)});
fs.writeFileSync(dst+'/MANIFEST.json',JSON.stringify({created_utc:new Date().toISOString(),kind:'BOUNDARY_CLARIFICATION_NOT_SERVICE_SUBMISSION',base_manifest_sha256:'168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f',entries},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({path:dst,manifest_sha256:sha(fs.readFileSync(dst+'/MANIFEST.json')),files:entries.length}));

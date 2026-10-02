import fs from 'node:fs';
import crypto from 'node:crypto';
const base='results/c018_topology/T002';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const check=[];
for(const role of ['R1','R2']){const dir=base+'/reviewers/'+role,bind=JSON.parse(fs.readFileSync(dir+'/BINDING.json','utf8'));for(const f of bind.files){const b=fs.readFileSync(dir+'/'+f.path);const ok=b.length===f.bytes&&sha(b)===f.sha256;check.push({role,path:f.path,ok});if(!ok)throw Error(role+'/'+f.path);}}
fs.writeFileSync(base+'/evidence/INITIAL_REVIEW_BINDINGS_READBACK.json',JSON.stringify({checked_at_utc:new Date().toISOString(),files:check},null,2)+'\n');
const reg=JSON.parse(fs.readFileSync(base+'/ROLE_REGISTRY.json','utf8'));
for(const r of reg.reviewers){r.first_review_returned=true;r.initial_verdict=r.role==='R1'?'AUDIT_FAILED':'PROVED with boundary interpretation; literal objection upheld by lead';r.status='same-context revised statement/proof addendum active';r.packet='evidence/submission02_shifted';}
reg.review_independence='Original full reconstructions were independent. After both returned, revised-packet diff metadata disclosed their original verdict labels; addenda do not consult each other\'s reports or verifier verdicts. This metadata exposure is recorded rather than described as blind.';
fs.writeFileSync(base+'/ROLE_REGISTRY.json',JSON.stringify(reg,null,2)+'\n');
const state=JSON.parse(fs.readFileSync(base+'/STATE_DELTA.json','utf8'));
state.process_state='original independent reports returned; revised exact statement/proof addenda active';
state.carrying_candidate.freeze='evidence/submission02_shifted';
state.carrying_candidate.statement_sha256='b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d';
state.carrying_candidate.proof_sha256='e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841';
state.carrying_candidate.request_sha256='c3e800205f5d52438403459fabf31b57f380883384d3139bf9ab96e84a837049';
state.carrying_candidate.nonauthor_review='R1 and R2 same-context exact revised-object addenda pending';
state.reviewer_state='both original independent reconstructions returned; same contexts reviewing revised exact object';
state.initial_submission_disposition='literal false material-intersection assertion: AUDIT_FAILED by lead/R1, not submitted to service. R2 first informal report accepted an interpretation; unchanged.';
state.review_independence=reg.review_independence;
fs.writeFileSync(base+'/STATE_DELTA.json',JSON.stringify(state,null,2)+'\n');
for(const f of ['RESULT.md','DEPENDENCY_SCOPE.md']){let s=fs.readFileSync(base+'/'+f,'utf8').replaceAll('evidence/submission01_shifted/','evidence/submission02_shifted/').replace('two fresh nonauthor reconstructions are active','both original fresh nonauthor reconstructions returned; same-context exact revised-object addenda are active').replace('Independent review is pending at this checkpoint.','Initial independent reconstructions returned; exact revised-object addenda are pending at this checkpoint.').replace('the two fresh reviewers are pending','the two same-context revised-object reviewer addenda are pending');fs.writeFileSync(base+'/'+f,s);}
const history='\n## Exact assertion correction after both original returns\n\nR1 returned AUDIT_FAILED for the literal claim that the materials meet only on a circle; both actually contain B_(47a/160)(0). R2 returned PROVED after interpreting that clause as a boundary statement. The lead upheld the literal objection: submission01 is not correct as written and was never called into the service. All original files and reports are unchanged. submission02 explicitly corrects all three integrated occurrences and clarifies the 4pi far-field normalization in the integrated PDE context, retaining the complete original C033 source unchanged. REPAIR_DIFF.json records every changed substring and old/new hash. The geometry, operator, controls, energy and matching mechanism do not change. Both same reviewers must return exact statement AND proof addenda before the first actual service call.\n\nThe initial independent reconstructions were completed before any other-reviewer verdict disclosure. The revised packet diff metadata lists the original verdict labels, so addenda are not claimed blind to that metadata; neither reviewer may consult the other\'s mathematical report or a verifier verdict.\n';
for(const f of ['RESUME.md','PAUSE.md','ROLE_PROCESS_HISTORY.md','ATTEMPTS_AND_FAILURES.md'])fs.appendFileSync(base+'/'+f,history);
console.log(JSON.stringify({initial_review_files_checked:check.length,all_match:check.every(x=>x.ok),state:'v2 addenda pending; no verifier'},null,2));

'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const out=__dirname,packet=path.resolve(out,'../../packet001');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const hashfile=p=>sha(fs.readFileSync(p));
function files(dir,prefix=''){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?files(path.join(dir,e.name),prefix+e.name+'/'):[prefix+e.name]);}
const expected={
 'STATEMENT.md':'5cdbc4da99ae064ca236e372429a277cb913332c91caf55325d94c3cd88c3809',
 'PROOF.md':'b47b8639ac7228fc024ba95d1bc911a44e71655e7817fa48b6ea12c39e9071b8',
 'CHECKSUMS.sha256':'08992c99b9d3b2960ca8b2bcf965f97bda424a486b9c899149d0fd96316c4a17'
};
for(const [p,h] of Object.entries(expected))if(hashfile(path.join(packet,p))!==h)throw Error('packet changed: '+p);
const registry=files(packet).sort().map(p=>({path:p,sha256:hashfile(path.join(packet,p)),bytes:fs.statSync(path.join(packet,p)).size,status:p==='dependencies/C105_PROOF.md'?'PARTIAL':'FULL',method:p.startsWith('outputs/')?'Complete JSON parsed, all mathematical interval arrays inspected by reviewer exact algebra; all source algorithms read':p.endsWith('.json')||p.endsWith('.sha256')?'Full structured data / manifest read and byte binding':'Full source text read, except ranges expressly listed',...(p==='dependencies/C105_PROOF.md'?{read_ranges_1based:[[1,899],[986,1087],[1224,1392]],whole_file_headings_read:true,unread_bodies:'Parts VI, VIII, X, old main theorem, duplicate embedded corpus and historical receipt bodies',used:'Parts I-V common-domain proof, VII exact interfaces, IX factorization/source/domain formulas only; old BM arc theorem and historical receipt not used'}:{})}));
fs.writeFileSync(path.join(out,'SOURCE_REGISTRY.json'),JSON.stringify({packet,files:registry,excluded_unread:['current author reports','other reviewer files','stage RESULT','verifier and acceptance reports','outside-original provenance paths'],exposure:'Historical labels inside the supplied mathematical sources only; disclosed in REPORT.md and not used as premises'},null,2)+'\n',{flag:'wx'});
const utc=new Date().toISOString(),report_sha=hashfile(path.join(out,'REPORT.md'));
const status=JSON.parse(fs.readFileSync(path.join(out,'REQUEST_STATUS.json'),'utf8'));
Object.assign(status,{status:'completed_and_first_report_frozen',first_report_frozen:true,freeze_utc:utc,report_sha256:report_sha,pending_requests:[],live_processes:[],review_verdict:'PROVED',service_submission:'NOT_SUBMITTED_BY_REVIEWER',carrying_repair_proposed:false});
fs.writeFileSync(path.join(out,'REQUEST_STATUS.json'),JSON.stringify(status,null,2)+'\n');
const delta={scope:'R2 review recommendation only; no canonical state mutation',RH_MODE:'AUDIT_RH',packet_binding:expected,review_verdict:'PROVED',first_unsupported_arrow_within_target:null,first_open_arrow_outside_target:'Protected actual zero-control range beyond OLD SECTION with complete source/field/geometry costs paid',counterexample_found:false,unresolved_proof_gap_found:false,scope:'Exact local theorem and section-generated residuals only',root_adjudication:'PENDING_LEAD',other_review:'NOT_READ',verification_service:'NOT_CALLED',pending_requests:[],carrying_repair:null,reviewer_checker_repair:'Degenerate upper-endpoint representation of maxI, recorded separately; no proof/source change'};
fs.writeFileSync(path.join(out,'STATE_DELTA.json'),JSON.stringify(delta,null,2)+'\n',{flag:'wx'});
fs.writeFileSync(path.join(out,'RESULT.md'),'# R2 independent review result\n\nTerminal review verdict: **PROVED** for the exact local theorem in packet001.\n\nThe complete first independent report is REPORT.md, SHA256 `'+report_sha+'`. This is a review result, not service acceptance or root adjudication. The original-p endpoint and any enlargement of OLD SECTION remain outside the proved scope.\n\nNo unresolved implication was found inside the target. All owned/pending requests are closed or absent. No carrying mathematical repair was proposed.\n',{flag:'wx'});
fs.writeFileSync(path.join(out,'FREEZE.json'),JSON.stringify({kind:'FIRST_INDEPENDENT_REVIEW_FREEZE',utc,report:'REPORT.md',report_sha256:report_sha,packet_binding:expected,source_registry_sha256:hashfile(path.join(out,'SOURCE_REGISTRY.json')),exact_output_audit_sha256:hashfile(path.join(out,'EXACT_OUTPUT_AUDIT.json')),pending_requests:[],first_report_immutable:true,no_final_ready:true,no_goal_action:true},null,2)+'\n',{flag:'wx'});
const manifest=files(out).filter(p=>p!=='CHECKSUMS.sha256').sort().map(p=>hashfile(path.join(out,p))+'  '+p).join('\n')+'\n';
fs.writeFileSync(path.join(out,'CHECKSUMS.sha256'),manifest,{flag:'wx'});
const checks=manifest.trim().split('\n').map(line=>({path:line.slice(66),ok:hashfile(path.join(out,line.slice(66)))===line.slice(0,64)}));
if(checks.some(c=>!c.ok))throw Error('review manifest mismatch');
console.log(JSON.stringify({utc,report_sha256:report_sha,review_manifest_sha256:hashfile(path.join(out,'CHECKSUMS.sha256')),review_files_bound:checks.length,packet_files:registry.length,source_statuses:registry.reduce((o,x)=>(o[x.status]=(o[x.status]||0)+1,o),{}),pending_requests:[],verdict:'PROVED'},null,2));

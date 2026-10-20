'use strict';
// Local byte/read/scope metadata only: no numerical theorem, child process, model, network or memory store.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),out='results/R015_MAIN';
function loc(p){const q=path.resolve(root,p);if(q!==root&&!q.startsWith(root+path.sep))throw Error('Outside cwd '+p);return q;}
function buf(p){return fs.readFileSync(loc(p));}
function js(p){return JSON.parse(buf(p).toString('utf8').replace(/^\uFEFF/,''));}
function h(p){const b=buf(p);return{path:p,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};}
function put(n,o){if(!n.includes('_004'))throw Error('Stage guard');fs.writeFileSync(loc(out+'/'+n),JSON.stringify(o,null,2)+'\n',{flag:'wx',encoding:'utf8'});}
const now=new Date().toISOString(),binding=js('input/PROJECT_BINDING.json'),clock=js('input/RUN_CLOCK.json');
if(binding.RUN_ID!=='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'||binding.problem_id!=='cb2d/CB2D-R001-20261016'||binding.activation_id!=='CB2D-R015-20261020T191423Z-96ce6c64')throw Error('Wrong binding');
if(Date.now()>=Date.parse(clock.hard_end_utc))throw Error('Deadline reached');
const expected={
 [out+'/PERSONAL_CONFLUENCE_003.md']:'1e9ddfab5eea34a88bc79ebca9c216ba2e36f8e866b940c2f6d64390464462e7',
 'input/inbox/P_002/PERSONAL_DERIVATION_002.md':'28ac5320e0df826281a4b11528a7579e3d71bdf17e8b9e41c82c951153f18edd',
 'input/inbox/R_001/TARGETED_CHALLENGE_001.md':'7b3112b057e8dee2cc1b8796ac9d8df97c47bde2b4ba4e1fb16f2702894844c9',
 'input/inbox/R_004/FIRST_REPORT_004.md':'6096bac0ad192e6c683af2d10a792e46f1053585ae19f28b15580ae416bd9c0a',
 'input/inbox/R_004/FROZEN_MANIFEST.json':'7d5f8a96294dab910bdc95496eab75ee27734dada72ffc52fdf869c54ea5e2ea',
 'input/inbox/COORDINATOR_005/COORDINATOR_KERNEL_JUMP_005.md':'a181970bc51271cac4fd3aacd03a64a3fcfccbff9d543306308acd15a972ed90',
 'data/cb2d/CB2D-R001-20261016.md':'6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
};
const expectedChecks=Object.entries(expected).map(([p,x])=>{const z=h(p);if(z.sha256!==x)throw Error('Expected mismatch '+p);return{...z,expected_sha256:x,match:true};});
const packet='input/inbox/R_004',mf=js(packet+'/FROZEN_MANIFEST.json');
const packetFiles=mf.files.map(f=>{const z=h(packet+'/'+f.path);if(z.sha256!==f.sha256||z.bytes!==f.bytes)throw Error('Frozen packet changed '+z.path);return{...z,match:true};});
const old=[];
for(const s of ['001','002','003']){
 const mp=out+'/CHECKSUMS_'+s+'.json',m=js(mp);
 for(const f of m.files){const z=h(f.path);if(z.sha256!==f.sha256||(f.bytes&&z.bytes!==f.bytes))throw Error('Old artifact changed '+f.path);old.push({...z,manifest:mp,match:true});}
 old.push({...h(mp),scope:'MANIFEST_UNMODIFIED_READ_ONLY'});
}
const oldLedger=js(out+'/READ_LEDGER_003.json'),reads=[];
function read(p,scope,use,ranges){reads.push({...h(p),scope,ranges:ranges||null,dependency_use:use});}
for(const p of ['input/TASK.md','input/PROJECT_BINDING.json','input/RUN_CLOCK.json','data/cb2d/CB2D-R001-20261016.md'])read(p,'FULL_REREAD_THIS_STAGE','Current authority, binding, clock and unchanged original physics.');
for(const n of ['direct-proving','identify-key-failures','construct-counterexamples'])read('.agents/skills/'+n+'/SKILL.md','FULL_THIS_STAGE','Local proof screening / inference test only; forbidden MCP persistence steps overridden by current user.');
read('input/inbox/COORDINATOR_005/COORDINATOR_KERNEL_JUMP_005.md','FULL_THIS_STAGE','Author-only coincident kernel-jump diagnostic; no new independent acceptance and no repeat circle construction.');
read('input/inbox/COORDINATOR_005/INPUT_MANIFEST.json','FULL_METADATA_THIS_STAGE','Exact author-source identity.');
read(out+'/PERSONAL_CONFLUENCE_003.md','FULL_REREAD_THIS_STAGE','Same frozen main source balance/kernel-jump result and the actually proposed joint attack.');
read('input/inbox/R_001/TARGETED_CHALLENGE_001.md','PRIOR_FULL_SAME_HASH_PLUS_PARTIAL_REREAD_THIS_STAGE','Complete complement, off-root body equation, exterior resolvent; remains shared author work.',[
 {start_line:1,end_line:96,description:'Opening scope/exterior interface through beginning of tangential transport'},
 {start_line:207,end_line:544,description:'Complete sections 5–8'},
 {start_line:598,end_line:677,description:'Complete section 10 actual exterior-resolvent/full-output remainder'}
]);
read('input/inbox/P_002/PERSONAL_DERIVATION_002.md','PRIOR_FULL_SAME_HASH_PLUS_PARTIAL_REREAD_THIS_STAGE','Nested H/source criterion and deformed full-source connection; previous full read recorded in MAIN003.',[{start_line:634,end_line:672,description:'Complete section 10; an earlier requested slice beyond EOF returned no text and is not a read'}]);
for(const n of ['FIRST_REPORT_004.md','TARGETED_REVIEW_004.md','LATE_INPUT_RECONSTRUCTION_004.md','REVIEWER_COUNTERTEST_004.md','RESULT_004.md','READ_LEDGER_004.json','DEPENDENCY_GRAPH_004.json','FIRST_FREEZE_RECEIPT_004.json','FREEZE_INPUT_CHANGE_004.json','P002_ALGEBRA_FAILURE_004.json','P002_ALGEBRA_LAUNCH_ERROR_004.log'])read(packet+'/'+n,'FULL_THIS_STAGE',n==='REVIEWER_COUNTERTEST_004.md'?'Later reviewer-author diagnostic; no independent acceptance inferred.':n.includes('FAILURE')||n.includes('ERROR')?'Actual preserved optional replay failure: no output, child cause UNKNOWN, not an approval denial.':'Actual scoped reconstruction, timing, input restoration and allocation evidence; does not review MAIN004.');
read(packet+'/FROZEN_MANIFEST.json','MACHINE_PARSED_ALL_LISTED_BYTES_VERIFIED','Manifest not mathematical proof reading; first 23 lines were also displayed.');
for(const p of ['AGENTS.md','input/USER_REQUEST.md','input/MATH_AND_ASSESSMENT.md','input/SOURCE_MAP.json','data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md','input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md','input/inbox/R_002/TARGETED_REVIEW_002.md','input/inbox/R_003/TARGETED_REVIEW_003.md']){
 const prior=oldLedger.reads.find(x=>x.path===p),z=h(p);if(!prior||prior.sha256!==z.sha256)throw Error('No exact prior read '+p);
 reads.push({...z,scope:'REUSE_PRIOR_READ_SAME_HASH',prior_ledger:out+'/READ_LEDGER_003.json',prior_scope:prior.scope,dependency_use:p.includes('FULL_SOURCE')?'Original fundamental-solution/source conventions.':p.includes('PERSONAL_CONSTRUCTION')?'Prior actual two-forward endpoint and chart decision; author-only numerics, no new replay.':'Preserved instruction/review scope or previously completed evidence, not a new full reading.'});
}
for(const p of [out+'/PERSONAL_DERIVATION_001.md',out+'/PERSONAL_CONFLUENCE_002.md'])read(p,'REUSE_OWN_COMPLETE_AUTHOR_PROOF_HASH_VERIFIED','Earlier actual different attacks and exact failure scopes only; no new read or acceptance.');
read('input/R015_INBOX_STATUS.json','MACHINE_PARSED_CURRENT_R004_RECORD_ONLY','20:44:32Z oversized display was truncated; not a FULL read. At 20:48:26Z R004 availability, exact folder/hash/status were specifically displayed.');
const ledger={recorded_utc:now,stage:'R015_MAIN004',problem_id:binding.problem_id,main:binding.RUN_ID,activation:binding.activation_id,T0:clock.t0_utc,hard_end:clock.hard_end_utc,requested_model:'gpt-6-astra',requested_effort:'ultra',backend_weights:'UNKNOWN',reading_time_policy:'Ranges and full reads refer to actual visible tool outputs in this stage. Exact individual read timestamps are not fabricated.',R004_delivery_observation:{absent_at_utc:'2026-10-20T20:44:32.0527763Z',present_at_utc:'2026-10-20T20:48:26.8967870Z',coordinator_status_stamp:'2026-10-21T04:47:39.046329+08:00',read_after_frozen_delivery:true},reads,expectedChecks,R004_manifest:{identity:h(packet+'/FROZEN_MANIFEST.json'),stamp:mf.at_utc,files:packetFiles},prior_files_preservation:old,limits:['No R004 code replay by main','No full re-audit by main of the late historical geometry originals; the full R004 reconstruction was read, and new MAIN004 proof is restricted to smooth strict nesting','R004 optional Schur predecessor is its own author work','No new numerical physical forward response in MAIN004','No MCP/native memory success or retry','No whole service/formalization/Goal/Git/role/control action','No outside-workspace read']};
put('READ_LEDGER_004.json',ledger);
put('DEPENDENCY_GRAPH_004.json',{recorded_utc:now,stage:'R015_MAIN004',nodes:[
 {id:'original',source:h('data/cb2d/CB2D-R001-20261016.md'),scope:'All unchanged physical quantifiers; direction override only'},
 {id:'R001',source:h('input/inbox/R_001/TARGETED_CHALLENGE_001.md'),scope:'Complete local spectral complement and exterior response; shared author dependency'},
 {id:'P002',source:h('input/inbox/P_002/PERSONAL_DERIVATION_002.md'),scope:'Complete actual source criterion; one participating R004 reconstruction'},
 {id:'MAIN003',source:h(out+'/PERSONAL_CONFLUENCE_003.md'),scope:'Prior author source balance and kernel jump; not R004 review object'},
 {id:'R004',source:h(packet+'/TARGETED_REVIEW_004.md'),first_report:h(packet+'/FIRST_REPORT_004.md'),late_input:h(packet+'/LATE_INPUT_RECONSTRUCTION_004.md'),scope:'Participating nonauthor P002 criterion and necessary geometry; no terminal result; shared Schur work not self-certified'},
 {id:'R004-countertest',source:h(packet+'/REVIEWER_COUNTERTEST_004.md'),scope:'Reviewer-author probe-scaling addition; no independent acceptance'},
 {id:'MAIN004-forcing',source:h(out+'/PERSONAL_CONFLUENCE_004.md'),sections:'2–5',scope:'New author complete body/source transfer and coefficient annihilation; no physical step'},
 {id:'MAIN004-test',source:h(out+'/PERSONAL_CONFLUENCE_004.md'),sections:'6–6.1',scope:'Actual-q collar and exact Q projection; off-shell mathematical diagnostic, not a free-q physical candidate'},
 {id:'decision',source:h(out+'/RESULT_004.md'),scope:'Recommend bounded mathematical freeze; coordinator control not performed'},
 {id:'terminal',scope:'U/B/N/general N2/X2/X0/M/original target OPEN'}
 ],edges:[['original','MAIN004-forcing'],['R001','MAIN004-forcing'],['P002','MAIN004-forcing'],['MAIN004-forcing','MAIN004-test'],['MAIN004-test','decision'],['R004','decision']],non_edges:['R004 does not review MAIN003/MAIN004','R004 does not independently certify its R001 predecessor','No source criterion implies universal strict positive defect','No R004 countertest implies original exclusion','No augmented coefficient move changes physical geometry or actual response','No stage recommendation executes Goal/process/publication control'],first_unpaid_line:'Simultaneous nonlinear geometric feasibility M_V a=0 and b_V a=Q_V at a legal positively separated distinct pair, not the already paid implication from its exact zero to original equal data.'});
const outputs=fs.readdirSync(loc(out)).filter(x=>/_004\.(md|json|cjs)$/.test(x)&&x!=='CHECKSUMS_004.json').sort().map(x=>h(out+'/'+x));
put('CHECKSUMS_004.json',{created_utc:now,algorithm:'SHA256',self_excluded:true,files:outputs,old_001_002_003_preserved:true,R004_manifest_all_bytes_match:true,scope:'Byte metadata only; not mathematical/service/formal verification.'});
console.log(JSON.stringify({utc:now,proof:h(out+'/PERSONAL_CONFLUENCE_004.md'),result:h(out+'/RESULT_004.md'),R004_verified_files:packetFiles.length,old_artifact_records:old.length,outputs:outputs.length,verdict:'CHECKPOINT',control_actions:0,hard_end:clock.hard_end_utc},null,2));

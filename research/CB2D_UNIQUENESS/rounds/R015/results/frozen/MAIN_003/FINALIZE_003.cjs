'use strict';
// Metadata/hash work only. No model, network, child process or numerical certificate.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),out='results/R015_MAIN';
function local(p){const q=path.resolve(root,p);if(q!==root&&!q.startsWith(root+path.sep))throw Error('Outside workspace: '+p);return q;}
function bytes(p){return fs.readFileSync(local(p));}
function json(p){return JSON.parse(bytes(p).toString('utf8').replace(/^\uFEFF/,''));}
function hash(p){const b=bytes(p);return {path:p,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};}
function write(name,obj){const p=out+'/'+name;if(!name.includes('_003'))throw Error('Wrong stage');fs.writeFileSync(local(p),JSON.stringify(obj,null,2)+'\n',{encoding:'utf8',flag:'wx'});}
const now=new Date().toISOString();
const clock=json('input/RUN_CLOCK.json'),binding=json('input/PROJECT_BINDING.json');
if(binding.RUN_ID!=='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'||binding.problem_id!=='cb2d/CB2D-R001-20261016')throw Error('Binding mismatch');
if(Date.now()>=Date.parse(clock.hard_end_utc))throw Error('Hard end reached');
const manifests=[];
for(const role of ['C_003','R_002','R_003','P_002']){
 const base='input/inbox/'+role,mp=base+'/FROZEN_MANIFEST.json',m=json(mp),files=[];
 for(const f of m.files){const h=hash(base+'/'+f.path);const ok=h.sha256===f.sha256&&h.bytes===f.bytes;files.push({...h,expected_sha256:f.sha256,expected_bytes:f.bytes,match:ok});if(!ok)throw Error('Frozen mismatch: '+h.path);}
 manifests.push({role,manifest:hash(mp),frozen_at_utc:m.at_utc||m.frozen_at_utc||null,files,scope:'ALL_BYTES_MACHINE_VERIFIED_NOT_ALL_PROOFS_READ'});
}
const preservation=[];
for(const stage of ['001','002']){
 const mp=out+'/CHECKSUMS_'+stage+'.json',m=json(mp);
 for(const f of m.files){const h=hash(f.path);const ok=h.sha256===f.sha256&&(!f.bytes||h.bytes===f.bytes);preservation.push({...h,manifest:mp,match:ok});if(!ok)throw Error('Prior changed: '+h.path);}
 preservation.push({...hash(mp),scope:'OLD_MANIFEST_READ_ONLY'});
}
const reads=[];
function full(p,use){reads.push({...hash(p),scope:'FULL_THIS_STAGE',dependency_use:use});}
full('input/PROJECT_BINDING.json','Same original identity/activation; not a live Goal readback.');
full('input/RUN_CLOCK.json','Current clock, unchanged.');
full('input/TASK.md','Current full R015 authority; reread this stage.');
full('data/cb2d/CB2D-R001-20261016.md','Original full physics; direction restriction overridden only by current TERMINAL_DUAL_TRACK.');
for(const p of ['PERSONAL_CONSTRUCTION_003.md','RESULT_003.md','EXECUTION_NOTES_003.md','READ_LEDGER_003.json','endpoint_certificate_output_003.json','INTERRUPTED_C002_RECEIPT_003.json'])full('input/inbox/C_003/'+p,p==='PERSONAL_CONSTRUCTION_003.md'?'Complete new two-field proof/geometry/tail equations. Numerics remain author-only; no source-code replay.':'Exact C scope, execution or output evidence; not independent numerical acceptance.');
for(const stage of ['002','003'])for(const p of ['FIRST_REPORT_'+stage+'.md','TARGETED_REVIEW_'+stage+'.md','RESULT_'+stage+'.md','READ_LEDGER_'+stage+'.json'])full('input/inbox/R_'+stage+'/'+p,'Complete targeted reconstruction/first-report boundary. R002 only C001 endpoint; R003 only weaker radial-band proof.');
for(const p of ['replay_C001/plain_execution_receipt_002.json','replay_C001/instrumented_execution_receipt_002.json','POSTCHECK_EXECUTION_RECEIPT_002.json','replay_C001/independent_postcheck_output_002.json'])full('input/inbox/R_002/'+p,'Actual reported replay receipts / exact-check output, not execution by main or review of every assertion script.');
full('input/inbox/R_003/FIRST_FREEZE_RECEIPT_003.json','Actual immutable first-report freeze order.');
for(const p of ['PERSONAL_DERIVATION_002.md','RESULT_002.md','FIRST_FREEZE_002.json','READ_LEDGER_002.json','ALGEBRA_OUTPUT_002.json'])full('input/inbox/P_002/'+p,p==='PERSONAL_DERIVATION_002.md'?'Complete incoming Gram and full-source proof read after actual delivery. Nested clauses reconstructed here; general X2/old geometry not newly audited.':'Actual P scope/freeze/reading/output evidence; no independent acceptance of P.');
for(const p of ['direct-proving','construct-counterexamples'])full('.agents/skills/'+p+'/SKILL.md','Local direct proof / intermediate-inference test; user fixed-file policy overrides prohibited MCP steps.');
const prior1=json(out+'/READ_LEDGER_001.json'),prior2=json(out+'/READ_LEDGER_002.json');
const reuse=[
 ['AGENTS.md','Current overlay supplied and prior full reading; no banned-memory operation.'],
 ['input/USER_REQUEST.md','Original current authorization.'],
 ['input/MATH_AND_ASSESSMENT.md','Current strategy boundaries.'],
 ['input/SOURCE_MAP.json','Exact provenance only.'],
 ['data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md','Original source/optical/Hankel conventions.'],
 ['data/cb2d/CB2D-R001-20261016.refs/R014_C001.md','Previously full sections 1-2 and 9, complete forward operator/continuity only.'],
 ['data/cb2d/CB2D-R001-20261016.refs/R014_C002.md','Previously read full integer J/Y series section 4.1; no other C002 result newly imported.'],
 ['input/inbox/R_001/TARGETED_CHALLENGE_001.md','Previously full proof of complete kernel/complement and actual source condition.'],
 ['input/inbox/P_001/PERSONAL_DERIVATION_001.md','Previously full source/incoming conventions; not a new proof read.'],
 ['input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md','Previously full old endpoint/chart; current review does not spread to C003.']
];
for(const [p,use] of reuse){const h=hash(p);const prior=(prior2.reads||[]).find(x=>x.path===p)||(prior1.sources||[]).find(x=>x.path===p);if(!prior||prior.sha256!==h.sha256)throw Error('No unchanged previous reading evidence: '+p);reads.push({...h,scope:'REUSE_PRIOR_READ_SAME_HASH',prior_scope:prior.scope,prior_ranges:prior.prior_ranges||prior.ranges||null,prior_ledger:(prior2.reads||[]).some(x=>x.path===p)?out+'/READ_LEDGER_002.json':out+'/READ_LEDGER_001.json',dependency_use:use});}
for(const [p,expected] of [[out+'/PERSONAL_DERIVATION_001.md','57907992daf728bd456ae01b4bd23ed2fe295ec747d7817d29c1f7e0bda59478'],[out+'/PERSONAL_CONFLUENCE_002.md','807537eaadefc452fd91149c2b791ed76d090ddca6eccfdde0666bf95695085b']]){const h=hash(p);if(h.sha256!==expected)throw Error('Own previous proof mismatch');reads.push({...h,scope:'REUSE_OWN_PRIOR_COMPLETE_AUTHOR_PROOF',dependency_use:'Preservation/dedup only; no new independent acceptance.'});}
for(const m of manifests)reads.push({...m.manifest,scope:'MACHINE_PARSED_FULL_MANIFEST_ALL_LISTED_BYTES_VERIFIED',dependency_use:'Identity only; first oversized manifest display was truncated, not counted as a full human proof read.'});
write('READ_FAILURE_003.json',{recorded_utc:now,event_time_not_reconstructed:true,tool_chunk_id:'d26972',operation:'Get-Content -Raw',path:'input/inbox/RADIAL_BARRIER_004/COORDINATOR_RADIAL_LOBE_BARRIER_004.md',actual_error:'Cannot find path because it does not exist.',followup:'rg --files input | rg RADIAL|BARRIER|STATUS|NOTICE found only input/R015_INBOX_STATUS.json.',not_approval_denial:true,handling:'No outside read, no source fabricated. Full R003 reconstruction read; unavailable original is not a new carrying premise.'});
write('READ_LEDGER_003.json',{recorded_utc:now,stage:'R015_MAIN003',problem_id:binding.problem_id,original_main:binding.RUN_ID,activation:binding.activation_id,hard_end:clock.hard_end_utc,requested_model:'gpt-6-astra',requested_effort:'ultra',backend_weights:'UNKNOWN',P002_delivery_check:{observed_utc:'2026-10-20T20:22:42.7717571Z',exists:true,read_after_delivery:true},reading_time_policy:'Full current files read in visible tool responses before this record; exact per-read timestamps not reconstructed. Oversized status/manifest/old-ledger displays were truncated and are not asserted FULL.',reads,manifests,preservation,limits:['No independent execution/code audit of C003','No new full read of all R001 geometry/cell antecedents; new theorem restricted to smooth strict nesting','No separate coordinator radial original at the reviewer-local path in this cwd','No new external theorem/search/MCP persistence','No inheritance of reviewers own supplemental scripts as independently verified software']});
write('DEPENDENCY_GRAPH_003.json',{recorded_utc:now,nodes:[
 {id:'physical',source:hash('data/cb2d/CB2D-R001-20261016.md'),status:'UNCHANGED_ORIGINAL_QUANTIFIERS'},
 {id:'P002',source:hash('input/inbox/P_002/PERSONAL_DERIVATION_002.md'),status:'AUTHOR_RESEARCH',used_scope:'Nested full source, finite dual, modes; general X2 not newly promoted'},
 {id:'R001',source:hash('input/inbox/R_001/TARGETED_CHALLENGE_001.md'),status:'AUTHOR_RESEARCH_REUSED',used_scope:'Full-kernel complement and exterior source context'},
 {id:'MAIN003-source',source:hash(out+'/PERSONAL_CONFLUENCE_003.md'),status:'NEW_AUTHOR_RESEARCH',scope:'Sections 3-4 exact nested off-root connection and buried-wall compensation'},
 {id:'MAIN003-jump',source:hash(out+'/PERSONAL_CONFLUENCE_003.md'),status:'NEW_AUTHOR_RESEARCH',scope:'Section 5 complete resonant-mode defect and continuous actual disk response; no new general class exclusion'},
 {id:'R002',source:hash('input/inbox/R_002/TARGETED_REVIEW_002.md'),status:'SCOPED_NONAUTHOR_RECONSTRUCTION',scope:'C001 only, with later real replay'},
 {id:'R003',source:hash('input/inbox/R_003/TARGETED_REVIEW_003.md'),status:'SCOPED_NONAUTHOR_RECONSTRUCTION',scope:'Coordinator weaker radial theorem only'},
 {id:'C003',source:hash('input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md'),status:'AUTHOR_ONLY_NO_MAIN_REPLAY',scope:'New two-forward endpoints, not R002 accepted'},
 {id:'terminal',status:'OPEN',scope:'U/B/N/P and N2/X2/X0/M/original CB2D'}
],edges:[['physical','MAIN003-source'],['P002','MAIN003-source'],['R001','MAIN003-source'],['P002','MAIN003-jump'],['physical','MAIN003-jump']],non_edges:['R002 does not certify C003','R003 does not certify MAIN002 sharper bound/compactness floor','No review certifies MAIN003','Source identity does not establish terminal incompatibility']});
const files=fs.readdirSync(local(out)).filter(x=>/_003\.(md|json|cjs)$/.test(x)&&x!=='CHECKSUMS_003.json').sort().map(x=>hash(out+'/'+x));
write('CHECKSUMS_003.json',{created_utc:now,algorithm:'SHA256',self_excluded:true,files,old_001_002_preserved:true,scope:'Hashes are byte evidence, not mathematical acceptance.'});
console.log(JSON.stringify({utc:now,manifest_file_counts:manifests.map(x=>[x.role,x.files.length]),all_manifest_entries_match:true,prior_records_checked:preservation.length,new_files:files.length,proof:hash(out+'/PERSONAL_CONFLUENCE_003.md'),result:hash(out+'/RESULT_003.md'),hard_end:clock.hard_end_utc},null,2));

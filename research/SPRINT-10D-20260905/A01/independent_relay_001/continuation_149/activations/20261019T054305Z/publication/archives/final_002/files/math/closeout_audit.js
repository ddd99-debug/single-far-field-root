// One-time local byte freeze. Do not rerun after CLOSEOUT_FREEZE.json exists.
// No network, subprocess, service, Git, Goal, process or model operations.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),base='results/c149/';
function p(s){const a=path.resolve(root,s);if(!a.startsWith(root+path.sep))throw Error('Outside activation');return a;}
const read=s=>fs.readFileSync(p(s),'utf8'),json=s=>JSON.parse(read(s));
const write=(s,t)=>fs.writeFileSync(p(s),t,'utf8');
const put=(s,v)=>write(s,JSON.stringify(v,null,2)+'\n');
const hash=s=>crypto.createHash('sha256').update(fs.readFileSync(p(s))).digest('hex');
const bytes=s=>fs.statSync(p(s)).size;
function list(s){return fs.readdirSync(p(s),{withFileTypes:true}).flatMap(e=>e.isDirectory()?list(s+'/'+e.name):[s+'/'+e.name]);}
function check(v,s){if(!v)throw Error(s);}
check(!fs.existsSync(p(base+'CLOSEOUT_FREEZE.json')),'Already frozen; do not overwrite');
const now=new Date().toISOString(),scope=json(base+'READ_SCOPE.json'),state=json(base+'STATE_DELTA.json');
check(state.verdict==='CHECKPOINT'&&!state.new_original_pair_exclusion&&!state.T_QN_closed&&!state.general_CB_closed,'Scope drift');
check(state.T0==='2026-10-19T05:43:05Z'&&state.HARD_END==='2026-10-19T15:43:05Z','Clock drift');
check(new Date(now)<new Date(state.HARD_END),'Past hard end');
state.final_byte_freeze_utc=now;
state.closeout_provenance={decision_maker:'ROOT_COORDINATOR',authority:'Original human-user authorization in fixed TASK section 209',new_human_stop_instruction:false,commands014_015:'Coordinator dispatches, not a new human stop/closeout message',mathematical_work_reopened:false};
put(base+'STATE_DELTA.json',state);
for(const name of ['RESULT.md','PAUSE_HANDOFF.md','RESUME.md']){
 const note='\nProvenance: the root coordinator chose this early mathematical CHECKPOINT\nunder original user-authorized TASK section 209. Commands014/015 were\ncoordinator dispatches; the human user sent no new stop/closeout instruction.\n';
 write(base+name,read(base+name)+note);
}
const sourceAudit=json(base+'SOURCE_BYTE_AUDIT.json');
check(sourceAudit.immutable_source_count===51&&sourceAudit.all_51_match,'Source audit failed');
for(const row of sourceAudit.immutable_sources)check(bytes(row.path)===row.expected_bytes&&hash(row.path)===row.expected_sha256,'Immutable source mismatch '+row.path);
const inputHash=hash('data/c149.md');
check(inputHash===hash('data/c149.refs/fixed_input/TASK.md'),'TASK differs from input');
check(inputHash==='669a5f8fef21b4e05696eac6d625ea5a73b338a8ace0c52aa45eefaf19ef2ae5','Original input changed');
const reviews=[];
for(const name of ['review_001','review_002']){
 const dir=base+name+'/',a=json(dir+'COORDINATOR_ACCEPTANCE.json'),r=json(dir+'REQUEST.json'),v=json(dir+'NATIVE_VERIFICATION.json');
 for(const [f,k] of [['REQUEST.json','request_sha256'],['STATEMENT.md','statement_sha256'],['PROOF.md','proof_sha256'],['NATIVE_VERIFICATION.json','native_response_sha256'],['ACTUAL_RESPONSE.json','actual_response_sha256']])check(hash(dir+f)===a[k],'Binding mismatch '+dir+f);
 check(r.statement===read(dir+'STATEMENT.md')&&r.proof===read(dir+'PROOF.md'),'Inline mismatch '+name);
 check(v.verdict==='correct'&&v.verification_report.gaps.length===0&&v.verification_report.critical_errors.length===0,'Native return mismatch');
 let verified=0;
 for(const line of read(dir+'CHECKSUMS.sha256').trim().split(/\r?\n/)){
  const m=line.match(/^([a-f0-9]{64})\s+(.+)$/);check(m,'Bad packet hash line');check(hash(dir+m[2])===m[1],'Packet hash mismatch '+name+'/'+m[2]);verified++;
 }
 reviews.push({packet:name,native_run_id:a.native_run_id,verdict:v.verdict,accepted_scope:a.accepted_scope,request_sha256:a.request_sha256,proof_sha256:a.proof_sha256,native_response_sha256:a.native_response_sha256,fixed_proof_commit_coordinator_reported:a.fixed_proof_commit,packet_checksum_entries_verified:verified,inline_statement_proof_equal:true,author_remote_query:false});
}
const frozen=json(base+'FROZEN_BYTES_AUDIT.json');
for(const row of frozen.files)check(bytes(row.path)===row.bytes&&hash(row.path)===row.sha256,'Existing frozen bytes changed '+row.path);
const derivs=['DERIVATION_002_COMPLETE_BANK_BOUNDARY_AND_CARRYING_CAP.md','DERIVATION_003_ACTUAL_GAMMA_CUTS_AND_BANK_SWEEP.md','DERIVATION_004_FULL_ATLAS_TEST_OF_CARRYING_FACE.md','DERIVATION_005_ORIGINAL_WITNESS_COMPARISON.md','DERIVATION_006_HARD_NULL_GRAPH_AND_RETAINED_CHARGE.md'];
const bp='# C149 working blueprint — CHECKPOINT; main target UNPROVED\n\n'+read(base+'PROOF.md')+'\n'+derivs.map(n=>read(base+n)).join('\n\n')+'\n\n# Main original target\n\n## statement\n\n'+read('data/c149.md')+'\n## proof\n\nUNPROVED. The first full carrying-source/history arrow is in RESULT.md.\nExactly review_001 A-C and review_002 A-D have actual native correct.\nD003-D006 and coordinator margin005 remain AUTHOR_RESEARCH. Neither\nscoped acceptance closes the main target or establishes old-atlas novelty.\nCoordinator-directed early CHECKPOINT under original user-authorized TASK209;\nno new human stop instruction and no automatic successor.\n';
write(base+'blueprint.md',bp);
check(bp.includes('## statement\n\n'+read('data/c149.md')+'\n## proof'),'Verbatim original statement missing');
const ledger=json(base+'CYCLE_AND_BRANCH_LEDGER.json');
const fields=['target_ball','source_chart','source_field_label','root_label','surface_side_tube','orientation','boundary_cancellation','chain_relation','kernel_margin','source_domain_margin','full_germ_match','Q_zero_overlap','compensation','proof_location','status'];
for(const row of ledger.cycles)for(const k of fields)check(typeof row[k]==='string'&&row[k].length>0,'Missing cycle data '+row.id+'/'+k);
check(new Set(ledger.cycles.map(x=>x.id)).size===ledger.cycles.length,'Duplicate cycle id');
const exact=json(base+'exact_checks_output.json');
check(exact.tests.length===11&&exact.tests.every(t=>t.exact_zero===true)&&exact.floating_point_samples===0,'Saved exact check mismatch');
const proofSources=scope.full_reads.filter(s=>/C048_P|C143_PROOF|DERIVATION_00[349]|DERIVATION_01[125]|COORDINATOR_007|C145_017|E146-04|E147-I[23]|E147-X3|E148-06/.test(s));
put(base+'DEPENDENCY_AUDIT.json',{generated_utc:now,verdict:'CHECKPOINT',audit_scope:'Local evidence/byte/status consistency, not a new mathematical verifier',original_input_sha256:inputHash,immutable_sources_checked:51,full_read_input_evidence_count:scope.full_reads.length,restored_does_not_mean_read:true,consumed_native_proof_paths:proofSources.map(s=>({path:s,sha256:hash(s),read_in_full:scope.full_reads.includes(s),used_scope:'Exact permitted scope recorded in DEPENDENCIES.md; no historical verdict substitutes for proof'})),reviews,frozen_preexisting_paths_unchanged:frozen.files.length,cycle_records_complete:ledger.cycles.length,cycle_required_fields:fields,saved_exact_checks:11,saved_exact_check_scope:exact.scope,new_float_scans:0,new_review_requests:0,external_theorems_imported:[],unreviewed:['DERIVATION_003','DERIVATION_004 F1-F14','DERIVATION_005','DERIVATION_006 H1-H22 including parabolic seam correction','COORDINATOR_HARD_GRAPH_MARGIN_005 and its applications'],first_unpaid_arrow:state.first_open_arrow,source_cover_is_false:'NOT_ESTABLISHED',original_pair_exclusion:false,complete_old_zero_atlas_novelty:'UNPROVED',process_stop_performed_by_author:false,publication_performed_by_author:false,coordinator_operational_closeout:'PENDING'});
fs.appendFileSync(p('memory/c149/events.md'),`\n${now}: FINAL LOCAL BYTE FREEZE. Coordinator-directed early mathematical CHECKPOINT under original human-user-authorized TASK209. No new human stop instruction. All pre-existing frozen bytes verified unchanged; both actual accepted scopes retained, all unreviewed follow-ons separate. Index, hashes and complete handoffs saved; coordinator process stop/publication pending.\n`,'utf8');
const required=['TARGET_AND_SOURCE_LOCK.md','SOURCE_CYCLE_ATLAS.md','CYCLE_AND_BRANCH_LEDGER.json','STATEMENT.md','PROOF.md','DEPENDENCIES.md','ACTUAL_Q_TRANSPORT.md','COMMON_CORRECTION.md','ACCEPTED_SCOPE_MAP.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','PAUSE_HANDOFF.md','RESUME.md'];
for(const f of required)check(bytes(base+f)>0,'Missing output '+f);
write(base+'CHECKPOINT_VALIDATION.txt',[
 'C149 local closeout validation '+now,
 'Terminal mathematical verdict: CHECKPOINT; operational closeout coordinator pending.',
 'Provenance: root coordinator decision under original user-authorized TASK209; no new human stop instruction.',
 'Original input equals fixed TASK and original SHA256: '+inputHash,
 'All 51 immutable byte/SHA256 checks: PASS',
 'Recorded complete input/evidence reads: '+scope.full_reads.length+'; restored sources are not automatically read.',
 'Existing frozen packet/return/prior-checkpoint paths unchanged: '+frozen.files.length,
 'Review_001 actual correct A-C, and review_002 actual correct A-D: exact bound hashes and inline bytes PASS.',
 'Complete cycle ledger objects: '+ledger.cycles.length+'; all '+fields.length+' required fields present.',
 'Saved exact BigInt polynomial checks: 11 PASS; no new floating scan; algebra does not prove source cover.',
 'Required nonempty deliverables: '+required.length,
 'Full original main statement present verbatim in blueprint; main proof remains UNPROVED.',
 'D003-D006/root005 are unreviewed. Parabolic seam correction and pending central attachment saved.',
 'No new verifier/model/agent/service/Goal/Git/process/publication action by author.',
 'closeout_audit.js enforces final JSON parse and every index/checksum readback before successful return.'
 ].join('\n')+'\n');
const flat=list(base.slice(0,-1)).filter(s=>!s.includes('/review_')&&!s.includes('/checkpoints/')&&!['OBJECT_INDEX.json','CHECKSUMS.sha256','CLOSEOUT_FREEZE.json'].includes(path.basename(s)));
const closeoutFiles=[...flat,...list('memory/c149')].sort();
put(base+'CLOSEOUT_FREEZE.json',{frozen_utc:now,activation:'20261019T054305Z',verdict:'CHECKPOINT',provenance:state.closeout_provenance,scope:'Complete working mathematical closeout bytes and append-only memory; prior immutable packets/checkpoint remain separately protected. This manifest schedules nothing and does not claim operational shutdown.',original_clock:{T0:state.T0,freeze:state.freeze,closeout:state.closeout,HARD_END:state.HARD_END},files:closeoutFiles.map(s=>({path:s,bytes:bytes(s),sha256:hash(s)}))});
const all=new Set([...list(base.slice(0,-1)),...list('memory/c149'),...scope.full_reads,...sourceAudit.immutable_sources.map(x=>x.path),'data/c149.refs/FIXED_SOURCE_MAP.json']);
all.delete(base+'CHECKSUMS.sha256');all.delete(base+'OBJECT_INDEX.json');
const paths=[...all].sort();
const objects=paths.map(s=>({path:s,bytes:bytes(s),sha256:hash(s),role:s.includes('/review_')?'FROZEN_REVIEW_OR_COORDINATOR_EVIDENCE':s.includes('/checkpoints/')?'PRIOR_IMMUTABLE_CHECKPOINT':s.startsWith('memory/')?'APPEND_ONLY_AUTHOR_MEMORY':s.startsWith(base)?'FROZEN_MATHEMATICAL_CLOSEOUT':'INPUT_OR_NATIVE_SOURCE; READING_SCOPE_SEPARATE'}));
put(base+'OBJECT_INDEX.json',{generated_utc:now,scope:'This activation only; complete mathematical text, follow-ons, failures, requests/returns, memory and restored/source evidence; no canonical promotion',objects});
const checksumPaths=[...paths,base+'OBJECT_INDEX.json'].sort();
write(base+'CHECKSUMS.sha256',checksumPaths.map(s=>hash(s)+'  '+path.relative(p(base.slice(0,-1)),p(s)).replaceAll('\\','/')).join('\n')+'\n');
for(const row of objects)check(bytes(row.path)===row.bytes&&hash(row.path)===row.sha256,'Index readback failed '+row.path);
for(const row of json(base+'CLOSEOUT_FREEZE.json').files)check(bytes(row.path)===row.bytes&&hash(row.path)===row.sha256,'Freeze readback failed '+row.path);
for(const row of frozen.files)check(hash(row.path)===row.sha256,'Old frozen byte changed '+row.path);
let checksumCount=0;
for(const line of read(base+'CHECKSUMS.sha256').trim().split('\n')){const m=line.match(/^([a-f0-9]{64})\s+(.+)$/);check(m,'Malformed final checksum');check(hash(base+m[2])===m[1],'Checksum readback failed '+m[2]);checksumCount++;}
let jsonCount=0;for(const s of list(base.slice(0,-1)).filter(s=>s.endsWith('.json'))){json(s);jsonCount++;}
console.log(JSON.stringify({final_byte_freeze_utc:now,verdict:'CHECKPOINT',review_scopes:'001 A-C; 002 A-D only',indexed_objects:objects.length,checksum_paths_verified:checksumCount,json_files_parsed:jsonCount,existing_frozen_paths_unchanged:frozen.files.length,closeout_files_frozen:closeoutFiles.length,immutable_sources:51,full_read_input_evidence_files:scope.full_reads.length,checksum_manifest_sha256:hash(base+'CHECKSUMS.sha256'),closeout_freeze_sha256:hash(base+'CLOSEOUT_FREEZE.json'),mathematical_closeout:'SAVED',coordinator_process_stop_publication:'PENDING'}));

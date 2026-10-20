'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),out=path.join(root,'results','R015_R'),at=new Date().toISOString();
function safe(p,base=root){const a=path.resolve(base,p),r=path.relative(base,a);if(r.startsWith('..')||path.isAbsolute(r))throw Error('Outside workspace');return a;}
function hash(p,base=root){const b=fs.readFileSync(safe(p,base));return {path:p.replaceAll('\\','/'),bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};}
function read(p,base=root){return JSON.parse(fs.readFileSync(safe(p,base),'utf8').replace(/^\uFEFF/,''));}
function save(n,x){if(!/_005\.json$/.test(n))throw Error('Only new stage JSON allowed');fs.writeFileSync(safe(n,out),JSON.stringify(x,null,2)+'\n',{encoding:'utf8',flag:'wx'});}
const iv=read('INPUT_VERIFICATION_005.json',out);
const prior=iv.all_prior_results_snapshot.map(e=>{const h=hash(e.path,out);if(h.bytes!==e.bytes||h.sha256!==e.sha256)throw Error('Prior file changed: '+e.path);return {...h,unchanged:true};});
const first=hash('FIRST_REPORT_005.md',out);
const firstExpected='eb2bfed636ac6f1d28dd2dc88c17346cd0e481888bd98c278e8c39b204d2e57d';
if(first.sha256!==firstExpected)throw Error('First report changed');
const checkedSources=[...iv.source_checks,...iv.main_checks].map(e=>{const h=hash(e.path);if(h.bytes!==e.bytes||h.sha256!==e.sha256)throw Error('Input changed: '+e.path);return {...h,unchanged_since_initial_check:true};});
const refs='data/cb2d/CB2D-R001-20261016.refs/',mp='input/inbox/MAIN_003/',add='input/inbox/REVIEW_ADDENDUM_005/';
const fullReads=[
 ['input/RUN_CLOCK.json','Unchanged original activation/window.'],
 [mp+'PERSONAL_CONFLUENCE_003.md','Entire 27168-byte proof read in complete tool response baf3f6 after first combined response was truncated. New sections 3--5 reconstructed. C003 discussion read as scope context, not proof premise.'],
 [mp+'DEPENDENCY_GRAPH_003.json','Exact stated dependency/status boundaries.'],
 [mp+'RESULT_003.md','Complete claimed scope and next allocation.'],
 [mp+'STATE_DELTA_003.md','Complete author stage delta and limits.'],
 [mp+'FROZEN_MANIFEST.json','Complete manifest metadata; no claim to have read every historical file it lists.'],
 [mp+'READ_FAILURE_003.json','Actual author read-failure record; its missing radial path is not a premise of MAIN003 sections 3--5.'],
 [add+'R_004_REFERENCE_SUPPLY.json','Complete receipt; delivery at 20:28:59.866419Z is not model notification or proof reading.'],
 [add+'FIXED_HISTORY_MANIFEST.json','Complete fixed index read as metadata. Only relevant delivered sources checked; no claim of all-source proof reading.'],
 [refs+'R001_BOUNDARY_ORDER.md','Complete prospective reread; self-contained weighted boundary finite-order argument reconstructed only for P002 coverage.'],
 [refs+'R001_ACTIVE_CELLS.md','Complete prospective reread; exact complete-cell coverage, all real phases, hidden fields and hull sources.']
].map(([p,scope])=>({...hash(p),read_scope:'COMPLETE_THIS_STAGE_BEFORE_FIRST_REPORT',carrying_scope:scope}));
const shared=[
 ['data/cb2d/CB2D-R001-20261016.md','Original full problem, previously completely read; same fixed physical semantics.'],
 [refs+'R001_GEOMETRY.md','Previously fully read and reconstructed in R004; accessible-contact/exposed-hull chain only. No new complete R005 read claimed.'],
 [refs+'R001_FULL_SOURCE.md','Previously fully read; actual layer/optical/radiation normalization only, not separate radiation-Gram exclusion.'],
 [refs+'R001_ERRATA.md','Previously fully read; chronology/scope only. Current bytes verified against delivery receipt, not acceptance from labels.'],
 ['input/inbox/P_002/PERSONAL_DERIVATION_002.md','Previously full R004 read/reconstruction; complete kernel defect, finite residual and incoming adjoint construction. No new R005 full reread claimed.'],
 ['results/R015_R/TARGETED_CHALLENGE_001.md','R-authored predecessor; no self-certification. Optional ambient augmented-method dependency only.'],
 ['results/R015_R/LATE_INPUT_RECONSTRUCTION_004.md','R004 late-input reconstruction is preserved historical work, not backdated to the initial absent-input lookup.'],
 ['results/R015_R/REVIEWER_COUNTERTEST_004.md','Preserved author-only reviewer addition; not a carrying proof for R005 and not independently reviewed here.']
].map(([p,scope])=>({...hash(p),read_scope:'PRIOR_SAME_IDENTITY_CONTEXT_OR_PRESERVATION_ONLY',scope}));
save('FIRST_FREEZE_RECEIPT_005.json',{
 stage:'R_005',verdict:'CHECKPOINT',first_report:first,observed_written_and_hashed_by_utc:'2026-10-20T20:51:33Z',
 filesystem_last_write_utc:fs.statSync(safe(first.path,out)).mtime.toISOString(),verified_unchanged_at_utc:at,
 before_later_feedback:true,MAIN004_read:false,later_feedback_used:false,
 participating_not_fresh_terminal_review:true,shared_R001_author_dependency_disclosed:true,
 hard_end_utc:'2026-10-21T01:14:23Z',round_stopped:false
});
save('PRESERVATION_CHECK_005.json',{
 stage:'R_005',at_utc:at,baseline_record:hash('INPUT_VERIFICATION_005.json',out),all_preexisting_files_checked:prior.length,
 all_preexisting_files_unchanged:true,files:prior,first_report_005_unchanged:true,first_report_005:first,
 carrying_inputs_unchanged:checkedSources,scope:'Every preexisting results file was compared with the stage-entry snapshot, including all old first reports and failure evidence.',round_stopped:false
});
save('EXECUTION_RECORD_005.json',{
 stage:'R_005',at_utc:at,mathematical_numerical_runs:0,replay_retries:0,
 input_verification:{command:'node results/R015_R/verify_inputs_005.js',observed_tool_chunk:'5d3847',observed_exit_code:0,source_checks:3,main_checks:6,prior_files:70,all_matches:true},
 reading_issue:{operation:'Initial combined functions output',effect:'MAIN003 proof display truncated',handling:'Complete untruncated reread in tool chunk baf3f6 before FIRST_REPORT_005',not_permission_failure:true,not_proof_failure:true},
 preserved_prior_failures:[
  {path:'P002_ALGEBRA_FAILURE_004.json',status:'Unchanged; no retry. Child launch cause remains UNKNOWN as recorded.'},
  {path:'FREEZE_INPUT_CHANGE_004.json',status:'Unchanged; prior preservation guard stopped on late source arrival before manifests.'}
 ],
 author_failure_read:{path:mp+'READ_FAILURE_003.json',scope:'Author failed radial-source lookup in a different workspace, not this reviewer execution and not carrying new nested proof.'},
 this_freeze_completed_operations:['All 70 prior files matched snapshot','FIRST_REPORT_005 hash matched','All recorded carrying inputs matched','Requested stage ledgers and reports prepared'],
 no_new_execution_failure_observed_before_this_record:true,
 no_service_goal_git_control_permission_or_whole_verifier_action:true,round_stopped:false
});
save('READ_LEDGER_005.json',{
 stage:'R_005',at_utc:at,verdict:'CHECKPOINT',RH_MODE:'AUDIT_RH',problem_id:'cb2d/CB2D-R001-20261016',
 activation:'CB2D-R015-20261020T191423Z-96ce6c64',hard_end_utc:'2026-10-21T01:14:23Z',
 identity:'Same R, participating nonauthor for NEW MAIN003 proof; R authored predecessor R_001.',
 permitted_visibility:'Current own workspace, explicitly supplied late-source and MAIN003 packets, prior same-identity R context. No current MAIN004 or C003 numerical chain read.',
 chronology:{R004_initial_missing:'True and preserved; no retrospective read',R004_first_report_frozen_utc:'2026-10-20T20:28:52.6718025Z',coordinator_delivery_utc:'2026-10-20T20:28:59.866419Z',delivery_not_model_message_or_read:true,R004_later_full_reads_recorded_by_utc:'2026-10-20T20:43:12Z',R005_actual_full_rereads:'Current stage visible tool responses 13c2e2 and 8889c7 before FIRST_REPORT_005; per-read timestamps not reconstructed',FIRST_REPORT005_observed_by_utc:'2026-10-20T20:51:33Z'},
 complete_reads:fullReads,
 selected_metadata_read:{...hash(mp+'READ_LEDGER_003.json'),read_scope:'Top-level property schema plus complete selected fields reading_time_policy, P002_delivery_check, limits, and relevant_reads filtered by P_002|R_001|FULL_SOURCE|PERSONAL_CONFLUENCE_003|BOUNDARY_ORDER|ACTIVE_CELLS',not_full_model_read:true,whole_file_hash_checked:true,authority:'Author reading record only, not independent proof acceptance'},
 prior_context:shared,
 discovery_only:['Top-level file listings of REVIEW_ADDENDUM_005 and MAIN_003','No inbox-wide search for MAIN004 or later author feedback'],
 checksum_only_reads:'All 70 prior results files, supplied manifest/source identities and stage output bytes; this is not a fresh mathematical read of every artifact.',
 imports:{standard:'Smooth-domain trace/Dirichlet spectral decomposition, constant-coefficient unique continuation, exterior Dirichlet uniqueness/2D radiation flux, Bessel equations/complete integer series and Wronskians as explicitly reconstructed.',external_new_theorem:false,new_search:false,own_predecessor_independently_accepted:false},
 excluded:['C003 numerical code/inputs/replay','MAIN004 result','R004 replay retry','New seed certificate','Whole-general-branch or whole-target verifier','Outside-workspace sources','Nested models','Forbidden memory/search retries','Control/Goal/Git/services/permissions mutation'],
 reviewer_addition_status:'No new theorem promoted. The allocation derivative describes an unpaid joint calculation; R004 probe-radius addition remains author-only.',
 first_open_arrow:'Original prescribed source forces universal strict full-kernel separation, or one admissible exact physically realized zero.',round_stopped:false
});
const nodes=[
 {id:'ORIGINAL',status:'FROZEN_TARGET',claim:'Fixed k,d, coefficient-one plane, actual smooth Jordan materials and full complex response'},
 {id:'DELIVERY',status:'IDENTITY_VERIFIED_NOT_PROOF_ACCEPTANCE',claim:'Exact already-indexed geometry bytes delivered at 20:28:59.866419Z; no retrospective read',evidence:'INPUT_VERIFICATION_005.json'},
 {id:'BO',status:'SUPPORTED_TARGETED_DEPENDENCY_CHECK',claim:'Finite original-wall order via weighted harmonic proof and planar lift',evidence:refs+'R001_BOUNDARY_ORDER.md'},
 {id:'EXPOSED',status:'PRIOR_COMPLETE_RECONSTRUCTION_AT_DECLARED_SCOPE',claim:'Accessible transverse finite exposed hull geometry',evidence:refs+'R001_GEOMETRY.md'},
 {id:'COVERAGE',status:'SUPPORTED_TARGETED_DEPENDENCY_CHECK',claim:'Hypothetical distinct same-data pairs lie in strict nesting or P002 complete nonnested cell geometry, with separate hidden fields',evidence:refs+'R001_ACTIVE_CELLS.md'},
 {id:'PDEF',status:'PRIOR_PARTICIPATING_R004_RECONSTRUCTION',claim:'Complete-kernel interior defect and all-column finite residual at exact comparison geometry'},
 {id:'XPA',status:'SUPPORTED_NEW_MAIN003_RECONSTRUCTION',claim:'Actual t in full X; fixed-geometry reduced P_A with full complement'},
 {id:'SOURCE',status:'SUPPORTED_NEW_MAIN003_RECONSTRUCTION',claim:'q_Omega=Nw_K+(N_A-Lambda_out)t and exact interior defect projection'},
 {id:'ADJOINT',status:'SUPPORTED_NEW_MAIN003_RECONSTRUCTION',claim:'Incoming adjoint, nonzero inner datum when delta_N>0, Lv_N=-1_B r_N'},
 {id:'MOMENT',status:'SUPPORTED_NEW_MAIN003_RECONSTRUCTION',claim:'Both actual original wall moments equal the same plane moment delta_N, even off root'},
 {id:'JUMP',status:'SUPPORTED_DIAGNOSTIC_ONLY',claim:'Full exact-kernel defect jumps at the resonant disk shell; all accidental modes retained'},
 {id:'RESPONSE',status:'SUPPORTED_DIAGNOSTIC_ONLY',claim:'Actual full disk L2 far-field response is continuous and different through the jump, with complete J/Y tails'},
 {id:'RPRE',status:'SHARED_R_AUTHOR_ONLY',claim:'Predecessor R_001 ambient nonlinear Schur interface; not self-certified'},
 {id:'JOINT',status:'UNPAID_ALLOCATION_CONDITION',claim:'Concrete joint spectral/source range or cokernel analysis plus paid nonlinear remainder; smoothness alone insufficient'},
 {id:'RPROBE',status:'REVIEWER_AUTHOR_ONLY_UNCHANGED',claim:'R004 probe-radius addendum not independently accepted or used as premise here'},
 {id:'TERMINAL',status:'OPEN',claim:'U/B/N/P and general N2/X2/X0/M'}
];
const edges=[['ORIGINAL','BO'],['BO','EXPOSED'],['EXPOSED','COVERAGE'],['ORIGINAL','XPA'],['PDEF','SOURCE'],['XPA','SOURCE'],['XPA','ADJOINT'],['SOURCE','MOMENT'],['ADJOINT','MOMENT'],['PDEF','JUMP'],['ORIGINAL','RESPONSE'],['RPRE','JOINT'],['SOURCE','JOINT'],['MOMENT','JOINT']];
save('DEPENDENCY_GRAPH_005.json',{
 stage:'R_005',at_utc:at,verdict:'CHECKPOINT',nodes,edges:edges.map(([from,to])=>({from,to})),
 scope_separation:['COVERAGE is checked only for P002 geometry coverage; MAIN003 source proof is independently restricted to arbitrary smooth strict nesting','JUMP is an interface diagnostic, not a new generic configuration exclusion','RESPONSE does not promote C003 numerical evidence','MOMENT holds off root and is not opposite-sign source incompatibility','JOINT is a requested new input, not a proved inverse or step','RPROBE has no carrying outgoing edge'],
 no_proof_repair_needed:true,new_reviewer_theorem_accepted:false,
 first_unsupported_terminal_arrow:'Universal strict original-plane full-kernel separation or one exact physically realized zero remains absent.',
 allocation:'Conditional GO only for concrete simultaneous spectral/source range or cokernel input with full physical terms and a paid remainder; NO-GO for smoothness-only or repeated positivity request.',
 participating_review:true,fresh_terminal_review:false,whole_general_branch_accepted:false,round_stopped:false
});
const files=fs.readdirSync(out,{withFileTypes:true}).filter(e=>e.isFile()&&/_005\.[^.]+$/.test(e.name)&&e.name!=='CHECKSUMS_005.json').map(e=>hash(e.name,out)).sort((a,b)=>a.path.localeCompare(b.path));
for(const f of files)if(f.path.endsWith('.json'))read(f.path,out);
save('CHECKSUMS_005.json',{algorithm:'SHA256',stage:'R_005',at_utc:at,verdict:'CHECKPOINT',self_excluded:true,first_report_sha256:firstExpected,all_70_prior_files_unchanged:true,mathematical_evidence:'Analytic targeted reconstruction; no numerical replay or whole verifier.',round_stopped:false,files});
console.log(JSON.stringify({stage:'R_005',prior_files_unchanged:prior.length,new_files_checksummed:files.length,first_report_unchanged:true,manifest:hash('CHECKSUMS_005.json',out),round_stopped:false},null,2));

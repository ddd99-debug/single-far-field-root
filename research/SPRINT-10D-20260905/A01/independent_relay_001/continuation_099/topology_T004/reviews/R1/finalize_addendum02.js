// New addendum artifacts only; fail if any destination already exists.
const fs=require('fs'), path=require('path'), crypto=require('crypto');
const root=process.cwd(), rel='results/c018_topology/T004/';
const own=path.resolve(root,rel,'reviews/R1');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(p);
const binding=p=>{const b=read(p);return {bytes:b.length,sha256:hash(b)};};
const json=p=>JSON.parse(read(p).toString('utf8'));
const ownPath=n=>path.join(own,n);
const integrity=json(ownPath('ADDENDUM02_INTEGRITY.json'));
const original=json(ownPath('READ_BINDINGS.json'));
function save(name,value){fs.writeFileSync(ownPath(name),JSON.stringify(value,null,2)+'\n',{flag:'wx'});}
function verify(packet){
  const dir=path.resolve(root,packet.directory);
  const m=binding(path.join(dir,'MANIFEST.json'));
  if(m.sha256!==packet.manifest.sha256)throw Error('Manifest changed');
  for(const e of packet.entries){
    const p=path.resolve(dir,e.path);
    if(!p.startsWith(dir+path.sep))throw Error('Path escape');
    const v=binding(p);
    if(v.sha256!==e.sha256 || v.bytes!==e.bytes)throw Error('Packet changed: '+e.path);
  }
}
verify(integrity.base); verify(integrity.new_packet);
const preserved=integrity.protected_original_files.map(e=>{
  const v=binding(ownPath(e.path));
  if(v.sha256!==e.sha256 || v.bytes!==e.bytes)throw Error('Original changed: '+e.path);
  return {...e,unchanged_at_final_check:true};
});
const newDir=path.resolve(root,integrity.new_packet.directory);
function lines(p){const s=read(p).toString('utf8');const a=s.split(/\r?\n/);if(a[a.length-1]==='')a.pop();return a.length;}
const newReads=['MANIFEST.json',...integrity.new_packet.entries.map(e=>e.path)].map(n=>({
  path:integrity.new_packet.directory+n,...binding(path.join(newDir,n)),
  inspection:n==='MANIFEST.json'?'complete_structured_manifest_and_hash_check':'complete_text_read',
  full_text_read:n!=='MANIFEST.json',
  total_lines:lines(path.join(newDir,n)),
  record_basis:'Actual returned tool displays in this same clarification turn; not inferred from integrity checks'
}));
const currentScopes=[
  ['authors/B/PROOF.md',[[141,159]],false],
  ['authors/A/RESULT.md',[],true],
  ['authors/A/JOINT_SECOND_PHASE_TEST.md',[],true],
  ['authors/A/PACKET01_ERRATA.md',[],true],
  ['authors/A/PROOF.md',[[49,77]],false],
  ['authors/C/AXIAL_FINAL_ATTACK.md',[[35,72]],false],
  ['authors/C/SCOPE_CORRECTION_003_C033.md',[],true]
];
const rereads=currentScopes.map(([n,ranges,full])=>{
  const p=path.resolve(root,integrity.base.directory,n);
  return {path:integrity.base.directory+n,...binding(p),inspection:full?'complete_text_reread':'specified_text_intervals_reread',text_intervals:full?[[1,lines(p)]]:ranges};
});
const inheritedNames=[
 'authors/A/PROOF.md','authors/B/PROOF.md','authors/C/PROOF.md',
 'authors/A/code/exact_geometry_cost.js','authors/A/logs/exact_geometry_cost_v1.json',
 'authors/A/JOINT_SECOND_PHASE_TEST.md','authors/A/code/joint_second_phase_v2.js',
 'authors/C/AXIAL_FINAL_ATTACK.md','authors/C/SCOPE_CORRECTION_003_C033.md',
 'authors/B/PARALLEL_WALL_SECOND_PHASE.md','authors/B/UNIT_STEP_GEOMETRY_CHECK.md',
 'authors/B/SCOPED_PROOF_V1.md',
 'dependencies/inputs/c099/continuation_076/phase070/dependencies/C033.md',
 'dependencies/results/c018_topology/T002/authors/B/PROOF.md'
];
const inherited=inheritedNames.map(n=>{
  const e=original.records.find(r=>r.path===n);
  if(!e)throw Error('Missing prior read record: '+n);
  return e;
});
const now=new Date().toISOString();
const bind={
  role:'R1',stage:'C099',problem_id:'c018_topology/T004',
  scope:'SAME_CONTEXT_FINITE_CLARIFICATION_BINDING_NO_NEW_RESEARCH',
  completed_utc:now,
  base_manifest_sha256:integrity.base.manifest.sha256,
  new_manifest_sha256:integrity.new_packet.manifest.sha256,
  object_composition:'Immutable packet01 plus packet02 FINAL_CLARIFICATIONS and six updated lead files; metadata and guide bound separately',
  report:binding(ownPath('ADDENDUM_02.md')),
  packet_integrity:{base_entries:152,new_entries:9,all_hashes_and_sizes_match:true,checked_at_initial_and_final:true,details_file:'ADDENDUM02_INTEGRITY.json',details_binding:binding(ownPath('ADDENDUM02_INTEGRITY.json'))},
  new_object_reads:newReads,
  base_affected_source_rereads:rereads,
  actual_base_to_new_comparisons:integrity.changes,
  original_full_read_record:{path:'READ_BINDINGS.json',...binding(ownPath('READ_BINDINGS.json')),semantic_read_count:original.semantic_read_count,read_all_152_as_text:false,scope:'Preserved same-context complete proof/dependency reads; not a new claim of rereading all proofs during this addendum'},
  inherited_relevant_read_records:inherited,
  original_report_current_inspection:{path:'REPORT.md',...binding(ownPath('REPORT.md')),mode:'Targeted rg excerpts for patch, constant, ring, first, C033, 25, clarification and regular; original same-context report otherwise retained'},
  original_control_current_inspection:{path:'FINAL_CONTROL_STATE.json',...binding(ownPath('FINAL_CONTROL_STATE.json')),mode:'complete JSON text read'},
  original_records_and_reproduction:preserved,
  geometry_script_rerun:false,mfs_runs:0,
  source_exposure:{historical_author_source_scope_labels:true,lead_boundary_classifications:true,own_prior_report:true,peer_reports:false,peer_verdicts:false,labels_used_as_mathematical_premises:false,memory_queried:false},
  public_paper_scope:'LOCAL_ONLY designation checked as operational instruction; no archive/upload/enforcement attestation',
  out_of_object_not_read:['evidence/pre_clarification02/*','lead RESULT.md and RESUME.md referenced only by CHANGE_BINDINGS rows','ARCHIVE_SCOPE.md','peer review directories'],
  method_code:{audit:'addendum02_audit.js',audit_binding:binding(ownPath('addendum02_audit.js')),finalizer:'finalize_addendum02.js',finalizer_binding:binding(ownPath('finalize_addendum02.js'))},
  operational_failures:[{action:'First attempt to compose Markdown apply_patch tool call',result:'JavaScript SyntaxError: missing ) after argument list',effect:'Failed before nested tool execution; no file written',resolution:'Reissued syntactically valid patch; no original file changed'}]
};
save('ADDENDUM_02_BINDINGS.json',bind);
const state={
  role:'R1',role_kind:'SAME_CONTEXT_NONAUTHOR_CLARIFICATION_AUDITOR',
  stage:'C099',problem_id:'c018_topology/T004',RH_MODE:'AUDIT_RH',
  RH_MODE_scope:'Role classification only; no service or formalization',
  requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',fork:'none',
  backend_identity:'UNKNOWN',runtime_model_attestation:'NOT_QUERIED_OR_TESTED',
  completed_utc:now,review_complete:true,terminal_verdict:'CHECKPOINT',
  contribution_classification:'NO_NEW_TERMINAL_BRIDGE',CB:'UNRESOLVED',SC:'UNRESOLVED',
  base_manifest_sha256:bind.base_manifest_sha256,new_manifest_sha256:bind.new_manifest_sha256,
  packet01_matches:152,packet02_matches:9,preserved_original_files:preserved.length,
  original_report_sha256:binding(ownPath('REPORT.md')).sha256,
  addendum_sha256:binding(ownPath('ADDENDUM_02.md')).sha256,
  addendum_bindings_sha256:binding(ownPath('ADDENDUM_02_BINDINGS.json')).sha256,
  scope_assessment:'Clarifications support the expressly governed researched boundary, not literal equivalence to every original sentence; no mathematical strengthening or certificate',
  remaining_issues:[
    {id:'LITERAL_NONCONSTANT',finding:'Common lead footer says nonconstant; governing item 2 supports nonzero with no constancy asserted',disposition:'Explicitly recorded; suggested future wording only; frozen object not edited'},
    {id:'LINEAGE_BEFORE_HASH',finding:'DEPENDENCY_SCOPE ledger before hash is not packet01; RESULT/RESUME rows are outside composed lead files',disposition:'Actual base-to-new comparison independently bound; intermediate history not verified'}
  ],
  first_unsupported_arrow:'For the selected strict-nested construction route only: attainable complete correction of the actual source-specific residual by joint real geometry with useful full-response and nonlinear cost bounds to a smooth distinct positive-gap endpoint.',
  first_arrow_is_global_target_equivalence:false,
  service_submission:'NOT_SUBMITTED',service_acceptance_claimed:false,
  other_service_runtime:'NOT_QUERIED; task/packet declaration distinguished from external state',
  new_carrying_theorem_selected:false,
  peer_reviews_read:false,peer_verdicts_read:false,memory_queried:false,
  child_contexts_spawned:0,model_tests:0,verifier_calls:0,lean_actions:0,
  git_actions:0,goal_actions:0,config_account_database_install_deviceB_actions:0,
  geometry_reruns:0,mfs_runs:0,web_requests:0,
  owned_requests:{all_returned:true,pending:[],persistent_processes:[],child_contexts:[],reviewer_requests:[],verifier_requests:[],pending_user_questions:[]},
  finalizer_execution_note:'Synchronous local artifact creation and integrity checks only; no background processes or queued requests',
  original_four_records_overwritten:false,reproduction_outputs_modified:false,
  frozen_sources_modified:false,writes_confined_to:rel+'reviews/R1/',
  goal_runtime:'ROOT_OWNED_NOT_QUERIED_OR_MODIFIED',
  archive_status:'ROOT_OWNED_NOT_PERFORMED_OR_ATTESTED_BY_R1',
  public_papers_and_complete_extracted_text:'LOCAL_ONLY under object instruction; no upload by R1',
  ready_to_return_normally:true,
  operational_failures:bind.operational_failures
};
save('FINAL_CONTROL_STATE_ADDENDUM02.json',state);
const produced=['ADDENDUM_02.md','ADDENDUM_02_BINDINGS.json','FINAL_CONTROL_STATE_ADDENDUM02.json','ADDENDUM02_INTEGRITY.json','addendum02_audit.js','finalize_addendum02.js'];
fs.writeFileSync(ownPath('ADDENDUM02_CHECKSUMS.sha256'),produced.map(n=>binding(ownPath(n)).sha256+'  '+n).join('\n')+'\n',{flag:'wx'});
console.log(JSON.stringify({status:'COMPLETE',base_matches:152,new_matches:9,originals_preserved:preserved.length,outputs:produced.slice(0,3).map(n=>({path:n,...binding(ownPath(n))})),pending:[]},null,2));

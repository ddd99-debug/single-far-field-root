'use strict';
// Local byte-integrity and closeout generator. No network/model/process control.
// Run from the activation workspace. --verify is read-only.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const root = fs.realpathSync(process.cwd());
const out = 'results/c152';
const review = out + '/review_001';
const activation = 'C152_20261020T142647Z';
const now = new Date().toISOString();
function inside(p) {
  const q = path.resolve(root, p);
  if (q !== root && !q.startsWith(root + path.sep)) throw Error('Outside workspace: ' + p);
  return q;
}
function bytes(p) { return fs.readFileSync(inside(p)); }
function text(p) { return bytes(p).toString('utf8').replace(/^\uFEFF/, ''); }
function json(p) { return JSON.parse(text(p)); }
function hash(b, algorithm='sha256') { return crypto.createHash(algorithm).update(b).digest('hex'); }
function digest(p) { return hash(bytes(p)); }
function atomic(p, content) {
  const target = inside(p), temp = inside(p + '.tmp');
  fs.mkdirSync(path.dirname(target), {recursive:true});
  fs.writeFileSync(temp, content, {encoding:'utf8'});
  fs.renameSync(temp, target);
}
function save(p, object) { atomic(p, JSON.stringify(object, null, 2) + '\n'); }
function walk(p) {
  return fs.readdirSync(inside(p), {withFileTypes:true}).flatMap(e => {
    const q = p + '/' + e.name;
    if (e.isSymbolicLink()) throw Error('Unexpected symlink: ' + q);
    return e.isDirectory() ? walk(q) : [q];
  }).sort();
}
function check(condition, message) { if (!condition) throw Error(message); }
function manifestCheck(p, base) {
  const lines = text(p).trim().split(/\r?\n/);
  const records = lines.map(line => {
    const m = /^([0-9a-f]{64})  (.+)$/.exec(line);
    check(m, 'Bad manifest line: ' + line);
    const q = base ? base + '/' + m[2] : m[2];
    const actual = digest(q);
    return {path:q, expected_sha256:m[1], actual_sha256:actual, match:actual===m[1]};
  });
  check(records.every(x=>x.match), 'Manifest mismatch: ' + p);
  return records;
}
const required = [
  'RESULT.md','CANDIDATE_FAMILY.md','RESONANCE_LEDGER.md','PHYSICAL_TRACE_MATCH.md',
  'REALIZATION_OR_EXCLUSION.md','ACCEPTED_SCOPE_MAP.md','READ_SCOPE.json',
  'STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CHECKSUMS.sha256','PAUSE_HANDOFF.md',
  'RESUME.md'
];
const verifyOnly = process.argv.includes('--verify');
check(verifyOnly || process.argv.includes('--build'), 'Use --build or --verify');
const frozen = manifestCheck(review + '/CHECKSUMS.sha256', review);
const acceptance = json(review + '/ACCEPTANCE.json');
const request = json(review + '/REQUEST.json');
const wire = json(review + '/NATIVE_REQUEST.json');
const response = json(review + '/NATIVE_VERIFICATION.json');
const responseCopy = json(review + '/ACTUAL_RESPONSE.json');
const bindings = json(review + '/DEPENDENCY_BINDINGS.json');
check(Object.keys(request).sort().join(',')==='proof,statement', 'Unexpected author request fields');
check(request.statement===text(review+'/STATEMENT.md'), 'Statement field mismatch');
check(request.proof===text(review+'/PROOF.md'), 'Proof field mismatch');
check(JSON.stringify(request)===JSON.stringify(wire), 'Wire semantic mismatch');
check(digest(review+'/REQUEST.json')===digest(review+'/NATIVE_REQUEST.json'), 'Wire byte mismatch');
check(JSON.stringify(response)===JSON.stringify(responseCopy), 'Return semantic mismatch');
check(response.verdict==='correct' && acceptance.native_verdict==='correct', 'Unexpected native verdict');
const acceptedHashes = {
  'STATEMENT.md':'statement_sha256',
  'PROOF.md':'complete_proof_sha256',
  'REQUEST.json':'author_request_sha256',
  'NATIVE_REQUEST.json':'actual_wire_request_sha256',
  'NATIVE_VERIFICATION.json':'native_verification_sha256',
  'ACTUAL_RESPONSE.json':'actual_response_copy_sha256'
};
for (const [file,key] of Object.entries(acceptedHashes))
  check(digest(review+'/'+file)===acceptance[key], 'Acceptance binding mismatch: '+file);
const bodyChecks = bindings.bindings.map(b=>{
  const raw=bytes(b.frozen_copy);
  const body=raw.toString('utf8').replace(/^\uFEFF/,'');
  const record = {
    path:b.frozen_copy, sha256:hash(raw), byte_count:raw.length,
    hash_match:hash(raw)===b.sha256, length_match:raw.length===b.bytes,
    complete_body_in_consumed_proof:request.proof.includes(body),
    role:b.role
  };
  check(record.hash_match && record.length_match && record.complete_body_in_consumed_proof,
    'Dependency body mismatch: '+b.frozen_copy);
  return record;
});
const roleAudit = json(review+'/EXECUTION_ROLE_AUDIT/ROLE_CAP_DEVIATION.json');
check(roleAudit.status==='ROLE_CAP_EXCEEDED', 'Missing role-cap deviation');
const sourceMap = json('data/c152.refs/FIXED_SOURCE_MAP.json');
const sourceChecks = sourceMap.map(s=>{
  const b=bytes(s.local), sha=hash(b);
  const blob=hash(Buffer.concat([Buffer.from('blob '+b.length+'\0'),b]),'sha1');
  return {
    id:s.id,path:s.local,label:s.label,bytes:b.length,sha256:sha,git_blob_sha1:blob,
    expected_bytes:s.bytes,expected_sha256:s.sha256,expected_git_blob_sha1:s.git_blob_sha1,
    length_match:b.length===s.bytes,sha256_match:sha===s.sha256,git_blob_match:blob===s.git_blob_sha1
  };
});
check(sourceChecks.every(s=>s.length_match&&s.sha256_match&&s.git_blob_match),
  'Fixed original source byte mismatch');

if (verifyOnly) {
  for (const file of required) check(fs.existsSync(inside(out+'/'+file)), 'Missing '+file);
  const finalManifest=manifestCheck(out+'/CHECKSUMS.sha256','');
  const receipt=json(out+'/CLOSEOUT_RECEIPT.json');
  check(receipt.manifest_sha256===digest(out+'/CHECKSUMS.sha256'), 'Receipt manifest mismatch');
  check(receipt.manifest_entry_count===finalManifest.length, 'Receipt count mismatch');
  console.log(JSON.stringify({
    mode:'READ_ONLY_VERIFY',at:now,result:'PASS',
    required_deliverables:required.length,manifest_files:finalManifest.length,
    frozen_manifest_files:frozen.length,embedded_dependency_bodies:bodyChecks.length,
    fixed_source_bytes_checked:sourceChecks.length,
    native_verdict:response.verdict,round_verdict:json(out+'/STATE_DELTA.json').terminal_verdict,
    role_cap_status:roleAudit.status,backend_attestation:'UNKNOWN',
    verification_means:'Byte bindings and artifact completeness only; no new mathematical review'
  },null,2));
  process.exit(0);
}

save(out+'/SOURCE_BYTE_AUDIT.json',{
  activation,at:now,scope:'Exact original bytes; NOT proof-reading evidence',
  fixed_source_map_sha256:digest('data/c152.refs/FIXED_SOURCE_MAP.json'),
  all_80_raw_lengths_sha256_git_blobs_match:true,
  records:sourceChecks
});
const full = new Set([
  5,7,8,9,10,11,21,22,23,24,25,26,27,28,29,35,38,39,
  54,55,57,58,59,62,63,64,65,66,67,68,69,70,80
]);
const readRecords=sourceMap.map(s=>{
  const n=Number(s.id.slice(4));
  return {
    id:s.id,path:s.local,label:s.label,sha256:s.sha256,
    restoration:'EXACT_BYTES_VERIFIED_AT_CLOSEOUT',
    author_read_scope:full.has(n)?'FULL_TEXT':n===31?'SELECTED_DECODED_PROOF_EXCERPTS':'RESTORED_NOT_READ',
    use: n===5?'Frozen charter scope':
      (n>=7&&n<=11)||n===80?'Historical interface and deduplication':
      n===31?'Original support coordinates and C0 definition only; no deep ancestors':
      full.has(n)?'C151 exact scope/diagnostics or metadata; not a premise proving C152':
      'Not consumed as a proof dependency',
    ...(n===31?{
      excerpt_scope:[
        'Decoded proof lines1099-1111: r, A=(r,alpha,beta), support normal',
        'Decoded proof lines1163-1167: C(t)=alpha*t2^3+beta*t3^3',
        'Decoded proof lines3479-3513: terminal direction/path definition'
      ],
      excluded:'Large inline C150/C151 ancestor bodies not read or consumed; truncated search output is not a full read'
    }: {})
  };
});
const fixedReads = [
  'TASK.md','MATHEMATICAL_PROGRAM.md','HOSTILE_REVIEW.md','EXECUTION_CONTRACT.md',
  'ASSESSMENT_AND_DECISION.md','SOURCES.md','READ_SCOPE.md','COORDINATOR_HANDOFF.md'
].map(name=>({path:'data/c152.refs/fixed_input/'+name,scope:'FULL_TEXT'}));
const additionalReads = [
  'data/c152.md',
  'data/c152.refs/C143_PROOF_002.md',
  'data/c152.refs/C143_DEPENDENCIES_002.md',
  'data/c152.refs/C143_PROOF_007.md',
  ...fs.readdirSync(inside('data/c152.refs')).filter(n=>/^COORDINATOR_00[1-8]_/.test(n)||/^COORDINATOR_010_/.test(n)).map(n=>'data/c152.refs/'+n)
].map(p=>({path:p,scope:'FULL_TEXT',sha256:digest(p)}));
save(out+'/READ_SCOPE.json',{
  activation,at:now,
  policy:'Restoration, raw-byte verification, full reading and excerpts are separate. No restored=read inference.',
  fixed_task_files:fixedReads,
  fixed_source_map:{path:'data/c152.refs/FIXED_SOURCE_MAP.json',scope:'ALL_80_METADATA_ENTRIES; source bodies independently classified below'},
  original_sources:readRecords,
  additional_local_reads:additionalReads,
  current_repository_contract:{scope:'Full AGENTS instructions supplied in user context; no archived SRC_001 full-body read claimed'},
  author_derivations:{scope:'All authored mathematical files consumed in full; later edits do not change frozen review scope'},
  frozen_review:{
    statement:'FULL_TEXT',
    proof:'FULL_TEXT_COMPOSED_AND_CONSUMED',
    request_and_wire:'Constructed/parsed field equality and raw-byte checks; no private transcript read',
    dependency_bodies:bodyChecks.map(x=>({path:x.path,scope:'FULL_TEXT',embedded_in_consumed_proof:true})),
    return_and_acceptance:'FULL_TEXT: ACCEPTANCE, NATIVE_VERIFICATION, ACTUAL_RESPONSE, NATIVE_RETURN_BINDING, OWNED_PROCESS_FINISHED, ROLE_CAP_DEVIATION',
    supplemental_role_metadata:'Present and indexed; not a mathematical dependency; no private instruction/transcript export'
  },
  skills:[
    'obtain-immediate-conclusions','search-math-results','construct-counterexamples',
    'propose-subgoal-decomposition-plans','direct-proving','identify-key-failures'
  ].map(s=>({path:'.agents/skills/'+s+'/SKILL.md',scope:'FULL_TEXT'})),
  external_sources:[
    {source:'https://arxiv.org/html/2505.11850v1',scope:'Problem normalization, Theorem3.1, attribution/proof discussion; not full paper',used_as_accepted_premise:false,note:'Phase convention issue and unchecked original approximate-to-exact theorem'},
    {source:'https://doi.org/10.1002/cpa.3160290303',scope:'Metadata/abstract; full original proof not obtained',used_as_accepted_premise:false},
    {source:'https://arxiv.org/abs/2110.05393',scope:'Abstract only; optional download unsuccessful',used_as_accepted_premise:false},
    {source:'Stefanov notes and filtered-kernel source named by coordinator008',scope:'Coordinator report only; author has not read those source proofs',used_as_accepted_premise:false},
    {source:'Liu/Rigat sources named in native review report',scope:'Report/reference awareness only; no author source-proof read claimed',used_as_accepted_premise:false}
  ],
  native_memory_and_search:{
    memory:'Native memory not called against externally rooted server; authorized local append-only fallback',
    theorem_search:'Actual user rejected MCP tool call preserved in memory/c152/events/0002_retrieval_and_scope.md; no bypass',
    tool_search:'unsupported call: tool_searchtool_search_tool; not evidence of mathematical failure'
  },
  explicitly_not_consumed:[
    'SRC_017 and SRC_018 C150 deep inline proof ancestors',
    'Unpaid old complex full-field continuation',
    'Any unread source body merely because its bytes or label were restored',
    'Any private model instructions or transcripts'
  ]
});
save(out+'/STATE_DELTA.json',{
  activation,problem_id:'c152',at:now,
  terminal_verdict:'CHECKPOINT',RH_MODE:'RETHLAS_ONLY',history_visibility:'V2_FULL_HISTORY',
  original_target:'P152 for fixed quartic K, original symbolic kappa/delta, actual outer-obstacle g_K, complete E',
  main_status:'UNRESOLVED_OUTSIDE_EXPLICIT_EXCLUSIONS',
  accepted_native_run:acceptance.native_run_id,accepted_claims:[1,2,3,4,5],
  acceptance_scope:'Exactly immutable review_001 STATEMENT.md clauses1-5 and its consumed proof',
  acceptance_sha256:digest(review+'/ACCEPTANCE.json'),
  original_parameter_subfamilies_excluded:[
    'All rho and delta if kappa^2<=19*pi^2/(4*r_*^2)',
    'All rho for body-diagonal delta if kappa^2<=24*pi^2/(4*r_*^2)',
    'All positive kappa and delta if 0<rho<=sqrt(2)/(5*r_*)',
    'All nonresonant rho and all resonant events failing a doubled isotypic condition'
  ],
  physical_information:'Actual strict annihilator/distance on small-rho subfamily; finite joint collision pairs in every compact positive frequency band for fixed delta',
  survivor_definition:'S and complete rho_*=min S, I_*, E_* in final RESONANCE_LEDGER.md section; existence not asserted',
  single_first_unpaid_proposition:'Im integral_partialK conjugate(U_rho_*K)g_K<0, equivalently nonzero full physical residual; exact zero requires full matching/gluing',
  postfreeze_status:'AUTHOR_RESEARCH_ONLY: signed crossings, actual time reversal/conjugation test, conditional high-frequency branch',
  exact_counterexample:false,certified_surviving_match:false,
  global_CB_witness_branch:false,
  general_T_QN:'UNRESOLVED',general_CB:'UNRESOLVED',
  Xi:{interval:'[b,b+s_tr]',condition:'C0!=0',changed:false,current_family_C0:0,new_middle:false},
  formalization:{Horizon_used:false,Lean_build:false,axiom_audit:false,verified_full_blueprint:false},
  clock:{
    T0:'2026-10-20T14:26:47.139Z',
    freeze_priority:'2026-10-20T22:26:47.139Z',
    closeout_priority:'2026-10-20T23:56:47.139Z',
    hard_stop:'2026-10-21T00:26:47.139Z',
    closeout_recorded_at:now,
    elapsed_seconds_at_record:(Date.parse(now)-Date.parse('2026-10-20T14:26:47.139Z'))/1000,
    reason:'User-directed early closeout after completed substantive alternative assessment; no new executable physical input',
    reset:false
  },
  execution:{
    requested_model:'gpt-6-astra',requested_reasoning:'ultra',requested_tier:'priority',
    provider_backend_attestation:'UNKNOWN',
    role_cap:3,observed_role_peak_at_least:roleAudit.observed_active_role_peak_at_least,
    compliance:'ROLE_CAP_EXCEEDED_BY_NATIVE_INTERNAL_DELEGATION',
    role_audit:review+'/EXECUTION_ROLE_AUDIT/ROLE_CAP_DEVIATION.json',
    author_spawned_helpers:0,author_fresh_verification_requests_after_review001:0,
    further_verification:'PROHIBITED_THIS_ACTIVATION',
    latest_native_child_completion_utc:roleAudit.latest_child_completion_utc,
    native_parent_completion_utc:roleAudit.parent_completion_utc,
    author_status:'MATHEMATICAL_WORK_FINISHED; LOCAL_CLOSEOUT_READY',
    author_turn_exit:'Not observable from inside the running author turn',
    coordinator_status:'EXTERNAL_COORDINATOR_OWNED; not asserted terminated',
    author_process_management:false,author_GitHub_writes:false,
    configuration_or_account_changes:false,Goal_mutation:false,
    old_Goal_last_live_read:'NOT_QUERIED_THIS_ACTIVATION_BY_AUTHOR; UNKNOWN',
    private_instruction_or_transcript_export:false,
    canonical_control_edits:false,Pharos_or_CB2D_work:false
  },
  memory:{mode:'AUTHORIZED_APPEND_ONLY_LOCAL_FALLBACK',root:'memory/c152',reason:'Existing native server not workspace-safe; refusal/evidence preserved'},
  publication:{
    author_local_artifacts_complete:true,
    remote_publication_owner:'coordinator',
    author_remote_writes:'NONE; prohibited by current user scope',
    final_remote_byte_readback:'NOT_ATTESTED_BY_AUTHOR',
    receipt:'Separate local CLOSEOUT_RECEIPT.json binds manifest without self-hash cycle'
  },
  next_recommendation:'Reopen only with a new actual-geometry/operator input deciding the complete physical pairing or exact matching',
  auto_C153:false
});
atomic(out+'/blueprint.md',
  '# C152 working blueprint — full target unresolved\n\n' +
  'Terminal verdict: CHECKPOINT. No blueprint_verified.md is produced.\n' +
  'Only the immutable review001 restricted claims1--5 have native acceptance.\n' +
  'This working compilation is not a new reviewed packet. See RESULT.md for\n' +
  'the post-freeze failures, exact surviving block and execution deviation.\n\n' +
  '# Restricted theorem statement\n\n' + text(review+'/STATEMENT.md') +
  '\n# Complete restricted proof and dependency bodies\n\n' + text(review+'/PROOF.md') +
  '\n# Main target — original complete input, unresolved\n\n## statement\n\n' +
  text('data/c152.md') +
  '\n## proof\n\nUNRESOLVED. The single first unpaid proposition is the strict actual\n' +
  'annihilator pairing at rho_*=min S(kappa,delta), if S is nonempty, as\n' +
  'defined with the entire eigenspace in RESONANCE_LEDGER.md. The accepted\n' +
  'restricted results do not decide it. No proof of the complete target\n' +
  'and no exact physical counterexample is asserted.\n');

const checks = {
  activation,at:now,scope:'Local artifact integrity; not mathematical re-review',
  frozen_manifest_matches:frozen,
  original_source_count:sourceChecks.length,all_original_source_bytes_match:true,
  embedded_dependency_bodies:bodyChecks,
  exact_request_fields:['statement','proof'],
  request_fields_equal_frozen_text:true,wire_request_byte_identical:true,
  author_request_bytes:bytes(review+'/REQUEST.json').length,
  response_copies_semantically_equal:true,
  response_copy_bytes_identical:digest(review+'/NATIVE_VERIFICATION.json')===digest(review+'/ACTUAL_RESPONSE.json'),
  acceptance_bindings_match:true,native_verdict:response.verdict,
  operational_role_cap_status:roleAudit.status,
  numerical_math_computation:'NONE; symbolic derivations only',
  execution_environment:{node:process.version,platform:process.platform,arch:process.arch},
  required_deliverables:required,
  full_target_proved:false,verified_blueprint_present:fs.existsSync(inside(out+'/blueprint_verified.md'))
};
check(!checks.verified_blueprint_present, 'Unexpected verified full-target blueprint');
save(out+'/FINAL_VALIDATION.json',checks);
atomic(out+'/VALIDATION_LOG.txt',
  'Local generation audit at '+now+'\n' +
  'Node '+process.version+' '+process.platform+' '+process.arch+'\n' +
  'Fixed original source byte/length/Git-blob checks: '+sourceChecks.length+' PASS\n' +
  'Immutable frozen manifest entries: '+frozen.length+' PASS\n' +
  'Complete dependency bodies in consumed proof field: '+bodyChecks.length+' PASS\n' +
  'Author request and wire bytes: IDENTICAL\n' +
  'Actual return copies: equal JSON semantics, distinct bytes preserved\n' +
  'Accepted scope: frozen clauses1-5 only\n' +
  'Operational result: role cap exceeded by native internal delegation; disclosed\n' +
  'No mathematical floating computation or numerical residual scan performed\n' +
  'Earlier Python entry point exited1 without output; Node freeze succeeded; both source scripts retained\n' +
  'This log certifies byte checks, not the unresolved physical pairing\n');
for(const file of required.filter(f=>f!=='CHECKSUMS.sha256'))
  check(fs.existsSync(inside(out+'/'+file)), 'Missing required output '+file);
const excluded=new Set([out+'/CHECKSUMS.sha256',out+'/CLOSEOUT_RECEIPT.json']);
const files=[...walk(out),...walk('memory/c152'),...walk('data/c152.refs'),'data/c152.md',
  ...['obtain-immediate-conclusions','search-math-results','construct-counterexamples',
  'propose-subgoal-decomposition-plans','direct-proving','identify-key-failures']
  .map(s=>'.agents/skills/'+s+'/SKILL.md')
].filter(p=>!excluded.has(p)&&!p.endsWith('.tmp')).sort();
check(new Set(files).size===files.length,'Duplicate manifest path');
atomic(out+'/CHECKSUMS.sha256',files.map(p=>digest(p)+'  '+p).join('\n')+'\n');
const finalManifest=manifestCheck(out+'/CHECKSUMS.sha256','');
save(out+'/CLOSEOUT_RECEIPT.json',{
  activation,at:new Date().toISOString(),terminal_verdict:'CHECKPOINT',
  receipt_kind:'LOCAL_ONLY; separate from manifest to avoid self-hash cycle',
  manifest_path:out+'/CHECKSUMS.sha256',manifest_sha256:digest(out+'/CHECKSUMS.sha256'),
  manifest_entry_count:finalManifest.length,
  required_deliverables_present:required.length,
  source_byte_audit_sha256:digest(out+'/SOURCE_BYTE_AUDIT.json'),
  frozen_review_manifest_sha256:digest(review+'/CHECKSUMS.sha256'),
  immutable_review_bytes_verified:true,
  native_acceptance_scope:'Exactly frozen claims1-5; post-freeze work not accepted',
  execution_compliance:'ROLE_CAP_EXCEEDED; all native verifier completions recorded by coordinator',
  mathematical_work_finished:true,
  private_transcript_export:false,
  final_remote_publication_and_readback:'Coordinator-owned; not attested by author'
});
console.log(JSON.stringify({
  mode:'BUILD_LOCAL_CLOSEOUT',at:now,result:'PASS',
  source_files:sourceChecks.length,frozen_files:frozen.length,
  embedded_bodies:bodyChecks.length,manifest_files:finalManifest.length,
  required_deliverables:required.length,
  manifest_sha256:digest(out+'/CHECKSUMS.sha256'),
  terminal_verdict:'CHECKPOINT',
  remaining:'Strict actual physical pairing at the complete first surviving block'
},null,2));

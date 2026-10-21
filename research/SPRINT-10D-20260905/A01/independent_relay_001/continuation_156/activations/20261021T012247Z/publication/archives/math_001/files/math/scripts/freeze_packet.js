// Assemble local author artifacts; never edits an existing output or source.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=process.cwd();
function inside(relative){
  const p=path.resolve(root,relative),r=path.relative(root,p);
  if(r==='..'||r.startsWith('..'+path.sep)||path.isAbsolute(r))throw Error('outside workspace');
  return p;
}
const read=r=>fs.readFileSync(inside(r));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function writeNew(r,b){fs.writeFileSync(inside(r),b,{flag:'wx'});}
const base='results/c156/';
const assembly={created_utc:new Date().toISOString(),status:'AUTHOR_DERIVATION',
  independent_verification:'NOT_RUN_IN_AUTHOR_ONLY_TURN',
  coordinator_next:'distinct native verification after author completion; private two-stage publication',
  embedded_bodies:[],source_files:[]};
function assemble(output,header,paths){
  const chunks=[Buffer.from(header,'utf8')];let offset=chunks[0].length;
  paths.forEach((r,i)=>{
    const b=read(r),prefix=Buffer.from('\n\n# Frozen component '+(i+1)+': '+r+'\n\n','utf8');
    chunks.push(prefix);offset+=prefix.length;
    assembly.embedded_bodies.push({container:output,path:r,offset,bytes:b.length,sha256:sha(b)});
    chunks.push(b);offset+=b.length;
    assembly.source_files.push({path:r,bytes:b.length,sha256:sha(b)});
  });
  const out=Buffer.concat(chunks);writeNew(output,out);return out;
}
const carrying=assemble(base+'CARRYING_PROOFS.md',
  '# C156 complete fixed carrying bodies\n\nThese are verbatim supplied source bodies. Historical labels describe their own versions only; no C156 acceptance is inherited. Embedded offsets and hashes are in FROZEN_ASSEMBLY.json.\n',
  ['data/c156.refs/c155_statement.md','data/c156.refs/c155_dependencies.md',
   'data/c156.refs/c155_proof.md','data/c156.refs/c152_proof.md']);
const proofParts=['STATEMENT.md','PHYSICAL_EQUIVALENCE.md','BLOCK_AND_FORCING.md',
  'DEFECT_CONSTRUCTION.md','CALIBRATION.md','FOLLOWTHROUGH_RADIATION_DUAL.md',
  'DEPENDENCIES.md','SCOPE.md','FIRST_UNPROVED.md','NONZERO_CERTIFICATE_FOLLOWTHROUGH.md',
  'CARRYING_PROOFS.md'].map(n=>base+n);
const proof=assemble(base+'PROOF.md',
  '# C156 frozen scoped author proof packet\n\nThe main target remains unresolved. This packet freezes preparation, explicit failed paths and the radiation-annihilator limitation; it claims no new physical exclusion. No independent verifier has run in this author-only turn. The coordinator will arrange distinct native verification after author completion.\n\nThe component bodies below are byte-preserved. Each has its own numbered statements, proof, scope and failure boundary. The final component includes the complete fixed carrying proofs.\n',
  proofParts);
const original=read('data/c156.md');
const lastHeader=Buffer.from('\n\n# Original C156 target — unresolved\n\n## statement\n\n','utf8');
const suffix=Buffer.from('\n\n## proof\n\nA full proof of the original target has not been assembled. The scoped author mechanism result above supplies no original nonzero certificate. The first open arrow is the strict finite actual Hankel residual at the same complete-block candidate, or low-block incompatibility, on a claimed surviving physical range. See FIRST_UNPROVED.md. No independent acceptance is asserted.\n','utf8');
const blueprint=Buffer.concat([proof,lastHeader,original,suffix]);
writeNew(base+'blueprint.md',blueprint);
assembly.embedded_bodies.push({container:base+'blueprint.md',path:'data/c156.md',
  offset:proof.length+lastHeader.length,bytes:original.length,sha256:sha(original)});
assembly.original_statement_byte_equal=blueprint.subarray(proof.length+lastHeader.length,
  proof.length+lastHeader.length+original.length).equals(original);
assembly.outputs=['CARRYING_PROOFS.md','PROOF.md','blueprint.md'].map(n=>{
  const b=read(base+n);return {path:base+n,bytes:b.length,sha256:sha(b)};
});
writeNew(base+'FROZEN_ASSEMBLY.json',JSON.stringify(assembly,null,2)+'\n');
const delta={
  problem_id:'c156',terminal_verdict:'CHECKPOINT',role:'sole_author',
  RH_MODE:'RETHLAS_ONLY',HISTORY_VISIBILITY:'V2_FULL_HISTORY',
  T0:'2026-10-21T01:22:47.952981+00:00',HARD_END:'2026-10-21T11:22:47.952981+00:00',
  frozen_at_utc:new Date().toISOString(),
  fixed_task_commit:'ec2f68bec5f6a77d96a4e3149f8b3e8c0b0476bd',
  main_target:'A156: original coefficient-one plane is not in H(complete E) on the remaining original region',
  main_target_resolved:false,new_physical_exclusions:[],nonzero_certificate:'NONE',
  selected_mechanism:'DIRECT_FINITE_HANKEL',complex_J_entry:'NOT_PAID_NOT_SELECTED',
  new_scoped_author_results:[
    'Physical radiation matrix: ker C=ker C*=ker A and b(d) in Ran C for every d; specified left-null elimination cannot separate forcing.',
    'Candidate-specific delta_C=Cz0-b retained and not evaluated.',
    'Only for rho Rmax<r_*: exact full-Hankel representation of delta_C via outer layer and complete finite-tail bound.',
    'Same-candidate spherical calibration includes singular j0(ka)=0 and a nonsingular example; no quartic inference.'
  ],
  preparation_not_new:['physical equivalence','finite full column rank','Gram candidate',
    'paired-layer identity','real K continuation','C152 doubled physical orbit','standard calibration identities'],
  failures_preserved:['Rellich does not annihilate plane','wall-polynomial subtraction redundancy with full volume',
    'radiation annihilator range failure','unjustified whole-inner-wall centered series rejected'],
  first_open_arrow:'Original complete-block and plane data imply low-block incompatibility or a strict finite appended Hankel forcing residual at the same z0 on a claimed surviving original range.',
  exact_unpaid_followthrough_quantity:'delta_C=Cz0-b(d); restricted-domain formula is sum_(n>N) ((2n-1)!!/k^n) J_n^T(B_n z0-c_n)',
  original_quartic_delta_value:'UNKNOWN',
  independent_verification:{
    status:'NOT_RUN_IN_AUTHOR_ONLY_TURN',
    required:true,owner:'root coordinator',
    next:'coordinator will arrange distinct native verification after author completion',
    author_verifier_launched:false,verified_blueprint_created:false
  },
  publication:{status:'NOT_RUN_BY_AUTHOR',owner:'root coordinator',method:'private two-stage publication'},
  formalization:'NONE',subagents_launched:0,model_helpers_launched:0,
  exact_checks:{engine:'existing Node / BigInt rational arithmetic',exit_code:0,
    source:'scripts/exact_checks.js',raw_output:'logs/exact_checks.log',
    scope:'finite polynomial and calibration algebra only',python_source_executed:false},
  native_memory:{initialized:true,path:path.join(root,'memory','c156'),
    proof_and_failure_bodies_saved:true,approval_denials_observed:0},
  protected_objects_modified:false,canonical_state_edited:false,goal_edited:false,
  author_turn_state:'FROZEN_READY_TO_END',do_not_promote_to_global_result:true
};
writeNew(base+'STATE_DELTA.json',JSON.stringify(delta,null,2)+'\n');
const readLedger={
  status:'semantic read record; distinct from byte-only audit',
  complete_semantic_reads:[
    'data/c156.md',
    ...['TASK','MATHEMATICAL_PROGRAM','HOSTILE_REVIEW','EXECUTION_CONTRACT','READ_SCOPE',
      'ASSESSMENT_AND_DECISION','SOURCES','COORDINATOR_HANDOFF'].map(n=>'data/c156.refs/fixed_input/'+n+'.md'),
    ...['retained_agents.md','retained_charter.md','c155_proof.md','c155_statement.md',
      'c155_dependencies.md','c155_wrong.json','c155_repair.md','c155_proof_diff.patch',
      'c155_native.json','c155_native_report.md','c155_acceptance.json',
      'c155_followthrough.md','c155_resonance_notes.md','c152_proof.md'].map(n=>'data/c156.refs/'+n)
  ],
  qualifications:[
    'The repaired C155 proof was read completely, including a separately reread truncated display.',
    'The complete C152 proof was read for every spectral/orbit screen used.',
    'C155 original wrong verdict and repair/diff were read; the old rejected proof is preserved among fixed sources, not a carrying proof.',
    'C153 complete proof was not reread and C153 is not used as a carrying dependency.',
    'All 53 fixed objects passed byte-length/SHA-256 comparison; this is not a claim that every object received full mathematical reading.',
    'Old followthrough/resonance-note conjugation error and limited acceptance scope retained.'
  ]
};
writeNew(base+'SOURCE_READ_LEDGER.json',JSON.stringify(readLedger,null,2)+'\n');
process.stdout.write(JSON.stringify({outputs:assembly.outputs,
  original_statement_byte_equal:assembly.original_statement_byte_equal,
  terminal_verdict:delta.terminal_verdict},null,2)+'\n');

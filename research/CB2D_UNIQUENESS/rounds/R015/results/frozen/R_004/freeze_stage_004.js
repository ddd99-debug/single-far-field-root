'use strict';
// Bookkeeping only. This performs no mathematical replay, service call or mutation
// outside new *_004 files in this results directory. Existing files are immutable.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const root = process.cwd();
const out = path.join(root, 'results', 'R015_R');
const at = new Date().toISOString();
const hardEnd = '2026-10-21T01:14:23Z';
function inside(p, base=root) {
  const abs = path.resolve(base, p);
  const rel = path.relative(base, abs);
  if (rel.startsWith('..') || path.isAbsolute(rel)) throw new Error('Outside workspace: '+p);
  return abs;
}
function digest(p, base=root) {
  const b=fs.readFileSync(inside(p,base));
  return {path:p.replaceAll('\\','/'),bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};
}
function json(p,base=root) {return JSON.parse(fs.readFileSync(inside(p,base),'utf8').replace(/^\uFEFF/,''));}
function write(name,value) {
  if (!/_004\.json$/.test(name)) throw new Error('Invalid new artifact name');
  fs.writeFileSync(inside(name,out),JSON.stringify(value,null,2)+'\n',{encoding:'utf8',flag:'wx'});
}
const oldExpected={
 'CHECKSUMS_001.json':'598ab1ab8bc99a3895b33ccc3cd242694ca682481b085ab474a4da478488cae8',
 'CHECKSUMS_002.json':'4614dcde80274bcee0e51e5f71d7ff162e0a5e58c2a080add9a18d4632bd87d6',
 'CHECKSUMS_003.json':'9a596391f968193be440592c096a451a7a6d2af00448e2cf89764b817739c0d0'
};
const preserved=[];
for (const [name,expected] of Object.entries(oldExpected)) {
 const m=digest(name,out);
 if(m.sha256!==expected) throw new Error('Prior manifest changed: '+name);
 const files=json(name,out).files.map(e=>{
  const a=digest(e.path,out);
  if(a.sha256!==e.sha256 || a.bytes!==e.bytes) throw new Error('Prior artifact changed: '+e.path);
  return {...a,unchanged:true};
 });
 preserved.push({manifest:m,expected_sha256:expected,unchanged:true,files});
}
const firstExpected='6096bac0ad192e6c683af2d10a792e46f1053585ae19f28b15580ae416bd9c0a';
const first=digest('FIRST_REPORT_004.md',out);
if(first.sha256!==firstExpected) throw new Error('First report changed');

const pdir='input/inbox/P_002/';
const packetFiles=[
 ['PERSONAL_DERIVATION_002.md','Complete new proof; all sections reconstructed analytically.'],
 ['DEPENDENCY_GRAPH_002.json','Exact dependency and author-status record.'],
 ['READ_LEDGER_002.json','P reading claims and expected hashes; not substitute proof contents.'],
 ['SCOPE_CLARIFICATION_001.md','Geometry/branch scope; complete read.'],
 ['RESULT_002.md','Full reread after a combined output was truncated.'],
 ['STATE_DELTA_002.md','Full reread after a combined output was truncated.'],
 ['FIRST_FREEZE_002.json','Author first-freeze record.'],
 ['FROZEN_MANIFEST.json','Complete metadata read, not an assertion that every listed source was read.'],
 ['ALGEBRA_REPLAY_002.mjs','Full source audit; finite polynomial predicates only.'],
 ['ALGEBRA_OUTPUT_002.json','Full author output read; 24 predicates passed in supplied author evidence.']
];
const pmanifest=json(pdir+'FROZEN_MANIFEST.json');
const packetChecks=[];
for(const [name] of packetFiles) {
 if(name==='FROZEN_MANIFEST.json') continue;
 const expected=pmanifest.files.find(f=>f.path===name);
 if(!expected) throw new Error('No frozen entry: '+name);
 const a=digest(pdir+name);
 if(a.sha256!==expected.sha256 || a.bytes!==expected.bytes) throw new Error('Frozen P input changed: '+name);
 packetChecks.push({...a,matches_frozen_manifest:true});
}
const sourceOriginal=fs.readFileSync(inside(pdir+'ALGEBRA_REPLAY_002.mjs'),'utf8');
const sourceCopy=fs.readFileSync(inside('P002_ALGEBRA_REPLAY_004.mjs',out),'utf8');
const pathOnly=sourceCopy===sourceOriginal.replaceAll('ALGEBRA_OUTPUT_002.json','P002_ALGEBRA_OUTPUT_004.json');
if(!pathOnly) throw new Error('Unexpected changes to replay copy');
if(fs.existsSync(inside('P002_ALGEBRA_OUTPUT_004.json',out))) throw new Error('Unexpected replay output: failure record requires review');

const fullReads=packetFiles.map(([f,scope],i)=>({id:'P'+String(i+1).padStart(2,'0'),...digest(pdir+f),read_scope:'complete',phase:'before FIRST_REPORT_004 freeze',carrying_scope:scope,authority:f.includes('ALGEBRA_OUTPUT')?'author execution evidence only':'frozen author input; not accepted by metadata alone'}));
const refs='data/cb2d/CB2D-R001-20261016.refs/';
for(const [f,scope] of [
 ['R001_GEOMETRY.md','Complete exposed-geometry text read; its boundary-order and active-cell dependencies remain absent.'],
 ['R001_FULL_SOURCE.md','Complete text read; only source/optical identity carries this review. Its separate radiation-Gram result is not imported.'],
 ['R001_ERRATA.md','Chronological scope corrections; not replacement for absent proof contents.']
]) fullReads.push({...digest(refs+f),read_scope:'complete',phase:'before FIRST_REPORT_004 freeze',carrying_scope:scope});
for(const [f,scope] of [
 ['input/RUN_CLOCK.json','Same six-hour window; no clock reset.'],
 ['input/SOURCE_MAP.json','Allowed restoration paths and source identities; not proof acceptance.'],
 ['.agents/skills/construct-counterexamples/SKILL.md','Local method only. User prohibitions supersede memory/services/nested-role instructions.']
]) fullReads.push({...digest(f),read_scope:'complete stage read',carrying_scope:scope});
const ownShared={...digest('results/R015_R/TARGETED_CHALLENGE_001.md'),read_scope:'lines 207--544; complete sections 5--8 reread in this stage',carrying_scope:'Optional P section 10 only: R-authored spectral/Cauchy predecessor remains author-only; no fresh independent acceptance.'};
const lateInputs=[
 {path:refs+'R001_BOUNDARY_ORDER.md',expected_bytes_from_P_ledger:6134,expected_sha256_from_P_ledger:'d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e'},
 {path:refs+'R001_ACTIVE_CELLS.md',expected_bytes_from_P_ledger:9601,expected_sha256_from_P_ledger:'a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990'}
];
const lateChecks=lateInputs.map(m=>{
 const actual=digest(m.path);
 if(actual.sha256!==m.expected_sha256_from_P_ledger || actual.bytes!==m.expected_bytes_from_P_ledger) throw new Error('Late input does not match exact P dependency: '+m.path);
 return {...actual,read_scope:'Complete after FIRST_REPORT_004; available and fully read by 2026-10-20T20:43:12Z',previous_status:'Absent at first-report read boundary',matches_P_ledger:true,carrying_scope:'Self-contained proof reconstructed in LATE_INPUT_RECONSTRUCTION_004.md; targeted coverage only, not a general exclusion.'};
});

write('FIRST_FREEZE_RECEIPT_004.json',{
 stage:'R_004',verdict:'CHECKPOINT',first_report:first,observed_first_freeze_at_utc:'2026-10-20T20:28:52.6718025Z',
 verification_at_utc:at,unchanged:true,before_later_feedback:true,later_P_proof_feedback_used:false,
 later_historical_dependency_inputs_used:true,late_input_record:'LATE_INPUT_RECONSTRUCTION_004.md',
 reviewer_addition_written_after_first_report:true,independence:'Participating nonauthor P_002 review; shared R_001 author dependency disclosed.',
 activation:'CB2D-R015-20261020T191423Z-96ce6c64',hard_end_utc:hardEnd,round_stopped:false
});
write('PRESERVATION_CHECK_004.json',{
 stage:'R_004',at_utc:at,prior_manifests_and_listed_files:preserved,
 prior_bytes_unchanged:true,first_report_004_unchanged:true,first_report_004:first,
 carrying_P_input_checks:packetChecks,late_dependency_checks:lateChecks,entire_P_package_claimed_verified:false,
 note:'Only the carrying read files are checked against the frozen P manifest. No claim to have read or hash-verified every listed historical file.',
 reviewer_replay_copy_output_basename_only:pathOnly,reviewer_replay_output_exists:false,
 reviewer_replay_status:'FAILED optional launcher; no successful new algebra execution',round_stopped:false
});
write('READ_LEDGER_004.json',{
 stage:'R_004',at_utc:at,verdict:'CHECKPOINT',RH_MODE:'AUDIT_RH',
 role:'Same participating nonauthor challenger R; not coordinator, not fresh terminal reviewer.',
 allowed_history:'Own prior R stages and explicitly supplied in-workspace original/P_002 inputs; no C_003 or concurrent-main proof used.',
 activation:'CB2D-R015-20261020T191423Z-96ce6c64',hard_end_utc:hardEnd,
 read_order_boundary:'Complete frozen P proof and listed scope/dependency inputs plus initially available R001 texts were read before FIRST_REPORT_004. Reviewer countertest was written only after that freeze. The later preservation guard detected two newly supplied historical geometry proofs; both were then read and reconstructed, with a complete geometry-text reread. No later critique of P_002 by main/author was used.',
 full_reads:fullReads,partial_shared_author_reread:ownShared,
 prior_complete_context_reads:[
  {...digest('data/cb2d/CB2D-R001-20261016.md'),read_scope:'Complete in prior stage R_003, retained same-identity context; no claim of new full R_004 reread',authority:'Original fixed physical problem'},
  {paths:['AGENTS.md','input/USER_REQUEST.md','input/TASK.md','input/MATH_AND_ASSESSMENT.md','input/PROJECT_BINDING.json'],read_scope:'Prior same-identity instruction/context reads recorded in earlier ledgers; not newly claimed complete reads in R_004',authority:'Current direct user overrides generic workflow conflicts'}
 ],
 late_supplied_carrying_proofs:lateChecks,
 late_geometry_reread:{...digest(refs+'R001_GEOMETRY.md'),read_scope:'Complete again after FIRST_REPORT_004 while reconstructing late inputs'},
 unresolved_missing_carrying_proof_contents:[],
 discovery_only:[
  {operation:'rg --files over allowed data and P packet','purpose':'Locate staged references; not a mathematical read'},
  {operation:"rg --files -g '*BOUNDARY_ORDER*' -g '*ACTIVE_CELLS*' -g '!results/**'",result:'No matches at original discovery boundary. Later supplied local copies were detected by the preservation guard and fully read; no outside-workspace fetch.'}
 ],
 checksum_only_reads:'Prior checksum manifests and every listed prior artifact were read as bytes for preservation; this is not a fresh mathematical review.',
 computational_evidence:{author:'P supplied source and 24-predicate passing output read completely.',reviewer:'Optional copied-program launcher failed before output. Preserved in P002_ALGEBRA_FAILURE_004.json; no retry/bypass.',independent_support:'General cutoff and phase identities reconstructed analytically in TARGETED_REVIEW_004.md.'},
 excluded:['P historical PERSONAL_DERIVATION_001.md not claimed read merely because manifest lists it','Underlying archival C033 and other source files: supplied self-contained reconstruction is carrying instead','C_003 numerical chain','Concurrent main attack','External-workspace files','Whole-verifier submission'],
 methods_not_used:['nested models/roles','Goal','Git','control mutation','services mutation','permission change','forbidden memory/search retries','external web research','whole-problem verification'],
 reviewer_addition:{path:'REVIEWER_COUNTERTEST_004.md',status:'AUTHOR_ONLY reviewer addition; not independently accepted; not repair'},
 scope_limit:'Restored supplied proofs support coverage of hypothetical distinct original same-data pairs. Neither that necessary geometry classification nor the reconstructed criterion supplies universal defect positivity or an exact pair.',round_stopped:false
});
const nodes=[
 {id:'O',claim:'Original fixed k,d, coefficient-one plane, smooth Jordan materials and complete actual outgoing fields',status:'FROZEN_TARGET'},
 {id:'S',claim:'Two-dimensional source optical identity with Im F(d)=||F||^2/(8 pi)',status:'SUPPORTED_STANDARD_INTERFACE',evidence:'R001_FULL_SOURCE.md source section; TARGETED_REVIEW_004 section 2'},
 {id:'I',claim:'Exact finite cutoff incoming Gram including eta_N Jc and trace-free optical finite part',status:'SUPPORTED_TARGETED_RECONSTRUCTION',evidence:'TARGETED_REVIEW_004 section 2'},
 {id:'GIVEN_GEOM',claim:'Arbitrary strict nesting, or exact complete nonnested filled comparison geometry stated in P',status:'EXPLICIT_HYPOTHESES',evidence:'TARGETED_REVIEW_004 section 1'},
 {id:'BO',claim:'Finite boundary vanishing order via self-contained weighted harmonic proof and planar Helmholtz lift',status:'SUPPORTED_TARGETED_CARRYING_RECONSTRUCTION',evidence:'LATE_INPUT_RECONSTRUCTION_004.md; R001_BOUNDARY_ORDER.md'},
 {id:'COVERAGE',claim:'Every hypothetical distinct original same-data pair reduces to strict nesting or stated complete nonnested geometry',status:'SUPPORTED_TARGETED_CARRYING_RECONSTRUCTION_AFTER_LATE_INPUT',evidence:'LATE_INPUT_RECONSTRUCTION_004.md; R001_GEOMETRY.md; R001_ACTIVE_CELLS.md'},
 {id:'TRACE',claim:'All full-kernel conormals are L2 at stated convex fluid corners; no vertex point source',status:'SUPPORTED_TARGETED_RECONSTRUCTION',evidence:'TARGETED_REVIEW_004 section 3'},
 {id:'T',claim:'Opposite-color source assembly and injectivity on complete actual comparison components',status:'SUPPORTED_AT_EXPLICIT_GEOMETRY',evidence:'TARGETED_REVIEW_004 section 3'},
 {id:'H',claim:'Interior layer H injective despite possible exterior-nonradiating full-kernel modes',status:'SUPPORTED_AT_EXPLICIT_GEOMETRY',evidence:'TARGETED_REVIEW_004 section 4'},
 {id:'PHYS',claim:'Hw=p on protected core disk iff original actual far fields agree, with all walls and separate hidden-fluid fields',status:'SUPPORTED_AT_EXPLICIT_GEOMETRY',evidence:'TARGETED_REVIEW_004 section 4'},
 {id:'REAL',claim:'Complete two-real-phase block and exact delta=area-b*G^-1 b >=0',status:'SUPPORTED_AT_EXPLICIT_GEOMETRY',evidence:'TARGETED_REVIEW_004 section 5'},
 {id:'WITNESS',claim:'All-column finite-row defects increase to delta and yield conditional positive finite witnesses',status:'SUPPORTED_AT_EXPLICIT_GEOMETRY',evidence:'TARGETED_REVIEW_004 section 5'},
 {id:'BODY',claim:'Incoming adjoint volume test has (Delta+k^2)v_N=-1_B r_N and exact source pairing delta_N',status:'SUPPORTED_AT_EXPLICIT_GEOMETRY',evidence:'TARGETED_REVIEW_004 section 6'},
 {id:'TAIL',claim:'Complete Bessel-row tail bounded in the same interior L2 norm',status:'SUPPORTED_AT_EXPLICIT_GEOMETRY',evidence:'TARGETED_REVIEW_004 equation R4.13'},
 {id:'RPRE',claim:'R_001 full spectral/Cauchy predecessor',status:'SHARED_R_AUTHOR_ONLY_NOT_SELF_CERTIFIED',evidence:'TARGETED_CHALLENGE_001 sections 5--8'},
 {id:'SCHUR',claim:'P optional exact deformed layer/Schur connection with full body operator and protected actual core',status:'CONDITIONAL_ON_SHARED_AUTHOR_DEPENDENCY',evidence:'TARGETED_REVIEW_004 section 7'},
 {id:'EXEC',claim:'New reviewer algebra replay',status:'FAILED_NO_NEW_SUCCESS_OUTPUT',evidence:'P002_ALGEBRA_FAILURE_004.json'},
 {id:'COUNTERTEST',claim:'Fixed-geometry shrinking-probe relative defect <=L^2 rho^2/2 and normalized-Gram rank-one limit',status:'REVIEWER_AUTHORED_NOT_INDEPENDENTLY_ACCEPTED',evidence:'REVIEWER_COUNTERTEST_004.md'},
 {id:'POS',claim:'Original physical constraints force delta>0 for every distinct admissible geometry',status:'OPEN'},
 {id:'ZERO',claim:'One admissible distinct geometry has exact physically closed delta=0',status:'OPEN'},
 {id:'GLOBAL',claim:'U/B, certified near-root N, general N2/X2/X0/M',status:'OPEN_UNCHANGED'}
];
const pairs=[['O','S'],['S','I'],['O','BO'],['BO','COVERAGE'],['O','COVERAGE'],['COVERAGE','GIVEN_GEOM'],['GIVEN_GEOM','TRACE'],['GIVEN_GEOM','T'],['TRACE','T'],['T','H'],['TRACE','PHYS'],['T','PHYS'],['H','PHYS'],['O','PHYS'],['H','REAL'],['PHYS','REAL'],['REAL','WITNESS'],['WITNESS','BODY'],['REAL','TAIL'],['RPRE','SCHUR'],['T','SCHUR'],['H','COUNTERTEST'],['REAL','COUNTERTEST'],['REAL','POS'],['PHYS','ZERO'],['POS','GLOBAL'],['ZERO','GLOBAL'],['COVERAGE','GLOBAL']];
write('DEPENDENCY_GRAPH_004.json',{
 stage:'R_004',at_utc:at,verdict:'CHECKPOINT',nodes,
 edges:pairs.map(([from,to])=>({from,to,kind:['POS','ZERO','GLOBAL'].includes(to)?'required_not_completed':'dependency'})),
 no_edge_claimed:['EXEC does not support I: optional reviewer replay failed; analytic derivation supports I','COUNTERTEST is not independent acceptance and does not prove POS or ZERO','COVERAGE required the late proof contents, not merely author metadata','COVERAGE assumes an original hypothetical same-data pair, not an arbitrary cell tuple','I does not imply positive finite part','G>0 does not imply POS','WITNESS/BODY merely identify the pairing with delta_N, not universal positivity'],
 first_mathematical_open_arrow:'Original physical constraints -> positive delta for every distinct admissible geometry, or one exactly physically realized zero.',
 separate_input_gap:'RESOLVED after first report: local copies restored, read completely and reconstructed. Original absence and guard stop preserved.',
 allocation:{decision:'NO_GO_FOR_TAUTOLOGICAL_WITNESS_REPEAT',conditional_go:'Use diagnostic when a new actual-source inequality or concrete complete physical geometry supplies information beyond the projection identity.',do_not_redirect_P_to_D:true},
 whole_branch_accepted:false,fresh_terminal_review:false,reviewer_repair_needed_for_supported_scope:false,round_stopped:false
});
const files=fs.readdirSync(out,{withFileTypes:true}).filter(e=>e.isFile()&&/_004\.[^.]+$/.test(e.name)&&e.name!=='CHECKSUMS_004.json').map(e=>digest(e.name,out)).sort((a,b)=>a.path.localeCompare(b.path));
write('CHECKSUMS_004.json',{
 algorithm:'SHA256',stage:'R_004',at_utc:at,verdict:'CHECKPOINT',self_excluded:true,
 first_report_expected_sha256:firstExpected,prior_bytes_unchanged:true,
 mathematical_evidence:'Analytic reconstruction; optional reviewer replay failed and is preserved honestly.',
 reviewer_addition_independently_accepted:false,round_stopped:false,files
});
for(const e of files) if(e.path.endsWith('.json')) json(e.path,out);
json('CHECKSUMS_004.json',out);
console.log(JSON.stringify({stage:'R_004',new_files_checksummed:files.length,prior_manifests_preserved:preserved.length,prior_listed_file_checks:preserved.reduce((n,p)=>n+p.files.length,0),carrying_P_files_verified:packetChecks.length,first_report_unchanged:true,round_stopped:false,checksum_manifest:digest('CHECKSUMS_004.json',out)},null,2));

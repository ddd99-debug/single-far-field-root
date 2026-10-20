'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=process.cwd(),out=path.join(root,'results/R014_MAIN');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const bytes=p=>fs.readFileSync(path.join(root,p));
const record=(p,scope,use)=>({path:p,bytes:bytes(p).length,sha256:sha(bytes(p)),scope,use});
const full=[
 ['input/inbox/C_004/PERSONAL_RANGE_ATTACK_004.md','Complete §§1–9 including all §7.1 additions; complete low/high and exact-cokernel proof.'],
 ['input/inbox/C_004/range_certificate_004.cjs','Full carrying program; exact finite products, every tail and 20 predicates.'],
 ['input/inbox/C_004/interval_core_004.cjs','Full integer arithmetic, complete source series and normalized recurrence.'],
 ['input/inbox/C_004/range_certificate_004.json','Entire output, every bound, dimension, predicate and exact finite numerator.'],
 ['input/inbox/C_004/RESULT_004.md','Claim and independent-review limit.'],
 ['input/inbox/C_004/RUN_LOG_004.md','Actual author execution history; no replay of its old output path.'],
 ['input/inbox/C_004/READ_LEDGER_004.md','Full previous reading/byte distinctions.'],
 ['input/inbox/C_004/STATE_DELTA_004.json','Current author claim and pending review.'],
 ['input/inbox/P_004/FIRST_REPORT_004.md','Full frozen first scope; before new contribution.'],
 ['input/inbox/P_004/MAIN003_RECONSTRUCTION_004.md','Complete proof; four scoped MAIN003 claims.'],
 ['input/inbox/P_004/NEW_AUTHOR_WORK_004.md','Complete full-function acceleration proof; later author status.'],
 ['input/inbox/P_004/RESULT_004.md','Limits of old check versus new proof.'],
 ['input/inbox/P_004/READ_LEDGER_004.md','Exact prior reading scope; not inherited as main reading.'],
 ['input/inbox/P_004/FIRST_REPORT_FREEZE_004.json','Actual first-report time and hash.'],
 ['input/inbox/P_004/NEW_AUTHOR_BINDING_004.json','Later author time and hash.'],
 ['input/inbox/R_004/SYMBOL_CERTIFICATE_CHALLENGE_004.md','FULL: §§1–5 and 10 from initial display; §§6–9 separately reread after a truncated combined return.'],
 ['input/inbox/R_004/FIRST_REPORT_004.md','Full first freeze with initial outstanding checks.'],
 ['input/inbox/R_004/RESULT_004.md','Final scoped symbol/index result, separate author endpoint contribution.'],
 ['input/inbox/R_004/FREEZE_004.json','Actual completed version binding.'],
 ['input/inbox/R_004/EXACT_ENDPOINT_AUDIT_004.json','Full returned exact arithmetic report; not a new rerun.'],
 ['input/inbox/R_004/READ_LEDGER_004.md','Full scope and computation distinctions.'],
 ['input/inbox/R_005/ACTUAL_RHS_CHALLENGE_005.md','Complete C003 reconstruction, all §§1–13. No C004 acceptance.'],
 ['input/inbox/R_005/FIRST_REPORT_005.md','Complete initial scope, before reproduction.'],
 ['input/inbox/R_005/RESULT_005.md','Final actual-RHS cost scope.'],
 ['input/inbox/R_005/READ_LEDGER_005.md','Full, including original raw-log mistake preserved.'],
 ['input/inbox/R_005/READ_LEDGER_CORRECTION_005.md','Full first correction; its count five is corrected by v2.'],
 ['input/inbox/R_005/READ_LEDGER_CORRECTION_005_v2.md','Full final correction: four original raw logs present and hash-matched.'],
 ['input/RUN_CLOCK.json','Unchanged deadline; fully read twice.'],
 ['input/PROJECT_BINDING.json','Same original problem/main/Goal/activation binding; read only.'],
 ['input/TASK.md','Full current authority, grade definitions and bounded stage policy.'],
 ['.agents/skills/direct-proving/SKILL.md','Full reread; current user overrides prohibited memory/search operations.']
];
const records=full.map(([p,u])=>record(p,'FULL',u));
records.push(record('input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md',
 'PARTIAL_NEW_READ: complete §9, line 634 through file end',
 'Actual forward shape differentiability, exact outgoing DtN, all resonances; earlier whole-file reading is not newly claimed.'));
for(const packet of ['C_004','P_004','R_004','R_005'])
 records.push(record(`input/inbox/${packet}/FROZEN_MANIFEST.json`,'FULL_MACHINE_PARSE_AND_HASH',
 'Every entry verified against actual bytes; no blanket proof-read credit for its files.'));
for(const p of ['input/inbox/C_004/finite_block_004.json','input/inbox/C_004/parametrix_discovery_004.json'])
 records.push(record(p,'STRUCTURED_COMPLETE_RATIONAL_INPUT_PROCESSING',
 'All carrying rational matrix/Laurent coefficients parsed and used in the exact replay. Discovery metadata not accepted as a bound; not manual prose reading of all integers.'));
const reuse=[
 ['AGENTS.md','Current supplied contract and previous complete reading; current direct overrides preserved.'],
 ['data/cb2d/CB2D-R001-20261016.md','Exact original full target previously read; unchanged physical quantifiers.'],
 ['results/R014_MAIN/PERSONAL_DERIVATION_001.md','Original complete trace/source interface; prior full own reading.'],
 ['results/R014_MAIN/PERSONAL_CONFLUENCE_002.md','Exact optical and off-root identities; prior full own reading.'],
 ['results/R014_MAIN/PERSONAL_CONFLUENCE_003.md','Actual full Hessian, Hankel estimates and mean accelerations; prior full own reading, newly reconstructed by supplied P004.'],
 ['results/R014_MAIN/PERSONAL_CONFLUENCE_004.md','Prior complete actual flux/dual analysis; unchanged current source.'],
 ['input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md','Full read in MAIN004; exact bound and all tails reused, R005 independently reconstructs its scope.'],
 ['input/inbox/C_003/interval_certificate_003.cjs','Full read and replay in MAIN004; no new replay against old output.'],
 ['input/inbox/C_003/dual_exact_003.json','All exact vector numerators previously read.'],
 ['input/inbox/C_003/interval_certificate_003.json','Previous exact replay; current C004 uses its actual bounds.'],
 ['data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md','Previous full reading; source/radiation normalization only.']
];
for(const[p,u]of reuse)records.push(record(p,'REUSE_PREVIOUS_READ_VERIFIED_HASH',u));
const ledger={utc:new Date().toISOString(),stage:'MAIN005',records,
 not_claimed:[
 'No full historical reread or imported prior acceptance beyond exact scope.',
 'R004 initial combined display was truncated; the complete omitted sections 6–9 were then reread.',
 'No new external primary-source retrieval. References inside others’ ledgers are not main web reads.',
 'No memory/search operation or direct store access.',
 'No P005 report supplied at initial input check; final presence is separately recorded.',
 'R004 endpoint code was not newly executed by main; its full mathematical description/report was read.',
 'Floating discovery/QR scripts were not carrying input to main arithmetic replay.'
 ]};
fs.writeFileSync(path.join(out,'READ_LEDGER_005.json'),JSON.stringify(ledger,null,2)+'\n',{flag:'wx'});
let md='# MAIN005 read ledger — 2026-10-20\n\nThis stage only. Hash checking, full proof reading, parsed arithmetic and prior reading reuse are separate.\n\n';
md+='| Path | Scope | SHA256 | Use |\n|---|---|---|---|\n';
for(const r of records)md+=`| \`${r.path}\` | ${r.scope} | \`${r.sha256}\` | ${r.use} |\n`;
md+='\n'+ledger.not_claimed.map(x=>'- '+x).join('\n')+'\n';
fs.writeFileSync(path.join(out,'READ_LEDGER_005.md'),md,{flag:'wx'});

const initial=JSON.parse(fs.readFileSync(path.join(out,'INPUT_CHECKS_005.json')));
for(const e of initial.prior_own_files){
 const b=fs.readFileSync(path.join(out,e.path));if(sha(b)!==e.sha256||b.length!==e.bytes)throw Error('old output changed '+e.path);
}
for(const packet of initial.packets)for(const e of packet.files)
 if(sha(bytes(e.path))!==e.sha256||bytes(e.path).length!==e.bytes)throw Error('frozen input changed '+e.path);
const orig=bytes('input/inbox/C_004/range_certificate_004.json');
const repl=fs.readFileSync(path.join(out,'RANGE_CERTIFICATE_REPLAY_005.json'));
if(!orig.equals(repl))throw Error('range replay not byte identical');
const phase=JSON.parse(fs.readFileSync(path.join(out,'ACTUAL_PHASE_COEFFICIENT_005.json')));
const rcert=JSON.parse(repl);
const status={utc:new Date().toISOString(),problem_id:'cb2d/CB2D-R001-20261016',
 original_main:'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf',stage:'MAIN005',
 activation:'CB2D-R014-20261020T150352Z-e3558c10',hard_end:'2026-10-20T21:03:52Z',
 verdict:'CHECKPOINT',grade:'D',mode:'TERMINAL_DUAL_TRACK',RH_MODE:'RETHLAS_ONLY',
 requested_model:'gpt-6-astra',requested_effort:'ultra',backend_weights:'UNKNOWN',
 review_status:{
  C004:'MAIN_AUTHOR_RECONSTRUCTION_AND_BYTE_IDENTICAL_ARITHMETIC_REPLAY; P005 separate full-chain report pending delivery',
  P004:'Scoped participating-nonauthor reconstruction of MAIN003; new full-function result is later author work',
  R004:'Scoped coordinator-symbol reconstruction; exact endpoint audit is separate R author addition',
  R005:'Scoped participating-nonauthor reconstruction of C003 only',
  MAIN005:'New nonlinear endpoint join and actual-source norm obstruction, author work not independently reviewed',
  P005_packet_present:fs.existsSync(path.join(root,'input/inbox/P_005'))
 },
 range_replay:{source_sha256:sha(orig),replay_sha256:sha(repl),byte_identical:true,
   all_twenty_checks_pass:Object.values(rcert.checks).every(Boolean)},
 new_actual_coefficient:{beta:phase.beta,all_tail_paid:true,independent_review:false},
 source_relation:'At an actual root, Psi=Lh-f, so <v,Psi> >24.5 and ||Psi|| >39200/1693.',
 norm_failure:'Actual outer cos(N theta) directions produce a desmoothed second-derivative coefficient of order 3^(2N+1); no ordinary finite-Cm C2 migration.',
 first_open_arrow:'Fixed-seed exact range gap to a justified nonlinear source exclusion via a paid bound on the full projected remainder in a named geometry-safe space.',
 single_decision:'Provisional DROP exact 2/6 full-Newton launch and unsupported nonlinear extrapolation; retain for the already-dispatched P005 report and final confluence.',
 U:false,B:false,N:false,P:false,D:true,N2:'UNRESOLVED',X2:'UNRESOLVED',X0:'UNRESOLVED',M:'UNRESOLVED',CB2D:'UNRESOLVED',
 new_original_same_data_configuration_classes_excluded:0,
 new_same_data_material:false,whole_verifier:'NOT_SUBMITTED',Lean:'NOT_RUN',
 controls_or_publication_performed:false,round_closed:false,memory_success_claimed:false,
 prior_files_preserved:initial.prior_own_files.length,packet_entries_preserved:initial.packets.reduce((n,x)=>n+x.files.length,0)};
if(new Date()>new Date(status.hard_end))throw Error('past hard end');
fs.writeFileSync(path.join(out,'STATE_DELTA_005.json'),JSON.stringify(status,null,2)+'\n',{flag:'wx'});
const files=fs.readdirSync(out).filter(n=>n.includes('005')&&n!=='CHECKSUMS_005.sha256'&&fs.statSync(path.join(out,n)).isFile()).sort();
const sums=files.map(n=>sha(fs.readFileSync(path.join(out,n)))+'  '+n).join('\n')+'\n';
fs.writeFileSync(path.join(out,'CHECKSUMS_005.sha256'),sums,{flag:'wx'});
console.log(JSON.stringify({utc:status.utc,range_replay_identical:true,checks:20,read_records:records.length,
 content_files:files.length,prior_preserved:status.prior_files_preserved,packet_entries:status.packet_entries_preserved,
 p005_present:status.review_status.P005_packet_present,
 proof_sha256:sha(fs.readFileSync(path.join(out,'PERSONAL_CONFLUENCE_005.md'))),
 checksums_sha256:sha(Buffer.from(sums)),round_closed:false}));

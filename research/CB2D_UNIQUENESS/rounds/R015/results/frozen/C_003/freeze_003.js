'use strict';
// Stage-local records only. Never rewrites an 001 or 002 artifact.
const fs=require('fs'),path=require('path'),crypto=require('crypto'),dir=__dirname,root=path.resolve(dir,'../..');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex'),read=f=>fs.readFileSync(path.join(root,f)),write=(f,v)=>fs.writeFileSync(path.join(dir,f),JSON.stringify(v,null,2));
const rec=f=>{const b=read(f);return {path:f,bytes:b.length,sha256:hash(b)};};
const now=new Date().toISOString(),names=fs.readdirSync(dir),oldFiles=names.filter(n=>n.includes('_002.')).sort();
write('INTERRUPTED_C002_RECEIPT_003.json',{observed_at_utc:now,reported_interruption_utc:'2026-10-20T19:59:56Z',status:'C_002_INTERRUPTED',provider_cancellation:'UNKNOWN',no_retroactive_completion:true,no_new_002_report_created:true,files:oldFiles.map(n=>({...rec('results/R015_C/'+n),last_write_utc:fs.statSync(path.join(dir,n)).mtime.toISOString()})),not_present:['PERSONAL_CONSTRUCTION_002.md','RESULT_002.md','STATE_DELTA_002.md','READ_LEDGER_002.json','CHECKSUMS_002.json','endpoint_certificate_output_002.json'].map(n=>({path:n,exists:fs.existsSync(path.join(dir,n))})),source_output_caveat:'geometric_output_002 and wall_first_order_guard_output_002 predate the final second-order geometry guard; preserve as observed, do not claim final-source replay of those historical outputs.'});
const first=rec('results/R015_C/INITIAL_DRAFT_003.md'),st=fs.statSync(path.join(dir,'INITIAL_DRAFT_003.md'));
write('INITIAL_FREEZE_003.json',{recorded_at_utc:now,first_substantial_draft:first,last_write_utc:st.mtime.toISOString(),current_P_draft_received:false,exchange_after_freeze:'none',total_blindness_claim:false});
const specs=[
 ['data/cb2d/CB2D-R001-20261016.md','complete; reread C_003','original physics and hypotheses; direction-only override'],
 ['input/USER_REQUEST.md','complete; reread C_003','authorization'],['input/TASK.md','complete; reread C_003','stage/round scope'],['input/MATH_AND_ASSESSMENT.md','complete in C_001 and C_003 returned body','off-root map discipline'],['input/SOURCE_MAP.json','complete in C_001 and C_003 returned body','source scope only'],['input/PROJECT_BINDING.json','complete; reread C_003','same original identity'],['input/RUN_CLOCK.json','complete; reread C_003','unchanged hard end'],
 ['AGENTS.md','complete C_001; supplied again by user in this conversation','local contract; no outside or banned operations'],
 ['input/inbox/RADIAL_BARRIER_004/COORDINATOR_RADIAL_LOBE_BARRIER_004.md','complete C_003','checked scoped lobe obstruction; stop old terminal route'],
 ['input/inbox/R_001/FIRST_REPORT_001.md','complete C_003','off-root interfaces and full kernel scope'],
 ['input/inbox/R_001/TARGETED_CHALLENGE_001.md','complete C_003: initial returned text plus explicit lines 1-219,220-469,450-end; no missing carrying section','sections 2-7 actual q, full shell kernel and whole physical Cauchy constraint; sections 8-10 geometry/remainder scope; no numeric acceptance imported'],
 ['input/inbox/R_001/RESULT_001.md','complete C_003','scope only, not substitute for complete body'],
 ['input/inbox/COORDINATOR_001/COORDINATOR_FORWARD_ERROR_002.md','complete C_002 before interruption','author tool; own derivation repeated in PERSONAL_CONSTRUCTION_003'],
 ['input/inbox/COORDINATOR_001/COORDINATOR_GEOMETRY_GUARD_003.md','complete C_002 before interruption','reach proof checked and supplied directly'],
 ['input/inbox/COORDINATOR_001/COORDINATOR_MIRROR_GUARD_001.md','complete C_002 before interruption','initial-only guard, not used to exclude a family'],
 ['input/inbox/COORDINATOR_001/COORDINATOR_READ_ADDENDUM_002.json','complete C_002 before interruption','coordinator own read evidence, not own reading of its PDF'],
 ['.agents/skills/construct-counterexamples/SKILL.md','complete C_003; usage announced','local construction discipline; memory calls overridden by direct user contract'],
 ['results/R015_C/nonlinear_probe_001.js','complete C_001 and reread C_002','read-only forward fitting library'],
 ['results/R015_C/endpoint_certificate_001.js','complete C_001 and reread C_002','arithmetic basis; C_003 modifications audited directly'],
 ['results/R015_C/PERSONAL_CONSTRUCTION_001.md','complete own C_001 author artifact','prior mathematical scope; no independent acceptance'],
 ['results/R015_C/shell_output_001.json','full data parsed by executed new code; prior own output','starting coefficients; no old root claim'],
 ['results/R015_C/endpoint_certificate_output_001.json','complete C_001','scope preservation only'],
 ['results/R015_C/READ_LEDGER_001.json','complete own C_001 record; head reread C_003; bytes hashed','prior actual reading/dependency record'],
 ['results/R015_C/CHECKSUMS_001.json','complete parsed for preservation check','byte preservation, not mathematical verification']
];
const own003=fs.readdirSync(dir).filter(n=>n.endsWith('_003.js')||n==='endpoint_exact_decimal_input_003.json'||n.endsWith('_output_003.json'));
write('READ_LEDGER_003.json',{stage:'C_003',at_utc:now,RH_MODE:'RETHLAS_ONLY',requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend_weights:'UNKNOWN',visibility:'same C history, current input, coordinator and R_001; no P draft; not total blindness',reads:specs.map(([f,scope,use])=>({...rec(f),actual_read_scope:scope,use})),own_code_and_output:own003.map(n=>({...rec('results/R015_C/'+n),scope:'own authored program or generated output; structural parsing where used, not an independent audit of every numerical array; raw logs retained separately'})),prior_source_scope:'Prior C_001 full-read records remain in READ_LEDGER_001. DLMF series reused from its actual reads, no new web/source retrieval. No external coordinator PDF was personally read.',banned_operations_performed:[],skill_record:{target:'exact original fixed-plane same-data pair',status:'inconclusive',physical_root_found:false,output_location:'current stage files replace prohibited memory persistence'}});
write('DEPENDENCY_GRAPH_003.json',{stage:'C_003',verdict:'CHECKPOINT',nodes:[
 {id:'original',type:'authoritative_input',path:'data/cb2d/CB2D-R001-20261016.md'},
 {id:'barrier',type:'scoped_author_argument_checked',path:'input/inbox/RADIAL_BARRIER_004/COORDINATOR_RADIAL_LOBE_BARRIER_004.md',claim:'no exact pair in old radial band only'},
 {id:'interfaces',type:'direct_reconstruction',path:'input/inbox/R_001/TARGETED_CHALLENGE_001.md',sections:[2,3,4,6,7],claim:'R=B T, actual q correction, full shell kernel and complete Cauchy condition'},
 {id:'geometry',type:'exact_finite_trigonometric_and_reach_argument',path:'PERSONAL_CONSTRUCTION_003.md',section:5},
 {id:'discovery',type:'floating_nonlinear_two_forward_fits',path:'two_field_output_003.json',physical_derivative_certificate:false},
 {id:'exact_input',type:'exact_rational_data',path:'endpoint_exact_decimal_input_003.json'},
 {id:'interval',type:'author_outward_arithmetic',path:'endpoint_certificate_003.js',output:'endpoint_certificate_output_003.json',independently_accepted:false},
 {id:'pde_bound',type:'self_contained_standard_multiplier_proof',path:'PERSONAL_CONSTRUCTION_003.md',section:7},
 {id:'physical_step',type:'AUTHOR_ONLY_complete_response_finite_displacement',path:'RESULT_003.md',near_root:false},
 {id:'phase',type:'nonrigid_nonlinear_discovery_only',path:'phase_break_output_003.json',actual_gain_certified:false},
 {id:'B_gap',type:'OPEN',claim:'protected continuation closing whole original compatibility at zero'},
 {id:'C002',type:'INTERRUPTED',path:'INTERRUPTED_C002_RECEIPT_003.json',retroactive_completion:false}
 ],edges:[['original','interfaces'],['original','barrier'],['barrier','C002'],['geometry','discovery'],['interfaces','discovery'],['discovery','exact_input'],['exact_input','interval'],['geometry','pde_bound'],['interval','physical_step'],['pde_bound','physical_step'],['interfaces','phase'],['discovery','phase'],['physical_step','B_gap'],['phase','B_gap']],nonimplications:['double eigenvalue does not close actual q','finite nonlinear decrease is not a near-root','C002 interrupted output is not a completed proof','radial band exclusion is not original general uniqueness']});
const oldManifest=JSON.parse(read('results/R015_C/CHECKSUMS_001.json')),check=oldManifest.files.map(f=>{const now=rec('results/R015_C/'+f.path);return {path:f.path,match:now.sha256===f.sha256,expected:f.sha256,actual:now.sha256};});
const stderr=fs.readdirSync(dir).filter(n=>n.endsWith('_stderr_003.log')).map(n=>({path:n,bytes:fs.statSync(path.join(dir,n)).size}));
write('PRESERVATION_CHECK_003.json',{at_utc:now,prior_001_manifest_all_match:check.every(z=>z.match),prior_001_files:check,C002_files_untouched_during_C003:'Current mtimes all precede the reported interruption; current hashes frozen in INTERRUPTED_C002_RECEIPT_003. No 002 mutation was issued by C003.',new_stderr:stderr,certificate_run_completed:true,whole_verifier_called:false,round_stopped:false});
const all=fs.readdirSync(dir).filter(n=>n.includes('_003.')&&n!=='CHECKSUMS_003.json').sort().map(n=>{const b=fs.readFileSync(path.join(dir,n));return {path:n,bytes:b.length,sha256:hash(b)};});
write('CHECKSUMS_003.json',{stage:'C_003',frozen_at_utc:now,algorithm:'SHA256',excluded_self:'CHECKSUMS_003.json',files:all});
console.log(JSON.stringify({frozen:all.length,prior001_all_match:check.every(z=>z.match),c002_files:oldFiles.length,stderr_empty:stderr.every(z=>z.bytes===0),at_utc:now}));

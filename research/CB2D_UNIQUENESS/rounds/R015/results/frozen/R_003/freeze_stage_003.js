'use strict';
// Provenance and preservation only: this script does not prove the spectral theorem.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const dir=__dirname,root=path.resolve(dir,'../..');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function meta(p){const b=fs.readFileSync(path.join(root,p));return {path:p,bytes:b.length,sha256:hash(b)};}
function write(n,o){if(fs.existsSync(path.join(dir,n)))throw Error('refusing overwrite '+n);fs.writeFileSync(path.join(dir,n),JSON.stringify(o,null,2));}
const previous=[];
for(const [stage,expected] of [['001','598ab1ab8bc99a3895b33ccc3cd242694ca682481b085ab474a4da478488cae8'],['002','4614dcde80274bcee0e51e5f71d7ff162e0a5e58c2a080add9a18d4632bd87d6']]){
 const name='CHECKSUMS_'+stage+'.json',b=fs.readFileSync(path.join(dir,name));
 if(hash(b)!==expected)throw Error('previous manifest changed '+stage);
 const manifest=JSON.parse(b),checks=[];
 for(const e of manifest.files){const v=fs.readFileSync(path.join(dir,e.path));if(hash(v)!==e.sha256||v.length!==e.bytes)throw Error('previous output changed '+e.path);checks.push({path:e.path,sha256:e.sha256,unchanged:true});}
 previous.push({stage:'R_'+stage,manifest_sha256:expected,files:checks});
}
const first=meta('results/R015_R/FIRST_REPORT_003.md');
if(first.sha256!=='44a70e6d03219431988682b8e814dbe2881ae1aa149d67ff035d85bd9cf2b713')throw Error('first report changed');
const source=meta('input/inbox/RADIAL_BARRIER_004/COORDINATOR_RADIAL_LOBE_BARRIER_004.md');
const input=JSON.parse(fs.readFileSync(path.join(root,'input/inbox/RADIAL_BARRIER_004/INPUT_MANIFEST.json')));
if(source.bytes!==input.bytes||source.sha256!==input.sha256)throw Error('source manifest mismatch');
write('FIRST_FREEZE_RECEIPT_003.json',{stage:'R_003',first_report:first,observed_freeze_utc:'2026-10-20T20:10:09.8921459Z',order:'before fuller review elaboration, any repair or extension, any later author feedback, and any original-main stronger estimate',repair_needed:false,reviewer_extension_added:false,unchanged:true});
const reads=[];
function add(p,scope,carrying,order){reads.push({...meta(p),scope,carrying,order});}
add(source.path,'Complete frozen author proof, including all weak-space, annular and scope steps; independently reconstructed. Sole new mathematical author object.',true,1);
add('input/inbox/RADIAL_BARRIER_004/INPUT_MANIFEST.json','Complete; exact source byte/hash binding. Main002 explicitly not an acceptance premise.',false,1);
add('input/RUN_CLOCK.json','Complete; same original six-hour window and hard end, no reset.',false,1);
add('.agents/skills/direct-proving/SKILL.md','Complete local skill; direct screening of each implication. Prohibited memory/search procedures replaced by own result files under current direct contract.',false,1);
add('data/cb2d/CB2D-R001-20261016.md','Complete original statement, actual-field/source conventions, fixed incidence and geometry; current dual-track contract supersedes only the old direction restriction.',true,1);
add('input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md','Lines 1-165 reread in this stage, including the complete section 3.1 chart and coefficient budget. Only the exact chart/budget and radial application are carrying here; full C proof was read in R002.',true,1);
add('results/R015_R/FIRST_REPORT_003.md','Own independent first report; hash frozen before fuller elaboration. This file is evidence of review order, not a new external premise.',false,2);
for(const s of ['001','002'])add('results/R015_R/CHECKSUMS_'+s+'.json','Read and parsed solely to verify preservation of every previously listed result; not a mathematical premise.',false,3);
write('READ_LEDGER_003.json',{stage:'R_003',at_utc:new Date().toISOString(),problem_id:'cb2d/CB2D-R001-20261016',RH_MODE:'AUDIT_RH',requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend_weights:'UNKNOWN',reads,prior_packet_scope:'AGENTS, USER_REQUEST, SOURCE_MAP, PROJECT_BINDING and other task packet files were read in R001 as recorded there; no fresh whole-repository review is claimed.',first_report_before_repairs_or_extensions:true,repairs:[],extensions:[],not_used:['original main stronger estimate','C002 interrupted finite-fit computation','C new two-actual-response map','R001 author-only spectral/remainder additions','MAIN005','compactness-positive-residual corollary','numerical endpoint improvements','whole-target verifier'],external_reads:[],search_or_service_calls:[],standard_ingredients:'Local smooth Dirichlet regularity stated with its hypotheses; exterior Rellich and unique continuation reconstructed in scope; one-dimensional Poincare supplied with its elementary identity.'});
write('DEPENDENCY_GRAPH_003.json',{stage:'R_003',verdict:'CHECKPOINT',scope:'full stated common-center smooth radial band exclusion, not a general original branch',nodes:[
 {id:'original',kind:'original_problem',status:'preserved',claim:'fixed k,d, coefficient-one plane, complete complex far field, full walls and actual response'},
 {id:'radial_band',kind:'scoped_hypotheses',status:'explicit',claim:'two smooth positive radial Jordan materials, common origin, 49/20<=rho_j<=91/20 in original-k normalized coordinates'},
 {id:'common_fluid',kind:'geometric_reconstruction',status:'passes',claim:'common fluid r>max(rho_1,rho_2) is connected and unbounded; no hidden component in this class'},
 {id:'equal_fields',kind:'actual_field_reconstruction',status:'passes',claim:'equal complete far fields -> equal total fields on common fluid by outgoing Fourier/Rellich and interior unique continuation'},
 {id:'lobe',kind:'actual_comparison_domain',status:'passes',claim:'nonempty A=D2\cl(D1) after relabeling; U1 used only in its actual fluid; both complete lobe walls zero'},
 {id:'H10',kind:'weak_space_reconstruction',status:'passes_no_repair',claim:'bounded gradient, |u|<=M distance, shrinking-layer cutoff and interior mollification; arbitrary contacts and components'},
 {id:'energy',kind:'weak_PDE',status:'passes',claim:'complete complex energy equality with no discarded contact boundary term'},
 {id:'nonzero',kind:'original_incidence',status:'passes',claim:'nonempty-open-set vanishing contradicts connected-fluid continuation and |p|=1, s=O(r^-1/2)'},
 {id:'extension',kind:'Sobolev_extension',status:'passes',claim:'H1_0 extension into full annulus; identical quadratic integrals; no source-free PDE claim for extension'},
 {id:'poincare',kind:'standard_spectral_smallness',status:'passes',claim:'energy >= (a/b)pi^2/(b-a)^2 mass =100pi^2/819 mass >100/91 mass'},
 {id:'band_exclusion',kind:'scoped_D_theorem',status:'one_targeted_nonauthor_reconstruction_pass',claim:'no distinct same-data pair in band, including arbitrary contacts/components and nested pairs'},
 {id:'physical',kind:'fixed_k_rescaling',status:'passes',claim:'physical radii [a/k,b/k]; spectral lower bound multiplied by k^2; original incidence unchanged'},
 {id:'C_chart',kind:'exact_application',status:'passes',claim:'coefficient budget implies band; fixed sin3 implies reflected differentness'},
 {id:'decision',kind:'research_recommendation',status:'updated_on_new_input',claim:'NO-GO exact-root pursuit confined to band; R002 finite actual descent retained'},
 {id:'new_construction',kind:'first_open_terminal_obligation',status:'open',claim:'different admissible actual-response mechanism outside excluded class -> complete original compatibility and exact non-diagonal pair'},
 {id:'general',kind:'original_target_and_branches',status:'open',claim:'U/B/certified near-root N/general N2/X2/X0/M not established'}
],edges:[['original','equal_fields'],['radial_band','common_fluid'],['common_fluid','equal_fields'],['radial_band','lobe'],['equal_fields','lobe'],['lobe','H10'],['H10','energy'],['original','nonzero'],['lobe','nonzero'],['H10','extension'],['radial_band','extension'],['extension','poincare'],['energy','band_exclusion'],['nonzero','band_exclusion'],['poincare','band_exclusion'],['band_exclusion','physical'],['radial_band','C_chart'],['C_chart','decision'],['band_exclusion','decision']],nonimplications:[['band_exclusion','general'],['band_exclusion','new_construction']],noncarrying:['main stronger estimate','C002 finite-fit decrease','R001 additions','compactness-positive-residual statement'],closed_arrow:'in-band descent -> exact non-diagonal root: impossible',first_open_arrow:'different admissible actual-response mechanism outside excluded class -> full original compatibility and exact non-diagonal pair',repair_required:false});
write('PRESERVATION_CHECK_003.json',{at_utc:new Date().toISOString(),previous_stages:previous,first_report_003:first,new_source:source,all_prior_outputs_unchanged:true,frozen_source_manifest_matches:true});
const required=['FIRST_REPORT_003.md','TARGETED_REVIEW_003.md','RESULT_003.md','STATE_DELTA_003.md','READ_LEDGER_003.json','DEPENDENCY_GRAPH_003.json'];
for(const n of required)if(!fs.existsSync(path.join(dir,n)))throw Error('missing '+n);
const names=fs.readdirSync(dir).filter(n=>n.includes('_003.')&&n!=='CHECKSUMS_003.json').sort();
for(const n of names)if(n.endsWith('.json'))JSON.parse(fs.readFileSync(path.join(dir,n)));
write('CHECKSUMS_003.json',{algorithm:'SHA256',stage:'R_003',at_utc:new Date().toISOString(),verdict:'CHECKPOINT',self_excluded:true,round_stopped:false,mathematical_computation:'none; exact derivation in review',files:names.map(n=>{const b=fs.readFileSync(path.join(dir,n));return {path:n,bytes:b.length,sha256:hash(b)};})});
console.log(JSON.stringify({stage:'R_003',at_utc:new Date().toISOString(),all_required_outputs:true,previous_manifests_and_files_unchanged:true,first_report_unchanged:true,frozen_source_matches:true,checksummed_files:names.length,scope:'provenance and preservation checks only',round_stopped:false},null,2));

'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const dir=__dirname,root=path.resolve(dir,'../..');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function meta(rel){const b=fs.readFileSync(path.join(root,rel));return {path:rel,bytes:b.length,sha256:hash(b)};}
function write(name,o){const p=path.join(dir,name);if(fs.existsSync(p))throw Error('refusing overwrite '+name);fs.writeFileSync(p,JSON.stringify(o,null,2));}
const old=JSON.parse(fs.readFileSync(path.join(dir,'CHECKSUMS_001.json')));
const oldChecks=old.files.map(f=>{const b=fs.readFileSync(path.join(dir,f.path));if(hash(b)!==f.sha256||b.length!==f.bytes)throw Error('R001 changed '+f.path);return {path:f.path,sha256:f.sha256,unchanged:true};});
if(hash(fs.readFileSync(path.join(dir,'CHECKSUMS_001.json')))!=='598ab1ab8bc99a3895b33ccc3cd242694ca682481b085ab474a4da478488cae8')throw Error('R001 manifest changed');
const first=meta('results/R015_R/FIRST_REPORT_002.md');
if(first.sha256!=='ecad871278fbaec7a5fa8e04ce71b3a93a9010e34d24678338e9567d7801202e')throw Error('first002 changed');
const cbase='input/inbox/C_001/',coord='input/inbox/COORDINATOR_001/';
const reads=[];
const add=(p,scope,order,carrying)=>reads.push({...meta(p),scope,order,carrying});
add('data/cb2d/CB2D-R001-20261016.md','Complete authoritative original problem; reread in R002. Old direction-only restriction superseded by direct current contract.',1,true);
for(const p of ['MATH_AND_ASSESSMENT.md','TASK.md','RUN_CLOCK.json'])add('input/'+p,'Complete text reread in R002; authority/scope and clock, not accepted new mathematics.',1,false);
for(const p of ['PERSONAL_CONSTRUCTION_001.md','endpoint_certificate_001.js','endpoint_exact_decimal_input_001.json','endpoint_certificate_output_001.json'])add(cbase+p,'Complete carrying object read before FIRST_REPORT_002. Proof reconstructed and source audited independently; certificate output initially reported only, later replayed.',2,true);
for(const p of ['EXECUTION_NOTES_001.md','endpoint_prep_001.js','FREEZE_VALIDATION_001.json','RESULT_001.md','INITIAL_FREEZE_001.json','FROZEN_MANIFEST.json'])add(cbase+p,'Complete read before FIRST_REPORT_002; provenance and scope only. Endpoint-preparation fit is not a mathematical premise.',2,false);
add('results/R015_R/FIRST_REPORT_002.md','Own independent report frozen at 2026-10-20T19:56:59.6303443Z before coordinator access; preserved exactly.',3,false);
for(const p of ['COORDINATOR_FORWARD_ERROR_002.md','COORDINATOR_GEOMETRY_GUARD_003.md','COORDINATOR_MIRROR_GUARD_001.md','COORDINATOR_READ_ADDENDUM_002.json'])add(coord+p,'Complete read only after FIRST_REPORT_002 freeze. AUTHOR_ONLY cross-check; no unexamined historical or primary-paper dependency imported. Mirror guard is outside endpoint scope.',4,false);
const web=[
 {url:'https://dlmf.nist.gov/10.2.E2',paper_id:'NIST-DLMF',formula_id:'10.2.2',arxiv_id:null,scope:'Displayed definition of J and surrounding positive-integer-order context; not complete chapter.'},
 {url:'https://dlmf.nist.gov/10.8.E1',paper_id:'NIST-DLMF',formula_id:'10.8.1',arxiv_id:null,scope:'Displayed integer-order Y series, digamma definition, n=0 and negative-order remarks; returned section read.'},
 {url:'https://dlmf.nist.gov/10.17.E5',paper_id:'NIST-DLMF',formula_id:'10.17.5',arxiv_id:null,scope:'Displayed fixed-order Hankel asymptotic and phase definition; only real-positive argument specialization used, not whole chapter.'}
];
write('WEB_READ_RECEIPT_002.json',{stage:'R_002',order:'after FIRST_REPORT_002 and after coordinator cross-check',tool:'web.run primary-source open',sources:web,scope:'Standard defining/asymptotic identities only. No multiplier-paper retrieval, services, arxiv tool or forbidden memory/search retry.'});
write('READ_LEDGER_002.json',{stage:'R_002',at_utc:new Date().toISOString(),problem_id:'cb2d/CB2D-R001-20261016',RH_MODE:'AUDIT_RH',history:'fresh R015 R context with previous R001 outputs; no assertion of total blindness',first_report_before_coordinator:true,reads,web_reads:web,prior_packet_reads:{ledger:'results/R015_R/READ_LEDGER_001.json',scope:'AGENTS, USER_REQUEST, SOURCE_MAP, PROJECT_BINDING and original packet were fully read in R001; no historical R014 or R001 mathematical result carries this new endpoint acceptance.'},not_read_or_not_reviewed:['C discovery optimizer in full','C next_reflection_step_001.js','C pre-audit source/output as a carrying certificate','coordinator multiplier paper in full','general P objects','entire repository'],reviewer_additions:'Arithmetic assertions/postcheck scripts are reviewer-authored supplemental evidence; no independent acceptance of those scripts is asserted.'});
write('DEPENDENCY_GRAPH_002.json',{stage:'R_002',verdict:'CHECKPOINT',scope:'one targeted nonauthor reconstruction of two-pair original nonlinear endpoint decrease',nodes:[
 {id:'original',kind:'original_physics',status:'preserved',source:'data/cb2d/CB2D-R001-20261016.md'},
 {id:'input',kind:'exact_rational_input',status:'read_and_exact_decimal_checked',source:cbase+'endpoint_exact_decimal_input_001.json'},
 {id:'geometry',kind:'C_author_proof',status:'targeted_nonauthor_reconstruction_pass',claim:'global reach, positive Hausdorff gap, complete analytic radial walls, source core and support'},
 {id:'finite_field',kind:'exact_finite_representation',status:'targeted_nonauthor_reconstruction_pass',claim:'all signed modes, original full plane, -4i Hankel/radiation conversion and Parseval'},
 {id:'pde_bridge',kind:'standard_method_specialization',status:'targeted_nonauthor_reconstruction_pass',claim:'full boundary defect to actual outgoing field via Morawetz identity and flux; all resonances retained'},
 {id:'intervals',kind:'C_certificate',status:'source_audited_and_replayed',claim:'whole-wall cells, special-function tails, arithmetic enclosures'},
 {id:'plain_replay',kind:'implementation_execution',status:'matches_frozen_numerical_records',source:'replay_C001/plain_execution_receipt_002.json'},
 {id:'assertions',kind:'reviewer_authored_supplement',status:'executed_not_independently_audited',source:'replay_C001/arithmetic_assertions_002.json'},
 {id:'rational_checks',kind:'reviewer_authored_supplement',status:'executed_not_independently_audited',source:'replay_C001/independent_postcheck_output_002.json'},
 {id:'endpoint',kind:'scoped_D_result',status:'supported_by_one_targeted_nonauthor_review',claim:'9.5289<E0<9.6659; 0.3768<E1<3.4120; E1/E0<0.359'},
 {id:'coordinator',kind:'post_first_report_crosscheck',status:'author_only_noncarrying'},
 {id:'R001',kind:'previous_reviewer_authored_additions',status:'author_only_noncarrying'},
 {id:'continuation',kind:'open_arrow',status:'unproved',claim:'controlled protected continuation to exact non-diagonal original zero'},
 {id:'global',kind:'original_target_and_branches',status:'not_established',claim:'U/B/certified near-root/general N2/X2/X0/M'}
],edges:[['original','finite_field'],['input','geometry'],['input','finite_field'],['geometry','pde_bridge'],['finite_field','pde_bridge'],['input','intervals'],['finite_field','intervals'],['intervals','plain_replay'],['intervals','assertions'],['intervals','rational_checks'],['geometry','endpoint'],['pde_bridge','endpoint'],['intervals','endpoint'],['plain_replay','endpoint']],nonimplications:[['endpoint','continuation'],['endpoint','global'],['coordinator','endpoint'],['R001','endpoint']],first_open_arrow:'protected actual endpoint decrease -> controlled continuation to exact non-diagonal zero'});
write('POSTCHECK_EXECUTION_RECEIPT_002.json',{command:'node results/R015_R/replay_C001/independent_postcheck_002.js',tool_exit_code:0,output_record_utc:'2026-10-20T20:00:26.440Z',tool_chunk_id:'6e384a',actual_execution:true,output:'replay_C001/independent_postcheck_output_002.json',scope:'records observed execution; not a separate mathematical verifier'});
write('PRESERVATION_CHECK_002.json',{at_utc:new Date().toISOString(),stage001_manifest_sha256:'598ab1ab8bc99a3895b33ccc3cd242694ca682481b085ab474a4da478488cae8',stage001_files:oldChecks,first_report_002:first,all_unchanged:true});
const required=['FIRST_REPORT_002.md','TARGETED_REVIEW_002.md','RESULT_002.md','STATE_DELTA_002.md','READ_LEDGER_002.json','DEPENDENCY_GRAPH_002.json'];
for(const f of required)if(!fs.existsSync(path.join(dir,f)))throw Error('missing '+f);
function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);}
const files=walk(dir).filter(p=>path.basename(p)!=='CHECKSUMS_002.json'&&(path.basename(p).includes('_002.')||p.startsWith(path.join(dir,'replay_C001')+path.sep))).sort();
for(const p of files)if(p.endsWith('.json'))JSON.parse(fs.readFileSync(p));
write('CHECKSUMS_002.json',{algorithm:'SHA256',stage:'R_002',at_utc:new Date().toISOString(),verdict:'CHECKPOINT',round_stopped:false,self_excluded:true,files:files.map(p=>{const b=fs.readFileSync(p);return {path:path.relative(dir,p).split(path.sep).join('/'),bytes:b.length,sha256:hash(b)};})});
console.log(JSON.stringify({at_utc:new Date().toISOString(),required_outputs_complete:true,stage001_preserved:true,first_report_preserved:true,checksummed_files:files.length,verdict:'CHECKPOINT',round_stopped:false},null,2));

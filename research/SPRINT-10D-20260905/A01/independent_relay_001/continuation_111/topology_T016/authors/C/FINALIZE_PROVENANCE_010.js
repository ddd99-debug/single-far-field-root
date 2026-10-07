'use strict';
// Provenance and handback only. No new mathematical computation or discovery.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const own=path.resolve(__dirname), workspace=path.resolve(own,'../../../../..');
if(!own.endsWith(path.join('results','c018_topology','T016','authors','C')))throw Error('Wrong owned directory');
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const put=(name,obj)=>fs.writeFileSync(path.join(own,name),JSON.stringify(obj,null,2)+'\n',{flag:'wx'});
function source(rel){const p=path.resolve(workspace,rel);if(!p.startsWith(workspace+path.sep))throw Error('Source outside workspace');return {path:rel,sha256:sha(p)};}
const prefix='inputs/c111/C110/topology_T015/',dep=prefix+'review_packet002/dependencies/';
const paths=['data/c018_topology/T016/refs/USER_TASK.md','data/c018_topology/T016.md','BOUNDARY_C111.json','INPUT_MANIFEST_C111.json',
'inputs/c111/C110/RESULT.md','inputs/c111/C110/RESUME.md','inputs/c111/C110/REVIEW_COVERAGE.md',prefix+'SOURCE_SPECIFIC_SOLUTION_OR_FAILURE.md',
...['SEED_DERIVATIVE_INTERFACE_003','SIGNED_SOURCE_PAIRING_004','RANK_ONE_SIGNED_TARGET_005','RANK_CHORD_MAJORANT_FAILURE_006'].map(x=>prefix+'authors/B/'+x+'.md'),
...['SEED_RANK_STRUCTURE_TEST_003','SEED_QUADRATIC_PAIRING_TEST_004'].map(x=>prefix+'authors/C/'+x+'.md'),
prefix+'review_packet002/ERRATA.md',prefix+'review_packet002/math/CENTER_FRAME_MATH_REPAIR_007.md',
...['C095_infinite_inverse.tex','C095_certificate.tex','C095_analytic_foundations.tex','C095_CERT.json','C105_B_SEED.md','C105_B_CHORD.md','C105_PROOF.md'].map(x=>dep+x),
...['obtain-immediate-conclusions','construct-counterexamples','search-math-results'].map(x=>'.agents/skills/'+x+'/SKILL.md')];
// Inventory hash reads do not widen the mathematical reading scope in READ_SCOPE.md.
const binding=paths.map(source);
const pairs=[['audit_snapshot_003/A_RETURN_FROZEN.json','audit_snapshot_003/RECURRENCE_TRIAL_002.json'],['derivative_snapshot_005/LEAD_RETURN_FROZEN.json','derivative_snapshot_005/derivative002/DETERMINANT_DERIVATIVE_001.json']].map(([a,b])=>({frozen:a,replay:b,frozen_sha256:sha(path.join(own,a)),replay_sha256:sha(path.join(own,b))}));
if(pairs.some(p=>p.frozen_sha256!==p.replay_sha256))throw Error('Replay binding mismatch');
const stamp=new Date().toISOString();
put('INPUT_BINDING.json',{observed_at:stamp,scope:'Directed source byte binding; reading breadth is separately recorded in READ_SCOPE.md',files:binding});
const status={observed_at:stamp,role:'C',kind:'AUTHOR',problem_id:'c018_topology/T016',terminal_verdict:'CHECKPOINT',status:'READY_FOR_LEAD_JOIN',bounded_work_complete:true,addendum:'ANGULAR_TRACE_ANALYTICITY_ADDENDUM_008.md',addendum_scope:'Complete full-forward Gamma columns in fixed positive angular width, with poles, exact translated sources and parameter derivatives',finite_parameter_norm:'Euclidean; safe seed inverse bound M=0.1; nearby bound 2M=0.2',calibration_009:'M0 only: exact 100/429 times 84/323 equals 2800/46189; no radial solve or carrying novelty',physical_scope:'Local OLD SECTION-generated residual correction only',first_open_arrow:'Protected zero-control region beyond OLD SECTION with full source/field/geometry costs',owned_descendants:[],owned_pending_model_service_or_async_exec_requests:[],global_queue:'UNKNOWN',actual_backend:'UNKNOWN',memory:'No author retry or bypass; lead denial user-reported',verification_service:'NOT_SUBMITTED by this author; independent gates lead-owned',independent_review:false,reviewer_report_read:false,canonical_state_modified:false,goal_git_config_service_account_database_operations:false,lead_join_or_close_performed_by_C:false,root_FINAL_READY_created:false};
put('FINAL_AUTHOR_STATUS.json',status);
put('HANDOFF_HASH_STATUS.json',{observed_at:stamp,replays:pairs,addendum008_sha256:sha(path.join(own,status.addendum)),calibration009_sha256:sha(path.join(own,'CALIBRATION_BAND_PRODUCT_009.json')),core_sha256:sha(path.join(own,'audit_snapshot_003/trial_core_002.js')),B_exposure_snapshot_sha256:sha(path.join(own,'B_LOCAL_LIFT_EXPOSED_007.md')),checksum_scope:'Every owned file except CHECKSUMS.sha256 itself; hashes are file bytes, not acceptance.'});
function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);}
const files=walk(own).filter(p=>path.basename(p)!=='CHECKSUMS.sha256');
for(const f of files){if(f.endsWith('.json'))JSON.parse(fs.readFileSync(f,'utf8').replace(/^\uFEFF/,''));if(f.endsWith('.jsonl'))for(const l of fs.readFileSync(f,'utf8').split(/\r?\n/).filter(Boolean))JSON.parse(l);}
const receipt={exit_status:'all provenance checks completed',input_files:binding.length,owned_files_before_receipt:files.length,replays_byte_identical:true,all_owned_JSON_and_JSONL_parse:true,addendum008_present:true,calibration009_M0_only:true,role_status:'READY_FOR_LEAD_JOIN'};
fs.writeFileSync(path.join(own,'FINAL_PROVENANCE_STDOUT.txt'),JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
const all=walk(own).filter(p=>path.basename(p)!=='CHECKSUMS.sha256').sort();
fs.writeFileSync(path.join(own,'CHECKSUMS.sha256'),all.map(p=>sha(p)+'  '+path.relative(own,p).replace(/\\/g,'/')).join('\n')+'\n',{flag:'wx'});
process.stdout.write(JSON.stringify(receipt,null,2)+'\n');

'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=__dirname,packet=path.resolve(root,'../../review_packet01');
const H=b=>crypto.createHash('sha256').update(b).digest('hex');
const expected='168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f';
const now=new Date().toISOString();
function write(name,obj){fs.writeFileSync(path.join(root,name),JSON.stringify(obj,null,2)+'\n');}
const mb=fs.readFileSync(path.join(packet,'MANIFEST.json'));if(H(mb)!==expected)throw Error('manifest changed');
const manifest=JSON.parse(mb),entries=manifest.entries.map(e=>{const p=path.resolve(packet,e.path);if(!p.startsWith(packet+path.sep))throw Error('path escape');const b=fs.readFileSync(p);if(b.length!==e.bytes||H(b)!==e.sha256)throw Error('binding mismatch '+e.path);return {path:e.path,source_provenance_string:e.source,bytes:b.length,sha256:H(b),match:true};});
write('PACKET_INTEGRITY_FINAL.json',{checked_utc:now,manifest_sha256:expected,entry_count:entries.length,all_match:true,entries});
const events=fs.readFileSync(path.join(root,'read_events.jsonl'),'utf8').trim().split(/\r?\n/).map(JSON.parse);
const records=[];
for(const e of [{path:'MANIFEST.json',bytes:mb.length,sha256:expected},...entries]){
 const seen=events.filter(x=>x.path===e.path);if(seen.some(x=>x.sha256!==e.sha256))throw Error('read hash inconsistency');
 const ranges=seen.filter(x=>x.mode==='text read').map(x=>x.lines).sort((a,b)=>a[0]-b[0]);const merged=[];
 for(const r of ranges){const prev=merged.at(-1);if(prev&&r[0]<=prev[1]+1)prev[1]=Math.max(prev[1],r[1]);else merged.push([...r]);}
 const total=seen.find(x=>x.total_lines)?.total_lines;
 records.push({path:e.path,sha256:e.sha256,bytes:e.bytes,inspection:seen.length?'semantic_or_structured_read':'integrity_only_not_a_proof_premise',text_intervals:merged,total_lines_if_text_read:total,complete_text_interval_coverage:!!total&&merged.length===1&&merged[0][0]===1&&merged[0][1]===total,structured_read_selections:seen.filter(x=>x.mode!=='text read').map(({utc,...x})=>x),event_count:seen.length});
}
const sourceSearches=[
 {path:'authors/C/downloads/2005.01541.txt',pattern:'Theorem 3.1|3. Uniqueness|3 Uniqueness|axis-symmetric|Proof'},
 {path:'authors/B/downloads/Kirsch1993.txt',pattern:'Theorem 2.1|Proof|2. Domain|2. The domain'},
 {path:'authors/A/downloads/1608.01035.txt',pattern:'Definition 1.7|1.3|1.8|combined'}
].map(e=>({...e,mode:'rg text-search output read; retrospective record of earlier tool call',sha256:entries.find(x=>x.path===e.path).sha256}));
write('READ_BINDINGS.json',{role:'R1',object:'C099_T004_RESEARCHED_BOUNDARY_PACKET01',manifest_sha256:expected,final_binding_check_utc:now,source_base:'results/c018_topology/T004/review_packet01/',all_manifest_entries_hash_checked:true,semantic_read_count:records.filter(x=>x.inspection!=='integrity_only_not_a_proof_premise').length,all_152_files_read_as_text:false,display_limit_note:'Initial combined displays were truncated. Missing A final/code and B statement were reread in full; prior T002 B proof 125-152 was reread. The resulting interval coverage records the union of reads, not a claim that a truncated initial display alone was complete.',source_searches:sourceSearches,records});
const rb=fs.readFileSync(path.join(root,'REPORT.md'),'utf8');
if(/\\\)|\\\(/.test(rb))throw Error('unrepaired inline delimiters');
if((rb.match(/^\\\[$/gm)||[]).length!==(rb.match(/^\\\]$/gm)||[]).length)throw Error('display delimiter mismatch');
const copyCode=fs.readFileSync(path.join(root,'reproduction001/code/exact_geometry_cost.js'));
const copyInput=fs.readFileSync(path.join(root,'reproduction001/logs/optimization_v1.json'));
const copyOutput=fs.readFileSync(path.join(root,'reproduction001/logs/exact_geometry_cost_v1.json'));
for(const [b,p] of [[copyCode,'authors/A/code/exact_geometry_cost.js'],[copyInput,'authors/A/logs/optimization_v1.json'],[copyOutput,'authors/A/logs/exact_geometry_cost_v1.json']])if(H(b)!==entries.find(x=>x.path===p).sha256)throw Error('reproduction mismatch');
write('FINAL_CONTROL_STATE.json',{
 role:'R1',role_kind:'FRESH_INDEPENDENT_NONAUTHOR_BOUNDARY_AUDITOR',stage:'C099',problem_id:'c018_topology/T004',RH_MODE:'AUDIT_RH',RH_MODE_scope:'role classification only; no service or formalization invoked',
 requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',fork:'none',backend_identity:'UNKNOWN',runtime_model_attestation:'not queried or tested',
 object_manifest_sha256:expected,object_binding_status:'152_OF_152_MATCH_AT_INITIAL_AND_FINAL_CHECK',
 review_complete:true,completed_utc:now,terminal_verdict:'CHECKPOINT',contribution_classification:'NO_NEW_TERMINAL_BRIDGE',original_CB:'UNRESOLVED',original_SC:'UNRESOLVED',
 audit_result:'Selected researched-boundary claims supported with explicit hypotheses/corrections and two wording clarifications; no complete new terminal carrying candidate selected.',
 first_unsupported_arrow:'For the selected strict-nested route, attainable complete actual second-phase correction by joint real geometry with useful whole-response error and nonlinear cost control leading to a smooth distinct positive-gap endpoint.',
 first_arrow_is_global_target_equivalence:false,
 report_sha256:H(Buffer.from(rb,'utf8')),read_bindings_sha256:H(fs.readFileSync(path.join(root,'READ_BINDINGS.json'))),
 service_submission:'NOT_SUBMITTED',service_submission_scope:'No R1 request; current-stage absence declared by task and packet, external queues not queried',service_acceptance_claimed:false,
 peer_reviews_read:false,peer_verdicts_read:false,memory_queried:false,child_contexts_spawned:0,
 model_tests:0,verifier_calls:0,lean_actions:0,git_actions:0,goal_actions:0,config_account_database_install_deviceB_actions:0,
 owned_requests:{all_returned:true,pending:[],persistent_processes:[],child_contexts:[],reviewer_requests:[],verifier_requests:[],pending_user_questions:[]},
 other_roles_runtime:'NOT_QUERIED',goal_runtime:'ROOT_OWNED_NOT_QUERIED_OR_MODIFIED',archive_status:'ROOT_OWNED_NOT_PERFORMED_BY_R1',
 exact_reproduction:{fresh_directory:'reproduction001',copied_code_byte_identical:true,copied_input_byte_identical:true,output_initially_absent:true,execution_exit_code:0,output_byte_identical:true,physical_field_certification:false},
 numerical_status:'ALL_MFS_PHYSICAL_VALUES_UNCERTIFIED; NO_MFS_RERUN',
 writes_confined_to:'results/c018_topology/T004/reviews/R1/',frozen_sources_modified:false,
 ready_to_return_normally:true,root_goal_pause_performed:false,FINAL_READY_written:false,
 operational_failures:[{action:'Initial own Python read-helper invocation',exit_code:1,output:'none',resolved_by:'Existing Node runtime; no install; no mathematical result from failed invocation'}]
});
const list=[];
function walk(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isSymbolicLink())throw Error('unexpected link');if(e.isDirectory())walk(p);else if(e.isFile()&&e.name!=='CHECKSUMS.sha256'){list.push([path.relative(root,p).replaceAll('\\','/'),H(fs.readFileSync(p))]);}}}
walk(root);list.sort((a,b)=>a[0].localeCompare(b[0]));fs.writeFileSync(path.join(root,'CHECKSUMS.sha256'),list.map(([p,h])=>h+'  '+p).join('\n')+'\n');
console.log(JSON.stringify({review_complete:true,terminal_verdict:'CHECKPOINT',manifest_sha256:expected,manifest_entries:entries.length,semantic_read_count:records.filter(x=>x.inspection!=='integrity_only_not_a_proof_premise').length,report_sha256:H(Buffer.from(rb,'utf8')),owned_pending_requests:0,deliverables:list.map(x=>x[0])},null,2));

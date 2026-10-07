'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert');
const R2=path.resolve(__dirname,'..'),T003=path.resolve(R2,'../..');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(path.join(R2,p));
const put=(p,b)=>fs.writeFileSync(path.join(R2,p),b,{flag:'wx'});
const json=(p,v)=>put(p,JSON.stringify(v,null,2)+'\n');
const info=p=>{const b=read(p);return {path:p,bytes:b.length,sha256:sha(b)};};
const evidence=JSON.parse(read('submission02_audit/DIFF_EVIDENCE.json'));
for(const [packet,inv] of [['submission01_equator',evidence.old_inventory],['submission02_equator',evidence.new_inventory]])
 for(const f of inv){const b=fs.readFileSync(path.join(T003,packet,f.path));assert.strictEqual(b.length,f.bytes);assert.strictEqual(sha(b),f.sha256);}
for(const f of evidence.original_reviewer_evidence_verified)assert.strictEqual(sha(read(f.path)),f.sha256);
assert.strictEqual(sha(read('CHECKSUMS.sha256')),evidence.original_R2_checksums_sha256);
assert.strictEqual(read('submission02_audit/check_stderr.txt').length,0);
const returned=JSON.parse(read('submission02_audit/check_stdout.txt'));
assert.strictEqual(returned.complete_byte_audit,'completed');
const runtime={utc:new Date().toISOString(),role:'R2',same_context:true,new_role:false,RH_MODE:'RETHLAS_ONLY',
 requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend_execution_identity:'UNKNOWN',
 returned_requests:[{operation:'node submission02_audit/check_revision.cjs',exit_code:0,status:'returned',
  result:'complete packet byte audit; four proof edits; two exact fence payloads; original evidence intact'}],
 arithmetic_reruns:[],owned_computation_sessions_pending:[],owned_processes_pending:[],
 owned_model_requests_pending:[],owned_helpers:[],owned_reviewers:[],owned_verifier_requests:[],owned_service_requests:[],
 new_errors:[],new_repairs:[],original_records:'unchanged; all 59 bound files and original checksum manifest reverified',
 external_provenance_access:'none; separate HTML existence not authenticated',root_runtime:'not inspected or modified'};
json('RUNTIME_SUBMISSION02.json',runtime);
const selected=[
 'ADDENDUM_SUBMISSION02.md','RUNTIME_SUBMISSION02.json','submission02_audit/check_revision.cjs',
 'submission02_audit/DIFF_EVIDENCE.json','submission02_audit/COMPLETE_EDIT_SUMMARY.txt',
 'submission02_audit/check_stdout.txt','submission02_audit/check_stderr.txt'
];
json('BINDING_SUBMISSION02.json',{
 role:'R2',same_nonauthor_context:true,packet:'submission02_equator',
 statement_sha256:evidence.statement_sha256,proof_sha256:evidence.proof_sha256,
 old_statement_sha256:evidence.statement_sha256,old_proof_sha256:evidence.old_proof_sha256,
 packet_binding_sha256:evidence.new_inventory.find(x=>x.path==='BINDING.json').sha256,
 revision_diff_sha256:evidence.revision_diff_sha256,
 exact_whitelist_forward_and_inverse_reconstruction:true,number_of_proof_edits:4,
 literal_statement_proof_equivalent:true,embedded_statement_exact_bytes:true,
 code_fences_exact_executable_bytes:evidence.code_fences,
 changed_mathematical_hypotheses:false,changed_quantifiers:false,changed_claim:false,
 changed_carrying_dependencies:false,changed_mathematical_proof_steps:false,changed_executable:false,
 first_unsupported_mathematical_implication:null,reviewer_added_carrying_mathematics:[],
 provenance_qualification:'Separate HTML retention assertion not independently verified; outside scope and not a mathematical premise.',
 independent_reconstruction_applies_to_new_bytes:true,
 basis:'Revised proof reread; full forward/inverse byte diff checked; exact unchanged code, mathematical support and prior independent evidence rehashed.',
 review_terminal_verdict:'PROVED',scope:'complete fixed K=40 source-specific statement and its stated corollaries only',
 service_request:'none',arithmetic_rerun:false,
 original_reviewer_report:info('REVIEW.md'),original_reviewer_binding:info('BINDING.json'),
 original_reviewer_checksums:info('CHECKSUMS.sha256'),
 preserved_arithmetic_evidence:[
  info('reproduction_01/raw/original_reassembled.jsonl'),info('reproduction_01/raw/rerun_certificate.jsonl'),
  info('reproduction_01/raw/independent_dyadic.jsonl')],
 addendum_evidence:selected.map(info),
 archive_manifest:'ARCHIVE_TEXT_MANIFEST_SUBMISSION02.json',checksums:'CHECKSUMS_SUBMISSION02.sha256',
 pending_status_file:'RUNTIME_SUBMISSION02.json'});
function list(dir,rel){let a=[];for(const d of fs.readdirSync(dir,{withFileTypes:true}).sort((x,y)=>x.name.localeCompare(y.name))){
 const p=rel+'/'+d.name;if(d.name==='archive_text')continue;
 if(d.isDirectory())a.push(...list(path.join(dir,d.name),p));else a.push(p);}return a;}
const newFiles=['ADDENDUM_SUBMISSION02.md','BINDING_SUBMISSION02.json','RUNTIME_SUBMISSION02.json',...list(__dirname,'submission02_audit')];
fs.mkdirSync(path.join(__dirname,'archive_text'));
const aliases=[];
for(const p of newFiles){const b=read(p);assert(b.length<1000000);const alias='submission02_audit/archive_text/'+p.replaceAll('/','__')+'.txt';put(alias,b);
 assert(read(alias).equals(b));aliases.push({original_path:p,original_bytes:b.length,original_sha256:sha(b),concat_order:[alias],
  parts:[{path:alias,bytes:b.length,sha256:sha(b),start_byte:0,end_byte_exclusive:b.length}],reassembled_sha256:sha(b)});}
json('ARCHIVE_TEXT_MANIFEST_SUBMISSION02.json',{format:'byte-exact .txt aliases; each below 1000000 bytes; concatenate in stated order without separators',entries:aliases});
const checks=[...newFiles,'ARCHIVE_TEXT_MANIFEST_SUBMISSION02.json',...aliases.flatMap(x=>x.concat_order)].sort();
put('CHECKSUMS_SUBMISSION02.sha256',checks.map(p=>sha(read(p))+'  '+p).join('\n')+'\n');
for(const f of evidence.original_reviewer_evidence_verified)assert.strictEqual(sha(read(f.path)),f.sha256);
assert.strictEqual(sha(read('CHECKSUMS.sha256')),evidence.original_R2_checksums_sha256);
console.log(JSON.stringify({saved:true,statement_sha256:evidence.statement_sha256,proof_sha256:evidence.proof_sha256,
 addendum_sha256:sha(read('ADDENDUM_SUBMISSION02.md')),binding_sha256:sha(read('BINDING_SUBMISSION02.json')),
 new_bound_files:checks.length,original_59_files_and_manifest_unchanged:true,pending_owned_processes:0}));

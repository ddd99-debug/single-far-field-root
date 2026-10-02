'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert');
const R2=path.resolve(__dirname,'..'),PKT=path.resolve(R2,'../../submission01_equator');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(path.join(R2,p));
const put=(p,b)=>fs.writeFileSync(path.join(R2,p),b,{flag:'wx'});
const json=(p,o)=>put(p,JSON.stringify(o,null,2)+'\n');
function info(p){const b=read(p);return {path:p,bytes:b.length,sha256:sha(b)};}
const input=JSON.parse(read('reproduction_01/INPUT_CHECK.json'));
const packetBinding=JSON.parse(fs.readFileSync(path.join(PKT,'BINDING.json')));
for(const f of packetBinding.files){const b=fs.readFileSync(path.join(PKT,f.path));assert.strictEqual(b.length,f.bytes);assert.strictEqual(sha(b),f.sha256);}
const statement=fs.readFileSync(path.join(PKT,'STATEMENT.md'));
const proof=fs.readFileSync(path.join(PKT,'PROOF.md'));
const clean=s=>s.replace(/\r\n/g,'\n').replace(/\n+$/,'');
const embed=proof.toString().replace(/\r\n/g,'\n').split('### Statement\n\n')[1].split('\n### Proof')[0];
assert.strictEqual(clean(embed),clean(statement.toString()));
const comparison=JSON.parse(read('reproduction_01/MATHEMATICAL_COMPARISON.json'));
const getLast=p=>JSON.parse(read(p).toString().trim().split('\n').at(-1));
const independent=getLast('reproduction_01/raw/independent_dyadic.jsonl');
assert.strictEqual(independent.finished,true);assert.strictEqual(independent.cells,1221);
assert.strictEqual(getLast('reproduction_01/raw/rerun_certificate.jsonl').finished,true);
assert.strictEqual(read('reproduction_01/raw/rerun_stderr.txt').length,0);
assert.strictEqual(read('reproduction_01/raw/coverage_stderr.txt').length,0);
assert.strictEqual(read('reproduction_01/raw/independent_stderr.txt').length,0);
const status={utc:new Date().toISOString(),role:'R2',RH_MODE:'RETHLAS_ONLY',
 requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend_execution_identity:'UNKNOWN',
 assigned_context:'fresh NONAUTHOR; fork none',
 returned_requests:[
  {operation:'python --version',exit_code:1,output:'',status:'returned; unavailable for this attempt'},
  {operation:'python setup_binding.py',exit_code:1,output:'',status:'returned; no artifacts from Python'},
  {operation:'node setup_binding.cjs',exit_code:1,status:'returned; reviewer CRLF assumption error preserved'},
  {operation:'copied equator_certificate.cjs with explicit fresh output path',exit_code:0,status:'returned'},
  {operation:'node setup_binding_v2.cjs',exit_code:0,status:'returned'},
  {operation:'copied check_coverage.cjs on new output',exit_code:0,status:'returned'},
  {operation:'independent_dyadic_audit.cjs',exec_session_id:79667,exit_code:0,status:'joined and returned'}
 ],
 owned_computation_sessions_pending:[],owned_processes_pending:[],owned_model_requests_pending:[],
 owned_verifier_requests:[],owned_service_requests:[],owned_helpers:[],owned_reviewers:[],
 memory_actions:[],root_owned_runtime:'not inspected or modified',
 mathematical_reconstruction:'complete; no unsupported implication identified',
 proof_or_input_edits:[],review_harness_errors:'preserved; repaired in separately named helper version',
 pause_or_goal_actions:[],scope:'safe return of R2 role only; no assertion about another role'};
json('RUNTIME_STATUS.json',status);
const evidence=[
 'REVIEW.md','EXPOSURE.md','ISSUES_TO_LEAD.md','RUNTIME_STATUS.json',
 'reproduction_01/INPUT_CHECK.json','reproduction_01/MATHEMATICAL_COMPARISON.json',
 'reproduction_01/code/equator_certificate.cjs','reproduction_01/code/check_coverage.cjs',
 'reproduction_01/independent_dyadic_audit.cjs',
 'reproduction_01/raw/original_reassembled.jsonl','reproduction_01/raw/rerun_certificate.jsonl',
 'reproduction_01/raw/independent_dyadic.jsonl','reproduction_01/raw/coverage_stdout.txt',
 'reproduction_01/raw/runtime_events.txt',
 'reproduction_01/raw/setup_attempts.txt','reproduction_01/raw/setup_binding_v1_error.txt'
].map(info);
json('BINDING.json',{
 role:'R2',object:'submission01_equator; complete fixed K=40 theorem',
 frozen_statement_sha256:sha(statement),frozen_proof_sha256:sha(proof),
 original_log_sha256:input.original_reassembled_sha256,original_log_bytes:input.original_reassembled_bytes,
 copied_source_bindings:input.code_copies,rerun_log_sha256:comparison.rerun_sha256,
 mathematical_rows_equal_excluding_only_top_level_utc:true,
 embedded_statement_equal_after_only_line_endings_and_trailing_newlines:true,
 literal_statement_proof_equivalent:true,first_unsupported_implication:null,
 review_terminal_verdict:'PROVED',review_scope:'only exact frozen source-specific statement, including both corollaries',
 root_adjudication:'not performed',verifier_service:'no request issued by R2',
 reviewer_added_carrying_mathematics:[],independent_evidence:'separate arithmetic recomputation of existing inequalities',
 runtime_status_file:'RUNTIME_STATUS.json',exposure_file:'EXPOSURE.md',
 packet_hashes_rechecked_at_closeout:true,evidence,
 archive_manifest:'ARCHIVE_TEXT_MANIFEST.json',checksum_file:'CHECKSUMS.sha256'});
// Deterministic, byte-preserving .txt aliases, preferring complete lines at <=900000 bytes.
// Aliases and their manifest are excluded from input enumeration to avoid recursion.
function files(dir,rel=''){let out=[];for(const d of fs.readdirSync(dir,{withFileTypes:true}).sort((a,b)=>a.name.localeCompare(b.name))){
 const p=rel?rel+'/'+d.name:d.name;
 if(p==='reproduction_01/archive_text'||p==='ARCHIVE_TEXT_MANIFEST.json'||p==='CHECKSUMS.sha256')continue;
 if(d.isDirectory())out.push(...files(path.join(dir,d.name),p));else if(d.isFile())out.push(p);
}return out;}
const originals=files(R2),entries=[];
for(const p of originals){
 const b=read(p),prefix=p.replaceAll('/','__'),parts=[];
 let start=0,index=0;
 do{
  let end=Math.min(start+900000,b.length);
  if(end<b.length){const nl=b.lastIndexOf(10,end-1);if(nl>=start)end=nl+1;}
  const part=b.subarray(start,end),name='reproduction_01/archive_text/'+prefix+
   (b.length>900000?'.part'+String(++index).padStart(3,'0'):'')+'.txt';
  put(name,part);parts.push({path:name,bytes:part.length,sha256:sha(part),start_byte:start,end_byte_exclusive:end});
  start=end;
 }while(start<b.length);
 const joined=Buffer.concat(parts.map(p=>read(p.path)));assert(joined.equals(b));
 assert(parts.every(p=>p.bytes<1000000));
 entries.push({original_path:p,original_bytes:b.length,original_sha256:sha(b),
  concat_order:parts.map(p=>p.path),parts,reassembled_sha256:sha(joined)});
}
json('ARCHIVE_TEXT_MANIFEST.json',{format:'exact original bytes; concatenate concat_order without separators',
 split_rule:'up to 900000 bytes; last LF at or before limit when available; no encoding/newline conversion',
 maximum_part_bytes:900000,entries});
function allFiles(dir,rel=''){let a=[];for(const d of fs.readdirSync(dir,{withFileTypes:true})){const p=rel?rel+'/'+d.name:d.name;
 if(d.isDirectory())a.push(...allFiles(path.join(dir,d.name),p));else if(d.isFile()&&p!=='CHECKSUMS.sha256')a.push(p);}return a;}
const bound=allFiles(R2).sort();
put('CHECKSUMS.sha256',bound.map(p=>sha(read(p))+'  '+p).join('\n')+'\n');
console.log(JSON.stringify({saved:true,role:'R2',review_sha256:sha(read('REVIEW.md')),
 binding_sha256:sha(read('BINDING.json')),checksum_sha256:sha(read('CHECKSUMS.sha256')),
 original_files_aliased:originals.length,all_bound_files:bound.length,pending_owned_processes:0,
 statement_sha256:sha(statement),proof_sha256:sha(proof)}));

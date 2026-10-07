'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const own=__dirname,packet=path.join(process.cwd(),'results/c018_topology/T003/submission01_equator');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex'),write=(p,b)=>fs.writeFileSync(path.join(own,p),b,{flag:'wx'});
const stamp=new Date().toISOString();
const packetBinding=JSON.parse(fs.readFileSync(path.join(packet,'BINDING.json')));
for(const f of packetBinding.files){const b=fs.readFileSync(path.join(packet,f.path));if(sha(b)!==f.sha256||b.length!==f.bytes)throw Error('frozen input changed '+f.path);}
write('EXACT_STATEMENT.md',fs.readFileSync(path.join(packet,'STATEMENT.md')));
fs.appendFileSync(path.join(own,'REVIEW.md'),'\nThe full original statement, including the complete displayed source series, is also preserved byte-for-byte in EXACT_STATEMENT.md under the statement hash above. No normalization or line-ending change was applied to that copy.\n');
write('ERRORS_AND_REPAIRS.jsonl',[
 {role:'R1',event:'runtime_probe',command:'python --version',exit_code:1,output:'',repair:'Used already available Node v24.21.0; no installation or configuration change.'},
 {role:'R1',event:'nonmutating_patch_rejected',target:'REVIEW.md',message:'apply_patch verification failed: failed to find expected line and uses the displayed full',effect:'No bytes changed.',repair:'Read the relevant R1 paragraph; preserved the full literal statement as a separately hash-bound EXACT_STATEMENT.md and appended a pointer to REVIEW.md.'},
 {role:'R1',event:'inline_byte_comparison',result:'Each proof fence has one additional terminal newline; actual copied sources match all advertised hashes.',repair:'No frozen-file repair. Reported documentation observation only.'}
 ].map(x=>JSON.stringify({...x,recorded_utc:stamp})).join('\n')+'\n');
const status={role:'R1',rh_mode:'RETHLAS_ONLY',recorded_utc:stamp,review_complete:true,requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend_execution_identity:'UNKNOWN',fork:'none requested',owned_processes_pending:[],owned_requests_pending:[],owned_agents:[],returned:[{operation:'setup_reproduction.cjs',exit_code:0},{operation:'copied equator_certificate.cjs with explicit new output',exit_code:0},{operation:'copied check_coverage.cjs',exit_code:0},{operation:'independent_check.cjs',exec_session_id:76433,joined:true,exit_code:0},{operation:'compare_enclosures.cjs',exit_code:0}],failed_probe:{operation:'python --version',exit_code:1,needed:false},verifier_service_requests:[],model_helper_requests:[],memory_operations:[],goal_git_service_actions:[],frozen_packet_write_operations:[],safe_to_return_to_lead:true,finalization_note:'This file is written by a synchronous evidence-only finalizer; completion of that tool call must be observed before returning.'};
write('RUNTIME_STATUS.json',JSON.stringify(status,null,2)+'\n');
write('STATE_DELTA.json',JSON.stringify({role:'R1',root_owned_state_edited:false,mathematical_scope:'exact frozen K40 theorem only',terminal_verdict:'PROVED',first_unsupported_implication:null,reviewer_added_carrying_mathematics:false,verification_service:'NOT_REQUESTED_BY_REVIEWER',pending_requests:[],safe_to_return:true},null,2)+'\n');
const walk=(d,prefix='')=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name),prefix+e.name+'/'):[prefix+e.name]).sort();
const inputs=walk(own).filter(p=>!p.startsWith('archive_text/')&&!['BINDING.json','CHECKSUMS.sha256','ARCHIVE_TEXT_MANIFEST.json'].includes(p));
fs.mkdirSync(path.join(own,'archive_text'));
const entries=[];
for(const rel of inputs){
 const b=fs.readFileSync(path.join(own,rel));
 if(rel.endsWith('.txt')){entries.push({original_path:rel,bytes:b.length,sha256:sha(b),already_exact_txt:true,concat_order:[rel],parts:[{path:rel,start_byte:0,end_byte_exclusive:b.length,bytes:b.length,sha256:sha(b)}]});continue;}
 let start=0,index=1,parts=[];
 while(start<b.length){let end=Math.min(start+900000,b.length);if(end<b.length){const newline=b.lastIndexOf(10,end-1);if(newline>=start)end=newline+1;}const part=b.subarray(start,end),name='archive_text/'+rel.replaceAll('/','__')+'.part'+String(index).padStart(3,'0')+'.txt';write(name,part);parts.push({path:name,start_byte:start,end_byte_exclusive:end,bytes:part.length,sha256:sha(part)});start=end;index++;}
 if(b.length===0){const name='archive_text/'+rel.replaceAll('/','__')+'.txt';write(name,b);parts.push({path:name,start_byte:0,end_byte_exclusive:0,bytes:0,sha256:sha(b)});}
 const assembled=Buffer.concat(parts.map(p=>fs.readFileSync(path.join(own,p.path))));if(!assembled.equals(b)||parts.some(p=>p.bytes>=1000000))throw Error('alias failure '+rel);
 entries.push({original_path:rel,bytes:b.length,sha256:sha(b),concat_order:parts.map(p=>p.path),parts,reassembled_sha256:sha(assembled)});
}
write('ARCHIVE_TEXT_MANIFEST.json',JSON.stringify({format:'exact byte aliases; concatenate specified order without separators',maximum_part_bytes:900000,split_rule:'take at most 900000 bytes, end at last LF before limit when present',entries},null,2)+'\n');
const evidence=walk(own).filter(p=>p!=='BINDING.json'&&p!=='CHECKSUMS.sha256').map(p=>{const b=fs.readFileSync(path.join(own,p));return {path:p,bytes:b.length,sha256:sha(b)};});
const report=fs.readFileSync(path.join(own,'REVIEW.md'));
write('BINDING.json',JSON.stringify({role:'R1',rh_mode:'RETHLAS_ONLY',bound_utc:stamp,verdict:'PROVED',scope:'complete literal frozen K=40 theorem and stated corollaries only',statement_sha256:packetBinding.statement_sha256,proof_sha256:packetBinding.proof_sha256,review_sha256:sha(report),packet_binding_sha256:sha(fs.readFileSync(path.join(packet,'BINDING.json'))),fresh_certificate_sha256:sha(fs.readFileSync(path.join(own,'reproduction01/fresh_certificate.jsonl'))),independent_log_sha256:sha(fs.readFileSync(path.join(own,'reproduction01/independent_cells.jsonl'))),reviewer_added_carrying_mathematics:false,first_unsupported_implication:null,requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend_execution_identity:'UNKNOWN',owned_requests_pending:[],files:evidence},null,2)+'\n');
const checks=walk(own).filter(p=>p!=='CHECKSUMS.sha256').map(p=>sha(fs.readFileSync(path.join(own,p)))+'  '+p).join('\n')+'\n';
write('CHECKSUMS.sha256',checks);
console.log(JSON.stringify({finalized_utc:stamp,review_sha256:sha(report),binding_sha256:sha(fs.readFileSync(path.join(own,'BINDING.json'))),evidence_file_count:evidence.length,alias_entries:entries.length,aliased_bytes:entries.reduce((s,e)=>s+e.bytes,0),frozen_files_rechecked:packetBinding.files.length,pending_requests:[],finalizer_finished:true}));

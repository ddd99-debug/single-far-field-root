'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const own=__dirname,r2=path.dirname(own),base=path.resolve(r2,'../../evidence');
const roots={submission01_shifted:path.join(base,'submission01_shifted'),submission02_shifted:path.join(base,'submission02_shifted'),R2_original:r2};
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const reads=JSON.parse(fs.readFileSync(path.join(own,'READ_HASHES_V2.json')));
for(const f of reads.files){assert(roots[f.root]);const abs=path.resolve(roots[f.root],f.path);assert(abs.startsWith(roots[f.root]+path.sep));const bytes=fs.readFileSync(abs);assert.equal(bytes.length,f.bytes);assert.equal(hash(bytes),f.sha256,'input changed: '+f.root+'/'+f.path);}
const names=fs.readdirSync(own).filter(f=>!['BINDING_V2.json','CHECKSUMS_V2.sha256'].includes(f)).sort();
const files=names.map(f=>{const abs=path.join(own,f);assert(fs.statSync(abs).isFile());const b=fs.readFileSync(abs);return{path:f,bytes:b.length,sha256:hash(b)};});
const binding={role:'NONAUTHOR_R2',RH_MODE:'AUDIT_RH',requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend:'UNKNOWN',fork:'none',terminal_verdict:'PROVED',reviewed_packet:'results/c018_topology/T002/evidence/submission02_shifted',statement_sha256:'b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d',proof_sha256:'e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841',request_sha256:'c3e800205f5d52438403459fabf31b57f380883384d3139bf9ab96e84a837049',scope:'corrected complete submitted statement/proof and used dependencies; not literal certification of superseded historical source wording or a general CB/SC solution',metadata_exposure:true,metadata_exposure_source:'Required REPAIR_DIFF.json and REPAIR_DIFF.md include lead metadata giving original reviewer disposition labels.',blind_to_prior_verdict_metadata:false,original_independent_reconstruction_preceded_metadata_disclosure:true,other_reviewer_report_or_directory_consulted:false,disposition_labels_used_as_evidence:false,shared_memory_search:false,verifier_called:false,other_model_calls:false,all_read_input_bytes_unchanged:true,original_R2_report_binding_checksums_and_all_bound_files_unchanged:true,complete_diff_verified:true,independent_universal_algebra_reexecuted:true,first_unsupported_implication:'none in the corrected scoped object',pending_owned_requests:[],sealed_at_utc:new Date().toISOString(),files};
fs.writeFileSync(path.join(own,'BINDING_V2.json'),JSON.stringify(binding,null,2)+'\n',{flag:'wx'});
const bb=fs.readFileSync(path.join(own,'BINDING_V2.json'));
const checksumEntries=[...files,{path:'BINDING_V2.json',sha256:hash(bb)}].sort((a,b)=>a.path.localeCompare(b.path));
const text=checksumEntries.map(f=>f.sha256+'  '+f.path).join('\n')+'\n';
fs.writeFileSync(path.join(own,'CHECKSUMS_V2.sha256'),text,{flag:'wx'});
for(const f of checksumEntries)assert.equal(hash(fs.readFileSync(path.join(own,f.path))),f.sha256);
console.log(JSON.stringify({sealed_at_utc:binding.sealed_at_utc,addendum_sha256:files.find(f=>f.path==='ADDENDUM_V2.md').sha256,binding_v2_sha256:hash(bb),checksums_v2_sha256:hash(Buffer.from(text)),bound_file_count:files.length,all_input_and_output_hashes_verified:true,original_R2_unchanged:true,pending_owned_requests:[]},null,2));

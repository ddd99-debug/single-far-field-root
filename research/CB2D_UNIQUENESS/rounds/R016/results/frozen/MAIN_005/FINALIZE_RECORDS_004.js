// MAIN004 local ledger/integrity finalizer. No network, native-memory, or model calls.
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(), out='results/cb2d/CB2D-R001-20261016';
const packet='input/inbox/MAIN_FOURTH_INPUT';
const utc=new Date().toISOString();
function inside(p){const r=path.resolve(root,p);if(r!==root&&!r.startsWith(root+path.sep))throw Error('outside workspace');return r;}
function bytes(p){return fs.readFileSync(inside(p));}
function hash(p){return crypto.createHash('sha256').update(bytes(p)).digest('hex');}
function json(p){return JSON.parse(bytes(p).toString('utf8').replace(/^\uFEFF/,''));}
function write(name,obj){const p=out+'/'+name;fs.writeFileSync(inside(p),JSON.stringify(obj,null,2)+'\n',{encoding:'utf8',flag:'wx'});}
const reads=[];
function add(p,scope,use,extra={}){reads.push({path:p,sha256:hash(p),bytes:bytes(p).length,scope,use,new_full_read_this_stage:scope==='FULL',independent_acceptance_conferred:false,...extra});}
const c=packet+'/C_003/';
for(const name of ['PERSONAL_CONSTRUCTION_003.md','ARITHMETIC_DERIVATION_003.md'])add(c+name,'FULL','Complete new source/event and arithmetic argument; reconstructed analytic and final-budget join, pending separate R005.');
const codes={
 'dd_source_003.js':'Twofold operations, exact-word arithmetic and elementary series.',
 'source_certificate_attempt_003.js':'Full geometry/source/logarithmic split, residual transform and derivative; read only, no full kernel rerun.',
 'final_enclosure_003.js':'Complete final continuum/arithmetic/degree interval join.',
 'finite_enclosures_003.js':'Exact finite coefficient sums, polynomial and source approximant bounds.',
 'exact_constants_003.js':'Exact rational interval constants and at-one special-function series.',
 'round_majorants_003.js':'Local operation/special-function absolute budgets.',
 'full_round_budget_003.js':'Complete positive arithmetic majorant graph, geometry and transforms.',
 'analytic_budget_003.js':'Fourier/log product-rule/Chebyshev and derivative tails.',
 'arithmetic_range_audit_003.js':'Complete pair-range audit source; no 39-million-pair rerun.',
 'arithmetic_angle_audit_003.js':'Actual angle-reduction audit source; saved outcome inspected, no fresh full audit run.'
};for(const [name,use]of Object.entries(codes))add(c+name,'FULL',use);
for(const name of ['final_enclosure_output_003.json','full_round_budget_output_003.json','arithmetic_angle_audit_output_003.json','FAILURES_AND_SCOPE_003.md','RESULT_003.md','READ_LEDGER_003.json'])add(c+name,'FULL','Complete displayed final object/scope; author evidence remains distinct from independent reconstruction.');
for(const name of ['finite_enclosures_output_003.json','analytic_budget_output_003.json','round_majorants_output_003.json','exact_constants_output_003.json','arithmetic_range_audit_output_003.json'])add(c+name,'FULL_DATA_PARSE','All JSON parsed by own exact-budget check; relevant final values compared. Not a claimed human line-by-line proof read or re-execution of its source calculation.');
add(c+'source_seed_N256_T7_003.json','FULL_DATA_PARSE','Entire exact dyadic approximant parsed; all coefficient words inspected computationally; not a seed-solver replay.');
add(c+'source_residual_N1280_T24_003.json','FULL_DATA_PARSE','Entire 12MB residual arrays parsed and all finite coefficient sums recomputed. NOT a new full forward/kernel execution.');
const r3=packet+'/R_003/R003/',r4=packet+'/R_004/R004/';
for(const name of ['TARGETED_REVIEW_003.md','FIRST_REPORT_003.md','FAILURES_AND_SCOPE_003.md','R002_PROVENANCE_CLARIFICATION_003.md','POST_FREEZE_CHALLENGES_003.md','RESULT.md','REVIEWER_AUTHORED_NOTES_003.md','READ_LEDGER_003.json'])add(r3+name,'FULL','Actual R003 reconstruction/scope/provenance and reviewer additions. Targeted review read completely in recovered nontruncated chunks; no historical reading invented.');
for(const name of ['TARGETED_REVIEW_004.md','FIRST_REPORT_004.md','FAILURES_AND_SCOPE_004.md','REVIEWER_AUTHORED_CW_SPECIALIZATION_004.md','RESULT.md','READ_LEDGER_004.json'])add(r4+name,'FULL','Actual R004 complete scope. MAIN003 family exclusion supported; ordinary inverse qualification and later reviewer-authored specialization kept separate.');
for(const name of ['COORDINATOR_SOURCE_FLOOR_012.md','coordinator_source_floor_012.py','COORDINATOR_SOURCE_FLOOR_012.json','COORDINATOR_DIRECT_INVERSE_ADDENDUM_013.md','COORDINATOR_CONFLUENCE_003.md'])add(packet+'/'+name,'FULL','Author input fully read. 012 reconstructed with own supporting H0 proof; 013 not substituted into C003. Coordinator script not executed.');
for(const role of ['C_003','R_003','R_004'])add(packet+'/'+role+'/FROZEN_MANIFEST.json','FULL_METADATA_PARSE','Complete manifest parsed and every listed file hashed; 288 entries match. Listing/acquisition alone is not body reading.');
add('input/RUN_CLOCK.json','FULL','Immutable clock re-read in current stage; no control action.');
const old1=json(out+'/READ_LEDGER_001.json'),old3=json(out+'/READ_LEDGER_003.json');
for(const p of ['AGENTS.md','data/cb2d/CB2D-R001-20261016.md','input/USER_REQUEST.md','input/TASK.md','input/MATH_START.md','input/SOURCE_MAP.json','input/MANIFEST.json','input/PROJECT_BINDING.json']){
 const old=old1.records.find(x=>x.path===p);if(!old||old.sha256!==hash(p))throw Error('prior identity mismatch '+p);
 add(p,'PRIOR_FULL_READ_REUSED_HASH_CHECKED','Prior full read in READ_LEDGER_001 reused, no new full reading claimed.',{prior_ledger:out+'/READ_LEDGER_001.json',prior_sha256:old.sha256});
}
const binding=json(out+'/INPUT_BINDING_004.json');
for(const r of binding.reused_proofs){if(hash(r.path)!==r.expected)throw Error('reuse mismatch');add(r.path,'PRIOR_FULL_READ_REUSED_HASH_CHECKED','Prior complete author/read-stage proof reused at exact hash; MAIN002/003 authored/re-read in their stages and C002/P002 full reads documented in READ_LEDGER_003.',{prior_ledger:out+'/READ_LEDGER_003.json',prior_sha256:r.expected});}
add(out+'/PERSONAL_DERIVATION_004.md','FULL','Current own proof read back in full after writing; author self-check, not independent acceptance.');
for(const name of ['READ_LEDGER_001.json','READ_LEDGER_002.json','READ_LEDGER_003.json'])add(out+'/'+name,'METADATA_PARSE_AND_TARGETED_EXCERPTS','Prior true reading evidence reused and hashes checked; not a new full read of all historical bodies.');
write('READ_LEDGER_004.json',{
 round:'R016',stage:'MAIN004',recorded_utc:utc,timestamps:'Actual ledger-write time; no per-file timestamps or historical reading are fabricated.',
 workspace:root,records:reads,packet_hash_binding:'INPUT_BINDING_004.json',
 recovered_truncations:'Initial batched R003/R004 text output was truncated. All carrying sections were subsequently retrieved in complete nontruncated chunks. Full scope here refers to their union.',
 computation:'Own CERTIFICATE_JOIN_CHECK_004 executed once successfully. Complete saved data were parsed and exact final budget recomputed; large kernel/range audits were NOT rerun.',
 not_claimed:['R005 supplied/read/accepted','New reading of SCWGS raw web returns or complete external paper','Current reading or acceptance of all R005 C dependencies','Fresh 39-million-pair arithmetic audit','Fresh 1280-by-24 kernel evaluation','Actual source Jacobian enclosure','Any outside-cwd reading','Native memory/search success'],
 skill_scope:'Only workspace-local direct-proving/counterexample instructions previously fully read; current user overrides forbidden memory/search/delegation and unbounded stopping.',
 external_theorem:'No new external theorem imported as an unchecked black box; star identity and H0 ODE bound expanded in current proof.',
 R005:'PENDING_NOT_SUPPLIED_NOT_READ'
});
const preserved=[];
for(const manifest of ['CHECKSUMS.sha256','CHECKSUMS_002.sha256','CHECKSUMS_003.sha256'])for(const line of bytes(out+'/'+manifest).toString('utf8').trim().split(/\r?\n/)){
 const m=line.match(/^([0-9a-f]{64})\s+(.+)$/i);if(!m)throw Error('bad manifest line');const p=out+'/'+m[2];preserved.push({manifest,path:p,expected:m[1],actual:hash(p),match:m[1]===hash(p)});
}
if(preserved.some(x=>!x.match))throw Error('old bytes changed');
write('PRIOR_STAGE_PRESERVATION_004.json',{recorded_utc:utc,entries:preserved.length,all_match:true,records:preserved,scope:'Every file listed in the three prior stage checksum manifests unchanged. No old proof/verdict revised.'});
const check=json(out+'/CERTIFICATE_JOIN_OUTPUT_004.json'),receipt=json(out+'/CERTIFICATE_JOIN_EXEC_RETURN_004.json');
write('VALIDATION_004.json',{
 recorded_utc:utc,packet_entries:binding.new_packet_entries,packet_all_match:binding.new_packet_all_match,
 prior_manifest_entries:preserved.length,prior_all_unchanged:true,own_join_execution_return:receipt,
 source_event_status:'Author certificate reconstructed under explicit arithmetic model, R005 pending; no new independent acceptance',
 failures:[{action:'Initial PowerShell metadata hash listing',outcome:'ParserError: empty pipe element after unparenthesized foreach; exit 1; no filesystem mutation',resolution:'Corrected to @(foreach...) for ordinary allowed metadata query. No approval denial, escalation or sandbox change.'}],
 no_large_kernel_or_range_replay:true,no_memory_or_search:true,no_nested_model:true,no_control_Git_service_operation:true,
 no_terminal_blueprint:true,verdict:'CHECKPOINT',main_proof_sha256:hash(out+'/PERSONAL_DERIVATION_004.md')
});
const files=fs.readdirSync(inside(out)).filter(n=>/_004\.(md|json|js|mmd|log)$/.test(n)).sort();
const checksum=files.map(n=>hash(out+'/'+n)+'  '+n).join('\n')+'\n';
fs.writeFileSync(inside(out+'/CHECKSUMS_004.sha256'),checksum,{encoding:'utf8',flag:'wx'});
console.log(JSON.stringify({recorded_utc:utc,read_records:reads.length,prior_preserved:preserved.length,new_manifest_files:files.length,proof_sha256:hash(out+'/PERSONAL_DERIVATION_004.md'),verdict:'CHECKPOINT'},null,2));

'use strict';
// Provenance/alias packaging only. Never reruns a scattering computation.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const workspace=process.cwd(),root=path.resolve(__dirname,'..');
if(root!==path.resolve(workspace,'results/c018_topology/T004/authors/A'))throw Error('wrong workspace or author path');
const now=new Date().toISOString();
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function owned(rel){const p=path.resolve(root,rel);if(!p.startsWith(root+path.sep))throw Error('outside A');return p;}
function writeNew(rel,content){const p=owned(rel);if(fs.existsSync(p))throw Error('refusing overwrite '+rel);fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,content);}
const first=['RESULT.md','REAL_PAIR_AND_FIELDS.md','SECOND_PHASE_MECHANISM.md','STATEMENT.md','PROOF.md','INITIAL_DERIVATION.md','CHECKPOINT_01.md','code/joint_mfs.js','code/countertests.js','logs/baseline_v1.json','logs/optimization_v1.json','logs/optimization_v1.json.jsonl','logs/resolution_v1.json','logs/flux_v1.json','logs/envelope_v1.json','logs/frozen_fields_and_cost_v1.json','code/exact_geometry_cost.js','logs/exact_geometry_cost_v1.json'];
writeNew('FIRST_PACKET_BINDING.json',JSON.stringify({created_utc:now,meaning:'Current unchanged first-packet bytes, preserved separately from later additions; no mathematical acceptance',files:first.map(rel=>{const b=fs.readFileSync(owned(rel));return {path:rel,bytes:b.length,sha256:sha(b)};})},null,2));
const later=[
 ['INPUT_INCREMENT_C099_003_OPTICAL.json','entire'],['inputs/c099/continuation_089/root_checks/USER_ATTACHMENT.md','entire, especially Appendix A2/A3; earlier historical instructions not followed'],
 ['results/c018_topology/T004/authors/A/downloads/Norris_1502.07366.txt','first150 lines, Section2 conventions; optical statement not imported under its different normalization']
];
const readRecords=later.map(([rel,scope])=>{let p=path.resolve(workspace,rel);if(!p.startsWith(workspace+path.sep))throw Error('external read');let b=fs.readFileSync(p);return {logged_utc:now,role:'A',path:rel,bytes:b.length,sha256:sha(b),read_scope:scope,hash_note:'complete-file hash does not mean complete-file proof read'};});
fs.appendFileSync(owned('READ_LOG.jsonl'),readRecords.map(r=>JSON.stringify(r)).join('\n')+'\n');
writeNew('FINAL_CONTROL_STATE.json',JSON.stringify({observed_utc:now,role:'A',math_work:'finished at researched boundary',author_tool_requests_pending:0,owned_children:0,reviewer_verifier_requests:0,owned_shell_sessions:[{id:52870,last_result:'exit0'},{id:49913,last_result:'exit0'}],upstream_backend:'UNKNOWN',global_goal_runtime:'UNKNOWN; not queried by author',other_role_queues:'UNKNOWN',same_goal_native_from_staged_input:'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',goal_pause_performed:false,git_service_actions:false,return_state:'final chat return follows this packaging; lead may join only after return',automatic_continuation:false},null,2));
function walk(dir){let a=[];for(let entry of fs.readdirSync(dir,{withFileTypes:true})){let p=path.join(dir,entry.name);if(entry.isDirectory())a.push(...walk(p));else a.push(p);}return a;}
const originals=walk(root).filter(p=>!p.includes(path.sep+'mathlog_txt'+path.sep)&&!p.includes(path.sep+'downloads'+path.sep)&&/\.(md|json|jsonl|js|mmd|txt)$/i.test(p)).sort();
const aliases=[];for(let p of originals){let rel=path.relative(root,p).split(path.sep).join('/'),dest='mathlog_txt/'+rel.replaceAll('/','__')+'.txt',b=fs.readFileSync(p);writeNew(dest,b);aliases.push({source:rel,alias:dest,bytes:b.length,sha256:sha(b),exact_byte_copy:true});}
writeNew('mathlog_txt/ALIAS_MANIFEST.json',JSON.stringify({created_utc:now,scope:'all owned mathematical notes, data/jsonl, source code, request/failure records; public source txt already retained in downloads',aliases},null,2));
const checksumLines=walk(root).filter(p=>path.basename(p)!=='CHECKSUMS.sha256').sort().map(p=>sha(fs.readFileSync(p))+'  '+path.relative(root,p).split(path.sep).join('/'));
writeNew('CHECKSUMS.sha256',checksumLines.join('\n')+'\n');
console.log(JSON.stringify({created_utc:now,first_packet_files:first.length,text_aliases:aliases.length,checksum_files:checksumLines.length,final_report_sha256:sha(fs.readFileSync(owned('FINAL_AUTHOR_BOUNDARY.md'))),C089_sha256:readRecords[1].sha256,no_scattering_rerun:true},null,2));

// Current-stage evidence packaging only. No proof/certificate/scattering execution.
const fs=require('fs'), path=require('path'), crypto=require('crypto');
const root=process.cwd(), stage=path.resolve(root,'results/c018_topology/T012');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const local=p=>{const q=path.resolve(root,p);if(!q.startsWith(root+path.sep))throw Error('read outside workspace');return q;};
const write=(p,b)=>{const q=path.resolve(stage,p);if(!q.startsWith(stage+path.sep))throw Error('write outside current stage');fs.mkdirSync(path.dirname(q),{recursive:true});fs.writeFileSync(q,b,{flag:'wx'});return {path:path.relative(root,q).replaceAll('\\','/'),bytes:Buffer.byteLength(b),sha256:sha(b)};};
const source=(rel)=>{const b=fs.readFileSync(local(rel));return {path:rel,bytes:b.length,sha256:sha(b),b};};
const aliasRecords=[];
function parts(name,b,origin,kind){let start=0,i=1,records=[];do{let end=Math.min(start+900000,b.length);if(end<b.length){const nl=b.lastIndexOf(10,end-1);if(nl>start)end=nl+1;}records.push(write('evidence_aliases/'+name+(b.length>900000?'.part'+String(i).padStart(3,'0'):'')+'.txt',b.subarray(start,end)));start=end;i++;}while(start<b.length);aliasRecords.push({kind,origin,concatenated_sha256:sha(b),concatenated_bytes:b.length,parts_in_exact_order:records});}
for(const [name,rel] of [
 ['A_EXACT_TRIAL_FAILED_PYTHON','authors/A/evidence/EXACT_TRIAL_REQUEST_001.json'],
 ['A_EXACT_TRIAL_FAILED_PY','authors/A/evidence/EXACT_TRIAL_REQUEST_002.json'],
 ['A_EXACT_TRIAL_NODE_RETURN','authors/A/evidence/EXACT_TRIAL_REQUEST_003.json'],
 ['P_EXACT_ALGEBRA_FAILED_PYTHON','authors/P/evidence/EXACT_ALGEBRA_REQUEST_OUTPUT.json'],
 ['P_EXACT_ALGEBRA_NODE_RETURN','authors/P/evidence/EXACT_ALGEBRA_NODE_REQUEST_OUTPUT.json'],
 ['N_13_PROPOSITION_ADJUDICATIONS','corpus_gate/PROPOSITION_ADJUDICATIONS.jsonl'],
 ['N_TARGETED_PROPOSITION_ADJUDICATIONS','corpus_gate/TARGETED_PROPOSITION_ADJUDICATIONS_001.jsonl']]){
 const s=source('results/c018_topology/T012/'+rel);parts(name,s.b,{path:s.path,sha256:s.sha256,bytes:s.bytes},'BYTE_EXACT_ALIAS_OF_STAGE_AUTHORED_MATH_OR_ADJUDICATION_RECORD');
}
const reg=source('results/c018_topology/T012/corpus_gate/TARGETED_PROOF_READ_COVERAGE_001.jsonl');
const lines=reg.b.toString('utf8').split(/(?<=\n)/),selected=lines.filter(l=>l.trim()&&JSON.parse(l).read_level!=='INDEX_ONLY');
const counts={};for(const l of lines){if(l.trim()){const r=JSON.parse(l);counts[r.read_level]=(counts[r.read_level]||0)+1;}}
const subset=Buffer.from(selected.join(''),'utf8');
parts('N_ACTUAL_PROOF_READ_RECORDS',subset,{path:reg.path,sha256:reg.sha256,bytes:reg.bytes,selection:'Exact original JSONL lines whose read_level is FULL or PARTIAL; original line order; no semantic or metadata edits',counts},'EXACT_LINE_SELECTION_NOT_WHOLE_REGISTRY_ALIAS');
const err=source('data/c018_topology/T012.refs/CORPUS_PRIORITY_ERRATUM_001.json');
if(err.sha256!=='273e9fc30d64d07f4eb6d5a0dba1c4315c372f113b48bc1ffc7ecb9fdef5e379')throw Error('erratum hash mismatch');
const e=JSON.parse(err.b);write('evidence_aliases/EFFECTIVE_MINIMA_OVERLAY.json',JSON.stringify({source:{path:err.path,sha256:err.sha256},metadata_only:true,records:e.records.map(r=>({blob_oid:r.blob_oid,sha256:r.sha256,effective_minimal_locatable_commits:r.effective_minimal_locatable_commits,effective_order:r.effective_order,source_object_checks:r.source_object_checks})),no_old_bytes_modified:true},null,2)+'\n');
const result={utc:new Date().toISOString(),scope:'Current stage mathematical artifacts only, not raw private/model streams or full public/corpus reads',alias_records:aliasRecords,registry_counts:counts,selected_records:selected.length,reproduction:'Concatenate listed parts in exact order as bytes, then check the full SHA256. Each part is below 1000000 bytes. Source code remains in authors/A and authors/P; scripts were not rerun by packaging.'};
const index=write('evidence_aliases/ALIAS_BINDINGS.json',JSON.stringify(result,null,2)+'\n');
for(const r of aliasRecords){const b=Buffer.concat(r.parts_in_exact_order.map(p=>fs.readFileSync(local(p.path))));if(sha(b)!==r.concatenated_sha256)throw Error('alias readback mismatch');}
console.log(JSON.stringify({operation:'evidence aliases and compact read coverage',alias_groups:aliasRecords.length,selected_records:selected.length,counts,all_alias_readbacks:true,index},null,2));

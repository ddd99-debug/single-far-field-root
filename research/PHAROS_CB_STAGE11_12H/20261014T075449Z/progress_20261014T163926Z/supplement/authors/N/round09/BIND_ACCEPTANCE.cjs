// Administrative byte/content audit only; no mathematical computation.
const fs=require('fs'), crypto=require('crypto'), path=require('path');
const b=__dirname;
const project=path.resolve(b,'../../../../..');
const factId='84ae5203b092dee7', runId='20261014T150000Z_8c7349940780';
const graphPath=path.join(project,'fact_graph/facts',factId+'.md');
const logPath=path.join(project,'verifier/runs',runId,'log.md');
const verdictPath=path.join(project,'verifier/runs',runId,'verification.json');
const read=p=>fs.readFileSync(p);
const json=p=>JSON.parse(read(p).toString('utf8'));
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const rec=p=>{const x=read(p);return {path:p,bytes:x.length,sha256:sha(x)};};
const unwrap=o=>o.structuredContent?o.structuredContent.result:o.result;
const stable=x=>Array.isArray(x)?x.map(stable):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,stable(x[k])])):x;
const eq=(x,y)=>JSON.stringify(stable(x))===JSON.stringify(stable(y));
const trimLF=s=>s.replace(/\n+$/,'');
const trailing=s=>(s.match(/\n*$/)||[''])[0].length;
const strBind=(input,actual)=>({
 input_utf8_bytes:Buffer.byteLength(input),actual_utf8_bytes:Buffer.byteLength(actual),
 input_utf16_code_units:input.length,actual_utf16_code_units:actual.length,
 input_sha256:sha(Buffer.from(input)),actual_sha256:sha(Buffer.from(actual)),
 input_final_lf:trailing(input),actual_final_lf:trailing(actual),
 exact:input===actual,only_final_lf_normalization:trimLF(input)===trimLF(actual),
 removed_final_lf:trailing(input)-trailing(actual)
});
const request=json(path.join(b,'SUBMISSION_REQUEST.json'));
const native=unwrap(json(path.join(b,'native/ACCEPTED_NATIVE_GET.json')));
const receipt=unwrap(json(path.join(b,'NATIVE_TERMINAL_RECEIPT.json')));
const source=unwrap(json(path.join(b,'native/SOURCE_AFTER_GET.json'))).entry;
const sourceBefore=unwrap(json(path.join(b,'SOURCE_GM_READBACK.json'))).entry;
const gmVerification=unwrap(json(path.join(b,'native/VERIFICATION_GM_GET.json'))).entry;
const graph=read(graphPath), gs=graph.toString('utf8'), log=read(logPath), ls=log.toString('utf8');
const verdict=json(verdictPath);
const parserExceptions=[];
function meta(name){const line=gs.split('\n').find(l=>l.startsWith(name+': '));if(!line)throw Error('No graph metadata '+name);return line.slice(name.length+2);}
function section(a,z){const left='\n## '+a+'\n',right='\n## '+z+'\n';const i=gs.indexOf(left),j=gs.indexOf(right,i+left.length);if(i<0||j<0)throw Error('Missing graph section '+a);return gs.slice(i+left.length,j);}
let pred,refs,glossary,statement,proof,intuition,terminal;
try{
 pred=meta('predecessors').slice(1,-1).split(',').map(x=>x.trim()).filter(Boolean);
 refs=JSON.parse(meta('external_refs'));
 glossary=JSON.parse(meta('glossary_introduces'));
 statement=section('statement','proof');proof=section('proof','intuition');
 intuition=gs.slice(gs.indexOf('\n## intuition\n')+'\n## intuition\n'.length);
 terminal=JSON.parse(ls.slice(ls.lastIndexOf('{\n  "verification_report":')));
}catch(e){parserExceptions.push(String(e));}
const checks={
 accepted_true:receipt.accepted===true,
 nonempty_exact_id:receipt.fact_id===factId && native.fact_id===factId && meta('fact_id')===factId,
 no_write_error:!Object.hasOwn(receipt,'write_error'),
 correct:verdict.verdict==='correct',
 no_critical_errors:Array.isArray(verdict.verification_report.critical_errors)&&verdict.verification_report.critical_errors.length===0,
 no_gaps:Array.isArray(verdict.verification_report.gaps)&&verdict.verification_report.gaps.length===0,
 terminal_verdict_matches_file:eq(terminal,verdict),
 graph_write_present:graph.length>0,
 statement_native:strBind(request.statement,native.statement).only_final_lf_normalization,
 proof_native:strBind(request.proof,native.proof).only_final_lf_normalization,
 statement_graph:statement!==undefined && trimLF(statement)===trimLF(request.statement),
 proof_graph:proof!==undefined && trimLF(proof)===trimLF(request.proof),
 native_graph_statement:statement!==undefined && trimLF(statement)===native.statement,
 native_graph_proof:proof!==undefined && trimLF(proof)===native.proof,
 graph_intuition:intuition!==undefined&&trimLF(intuition)===trimLF(request.intuition),
 native_predecessors:eq(native.predecessors,request.predecessors),
 graph_predecessors:eq(pred,request.predecessors),
 graph_external_refs:eq(refs,request.external_refs),
 native_glossary:eq(native.glossary_introduces,request.glossary_introduces),
 graph_glossary:eq(glossary,request.glossary_introduces),
 source_id:source.id===request.source_id,
 source_evidence_unchanged:source.evidence===sourceBefore.evidence,
 source_contains_whole_statement:source.evidence.includes(request.statement),
 source_contains_whole_proof:source.evidence.includes(request.proof),
 log_contains_exact_whole_statement:ls.includes(request.statement),
 log_contains_exact_whole_proof:ls.includes(request.proof),
 log_contains_run_id:ls.includes('Run_id: '+runId),
 verification_gm_fact:gmVerification.fact_id===factId,
 verification_gm_correct:gmVerification.evidence==='verdict: correct',
 original_statement_retained:read(path.join(b,'STATEMENT.md')).equals(read(path.join(b,'../round08/STATEMENT.md'))),
 original_proof_retained:read(path.join(b,'PROOF_N08_UNCHANGED.md')).equals(read(path.join(b,'../round08/PROOF.md'))),
 proof_exact_original_prefix:read(path.join(b,'PROOF.md')).subarray(0,read(path.join(b,'PROOF_N08_UNCHANGED.md')).length).equals(read(path.join(b,'PROOF_N08_UNCHANGED.md'))),
 no_parser_exceptions:parserExceptions.length===0
};
const archive=[
 [graphPath,path.join(b,'native/ACCEPTED_GRAPH.md')],
 [logPath,path.join(b,'native/VERIFIER_FULL_LOG.md')],
 [verdictPath,path.join(b,'native/VERIFICATION.json')]
];
for(const [src,dst] of archive)fs.copyFileSync(src,dst);
const predecessorFiles=request.predecessors.map(id=>{
const live=path.join(project,'fact_graph/facts',id+'.md'),frozen=path.join(b,'native/PREDECESSOR_'+id+'.md');
return {fact_id:id,live:rec(live),frozen:rec(frozen),unchanged:read(live).equals(read(frozen))};});
checks.predecessors_unchanged=predecessorFiles.every(x=>x.unchanged);
const out={
 schema:'pharos.whole-native-acceptance-binding.v1',created_at_utc:new Date().toISOString(),
 fact_id:factId,run_id:runId,source_id:request.source_id,verification_gm_id:gmVerification.id,
 passed:Object.values(checks).every(x=>x===true),checks,
 native_statement:strBind(request.statement,native.statement),native_proof:strBind(request.proof,native.proof),
 graph_statement:statement===undefined?null:strBind(request.statement,statement),
 graph_proof:proof===undefined?null:strBind(request.proof,proof),
 predecessor_ids:request.predecessors,predecessor_files:predecessorFiles,
 external_refs:refs,
 metadata_normalization:'JSON object key order ignored recursively; every value, array order and field compared; no fields discarded.',
 parser_exceptions:parserExceptions,
 full_log:{...rec(logPath),exact_statement_first_utf16_offset:ls.indexOf(request.statement),exact_proof_first_utf16_offset:ls.indexOf(request.proof),retention:'Entire original byte stream copied, not a tail or excerpt. Final returned JSON compared with verification.json. No claim of rereading every verifier intermediate thought.'},
 archives:archive.map(([src,dst])=>({original:rec(src),archive:rec(dst),byte_identical:read(src).equals(read(dst))})),
 frozen_files:['STATEMENT.md','PROOF.md','SOURCE_APPENDIX.md','SOURCE_AUDIT.md','EXTERNAL_REFS.json','PREDECESSORS.json','SUBMISSION_REQUEST.json','FREEZE_SHA256SUMS.txt','NATIVE_TERMINAL_RECEIPT.json'].map(f=>rec(path.join(b,f))),
 source_evidence:{utf16_code_units:source.evidence.length,utf8_bytes:Buffer.byteLength(source.evidence),sha256:sha(Buffer.from(source.evidence)),status_after:source.status},
 verdict,
 audit_kind:'Administrative content and byte binding only; no numerical or symbolic mathematical computation.'
};
fs.writeFileSync(path.join(b,'ACCEPTANCE_BINDING.json'),JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify({passed:out.passed,checks,native_statement:out.native_statement,native_proof:out.native_proof,graph_statement:out.graph_statement,graph_proof:out.graph_proof,parser_exceptions:parserExceptions,log:out.full_log,source:out.source_evidence},null,2));
process.exitCode=out.passed?0:1;


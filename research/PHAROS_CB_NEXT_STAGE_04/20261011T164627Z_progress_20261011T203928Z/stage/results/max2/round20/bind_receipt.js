// File-binding audit only; no mathematical computation.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const here = __dirname;
const project = path.resolve(here, '../../../../../');
const get = name => JSON.parse(fs.readFileSync(path.join(here,name),'utf8'));
const nativeResult = x => x.structuredContent?.result ?? JSON.parse(x.content.find(c=>c.type==='text').text);
const payload = get('FROZEN_PAYLOAD.json');
const receipt = nativeResult(get('FACT_SUBMIT_RESPONSE_NATIVE.json'));
if (!receipt.verify_log) throw Error('No terminal verifier log path in receipt');
const copy = (source,target) => {
  const a=fs.readFileSync(source); fs.writeFileSync(path.join(here,target),a);
  if (!a.equals(fs.readFileSync(path.join(here,target)))) throw Error('copy mismatch '+target);
  return a;
};
const log = copy(receipt.verify_log,'VERIFIER_LOG_COMPLETE.md');
const report = JSON.parse(copy(path.join(path.dirname(receipt.verify_log),'verification.json'),'VERIFICATION_REPORT.json').toString('utf8'));
const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const audit = {
  time_utc:new Date().toISOString(), accepted:receipt.accepted,
  fact_id:receipt.fact_id??null, write_error_present:Object.hasOwn(receipt,'write_error'),
  verdict:report.verdict, critical_errors:report.verification_report?.critical_errors,
  gaps:report.verification_report?.gaps, native_calls:1, retry_calls:0,
  payload_sha256:sha(fs.readFileSync(path.join(here,'FROZEN_PAYLOAD.json'))),
  verify_log:receipt.verify_log, verify_log_bytes:log.length,
  verify_log_lines:log.toString('utf8').split('\n').length-1,
  verify_log_sha256:sha(log), complete_log_copy_byte_identical:true,
  report_copy_byte_identical:true
};
if (receipt.accepted && receipt.fact_id && !audit.write_error_present) {
  const fact=nativeResult(get('FACT_GET_NATIVE.json'));
  const graphPath=path.join(project,'fact_graph/facts',receipt.fact_id+'.md');
  const graph=copy(graphPath,'ACTUAL_GRAPH_FACT.md');
  const md=graph.toString('utf8');
  const stripLF=x=>x.endsWith('\n')?x.slice(0,-1):x;
  const unchanged=(actual,original)=>actual===original || actual===stripLF(original);
  audit.fact_get_id_matches=fact.fact_id===receipt.fact_id;
  audit.graph_id_matches=md.startsWith('---\nfact_id: '+receipt.fact_id+'\n');
  audit.statement_exact=unchanged(fact.statement,payload.statement);
  audit.proof_exact=unchanged(fact.proof,payload.proof);
  audit.statement_removed_one_terminal_LF=fact.statement===stripLF(payload.statement) && fact.statement!==payload.statement;
  audit.proof_removed_one_terminal_LF=fact.proof===stripLF(payload.proof) && fact.proof!==payload.proof;
  audit.statement_payload_bytes=Buffer.byteLength(payload.statement);
  audit.statement_readback_bytes=Buffer.byteLength(fact.statement);
  audit.proof_payload_bytes=Buffer.byteLength(payload.proof);
  audit.proof_readback_bytes=Buffer.byteLength(fact.proof);
  audit.predecessors=fact.predecessors;
  audit.predecessors_exact=JSON.stringify(fact.predecessors)===JSON.stringify(payload.predecessors);
  audit.glossary_exact=JSON.stringify(fact.glossary_introduces)===JSON.stringify(payload.glossary_introduces);
  audit.external_refs_requested=payload.external_refs;
  audit.external_refs_graph_empty=/^external_refs: \[\]$/m.test(md);
  audit.graph_statement_matches=md.includes('## statement\n'+fact.statement+'\n\n## proof\n');
  audit.graph_proof_matches=md.includes('## proof\n'+fact.proof+'\n\n## intuition\n');
  audit.graph_intuition_matches=md.endsWith('## intuition\n'+payload.intuition+'\n');
  audit.actual_graph_file=graphPath;
  audit.actual_graph_sha256=sha(graph);
  audit.actual_graph_copy_byte_identical=true;
  audit.all_acceptance_bindings_passed=report.verdict==='correct' &&
    (audit.critical_errors??[]).length===0 && (audit.gaps??[]).length===0 &&
    ['fact_get_id_matches','graph_id_matches','statement_exact','proof_exact',
     'predecessors_exact','glossary_exact','external_refs_graph_empty',
     'graph_statement_matches','graph_proof_matches','graph_intuition_matches'].every(k=>audit[k]);
}
fs.writeFileSync(path.join(here,'TERMINAL_BINDING.json'),JSON.stringify(audit,null,2)+'\n');
console.log(JSON.stringify(audit,null,2));
if (receipt.accepted && !audit.all_acceptance_bindings_passed) process.exitCode=1;

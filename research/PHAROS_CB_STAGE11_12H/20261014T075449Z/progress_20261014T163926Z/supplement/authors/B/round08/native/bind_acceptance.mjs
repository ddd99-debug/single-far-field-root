import fs from 'node:fs';
import crypto from 'node:crypto';
import path from 'node:path';

const root = '/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z';
const dir = path.join(root, 'stages/20261014T075449Z/authors/B/round08');
const read = f => fs.readFileSync(path.join(dir, f), 'utf8');
const json = f => JSON.parse(read(f));
const unwrap = v => v.structuredContent?.result ?? JSON.parse(v.content.find(x => x.type === 'text').text);
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
const req = json('NATIVE_REQUEST.json');
const terminalEnvelope = json('NATIVE_TERMINAL_RESPONSE.json');
const terminal = unwrap(terminalEnvelope);
const nativeEnvelope = json('NATIVE_FACT_GET.json');
const native = unwrap(nativeEnvelope);
const before = unwrap(json('GM_SOURCE_GET_BEFORE.json')).entry;
const after = unwrap(json('GM_SOURCE_GET_AFTER.json')).entry;
const verdict = json('native/VERIFICATION_REPORT.json');
if (!/^[a-f0-9]{16}$/.test(terminal.fact_id)) throw Error('Unexpected fact id');
const graphPath = path.join(root, 'fact_graph/facts', terminal.fact_id + '.md');
const graphBytes = fs.readFileSync(graphPath);
const graph = graphBytes.toString('utf8');
const expectedLogPrefix = path.join(root, 'verifier/runs/20261014T134822Z_8c0bd245a0cc/');
if (terminal.verify_log !== expectedLogPrefix + 'log.md') throw Error('Unexpected verifier log path');
const logBytes = fs.readFileSync(terminal.verify_log);
const log = logBytes.toString('utf8');
const startS = graph.indexOf('\n## statement\n') + '\n## statement\n'.length;
const markP = graph.indexOf('\n## proof\n', startS);
const startP = markP + '\n## proof\n'.length;
const markI = graph.indexOf('\n## intuition\n', startP);
if (startS < 0 || markP < 0 || markI < 0) throw Error('Expected exact graph delimiters missing');
const graphS = graph.slice(startS, markP);
const graphP = graph.slice(startP, markI);
const whole = read('WHOLE.md');
const checks = {
  clean_terminal_acceptance: terminal.accepted === true && !terminalEnvelope.isError && !terminal.write_error,
  native_fact_id_matches: native.fact_id === terminal.fact_id,
  native_get_success: !nativeEnvelope.isError,
  verdict_correct: verdict.verdict === 'correct',
  no_critical_errors: verdict.verification_report.critical_errors.length === 0,
  no_gaps: verdict.verification_report.gaps.length === 0,
  empty_repair_hints: verdict.repair_hints === '',
  statement_request_exact: req.statement === read('STATEMENT.md'),
  proof_request_exact: req.proof === read('PROOF.md'),
  whole_exact: req.statement + req.proof === whole,
  native_statement_plus_one_LF_exact: native.statement + '\n' === req.statement,
  native_proof_plus_one_LF_exact: native.proof + '\n' === req.proof,
  predecessor_order_exact: JSON.stringify(native.predecessors) === JSON.stringify(req.predecessors),
  glossary_exact: JSON.stringify(native.glossary_introduces) === JSON.stringify(req.glossary_introduces),
  graph_fact_id_exact: graph.includes('\nfact_id: ' + terminal.fact_id + '\n'),
  graph_project_exact: graph.includes('\nproblem_id: cb-uniqueness-20261010t153933z\n'),
  graph_predecessor_header_exact: graph.includes('\npredecessors: [' + req.predecessors.join(', ') + ']\n'),
  graph_external_refs_exact: req.external_refs.length === 0 && graph.includes('\nexternal_refs: []\n'),
  graph_glossary_exact: graph.includes('\nglossary_introduces: {}\n'),
  graph_statement_field_exact: graphS === req.statement,
  graph_proof_field_exact: graphP === req.proof,
  full_submitted_statement_in_log: log.includes(req.statement),
  full_submitted_proof_in_log: log.includes(req.proof),
  full_native_statement_in_log: log.includes(native.statement),
  full_native_proof_in_log: log.includes(native.proof),
  original_full_log_copy_exact: fs.readFileSync(path.join(dir, 'native/VERIFIER_FULL_LOG.md')).equals(logBytes),
  original_graph_copy_exact: fs.readFileSync(path.join(dir, 'native/ACCEPTED_GRAPH.md')).equals(graphBytes),
  verification_report_copy_exact: fs.readFileSync(path.join(dir, 'native/VERIFICATION_REPORT.json')).equals(fs.readFileSync(expectedLogPrefix + 'verification.json')),
  source_id_exact: req.source_id === before.id && before.id === after.id,
  full_source_evidence_before_exact: before.evidence === whole,
  full_source_evidence_after_exact: after.evidence === whole,
  source_record_unchanged: JSON.stringify(before) === JSON.stringify(after),
  native_call_count_one: json('NATIVE_CALL_STARTED.json').call_number === 1 && json('NATIVE_CALL_ENDED.json').native_call_count === 1
};
const result = {
  checked_at_utc: new Date().toISOString(),
  fact_id: terminal.fact_id,
  accepted: terminal.accepted,
  verdict: verdict.verdict,
  critical_errors: verdict.verification_report.critical_errors,
  gaps: verdict.verification_report.gaps,
  write_error: terminal.write_error ?? null,
  all_checks_pass: Object.values(checks).every(Boolean),
  checks,
  native_normalization: 'Native fact_get removes exactly one final LF from each S/P. Exact graph fields retain the submitted final LF; no other normalization.',
  native_reader_exception: null,
  source_id: req.source_id,
  source_status_after: after.status,
  source_fact_id_after: after.fact_id,
  submitted_predecessors: req.predecessors,
  submitted_external_refs: req.external_refs,
  actual_graph_path: graphPath,
  actual_graph_bytes: graphBytes.length,
  actual_graph_sha256: sha(graphBytes),
  full_verifier_log_path: terminal.verify_log,
  full_verifier_log_bytes: logBytes.length,
  full_verifier_log_sha256: sha(logBytes),
  statement_sha256: sha(req.statement),
  proof_sha256: sha(req.proof),
  whole_sha256: sha(whole),
  native_statement_sha256: sha(native.statement),
  native_proof_sha256: sha(native.proof),
  graph_statement_field_length: graphS.length,
  graph_proof_field_length: graphP.length,
  native_submission_count: 1,
  scope: 'Complete B06-derived regular-C endpoint source/adjoint theorem, not B07, endpoint pair exclusion, novelty or general CB uniqueness.'
};
fs.writeFileSync(path.join(dir, 'ACCEPTANCE_BINDING.json'), JSON.stringify(result, null, 2) + '\n');
process.stdout.write(JSON.stringify(result, null, 2) + '\n');
if (!result.all_checks_pass) process.exitCode = 1;


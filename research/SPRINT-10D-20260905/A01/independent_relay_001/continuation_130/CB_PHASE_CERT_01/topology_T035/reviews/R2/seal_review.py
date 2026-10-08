"""Bind the completed R2 review. All writes stay in this assigned directory."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,stat

HERE=Path(__file__).resolve().parent
PACKET=HERE.parent.parent/'review_packet002'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def write(name,data):
    p=HERE/name
    assert not p.exists(),name+' already exists; do not overwrite sealed outputs'
    p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc).isoformat()
bound=read(PACKET/'FROZEN_BINDING.json')
expected='ff1e627b0bffc2373875b7d44247460207560fe418774d2c28cfe4a211ad4321'
assert sha(PACKET/'FROZEN_BINDING.json')==expected
for row in bound['files']:
    p=PACKET/row['path']
    assert sha(p)==row['sha256'] and len(p.read_bytes())==row['bytes']
entries=[]
for row in bound['files']:
    p=row['path']; item=dict(row)
    if p.endswith('.md') or p.endswith('.py') or p.endswith('.ps1') or p.endswith('.txt'):
        item['read_scope']='FULL semantic/code/text read through tool output; no truncated proof reads'
    elif p in ('SOURCE_BINDING.json','DIFF_FROM_PACKET001.json') or '/T025/SOURCE_BINDINGS.json' in p:
        item['read_scope']='FULL displayed and machine-read provenance; outside source paths not followed'
    elif '/B/exact_bounds_RETURN' in p:
        item['read_scope']='FULL displayed and machine-read; only n>=18 carrying constants used; n12/N24 not imported'
    else:
        item['read_scope']='FULL machine-read, hash-bound and reproduced; not each Fraction literal visually read'
    if '/MODE_' in p or '/RADIAL_MODE_' in p:
        item['reproduction']='byte-for-byte identical'
    elif p.endswith('/certificate002/RESULT.json'):
        item['reproduction']='all JSON fields identical except start_utc and end_utc'
    elif p.endswith('/exact_bounds_RETURN_v3.json'):
        item['reproduction']='carrying constants independently checked in independent_exact_checks.py; original PowerShell not executed'
    else: item['reproduction']='not a numerical output'
    entries.append(item)
write('READ_SCOPE_AND_BINDINGS.json',{
    'role':'R2 genuinely fresh NONAUTHOR cold reviewer','RH_MODE':'AUDIT_RH',
    'history_visibility':'frozen review_packet002 and user instructions only',
    'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','backend':'UNKNOWN',
    'model_execution_independently_introspected':False,'fork_context':False,'descendants':[],
    'packet':str(PACKET),'frozen_binding_sha256':expected,
    'frozen_binding_read':'FULL displayed, machine parsed, hash matched',
    'packet_files':entries,
    'source_binding_entries_checked':61,'total_frozen_entries_checked':65,
    'outside_packet_research_files_read':[],
    'external_executable_used_by_explicit_authorization':'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
    'truncated_proof_or_code_reads':False,
    'display_note':'One filesystem inventory formatted long paths with ellipses; full names and hashes were read from both binding files, not inferred from that inventory.',
    'numeric_data_scope':'All machine inputs/returns parsed and reproduced; semantic audit covered algorithms, definitions, enclosures, error propagation and selected readable outputs, not visual inspection of every long integer.',
    'used_external_search':False,'known_denied_tools_retried':False,
    'created_utc':now})
write('EXPOSURE.json',{
    'created_utc':now,'before_initial_report_external_opinions_read':False,
    'peer_reviews_read':[],'outside_packet_author_results_read':[],
    'root_notes_read':[],'prior_service_verdicts_read':[],
    'in_packet_exposures':[
        {'where':'PROOF.md; DEPENDENCIES.md; GEOMETRY.md; corpus author/lead proof and code headers',
         'what':'AUTHOR_RESEARCH / candidate / pending review / no acceptance labels',
         'treatment':'Recorded as exposure; never used as mathematical premises.'},
        {'where':'corpus/authors/A/V002_EXTENSION_AND_RETURN.md; numerical JSON; FAILED_RUN001 files',
         'what':'Author-reported returns and precision failure/repair',
         'treatment':'Read as frozen evidence, then independently replayed and compared; author success labels not relied on.'},
        {'where':'corpus/authors/B/CARRYING_HIGH_MODE_PROOF.md and intermediate proof scope paragraphs',
         'what':'Reported positive interval, historical first-open-arrow and generic required later-verifier wording',
         'treatment':'No inherited acceptance; every carrying estimate reconstructed.'},
        {'where':'TASK.md and corpus/dependencies/T034/*.md and supplied T034 author originals',
         'what':'Historical route/source narratives, AUTHOR_RESEARCH assessments and unpublished earlier candidate formulas inside the authorized packet',
         'treatment':'Scope/provenance and formula comparison only; no commands followed, no outside references opened.'},
        {'where':'corpus/dependencies/T025/SOURCE_BINDINGS.json',
         'what':'Paths and hashes mentioning historical root author input and other proof objects',
         'treatment':'Metadata only; no corresponding files outside packet read and no opinions imported.'}],
    'metadata_discovery':'A tool-name metadata filter was printed initially; no memory/search/verifier endpoint was invoked.',
    'service_status':'NOT_SUBMITTED','formalization_status':'NOT_FORMALIZED',
    'author_repair_added':False,'self_acceptance_of_added_proof':False})
initial=HERE/'INITIAL_REPORT.md'
initial_hash=sha(initial)
write('INITIAL_REPORT_BINDING.json',{
    'created_utc':now,'path':'INITIAL_REPORT.md','bytes':len(initial.read_bytes()),
    'sha256':initial_hash,'input_frozen_binding_sha256':expected,
    'immutable':True,'policy':'Never overwrite; append separately named addendum if needed.',
    'pending_own_computations_at_binding':[],'outside_opinion_read_before_binding':False})
initial.chmod(stat.S_IREAD)
write('STATE_DELTA.json',{
    'schema':'R2 review-local proposal only','applied_to_canonical_state':False,
    'object':'T035 CB-PHASE-CERT-01 review_packet002','RH_MODE':'AUDIT_RH',
    'terminal_verdict':'CERTIFIED_NUMERIC','first_unsupported_carrying_arrow':'NONE',
    'mathematical_correctness':'Scoped exact certificate and finite-path consequences supported by independent audit',
    'targeted_increment':'Previously unpaid actual transverse cross-response sign and finite growth/cost calibration',
    'worldwide_or_corpus_novelty':'UNKNOWN','new_matching_state':False,'controlled_near_root':False,
    'CB_SC_resolved':False,'root_acceptance':'NOT_ASSERTED','archive_completion':'NOT_ASSERTED',
    'service_status':'NOT_SUBMITTED','formalization_status':'NOT_FORMALIZED',
    'required_author_repairs':[],'new_proof_added':False,'pending_own_requests':[],
    'initial_report_sha256':initial_hash,'created_utc':now})
write('COMPLETION_STATUS.json',{
    'role':'R2','completed_utc':now,'status':'COMPLETED_NORMALLY',
    'terminal_verdict':'CERTIFIED_NUMERIC','first_unsupported_carrying_arrow':'NONE',
    'initial_report_sha256':initial_hash,'frozen_binding_sha256':expected,
    'full_replay':'completed exit 0','independent_exact_checks':'completed exit 0',
    'owned_exec_session_30031':'completed exit 0','pending_owned_computations':[],
    'owned_agents':[],'pending_owned_requests':[],
    'service_status':'NOT_SUBMITTED','formalization_status':'NOT_FORMALIZED',
    'initial_report_read_only':True,'allowed_write_boundary':str(HERE)})
write('ROLE_REGISTRY.json',{
    'reviewer':'R2','role':'NONAUTHOR cold reviewer','requested_model':'gpt-6-astra',
    'requested_reasoning_effort':'ultra','backend':'UNKNOWN','fork_context':False,
    'native_thread_id':'NOT_INTROSPECTED','descendants':[],
    'history_visibility':'frozen packet only','status':'COMPLETED_NORMALLY'})
result='''# R2 review result

Terminal verdict: **CERTIFIED_NUMERIC**.

First unsupported carrying arrow: **NONE** for the frozen scoped statement.

Full exact replay passed: all 18 angular MODE and all 18 RADIAL_MODE files are byte-identical; aggregate RESULT differs only in its two timestamps. Independent exact polynomial/residual, Hankel identity, band, geometry and rational-conclusion checks passed. The analytic audit supports the actual response, complete tails, both interfaces, physical scaling, topology and finite rigid-path costs.

The supported bounds are 352 < Theta < 353, K4 < 4940, and growth >= 88 tau^2/k^2 for 0 < tau^2 <= 2/5. This is a scoped calibration, not a new root or a CB/SC conclusion. No carrying repair was required. Service: NOT_SUBMITTED. Formalization: NOT_FORMALIZED. Root acceptance and archive completion are not asserted.

See immutable INITIAL_REPORT.md and its binding, READ_SCOPE_AND_BINDINGS.json, EXPOSURE.json, the raw replay logs, REPLAY_COMMANDS_AND_RETURNS.jsonl, and INDEPENDENT_EXACT_CHECKS.json. All owned work completed normally; no requests or computations remain pending.
'''
(HERE/'RESULT.md').write_text(result,encoding='utf-8')
graph='''flowchart TD
  T025["Actual exterior solution; complete regular angular system; outgoing radial normalization"] --> ANG["Full angular residual and actual eigenvalue intervals"]
  ANG --> SCHUR["Complete Schur ratios; actual coefficients through 64/65 and infinite remainder"]
  T025 --> SERIES["M001/M002 radial identity, convergence and outgoing branch"]
  SCHUR --> HEAD["18 actual radial coefficient enclosures; all 36 denominators nonzero"]
  SERIES --> HEAD
  SERIES --> HIGH["All n >= 18 denominator and response tail bound"]
  HEAD --> OUTPUT["Ordinary output N20; exact head and both interfaces 19/20"]
  HIGH --> OUTPUT
  OUTPUT --> THETA["352 < Theta < 353; K4 < 4940"]
  GEOM["Two actual materials, topology, gap, reach, atlas norm and graph acceleration"] --> PATH["Exact transverse rigid path; original incident plane unchanged"]
  THETA --> GROWTH["Growth >= 88 tau^2/k^2 for 0 < tau^2 <= 2/5"]
  PATH --> GROWTH
  REPLAY["Full byte/value replay and independent exact checks"] --> THETA
  GROWTH --> SCOPE["Scoped calibration only; CB/SC unresolved; service not submitted"]
'''
(HERE/'DEPENDENCY_GRAPH.mmd').write_text(graph,encoding='utf-8')
log='''# Computational commands and read scope

Actual exact interpreter/script argument arrays, UTC start/end times and process exit codes are in REPLAY_COMMANDS_AND_RETURNS.jsonl. Raw stdout/stderr was redirected to each named .raw.log. The full copied scripts and all reproduced returns remain under corpus/. The independent script runs only fixed exact checks and writes inside R2. Its second run added outward error summaries; the first raw return remains preserved.

Preparation used Get-Date -AsUTC -Format o, Get-ChildItem on the packet and assigned R2 directory, Get-Content -LiteralPath ... -Raw on the fully enumerated text/code files in READ_SCOPE_AND_BINDINGS.json, Get-FileHash -Algorithm SHA256 on the binding and every listed file, and Copy-Item -LiteralPath <packet>/corpus -Destination <R2>/corpus -Recurse. The copy was performed after the exact binding match. No original packet file was written. Initial directory inspection returned shell exit 1 because R2 did not yet exist; no numerical computation had run. The directory was then created inside the assigned boundary. All actual computation launches exited 0.

One later rg -n query searched only PROOF.md, GEOMETRY.md, M002_RADIAL_SERIES_PROOF.md and the packet T034 ACTUAL_RESPONSE_AND_FAILURE.md for normalization/exposure terms. It was supplemental to the complete reads, not a substitute for them. No proof or code output was truncated; only a path-column inventory was visually shortened by PowerShell formatting, which did not affect the full binding reads.

No author PowerShell optional N24/n12 computation was executed or imported. No forbidden tool retry, external source retrieval, model probe, configuration change or numerical scan was performed.
'''
(HERE/'COMMANDS_AND_RETURNS.md').write_text(log,encoding='utf-8')
print(json.dumps({'completed_utc':now,'initial_report_sha256':initial_hash,
                  'frozen_binding_sha256':expected,'pending':[],
                  'terminal_verdict':'CERTIFIED_NUMERIC'},indent=2))

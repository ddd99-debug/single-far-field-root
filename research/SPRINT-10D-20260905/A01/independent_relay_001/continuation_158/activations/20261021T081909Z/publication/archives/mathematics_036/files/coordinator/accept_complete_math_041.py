"""Root scope adjudication after reading the actual nonauthor report; no new math/model call."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util,re
def lp(p):
 s=str(Path(p).absolute());return Path(s if s.startswith('\\\\?\\') else '\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);C=A/'coordinator';R=A/'runtime';O=A/'native/generation/results/c158'
Q=C/'review_packet_001';D=C/'accepted_math_001';assert not D.exists()
rid='20261021T103704Z_99a561aecdbb';V=A/'native/verification';N=V/'results'/rid
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def load(p):return json.loads(p.read_bytes())
def save(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
def copy(p,q):
 b=p.read_bytes();assert not re.search(rb'(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----',b)
 q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);assert q.read_bytes()==b
actual=load(R/'native_review002/ACTUAL_RETURN.json');report=load(N/'verification.json')
assert actual['run_id']==rid and actual['response']==report and report['verdict']=='correct'
assert report['verification_report']['critical_errors']==[] and report['verification_report']['gaps']==[] and report['repair_hints']==''
binding=load(Q/'NATIVE_RETURN_BINDING.json');post=load(Q/'POST_REVIEW_INPUT_BINDING.json')
assert binding['native_actual_response']==report and binding['verification_sha256']==sha((N/'verification.json').read_bytes())
assert post['all_frozen_input_bytes_preserved'] and post['saved_prompt_lf_normalized_equals_stdin']
assert all(x['bytes_equal'] for x in post['files']) and len(post['files'])==575
assert (N/'prompt.md').read_bytes().replace(b'\r\n',b'\n')==(Q/'ACTUAL_SUBMITTED_NATIVE_PROMPT.md').read_bytes().replace(b'\r\n',b'\n')
for row in load(Q/'FILE_MANIFEST.json')['files']:
 b=Path(row['frozen_path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
reg=load(R/'ROLE_REGISTRY.json');assert reg['native_verifications_inflight']==0
spec=importlib.util.spec_from_file_location('id041',R/'process_identity_016.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
for role in reg['roles']:
 assert role['state'] in ('stopped','completed','not_started')
 for p in role['owned_processes']:assert g.process_time(p['pid'])!=p['creation_time_100ns']
identity=load(Q/'NATIVE_RUNTIME_IDENTITY.json')
assert identity['native_session_id']!='UNKNOWN' and identity['native_session_id']!='01a15d91-84b5-7412-9695-2251e97f48f3'
reg['roles'][-1]['thread_id']=identity['native_session_id']
reg['roles'][-1]['model_dispatch_occurred']=True
save(R/'ROLE_REGISTRY.json',reg)
coverage=load(O/'COVERAGE_LEDGER_068.json');assert coverage['author_all_leaf_certificates_complete']
assert coverage['counts']==dict(C155_RATIO=44,C155_ENERGY=531,C157_ORIGINAL_BOX=6,C158_AUTHOR_CERTIFICATE_UNION=541)
assert load(N/'VALIDATION.json')['schema_valid']
D.mkdir()
exports=[]
for p in N.iterdir():
 if p.is_file() and p.name!='log.md':
  q=D/'native_actual/results'/p.name;copy(p,q);exports.append(dict(path=q.relative_to(D).as_posix(),bytes=q.stat().st_size,sha256=sha(q.read_bytes())))
for sub,target in ((N/'verifier_source','native_actual/verifier_source'),(V/'memory'/rid,'native_actual/memory')):
 for p in sub.rglob('*'):
  if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':
   q=D/target/p.relative_to(sub);copy(p,q);exports.append(dict(path=q.relative_to(D).as_posix(),bytes=q.stat().st_size,sha256=sha(q.read_bytes())))
save(D/'EXPORTED_ACTUAL_ARTIFACTS.json',dict(at=now(),run_id=rid,files=exports,private_cli_transcript_exported=False,scratch_copies_and_full_primary_paper_not_exported=True))
acc=dict(at=now(),activation_id='C158_20261021T081909Z',goal_id='01a15d91-84b5-7412-9695-2251e97f48f3',
 A158_full_scope_accepted=True,native_verdict='correct',evidence_grade='CERTIFIED_NUMERIC',
 native_channel='Existing upstream run_codex_verification API and fresh Codex CLI; actual successful return consumed the local verification.json',
 native_run_id=rid,native_session_id=identity['native_session_id'],author_thread_id='01a15d91-84b5-7412-9695-2251e97f48f3',
 independent_nonauthor=True,author_stopped_before_native=True,
 statement='math/STATEMENT_070.md',statement_sha256=sha((O/'STATEMENT_070.md').read_bytes()),
 proof='math/PROOF_070.md',proof_sha256=sha((O/'PROOF_070.md').read_bytes()),
 dependencies='math/DEPENDENCIES_070.md',dependencies_sha256=sha((O/'DEPENDENCIES_070.md').read_bytes()),
 complete_coverage='math/COVERAGE_LEDGER_068.json',coverage_sha256=sha((O/'COVERAGE_LEDGER_068.json').read_bytes()),
 actual_request_sha256=binding['request_sha256'],actual_stdin_sha256=binding['stdin_sha256'],
 actual_verification_sha256=binding['verification_sha256'],all_575_frozen_files_preserved=True,
 saved_prompt_raw_equals_stdin=post['saved_prompt_raw_equals_stdin'],
 saved_prompt_LF_normalized_equals_stdin=True,
 K='sum_j(x_j^4+x_j^2)<1',rho='0<rho<1',frequency='0<k<=20',directions=['e1','-e1','e2','-e2','e3','-e3'],
 incident_amplitude=1,full_complex_far_field=True,all_shell_resonances_and_multiplicities=True,
 extra_accepted_consequences=['pointwise negative full correlated pairing','pointwise positive distance to complete shell normal-trace image'],
 common_uniform_positive_bound_over_open_all_scale_domain=False,
 arithmetic_premises='binary64 nearest basic arithmetic; correctly rounded sqrt; gradual underflow; no overflow; classical real dot products/association/FMA; exact integer and Fraction arithmetic',
 hardware_compiler_conformance_attested=False,Lean_verified=False,
 reviewer_replay=dict(six_exact_physical_certificates=True,exact_audit_objects=25,all_closed_leaves=1122,
 selected_surface_nodes=28800,selected_observation_nodes=4608,all_node_floating_replay=False),
 connector_boundary=dict(theorem_search_memory_validator_writer='approval required / approval policy never; rejected calls retained',
 remote_connector_success_claimed=False,shared_permissions_or_configuration_changed=False,
 actual_evidence='Supplied primary source bodies, permitted public primary-source browsing, and independently authorized workspace-local audit artifacts; native API actually returned the local report',
 full_native_MCP_persistence_claimed=False),
 archival_boundary='Verifier audited supplied mathematical bytes/internal bindings, not outside-generation archive provenance; root separately preserves original byte manifest, raw/normalized stdin binding and immutable-source links',
 first_unproved_arrow_within_submitted_A158='NONE_IDENTIFIED_UNDER_EXPLICIT_PREMISES',
 all_positive_frequency='UNRESOLVED',arbitrary_incident_direction='UNRESOLVED',T_QN='UNRESOLVED',general_CB='UNRESOLVED',Xi_interval='UNCHANGED',
 old_acceptance_records_modified=False,canonical_modified=False,goal_completion='PENDING_TWO_STAGE_PUBLICATION_AND_SUPPORTED_API_READBACK',
 actual_native_inflight=0,new_model_calls=0)
save(D/'ACCEPTANCE.json',acc)
text="""# C158 actual mathematical result

For the original quartic K={sum_j(x_j^4+x_j^2)<1}, every 0<rho<1, every 0<k<=20 (including20), and each of the six signed coordinate unit directions, the original coefficient-one plane wave gives different complete complex far fields for rho K and K.

Evidence grade: CERTIFIED_NUMERIC. Actual nonauthor native run 20261021T103704Z_99a561aecdbb returned correct with zero mathematical errors/gaps for the complete statement. The proof retains all shell resonances and multiplicities. It also gives the exact negative full correlated pairing and pointwise positive distance from the complete shell normal-trace image. There is no asserted common positive bound over the whole open all-scale domain.

The new physical input consists of six complete continuous frequency-band certificates, each with actual interior sources, exact exterior PDE/incident normalization, full surface H1 residual, spatial/frequency tails, explicit operation errors, continuous observation enclosure and both Green terms. Their smallest conservative physical witness margin is 0.3037559656 within the new certified region. Exact coverage closes all541 new responsibilities in the original1122-cell ledger. A second global cover uses C155 plus these six bands directly, without needing the older C157 physical-box theorem.

The arithmetic premises remain explicit: binary64 basic/sqrt rounding, gradual underflow/no overflow, classical real dot products and exact integer/Fraction arithmetic. This is not hardware/compiler attestation or a Lean proof. The verifier reconstructed all six physical objects and25 exact audit/coverage objects, and additionally recomputed28800 surface and4608 observation nodes. That numerical replay is partial.

The actual native API returned the local verifier report. The verifier's theorem-search, memory, validation and writer connector calls were denied by the approval gate; those denials are retained and no successful remote connector persistence is claimed. Primary references and workspace-local audit records were used without changing shared permissions or configuration. The reviewer did not attest external archival provenance; root binds all575 frozen inputs, actual stdin and the LF-normalized saved prompt separately.

The first unproved mathematical arrow inside the submitted A158 implication is none identified under its explicit premises. Arbitrary incident directions, all positive frequencies, arbitrary competing inner obstacles/T_QN and general CB uniqueness remain unresolved. Xi is unchanged. No C159 is started.

Canonical proof: math/PROOF_070.md. Exact statement: math/STATEMENT_070.md. Dependency boundary: math/DEPENDENCIES_070.md. Complete ledger: math/COVERAGE_LEDGER_068.json. Actual review and its limits: native_actual/results/verification.json, SEQUENTIAL_REVIEW.md and REPRODUCTION.md. Immutable old-source links: coordinator/DEPENDENCY_LINKS_040.md.

At this mathematical acceptance checkpoint the private final mathematics/receipt commits and actual scoped-Goal completion readback are still pending. Publication or local file count is not the mathematical acceptance.
"""
(D/'RESULT.md').write_text(text,encoding='utf8')
(D/'RESUME.md').write_text('# C158 remaining authorized work\n\nFull A158 has actual independent acceptance with the explicit arithmetic evidence boundary. Only final mathematics publication/raw readback, independent terminal receipt/raw readback, owned-process closure confirmation, supported C158 Goal completion/readback and additive completion acknowledgement remain. Do not reopen authors or start C159. Protected Goals and branches remain read-only.\n',encoding='utf8')
save(D/'RESULT_INDEX.json',dict(statement='math/STATEMENT_070.md',proof='math/PROOF_070.md',dependencies='math/DEPENDENCIES_070.md',
 immutable_dependency_links='coordinator/DEPENDENCY_LINKS_040.md',coverage='math/COVERAGE_LEDGER_068.json',
 accepted_scope='ACCEPTANCE.json',actual_review='native_actual/results/verification.json',sequential_review='native_actual/results/SEQUENTIAL_REVIEW.md',
 review_reproduction='native_actual/results/REPRODUCTION.md',artifact_hashes='EXPORTED_ACTUAL_ARTIFACTS.json',
 actual_request_binding='coordinator/review_packet_001/NATIVE_RETURN_BINDING.json'))
print(json.dumps(dict(A158_full_scope_accepted=True,evidence_grade=acc['evidence_grade'],native_inflight=0,exported_actual_artifacts=len(exports),goal_completed=False)))

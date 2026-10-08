from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, stat
R=Path(__file__).resolve().parent
P=R.parents[1]/'review_packet002'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,obj):
 with (R/name).open('x',encoding='utf-8') as f: json.dump(obj,f,indent=2);f.write('\n')
now=datetime.now(timezone.utc).isoformat()
frozen=sha(P/'FROZEN_BINDING.json')
assert frozen=='ff1e627b0bffc2373875b7d44247460207560fe418774d2c28cfe4a211ad4321'
b=json.loads((P/'FROZEN_BINDING.json').read_text())
files=[]
for item in b['files']:
 p=P/item['path']
 assert sha(p)==item['sha256'] and p.stat().st_size==item['bytes']
 if p.suffix.lower()=='.json': json.loads(p.read_text())
 if '/MODE_' in item['path']:
  scope='Complete machine parse, byte reproduction, independent full weighted residual/action reconstruction; raw digits not individually visually read.'
 elif '/RADIAL_MODE_' in item['path']:
  scope='Complete machine parse and byte reproduction; all denominator lower endpoints independently compared with zero; code/proof semantically read.'
 elif item['path'].endswith('certificate002/RESULT.json'):
  scope='Complete machine parse and all-non-time-field equality check; rational claimed endpoints and dimensions independently checked; algorithm semantically read.'
 else:
  scope='Full semantic text/code reading; JSON also machine parsed; hash checked. Optional B n12/N24 content observed but not imported.'
 files.append(dict(item,scope=scope))
files.append({'path':'FROZEN_BINDING.json','bytes':(P/'FROZEN_BINDING.json').stat().st_size,'sha256':frozen,'scope':'Full machine parse and complete compact display after initial combined output truncation.'})
write('READ_SCOPE_AND_BINDINGS.json',{'utc':now,'input_root':str(P),'allowed_output_root':str(R),'frozen_binding_sha256':frozen,'files':files,
 'carrying_dependencies_outside_packet_read':False,'source_originals_followed':False,'manifest_truncation_repaired':True,
 'large_fraction_scope':'Full byte reading and parsing/reproduction; semantic algorithms and independent residual reconstruction, not manual reading of every integer digit.',
 'auxiliary_missing_not_carrying':['GEOMETRY.md references exact_geometry_check.ps1, absent from packet; displayed integer arithmetic independently reconstructed in independent_checks.py.'],
 'all_packet_files_revalidated_unchanged_at_seal':True})
write('EXPOSURE.json',{'utc':now,'role':'NONAUTHOR_R1','RH_MODE':'AUDIT_RH','history_visibility':'Only supplied frozen review_packet002 and this review outputs; task instructions in conversation.',
 'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','backend':'UNKNOWN','runtime_model_attested':False,'model_tests_performed':False,'fork_context':False,'descendants':[],
 'labels_seen':['AUTHOR_RESEARCH in supplied proofs/code/data','Historical unpaid/first-open-arrow and reported completion text in M001/A/B/GEOMETRY/T034','Generic later verifier expectation in carrying B proof','Author/source provenance metadata in supplied T025 SOURCE_BINDINGS','Known-denied NOT_SUBMITTED/NOT_FORMALIZED instructions in task'],
 'treatment':'No label, pass flag, claimed return, historical acceptance or opinion used as mathematical premise. Actual data/code and proof reconstructed.',
 'peer_reports_read':False,'outside_author_audits_or_results_read':False,'outside_root_notes_or_opinions_read':False,'outside_service_verdicts_read':False,
 'new_proof_repair_authored':False,'optional_B_n12_N24_imported':False,'denied_tools_retried':False,'public_retrieval_performed':False})
stdout='{"angular_modes": 18, "positive_denominators": 36, "strict_target_bounds": true, "geometry_constants": [57078377648739, 1008384671794389], "growth_coefficient_at_endpoint": "281/3"}\n'
(R/'independent.stdout.txt').write_text(stdout,encoding='utf-8')
(R/'independent.stderr.txt').write_text('',encoding='utf-8')
write('INDEPENDENT_COMMAND_RETURN.json',{'recorded_utc':now,'execution_utc_from_output':json.loads((R/'INDEPENDENT_CHECKS.json').read_text())['utc'],
 'exact_shell_command':"& 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' 'results/c018_topology/T035/reviews/R1/independent_checks.py'",
 'cwd':str(R.parents[4]),'returncode':0,'tool_chunk_id':'c33ea5','stdout':stdout,'stderr':'','raw_return_saved_from_observed_tool_response':True})
write('EXECUTION_NOTES.json',{'utc':now,'replay_driver_exact_shell_command':"& 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' 'results/c018_topology/T035/reviews/R1/replay.py'",
 'driver_session_id':84518,'driver_exit_code':0,'driver_final_tool_chunk':'7de345','child_commands_and_raw_returns':'COMMANDS_AND_RETURNS.json',
 'first_inventory_exit_code':1,'first_inventory_reason':'Assigned R1 directory did not yet exist; initial directory inventory used ErrorAction SilentlyContinue. No computation failed.',
 'mathematical_replay_failures':[],'frozen_failed_run001_read_but_not_rerun':True,'new_parameter_scans':False,
 'safe_replay_note':'Replay driver is deliberately single-use and refuses to overwrite an existing replay_corpus.'})
report_hash=sha(R/'INITIAL_REPORT.md')
write('INITIAL_REPORT_BINDING.json',{'utc':now,'path':'INITIAL_REPORT.md','bytes':(R/'INITIAL_REPORT.md').stat().st_size,'sha256':report_hash,'frozen_binding_sha256':frozen,'immutable':True,'supersedes':None,'outside_review_exposure_before_binding':False})
os.chmod(R/'INITIAL_REPORT.md',stat.S_IREAD)
(R/'RESULT.md').write_text('# R1 completion\n\nCERTIFIED_NUMERIC\n\nFirst unsupported carrying arrow: NONE found for the frozen scoped statement. Exact full integration reproduced; all 18 full angular residuals independently rebuilt and all 36 radial denominators checked. See immutable INITIAL_REPORT.md and its binding.\n\nNo global CB/SC claim, favorable descent, near-root, new matching range or worldwide novelty claim. Service NOT_SUBMITTED; formalization NOT_FORMALIZED. No author repair introduced. All owned computations completed with exit 0; no pending own requests or descendants.\n',encoding='utf-8')
write('STATE_DELTA.json',{'role':'NONAUTHOR_R1','RH_MODE':'AUDIT_RH','canonical_state_modified':False,'verdict':'CERTIFIED_NUMERIC','object':'T035 CB-PHASE-CERT-01 review_packet002','frozen_binding_sha256':frozen,'initial_report_sha256':report_hash,
 'first_unsupported_carrying_arrow':'NONE','scope':'Fixed actual-response transverse sign and paid finite growth only','service_status':'NOT_SUBMITTED','formalization_status':'NOT_FORMALIZED','global_CB_SC_state':'UNRESOLVED_UNCHANGED','root_acceptance_or_archive_performed':False,'pending_owned_requests':[]})
(R/'DEPENDENCY_GRAPH.mmd').write_text('graph TD\n  T025[T025 smooth actual fields and complete angular spectrum] --> ANG[Full angular residual and gap certificate]\n  T025 --> RAD[M001/M002 infinite outgoing radial identity]\n  ANG --> SCHUR[Actual coefficient Schur enclosures]\n  RAD --> HIGH[All n at least 18 denominator and response tail]\n  SCHUR --> FIN[36 radial quotient enclosures]\n  RAD --> FIN\n  FIN --> OUT[Ordinary N20 coefficients and tails]\n  HIGH --> OUT\n  OUT --> PHASE[Both interfaces 19 and 20; Theta and K4 bounds]\n  GEO[Finite rigid geometry; norm and acceleration costs] --> GROW[Actual finite physical energy growth]\n  PHASE --> GROW\n  TRANS[Exact transverse phase and k scaling] --> GROW\n',encoding='utf-8')
write('COMPLETION_STATUS.json',{'utc':now,'status':'COMPLETE','role':'NONAUTHOR_R1','verdict':'CERTIFIED_NUMERIC','initial_report_sha256':report_hash,'first_unsupported_carrying_arrow':'NONE','pending_owned_computations':[],'pending_owned_requests':[],'owned_descendants':[],'service':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED','ready_for_root_readback':True,'root_archive_performed':False})
lines=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p.name!='CHECKSUMS.sha256': lines.append(sha(p)+'  '+p.relative_to(R).as_posix())
(R/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'initial_report_sha256':report_hash,'frozen_binding_sha256':frozen,'packet_files_validated':len(files),'review_files_hashed':len(lines),'status':'COMPLETE','pending_owned':0}))

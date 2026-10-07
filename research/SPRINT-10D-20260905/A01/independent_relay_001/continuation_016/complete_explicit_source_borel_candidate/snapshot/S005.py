"""Assemble this lane's review packet and byte bindings. Standard library only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,difflib

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PID='relay001/continuation_016_explicit_source'
INPUT=ROOT/'data'/f'{PID}.md'
REFS=ROOT/'data'/f'{PID}.refs'
MEM=ROOT/'memory'/PID
def sha(b):return hashlib.sha256(b).hexdigest()
def put(name,s):
    (HERE/name).write_text(s,encoding='utf-8',newline='\n')
def putj(name,obj):put(name,json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
binding=json.loads((REFS/'REFS_BINDINGS.json').read_text(encoding='utf-8-sig'))
expected={}
def walk(x):
    if isinstance(x,dict):
        if 'staged_relative_path' in x and 'sha256' in x:expected[x['staged_relative_path']]=x['sha256'].lower()
        for v in x.values():walk(v)
    elif isinstance(x,list):
        for v in x:walk(v)
walk(binding)
complete=[
 'LANE_OBJECTIVE.md','REFERENCE_SCOPE.md','FIRST_READ_INDEX.md',
 'new/PROOF_NEW.md','new/SOURCE_AUDIT.md','new/RESULT.md','new/RESUME.md',
 'authors/tangent/PROOF.md','authors/all_orders/STATEMENT.md','authors/all_orders/PROOF.md',
 'authors/all_orders/ADVERSE_CHECKS.md','authors/all_orders/SOURCES_AND_SCOPE.md',
 'local_mellin/STATEMENT.md','local_mellin/PROOF.md','spectral/STATEMENT.md','spectral/PROOF.md']
rows=[]
for rel in complete+['REFS_BINDINGS.json','new/SOURCE_BINDINGS.json']:
    data=(REFS/rel).read_bytes();digest=sha(data);ex=expected.get(rel)
    if ex is not None:assert digest==ex,rel
    rows.append({'matching_path':str((REFS/rel).relative_to(ROOT)).replace('\\','/'),
      'bytes':len(data),'sha256':digest,'expected_staged_sha256':ex,
      'binding_matches':None if ex is None else True,
      'read_scope':'complete mathematical text read' if rel in complete else 'provenance/index portions read; no mathematical theorem imported from manifest',
      'outside_origin_paths_followed':False})
input_bytes=INPUT.read_bytes()
original_len=binding['original_problem']['bytes']
original=input_bytes[:original_len]
assert sha(original)==binding['original_problem']['sha256']
(HERE/'ORIGINAL_PROBLEM.md').write_bytes(original)
putj('SOURCE_BINDINGS.json',{'created_utc':datetime.now(timezone.utc).isoformat(),
 'problem_id':PID,'input':{'path':str(INPUT.relative_to(ROOT)).replace('\\','/'),'bytes':len(input_bytes),'sha256':sha(input_bytes)},
 'native_contract':{'path':'AGENTS.md','sha256':sha((ROOT/'AGENTS.md').read_bytes())},
 'sources':rows,'scope':'Only matching staged bytes used. No source status or historical verifier is a premise.'})
immediate=[json.loads(s) for s in (MEM/'immediate_conclusions.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
first=next(x for x in immediate if x['record'].get('kind')=='mandatory_original_first_initial_assessment')
events=[json.loads(s) for s in (MEM/'events.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
gate=next(x for x in events if x.get('record',{}).get('event')=='both_original_first_saves_completed_before_any_matching_reference_access')
assert sha((HERE/'INITIAL_ASSESSMENT.md').read_bytes()).upper()==gate['record']['assessment_sha256']
putj('GATE_RECEIPT.json',{'problem_id':PID,'native_memory_save':first['timestamp_utc'],
 'assessment_file_save_utc':gate['record']['assessment_save_utc'],
 'assessment_file':gate['record']['assessment_path'],
 'assessment_sha256':gate['record']['assessment_sha256'],
 'both_saves_recorded_before_reference_access_utc':gate['timestamp_utc'],
 'first_matching_content_read':'LANE_OBJECTIVE.md, REFERENCE_SCOPE.md, FIRST_READ_INDEX.md, in the subsequent sequential tool operation',
 'effective_backend_identity':'UNVERIFIED','helpers':0,'verifier_calls':0})
for a,b in [('owned_checks_v1.py','owned_checks_v2.py'),('owned_checks_v2.py','owned_checks_v3.py'),('assemble_packet.py','assemble_packet_v2.py')]:
    aa=(HERE/a).read_text(encoding='utf-8').splitlines(keepends=True)
    bb=(HERE/b).read_text(encoding='utf-8').splitlines(keepends=True)
    put(a[:-3]+'_to_'+b[:-3]+'.diff',''.join(difflib.unified_diff(aa,bb,fromfile=a,tofile=b)))
order=['SOURCE_DEFINITION.md','PROOF_KERNELS.md','PROOF_TELESCOPES.md','PROOF_BOREL.md']
head=('# Complete explicit-source candidate blueprint\n\n'
      'Terminal verdict: CHECKPOINT. Delivery: complete auxiliary CANDIDATE for independent root review. '
      'No verifier was called; no verified label is asserted.\n\n'
      'RH_MODE=RETHLAS_ONLY; one lead; requested gpt-6-astra/ultra; effective backend identity UNVERIFIED. '
      'The original-first native-memory and disk gate is recorded in GATE_RECEIPT.json.\n\n')
combined=head+'\n\n'.join((HERE/name).read_text(encoding='utf-8') for name in order)
combined+='\n\n# theorem original-target\n\n## statement\n\n'+original.decode('utf-8')
combined+='\n\n## proof status\n\nThe unchanged original alternatives A and B are unresolved. The preceding candidate is an auxiliary signed-source theorem only. It does not supply a whole-class uniqueness proof or a complete exactly admissible physical pair. The sole first open original arrow is the passage from this designated compatibility obstruction to either original physical alternative; no such implication is asserted. The later task-specific no-verifier instruction overrides the original protocol\'s internal-verifier request for this run.\n'
put('blueprint.md',combined)
putj('STATE_DELTA.json',{'problem_id':PID,'terminal_verdict':'CHECKPOINT','delivery_kind':'COMPLETE_AUXILIARY_CANDIDATE',
 'RH_MODE':'RETHLAS_ONLY','requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','effective_backend_identity':'UNVERIFIED',
 'history_visibility':'original input, then gated complete matching staged references and public primary background only',
 'original_done_when_met':False,'bounded_lane_candidate_complete':True,'independent_verification_run':False,
 'claim_promotion':False,'canonical_control_edits':False,'git_actions':False,'goal_actions':False,
 'candidate_claims':[{'id':'B17','status':'AUTHOR_CANDIDATE','statement':'Complete explicit Psi1 has the signed tangential Borel asymptotic in PROOF_BOREL.md B17, including the complete R1 and full Q.'},
 {'id':'B19_TRANSFER','status':'AUTHOR_CANDIDATE','statement':'For every whole error with the stated seventh-factorial coefficient envelope, Psi1+E has exact exponential type b.'},
 {'id':'K6_K17','status':'AUTHOR_CANDIDATE','statement':'Direct integer Bessel kernels and uniform full parity/angular/commutator kernel closure.'},
 {'id':'T1_T5','status':'AUTHOR_CANDIDATE','statement':'Exact fixed-coefficient two-wall telescopes with prescribed finite heads.'}],
 'first_open_arrow':'The scoped auxiliary compatibility obstruction does not imply original whole-class uniqueness or construct an exactly admissible equal-data physical pair.',
 'additional_application_boundary':'No new audit of the old M02 inverse or a particular unreduced solution/error identity is asserted.',
 'artifacts':order+['blueprint.md','RESULT.md','RESUME.md','METHOD.md','ADVERSE_CHECKS.md','EXPLORATION.md','SOURCE_BINDINGS.json','GATE_RECEIPT.json','DEPENDENCY_GRAPH.mmd'],
 'rejected_or_failed_attempts':['Radial differentiation of wall-only telescopes is invalid.','owned_checks_v1.py failed because mpmath is absent; raw failure preserved.'],
 'no_helpers':True,'no_other_model_calls':True,'no_verifier':True})
put('RETRIEVAL_SCOPE.md', '# Primary retrieval scope\n\nA public web background query was made: `site.dlmf.nist.gov spherical Bessel functions recurrence j n y n Wronskian`. It located [DLMF 10.50](https://dlmf.nist.gov/10.50), [DLMF 10.51](https://dlmf.nist.gov/10.51) and [DLMF 10.49](https://dlmf.nist.gov/10.49). No paper theorem or webpage prose is imported. The relevant exact integer identities and all sectorial estimates are proved in the owned packet. No native theorem-search model call, helper, paid API or verifier was invoked. The task-specific one-lead/no-other-model-call constraint was retained.\n')
readout={'created_utc':datetime.now(timezone.utc).isoformat(),'matching_reference_files_bound':len(rows),
 'staged_hash_matches_checked':sum(x['binding_matches'] is True for x in rows),
 'original_problem_bytes':len(original),'original_problem_sha256':sha(original),
 'blueprint_bytes':len((HERE/'blueprint.md').read_bytes()),'blueprint_sha256':sha((HERE/'blueprint.md').read_bytes()),
 'verification_run':False,'delivery_kind':'COMPLETE_AUXILIARY_CANDIDATE'}
putj('ASSEMBLY_READOUT.json',readout)
print(json.dumps(readout,indent=2))

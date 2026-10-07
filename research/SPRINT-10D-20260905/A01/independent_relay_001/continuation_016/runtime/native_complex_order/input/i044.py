"""Prepare one new matching native generation task. Never start a process.
All writes are under the new problem's matching data/ref/log roots.
"""
from pathlib import Path
import json,hashlib,datetime
HERE=Path(__file__).resolve().parent
W=HERE.parents[3]
assert W.name=='generation'
B=W.parent.parent
PID='relay001/continuation_016_complex_order';NAME=PID.split('/')[-1]
DATA=W/'data/relay001'/f'{NAME}.md';REF=W/'data/relay001'/f'{NAME}.refs';LOG=W/'logs'/PID
sha=lambda b:hashlib.sha256(b).hexdigest()
jb=lambda x:(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode('utf8')
assert HERE==LOG/'preparation'
assert not DATA.exists() and not REF.exists()
assert not (W/'results'/PID).exists() and not (W/'memory'/PID).exists()
assert set(p.name for p in LOG.iterdir())=={'preparation'}
REF.mkdir(parents=True,exist_ok=False)
original=B/'continuation_016/inputs/ORIGINAL_PROBLEM.md';original_bytes=original.read_bytes()
assert sha(original_bytes)=='a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3'
signed=W/'results/relay001/continuation_016_signed_transform'
actual=W/'results/relay001/continuation_016_actual_source'
oldref=W/'data/relay001/continuation_016_signed_transform.refs'
bridge=B/'continuation_016/complete_actual_source_candidate'
selected=[
 (signed/'PROOF.md','SIGNED_TRANSFORM_PROOF.md','Complete final signed-source transform, central/overflow theorem and full matched-amplitude estimate.'),
 (signed/'METHOD.md','SIGNED_TRANSFORM_METHOD.md','Complete requested mathematical method, actual diagnostics and their limitations; no verifier verdict is imported.'),
 (actual/'PROOF.md','ACTUAL_SOURCE_PROOF.md','Complete actual first-source reconstruction, both conjugate terms and every angular shell.'),
 (oldref/'TAIL_PROOF.md','TAIL_PROOF.md','Complete infinite inverse/tail/radiation comparison proof as staged for the signed lane.'),
 (oldref/'M02_COMPLETE_PROOF.md','M02_COMPLETE_PROOF.md','Complete generic M02 predecessor, including its exact definitions and proof dependencies.'),
 (bridge/'AUTHOR_BRIDGE_REPAIR.md','NEW_AUTHOR_BRIDGE_REPAIR.md','Complete current new author proof of literal quadratic source, scalar coefficients/QTAIL and low y denominators.'),
 (bridge/'NEW_AUTHOR_CLARIFICATIONS.md','NEW_AUTHOR_CLARIFICATIONS.md','Complete current clarifications; relevant smooth-norm and stronger inner-D definitions/proofs are explicit.'),
]
for name in ('certify_blocks.py','radial_head_check.py','quadratic_base.py','matched_source.py','transform_checks.py','reduction_checks.py','transform_diagnostics.py','matched_transform_diagnostic.py'):
 selected.append((signed/name,'original_code/'+name,'Exact original native source bytes; inspect first and create a separately bound matching-lane adaptation before execution.'))
for name in ('block_02_certificate.json','radial_head_check.json'):
 selected.append((W/'logs/relay001/continuation_016_signed_transform'/name,'original_evidence/'+name,'Complete exact saved report tied to the original code; arithmetic evidence, not a fresh whole-proof verdict.'))
rows=[];cache={}
for src,name,role in selected:
 raw=src.read_bytes();cache[str(src)]=raw;dest=REF/name
 dest.parent.mkdir(parents=True,exist_ok=True)
 with dest.open('xb') as f:f.write(raw)
 assert dest.read_bytes()==raw
 rows.append({'source_path':str(src),'staged_relative_path':name,'staged_workspace_path':dest.relative_to(W).as_posix(),'bytes':len(raw),'sha256':sha(raw),'complete_original_byte_copy':True,'role':role})
assert rows[0]['sha256']=='620f6d01c84b715147f086e29f41f34bc75de5e086a2249a65c163a7b0c0f934'
assert rows[2]['sha256']=='c213a94074a8c093dc21e8229d01bb2daa114e74a19a9b88906651c4f26c3a50'
head=json.loads((REF/'original_evidence/radial_head_check.json').read_bytes())
cert=json.loads((REF/'original_evidence/block_02_certificate.json').read_bytes())
assert cert['source_sha256']==sha((REF/'original_code/certify_blocks.py').read_bytes())
assert head['source_sha256']==sha((REF/'original_code/radial_head_check.py').read_bytes())
assert head['certificate_module_sha256']==cert['source_sha256']
contract='''

## New matching native task: complex-order attack on the actual central sum

CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908; DEVICE=A; RH_MODE=RETHLAS_ONLY.
problem_id=relay001/continuation_016_complex_order.
reference_dir=data/relay001/continuation_016_complex_order.refs/.
Required configured lead: gpt-6-astra, reasoning effort ultra.
Effective backend identity is UNVERIFIED unless independently attested.

The complete original problem above is authoritative and remains unresolved.
This is a new single-lead research run. The source objects used below belong
to a complete author candidate currently undergoing a separate M97R fresh
review. They are NOT accepted premises merely because they were submitted,
called complete, accompanied by exact arithmetic, or discussed by an author.
Do not inspect that live review or import any prior verdict or acceptance.

### Mandatory original-first saved-assessment gate

Follow the actual workspace AGENTS.md, with the explicit user exceptions
below. Initialize native memory for this exact problem_id before reasoning.
Read and understand the full original problem in this input. BEFORE opening
ANY file in reference_dir (including the objective, scope or bindings),
write your own substantive initial assessment to native append-only memory
and save results/relay001/continuation_016_complex_order/INITIAL_ASSESSMENT.md.
Record the actual saved paths/timestamps in memory. Distinguish the original
alternatives, an auxiliary route, and a concrete first counterattack. Do not
manufacture a saved-before-read claim after references have been opened.

Only after that gate, read LANE_OBJECTIVE.md and REFERENCE_SCOPE.md in the
matching reference directory, then the complete selected mathematical proofs
and required definitions. They describe the actual full central signed sum
and the testable complex-degree/Gevrey route. Do not begin external search
before the matching reference reading required by AGENTS.md. Do not read
any other problem's results, memory, history, audit packet or live work.
Origin paths in binding manifests are provenance only, not read permissions.

### Explicit user scope overrides for this run

One fresh native lead only. Do not spawn helpers, call another model, call
verify_proof_service or any other verifier, or use recursive proving to evade
this rule. The root will separately submit the complete candidate and proof
for fresh verification. This overrides the upstream internal-verification,
recursive-delegation and verified-only stopping clauses for THIS assigned
run; it does not waive proof gates or authorize a verified status.
Never create blueprint_verified.md or a synthetic verification result.

Write only this exact problem's matching data/refs, results, logs and native
memory. Preserve the staged original reference bytes. New retrieval belongs
under the matching refs/retrieval directory; adapted code and actual outputs
belong under the matching results/logs. No changes to workspace AGENTS.md,
skills, configuration, other lanes, Git, Goal, B, publication or account state.
No publishing, reset redemption, purchase, installation or upgrade.

Use the existing permitted interpreter when computation is necessary:
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
This permits executing that installed runtime, not inspecting external
filesystem contents. Use -B, preserve all actual outputs and failures, and
do not rerun a source that writes into an old lane. The exact staged code has
its old output paths: inspect it and create a separately archived, explicitly
diff-bound matching-lane version before execution. Original source hashes
and new execution hashes must remain distinct. Do not install dependencies.

Make a substantive new mathematical attempt: derive and attack the relevant
analytic claims, ground nontrivial external claims using the native primary
search workflow, and compute where this can discriminate a real hypothesis.
Do not merely restate an old obstruction. No minimum time, token budget or
minimum number of steps is imposed. At a complete candidate, or after
substantial research that isolates a genuinely new precise first gap, save
the complete scoped result and stop as CANDIDATE or CHECKPOINT for the root.
Do not force a false endpoint or loop merely to consume resources.

Persist complete statements/proofs, dependencies, adverse tests, primary
source statements and applicability, exact code and actual output, all real
failures, METHOD, RESULT, RESUME, STATE_DELTA and checksums. Every accepted
proof premise needs a complete proof or a fully checked primary theorem.
Keep the full original target in the final target section and state its
status truthfully; an auxiliary theorem is not either original alternative.
'''
data=original_bytes+contract.encode('utf8')
with DATA.open('xb') as f:f.write(data)
objective=(HERE/'LANE_OBJECTIVE.template.md').read_bytes();scope=(HERE/'REFERENCE_SCOPE.template.md').read_bytes()
(REF/'LANE_OBJECTIVE.md').write_bytes(objective);(REF/'REFERENCE_SCOPE.md').write_bytes(scope)
agents=W/'AGENTS.md';launch_convention=B/'.runtime/run_native_c016_signed_transform.ps1'
bindings={'problem_id':PID,'state':'PREPARED_NOT_LAUNCHED','reference_dir':REF.relative_to(W).as_posix(),
 'input_path':DATA.relative_to(W).as_posix(),'input_bytes':len(data),'input_sha256':sha(data),
 'original_problem':{'source_path':str(original),'bytes':len(original_bytes),'sha256':sha(original_bytes),'exact_input_prefix_preserved':data.startswith(original_bytes)},
 'actual_generation_contract':{'source_path':str(agents),'sha256':sha(agents.read_bytes()),'read_tool':'d5b2c6'},
 'launcher_convention_read':{'source_path':str(launch_convention),'sha256':sha(launch_convention.read_bytes()),'read_tool':'520835','old_mathematical_prompt_not_copied':True},
 'selected_complete_original_references':rows,
 'new_task_files':[{'path':'LANE_OBJECTIVE.md','bytes':len(objective),'sha256':sha(objective)},{'path':'REFERENCE_SCOPE.md','bytes':len(scope),'sha256':sha(scope)}],
 'complete_original_code_certificate_bindings_match':True,'native_initial_assessment_created':False,'native_memory_initialized':False,
 'model_process_started':False,'verifier_called':False,'public_files_written':False,'account_state_changed':False,
 'upstream_candidate_status':'Complete author objects currently under separate M97R fresh review; no PASS or verdict premise supplied.',
 'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(REF/'REFS_BINDINGS.json').write_bytes(jb(bindings))
for z in rows:assert Path(z['source_path']).read_bytes()==cache[z['source_path']] and (W/z['staged_workspace_path']).read_bytes()==cache[z['source_path']]
assert agents.read_bytes() and DATA.read_bytes()==data
ref_files=sorted(p for p in REF.rglob('*') if p.is_file());checks=''.join(sha(p.read_bytes())+'  '+p.relative_to(REF).as_posix()+'\n' for p in ref_files).encode();(REF/'CHECKSUMS.sha256').write_bytes(checks)
receipt={'status':'NATIVE_COMPLEX_ORDER_INPUT_PREPARED_NOT_STARTED','input_path':str(DATA),'input_sha256':sha(data),'reference_dir':str(REF),'selected_original_files':len(rows),
 'refs_bindings_sha256':sha((REF/'REFS_BINDINGS.json').read_bytes()),'refs_checksums_sha256':sha(checks),
 'original_prefix_exact':True,'source_code_certificate_hashes_match':True,'native_memory_or_assessment_created':False,'native_model_started':False,
 'results_root_absent':not (W/'results'/PID).exists(),'memory_root_absent':not (W/'memory'/PID).exists()}
(HERE/'PREPARATION_RECEIPT.json').write_bytes(jb(receipt));print(json.dumps(receipt,indent=2))

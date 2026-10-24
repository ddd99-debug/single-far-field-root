from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil
A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
for role in ['author_001','history_001','history_002']:
 r=json.loads((A/'runtime'/role/'RETURN.json').read_text())
 assert r['turn']['status']=='completed' and r['turn']['error'] is None
 assert json.loads((A/'runtime'/role/'CLOSE.json').read_text())['native_return_observed']
S=A/'native/author_001/results/W2'; F=A/'coordinator/review_packet_001'
if not F.exists():shutil.copytree(S,F)
else:
 for p in S.rglob('*'):
  if p.is_file():assert (F/p.relative_to(S)).read_bytes()==p.read_bytes()
for line in (F/'CHECKSUMS.sha256').read_text().splitlines():
 if not line.strip():continue
 h,n=line.split(None,1); n=n.strip().lstrip('*')
 assert sha((A/'native/author_001'/n).read_bytes())==h,(n,'author checksum mismatch')
W=A/'native/review_001'; C=W/'input/public_corpus'; C.mkdir(exist_ok=True)
for p in (A/'sources').iterdir():
 if p.is_file():shutil.copy2(p,C/p.name)
shutil.copytree(F,W/'input/frozen_W2')
for n in ['TASK.md','MATHEMATICAL_TARGET.md','EXECUTION_CONTRACT.md','EVIDENCE_AND_READING.md','SOURCE_LOCK.json']:
 shutil.copy2(A/'input'/n,W/'input'/n)
manifest={'at':now(),'run_id':'W2_PUBLIC_REVIEW_001','author_return_observed':True,'scope':'Independent public mathematical review only; native registration remains blocked','files':[]}
for p in sorted(F.rglob('*')):
 if p.is_file():manifest['files'].append({'path':str(p.relative_to(F)).replace('\\','/'),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())})
write(F/'FROZEN_OBJECT.json',manifest);shutil.copy2(F/'FROZEN_OBJECT.json',W/'input/FROZEN_OBJECT.json')
statement=(F/'STATEMENT.md').read_text(encoding='utf8');proof=(F/'PROOF.md').read_text(encoding='utf8')
prompt='''You are a fresh independent nonauthor native Rethlas mathematical reviewer for the finite W2 object. You did not author W1/W2. Request gpt-6-astra / ultra only, no fallback, no model helpers or recursive agents. There is one review in flight and no author currently running.

Run_id: W2_PUBLIC_REVIEW_001

Execution scope, explicitly authorized by fixed TASK section6 and EXECUTION_CONTRACT section4: public mathematical review only. Previous native memory, validation and persistence actions were denied by approval policy. Formal registration is NOT now established as legally available. Do NOT call or replay memory_init/query/append, validate_verification_output or write_verification_output; do not write any native verification.json or substitute registration file. Do not request escalated permissions, change configuration, or use another channel for a denied operation. Those native tools are intentionally unavailable for this public review. The upstream mathematical sequential-verification, reference-checking and synthesis duties still apply. Read the corresponding installed skills and use their mathematical methodology. This task-specific scope overrides only their impossible persistence steps; full native workflow must remain marked incomplete. If an external theorem requires inaccessible evidence, report the gap rather than fabricate a lookup. Existing exact primary-interface statements and full historical proofs are supplied.

Return your genuine final public JSON with verification_report(summary,critical_errors,gaps), verdict(correct or wrong), repair_hints. The owner records that public return with its exact submitted-object binding, separately from native output. correct iff zero mathematical errors AND gaps in the complete claimed conditional finite theorem; do not return correct merely because some algebra passes. Do not suppress a gap to satisfy a desired outcome. State precise conditional dependency scope and absence of numerical/formal/global CB conclusions in the summary.

Read input/EXECUTION_CONTRACT.md and input/EVIDENCE_AND_READING.md. Frozen exact object is input/frozen_W2; SHA/bytes in input/FROZEN_OBJECT.json. Original source files are in input/public_corpus, named by SHA. BOUND_SOURCE_INDEX.json and ADDITIONAL_CORE_INDEX.json map immutable GitHub paths and hashes. The frozen DEPENDENCIES.json gives source hash and actual mathematical use. Old correct labels are historical evidence, not mathematical premises. Read full original W1 PROOF, STATEMENT, PARAMETER_WINDOW and CORRECTIONS, and the complete repaired N37 fact (68ba416...); inspect all original sections of 9c/ac6/affc/a29 actually needed by W2. Do not inherit an old verdict instead of checking those interfaces. No need to audit unrelated history. Record exact personally read paths/ranges/EOF in public commentary before returning, distinguishing supplied from read. Bounded tool reads must be untruncated; no silent skipped proof portions. Do not modify the candidate.

Check the entire finite chain in order, especially: same W1 state/profiles and five eligibility conditions; full original X/Y kernels and two observation derivatives; whole C1 ball weak inverse, M2/M3 and all hidden-fluid/radiation terms; N37 real tensor, negative sign, all cross carriers and complete outgoing DtN; finite pre-N constants and t=alpha*N^-7/tau=alpha^2*N^-15; r=0 branch; whole real path, conormal/area/reach/zero-chart continuity, real microgeometry and all five reserves; endpoint upper/lower residual bounds; every fixed-order costs and honest W3 limit. Check preserved failed u^2tau path normalization and its replacement. Do not confuse finite symbolic forward constants with numerical certification or choose a new favorable state. If the theorem is only conditional on explicit inherited interfaces, verify exactly that conditional theorem and identify which part is not independently re-proved. Do not promote it to generally repeatable physical correction.

The exact submitted statement follows (including original proposal provenance):

<statement>
'''+statement+'''\n</statement>

The exact complete submitted proof follows. Verify all of it sequentially, not only its conclusion:

<proof>
'''+proof+'''\n</proof>
'''
dest=W/'input/ACTUAL_DISPATCH_STAGED_002.md';dest.write_text(prompt,encoding='utf8',newline='\n')
write(A/'coordinator/REVIEW_REQUEST_BINDING_001.json',{'at':now(),'run_id':'W2_PUBLIC_REVIEW_001','statement_sha256':sha((F/'STATEMENT.md').read_bytes()),'proof_sha256':sha((F/'PROOF.md').read_bytes()),'object_manifest_sha256':sha((F/'FROZEN_OBJECT.json').read_bytes()),'prompt_sha256':sha(dest.read_bytes()),'public_independent_review_only':True,'native_registration':'BLOCKED; NOT_REPLAYED','author_separation':True})
contract=json.loads((A/'RUN_CONTRACT.json').read_text());contract.update(status='FROZEN_REVIEW_PREPARED',history_batches_started=2,review_jobs_prepared=1)
write(A/'RUN_CONTRACT.json',contract)
print(json.dumps({'frozen_files':len(manifest['files']),'prompt_bytes':dest.stat().st_size,'statement_sha256':sha((F/'STATEMENT.md').read_bytes()),'proof_sha256':sha((F/'PROOF.md').read_bytes()),'model_requests_started':0}))

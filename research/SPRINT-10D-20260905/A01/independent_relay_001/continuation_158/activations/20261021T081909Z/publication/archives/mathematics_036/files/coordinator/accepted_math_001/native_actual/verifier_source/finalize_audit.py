"""Validate and complete local audit artifacts after the blocked MCP write."""
from audit_local import ROOT, OUT, MEM, RUN, GEN, record
import json, shutil, hashlib

payload=json.loads((OUT/'verification.json').read_text(encoding='utf-8'))
assert set(payload)=={'verification_report','verdict','repair_hints'}
r=payload['verification_report']
assert set(r)=={'summary','critical_errors','gaps'} and isinstance(r['summary'],str)
assert isinstance(r['critical_errors'],list) and isinstance(r['gaps'],list)
for x in r['critical_errors']+r['gaps']:
    assert isinstance(x,dict) and isinstance(x['location'],str) and isinstance(x['issue'],str)
assert payload['verdict']==('wrong' if r['critical_errors'] or r['gaps'] else 'correct')
assert (payload['repair_hints']=='')==(payload['verdict']=='correct')
for channel in ('statement_checks','reference_checks'):
    for line in (MEM/(channel+'.jsonl')).read_text().splitlines():
        x=json.loads(line)['record']
        assert not x.get('critical_errors') and not x.get('gaps')

old=json.loads((OUT/'audit_replay.json').read_text())
retry=json.loads((OUT/'audit_retry.json').read_text())
completed={x['script']:x for x in old if x['exit_code']==0 and x['complete_json_equal']}
completed.update({x['script']:x for x in retry if x['exit_code']==0 and x['complete_json_equal']})
assert len(completed)==25
exact=json.loads((OUT/'exact_replay.json').read_text())
assert len(exact)==6 and all(x['exit_code']==0 for x in exact)
selected=json.loads((OUT/'selected_nodes_summary.json').read_text())
assert selected['all_bitwise_equal'] and selected['surface_nodes']==28800 and selected['point_nodes']==4608
core=json.loads((OUT/'independent_evidence_core.json').read_text())
assert core['frozen_generation_files_unchanged']==575 and core['source_hashes_070_checked']==110

validation={'schema_valid':True,'strict_verdict_rule_valid':True,'statement_items':34,'deduction_checks':184,'reference_items':5,'critical_errors':0,'gaps':0,'six_physical_reconstructions_successful':True,'exact_audit_objects_reconstructed':25,'selected_node_scope':selected,'frozen_files_unchanged':575,'internal_source_hash_bindings_checked':110,'remote_validator_and_writer':'Both returned approval required / approval policy never; no remote output claimed.','local_output':'verification.json written and parsed successfully'}
(OUT/'VALIDATION.json').write_text(json.dumps(validation,indent=2),encoding='utf-8')
record('events',{'event':'operational_failure_resolution','details':'The 18 initial path/import failures were resolved by a shorter fresh scratch path; every target then matched exactly. The C157 raw-l1 check was corrected to match the actual paid floating reduction. Connector approval blocks remain operational limitations, not mathematical failures. No server bypass or helper was used.'})
record('events',{'event':'local_output_written','path':f'results/{RUN}/verification.json','schema_valid':True,'mcp_validate_and_write':'blocked by never-approval policy','archive_scope':core['outside_generation_packet_manifest']})
record('verification_reports',payload)

result='''# A158 independent verification result

Terminal verdict: PROVED

This verdict concerns the stated mathematical implication from the explicit arithmetic premises and the actual supplied frozen certificate data. The JSON verdict is `correct`. No canonical claim state, publication status, or root decision is changed.

## Statement and hypotheses

The obstacle remains K={sum_j(x_j^4+x_j^2)<1}, with D_rho=rho K and coefficient-one incident plane waves. Separation of the complete complex far fields holds for the six signed coordinate axes, every 0<rho<1 and every 0<k<=20. The exact negative pairing and positive distance from the complete shell eigenspace's normal-trace image follow at each parameter. No common lower bound on the open parameter domain is claimed.

The numerical implication assumes binary64 nearest basic arithmetic, correctly rounded sqrt, gradual underflow, no overflow, classical real dot products with the stated association/FMA scope, and exact integer/Fraction arithmetic. The explicit trigonometric polynomial, conversion errors, actual operation graphs and continuous tails are included. Hardware/compiler conformance and Lean formalization are not asserted.

## Dependencies and proof check

The C155 carrying proof was reconstructed through its actual density, analytic rotation family, full outgoing tail, same-branch quartic escape, collision symmetry component, and strict radial/angular energy inequality. The C157 proof was checked only on its original closed box; its numerical core was independently assembled. Old acceptance metadata was not used as a proof premise.

For C158, the source inclusions and exact PDE field preserve the original geometry and incident normalization. One-coordinate holomorphic bounds pay the spatial interpolation and frequency tails. The true chart metric, area Jacobian, symmetry multiplicities and weighted polynomial quadrature yield continuous physical G,T bounds. The actual orbit-summed surface graph and full point Horner/DCT graph have separately paid error budgets. Observation rectangles include their full rho/frequency interiors and endpoints.

The primary Spence multiplier identity was checked with its normal convention and outgoing limit. It yields the normal derivative estimate; both Green terms and both derivative-kernel contributions give the uniform 29G+8T/5 transfer. All six resulting physical margins are strictly positive.

The exact 1122-leaf ledger has 44 ratio, 531 energy, 6 original C157 and 541 new whole-leaf band-union responsibilities, with zero unpaid cells. Independently, C155 excludes rho>=33/40 at k<=20; the remaining rectangle maps into [87/8,33/2], contained in the six closed bands. This second complete implication does not need the C157 physical-box theorem. Both arguments retain k=20 and all seams.

Rellich and exterior uniqueness identify a nonzero true trace with inequality of the complete far fields. Green identities give the negative pairing with coefficient -k in the specified normalization, and orthogonality to every member of the complete shell eigenspace gives the distance bound. Real signed-coordinate covariance transfers the e1 conclusion to all six original experiments without conjugation.

The detailed record is in SEQUENTIAL_REVIEW.md and the local memory channels: 34 ordered items with 184 deduction checks and five reference records. First unproved or false mathematical line: none identified. Mathematical critical errors: zero. Mathematical gaps: zero.

## Exact and numerical reconstruction

| Work | Executed scope | Result |
|---|---|---|
| Current physical certificates | All six complete saved objects, all surface patch indices and point coefficient matrices | Exact reconstruction agrees |
| Analytic/rounding/reduction/coverage | 25 exact objects, including all six analytic and both arithmetic audits, node-input/primitive/graph checks and full ledger | Entire JSON objects agree |
| C157 supplied numerical core | 192 stored surface stripes, 32 point rectangles, all stored DCT coefficients, G,T and physical margin | Reconstructed margin exceeds 701/1000 |
| Floating surface replay | Three full patches per family; 28800 nodes total | All saved maxima agree bit for bit |
| Floating observation replay | Three full rectangles per family; 4608 nodes total | All saved coefficient matrices agree bit for bit |
| Input integrity | All 575 supplied generation files; 110 SOURCE_HASHES_070 bindings | Unchanged / matching |

The floating replay is partial. It is not an all-node replay, and it does not replace the continuous analytic proof. Raw results, exact replay logs and the verifier source are retained. Every replay used a fresh verifier-owned copy preserving the generation layout; original inputs and outputs were not overwritten.

## Scope limitations and operational notes

The advertised outside-generation packet manifest is absent from the supplied c158_submission_001 directory. Some historical C157 driver, benchmark and superseded audit artifacts referenced by its old archival combiner are also absent. independent_evidence_core.json lists them explicitly. The current mathematical inputs and source bindings were checked, and the provided C157 numerical core was reconstructed; no full historical archival-combiner or external archive-provenance attestation is claimed. These archival omissions do not supply a missing step in the independent direct C155-plus-six-band implication.

The theorem-search connector was attempted first as required, but the environment rejected it because approval is required and the policy is never. Built-in search then supplied the primary references. The memory, output-validator and output-writer connector calls were similarly blocked. The complete records and final schema-validated JSON were instead persisted inside the authorized workspace. No model helper was invoked. The configured model and reasoning effort are gpt-6-astra and ultra.

Initial long-path/import execution failures were repaired by using a shorter fresh scratch directory. One verifier check initially expected C157's saved final l1 reduction to be exact; checking its actual floating reduction against the available DCT rounding slack resolved that diagnostic. Neither event is evidence of a false mathematical statement.

## Reproduction

See REPRODUCTION.md for commands and scratch-layout precautions. FROZEN_INPUT_INVENTORY.json fixes the actual audited input bytes. CHECKSUMS.sha256 covers verifier-produced files and copied evidence, relative to the verification workspace. STATE_DELTA.json records an audit result only; no control files were modified.
'''
(OUT/'RESULT.md').write_text(result,encoding='utf-8')

delta={'run_id':RUN,'RH_MODE':'AUDIT_RH','history_visibility':'submitted proof and supplied frozen evidence only','terminal_verdict':'PROVED','verification_verdict':'correct','scope':'The stated A158 implication under its explicit arithmetic premises and actual supplied frozen certificate data','canonical_control_changes':[],'claim_promotions':[],'root_adjudication':'reserved for root; this file is an audit result, not a canonical-state mutation','first_open_mathematical_arrow':None,'first_unsupported_line':None,'model_backed_helpers':0,'configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','limitations':['Partial floating-node replay, with exact reconstruction of all saved current certificates and coverage.','No compiler/hardware conformance or Lean proof.','No external archival provenance attestation; absent historical artifacts are listed.','MCP connectors blocked by never-approval policy; local persistence and primary-source retrieval fallback used.']}
(OUT/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2),encoding='utf-8')

graph='''flowchart TD
  A[Original quartic geometry and unit incident wave] --> B[C155 actual-density continuation and complete outgoing tail]
  B --> C[Small-ratio exclusion including endpoint]
  A --> D[C155 collision symmetry projection and strict energy bound]
  C --> E[Low-frequency exclusion]
  D --> E
  D --> F[Exclude rho at least 33/40 for k at most 20]
  C --> G[Remaining closed rectangle]
  E --> G
  F --> G
  H[Six actual dyadic source inputs] --> I[Exact exterior PDE fields]
  H --> J[Actual arithmetic graphs and exact error audits]
  A --> K[Complex charts and source-distance geometry]
  K --> L[Continuous spatial and frequency tails]
  J --> M[Full saved surface and point data reconstruction]
  L --> N[Continuous physical G,T and point lower bounds]
  M --> N
  O[Primary multiplier identity and full Green representation] --> P[29G plus 8T/5 transfer]
  I --> P
  N --> Q[Six strictly positive physical observation bands]
  P --> Q
  G --> R[Direct closed rectangular coverage]
  Q --> R
  S[C157 original-box carrying proof and supplied core] --> T[1122-leaf original ledger]
  C --> T
  D --> T
  Q --> T
  R --> U[Original e1 nonzero outer trace]
  T --> U
  U --> V[Rellich and uniqueness: complete far-field separation]
  A --> W[Signed-coordinate covariance]
  V --> X[All six axes and original endpoints]
  W --> X
  X --> Y[Shell Green identities and complete eigenspace orthogonality]
  Y --> Z[Negative pairing and positive trace-image distance]
'''
(OUT/'DEPENDENCY_GRAPH.mmd').write_text(graph,encoding='utf-8')

repro='''# Reproduction of this verifier run

Use a new writable verification workspace containing the frozen data/c158_submission_001/generation tree and the verifier_source scripts copied to its root. The scripts deliberately refuse to overwrite scratch trees; do not rerun them in the present finished workspace. Keep the generation layout intact. The original producer entry points can write beside themselves, so run them only through the supplied scratch-copy wrappers.

The recorded exact-only interpreter is C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe. The NumPy interpreter is C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe, with NumPy 2.3.5 observed. These runtime observations do not certify arithmetic conformance. The scripts record subprocess exit codes and raw logs. The numerical replay caps BLAS/OpenMP threads at two.

From the fresh workspace, execute in order (replace python with an appropriate absolute executable; the replay wrappers retain the observed interpreter paths):

```text
python audit_local.py init
python replay_exact.py
python replay_audits.py
python replay_audits_v2.py
python replay_selected_nodes.py
python audit_evidence_core.py
```

replay_exact.py reconstructs all six current saved physical objects without floating-node evaluation. replay_audits.py creates a distinct copy and runs 25 exact producers; the original Windows path limit was encountered for 18 jobs. replay_audits_v2.py retries only failed jobs in a shorter fresh layout, without changing their source, and compares entire JSON outputs. If the initial jobs all succeed in another environment, there are no failed jobs to retry.

replay_selected_nodes.py reevaluates the complete 1600 nodes in the three surface patches (0,-1,8,8), (0,1,15,15), (1,1,15,0) for each family, and all 256 nodes in point rectangles (0,0), (7,31), (4,16) for each family. It saves reconstructed maxima and coefficient matrices and compares exact binary64 encodings. Total scope: 28800 surface and 4608 point nodes, not all nodes.

audit_evidence_core.py independently reconstructs the supplied C157 numerical core, verifies available internal bindings and checks that frozen inputs match the original scratch copy. Its C157 raw final l1 reduction comparison accounts for the separately paid floating reduction in that older graph.

persist_review.py records the human/model mathematical review performed in this sole verifier context; rerunning it is not a new independent mathematical audit. finalize_audit.py validates the already written JSON and packages the report. Neither script invokes a model or changes canonical state.

The exact completed current physical objects refer to all 256 surface patches and 256 point rectangles per family. Reconstructing their saved data is distinct from recomputing all their floating nodes. Full all-node numerical reproduction remains possible from the supplied inspected producer graphs but was not performed in this audit.
'''
(OUT/'REPRODUCTION.md').write_text(repro,encoding='utf-8')

source=OUT/'verifier_source';source.mkdir(exist_ok=True)
scripts=['audit_local.py','replay_exact.py','replay_audits.py','replay_audits_v2.py','replay_selected_nodes.py','audit_evidence_core.py','persist_review.py','finalize_audit.py']
for n in scripts: shutil.copyfile(ROOT/n,source/n)

checksum=OUT/'CHECKSUMS.sha256'
paths=set()
for d in (OUT,MEM,ROOT/'v158a'):
    paths.update(p for p in d.rglob('*') if p.is_file() and p!=checksum)
paths.update(ROOT/n for n in scripts)
rows=[]
for p in sorted(paths,key=lambda p:p.relative_to(ROOT).as_posix()):
    rows.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(ROOT).as_posix())
checksum.write_text('\n'.join(rows)+'\n',encoding='utf-8')
assert json.loads((OUT/'verification.json').read_text())==payload
print(json.dumps({'verification_file':str(OUT/'verification.json'),'verdict':payload['verdict'],'checksums':len(rows),'required_artifacts_present':all((OUT/n).exists() for n in ['RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CHECKSUMS.sha256','verification.json']),'validation':validation},indent=2))

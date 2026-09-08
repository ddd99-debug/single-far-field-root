"""Write the scoped round handoff only after all exact artifact checks pass."""
from pathlib import Path
import json,hashlib
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_006'
index=json.loads((lane/'VERIFICATION_INDEX.json').read_text(encoding='utf-8'))
accepted=[v for v in index['candidates'] if v['submission_status']=='COMPLETED']
assert len(accepted)==3 and all(v['native_verdict']=='correct' and v['critical_errors']==0 and v['gaps']==0 and v['verified_copy_identical'] for v in accepted)
frozen=json.loads((lane/'FROZEN_CHECK.json').read_text(encoding='utf-8'))
assert frozen['changed_or_missing']==[]
first='Exclude, or exactly realize as a distinct same-data pair, an ambiguity-producing bounded complex nonzero component with nonzero integer phase period under the full original plane-wave and whole-boundary conditions.'
result='''# Continuation006 result

Terminal verdict: CHECKPOINT

problem_id=relay001/main. RH_MODE=RETHLAS_ONLY. Original full fixed-plane-wave uniqueness or exact distinct physical same-data pair remains unresolved and unchanged.

Three fresh complete native proof packets returned correct with zero critical errors and zero gaps at verifier8093. These are scoped author-side proof checks, not controller publication, a final nonauthor audit, or original-goal verification.

## New mathematics

1. **Every distinct same-data pair requires trapped phase circulation.** In at least one physical exterior there is a bounded complex nonzero component excluded from the common unbounded exterior, with a nonzero integer phase period and both forward and backward incident-direction current. The bounded arctangent test excludes even an unbounded single-valued phase lift. The result includes arbitrary crossings and hidden common-exterior pockets. For nested pairs each nonempty added material component contains such a loop. A member with no bounded phase-period components contains the whole family; it is not thereby proved its only member. Complete proof: [circulation_v1](circulation_v1/blueprint_verified.md).
2. **Actual physical backflow does not close that obstruction.** The explicit smooth cup has backward current for every prescribed k,d. A sufficiently small scaled copy still has backward current while its whole exterior field has no zeros and admits a global phase. Static layer inversion, uniform frequency perturbation, positivity, phase patching and return to the original fixed k,d are proved in full. No changed incidence or numerical approximation is a premise. Complete proof: [bridge_tests_v2](bridge_tests_v2/blueprint_verified.md).
3. **Phase powers have an exact finite index.** The complete phase trial form is a circle Fourier form, with negative index 2m-1, radical dimension two and maximal nonpositive dimension 2m+1 for primitive winding multiplicity m. Infinitely many powers do not yield infinitely many low-energy directions. This is included in the same complete bridge_tests_v2 packet.
4. **Exact straight-product zero cells are impossible.** A bounded product cell with zero field on all caps and side walls forces a finite longitudinal sine expansion and a constant-coefficient directional ODE. Two-sided outgoing decay on complete exterior lines excludes any such local ODE for a nonempty physical obstacle, at every orientation. General curved cells are not reduced to products. Complete proof: [product_cell_v1](product_cell_v1/blueprint_verified.md).

## Evidence and limitations

Each accepted folder contains the full statement, complete proof, exact saved request, entire native tool response, unchanged structured verification JSON, and a byte-identical scoped verified copy. The rejected-version policy was respected: no verifier rejected a candidate in this round; the complete prepared bridge_tests_v1 input is preserved as NOT_RUN because the stronger low-frequency proof was added before submission. No nonexistent verdict is assigned to it.

All complete carrying proof blocks are included in the second request and checked byte for byte by COMPLETE_PACKET_AUDIT.json. Prior verifier labels and the finite complex-source coordination statement are not mathematical premises.

RESEARCH_ATTEMPTS.md records the actual derivations and failures. The sphere scripts and raw exploratory output are preserved in current_helper/; they are not numerical certificates. CURVED_CELL_EXTENSION_TEST.md is a supplementary exact author-side diagnostic, not separately native verified and not used in any accepted theorem. The helper's earlier and final reports remain intact; PRODUCT_CELL_REVIEW.md records its final independent screen.

There is no full original proof and no exact distinct physical same-data pair. Original blueprint files, targets, prior proofs, failures, source packets and certificates are preserved. Canonical control, Git/GitHub, B, runtime, model policy and Goal state were not changed.

## First open arrow

'''+first+'''

## Reproducibility and freeze

Run audit_complete_packets.py with the existing authorized Python to check exact submitted text, unchanged native structured reports, complete source embeddings, and verified-copy bytes. Run freeze_audit.py verify to check the captured prior-file baseline. These are artifact checks, not substitutes for the actual native proof checks.

'''+str(frozen['prior_file_count'])+''' prior input/result/source files were checked unchanged. FROZEN_CHECK.json records the actual audit. CHECKSUMS.sha256 inventories this continuation, including exact candidates, proofs, native reports, sources/search records, scripts and raw logs. All new research files are under continuation_006/; native memory was appended with the same problem_id.
'''
resume='''# Resume continuation006

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY. Same independently initialized native A lead; authorized staged history already completed, never reset to a new blind context. Model remains gpt-6-astra / ultra for every role. Parent plus one sequentially reused helper; no descendants. Existing packages only. Controller owns publication and Goal state.

Read RESULT.md, RESEARCH_ATTEMPTS.md, VERIFICATION_INDEX.json and the complete accepted proofs. The current exact input is data/relay001/continuation_006.md; original immutable target is data/relay001/original.md and reference_dir is data/relay001/main.refs/continuation006/. Do not edit any previous continuation or source. This completed continuation should also be treated as frozen when a later continuation is authorized.

The fresh accepted packets are circulation_v1, bridge_tests_v2 and product_cell_v1; each returned native correct with zero critical errors/gaps. bridge_tests_v1 was prepared but NOT_RUN, never rejected or accepted. All requests and true native outputs are retained. No global original blueprint_verified.md was created.

The new obstruction for every possible pair is a bounded excluded complex nonzero component carrying nonzero phase period. The arctangent cutoff removes the old unbounded-lift loophole. Conserved current also forces local backflow and zero incident-plane flux, but actual small physical cups exhibit backflow without any zero or phase period. The entire phase-function trial form has finite nonpositive index. Straight-product full-zero cells are excluded by longitudinal ODE rigidity, but a general curved zero separator does not inherit that constant-coefficient reduction.

Do not restore current positivity, backflow-implies-vortex, infinite phase-power nonpositive index, arbitrary curved-cell product separation, or the frozen false shell-to-imaginary-DtN range bridge. Do not substitute a finite-source or Herglotz field for the original coefficient-one plane. Controller workers already cover Herglotz-to-plane shape continuation and boundary analyticity; these new results were complementary.

First open arrow: '''+first+'''

The supplementary sinc-ball curved-cell diagnostic is author-side only, not a separately native verified theorem and not a carrying premise. No physical same-data pair has been produced. Artifact checks verified all captured prior files unchanged; exact final inventory is CHECKSUMS.sha256. Native memory contains the derivations, failed paths, actual unchanged reports and branch states under relay001/main.
'''
delta={'problem_id':'relay001/main','continuation':'006','terminal_verdict':'CHECKPOINT','RH_MODE':'RETHLAS_ONLY','history_visibility':'same independently initialized A lead; current authorized local packet and explicit source reads','model':'gpt-6-astra','reasoning_effort':'ultra','original_goal_resolved':False,'original_target_changed':False,'canonical_control_edited':False,'git_or_github_mutated':False,'goal_state_mutated':False,'B_contacted_or_changed':False,'runtime_or_packages_changed':False,'new_output_root':'results/relay001/main/continuation_006/','native_checks':accepted,'prepared_not_run':['bridge_tests_v1'],'new_scoped_claims':['Arbitrary same-data ambiguity requires bounded excluded complex component with nonzero phase period and current reversal','Exact phase trial quadratic form with finite index','Exact physical cup backflow at every k,d','Exact small scaled physical cup with backflow but no exterior zeros or phase periods','No local constant-direction ODE and no full straight-product zero cell for nonempty physical obstacles'],'supplementary_unverified_diagnostic':'CURVED_CELL_EXTENSION_TEST.md; not a carrying premise','first_open_arrow':first,'prior_file_count':frozen['prior_file_count'],'prior_files_changed':len(frozen['changed_or_missing']),'baseline_sha256':frozen['baseline_sha256'],'requires_controller_final_nonauthor_audit':True}
graph='''flowchart TD
  P[Original coefficient-one plane + full Dirichlet + outgoing] --> C[Compact modulus cutoffs and phase/current identities]
  P --> E[Matching only on common unbounded exterior]
  C --> W[Bounded nonzero component has nonzero integer phase period]
  C --> J[Zero compact current integral and all incident slice fluxes]
  E --> A[Distinct pair forces an excluded bounded nonzero component]
  W --> N[New necessary obstruction for any distinct pair]
  A --> N
  J --> N
  C --> F[Exact phase-function circle quadratic form]
  F --> FI[Finite nonpositive index: no infinite-power contradiction]
  P --> CUP[Explicit smooth cup: exact aperture flux]
  CUP --> BF[Actual physical backflow at every k,d]
  V[Static Newton energy inverse + explicit kernel perturbation] --> L[Uniform low-frequency far bound and inner positivity]
  L --> Z[No zeros and a global phase]
  Z --> SB[Exact fixed-k scaled cup: backflow without phase topology]
  BF --> SB
  P --> O[No local constant-direction ODE by two-sided outgoing decay]
  T[Hypothetical full straight-product zero cell] --> S[Finite longitudinal sine spectrum]
  S --> OX[Contradiction with physical ODE rigidity]
  O --> OX
  N -. full physical exclusion or exact same-data realization remains open .-> G[Original uniqueness or exact physical pair]
  FI -. does not close .-> G
  SB -. does not close .-> G
  OX -. general curved cells not reduced .-> G
'''
for name,body in [('RESULT.md',result),('RESUME.md',resume),('DEPENDENCY_GRAPH.mmd',graph)]:
    if (lane/name).exists(): raise RuntimeError('Refusing to overwrite '+name)
    (lane/name).write_text(body,encoding='utf-8')
(lane/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'terminal_verdict':'CHECKPOINT','accepted_scoped_packets':len(accepted),'prior_unchanged':frozen['prior_file_count'],'original_goal_resolved':False}))

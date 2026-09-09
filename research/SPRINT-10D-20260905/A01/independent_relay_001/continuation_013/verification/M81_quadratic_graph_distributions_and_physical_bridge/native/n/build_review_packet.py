"""Build a reviewable report from this run's actual findings; no frozen-source writes."""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
workspace=root.parent.parent
memory=workspace/'memory'/root.name
out=root/'audit_memory'
out.mkdir(exist_ok=True)
channels=['statement_checks','reference_checks','verification_reports','failed_checks','events']
records={}
for channel in channels:
    src=memory/(channel+'.jsonl')
    data=src.read_bytes() if src.exists() else b''
    target=out/src.name
    with target.open('xb') as f:f.write(data)
    records[channel]=[json.loads(line) for line in data.decode('utf-8').splitlines() if line.strip()]
with (out/'meta.json').open('xb') as f:f.write((memory/'meta.json').read_bytes())
errors=[];gaps=[]
for channel in ['statement_checks','reference_checks']:
    for entry in records[channel]:
        record=entry['record']
        errors.extend(record.get('critical_errors',[]))
        gaps.extend(record.get('gaps',[]))
assert not errors and not gaps
text='''# Complete independent verification

Terminal original verdict: CHECKPOINT

Native verification verdict: correct, for the explicitly scoped auxiliary candidate M81_quadratic_graph_distributions_and_physical_bridge.

RH_MODE=AUDIT_RH; Device A. Requested model policy: gpt-6-astra / ultra for lead and one bounded helper. Effective backend is not independently attested. The complete current statement, assembled proof, accompanying proof/code/certificate/failure/source-applicability records and staged T1–T4 support were reviewed. No earlier author, helper, M79/M80 or native verdict was a premise. No Lean or formal verification is asserted.

The complete sequential and reference findings below contain no critical mathematical error and no gap. All source and computation scope limits remain in force. The original fixed coefficient-one k,d inverse-obstacle problem is unchanged and unresolved.

## Accepted scope and evidence

- QG: every finite distributional order; either definite real symmetric quadratic form; omission of either axial pole; nonempty real-open zero trace. Entire division and support growth, smooth fixed-disk Dirichlet duality, flat-test pairing, normal-layer elimination and weighted pole obstruction all pass.
- PC: the stated full-sphere finite measure at k=1 has the exact entire paraboloid factor, stated ordinary-area total variation and a regular vertex. The all-point conclusion comes from the spectral Green identity. Its support fails the strict-cap condition and its wall is unbounded.
- VF: a real C2 critical graph, analytic Helmholtz W and two real vertical roots with nonzero sum, including repeated roots and singular zeros. Its complete bounded-wall corollary and exact opposing tests pass.
- SJ: the actual three-latitude measure matches the full second spatial jet and fails at the stated nonzero fourth trace coefficient.
- SW: every physical spherical radius and center, all distributional orders, arbitrary multiplicities and a missing angular open patch.
- PB: no direct open-exterior equality between an entire wave and a nonempty admissible obstacle's physical coefficient-one total field. Connected exterior continuation and entire-outgoing uniqueness supply the contradiction.
- SA: terminating single-atom propagator; affine-in-z and regular degree-at-most-four exclusions; all-degree definite-leading polynomial and cylindrical graph exclusions. The four rank tests retain quotient degree at most six.
- Staged T1–T4: normalized upper chart, qualifying plane/infinite-flat uniqueness, slanted exact test, all finite jets with norm cost, and complete-wall-to-local-real-analytic-common-factor reduction. General LG is not supplied by these statements.

## Fresh computation and source checks

All supplied mathematical controlling programs were extracted from the current prompt into a new verifier namespace and run with the installed interpreter and -B. The original namespaces were not accessed or modified. Source code, actual subprocess exit codes, stdout/stderr and output certificates are retained in computations/ and helper/.

Replays reproduced 155 graph assertions, all 210 radial-root bisections, 200 polynomial identities, 16 staged Fraction assertions, all four full rational matrices/ranks (168 columns and ranks; rows 232,210,236,310), and five Acb integrals. Parsed graph and integral JSON match the supplied certificates exactly. Infinite coefficient, parameter derivative and radial derivative tails were reconstructed independently; exact coefficient polynomials in lambda provide a separate evaluation. A fresh partitioned symmetry-reduced integral confirms the vertex derivative.

The displayed complex derivative error is bounded by sqrt(4.43^2+1.81^2)*10^-29 = 4.785498929...*10^-29 < 5*10^-29. This checks the joint complex bound. Requested quadrature tolerances were not substituted for actual enclosures.

The source sequence was theorem search first and primary web/PDF inspection next. Fresh downloaded PDFs match the supplied public hashes. Paley–Wiener sign and support hypotheses are confirmed in [Rigat–Wielonsky, Theorem 2.1](https://arxiv.org/pdf/2304.02318v1). Complete Theorem 1.1/proof and Schrodinger Section 4.2 were read to check the excluded layer-potential assumptions. [Srivastava, Section 4](https://arxiv.org/pdf/1507.02624) imposes cross-degree coefficient conditions, so its class is not simply axisymmetry. The other papers are correctly identified as contextual non-dependencies. Official [Arb integration documentation](https://arblib.org/acb_calc.html) confirms the callback and rigorous-enclosure requirements used here.

## Preserved failures and operational limits

The original V1 float-zero arithmetic failure was reproduced with exit 1 and the same AttributeError mechanism; V2 succeeds. Historical missing-SymPy output is retained as supplied history, not re-probed. COMPARISON's 'Chebyshev' term is an inaccurate method name: the actual proof is the explicit power-polynomial moment/cosine estimate, with no missing theorem dependency.

The supplied author postterminal inventory check remains a failed check with Python exit 1. Its one reported extra file is logs/relay001/continuation_013_graph_trace/final.md, 981 bytes, SHA256 22b8db6592d816db50769b37db3c106f01d007493a04348dbb2f7d7aec2c7bbf. The supplied observation says all listed hashes match. This verifier did not rerun the frozen seal/capture scripts, did not declare that inventory PASS, and does not claim independent possession or verification of unappended private files. Public source hash agreement and export integrity are not mathematical premises.

Extracted code blocks include the prompt's terminal newline. Their executed hashes are recorded honestly; the staged check_exact_algebra.py's extra terminal newline is the only difference from its supplied original source hash. No mathematical code was repaired in the controlling-program replay.

No installs, runtime replacement, package upgrades, paid/model API, environment modification, Device B action, Git/control edit, publication, merge or Goal-status operation occurred. The only downloads were primary mathematical literature into this run.

## First open arrow

Arbitrary finite-order positive-branch distribution with zero trace on a general exact real analytic critical graph outside the proved classes -> injectivity, or a counterexample satisfying every hypothesis.

No unsupported implication was found inside the accepted auxiliary scope. The arrow above remains deliberately open. General strict-cap complete bounded walls and both original physical alternatives remain unresolved; a physical conclusion would also require its own indirect argument.

## Reproducibility

Use C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B. Copy the retained sources into a fresh writable directory because their output files refuse overwriting (except the explicitly documented staged arithmetic helper). Run check_graph_mechanisms.py before check_paraboloid_integrals.py. V1 is expected to fail. The independent_certificate_audit.py additionally needs the SUPPLIED_*.json input snapshots and fresh replay JSON. helper/REPLAY_PROCESS_LOG.json and computations/REPLAY_RUNS.json preserve exact actual commands.

## Detailed sequential findings
'''
for entry in records['statement_checks']:
    r=entry['record'];text+='\n### '+r['location']+'\n\n'
    if r.get('hypotheses'):text+='Hypotheses: '+str(r['hypotheses'])+'\n\n'
    for step in r.get('deductions',r.get('steps',[])):text+='- '+step+'\n'
    if r.get('resolution'):text+='\n'+r['resolution']+'\n'
    if r.get('editorial_observation'):text+='\nEditorial observation: '+r['editorial_observation']+'\n'
    text+='\nCritical errors: none. Gaps: none.\n'
text+='\n## Reference applicability findings\n'
for entry in records['reference_checks']:
    r=entry['record'];text+='\n### '+r['location']+'\n\n'+r['context_expansion']+'\n\nSource: '+r['source_url']+'\n'
with (root/'RESULT.md').open('x',encoding='utf-8',newline='\n') as f:f.write(text)
state={'run_id':root.name,'candidate':'M81_quadratic_graph_distributions_and_physical_bridge','RH_MODE':'AUDIT_RH','device':'A','requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','effective_backend':'UNVERIFIED','verification_verdict':'correct','terminal_verdict':'CHECKPOINT','original_endpoint_solved':False,'general_LG_solved':False,'general_strict_cap_bounded_wall_solved':False,'accepted_auxiliary_claims':['QG','PC','VF','SJ','SW','PB','SA','staged T1-T4'],'first_unsupported_line_in_accepted_scope':None,'first_open_arrow':'General real analytic critical-graph injectivity for arbitrary finite-order positive-branch distributions outside proved classes, or an exact counterexample satisfying all hypotheses','critical_error_count':len(errors),'gap_count':len(gaps),'statement_check_count':len(records['statement_checks']),'reference_check_count':len(records['reference_checks']),'historical_failed_checks_preserved':len(records['failed_checks']),'graph_assertions':155,'root_bisections':210,'polynomial_identities':200,'staged_arithmetic_assertions':16,'finite_matrix_ranks':[168,168,168,168],'finite_matrix_rows':[232,210,236,310],'full_measure_integrals':5,'independent_tail_and_complex_error_audit':True,'author_inventory_check_status':'FAILED_AS_SUPPLIED_EXIT_1','formal_verification':False,'control_state_modified':False}
with (root/'STATE_DELTA.json').open('x',encoding='utf-8') as f:json.dump(state,f,indent=2)
print(json.dumps({'statement_checks':len(records['statement_checks']),'reference_checks':len(records['reference_checks']),'critical_errors':len(errors),'gaps':len(gaps),'result_bytes':(root/'RESULT.md').stat().st_size}))

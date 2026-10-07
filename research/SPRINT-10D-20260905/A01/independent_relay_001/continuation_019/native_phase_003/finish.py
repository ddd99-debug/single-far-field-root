"""Deterministic phase-003 report and byte-integrity materialization after author review.
Never edits any parent, frozen phase, control state, Git state or Goal.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
p=Path('\\\\?\\'+str(Path(__file__).resolve().parent))
reports=[]
for n in (1,2,3,4):
    req=json.loads((p/f'req{n}.json').read_text(encoding='utf-8'))
    raw=json.loads((p/f'resp{n}.json').read_text(encoding='utf-8'))
    v=raw.get('structuredContent')
    if not v:
        v=json.loads(next(c['text'] for c in raw['content'] if c['type']=='text'))
    assert not raw.get('isError',False)
    assert v['verdict']=='correct'
    report=v['verification_report']
    assert not report['critical_errors'] and not report['gaps']
    assert req['proof']==(p/f'proof{n}.md').read_text(encoding='utf-8')
    assert v['statement']==req['statement']
    reports.append(dict(request=f'req{n}.json',response=f'resp{n}.json',verdict=v['verdict'],critical_errors=0,gaps=0,
                        proof_sha256=hashlib.sha256(req['proof'].encode()).hexdigest()))
now=datetime.now(timezone.utc).isoformat()
first='Construct a convergent exact correction of the ACTUAL logarithmic-wall family on its deformed walls, including its finite resonance equations, preserving globally entire incidence and real admissible geometry, so that the complete wall residual is zero at a nonzero parameter.'
delta=dict(problem_id='c018_original/C018_NATIVE_LEAD_001',phase='003',contract_revision='A_INDEPENDENT_RELAY_V1_20260908',
           rh_mode='RETHLAS_ONLY',exposure='SAME_SESSION_POST_REVEAL_CONTINUATION',terminal_verdict='CHECKPOINT',original_status='UNRESOLVED',
           configured_model='gpt-6-astra',configured_effort='ultra',effective_backend_identity='UNVERIFIED',
           support_roles_activated_this_phase=0,canonical_promotion=False,frozen_artifacts_modified=False,
           new_results=['Complete actual J nonrapid for every longitudinal complex tilt of the specified first jet',
                        'Infinite entire incident correction repairs the complete second jet',
                        'One compatible all-order formal physical sequence',
                        'One actual smooth family with globally entire incidence and flat full far-field mismatch',
                        'Exact flat resonance-compatible boundary load outside the entire-plus-outgoing image',
                        'Logarithmic walls restore entire angular membership of the actual full residual and complete high-tail base interpolation'],
           independent_native_verifications=reports,first_open_arrow=first,
           downstream_obligation='An admissible exact equal-data continuation reaching the original coefficient-one plane, or a different complete original proof/counterpair.',
           stopping_basis='Researched deformed-operator/nonlinear inversion impasse after infinite-tail exclusion, constructive all-order repair, smooth summation, exact range counterattack, and logarithmic-wall restoration of actual residual angular membership; not a local-pass stopping rule.',
           created_utc=now)
(p/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2,ensure_ascii=False),encoding='utf-8')
result='''# CHECKPOINT

The original fixed-k, fixed-d, coefficient-one-plane uniqueness/counterpair problem remains **UNRESOLVED**. This is the same native session, phase 003; frozen earlier phases and canonical state are unchanged.

## New mathematical increment

- The **actual complete J is nonrapid for every complex longitudinal tilt** of the specified dipole first insertion. The proof retains every signed angular tail and checks the tilt carrier against the full M46 asymptotic. Reproving the old affine exclusion is not counted as new.
- An explicitly reconstructed **infinite entire incident correction repairs the full second jet**, including both whole zero-wall equations, real accelerations, outgoingness and both source reproductions. Exact flux supplies the remaining compatibility at **every order**, giving one compatible formal sequence.
- Explicit shrinking cutoffs realize that sequence as **one actual smooth physical family** with globally entire incidences and spatially analytic admissible obstacles. Its full far-field mismatch is flat at zero. This repairs summation in the permitted smooth class; it is not exact equal data.
- The nonlinear correction was tested: FLAT.md constructs an exact flat, spatially analytic, resonance-compatible load outside the entire-plus-outgoing radial range for every nonzero parameter. Thus flatness and all finite jets do not justify automatic residual inversion. This countertest is not identified with the constructed family's actual mismatch.
- That failure was repaired further: **logarithmic walls keep the complexified radii nonzero**. The actual common trial field then has complete boundary residuals holomorphic on all complex angular coordinates, including their full infinite tails and both critical poles. Every nonresonant mode has a genuine globally entire-plus-outgoing base interpolation. The remaining inverse must act on the actual deformed walls; it does not follow from this base interpolation or from compactwise near-identity.

## Exact scope and independent checks

All constructive claims explicitly assume the smooth complete m=0,2 first insertion W, whose nonempty prior realization is frozen in phase 002. Their fresh proofs rederive the needed factorial bootstrap and do not use an old PASS as a premise. The full selected proof closures and immutable actual requests/responses are:

| Object | Complete proof | Actual native request / response | Verdict |
|---|---|---|---|
| All-tilt J nonrange | proof1.md; closure.json; NORM.md clarifies the phase-compatible self-mode | req1.json / resp1.json | correct; zero errors/gaps |
| Infinite second jet and all-order sequence | proof2.md | req2.json / resp2.json | correct; zero errors/gaps |
| Smooth physical realization and exact flat-load range test, with all carrying proofs | proof3.md | req3.json / resp3.json | correct; zero errors/gaps |
| Logarithmic-wall repair and complete actual residual high-tail membership, with all carrying proofs | proof4.md | req4.json / resp4.json | correct; zero errors/gaps |

These are scoped author-side independent service checks, not original success or final root nonauthor adjudication. No rejection occurred in these four actual submissions; every request and response is retained. The exact Fraction computation check2.py passed 107 transcription identities; it is not an infinite-tail certificate. Primary sources and complete applicable proof readings are recorded in P2, P4, sources.json and bsource.json. No formalization was undertaken.

RESEARCH_MAP.md gives the bounded four-group semantic comparison. M46's complete carrying text was deterministically materialized and checked; its proof-source ranges and hashes are in closure.json. C015 supplied no new geometric estimate worth displacing this mechanism. The separate ROUND005/C010 exact-double-wall route was not reopened. SCALE.md records the exact coefficient-one normalization back to the fixed original k,d; it is a routine author calculation, not an enlargement of a submitted verifier scope.

## First open physical arrow

'''+first+'''

Reaching the original pure plane with admissible equal-data obstacles remains downstream. The identities q(1)=p for the auxiliary incidences do not prove that endpoint. Neither uniqueness for the full class nor an exact original pair has been obtained.

The next concrete test is a right inverse for the complete deformed trace/mismatch operator at a fixed nonzero member of LOG, jointly in entire incidence and real wall corrections. Actual angular membership has now been proved; a convergent inverse preserving all entire seminorms and the finite resonance equations remains open. FLAT.md excludes the unqualified base inverse on arbitrary analytic residuals, while LOG repairs that mechanism for the actual trial residual and tests the subsequent compactwise-near-identity inference. DINV.md records the concrete loss of complex radius in the attempted Neumann estimate and an exact complex-characteristic-coordinate test; it is a separate post-submission author analysis, not covered by req4's verdict and not a proved obstruction for LOG. This is a researched new impasse, not a claim that no other method can work.

## Reproducibility and handoff

RESUME.md is the continuation index; NET.md and DEPENDENCY_GRAPH.mmd separate proof dependencies, repairs and the remaining arrow. Deterministic source/request materializers are assemble.py and asm2.py–asm4.py; original submitted snapshots are preserved. check2.py uses the installed standard-library interpreter only. Public-source fetch/extraction logs and scripts are retained. INTEGRITY.json checks the exact submitted proof and statement bytes against the actual responses; CHECKSUMS.sha256 covers all phase-003 artifacts except itself. Memory was initialized for the unchanged problem_id, and discoveries, searches, failures, branch updates and actual verification reports were appended through native MCP tools.

RH_MODE=RETHLAS_ONLY. Configured lead and verifier: gpt-6-astra / ultra; effective backend identity UNVERIFIED. No support agent, Device B, package installation, service/settings/Git/Goal change or publication was activated in this phase. The stopping basis is the new residual range impasse after the actual repairs and hostile tests above, not elapsed time, a subprocess exit or a scoped correct verdict.
'''
(p/'RESULT.md').write_text(result,encoding='utf-8')
graph=(p/'DEPENDENCY_GRAPH.mmd').read_text(encoding='utf-8').replace('req4 pending','fresh req4 correct')
(p/'DEPENDENCY_GRAPH.mmd').write_text(graph,encoding='utf-8')
resume=(p/'RESUME.md').read_text(encoding='utf-8')
resume=resume.replace('It is ACTIVE in functions cell59; poll functions.wait. Raw response will be saved automatically to resp4.json. Preserve and repair every rejection. The first three requests all received correct, zero errors/gaps.',
                      'It received actual native correct with zero errors/gaps; raw resp4.json is saved. No verifier calls remain active. All four actual submissions had no rejection. RESULT.md records the researched CHECKPOINT; the original remains unresolved.')
start=resume.find('finish.py is PREPARED BUT NOT RUN')
if start>=0:
    stop=resume.find('\n',start)
    resume=resume[:start]+'finish.py was run only after the fourth actual response was read and accepted within its exact scope. All four report/request/proof identities were checked. No original blueprint_verified is warranted.'+resume[stop:]
resume+='\nFinal phase-003 artifacts: RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd, INTEGRITY.json and CHECKSUMS.sha256. Do not rerun assemblers over frozen snapshots during a later phase; copy materializers into its authorized output directory if needed. Final first open arrow: '+first+'\n'
(p/'RESUME.md').write_text(resume,encoding='utf-8')
(p/'INTEGRITY.json').write_text(json.dumps(dict(checked_utc=now,checks=reports,source_scope='phase_003 only',all_exact_request_proof_and_response_statement_checks_passed=True),indent=2),encoding='utf-8')
files=sorted(f for f in p.rglob('*') if f.is_file() and f.name!='CHECKSUMS.sha256')
lines=[hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(p).as_posix() for f in files]
(p/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(dict(terminal_verdict='CHECKPOINT',original_status='UNRESOLVED',files_hashed=len(files),actual_verifications=len(reports),all_requests_match=True,created_utc=now)))

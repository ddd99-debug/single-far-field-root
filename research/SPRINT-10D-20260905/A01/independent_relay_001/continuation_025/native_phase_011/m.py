from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode())
put('RESEARCH_MAP.md',"""# Compact incremental phase011 research map

The phase006 historical comparison remains completed; no old encyclopedia was reopened.

| Input / new object | Exact relation | Proof / use |
|---|---|---|
| Phase007 canonical F/core, full W, actual two shell families and source domains | Carrying construction, not a new first-order result | Full proof obtained in D.md; exact core/angle sources replayed with all tails. Both actual fields remain unexcluded. |
| Phase007 affine nonreal-angle crossings and radial-cover domain exclusion | New test of a proposed way to reach the SAME crossings | Phase011 tests complex azimuth, exploits exact m=+/-1 inner velocity, and discovers earlier intrinsic inner null normals. |
| Phase007 exponential nonzero gap | Different PDE condition, not a refutation of the gap identity | The same inner characteristic barrier survives this nonintersection repair; no unrestricted complex image or actual field singularity is inferred. |
| Phase010 complete scalar auxiliary pair | Separate mechanism and object | Its angular-L2 failure is preserved and not re-proved; no use as premise for the actual canonical source. |
| Phase011 S/N/P | New actual-operator obstruction, scoped | Complete characteristic-circle and high-frequency inverse argument submitted in req1; fresh verdict pending at this version. No general physical uniqueness gap closed. |
| Phase011 ATTACK/h | New downstream test, author-only | Tests special-source passage and full-angle contour bypass. Nonzero actual second-coefficient trace disproves first-jet substitution at Psi=w/t; it is not a finite-order realization contribution. |

Net: a proposed uniform azimuthal Sobolev repair has been directly attacked on the actual families. No fixed-nonzero-parameter entire incidence, classification of A_t, or original counterpair is obtained. The first open original physical arrow remains globally entire incidence for the actual canonical family with its complete first field (or a justified coupled repair); the exact plane endpoint is downstream.
""")
deps={'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'011','original_goal':'UNRESOLVED','new_statement':'S.md','new_proof':'N.md','complete_submitted_proof':'P.md','actual_request':'req1.json','verification':'pending','carrying':{'D.md':'Complete phase007 P.md, exact bytes; includes F/core full inverse and W reconstruction, spectral six-control construction, full source-domain arguments and signed affine crossings.','core.py':'Exact phase007 source, actual replay here.','angle.py':'Exact phase007 source, actual replay here; all high tails included.'},'new_exact_certificate':{'source':'c.py','output':'c.json','raw_log':'run.log','claim':'Two actual inner characteristic root moduli <0.001 with nonzero radii/gaps; both affine crossing limits >0.004.'},'new_analytic_proof':['exact characteristic polynomial','analytic actual branches','whole-circle obstruction for all azimuthal paths','localized high-frequency countersequence after finite projection','necessary actual characteristic Cauchy/source identities'],'post_request_author_only':{'ATTACK.md':'Special-source/contour repair tests and actual second-coefficient nonuniformity diagnostic.','h.py':'Exact complete first-field cubic scaled-trace coefficient, not full nonlinear residual.','h.json':'Actual full-tail diagnostic enclosures.'},'external_primary':'Lundberg arXiv1009.5159, definitions and full Theorem4.3 proof read, diagnostic only; no imported theorem premise.','first_open_physical_arrow':'Nonzero-parameter globally entire incident continuation of the actual canonical affine or exponential-gap family with the complete prescribed first field, or a justified coupled repair giving that global condition.','downstream_obligation':'Exact coefficient-one plane: every source moment, same k,d, whole zero walls, admissible connected exteriors and outgoing nonzero exterior total field.'}
put('DEPS.json',json.dumps(deps,indent=2))
put('DEPENDENCY_GRAPH.mmd',"""flowchart TD
 F[Full canonical F range inverse and W reconstruction] --> G[Actual affine and exponential-gap families]
 F --> C[Full-tail directed characteristic constants]
 G --> C
 V[Complete signed affine crossing calculation] --> C
 C --> B[Characteristic circles before both crossings]
 B --> I[Localized infinite-frequency inverse obstruction]
 G --> T[Actual characteristic source and trace identities]
 I --> R[Proposed uniform azimuthal repair fails]
 T --> A[Author special-source and contour tests]
 A --> O[OPEN: actual globally entire incidence at nonzero parameter]
 R --> O
 O --> P[OPEN downstream: every exact coefficient-one plane moment]
 P --> U[Original uniqueness or exact admissible counterpair unresolved]
""")
if not (p/'RESUME0.md').exists():(p/'RESUME0.md').write_bytes((p/'RESUME.md').read_bytes())
put('RESUME.md',"""# Phase011 live checkpoint while fresh verifier runs

Same problem/session; original Goal UNRESOLVED. All new work in phase011 and append-only native memory. No new support role; the one permitted role was used in phase002. No older writes or control/Git/service/settings actions.

Actual native verify_proof_service is currently processing req1.json (complete S/P, configured Astra/ultra, backend UNVERIFIED, native timeout3600). Do not interrupt or submit its proof again unchanged. Exact candidate: actual canonical characteristic circles precede either affine crossing; a local high-frequency sequence rules out the complemented Sobolev inverse there; necessary actual-source identities are included. No actual field singularity or entire-incidence failure is claimed. Complete D/F/core closure is inside P. Both copied core and angle and the new c certificate have run successfully with all tails, raw log retained.

Research continued during verification. ATTACK.md tests special-source survival and complex angular contour bypass. h.py/h.json show a nonzero cubic scaled trace of the FULL first-field approximation and identify the leading actual second coefficient that must cancel it. This prevents substituting u0+tW at Psi=w/t. It is author-only, outside req1, and not a new formal-jet realization theorem. Lundberg's primary full Theorem4.3 proof was read; its prescribed harmonic Cauchy data and axial reduction do not continue our actual unknown normal source.

First open physical arrow: nonzero-parameter globally entire incidence for the actual canonical family with its complete W, or a justified coupled repair. Exact plane endpoint remains downstream. Await fresh response, inspect full report, preserve exact native result, then bind acceptance only if no errors/gaps. Preserve req1, all failed builders, older drafts, computations, and post-request tests. At an honest researched checkpoint update RESULT/STATE_DELTA/RESUME/NET/ACCEPT, DEPS, graph, memory and checksums. Do not call this original completion.
""")
print('saved live map/dependencies/resume')

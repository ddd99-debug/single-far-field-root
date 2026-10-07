from pathlib import Path
import hashlib,json,datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
put('RESEARCH_MAP.md',r'''# Compact phase010 increment

The completed phase006 historical comparison and phase009 corrected map remain unchanged. No whole-history reassessment was performed. No global priority or new-closure count is claimed here.

| Exact item | Assumptions and evidence | Relation and actual use |
|---|---|---|
| Phase009 S/P: full fixed-plane far-field fibers are finite | Full original obstacle class; carrying C/N proofs and actual req1/resp1 inspected in this continuation | Prior conclusion preserved. Does not decide two members or the regularity of incidences shared by one fixed pair. Not a premise of phase010 S/P. |
| Phase010 S/P: the exact nested pair built from j0+t cos(z)+t cos(r)/r has complete entire-incidence ambiguity space span(q_t), with nonzero common outgoing monopole | Actual real-analytic whole walls, entire q_t, full exterior PDE; positivity proves the complete shell eigenspace; req1 is a fresh complete submission | New executed countertest of automatic angular L2 regularity. Uses elementary/classical mechanisms; not a claim of a new general uniqueness theorem or priority for real nodal constructions. |
| Phase010 S/P: every nonzero incidence in that space has two opposite angular atoms and no L2 density; the single prescribed plane is excluded | Full incidence space classified, not just a chosen field; finite-measure Fourier uniqueness proved directly | Refutes the attempted global angular-smoothing bridge under actual PDE/global-incidence hypotheses. Exact downstream test prevents an auxiliary incidence from being relabeled as the plane. |
| Earlier real auxiliary walls and analytic exterior-pole counterattacks | Their conclusions and scopes remain as previously mapped; not re-used as proof premises | Real nodal stability and simple-eigenvalue obstruction are classical overlapping mechanisms. The present test adds an exact globally entire, non-L2 incidence and classification of ALL common incidences; an exterior-pole example would not establish that assertion. It does not improve the canonical full first jet. |
| Phase010 ATTACK: independent complex atom/radial-coefficient repair forces balanced atoms whenever a whole compact wall exists | Exact actual field ansatz; arbitrary compact smooth wall component; real ellipse identity; author-only after req1 | Nonlinear repair test for this concrete pair class. Not a universal balance law, not covered by req1, and no conclusion for nonradial outgoing fields. |

The canonical affine/exponential-gap families remain unexcluded. Their two-frame/global-incidence problem is not solved by the scalar construction or its amplitude-balance test. ROUND005/C010 and other completed comparisons are not reopened.
''')
put('SRC.md',r'''# Actual retrieval and source use

Native memory was initialized for the same problem before new reasoning. Native searches queried (1) nested Dirichlet scattering/monotonicity and (2) global Herglotz angular regularity. search.json preserves both complete actual theorem-tool results. The first returned medium/elastic or otherwise inapplicable results; none was imported. Web fallback inspected primary source candidates on inside-outside duality and Schiffer's finite-incident spectral argument. No monotonicity or finite-dimensionality implication was assumed for a plane delta.

The useful native result was Barcelo--Folch-Gabayet--Luque--Perez-Esteva--Vilela, arXiv:2004.01508v1, https://arxiv.org/pdf/2004.01508. Download/extraction actually succeeded; BF.pdf, BF.txt and dl.json preserve it. Read its definitions, Herglotz/distribution distinction, Corollary 1.11 statement and proof, and the carrying Propositions 1.9/1.10 arguments. Those proofs invoke further Bessel estimates and previous Hilbert-space characterizations; these are not accepted as an uninspected dependency. P.md instead proves the exact finite-measure uniqueness used here with Gaussian convolution, and computes the actual two atoms. No original paper theorem is needed as a black box. The root test, ground-state identity and outgoing uniqueness are proved directly.

The paper's term entire means a solution on all real R^d, and its Fourier sign is negative. Our construction is additionally holomorphic on C^3. Its positive Fourier sign and general k are accounted for explicitly in P.md. L2 densities define absolutely continuous finite sphere measures, while the actual plane and the two-atom example lie in the larger distribution class. Approximability by L2 Herglotz waves on bounded sets would not give membership in that global density space; no approximation theorem is used for that purpose.

No runtime/package/tool was downloaded or installed. Only this mathematical primary PDF was downloaded inside phase010. No older source, staging or configuration was modified.
''')
deps={'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'010','original_goal':'UNRESOLVED','req1':{'statement':'S.md','proof':'P.md','dependencies':['explicit scalar Helmholtz functions','uniform root signs and analytic implicit function theorem','direct ground-state identity and H_0^1 density','proved outgoing/entire uniqueness and local analytic continuation','proved finite-measure Fourier injectivity'],'old_PASS_dependencies':[],'primary_grounding_not_black_box':'BF2004.01508, definitions and Corollary 1.11 with inspected carrying proposition proofs'},'post_request_author_only':['ATTACK.md'],'computation':{'script':'check.py','output':'check.json','arithmetic':'exact rational root margins and all-N sum checks; no floating certificate'},'first_open_original_physical_arrow':'Exclude or construct one exact distinct admissible same-far-field pair for the prescribed coefficient-one plane; the tested scalar family cannot supply it.'}
put('DEPS.json',json.dumps(deps,indent=2))
put('DEPENDENCY_GRAPH.mmd',r'''flowchart TD
 E[Explicit q_t and outgoing s_t] --> W[Uniform real analytic whole zero walls]
 W --> G[Positive shell eigenfunction]
 G --> S[Direct ground-state identity: full eigenspace dimension one]
 S --> I[All shared entire incidences are scalar multiples of q_t]
 R[Rellich, analytic continuation, entire-outgoing uniqueness proved] --> I
 F[Finite-measure Fourier uniqueness proved] --> A[Two atoms imply no L2 density]
 E --> A
 I --> X[Prescribed single-plane incidence excluded for actual pair]
 F --> X
 I --> C[Automatic angular L2 regularity fails physically]
 A --> C
 B[Author-only nonlinear ellipse test] --> T[Imbalanced atoms destroy whole compact walls in radial repair]
 C --> O[Original distinct-pair problem remains open]
 X --> O
 T --> O
 P9[Prior full fiber finiteness, preserved] --> O
''')
old8=p.parent/'phase_008'; old9=p.parent/'phase_009'
old=json.loads((old8/'old.json').read_bytes())
changes=[n for n,h in old.items() if not (p.parent/n).is_file() or sha(p.parent/n)!=h]
reports={}
for q in [old8,old9]:
    lines=(q/'CHECKSUMS.sha256').read_text().splitlines()
    bad=[]
    for line in lines:
        h,n=line.split('  ',1)
        if not (q/n).is_file() or sha(q/n)!=h: bad.append(n)
    reports[q.name]={'checked':len(lines),'changes':bad}
assert not changes and all(not x['changes'] for x in reports.values())
req=json.loads((p/'req1.json').read_bytes())
assert req['statement'].encode()==(p/'S.md').read_bytes()
assert req['proof'].encode()==(p/'P.md').read_bytes()
bind={n:{'bytes':(p/n).stat().st_size,'sha256':sha(p/n)} for n in ['S.md','P.md','req1.json']}
put('bind1.json',json.dumps(bind,indent=2))
put('integrity0.json',json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'earlier_phase002_through007_checked':len(old),'earlier_changes':changes,'frozen_manifests':reports,'request_strings_match_exact_sources':True,'response_status':'pending','backend_identity':'UNVERIFIED'},indent=2))
if not (p/'RESUME0.md').exists(): (p/'RESUME0.md').write_bytes((p/'RESUME.md').read_bytes())
put('RESUME.md',r'''# Phase010 live verification checkpoint

Original Goal UNRESOLVED; same problem/session. Exact S/P submitted as req1 through actual native verifier (existing Astra/ultra configuration, unexposed backend UNVERIFIED); live response pending. Do not dispatch another controller or alter old sources. The active functions exec cell is 13 in this live turn.

Completed: actual global non-L2 incidence countertest, two complete real walls, nonzero outgoing field, full one-dimensional incidence-space classification, exact single-plane exclusion for that pair. check.py ran with exact arithmetic, exit0. All prior manifest entries checked unchanged. No numerical approximation is a carrying theorem.

Continued after submission: ATTACK.md executes independent atom-amplitude/radial-coefficient repair with arbitrary moving smooth walls. Imbalance destroys even one compact whole zero wall, by an exact ellipse identity. This author-only post-request argument is not covered by req1 and does not apply to nonradial fields. No original closure.

Next operational action: obtain and preserve the ACTUAL live verdict, independently assess any errors/gaps, repair if necessary, then finalize RESULT, STATE_DELTA, RESUME and checksums. No old PASS substitutes for the exact proof.

First open original physical arrow: exclude or exactly realize a distinct admissible pair for the prescribed coefficient-one plane. The scalar two-atom construction cannot isolate it; a genuinely nonradial coupled repair remains unexcluded. Prior canonical six-control constructions are unchanged, with their fixed-nonzero-parameter globally entire incidence still unresolved.
''')
print(json.dumps({'frozen_old_checked':len(old)+sum(x['checked'] for x in reports.values()),'old_changes':changes,'manifests':reports,'request_exact':True}))

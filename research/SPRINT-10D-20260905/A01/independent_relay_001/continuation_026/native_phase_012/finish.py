from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
def sha(b):return hashlib.sha256(b).hexdigest()
records=[]
for i in [1,2]:
 req=json.loads((p/f'req{i}.json').read_bytes());res=json.loads((p/f'resp{i}.json').read_bytes())
 st=res['structuredContent'];tx=json.loads(next(c['text'] for c in res['content'] if c['type']=='text'))
 assert tx==st and st['statement']==req['statement'] and not res.get('isError',False)
 sn,pn=('S.md','P.md') if i==1 else ('S2.md','P2.md')
 assert (p/sn).read_bytes()==req['statement'].encode() and (p/pn).read_bytes()==req['proof'].encode()
 vr=st['verification_report']
 records.append({'request':f'req{i}.json','response':f'resp{i}.json','verdict':st['verdict'],'critical_errors':len(vr['critical_errors']),'gaps':len(vr['gaps']),'representations_equal':True,'statement_bound':True,'statement_sha256':sha(req['statement'].encode()),'proof_sha256':sha(req['proof'].encode()),'request_sha256':sha((p/f'req{i}.json').read_bytes())})
assert records[0]['verdict']=='wrong' and records[0]['gaps']==3
assert records[1]['verdict']=='correct' and records[1]['critical_errors']==0 and records[1]['gaps']==0
put('BIND.json',json.dumps(records,indent=2))
first='Nonzero-parameter globally entire incident continuation for an actual distinct admissible physical pair retaining the full prescribed first field, or a justified coupled repair that supplies that global condition.'
put('ACCEPT.md',"""# Exact scoped author acceptance

Accept only the complete repaired and extended S2/P2 in actual req2.json. The fresh native independent verifier returned correct with zero critical errors and zero gaps. The two native response representations agree and their exact statement equals the unchanged submitted statement; BIND.json records byte bindings. Both full tool values are preserved. Configured verifier is Astra/ultra; unexposed backend identity remains UNVERIFIED. No inaccessible raw HTTP-byte or final nonauthor audit claim is made.

The actual first req1 returned wrong with three gaps in unused appended material: a stale cutoff-order docstring, omitted equation(E) for an unused exponential-gap section, and unsupported references to a characteristic-barrier proof outside that packet. It did not refute the affine bridge, but it was a verification failure and was not accepted. REPAIR.md describes the exact closure pruning and notation correction. Original S/P/req1/resp1 and all old sources remain unchanged. P2d/req2d are a separately identified UNsubmitted draft; no verdict is assigned to it.

Accepted scope: strong all-order limit of the ACTUAL affine selected field and its two signed sources at lambda=w/t; complete moment convergence on the stated radial domains; exact monomial azimuthal moments and full signed coefficient formula; an analytic entire-path necessary condition; and the complete conditional actual Helmholtz saddle-source cancellation test. The conditional field and contour assumptions remain explicit.

This is not actual source singularity, non-entireness of the limiting source, exclusion of an analytic or smooth physical family, or original single-plane uniqueness/counterpair. The numerical joint saddle probes and large-w branch test in ATTACK/test are not promoted by this verdict. TRANS's identities are covered only through the exact T2 text included in P2. No original claim is promoted and no publication is performed.
""")
put('NET.md',"""# Net phase012 increment

Terminal verdict: CHECKPOINT. Original Goal UNRESOLVED.

The new accepted physical-method bridge is an exact all-order resummation of the actual canonical affine family's positive azimuthal tail. It retains the whole complemented eigenfield, both signed normal sources, and the full canonical first field before scaling. Higher finite coefficient gauges disappear in this limit. Its complete moments are monomials in w, and its globally entire condition is independent of the chosen nonzero w. An analytic entire-incidence continuation of the actual physical family would force this specific limiting source entire. The common-disk parameter implication itself has the same conclusion as phase006 ATTACK section3; its new role is a complete freshly checked proof inside this actual diagonal application, not a newly discovered general theorem.

The signed-tail test was executed. The full Hankel factor and complete source integral give two stationary equations, not an equatorial scalar saddle. Directed actual canonical geometry rejects the equatorial substitution. Exploratory joint complex roots supply no actual source amplitude. The new accepted conditional PDE calculation shows that at a joint saddle J=0, and a holomorphic actual field forces beta=0 and div(BV)=0. These forced cancellations invalidate the naive leading-amplitude inference, but they do not classify the signed tail. A proposed large-w trace repair also fails to identify the two branches of the actual quadratic wall inside the proved outgoing continuation domain.

No new general original physical gap is closed; no original counterpair is produced. The affine and exponential-gap families remain unexcluded. Smooth two-frame choices are not reduced to analytic selections. The prescribed coefficient-one plane still fixes every incident moment and remains downstream.

First open ORIGINAL physical arrow: """+first+"""

The first unsupported line of this phase's asymptotic attempt is actual density continuation on a valid coefficient contour with an estimate proving a surviving signed contribution. That is a route-specific failure, not evidence that the actual density is singular. An arbitrary-load inverse, finite roots, first jets, or a higher cutoff cannot supply it.
""")
put('RESULT.md',"""# Phase012 result

CHECKPOINT

The original fixed-k,d, coefficient-one-plane uniqueness/counterpair problem remains UNRESOLVED.

A fresh independent check accepted the complete repaired S2/P2: the actual affine family has an all-order positive-azimuth limiting field and both limiting normal sources; its full moments obey exact monomial identities; any analytic entire-incidence path in that family forces this particular limiting source entire. The full signed source formula and conditional Helmholtz cancellations at a joint source saddle are also included. Scope is preserved: complex limiting walls are not an admissible original pair, and no actual source tail classification is proved.

The first actual request failed on three unused appendix evidence gaps. That failure, exact request and both response representations are preserved. The narrowed complete affine closure and extended actual PDE test passed freshly with no errors/gaps. See ACCEPT.md, REPAIR.md and BIND.json.

The downstream signed-tail and large-w repair attempts reached a researched impasse. Equatorial stationary points fail the polar equation; exploratory complex saddle locations do not provide actual density continuation; the exact PDE forces cancellations under a holomorphic continuation hypothesis; and the quadratic wall's far branch is not connected to the known zero-trace branch by the proved domain. All signed terms and global physical conditions remain in force. Neither canonical family nor smooth two-frame continuation is excluded.

First open ORIGINAL physical arrow: """+first+""" The exact same coefficient-one plane endpoint remains downstream.

Reproducibility: test.py executes the full canonical directed core and separate labeled exploratory geometric probe; test.json/test.log retain its actual output. check.py verifies original req1 bytes, canonical replay equality, selected frozen phase011 bindings and 590 older manifest entries. P2 includes the complete necessary canonical carrying proof and exact core source/output. The primary paper and extraction are lit.pdf/lit.txt with LITERATURE.md. No formalization, support role, installation, service/model/Goal/control/Git/B or publication change occurred. All new files are in phase012 and append-only native memory.
""")
put('STATE_DELTA.json',json.dumps({'terminal_verdict':'CHECKPOINT','problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'012','original_goal':'UNRESOLVED','new_scoped_increment':['Exact actual all-order positive-azimuth source limit and monomial moments','Actual analytic-path necessary entire-source test','Full signed coefficient integral and conditional actual PDE cancellation at joint saddles'],'actual_verification':records,'new_original_general_gap_closed':False,'exact_original_counterpair':False,'canonical_families_excluded':False,'smooth_paths_excluded':False,'post_request_tests_not_promoted':['ATTACK/test joint numerical roots and large-w branch test','PAIR conjugate two-frame derivation: not in either request'],'first_open_original_physical_arrow':first,'downstream_plane_obligation':'Exact same coefficient-one plane fixes every moment; unchanged.','RH_MODE':'RETHLAS_ONLY','configured_model':'gpt-6-astra','configured_effort':'ultra','backend_identity':'UNVERIFIED','new_support_roles':0,'older_manifest_entries_checked':590,'goal_control_git_publication_changes':False},indent=2))
resume="""# Phase012 terminal research resume

CHECKPOINT. Same original problem_id c018_original/C018_NATIVE_LEAD_001, RH_MODE=RETHLAS_ONLY, DeviceA, configured Astra/ultra; unexposed backend UNVERIFIED. Original Goal unresolved and unchanged. No live proof/verifier is required after this checkpoint. Phase001--011 remain unchanged.

Read RESULT, NET, ACCEPT, S2/P2 and exact req2/resp2 first. Actual req1 was wrong (0 critical errors,3 gaps in unused appendix assertions); REPAIR explains the complete affine-only closure and m2 notation correction. Req2 is the actual repaired plus extended submission, correct with0 errors/gaps. P2d/req2d are UNsubmitted and have no verdict. BIND records exact statement/proof/request hashes and response representation equality. No old PASS is a proof premise.

Strongest actual result: lambda=w/t, normalization lambda^-1 gives the complete complemented field for rho_a=a+w Psi A_a and rho_b=b+w Psi A_b+D w^2 Psi^2. It includes both actual signed densities and all moments, independent of higher finite kernel gauges. Qhat_lm=w^(m-1)q_lm for m>=1, zero for m<=0; q_l2=0, outgoing m2=w Psi^2 K with full K. An analytic entire-incidence real path in the actual family forces this full limiting source entire, via the common complex parameter disk and Cauchy coefficient estimates. The parameter proposition matches the earlier phase006 conditional conclusion; the new application and actual resummation are distinguished in RESEARCH_MAP.

Read N2 for the new limiting argument and T2 for the complete full-Hankel and actual conditional saddle-source calculation; both are in accepted P2 with complete carrying closure. At joint phase stationarity H=Gc=0, J belongs to their generated ideal and vanishes. IF the actual field is holomorphic and zero on the wall there, beta=0 and div(BV)=0. This is conditional and supplies no actual source continuation or all-orders asymptotic cancellation.

Read ATTACK/test and TRANS as preserved downstream research; T2 marks the exact subset of identities freshly verified. Directed equatorial roots fail polar stationarity by residual moduli .634 and .645, with canonical full tails. The joint two-complex-variable roots are merely exploratory. Their beta is not known on a valid coefficient contour. Neither replacing beta by a finite jet nor replacing full F_m by1 after signed integration gives a lower bound. The quadratic large-w repair has two distinct small-zeta branches; the known zero trace cannot be transferred automatically to the far branch.

First open ORIGINAL physical arrow: """+first+""" The prescribed coefficient-one plane endpoint remains downstream. No source singularity, non-entireness, analytic-family exclusion, smooth-two-frame exclusion or original counterpair has been proved. The exponential-gap family remains unexcluded as well.

The present tests reached a genuinely researched impasse. If this mechanism is revisited, an actual density continuation and surviving signed asymptotic (respecting the proved cancellations and whole coefficient chain) is needed, or a new global real-wall/entire-incidence construction. Do not replay the failed equatorial approximation, infer source failure from arbitrary-load inverse failure, or count this local verdict as original completion. No missing essential input was identified. All artifacts and exact actual failures are retained; root handles any publication, not this role.
"""
resume+='\nPAIR.md is a later UNsubmitted author derivation on the conjugate real-two-frame field. Its prospective limiting direction fhat_-+beta_0 w fhat_z retains a reflected-plane first coefficient after removing a higher finite gauge. It supplies no new actual source domain or tail estimate, is not covered by req2, and has not been accepted as a carrying theorem. Obtain and check its complete proof before any future use.\n'
put('RESUME.md',resume)
mp=(p/'RESEARCH_MAP.md').read_text()
mp=mp.replace('fresh req1 pending at this map\'s creation','actual req1 failed on unused appendix evidence; repaired affine-only req2 passed freshly, including the conditional saddle-source extension')
mp=mp.replace('New downstream author tests, outside req1:','New downstream tests, outside req1; exact identities in T2 are included in the accepted req2, while numeric probes and the branch test remain author research:')
mp+='\nThe base conditional characteristic trace equation was already present in phase011. T2 gives its application to the newly derived diagonal coefficient phase: J is in the stationary ideal and the next limiting amplitude div(BV) vanishes conditionally. This is a new source-asymptotic application, not a new general characteristic trace theorem. PAIR.md is a later unsubmitted two-frame derivation with no new domain estimate; it is not part of the accepted increment.\n'
put('RESEARCH_MAP.md',mp)
dep=(p/'DEPENDENCY_GRAPH.mmd').read_text().replace('  T --> U[Actual density contour and noncancellation unproved]','  T --> P[Conditional actual PDE amplitude cancellations]\n  P --> U[Actual density contour and noncancellation unproved]')
put('DEPENDENCY_GRAPH.mmd',dep)
print('terminal checkpoint files written after exact response checks')

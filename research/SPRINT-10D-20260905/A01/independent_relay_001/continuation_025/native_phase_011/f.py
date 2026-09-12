from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s):(p/n).write_bytes(s.encode())
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
req=json.loads((p/'req2.json').read_bytes());resp=json.loads((p/'resp2.json').read_bytes())
reps=[resp['structuredContent']]+[json.loads(c['text']) for c in resp['content'] if c.get('type')=='text']
assert len(reps)==2 and reps[0]==reps[1]
assert all(r['statement']==req['statement'] and r['verdict']=='correct' and r['verification_report']['critical_errors']==[] and r['verification_report']['gaps']==[] for r in reps)
assert req['statement'].encode()==(p/'S2.md').read_bytes() and req['proof'].encode()==(p/'P2.md').read_bytes()
assert all(sha(p/n)==v['sha256'] for n,v in json.loads((p/'bind2.json').read_bytes()).items())
for name,bak in [('RESUME.md','RESUME1.md'),('RESEARCH_MAP.md','MAP0.md'),('DEPS.json','DEPS0.json'),('DEPENDENCY_GRAPH.mmd','GRAPH0.mmd'),('INTEGRITY.json','INT0.json')]:
 if not (p/bak).exists():(p/bak).write_bytes((p/name).read_bytes())
put('ACCEPT.md',"""# Scoped author acceptance after repair

Accept exactly S2.md/P2.md submitted in actual req2.json, which includes the repaired characteristic theorem and full canonical carrying closure. The fresh independent native verify_proof_service returned correct with critical_errors=[] and gaps=[]. Both supplied response representations are identical and bind to the exact unchanged statement; full tool value retained in resp2.json. No inaccessible raw HTTP-byte or unexposed backend identity assertion is made. Configured role pair is gpt-6-astra/ultra; backend UNVERIFIED.

The first actual req1 returned wrong with one gap: arbitrary finite-dimensional projection could destroy exact Dirichlet domain membership. Preserve S/P/req1/resp1 unchanged. Nr/Pr repair this with fixed compactly supported moment corrections, and the full repaired proof is inside P2. The original statement's arbitrary-smooth-subspace quantifier is retained. This is a real failed submission followed by a fresh check, not an old PASS reused as proof.

Accepted scope: ACTUAL full inner/outer normal densities and all source moments continue in a complex-azimuth annulus |t|(|lambda|+|lambda|^-1)<epsilon; the outgoing and regular branches continue in the stated radial-cover domains; the complete first field and real physical walls remain intact. Intrinsic inner characteristic circles before either affine crossing obstruct any whole-sphere complex-azimuth path of complemented Sobolev inverses. Necessary characteristic source/trace identities are conditional on actual field continuation there.

This does not decide the ACTUAL entire-incidence subspace at nonzero t, does not establish a source singularity, and does not prove original uniqueness or an original counterpair. ATTACK/h and CONE/cone are post-request author tests, outside the fresh verdict except for formulas already explicitly present in P2. No final root nonauthor audit or publication is claimed.
""")
put('NET.md',"""# Net phase011 increment

The selected new attack tried to turn the existing nonreal-angle affine crossing into a physical obstruction by continuing the ACTUAL outgoing source in complex azimuth. It has yielded a positive source-domain result and a precise failure of that proposed global repair.

New positive evidence: the actual two-mode velocity permits the full normal densities and complete (l,m) source moments to continue for |t|(|lambda|+|lambda|^-1)<epsilon. The azimuthal width grows as log(1/|t|)+O(1), while the outgoing radial bound is |r|>5a/4 and the regular bound is |r|<3b/4. This is substantially different from the earlier simultaneous-all-rotation bound, but it is not globally entire incidence or an all-radius estimate. No source load is replaced and the complete prescribed W is retained.

Executed downstream obstruction: the ACTUAL inner wall has two null-normal branches with limiting scaled moduli 0.00052436981775... and 0.00044806464290.... Both lie before the affine crossing moduli >0.004. Every whole-sphere azimuthal path to either crossing meets such a characteristic circle. A localized infinite-frequency sequence disproves the requisite complemented Sobolev estimate, even with any fixed finite-dimensional smooth projection, using the repaired exact-Dirichlet moment correction. The exponential nonzero gap does not remove this different inner PDE condition.

Research continued beyond this obstruction. The actual-source trace identities require cancellation at a characteristic point only IF the actual field reaches it holomorphically. The full first-jet substitution cannot test that condition: an exact all-tail calculation gives a nonzero scaled cubic trace and forces a leading second-coefficient contribution. General angular contour globalization remains unjustified; the retrieved primary proof has prescribed harmonic Cauchy data and axial geometry unavailable here. A further radial/azimuthal tradeoff test still misses both affine crossings before the inverse barrier. These downstream tests are author-only outside req2 as identified in ACCEPT.

Actual verification: req1 wrong, zero critical errors and one domain-membership gap; preserved and repaired. Fresh req2 correct, zero critical errors/gaps, with full exact carrying proof and certificates. No new general original physical gap is closed and no exact original counterpair is supplied. Phase009 full original fiber finiteness remains preserved; phase010 angular-L2 mechanism is not repeated. Both canonical families remain unexcluded.

First open original physical arrow: nonzero-parameter globally entire incident continuation of the ACTUAL canonical affine or exponential-gap family with its complete prescribed first field, or a justified coupled repair giving that global condition. The same coefficient-one-plane endpoint fixes every moment and remains downstream outside the known local neighborhood. An actual special-source continuation beyond a failed full inverse is not settled by this phase.
""")
put('RESULT.md',"""# Phase011 research result

Terminal verdict: **CHECKPOINT**

The original fixed-k,d, same coefficient-one-plane uniqueness/counterpair problem remains **UNRESOLVED**. No original blueprint_verified, Goal change, publication or original theorem acceptance is claimed.

This phase pursued complex-azimuth continuation of the ACTUAL canonical affine/exponential-gap families. A complete positive estimate now controls their actual inner and outer normal densities and ALL source moments for |t|(|lambda|+|lambda|^-1)<epsilon, giving azimuthal width log(1/|t|)+O(1). It preserves the complete first field and actual real whole-wall conditions. Its radial continuation domains are fixed; it does not give entire incidence at a nonzero parameter.

The attempted use of that estimate to reach the known affine crossings fails for a proved PDE reason. The actual inner wall develops complex null normals at scaled moduli approximately 0.00044806 and 0.00052437, before either crossing modulus (>0.004). Every path of whole-sphere complex-azimuth Sobolev problems must meet a characteristic circle. An explicit infinite-frequency sequence defeats the required inverse estimate there. This is not a claim that the actual selected field is singular or that either canonical family fails physically.

The fresh independent verifier rejected actual req1 with one gap: projection onto arbitrary smooth functions need not preserve the Dirichlet boundary condition. That complete rejected request and response are preserved. Compactly supported moment corrections repair exact domain membership. The repaired theorem and positive actual-source estimate were submitted together as actual req2; the fresh verdict is correct with zero critical errors and zero gaps. S2/P2/req2/resp2 are the accepted scoped packet. Both response representations and exact request bindings are preserved. No old verdict is a premise.

The work continued through special-source and domain repairs. ATTACK.md/h.py test the actual first-field approximation at Psi=w/t: a nonzero exact cubic coefficient forces a leading actual second-coefficient contribution, so the first jet cannot decide the source at the characteristic locus. A primary contour-globalization proof was retrieved and fully inspected; its prescribed Cauchy data and axial reduction do not apply to the unknown actual normal source. CONE.md/cone.py test a radial/azimuthal tradeoff, which still cannot reach either crossing using the inverse-based certificate. These are author-only downstream tests outside the fresh verdict as detailed in ACCEPT.

First open original physical arrow: a nonzero-parameter globally entire incident continuation of the ACTUAL canonical affine or exponential-gap family with the complete prescribed first field, or a justified coupled repair proving that same global condition. The exact coefficient-one plane remains downstream. Phase009 fiber finiteness does not make the fiber a singleton, and no exact original counterpair has been constructed.

All new work is confined to phase011 and append-only native memory. The 427 earlier entries covered by the available frozen inventories/manifests checked unchanged. All failed builders, unsubmitted drafts, actual rejection/repair, proof dependencies, computations, raw logs and primary-source records are retained. No new support role, B activity, settings/service/model change, installation, paid API route, quota, control/Goal, Git/GitHub or publication action occurred. RH_MODE=RETHLAS_ONLY; configured Astra/ultra; unexposed backend UNVERIFIED. No verifier or computation remains running at this researched checkpoint.
""")
put('RESUME.md',"""# Resume from the phase011 researched checkpoint

Same native session/problem c018_original/C018_NATIVE_LEAD_001. Original Goal UNRESOLVED; terminal verdict CHECKPOINT. All phase011 work and earlier failed attempts must be preserved. No active verifier/computation remains. Do not restart initial judgment, B review or the completed historical comparison. The one permitted support role was already used in phase002; no new support role was used here.

Read RESULT/NET/ACCEPT, accepted S2/P2 and actual req2/resp2. The complete fresh verdict is correct, zero errors/gaps. P2 contains the full canonical F/core/W construction, actual shell and source proofs, new full-tail characteristic certificate, exact Sobolev countersequence, domain-preserving repair and positive actual-source azimuthal estimate. No historical PASS substitutes for that carrying mathematics.

Preserve actual req1/resp1 and its original S/P unchanged: it was rejected with one gap in arbitrary-projection Dirichlet membership. Nr/Pr repair that argument with compactly supported moment corrections; REPAIR explains the exact change. req2 also adds the positive full-source estimate Z. req2d is an unsubmitted earlier draft, NOT the actual second request. Request/response byte bindings and frozen-source checks are in INTEGRITY.

Strongest accepted new result: ACTUAL densities and complete moments admit the weighted azimuthal bounds for tau=|t|(|lambda|+|lambda|^-1)<epsilon, with azimuthal width log(1/|t|)+O(1), outgoing |r|>5a/4 and regular |r|<3b/4 on the stated radial cover. It is a single-rotation domain, not a common all-radius entire-incidence theorem. The full W, real walls and source signs are retained.

Its attempted physical downstream use fails for an actual operator reason: null-normal circles appear at scaled moduli <0.001 before either affine crossing >0.004. Any whole-sphere azimuthal Sobolev inverse path meets a true inverse obstruction. The exponential nonzero gap leaves this inner obstruction intact. This does NOT prove a singularity of the actual source or field, and does not refute either canonical family.

ATTACK/h and CONE/cone are post-request author tests, outside the fresh verdict except for formulas explicitly in P2. They rule out first-jet substitution at the nonuniform Psi=w/t scale and test radial/azimuthal extrapolation. A more general angular contour or special-source continuation is not supplied. The Lundberg primary proof read here cannot be imported because the actual normal Cauchy data are unknown and the geometry is nonradial. Do not infer source failure from an arbitrary-load inverse failure or count another finite-order realization as a new contribution.

First open original physical arrow: nonzero-parameter globally entire incident continuation of the ACTUAL canonical affine or exponential-gap family with its complete prescribed first field, or a justified coupled repair giving that global condition. The fixed coefficient-one plane remains downstream and requires leaving the known local neighborhood. Both earlier families remain unexcluded; phase009 full-fiber finiteness and phase010 scalar angular counterattack stay in their exact scopes.

This phase reaches a researched impasse for uniform complex-azimuth Sobolev globalization after positive actual-source control and concrete repairs were tested. No justified executable global inverse or exact original pair is supplied. Do not invent progress, but if a new actual-source/contour mechanism is found it must prove its full physical domain. No method is mandatory. A later phase must use its newly authorized directory, never overwrite this packet after freeze.

Reproduction: c.py runs full canonical interval core and crossing/characteristic tests. h.py and cone.py run the identified author diagnostics. z1.py materializes accepted S2/P2/req2 from existing repaired Pr (r.py produced that repair; do not rerun overwrite-producing builders on a frozen packet). sv1/sv2 preserve complete actual native tool values. i.py checks request bindings and old hashes read-only; f.py materializes this final checkpoint and checksums. Configured gpt-6-astra/ultra, backend UNVERIFIED. No control/Goal/Git/settings/services/B/publication changes authorized here.
""")
maptext=(p/'RESEARCH_MAP.md').read_bytes().decode()
maptext += "\nFinal evidence and correction: req1 returned wrong with one exact-domain gap. Nr/Pr repair it without changing S's quantifier; fresh req2 returned correct with zero errors/gaps. The accepted combined S2/P2 adds a positive ACTUAL-source weighted-azimuth estimate, tested downstream by the characteristic barrier. Its width log(1/|t|)+O(1) differs from the prior all-rotation domain; its radial range is fixed. ATTACK/h and CONE/cone are post-request author diagnostics, not additional accepted theorems. No new general original gap closed or original counterpair obtained.\n"
put('RESEARCH_MAP.md',maptext)
deps=json.loads((p/'DEPS.json').read_bytes())
deps.update({'new_statement':'S2.md','new_proof':['Z.md','Nr.md'],'complete_submitted_proof':'P2.md','actual_request':'req2.json','actual_response':'resp2.json','verification':{'verdict':'correct','critical_errors':[],'gaps':[]},'rejected_request':{'request':'req1.json','response':'resp1.json','verdict':'wrong','critical_errors':[],'gaps':1,'repair':'Exact Dirichlet-preserving compact moment corrections in Nr/Pr.'},'unsubmitted_second_draft':'req2d.json','positive_actual_source_estimate':'Full densities and lambda^m-weighted complete moments for tau<epsilon; fixed radial domains; no globally entire incidence.','post_request_author_only':['ATTACK.md','h.py','h.json','CONE.md','cone.py','cone.json']})
put('DEPS.json',json.dumps(deps,indent=2))
graph=(p/'DEPENDENCY_GRAPH.mmd').read_bytes().decode()+"\n G --> Z[Actual weighted source moments for tau less than epsilon]\n Z --> R\n Z --> K[Author radial and azimuthal tradeoff test]\n K --> O\n"
put('DEPENDENCY_GRAPH.mmd',graph)
delta={'terminal_verdict':'CHECKPOINT','original_goal':'UNRESOLVED','phase':'011','problem_id':'c018_original/C018_NATIVE_LEAD_001','new_scoped_increment':['Actual full normal-density and all-moment complex-azimuth continuation','Actual characteristic-circle and finite-complement inverse obstruction'],'actual_verification':[{'request':'req1.json','response':'resp1.json','verdict':'wrong','critical_errors':0,'gaps':1},{'request':'req2.json','response':'resp2.json','verdict':'correct','critical_errors':0,'gaps':0}],'repair':'Compactly supported moment corrections preserve exact Dirichlet trace and arbitrary finite-dimensional orthogonality.','new_original_general_gap_closed':False,'exact_original_counterpair':False,'actual_canonical_families_excluded':False,'post_request_author_only':['ATTACK/h','CONE/cone'],'first_open_physical_arrow':deps['first_open_physical_arrow'],'RH_MODE':'RETHLAS_ONLY','configured_model':'gpt-6-astra','configured_effort':'ultra','backend_identity':'UNVERIFIED','new_support_roles':0,'goal_control_git_publication_changes':False}
put('STATE_DELTA.json',json.dumps(delta,indent=2))
exec(compile((p/'i.py').read_bytes(),str(p/'i.py'),'exec'),{'__file__':str(p/'i.py'),'__name__':'final_integrity'})
files=sorted([x for x in p.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256'],key=lambda q:q.relative_to(p).as_posix().lower())
put('CHECKSUMS.sha256',''.join(sha(q)+'  '+q.relative_to(p).as_posix()+'\n' for q in files))
print(json.dumps({'terminal_verdict':'CHECKPOINT','actual_req2':'correct','hashed_files':len(files),'original_goal':'UNRESOLVED'}))

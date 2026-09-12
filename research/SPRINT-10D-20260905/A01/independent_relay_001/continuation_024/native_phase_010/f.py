from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
req=json.loads((p/'req1.json').read_bytes()); resp=json.loads((p/'resp1.json').read_bytes())
assert req['statement'].encode()==(p/'S.md').read_bytes()
assert req['proof'].encode()==(p/'P.md').read_bytes()
reps=[resp['structuredContent']]+[json.loads(x['text']) for x in resp['content'] if x.get('type')=='text']
assert len(reps)==2
for r in reps:
    assert r['statement']==req['statement'] and r['verdict']=='correct'
    assert r['verification_report']['critical_errors']==[] and r['verification_report']['gaps']==[]
oldbind=json.loads((p/'bind1.json').read_bytes())
assert all(sha(p/n)==v['sha256'] for n,v in oldbind.items())
put('ACCEPT.md',r'''# Scoped author acceptance

The lead accepts exactly the complete S.md/P.md theorem submitted in req1.json. The actual independent native verify_proof_service returned correct, with zero critical errors and zero gaps. resp1.json preserves the complete native tool result; both supplied representations bind to the exact submitted statement. Submitted S/P/request bytes are unchanged. Configured mathematical pair is gpt-6-astra/ultra; unexposed backend identity remains UNVERIFIED.

Accepted scope: the explicit actual two-wall construction with globally entire q_t and nonzero outgoing s_t; first shell eigenvalue and complete one-dimensional eigenspace; the COMPLETE shared-incidence space span_C(q_t); its absence of any nonzero L2-density incidence; and exclusion of the prescribed coefficient-one plane for these two obstacles. This is a physical refutation of automatic angular L2 regularization. It does not prove full uniqueness or supply an original counterpair.

The author independently checked the root signs, spectral identity, entire/outgoing decomposition, measure normalizations and the verdict's scope. No historical PASS is a premise; all needed mathematical closure is in P.md. No final root nonauthor audit or publication is claimed.

ATTACK.md and REPAIR.md are subsequent author derivations, not included in req1 and not promoted to independently verified carrying theorems. Their purpose is to test possible repairs of the exact scalar construction. They do not classify the earlier canonical dipole families.
''')
put('NET.md',r'''# Net phase010 research result

The attempted new global mechanism was: finite shell eigenspace plus outgoing scattering and globally entire incidence might force a regular L2 angular incident density, which would exclude the plane's delta mass. That implication is now refuted by an exact ACTUAL physical pair, with a fresh correct standalone verdict.

For each fixed k,d and 0<|t|<=10^-3, q_t=(1-it)j0(k|x|)+t cos(k d dot x), s_t=t exp(ik|x|)/(k|x|), and two full analytic zero walls near pi/k and 2pi/k give a genuine auxiliary same-far-field pair. Its complete ambiguity space is span_C(q_t), not merely a selected incidence. Every nonzero member has two angular atoms and fails L2 angular regularity; the L2 ambiguity space is zero. Thus an L2 scattering-operator analysis can miss the ENTIRE nontrivial global-incidence ambiguity space of an actual pair. This is the precise new countertest, not a general physical counterexample to original uniqueness.

The complete-space classification immediately tests the actual plane endpoint: it cannot isolate one of the opposite atoms. Continued nonlinear testing in ATTACK lets both atom amplitudes and complex radial coefficients vary, with arbitrary compact smooth zero walls: unequal atom magnitudes force whole-wall failure in that ansatz. REPAIR tests arbitrary nonradial fields along a continuous connected nested-shell path from the scalar ground state; its author spectral argument retains the ground-state index and excludes the plane under those explicit path hypotheses. Both post-request calculations are outside the fresh verdict and are not counted as new independently accepted theorems.

What did NOT advance: no general single-plane uniqueness gap was closed, no exact original counterpair was found, and no all-radius estimate was obtained for the actual canonical six-control family. Phase009 full fiber finiteness is preserved. The scalar example supplies neither its full prescribed first field nor a replacement for its degenerate two-frame problem. This phase closes applicability of the angular-L2 proposal, not the original Goal.

First open original physical arrow: a general exclusion of the coefficient-one plane from the complete incidence ambiguity space of an arbitrary distinct admissible pair. The alternative exact-counterpair branch is also unsolved. The prior canonical globally entire two-frame continuation remains an unexcluded executable direction, but the scalar regularity/repair mechanism supplies no justified solution of its actual residual equation.
''')
put('RESULT.md',r'''# Phase010 research result

Terminal verdict: **CHECKPOINT**

The original fixed-k, fixed-d, coefficient-one-plane uniqueness/counterpair problem is **UNRESOLVED**. No original blueprint_verified.md, original theorem acceptance, Goal change or publication is claimed.

The new attempted mechanism was to use global radiation and finite-dimensional shell spectra to force L2 angular regularity of every incidence shared by two walls. A fresh independently checked exact physical construction disproves that implication. For every 0<|t|<=1/1000,

 q_t=(1-it)j0(k|x|)+t cos(k d dot x),
 s_t=t exp(ik|x|)/(k|x|),

have two complete analytic zero walls near k|x|=pi and 2pi. Both obstacles are bounded, one-sided smooth and have connected exteriors. The outgoing singularity is strictly inside both, and the actual common far field is the nonzero constant t/k. The incidence is globally entire. The full shell eigenspace is one-dimensional, and the COMPLETE globally entire incidence ambiguity space of these fixed obstacles is exactly span_C(q_t). Every nonzero member has two opposite angular point masses and cannot have an L2 Herglotz density.

The actual native verifier returned **correct**, critical_errors=[], gaps=[] for the complete S/P in req1. resp1 preserves the exact tool result and its two representations. This is scoped author-side acceptance of the stated physical counterattack; no old verdict is a proof premise. It is not an original counterpair: the same classification proves that exp(ik d dot x) is absent from that space.

Research continued through the endpoint repair. ATTACK.md gives an exact author calculation allowing independent complex coefficients of both plane atoms and both radial regular/outgoing fields, together with arbitrary moving compact smooth walls. Its first failed physical condition is the whole zero wall: unequal atom magnitudes are incompatible with even one such wall. REPAIR.md additionally tests arbitrary nonradial fields along continuous connected nested-shell paths from this scalar ground state; the author spectral argument blocks the plane under those explicit path assumptions. These two post-request derivations are NOT covered by req1 and are not promoted as independently checked theorems. They leave nonnested or different degenerate continuation components unclassified.

The exact rational checks in check.py/check.json confirm the uniform root margins and the all-N coefficient sum, exit0. The mathematical all-mode statement follows from the complete proof, not from the finite arithmetic checks. Native memory/search, actual primary PDF retrieval/extraction, exact request/response and all source builders are preserved. No failed verifier call occurred; the failed mathematical proposal and repair attempts remain in NEXT_ACTION, ATTACK, REPAIR, NET and native memory.

First open original physical arrow: a general exclusion of the coefficient-one plane from the complete incidence ambiguity space of an arbitrary distinct admissible pair. No exact counterpair was constructed. Phase009 full-fiber finiteness and all older failed attempts remain unchanged; the canonical affine/exponential-gap families and their actual all-mode globally entire-incidence obligation remain unexcluded.

This is a researched impasse for the new angular-regularity mechanism and its tested scalar repairs. It is not a new closure count toward original uniqueness. RESEARCH_MAP records the precise incremental scope without reopening the completed historical comparison. DEPENDENCY_GRAPH and DEPS identify the proof boundary; INTEGRITY and CHECKSUMS bind the files. New work is confined to phase010 and append-only native memory. All 387 prior entries covered by the available phase002--009 inventories/manifests checked unchanged.

RH_MODE=RETHLAS_ONLY, Device A, contract A_INDEPENDENT_RELAY_V1_20260908. Required configured pair gpt-6-astra/ultra; backend identity UNVERIFIED. No new support role, B, installation, service/model/settings change, external paid API, quota, Goal/control, Git/GitHub or publication action was performed. No verifier or computation remains running at this checkpoint.
''')
if not (p/'RESUME1.md').exists(): (p/'RESUME1.md').write_bytes((p/'RESUME.md').read_bytes())
put('RESUME.md',r'''# Resume after the phase010 researched checkpoint

Same session/problem c018_original/C018_NATIVE_LEAD_001. Original Goal UNRESOLVED. Terminal verdict CHECKPOINT. No active verifier or computation remains. Do not rerun initial judgment/B comparison or edit frozen earlier phases. All new records in phase010 plus append-only native memory; configured Astra/ultra, backend UNVERIFIED.

Read RESULT, NET, exact S/P, req1/resp1 and ACCEPT. One complete actual fresh native request returned correct with zero errors/gaps. Its full closure is independent of old PASS: uniform root construction, exact entire/outgoing fields, ground-state identity, full shared-incidence classification, finite-measure Fourier uniqueness and plane exclusion. Request/source bytes and both response representations are bound in INTEGRITY.

The proposed angular-L2 regularization route failed physically. An actual auxiliary nested pair has COMPLETE incidence ambiguity space span(q_t), q_t=(1-it)j0+t cos(z); every nonzero member has two angular atoms and no L2 density. Its common outgoing monopole is nonzero and singular only inside both obstacles. This is globally entire incidence, not an exterior-pole surrogate. It is not the original plane, which the exact full-space classification excludes for this pair.

The work did not stop at the verdict. ATTACK tests varying both atoms and radial coefficients with arbitrary compact smooth walls; its ellipse identity forces balanced atoms. REPAIR tests a general nonradial connected nested-shell continuation from this scalar ground state; its author argument fixes the ground-state index. Both are complete post-request author derivations, NOT in req1 and not independently accepted. Do not silently promote them or apply their restricted hypotheses to the full obstacle class.

First open original physical arrow: a general exclusion of the coefficient-one plane from the complete incidence ambiguity space of an arbitrary distinct admissible pair. No exact original pair is known. The prior canonical affine/exponential-gap constructions remain unexcluded and their nonzero-parameter globally entire two-frame condition with the complete prescribed first field remains a concrete possible continuation route. This phase neither solves that actual residual nor replaces it with the scalar example. If using that route, obtain its complete carrying F/core and later proof closure; historical hashes/PASS are only locators.

No new global estimate or executable scalar repair emerged after the exact tests. A subsequent route decision should use this failure to avoid assuming L2 regularity from physical radiation, or attempting to isolate one atom in a rank-one scalar ambiguity space. It should address the actual nonradial degenerate field/source conditions, or independently attack a distinct physical pair. No whole-history gate, theorem quota or empty-loop continuation is warranted.

Reproducibility: p.py generates exact S/P/request; check.py gives exact rational/integer output. dl.py records permitted primary PDF retrieval/extraction. ss.py and sv1.py materialize actual native outputs; f.py binds acceptance and records. CHECKSUMS.sha256 covers the final files. Preserve all submitted bytes, search failures and these limits. No original success or Goal operation occurred.
''')
for n,backup in [('RESEARCH_MAP.md','MAP0.md'),('DEPS.json','DEPS0.json'),('DEPENDENCY_GRAPH.mmd','GRAPH0.mmd')]:
    if not (p/backup).exists(): (p/backup).write_bytes((p/n).read_bytes())
maptext=(p/'RESEARCH_MAP.md').read_text()
maptext += '\nFinal evidence: actual req1/resp1 returned correct with zero errors/gaps; acceptance is exactly S/P. REPAIR.md is an additional author-only test of nonradial connected nested-shell continuation from the scalar ground state, using spectral-index continuity. It is not in req1, not a claim about the original arbitrary-pair class, and not a new independently accepted theorem.\n'
put('RESEARCH_MAP.md',maptext)
deps=json.loads((p/'DEPS.json').read_bytes());deps['req1']['actual_verdict']='correct';deps['req1']['critical_errors']=[];deps['req1']['gaps']=[]
deps['post_request_author_only']=['ATTACK.md','REPAIR.md'];deps['first_open_original_physical_arrow']='A general exclusion of the coefficient-one plane from the complete incidence ambiguity space of an arbitrary distinct admissible pair.'
put('DEPS.json',json.dumps(deps,indent=2))
graph=(p/'DEPENDENCY_GRAPH.mmd').read_text()+'\n GP[Author-only connected nested-shell spectral-index test] --> O\n'
put('DEPENDENCY_GRAPH.mmd',graph)
delta={'terminal_verdict':'CHECKPOINT','original_goal':'UNRESOLVED','phase':'010','problem_id':'c018_original/C018_NATIVE_LEAD_001','accepted_scoped_claim':'Exact actual auxiliary pair with complete non-L2 one-dimensional entire-incidence ambiguity space; prescribed single-plane excluded for that pair.','actual_verification':{'request':'req1.json','response':'resp1.json','verdict':'correct','critical_errors':0,'gaps':0,'representations':2},'new_original_general_gap_closed':False,'exact_original_counterpair':False,'failed_proposal':'Automatic angular L2 regularity from actual global incidence/outgoing fields and finite shell eigenspace.','post_request_author_only':['ATTACK.md','REPAIR.md'],'old_claims_preserved':['phase009 full original fiber finiteness','prior canonical affine/exponential-gap constructions remain unexcluded'],'first_open_physical_arrow':deps['first_open_original_physical_arrow'],'control_goal_git_publication_changes':False,'new_support_roles':0,'RH_MODE':'RETHLAS_ONLY','configured_model':'gpt-6-astra','configured_effort':'ultra','backend_identity':'UNVERIFIED'}
put('STATE_DELTA.json',json.dumps(delta,indent=2))
old8=p.parent/'phase_008';old9=p.parent/'phase_009';old=json.loads((old8/'old.json').read_bytes())
changes=[n for n,h in old.items() if not (p.parent/n).is_file() or sha(p.parent/n)!=h]
reports={}
for q in [old8,old9]:
    lines=(q/'CHECKSUMS.sha256').read_text().splitlines();bad=[]
    for line in lines:
        h,n=line.split('  ',1)
        if not (q/n).is_file() or sha(q/n)!=h: bad.append(n)
    reports[q.name]={'checked':len(lines),'changes':bad}
assert not changes and all(not x['changes'] for x in reports.values())
integrity={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actual_verification':{'request':'req1.json','response':'resp1.json','statement':'S.md','proof':'P.md','verdict':'correct','critical_errors':0,'gaps':0,'response_representations':2},'submitted_bytes_unchanged':True,'file_bindings':{n:{'sha256':sha(p/n),'bytes':(p/n).stat().st_size} for n in ['S.md','P.md','req1.json','resp1.json']},'earlier_phase002_through007_checked':len(old),'earlier_changes':changes,'frozen_manifests':reports,'exact_response_policy':'Complete native tool-result value preserved in both supplied representations; no inaccessible raw HTTP-byte claim.','backend_identity':'UNVERIFIED'}
put('INTEGRITY.json',json.dumps(integrity,indent=2))
files=sorted([x for x in p.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256'],key=lambda x:str(x.relative_to(p)).lower())
put('CHECKSUMS.sha256',''.join(sha(x)+'  '+x.relative_to(p).as_posix()+'\n' for x in files))
print(json.dumps({'verdict':'CHECKPOINT','actual_verifier':'correct','errors':0,'gaps':0,'older_checked':len(old)+sum(x['checked'] for x in reports.values()),'older_changes':changes,'hashed_phase010_files':len(files)}))

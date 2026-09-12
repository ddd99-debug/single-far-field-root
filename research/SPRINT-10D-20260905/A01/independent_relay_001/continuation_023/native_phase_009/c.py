from pathlib import Path
import hashlib,json,datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
def sha(q): return hashlib.sha256(q.read_bytes()).hexdigest()
req=json.loads((p/'req1.json').read_bytes())
resp=json.loads((p/'resp1.json').read_bytes())
representations=[resp['structuredContent']]+[json.loads(x['text']) for x in resp.get('content',[]) if x.get('type')=='text']
assert req['statement'].encode()==(p/'S.md').read_bytes()
assert req['proof'].encode()==(p/'P.md').read_bytes()
assert all(x['statement']==req['statement'] for x in representations)
assert all(x['verdict']=='correct' and not x['verification_report']['critical_errors'] and not x['verification_report']['gaps'] for x in representations)
bind=json.loads((p/'bind1.json').read_bytes())
changed=[n for n,v in bind.items() if sha(p/n)!=v['sha256']]
assert not changed,changed
old8=p.parent/'phase_008'
old=json.loads((old8/'old.json').read_bytes())
old_changes=[n for n,h in old.items() if not (p.parent/n).is_file() or sha(p.parent/n)!=h]
old8_changes=[]
for line in (old8/'CHECKSUMS.sha256').read_text().splitlines():
    h,n=line.split('  ',1)
    if not (old8/n).is_file() or sha(old8/n)!=h: old8_changes.append(n)
assert not old_changes and not old8_changes,(old_changes,old8_changes)
binding={'request':'req1.json','response':'resp1.json','statement':'S.md','proof':'P.md','verdict':'correct','critical_errors':0,'gaps':0,'response_representations':len(representations),'request_sha256':sha(p/'req1.json'),'response_sha256':sha(p/'resp1.json'),'statement_sha256':sha(p/'S.md'),'proof_sha256':sha(p/'P.md')}
put('INTEGRITY.json',json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actual_verification_binding':binding,'submitted_files_unchanged':list(bind),'earlier_phase002_through007_files_checked':len(old),'earlier_changes':old_changes,'phase008_files_checked':len((old8/'CHECKSUMS.sha256').read_text().splitlines()),'phase008_changes':old8_changes,'exact_bytes_policy':'All exact statement/proof/request/response strings materialized with write_bytes. The response preserves the complete actual native tool-result value in both supplied representations; no inaccessible raw HTTP-byte assertion.','backend_identity':'UNVERIFIED'},indent=2))
put('ACCEPT.md','''# Lead acceptance after fresh independent checking

The actual native verify_proof_service checked the complete exact S.md/P.md sent in req1.json and returned correct with no critical errors or gaps. resp1.json preserves its full tool result. INTEGRITY.json binds both supplied response representations to the exact statement and the immutable submitted proof/request. No earlier PASS substitutes for the carrying mathematics: S1/P is reproduced completely, and all new boundary-frequency and contact arguments are proved in full.

The lead accepts the exact theorem: for the original fixed k,d and coefficient-one plane, the complete class of admissible smooth sound-soft obstacles with a prescribed full complex far field is finite. The stated three-member clopen-opening conclusion is also accepted. The proof does not add a connectivity condition on the obstacle or its boundary, or any geometric/spectral restriction. The direct frequency proof retains its boundary term and uses no uniform regularity bound across competitors.

This is scoped author-side acceptance of a full-class physical finiteness theorem. It is not original uniqueness, an exact counterpair, or a final root nonauthor audit. The native author has made no Goal/control/publication change. ATTACK.md and PAIR.md were written after req1 and are not covered by its verdict. They do not claim to close the remaining original pair problem.
''')
first='Exclude or exactly realize a distinct pair remaining in the finite same-plane fiber, including separated nested whole zero walls for one actual p+s.'
put('NET.md','''# Exact phase009 net increment

The phase008 infinite-family alternative is now excluded by a complete new argument, freshly checked correct with no errors/gaps. The resulting theorem is unconditional FINITENESS of the full original fixed-plane far-field fiber. This is stronger than finite upper fibers, finite inclusion chains, local discreteness or a compact normalized interior sequence.

The carrying mechanism is geometric and uses actual physical fields. Three members with one pairwise filled hull force the same oriented tangent plane at every relative opening edge. A proper open patch of a smooth surface has an accessible edge. At such a tangent contact, the exact positive-gap integral forces a nonzero leading harmonic boundary polynomial to have zero Cauchy data on a plane, impossible. A direct shifted-center frequency proof establishes finite boundary vanishing order, including the critical points and arbitrarily flat positive gaps. Therefore all openings are clopen in one fixed compact smooth boundary, which has only finitely many components. An infinite homogeneous family is impossible, and the full finite-menu reduction excludes an infinite original fiber.

No uniform normalization, surface-source cancellation, smooth geometric limit or analytic boundary continuation is inferred or needed. The original p+s fields and whole traces are used directly. No new sharp constant or numerical PDE certificate is claimed. The classical boundary unique-continuation method and phase-space inequality are not counted as discoveries; the new accepted consequence is the full physical finiteness conclusion and its actual hull/contact composition.

The executed downstream pair attack does not prove that a finite fiber is a singleton. An isolated pair lacks the third boundary used in the tangency inference. Transverse contacts survive the local test when the necessary angle condition is compatible; separated nested whole zero walls have no edge. Green energy retains the actual normal-derivative sources and gives no contradiction. ATTACK and PAIR preserve these tests, outside req1.

Original Goal UNRESOLVED. First unproved physical arrow: '''+first+'''

The canonical affine/exponential-gap constructions remain unchanged and unexcluded. Their parameter changes the incidence and outgoing data, so the present fixed-fiber theorem is not an obstruction to their entire-incidence continuation or a proof of the pure-plane endpoint.
''')
put('RESULT.md','''# Phase009 researched checkpoint

Terminal verdict: CHECKPOINT

Original Goal: UNRESOLVED. Same native session, problem_id c018_original/C018_NATIVE_LEAD_001. CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908; Device A; RH_MODE=RETHLAS_ONLY. Mathematical roles configured gpt-6-astra/ultra; unexposed backend identity UNVERIFIED.

New accepted result: for every full complex far-field datum, only FINITELY MANY admissible obstacles in the ENTIRE original class produce it under the fixed k,d and coefficient-one plane. No obstacle/boundary connectedness, convexity, analyticity, nesting, symmetry, size, multiplicity or finite-parameter restriction is added. This closes the infinite fixed-hull physical alternative retained in phase008.

Actual independent verification: exact req1.json, bound to S.md and complete P.md, received correct with zero critical errors and gaps. The full earlier S1/P carrying proof and all new lemmas were supplied. resp1.json preserves both actual tool-result representations; INTEGRITY.json checks their statement binding and the immutable request/proof. This is scoped author-side verification, not original completion or final root audit.

The decisive new step is exclusion of an accessible tangent opening edge using three actual members of a common-hull family and a fully proved boundary-frequency argument. All openings must instead be unions of components of one fixed smooth boundary, giving the contradiction to an infinite homogeneous family. No surface source is removed and no normalization bound is assumed.

Downstream actual research: ATTACK.md tests the isolated-pair geometry, complete boundary jets, phase variation and the nested two-zero-wall energy identity. PAIR.md checks why varying-incidence/data canonical paths are not excluded by fixed-fiber finiteness. These post-request tests are author-only and are not covered by req1. They produce no exact physical counterpair and no full uniqueness proof.

Exactly one first unproved physical arrow: '''+first+'''

The new gap closed is unrestricted fiber finiteness, not the remaining two-member uniqueness question. No blueprint_verified for the original problem is asserted. The earlier canonical families and every frozen failure/request/result remain unchanged. RESEARCH_MAP retains the completed historical distinctions and gives only the newly relevant compact comparison.

Preservation: '''+str(len(old))+''' phase002--007 files and all 58 phase008 manifest files were checked unchanged. New artifacts, raw actual request/response, primary downloads/texts, scripts, dependency graph, source audit, resume and checksums are in phase009. No Goal/control/Git/B/Issue/PR/publication/service/settings/model/install/quota action or formalization occurred. No verifier or subprocess remains active at this checkpoint.
''')
(p/'RESUME1.md').write_bytes((p/'RESUME.md').read_bytes())
put('RESUME.md','''# Resume after phase009

Terminal lane verdict CHECKPOINT; original Goal UNRESOLVED. Preserve this complete source packet and phase001--008. Same session/problem_id, fixed k,d and coefficient-one plane, full original obstacle class. No repeat initial judgment, B review or broad history comparison.

Strongest new result: full-class unconditional fixed-plane far-field fiber finiteness. Read S.md, complete P.md (including exact C.md carrying statement/proof), N.md, actual req1/resp1, ACCEPT, RESULT and NET. Fresh actual native verification returned correct, no errors/gaps. Both response representations and exact request/proof bindings are checked in INTEGRITY. No historical PASS is a premise for a new application.

The proof first rules out infinite boundary vanishing by a direct harmonic-lift weighted-frequency argument with an O(r^2) center shift. It then excludes a cone of a second zero sheet tangent to a smooth Dirichlet wall, even for flat positive gaps. Three actual homogeneous-family members supply common oriented tangency at every opening edge; an accessible disk supplies the cone. Therefore each opening is clopen in any other fixed compact smooth boundary. Finitely many components exclude an infinite homogeneous family. The complete finite-menu reduction then excludes an infinite original fiber. No normalization, source-free limit or geometric compactness assumption is used.

Exactly one first open physical arrow: '''+first+'''

ATTACK.md and PAIR.md preserve the executed post-request tests and are not covered by the verdict. The third-member tangency inference does not apply automatically to an isolated pair. A transverse actual contact has only the weaker two-plane leading-jet condition; a separated nested pair has no opening edge. The actual bounded-difference Green energy is compatible with nonzero eigenfields and retains normal-derivative surface sources. No admissible intersection/smoothing or a third same-hull member was constructed for a general pair.

The canonical affine/exponential-gap families retain their earlier full first field and all-mode domains; their nonzero-parameter entire incidence remains unexcluded. Their incidence/common outgoing data vary, so this fixed-fiber theorem does not classify that path. A new proof using them must obtain their full carrying F/core mathematics rather than old verdicts.

Next route choice is autonomous. A substantive next step must handle an actual isolated pair or the original global continuation condition; merely recounting finiteness or adding a condition excluded from the original class is not original completion. The checkpoint follows a closed general physical gap and the executed downstream pair tests, not just one auxiliary verifier response. There is no active verifier or subprocess. New work must go to a later user-authorized output directory if this packet has been frozen.
''')
mp=(p/'RESEARCH_MAP.md').read_text()
(p/'MAP0.md').write_bytes(mp.encode('utf-8'))
mp=mp.replace('phase009 candidate','phase009 accepted theorem').replace('The new candidate closes','The new accepted theorem closes').replace('The new candidate','The new theorem')
mp+='\nActual status at checkpoint: S/P/req1 received a fresh native correct verdict with no errors or gaps, preserved in resp1. Accepted scope is full-class fiber finiteness; original uniqueness remains unresolved. No historical missing-proof label has been treated as falsity.\n'
put('RESEARCH_MAP.md',mp)
deps=json.loads((p/'DEPS.json').read_bytes())
(p/'DEPS0.json').write_bytes((p/'DEPS.json').read_bytes())
deps['status']='accepted_scoped_full_class_finiteness';deps['actual_verification']=binding
deps['post_submission_author_only']=['ATTACK.md','PAIR.md']
deps['first_open_arrow']=first
put('DEPS.json',json.dumps(deps,indent=2))
put('STATE_DELTA.json',json.dumps({'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'009','contract_revision':'A_INDEPENDENT_RELAY_V1_20260908','device':'A','RH_MODE':'RETHLAS_ONLY','visibility':'same-session supplied history and public primary literature','configured_math_roles':'gpt-6-astra/ultra','effective_backend_identity':'UNVERIFIED','terminal_verdict':'CHECKPOINT','original_goal':'UNRESOLVED','accepted_scope':['unconditional finiteness of the entire original fixed-plane far-field fiber','clopen-opening geometry for every at-least-three-member fixed-pairwise-hull family'],'closed_physical_arrow':'infinite homogeneous same-plane fixed-pairwise-hull family excluded','first_open_arrow':first,'original_closure':False,'actual_verification':binding,'post_request_author_tests':['ATTACK.md','PAIR.md'],'canonical_source_families':'unchanged and unexcluded; entire incidence and pure-plane endpoint not classified','frozen_files_checked':len(old)+58,'frozen_changes':[],'new_output_root':'results/c018_original/C018_NATIVE_LEAD_001/phase_009','append_only_memory_branch':'phase009_contact','control_goal_git_b_publication_changes':[],'formalization':None},indent=2))
put('DEPENDENCY_GRAPH.mmd','''flowchart TD
 O[Original plane and complete physical class] --> P[Actual analyticity and outgoing equality on unbounded component]
 P --> V[Two independent real restrictions and Fourier volume bound]
 V --> M[Finite actual exterior menus; complete C proof]
 M --> H[Infinite fiber implies one infinite pairwise fixed hull]
 B[Classical boundary frequency method; direct N proof] --> F[Finite boundary vanishing order]
 F --> T[Accessible tangent secondary zero sheet impossible]
 H --> G[Three actual members force oriented tangency at opening edges]
 G --> T
 T --> C[Openings clopen in one fixed smooth boundary]
 C --> X[Infinite homogeneous family impossible]
 X --> FIN[Complete original fiber finite; fresh req1 correct]
 FIN --> GAP[OPEN: exclude or realize a distinct actual pair]
 A[ATTACK and PAIR: post-request author tests] -. scope limit .-> GAP
 K[Earlier canonical global-incidence route remains unexcluded] -. unchanged .-> GAP
''')
put('SRC.md','''# Actual source and tooling audit

The exact original input was re-read in this phase. Native memory_init, memory_search, memory_append, branch_update and search_arxiv_theorems were actually used in the same problem_id. The first two contact queries returned irrelevant mixed-boundary/free-boundary/analytic-boundary results, retained in the actual tool transcript and summarized in native memory. search.json preserves the complete subsequent actual full-fiber query result. No returned Maxwell, elastic, polyhedral or free-boundary theorem is a carrying premise.

Primary BG: https://arxiv.org/pdf/1605.02363, Banerjee--Garofalo, arXiv:1605.02363v1. Download and extraction succeeded with the exact byte/hash records in dl.json. BG.pdf/BG.txt are retained. The statement, definitions, weighted first-variation proof, shifted-center comparison and dyadic iteration in Sections 3--7 were read. An initial web HTML request returned a cache miss; the actual PDF retrieval succeeded. N.md proves the exact needed qualitative smooth-boundary constant-coefficient case directly, including its positive boundary term and every radius comparison, so no unprovided theorem proof is a black box.

Primary KZ: https://arxiv.org/pdf/2102.07281, Kenig--Zhao. The PDF and extracted text were obtained and retained as retrieval evidence. The full 78-page singular-set proof was not read or imported. It is not in the dependency graph.

Frozen C015 f018 was re-read only for the bounded stated-conclusion comparison. Its absent carrying proof is not used. LZ/LY provenance remains exactly as documented in the reproduced phase008 proof; no newly claimed outside-scope application is made.

Installed Python C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe and installed pdftotext D:/texlive/2023/bin/windows/pdftotext.exe were executed. No installation or upgrade. b.py materializes the initial proposal and downloads; p.py materializes exact statement/proof/request; ss.py saves the actual theorem-search result; sv1.py saves the actual native verifier result with write_bytes; a.py/n.py preserve downstream attacks; i.py/c.py perform binding/preservation checks and reports. The proof is exact analysis, not a finite-mode or floating-point scattering computation. No numerical certificate or formal proof claim is made.

The actual verify_proof_service was used at its existing configured endpoint/timeout. No model setting, backend route, service, Goal, B task, Git or publication operation was changed. Backend identity remains UNVERIFIED. Do not rerun these builders against the frozen packet; use a new authorized output directory for any future replay or repair.
''')
files=sorted(q for q in p.iterdir() if q.is_file() and q.name!='CHECKSUMS.sha256')
put('CHECKSUMS.sha256',''.join(sha(q)+'  '+q.name+'\n' for q in files))
print(json.dumps({'terminal_verdict':'CHECKPOINT','original':'UNRESOLVED','fresh_verdict':'correct','files_hashed':len(files),'frozen_files_unchanged':len(old)+58,'accepted':'full-class fixed-plane fiber finiteness'}))

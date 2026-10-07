from pathlib import Path
import json, hashlib, datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
reports=[]
for reqname,respname,sname,pname in [('req1.json','resp1.json','S1.md','P.md'),('req2b.json','resp2.json','S2b.md','P2b.md')]:
    req=json.loads((p/reqname).read_text(encoding='utf-8'))
    resp=json.loads((p/respname).read_text(encoding='utf-8'))
    representations=[resp['structuredContent']]+[json.loads(c['text']) for c in resp.get('content',[]) if c.get('type')=='text']
    assert req['statement'].encode()==(p/sname).read_bytes()
    assert req['proof'].encode()==(p/pname).read_bytes()
    assert all(x['statement']==req['statement'] for x in representations)
    assert all(x['verdict']=='correct' and not x['verification_report']['critical_errors'] and not x['verification_report']['gaps'] for x in representations)
    reports.append({'request':reqname,'response':respname,'statement':sname,'proof':pname,'verdict':'correct','critical_errors':0,'gaps':0,'representations_bound':len(representations),'request_sha256':hashlib.sha256((p/reqname).read_bytes()).hexdigest(),'response_sha256':hashlib.sha256((p/respname).read_bytes()).hexdigest()})
old=json.loads((p/'old.json').read_text(encoding='utf-8'))
changed=[n for n,h in old.items() if not (p.parent/n).is_file() or hashlib.sha256((p.parent/n).read_bytes()).hexdigest()!=h]
assert not changed,changed
oldbind=json.loads((p/'bind0.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((p/n).read_bytes()).hexdigest()==v['sha256'] for n,v in oldbind.items())
put('INTEGRITY.json',json.dumps({'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verification_bindings':reports,'frozen_phase002_through007_files_checked':len(old),'frozen_changed':changed,'preserved_initial_phase008_requests_and_drafts':list(oldbind),'exact_bytes_policy':'All statement/proof/request/response strings materialized using write_bytes; no rendered newline reconstruction.','scope':'No audit of unexposed model routing; backend identity UNVERIFIED.'},indent=2)+'\n')
put('ACCEPT2.md',r'''# Actual scoped acceptance after the second fresh check

The exact req2b.json statement is S2b.md; its complete proof is P2b.md. The proof reproduces the entire S1 statement and P proof, then proves the actual restriction, compactness, overlap-volume and opening claims. resp2.json preserves the complete actual native tool result. Both response representations are bound to the submitted statement, and both report correct with zero critical errors and gaps. See INTEGRITY.json for exact hashes and byte bindings.

The lead accepts S2b only in its full stated conditional scope: IF the original same-plane fiber is infinite, it has the specified infinite homogeneous physical subfamily with macroscopic bounded common-exterior cavities and shrinking disjoint openings on one fixed hull. This also proves the explicitly stated conditional finiteness consequence for a class whose pairwise bounded cavity volumes are all at most the threshold. It neither proves such an infinite physical family exists nor excludes it under the full original assumptions.

The source-bearing compact limit is not asserted to solve a free Helmholtz equation in the hull or to be an entire outgoing field. No original counterpair or full uniqueness proof is accepted. The common field on E is a selected subfamily member's actual field, with no unproved extension of an unrelated initial anchor. EDGE.md and the repair attempts in ATTACK remain outside the verified claims.
''')
net=r'''# Exact phase008 net increment

The new accepted physical conclusion is a finite menu of actual unbounded common-exterior regions relative to any one coefficient-one-plane anchor, for its ENTIRE same-data fiber. Its complete upper fiber is finite, including nonnested supersets. A uniform menu bound implies that any infinite fiber contains an infinite subfamily with one fixed pairwise filled hull.

The downstream actual-field test then proves that such a subfamily can be chosen with total bounded common-exterior cavity volume >3pi^2/(32k^3) for EVERY distinct pair. Its same fixed hull has pairwise disjoint nonempty exterior openings of positive areas tending to zero, and the fields match the complete actual exterior Cauchy data there. These are necessary conditions on the original physical objects, with no incidence substitution and no artificial residual. They sharpen the finiteness route by isolating macroscopic cavities together with vanishing-area openings.

Not counted anew: the Fourier/Bessel phase-space inequality; physical real/imaginary independence; a containing radius from plane dominance; eigenvolume bounds on inclusion chains or on one pair's filled differences; the general warning that a shell inverse or formal jets do not imply entire incidence. The C015 supplied statement already contains the radius/chain/per-pair results and the common-cavity warning. The bounded comparison is in RESEARCH_MAP.md. No global historical novelty claim is made.

Actual verification: req1/resp1 and req2b/resp2 are fresh native correct results, zero errors/gaps, with full exact statements and all carrying proofs supplied. Earlier drafts S/P0 and S2/P2/req2, all source retrieval failures, and all author attacks remain preserved. EDGE.md is a later author-only critical-edge derivation outside these verdicts.

Original closure: none. Finite exterior menus are not finite obstacle fibers; the macroscopic cavity and shrinking-opening alternative is still permitted by the original class. The compact restricted fields retain boundary sources, and the actual amplitudes/trace norms have no proved uniform control that would rule this out. Even full-fiber finiteness would not exclude two isolated competitors.

The phase007 affine and exponential-gap constructions remain unexcluded with their exact full first field and stated source domains. No fixed-nonzero-parameter entire incidence was proved or disproved for them in this phase. The separate finiteness attack was chosen because it supplied a new full-class physical counting estimate, not because an outer summary ruled out those constructions.
'''
put('NET.md',net)
first='Exclude or exactly realize the homogeneous actual same-plane family with one fixed pairwise filled hull, matching exterior Cauchy data, shrinking disjoint openings and macroscopic bounded common-exterior cavities.'
result=r'''# Phase008 researched checkpoint

Terminal verdict: CHECKPOINT

Original Goal: UNRESOLVED. Same problem_id c018_original/C018_NATIVE_LEAD_001, same native session. RH_MODE=RETHLAS_ONLY, Device A, configured gpt-6-astra/ultra mathematical roles; unexposed backend identity UNVERIFIED.

Two complete scoped physical candidates received fresh native correct verdicts, with no critical errors or gaps:

- S1.md/P.md: finite actual unbounded common-exterior menus for the full same-plane fiber; finite complete upper fibers; and a fixed pairwise filled-hull subfamily if the fiber is infinite.
- S2b.md/P2b.md: that hypothetical infinite physical subfamily has normalized actual restricted fields with a nonzero compact L2 limit, pairwise bounded common-exterior cavity volume >3pi^2/(32k^3), and disjoint positive-area exterior openings whose areas tend to zero while matching the actual exterior Cauchy data.

These results retain the fixed k,d, coefficient-one plane, whole zero boundary traces, outgoing fields and complete obstacle-component allowance. They do not prove original uniqueness, unrestricted fiber finiteness, or any exact counterpair. The conditional finiteness consequence for uniformly small or absent bounded overlap cavities is expressly scoped and does not replace the original class.

First open physical arrow: '''+first+r'''

Executed attacks and limits: finite-anchor descent does not count minimal competitors; the filled-difference cavity term cannot be removed; the normalized compact limit has boundary sources and is not an entire outgoing field; curved normal reflection has a Helmholtz defect. A subsequent author-only EDGE.md derives a common zero-gradient condition at any relative opening edge, showing why a nonzero-normal-derivative division cannot simply repair that edge. It is not part of either accepted request.

The earlier canonical affine/exponential-gap sources remain unexcluded and unchanged. This phase makes no claimed application of their F/core carrying proof, and no claim that their entire-incidence problem has been solved. The completed broad history map was not reopened. RESEARCH_MAP.md gives only the newly relevant C015 comparison and primary-proof scope.

Reproducibility and preservation: exact statements, full proofs, actual req1/resp1 and req2b/resp2, the unsubmitted earlier req2, all builders, primary PDF/text and retrieval failures are saved here. INTEGRITY.json checks both response representations, exact UTF-8 statement/proof bindings, initial phase008 drafts, and '''+str(len(old))+r''' frozen earlier files. CHECKSUMS.sha256 covers this packet. No finite numerical PDE approximation is used as evidence. The displayed constant check is algebraic; no numerical certificate verdict is claimed.

No Goal/control/Git/B/service/model/settings/install/quota/publication operation or formalization occurred. The checkpoint follows the completed actual downstream attack and its first unresolved physical condition, not merely the local correct verdicts. No original blueprint_verified is asserted.
'''
put('RESULT.md',result)
if not (p/'RESUME1.md').exists(): (p/'RESUME1.md').write_bytes((p/'RESUME.md').read_bytes())
resume=r'''# Resume after the genuine phase008 researched checkpoint

Original Goal UNRESOLVED; terminal lane verdict CHECKPOINT. Same session/problem_id and original coefficient-one plane at the fixed k,d. Preserve all earlier files, exact requests/responses and rejected/unsubmitted drafts. Do not repeat initial judgment, B review, or the completed broad historical comparison.

Read RESULT.md, NET.md, S1/P, S2b/P2b, actual resp1/resp2, ATTACK.md, REPAIR.md and EDGE.md as needed. Both exact submitted candidates were freshly checked correct with no errors/gaps; full statements/proofs are included, not represented by hashes or old verdicts. INTEGRITY.json binds both response representations. These are scoped physical conclusions, not original completion.

Strongest accepted new result: relative to any actual same-plane obstacle, finitely many unbounded common-exterior regions occur across the full fiber; its actual upper fiber is finite. Uniformity gives an infinite pairwise fixed-hull subfamily if a fiber is infinite. Actual restricted-field compactness forces every pair of a further subfamily to have bounded common-exterior cavity volume >3pi^2/(32k^3). On the same hull the exterior openings are pairwise disjoint, positive in area but shrinking to zero, and match the actual full exterior Cauchy data.

Exactly one first open physical arrow for this retained route: '''+first+r'''

The tested limit argument does not remove the boundary sources of zero extension. Neither normalized amplitudes nor the actual trace-to-interior control have a proved uniform bound. A finite physical inner-anchor cover would suffice for finiteness but was not constructed. Flat reflection does not transport the Helmholtz equation across curved walls. EDGE.md additionally proves author-side that a relative opening edge is on every obstacle boundary, with a common zero gradient and common exterior Taylor jets. EDGE is outside the submitted/verified claims; no all-openings-have-edges, convergent Taylor series, or boundary continuation conclusion is asserted.

A concrete further test would have to use the fixed actual exterior Cauchy data to control the source-bearing eigenfields through these vanishing-area openings, INCLUDING their critical edge sets, or produce an exact physical construction meeting the same data. An arbitrary load or perforated-domain countermodel cannot classify that actual family. Even a proof of whole-fiber finiteness would leave excluding a distinct finite pair. Route choice remains mathematical and autonomous; no theorem quota or repetition is requested.

The phase007 actual affine and exponential-gap families remain unexcluded and retain the full canonical first field; their fixed-nonzero-parameter entire incidence is unchanged and undecided by this phase. No rollback to formal jets or promotion of their old source estimates occurred. This phase chose a different full-class physical finiteness estimate; do not infer that the source construction failed.

Primary grounding: LZ.pdf/LZ.txt contains the author paper; its full relevant reflection proof was read and its flat hypotheses prevent a general smooth-wall application. LY original proof could not be downloaded; the exact needed phase-space bound is proved directly. C015 f018 was compared only at the statement level; its absent proof was not imported. The compact comparison is in RESEARCH_MAP.md, with the earlier broad comparison retained by reference.

All new results are phase008 and append-only native memory. No Goal/control/Git/B/service/settings/installation/quota/publication action occurred. There is no active verifier or subprocess when this final checkpoint is written. Outer publication remains external to the native mathematical role.
'''
put('RESUME.md',resume)
mp=(p/'MAP0.md').read_text(encoding='utf-8').replace('before verdicts','after actual verdicts').replace('fresh req1 pending','fresh req1/resp1 correct, zero errors/gaps').replace('Req2 is prepared, not yet submitted while req1 runs.','The strengthened S2b/P2b/req2b includes the full carrying statement and proof, plus the actual shrinking-opening conclusion; fresh resp2 is correct, zero errors/gaps. Earlier S2/P2/req2 remain unsubmitted drafts.').replace('Phase008 S2/P2:','Phase008 S2b/P2b:')
mp+='\nThe relative-edge condition in EDGE.md is a separate post-request author derivation. It is not claimed to be covered by either verdict. The accepted scope and no-original-closure distinction are in ACCEPT1.md and ACCEPT2.md.\n'
put('RESEARCH_MAP.md',mp)
deps=json.loads((p/'DEPS0.json').read_text(encoding='utf-8'))
deps['proof_closure']={'S1.md':['P.md'],'S2b.md':['P2b.md (contains exact S1 statement and all of P.md, then Lemmas A--D)']}
deps['requests']={r['request']:r for r in reports}
deps['terminal_verdict']='CHECKPOINT';deps['first_open_arrow']=first
deps['author_attacks_outside_requests']=['ATTACK.md sections 1,2,5','EDGE.md entire author-only local critical-edge proof']
deps['preserved_unsubmitted_drafts']=['S.md','P0.md','S2.md','P2.md','req2.json']
put('DEPS.json',json.dumps(deps,indent=2)+'\n')
put('STATE_DELTA.json',json.dumps({'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'008','contract_revision':'A_INDEPENDENT_RELAY_V1_20260908','device':'A','RH_MODE':'RETHLAS_ONLY','configured_math_roles':'gpt-6-astra/ultra','effective_backend_identity':'UNVERIFIED','terminal_verdict':'CHECKPOINT','original_goal':'UNRESOLVED','accepted_scope':['finite actual outer-region menus over the full same-plane fiber','finite actual upper fibers including nonnested supersets','fixed pairwise filled hull necessary for an infinite fiber','actual source-bearing restriction compactness','macroscopic bounded-overlap cavities and shrinking disjoint Cauchy-matched openings necessary for an infinite fiber'],'first_open_arrow':first,'original_closure':False,'canonical_source_families':'preserved, unexcluded, entire incidence not decided','actual_verifications':reports,'canonical_control_edits':[],'publication_actions':[],'frozen_earlier_files_unchanged':len(old),'new_output_root':'results/c018_original/C018_NATIVE_LEAD_001/phase_008','append_only_memory_branch':'phase008_upper_fiber'},indent=2)+'\n')
put('OPS.md',r'''# Actual tooling and reproducibility

Installed Python C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe executed the saved deterministic scripts. Installed pdftotext D:/texlive/2023/bin/windows/pdftotext.exe extracted the downloaded primary author PDF. No runtime/package installation or upgrade occurred. Only this phase directory and existing append-only native memory were written.

b.py materialized the initial claim/proof and froze an integrity snapshot. f.py produced S1/P/req1 and an exact algebraic constant check; a.py preserved the first cavity draft; a2.py produced the complete second request including its carrying statement and the opening proof. req2 was never submitted; req2b was. ss/ss2 retain actual native theorem-search outputs. dl.py and src0.json preserve the successful author-paper download and failed LY retrieval. sv1.py/sv2.py materialize the exact actual tool-result JSON values using write_bytes. m.py preserved the preliminary comparison/dependencies; r.py preserved an active resume. e.py records the author-only edge test. c.py performs final bindings/integrity and writes the final checkpoint. Re-running builders in this frozen packet is not authorized; inspect their exact code and use a fresh later output directory if replay is needed.

There is no finite-mode scattering computation and no floating-point PDE evidence. The value in check.json is display-only after the exact rational constant-square identity. The mathematical Fourier integrals, source-bearing energy restrictions and topological coding are proved in the submitted text. No Horizon/Lean claim is made.

All live requests used the actual native verify_proof_service at its configured endpoint/timeout; no replacement API route or configuration change was used. Each actual response is retained completely in text and structured representations. The original problem is not declared solved by these scoped checks.
''')
dg=(p/'DEPENDENCY_GRAPH.mmd').read_text(encoding='utf-8')
dg=dg.replace('Q --> GAP','Q --> W[Disjoint shrinking openings and actual Cauchy matching]\n+ W --> GAP').replace('\n+ W','\n W')
put('DEPENDENCY_GRAPH.mmd',dg)
files=sorted(x for x in p.iterdir() if x.is_file() and x.name!='CHECKSUMS.sha256')
put('CHECKSUMS.sha256',''.join(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+x.name+'\n' for x in files))
print(json.dumps({'terminal_verdict':'CHECKPOINT','original':'UNRESOLVED','fresh_verdicts':[x['verdict'] for x in reports],'old_files_unchanged':len(old),'files_hashed':len(files)}))

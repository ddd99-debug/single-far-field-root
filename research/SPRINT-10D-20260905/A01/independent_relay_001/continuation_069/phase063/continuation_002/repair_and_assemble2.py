from pathlib import Path
import hashlib,json,datetime
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
core=(P/'P_CORE.md').read_bytes()
replacements=[
 (b'because ||P_epsilon-P0||<1 and its restrictions between the two ranges are inverse isomorphisms.',b'because ||P_epsilon-P0||<1 makes each projection restriction injective: P_epsilon x=0 for x in ran P0 would give ||x||<=||P_epsilon-P0||||x||, and the reverse restriction is identical. The two injections imply equal rank3. Each is an equivariant isomorphism; they are NOT asserted to be mutual inverses.'),
 (b'points at angles with b0<=0 have a full radial channel, and at other angles every fluid point is on the inner or outer side of its fiber and can move radially to the inner/outer free region.',b'points at angles with b0<0 have a full radial channel. At b0=0 the midpoint r=R is on the wall and is NOT fluid; every actual fluid point on that ray has r<R or r>R and can move radially to the respective inner/outer free region. At b0>0 each fluid point is likewise on the inner or outer side of its closed radial fiber and connects to the corresponding free region.')]
rep=[]
for old,new in replacements:
    assert core.count(old)==1
    core=core.replace(old,new)
    rep.append({'old':old.decode(),'new':new.decode()})
(P/'P_REPAIRED_CORE.md').write_bytes(core)
source_old=(P.parent.parent/'phase_062'/'continuation_003'/'SUBMITTED_PROOF.md').read_bytes()
assert sha(source_old)=='8648f2b092f1805954a479e24a0ebd4bb771f8d59d70ab537bfa4d5524faa2b1'
foundation=source_old[source_old.index(b'# F. Complete outgoing and variational foundation'):]
match_source=(P.parent/'P_CORE.md').read_bytes()
match=match_source[match_source.index(b'## 0. Physical scope and the retained old matching interface'):match_source.index(b'## 1. Fixed-background potentials and the actual several-ball family')]
(P/'MATCHING_OLD_EXACT.md').write_bytes(match)
adapted=('In THIS appendix D=A union C and G_D is its COMPLETE outgoing Dirichlet Green kernel, constructed by the full fixed-obstacle inverse below. It has zero value on every A/C wall and L_k G_D=-delta. This differs from the A-ONLY G_A used in new section5. The old source label G_A is explicitly renamed G_D in the following whole argument; no source or boundary is dropped.\n\n').encode()+match.replace(b'G_A',b'G_D')
(P/'MATCHING_ADAPTED.md').write_bytes(adapted)
old33=(P.parent.parent/'phase_033'/'P.md').read_bytes()
finite=old33[old33.index(b'## Carrying finite-order lemma, reproduced in full'):old33.index(b'## Lemma A:')]
(P/'FINITE_ORDER_EXACT.md').write_bytes(finite)
statement=(P/'SUBMITTED_STATEMENT.md').read_bytes()+b'\n\n# NEW DEPENDENT EXTENSION (complete statement)\n\n'+(P/'S2.md').read_bytes()
proof=core+b'\n\n# NEW DEPENDENT PARITY AND FINITE-ESCAPE PROOF\n\n'+(P/'P2_CORE.md').read_bytes()
deps=[]
for title,data,origin,raw in [('Complete old outgoing foundation',foundation,'phase_062/continuation_003/SUBMITTED_PROOF.md',source_old),('Complete old matching with explicit G_D namespace repair',adapted,'phase_063/P_CORE.md; exact old bytes in MATCHING_OLD_EXACT, adapted bytes in MATCHING_ADAPTED',match_source),('Complete old finite-boundary-order proof',finite,'phase_033/P.md',old33)]:
    proof+=('\n\n# COMPLETE DEPENDENCY: '+title+'\n\n').encode()+data
    deps.append({'title':title,'bytes':len(data),'sha256':sha(data),'origin':origin,'source_sha256':sha(raw),'representation':'adapted explicit namespace' if data==adapted else 'exact contiguous source bytes'})
for name,data in [('S_REPAIRED_EXTENDED.md',statement),('P_REPAIRED_EXTENDED.md',proof),('SUBMITTED_STATEMENT_REQ2.md',statement),('SUBMITTED_PROOF_REQ2.md',proof)]:
    q=P/name
    if q.exists():raise RuntimeError('Refusing overwrite '+name)
    q.write_bytes(data)
(P/'req2.json').write_text(json.dumps({'statement':statement.decode('utf8'),'proof':proof.decode('utf8')},ensure_ascii=False,indent=2),encoding='utf8')
(P/'DEPENDENCY_BINDING_REQ2.json').write_text(json.dumps(deps,ensure_ascii=False,indent=2),encoding='utf8')
(P/'REPAIR_EXACT.json').write_text(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'original_S_A_D_unchanged':True,'core_replacements':rep,'matching_repair':'Explicit D=A union C; complete G_D construction and zero whole A/C traces; preserved raw old bytes and adapted new bytes','new_claims':'E1 entire equatorial interval and E2 tilted irregular finite family; appended complete independent proofs plus exact old finite-order proof','rejected_req1_status':'wrong3critical0gaps'},ensure_ascii=False,indent=2),encoding='utf8')
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'prepared_not_dispatched','statement_bytes':len(statement),'statement_sha256':sha(statement),'proof_bytes':len(proof),'proof_sha256':sha(proof),'timeout_seconds':3600,'request':2,'stage_prior_dispatched':3}
(P/'REQUEST_BINDING_REQ2.json').write_text(json.dumps(binding,indent=2),encoding='utf8');print(json.dumps(binding))

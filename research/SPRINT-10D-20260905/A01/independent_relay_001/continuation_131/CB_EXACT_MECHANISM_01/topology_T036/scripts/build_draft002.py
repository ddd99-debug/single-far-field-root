from pathlib import Path
import json,hashlib,datetime
root=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T036')
src=root/'draft_packet001'; dst=root/'draft_packet002'
dst.mkdir(parents=True,exist_ok=True)
s=(src/'STATEMENT.md').read_text(encoding='utf-8')
s=s.replace('Let S be reflection in a real plane parallel to d, so p(Sx)=p(x). Put D0=D, D1=S(D)', 'Let rho(x)=Qx+b be a Euclidean isometry, Q orthogonal, with Qd=d and exp(ik d.b)=1, so p(rho^-1 x)=p(x). Put D0=D, D1=rho(D)')
s=s.replace('D differs from S(D)', 'D differs from rho(D)')
s=s.replace('Thus, unless the reflected donors themselves already form a distinct same-original-plane matching pair, this specified two-copy method cannot construct a first distinct matching CB target contained in K.', 'An independently realized nontrivial target T and field V satisfying these hypotheses would therefore prove that the two distinct donors have equal complete original-p data. Donor matching is a CONCLUSION, not an assumed prior fact. The implication does not prohibit this construction from supplying a first counterpair.')
p=(src/'PROOF.md').read_text(encoding='utf-8')
p=p.replace('if the reflected materials differ','if the rigid-image materials differ')
p=p.replace('Reflection preserves volume and smooth regular openness.', 'A Euclidean isometry preserves volume and smooth regular openness. Its pullback preserves the Laplacian, all actual material walls and outgoing radiation. Since Qd=d and exp(ik d.b)=1, U1(x)=U0(rho^-1 x) is the same coefficient-one incident response on its own exterior; equivalently U1 is defined directly by that physical problem.')
p=p.replace('The theorem says that a successful envelope-contained two-copy transplant does not provide the FIRST matching donor pair. It neither proves the donors unequal in general nor builds any target.', 'The theorem supplies a necessary donor-matching consequence of a successful nontrivial envelope-contained two-copy transplant. Independently constructing that target could be the first proof of a donor counterpair. The implication neither assumes known donor matching, proves the construction impossible, nor builds a target.')
for name,body in [('STATEMENT.md',s),('PROOF.md',p)]:
    path=dst/name
    if path.exists(): raise RuntimeError('refuse overwrite '+str(path))
    path.write_text(body,encoding='utf-8')
rows=[]
for folder in [src,dst]:
    for path in sorted(folder.glob('*.md')):
        b=path.read_bytes()
        rows.append({'path':str(path.relative_to(root)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
r={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'changes':['Preserve draft001/B005. Remove no-FIRST interpretation; donor equality remains a conclusion.','State incident-preserving rigid-image scope; involutivity is not used. Same proof needs volume equality; no unequal-volume generalization.'],'bindings':rows}
path=root/'runtime/DRAFT002_BINDING_AND_CORRECTION.json'
if path.exists(): raise RuntimeError('refuse overwrite')
path.write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(r,ensure_ascii=False))


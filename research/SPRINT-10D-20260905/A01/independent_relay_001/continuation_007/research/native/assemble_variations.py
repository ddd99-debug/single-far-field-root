from pathlib import Path
import hashlib, json, sys
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_007'
folder=lane/'physical_variations_v1'
folder.mkdir(exist_ok=True)
if (folder/'blueprint.md').exists(): raise RuntimeError('Refusing overwrite of complete candidate')
rotation_proof=lane/sys.argv[1]
rotation_statement=lane/sys.argv[2]
assert rotation_proof.resolve().is_relative_to(lane)
assert rotation_statement.resolve().is_relative_to(lane)
statement='# Original-class physical variation constraints\n\nThis complete scoped theorem comprises the following two statements. The original fixed-plane uniqueness or exact-pair problem remains unresolved. All derivative orders and jet multiplicities are integers; m and m_i are positive when counting a nonempty family.\n\n'+(lane/'stress_identity_v1/statement.md').read_text(encoding='utf-8')+'\n\n'+rotation_statement.read_text(encoding='utf-8')
(folder/'statement.md').write_text(statement,encoding='utf-8')
sources=[lane/'stress_identity_v1/blueprint.md',rotation_proof]
data=b'# Complete proofs for original-class physical variation constraints\n\nBoth carrying proofs are included in full below. Previous verification outcomes and the auxiliary incidence diagnostic are not premises. The final combined theorem is last. For the jet and contact clauses, fix L>0 with both obstacle closures strictly inside C=(-L,L)^3; write M_L(q)=#{n in N_+^3: pi^2|n|^2/(4L^2)<=q^2}, M=M_L(k), and J=floor(M/2). All jet orders are integers, and m,m_i are positive when counting a nonempty family.\n\n'
records=[]
for p in sources:
    block=p.read_bytes()
    data+=b'\n\n<!-- BEGIN COMPLETE SOURCE: '+p.relative_to(root).as_posix().encode()+b' -->\n\n'+block+b'\n\n<!-- END COMPLETE SOURCE -->\n\n'
    records.append({'path':p.relative_to(root).as_posix(),'bytes':len(block),'sha256':hashlib.sha256(block).hexdigest()})
data+=('\n# theorem thm:complete-original-class-variation-constraints\n\n## statement\n'+statement+'\n\n## proof\nThe complete stress, relative-intensity and affine-scaling derivation proves the first statement, including all arbitrary-contact and pocket cases. The complete incident-jet and rigid-rotation derivation proves the second statement, including its real and complex independence counts and exact coefficient-one geometric transformation. Their assumptions are exactly those displayed in the two statements. The second result does not require any sign or nonvanishing of Q. Thus it applies also to the nonnested, zero-relative-intensity possibility left open by the first result. No conclusion here assumes extra measurements for the original inverse problem; parameter variation is used to derive conditional behavior of a hypothetical physical pair. All asserted parts therefore follow from the fully included proofs.\n\n## Scope and first unresolved implication\nThese are complete original-class implications, not proof of original uniqueness. The first unresolved arrow is exclusion or exact realization of an isolated original physical same-data pair compatible with the displayed scale, rotation and boundary-moment constraints. Finite-order isolation does not itself exclude the original coincidence. No finite-mode auxiliary construction is a premise.\n\n## Reproducibility\nASSEMBLY_AUDIT.json records exact complete source embeddings. The saved native request includes this entire proof and exact statement; verify its hashes and the real unchanged structured report. No prior PASS, numerical residual, or model-only consensus is substituted for fresh native verification.\n').encode('utf-8')
(folder/'blueprint.md').write_bytes(data)
for r in records:
    r['byte_embedding_found']=(root/r['path']).read_bytes() in data
    assert r['byte_embedding_found']
audit={'sources':records,'proof_bytes':len(data),'proof_sha256':hashlib.sha256(data).hexdigest(),'auxiliary_countertest_is_premise':False}
(folder/'ASSEMBLY_AUDIT.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps(audit))

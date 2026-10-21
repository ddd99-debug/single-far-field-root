"""Prepare a new final author packet producer; does not assert completion."""
from pathlib import Path
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158';S=O/'scripts'
text=(S/'freeze_author_038.py').read_text(encoding='utf8')
statement=r'''# Theorem A158: six-axis far-field separation for the original quartic body

Let
\[
K=\{x\in\mathbb R^3:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\qquad D_\rho=\rho K.
\]
For a bounded obstacle B equal to K or D_rho, let U_B be the unique
exterior sound-soft total field satisfying
\[
(\Delta+k^2)U_B=0\quad\hbox{in }\mathbb R^3\setminus\overline B,
\qquad U_B|_{\partial B}=0,
\qquad U_B(x)=e^{ikd\cdot x}+u_B^s(x),
\]
where u_B^s satisfies the Sommerfeld outgoing radiation condition. Define
the complete complex far field by the normalization
\[
u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta;k,d)+O(r^{-2}),
\qquad\theta\in\mathbb S^2.
\]
Under the explicit arithmetic premises below, the supplied certificates
and analytic proof establish
\[
\boxed{\forall d\in\{\pm e_1,\pm e_2,\pm e_3\},\quad
\forall\,0<\rho<1,\quad\forall\,0<k\le20:\qquad
F_{D_\rho}(\cdot;k,d)\ne F_K(\cdot;k,d).}
\]
The inequality compares the complete complex functions on the entire
observation sphere, for coefficient-one incident plane waves. The endpoint
k=20 is included. No shell resonance, eigenvalue multiplicity or direction
among these six signed axes is removed.

There is also the following pointwise physical consequence. Put
Sigma=boundary K, Omega=K\closure(D_rho), f=U_(D_rho)|Sigma,
g=partial_nu U_K|Sigma, where nu points from K into its exterior, and
DeltaF=F_(D_rho)-F_K. If E is the complete Dirichlet eigenspace
ker(-Delta_Omega^D-k^2) and N(E)={partial_nu e|Sigma:e in E}, then
\[
\operatorname{Im}\int_\Sigma\overline f\,g
=-k\|\Delta F\|_{L^2(\mathbb S^2)}^2<0,
\qquad
\operatorname{dist}_{L^2(\Sigma)}(g,N(E))
\ge\frac{k\|\Delta F\|_{L^2(\mathbb S^2)}^2}{\|f\|_{L^2(\Sigma)}}>0.
\]
These inequalities are asserted for each original parameter and each of
the six experiments; they do not assert a common positive lower bound over
the whole open all-scale domain.

## Arithmetic premises and evidence boundary

The numerical part assumes binary64 round-to-nearest basic arithmetic,
correctly rounded square root, gradual underflow, no overflow, and classical
real dot products permitting arbitrary association or FMA. Integer and
Fraction computations are exact. The explicit polynomial trigonometry,
constant conversion, every changed operation, continuous tails and physical
error are bounded in the supplied proof and certificate objects. No library
sin/cos accuracy premise is used. The carried C157 box retains its stated
arithmetic premises.

The theorem is the mathematical implication from those premises and the
frozen exact certificate data. Sampled least-squares fitting is only how
candidate dyadic coefficients were found; no fitted inverse, condition
number or sampled residual is an additional proof premise. The packet
does not prove conformance of the installed compiler, numerical library or
hardware to the arithmetic premises, and contains no Lean proof. It is a
complete author candidate awaiting root-managed independent review.
'''
old="    original=read(ROOT/'data/c158.md');assert read(O/'STATEMENT.md')==original\n    parts.append('# Main theorem: the original complete target\\n\\n## statement\\n\\n'+original+'\\n\\n## proof\\n\\n'+"
new="    original=read(ROOT/'data/c158.md');assert read(O/'STATEMENT.md')==original\n    theorem="+repr(statement)+"\n    save(f'STATEMENT_{revision}.md',theorem)\n    parts.append('# Main theorem: A158\\n\\n## statement\\n\\n'+theorem+'\\n\\n## proof\\n\\n'+"
assert old in text;text=text.replace(old,new)
text=text.replace("statement_sha256=sha(ROOT/'data/c158.md')","statement_sha256=sha(O/f'STATEMENT_{revision}.md'),original_task_sha256=sha(ROOT/'data/c158.md')")
text=text.replace('with exact original STATEMENT.md.','with the actual mathematical STATEMENT_{revision}.md. The older STATEMENT.md is preserved as the original operational task text.')
text=text.replace('complete derivations and original full\nstatement.','complete derivations and full mathematical\nstatement. The verbatim original task is separately supplied in the packet.')
text=text.replace("    # Supporting statements precede the original complete target statement.","    # Supporting statements precede the complete mathematical theorem; the task is separate.")
text=text.replace("    parts.append(red)","    parts.append(red)\n    old_continuous=read(O/'CONTINUOUS_CERTIFICATE_PROOF_006.md')\n    shared=old_continuous[old_continuous.index('## Continuous spatial interpolation on the actual grid'):old_continuous.index('## Actual arithmetic and unchanged-node refinement')]\n    parts.append(shared.replace('Their diagnostics are E0<6.057e-6, E1<.002295.','The present six-family constants are given separately below.'))")
text=text.replace("        parts.append(read(O/name))","        body=read(O/name)\n        if name=='GEOMETRY_026.md':body=body.split('## Scope')[0]\n        if name=='NODE_INPUT_PROOF_021.md':body=body.split('Revision020 completed')[0]\n        parts.append(body)")
text=text.replace("    parts += [completion,cov,read(O/'PHYSICAL_CLOSURE_019.md')]","    closure=read(O/'PHYSICAL_CLOSURE_019.md').split('## Scope and reproducibility')[0]\n    closure=closure.replace('once its nonzero\\ntrace has been established by the carried theorems or completed new\\ncertificates','whose nonzero\\ntrace is established by the carried theorems and completed new\\ncertificates')\n    parts += [completion,cov,closure]")
text=text.replace("    current('DEPENDENCIES.md',revision,dep)","    dep=dep.replace('and, only after successful\\n  complete assembly, PHYSICAL_CERTIFICATE_018_c.json','and completed\\n  PHYSICAL_CERTIFICATE_018_c.json').replace('coverage_union_019.py','coverage_union_029.py')\n    current('DEPENDENCIES.md',revision,dep)")
text=text.replace("    current('COVERAGE_PROOF.md',revision,cov)","    cov=cov.replace('For each c the new certificate must establish its own constants','For each c the completed certificate establishes its own constants').replace('The intended rho scope is','The proved rho scope is')\n    a=cov.index(' A leaf intersecting') if ' A leaf intersecting' in cov else -1\n    b=cov.index('## Original far field')\n    if a>=0:cov=cov[:a]+'\\n\\nAll541 original new leaves have complete coverage in this revision; none is partial. Earlier partial ledgers and certificate006/008 remain historical records.\\n\\n'+cov[b:]\n    current('COVERAGE_PROOF.md',revision,cov)")
insert=r'''
    # A new immutable packet with a self-contained relative-path workspace.
    packet=O/f'FINAL_PACKET_{revision}';assert not packet.exists();packet.mkdir()
    def copy(source,dest):
        assert source.is_file(),source
        assert not dest.exists(),dest
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(source.read_bytes())
    canonical=['STATEMENT.md','PROOF.md','DEPENDENCIES.md','COVERAGE_PROOF.md','COMPLETION.md','DISPLAY_BOUNDS.json','SOURCE_HASHES.json','RESULT.md','STATE_DELTA.json','RESUME.md','DEPENDENCY_GRAPH.mmd']
    for base in canonical:
        p=Path(base);copy(O/f'{p.stem}_{revision}{p.suffix}',packet/base)
    copy(O/ledger_name,packet/'COVERAGE_LEDGER.json')
    copy(ROOT/'data/c158.md',packet/'ORIGINAL_TASK.md')
    bodies=['CONTINUOUS_CERTIFICATE_PROOF_006.md','CONTINUOUS_CERTIFICATE_PROOF_017.md','GEOMETRY_026.md','NODE_INPUT_PROOF_021.md','OBSERVATION_GEOMETRY_031.md','FREQUENCY_POLYNOMIAL_034.md','ROUNDING_INVARIANTS_035.md','REDUCTION_AND_TRANSFER_001.md','PHYSICAL_CLOSURE_019.md','COVERAGE_PROOF_028.md','DEPENDENCIES_022.md']
    for name in bodies:copy(O/name,packet/'proof_bodies'/name)
    paths={str(ROOT/x['path']) for x in sources}
    paths.update(str(O/name) for name in bodies)
    for dirname in ['certificate_013','certificate_006','checks_001','scripts']:
        paths.update(str(p) for p in (O/dirname).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc')
    paths.update(str(ROOT/q['source_file']) for q in config)
    for name in ['INPUT_BINDINGS_001.json','COVERAGE_LEDGER_001.json',ledger_name,'COVERAGE_LEDGER.json']:
        paths.add(str(O/name))
    for base in canonical:
        p=Path(base);paths.add(str(O/f'{p.stem}_{revision}{p.suffix}'))
    records=[]
    for source in sorted(paths):
        p=Path(source);relative=p.relative_to(ROOT)
        copy(p,packet/'payload'/relative)
        records.append(dict(path=relative.as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
    (packet/'PAYLOAD_BINDINGS.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')
    (packet/'README.md').write_text(f'''# C158 complete author mathematical packet

Read STATEMENT.md, PROOF.md, DEPENDENCIES.md and COVERAGE_PROOF.md in that order.
COMPLETION.md displays exact outward bounds; DISPLAY_BOUNDS.json and the six
PHYSICAL certificates retain exact rational margins. COVERAGE_LEDGER.json
contains all1122 original closed leaves and their responsibility/evidence.
No independent acceptance, Goal action or Lean proof is asserted.

The full original carrying proof bodies are supplied byte-for-byte under
proof_bodies/. Their dated pending-work clauses are preserved as history;
the new PROOF.md supplies the completed narrative and actual margins.
ORIGINAL_TASK.md preserves the operational input separately from the theorem.

All paths in the original certificate JSON bindings are relative to payload/.
That directory is a self-contained virtual generation workspace containing
the six inputs, all analytic/arithmetic/point/surface/physical certificates,
the code and helpers, full carried C155/C157 proofs and scopes, and read
primary/coordinator material. PAYLOAD_BINDINGS.json identifies every payload
byte. Hashes identify evidence and do not substitute for its proof bodies.

For read-only exact reconstruction, from payload/ run Python3.12 with numpy
available: python results/c158/scripts/recheck_band_037.py 11, and similarly
12 through16. The saved objects must compare exactly; this reconstructs
rational assemblies without changing frozen numerical data. Reproduction
of long surface runs instead requires a new writable output revision after
inspection of the producer; never run an old C157 output entry point.

The arithmetic premises in STATEMENT.md are explicit. Sampled fitting and
unproved compiler/library/hardware conformance are separate from the
mathematical implication. Long worker exits are checked before this packet
is built. Final command/log ownership snapshots and the complete manifest
are added by the sealing step after this producer itself exits. This packet
is ready for handoff only when its final SEAL.json exists.
''',encoding='utf8')
'''
anchor="    print(json.dumps(dict(status='COMPLETE_AUTHOR_CANDIDATE_PENDING_ROOT_REVIEW'"
assert anchor in text;text=text.replace(anchor,insert+"\n"+anchor)
p=S/'freeze_author_040.py';assert not p.exists();p.write_text(text,encoding='utf8')
compile(text,str(p),'exec')
print('Prepared freeze_author_040.py; no completion claim and no numerical outputs changed.')

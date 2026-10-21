"""Freeze a complete author candidate only after all six certificates and workers finish."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime,timezone
import json,hashlib,runpy,sys
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158';C=O/'certificate_013'
def read(p):return p.read_text(encoding='utf8')
def load(p):return json.loads(read(p))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rat(x):return [x.numerator,x.denominator]
def save(name,value):
    p=O/name;assert not p.exists(),name
    p.write_text(value if isinstance(value,str) else json.dumps(value,indent=2)+'\n',encoding='utf8')
def current(base,revision,value):
    suffix=Path(base).suffix;stem=Path(base).stem;name=f'{stem}_{revision}{suffix}'
    save(name,value);(O/base).write_bytes((O/name).read_bytes())
def dec(x):
    v=x*10**10;assert v.denominator==1
    sign='-' if v<0 else '';n=abs(v.numerator)
    return f'{sign}{n//10**10}.{n%10**10:010d}'

def main(revision):
    assert revision.isdigit();assert not (O/f'PROOF_{revision}.md').exists()
    ledger=load(O/'COVERAGE_LEDGER.json')
    assert ledger['author_all_leaf_certificates_complete']
    assert ledger['counts']==dict(C155_RATIO=44,C155_ENERGY=531,C157_ORIGINAL_BOX=6,C158_AUTHOR_CERTIFICATE_UNION=541)
    assert len(ledger['certificates'])==6 and all(c['id'].startswith('C158_BAND_') for c in ledger['certificates'])
    assert not ledger['all_new_claims_independently_accepted']
    assert ledger['union_checker_sha256']==sha(O/'scripts/coverage_union_029.py')
    history=load(O/'OWNED_COMPUTATIONS.json')['history']
    for label in ['surfaces_lane_a_016','surfaces_lane_b_016']:
        done=[r for r in history if r['event']=='finished' and r.get('label')==label]
        assert len(done)==1 and done[0]['exit_code']==0,label
    # Reconstruct every numerical object, without changing any existing output.
    ns=runpy.run_path(str(O/'scripts/recheck_band_037.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='c158_read_only_recheck')
    for key in range(11,17):ns['main'](key)
    certs=[load(C/f'PHYSICAL_CERTIFICATE_018_{key}.json') for key in range(11,17)]
    for cert in certs:
        assert F(*cert['strict_margin'])>0 and not cert['independently_accepted']
        for name,digest in cert['binding'].items():assert sha(ROOT/name)==digest,name
    graph=load(C/'GRAPH_CONSISTENCY_048.json')
    assert len(graph['graphs'])==42
    for record in graph['graphs']:assert sha(ROOT/record['path'])==record['sha256']
    direct=load(C/'DIRECT_COVER_059.json')
    for name,digest in direct['binding'].items():assert sha(ROOT/name)==digest
    runtime=load(C/'RUNTIME_OBSERVATION_051.json')
    assert runtime['status']=='OBSERVED_RUNTIME_METADATA_NOT_CONFORMANCE_ATTESTATION'
    # Check every carried immutable binding and every restored additional file.
    sources=[]
    for item in load(O/'INPUT_BINDINGS_001.json')['bindings']:
        p=ROOT/item['path'];assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256']
        sources.append(dict(path=item['path'],bytes=p.stat().st_size,sha256=sha(p),kind='restored immutable source'))
    extra=load(ROOT/'data/c158.refs/ADDITIONAL_DEPENDENCIES_003.json')
    for item in extra['files']:
        p=ROOT/'data/c158.refs/dependencies/C157/fetched'/item['logical_path']
        assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256']
        sources.append(dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p),kind='additional immutable source'))
    selected=[ROOT/'data/c158.md',ROOT/'data/c158.refs/ADDITIONAL_DEPENDENCIES_003.json',ROOT/'data/c158.refs/external/scom.txt']
    selected += [p for p in (ROOT/'data/c158.refs/task').rglob('*') if p.is_file()]
    selected += [ROOT/f'data/c158.refs/coordinator/{n}' for n in ['PHYSICAL_CLOSURE_006.md','COVERAGE_LOGIC_AUDIT_005.json','SPATIAL_INTERPOLATION_007.md','NODE_ERROR_SHARPENING_008.md','FREQUENCY_UNION_012.md','RECTANGLE_COVER_SIMPLIFICATION_030.md']]
    for p in selected:sources.append(dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p),kind='task or read author/primary source'))
    config=load(C/'CONFIG.json')
    for q in config:
        assert sha(ROOT/q['source_file'])==q['input_sha256']==sha(C/q['input_file'])
    save(f'SOURCE_HASHES_{revision}.json',dict(scope='exact identities, not mathematical proof by hashes',sources=sources))
    # Display only exact rational outward bounds, with a positive displayed gap.
    rows=[];safe=[]
    for d in certs:
        G=F(*d['G_upper']);T=F(*d['T_upper']);b=F(*d['point_real_lower'])
        def up(x):return F(-((-x.numerator*10**9)//x.denominator),10**9)
        Gp=up(G);Tp=up(T);bp=F(b.numerator*10**9//b.denominator,10**9)
        Ep=29*Gp+F(8,5)*Tp;ep=bp-Ep;assert ep>0 and ep<=F(*d['strict_margin'])
        k=d['family'];safe.append(dict(family=k,G_upper=rat(Gp),T_upper=rat(Tp),point_lower=rat(bp),physical_error_upper=rat(Ep),strict_margin_lower=rat(ep)))
        rows.append(f'| {k} | [{2*k-1}/2,{2*k+1}/2] | {dec(Gp)} | {dec(Tp)} | {dec(bp)} | {dec(Ep)} | {dec(ep)} |')
    save(f'DISPLAY_BOUNDS_{revision}.json',safe)
    table='| Centre | Closed kappa band | G upper | T upper | Finite real lower | Full error upper | Strict physical margin lower |\n|---|---|---|---|---|---|---|\n'+'\n'.join(rows)+'\n'
    ledger_name=f'COVERAGE_LEDGER_{ledger["revision"]}.json';ledger_hash=sha(O/ledger_name)
    completion=f'''# Executed physical certificates and whole-leaf closure

All six source families have completed their256 surface patches (409600
nodes per family) and256 point rectangles (65536 nodes per family). The
exact assembler reconstructed every patch index, source inclusion, symmetry,
analytic budget, arithmetic binding and point coefficient. Its six strict
physical margins are positive. The table below uses exact terminating
rationals: G,T and the full error are rounded outward upward, the finite
real lower bound downward, and the last column is their exact difference.
The larger exact rational bounds remain authoritative in each
certificate_013/PHYSICAL_CERTIFICATE_018_c.json.

'''+table+f'''
Every band covers rho in[3/4,5/6] continuously. Their complete closed union
covers the original unpaid kappa envelope[54549/5000,247/15], and every
actual use respects kappa<=50/3 and original k<=20. The completed ledger
{ledger_name}, SHA256 {ledger_hash}, retains all1122 original leaves:
44 carried ratio,531 carried energy,6 original C157 and541 new whole-leaf
band unions. There are no unpaid leaves or positive gaps. Each new leaf
records its exact intersections, source/certificate hashes and actual
positive physical margin. The analytic labels carry explicitly distinguished
positive exclusion gaps, not invented finite-source residuals.

The earlier006/008 partial certificate and every failed candidate, path
failure and intermediate ledger are retained as research history. They are
not needed to enlarge any of these six closed bands. This is a complete
AUTHOR candidate under the stated computation premises, not independent
acceptance. The remaining acceptance arrow is root-managed native review.
'''
    save(f'COMPLETION_{revision}.md',completion)
    dep=read(O/'DEPENDENCIES_022.md')
    marker='First open arrow in this revision:'
    if marker in dep:dep=dep.split(marker)[0]
    dep+=f'\nAll six current physical certificates and the full ledger are complete as recorded in COMPLETION_{revision}.md. The exact source identities are in SOURCE_HASHES_{revision}.json. Current additional carrying bodies are GEOMETRY_026.md, OBSERVATION_GEOMETRY_031.md, FREQUENCY_POLYNOMIAL_034.md, ROUNDING_INVARIANTS_035.md and PRIMITIVE_CHECKS_036.json. The first remaining arrow is the root-managed independent native review.\n'
    dep=dep.replace('and, only after successful\n  complete assembly, PHYSICAL_CERTIFICATE_018_c.json','and completed\n  PHYSICAL_CERTIFICATE_018_c.json').replace('coverage_union_019.py','coverage_union_029.py')
    dep+='\nThe actual per-family budget table is supplied in BUDGETS_052.md; all displayed bounds round outward from exact rationals. GRAPH_CONSISTENCY_048.json records the42 current graph identities with their declared parameter substitutions. RUNTIME_OBSERVATION_051.json records runtime metadata only, not arithmetic conformance.\n'
    dep+='\nDIRECT_RECTANGLE_COVER_059.md supplies a second whole-target coverage proof using C155 and the six new positive bands. The original1122-leaf provenance proof and all six original C157 responsibilities remain unchanged. The alternative implication does not require the C157 physical-box theorem; the supplied C157 methods/proof bodies and their exact scopes are still documented. The coordinator RECTANGLE_COVER_SIMPLIFICATION_030.md was read and checked as author research.\n'
    current('DEPENDENCIES.md',revision,dep)
    cov=read(O/'COVERAGE_PROOF_028.md')
    start=cov.index('## Carried exclusions');end=cov.index('## Reproduction and first outstanding implication')
    cov='# Complete exact coverage proof\n\nThe premises below have been discharged by the six completed actual physical certificates. No independent acceptance is asserted.\n\n'+cov[start:end]
    cov+=f'\n## Executed closure\n\nThe exact checker coverage_union029 produced {ledger_name} with all541 original new responsibilities fully covered and zero unpaid leaves. Its SHA256 is {ledger_hash}. Complete physical values and strict margins are listed in COMPLETION_{revision}.md. The root-managed independent review is the first remaining acceptance arrow.\n'
    cov=cov.replace('For each c the new certificate must establish its own constants','For each c the completed certificate establishes its own constants').replace('The intended rho scope is','The proved rho scope is')
    a=cov.index(' A leaf intersecting') if ' A leaf intersecting' in cov else -1
    b=cov.index('## Original far field')
    if a>=0:cov=cov[:a]+'\n\nAll541 original new leaves have complete coverage in this revision; none is partial. Earlier partial ledgers and certificate006/008 remain historical records.\n\n'+cov[b:]
    direct_proof=read(O/'DIRECT_RECTANGLE_COVER_059.md')
    cov+='\n\nThe following supplemental implication has all six numerical premises discharged by the completed physical certificates listed above. It preserves the original ledger and supplies a direct global cross-check.\n\n'+direct_proof
    current('COVERAGE_PROOF.md',revision,cov)
    # Supporting statements precede the complete mathematical theorem; the task is separate.
    parts=['# C158 complete author proof candidate\n\nCHECKPOINT: author mathematical/numerical package complete; independent native review pending. The original K, unit waves, all0<rho<1, all0<k<=20 and exactly six signed axes are retained. Numerical implementation premises are explicit; no Goal/publication or independent-acceptance action is taken. The proof first fixes the carried dependency boundary, then proves quartic geometry, exact fields and tails, actual node/operation errors, continuous observation and surface norms, the full-Green transfer, executed margins, physical closure and exact coverage. The mathematical main theorem and its proof are last. The verbatim operational task is supplied separately.\n',dep]
    red=read(O/'REDUCTION_AND_TRANSFER_001.md').split('The first unproved arrow for A158 is:')[0]
    old_continuous=read(O/'CONTINUOUS_CERTIFICATE_PROOF_006.md')
    shared=old_continuous[old_continuous.index('## Continuous spatial interpolation on the actual grid'):old_continuous.index('## Actual arithmetic and unchanged-node refinement')]
    for name in ['GEOMETRY_026.md','FREQUENCY_POLYNOMIAL_034.md','NODE_INPUT_PROOF_021.md','ROUNDING_INVARIANTS_035.md','OBSERVATION_GEOMETRY_031.md']:
        body=read(O/name)
        if name=='GEOMETRY_026.md':body=body.split('## Scope')[0]
        if name=='NODE_INPUT_PROOF_021.md':body=body.split('Revision020 completed')[0]
        parts.append(body)
    parts.append(shared.replace('Their diagnostics are E0<6.057e-6, E1<.002295.','The present six-family constants are given separately below.'))
    continuous=read(O/'CONTINUOUS_CERTIFICATE_PROOF_017.md')
    parts.append(continuous[continuous.index('## Statement, exact fields, and source classes'):continuous.index('## Physical implication, scope, and first open arrow')])
    closure=read(O/'PHYSICAL_CLOSURE_019.md').split('## Scope and reproducibility')[0]
    closure=closure.replace('once its nonzero\ntrace has been established by the carried theorems or completed new\ncertificates','whose nonzero\ntrace is established by the carried theorems and completed new\ncertificates')
    budgets=read(O/'BUDGETS_052.md').replace('The first five-family source class has','Centres11,12,13,14,16 use')
    closure+='\nThe far fields are smooth functions of the observation direction: the full Green far-field representation integrates smooth factors exp(-i*k*theta.y) and their normal derivatives against smooth boundary traces on the compact surface. Differentiation under those finite integrals is valid. Thus inequality of the complete far-field functions implies a strictly positive L2 norm of their difference, as used in the pairing and distance formulas.\n'
    parts += [budgets,red,completion,closure,cov,read(O/'REPRODUCTION_055.md')]
    original=read(ROOT/'data/c158.md');assert read(O/'STATEMENT.md')==original
    theorem='# Theorem A158: six-axis far-field separation for the original quartic body\n\nLet\n\\[\nK=\\{x\\in\\mathbb R^3:\\sum_{j=1}^3(x_j^4+x_j^2)<1\\},\\qquad D_\\rho=\\rho K.\n\\]\nFor a bounded obstacle B equal to K or D_rho, let U_B be the unique\nexterior sound-soft total field satisfying\n\\[\n(\\Delta+k^2)U_B=0\\quad\\hbox{in }\\mathbb R^3\\setminus\\overline B,\n\\qquad U_B|_{\\partial B}=0,\n\\qquad U_B(x)=e^{ikd\\cdot x}+u_B^s(x),\n\\]\nwhere u_B^s satisfies the Sommerfeld outgoing radiation condition. Define\nthe complete complex far field by the normalization\n\\[\nu_B^s(r\\theta)=r^{-1}e^{ikr}F_B(\\theta;k,d)+O(r^{-2}),\n\\qquad\\theta\\in\\mathbb S^2.\n\\]\nUnder the explicit arithmetic premises below, the supplied certificates\nand analytic proof establish\n\\[\n\\boxed{\\forall d\\in\\{\\pm e_1,\\pm e_2,\\pm e_3\\},\\quad\n\\forall\\,0<\\rho<1,\\quad\\forall\\,0<k\\le20:\\qquad\nF_{D_\\rho}(\\cdot;k,d)\\ne F_K(\\cdot;k,d).}\n\\]\nThe inequality compares the complete complex functions on the entire\nobservation sphere, for coefficient-one incident plane waves. The endpoint\nk=20 is included. No shell resonance, eigenvalue multiplicity or direction\namong these six signed axes is removed.\n\nThere is also the following pointwise physical consequence. Put\nSigma=boundary K, Omega=K\\closure(D_rho), f=U_(D_rho)|Sigma,\ng=partial_nu U_K|Sigma, where nu points from K into its exterior, and\nDeltaF=F_(D_rho)-F_K. If E is the complete Dirichlet eigenspace\nker(-Delta_Omega^D-k^2) and N(E)={partial_nu e|Sigma:e in E}, then\n\\[\n\\operatorname{Im}\\int_\\Sigma\\overline f\\,g\n=-k\\|\\Delta F\\|_{L^2(\\mathbb S^2)}^2<0,\n\\qquad\n\\operatorname{dist}_{L^2(\\Sigma)}(g,N(E))\n\\ge\\frac{k\\|\\Delta F\\|_{L^2(\\mathbb S^2)}^2}{\\|f\\|_{L^2(\\Sigma)}}>0.\n\\]\nThese inequalities are asserted for each original parameter and each of\nthe six experiments; they do not assert a common positive lower bound over\nthe whole open all-scale domain.\n\n## Arithmetic premises and evidence boundary\n\nThe numerical part assumes binary64 round-to-nearest basic arithmetic,\ncorrectly rounded square root, gradual underflow, no overflow, and classical\nreal dot products permitting arbitrary association or FMA. Integer and\nFraction computations are exact. The explicit polynomial trigonometry,\nconstant conversion, every changed operation, continuous tails and physical\nerror are bounded in the supplied proof and certificate objects. No library\nsin/cos accuracy premise is used. The carried C157 box retains its stated\narithmetic premises.\n\nThe theorem is the mathematical implication from those premises and the\nfrozen exact certificate data. Sampled least-squares fitting is only how\ncandidate dyadic coefficients were found; no fitted inverse, condition\nnumber or sampled residual is an additional proof premise. The packet\ndoes not prove conformance of the installed compiler, numerical library or\nhardware to the arithmetic premises, and contains no Lean proof. It is a\ncomplete author candidate awaiting root-managed independent review.\n'
    save(f'STATEMENT_{revision}.md',theorem)
    parts.append('# Main theorem: A158\n\n## statement\n\n'+theorem+'\n\n## proof\n\n'+
        'For d=e1, the accepted C155 ratio and low-frequency theorems and its strict necessary collision-energy inequality exclude every parameter outside the stated closed rectangle. Inside it, the exact Cartesian ledger covers every point, including all seams, corners and k=20. The575 analytic carried leaves and6 original C157 leaves have their stated proper exclusions. Each of the other541 leaves has a complete closed-band union; at every parameter in that leaf one of its certified families gives a strictly positive true outer-wall real trace after the complete29G+8T/5 physical error is subtracted. Scaling identifies this trace with the original U_(rho K). As a separate global coverage check, the C155 energy inequality excludes rho>=33/40, and the remaining rectangle maps into[87/8,33/2], contained in the same six closed bands at all its rho values. Thus the new bands together with C155 also give the full e1 implication directly, without requiring the C157 physical-box premise. The original ledger and old theorem scopes remain intact. The full Rellich/uniqueness argument therefore excludes equality of the complete complex far fields everywhere in the original domain for e1. Signed coordinate covariance gives the other five axes with the same coefficient-one incident waves. The full shell Green identities give the negative actual pairing and positive distance for the complete normal-trace image, without excluding any resonance or multiplicity. Thus the entire mathematical A158 target follows under the explicit numerical implementation premises. Independent native acceptance and operational publication/Goal conditions remain root-managed; they are not asserted by this author.\n')
    proof='\n\n'.join(parts);current('PROOF.md',revision,proof);current('blueprint.md',revision,proof)
    minimum=min(F(*x['strict_margin_lower']) for x in safe)
    result=f'''# C158 complete author candidate

CHECKPOINT

The complete original A158 mathematical candidate is assembled. All541 new
responsibilities are paid; all1122 original closed leaves are retained.
Six continuous surface/observation certificates have strictly positive
full physical margins, with a common new-band lower bound {minimum}.
This is not a uniform margin for the entire open all-scale parameter domain.

First open arrow: frozen complete author package -> root-managed independent
native review. No independent acceptance or Goal completion is asserted.

PROOF.md/blueprint.md contain the complete derivations and full mathematical
statement. The verbatim original task is separately supplied in the packet. DEPENDENCIES.md, COVERAGE_PROOF.md, COVERAGE_LEDGER.json and the
exact certificate/source hashes provide the dependency boundary. The
numerical premises remain explicit; no compiler/hardware or Lean proof is
claimed. All long numerical lanes have exited successfully. Ownership
history and the final post-exit snapshot accompany the handoff.
'''
    current('RESULT.md',revision,result)
    at=datetime.now(timezone.utc).isoformat()
    state=dict(verdict='CHECKPOINT',candidate_status='COMPLETE_AUTHOR_A158_CANDIDATE',activation='C158_20261021T081909Z',at=at,
        RH_MODE='RETHLAS_ONLY',HISTORY_VISIBILITY='V2_FULL_HISTORY',counts=ledger['counts'],unpaid_leaves=0,
        six_band_physical_certificates=6,physical_certificates_including_prior_partial=7,all_long_surface_workers_exited=True,
        new_band_common_margin_lower=rat(minimum),first_open_arrow='Frozen complete author package -> root-managed independent native review',
        independent_acceptance=False,Goal_mutations=0,control_mutations=0,model_children=0,verifier_calls=0,
        proof_sha256=sha(O/'PROOF.md'),coverage_ledger_sha256=ledger_hash,statement_sha256=sha(O/f'STATEMENT_{revision}.md'),original_task_sha256=sha(ROOT/'data/c158.md'))
    current('STATE_DELTA.json',revision,state)
    resume=f'''# C158 same-author final mathematical handoff

The entire author candidate is frozen in PROOF_{revision}.md and current
PROOF.md/blueprint.md, with the actual mathematical STATEMENT_{revision}.md. The older STATEMENT.md is preserved as the original operational task text. All six physical
bands completed and passed exact read-only reconstruction. All541 new leaves
are fully paid in {ledger_name}; zero original leaves are missing/unpaid.
Both surface lanes exited0. No further source fit or surface run is needed
unless independent review finds a concrete mathematical issue.

The sole remaining first arrow is root-managed independent native review.
Do not create a model role, invoke a verifier or mutate Goal from this author.
The root owns final publication and status. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. No new activation or C159 is started.

The prior006/008 certificate, failures, all revisions and raw logs remain.
The complete numerical premises are explicit. Current strong new-band
margin lower bound: {minimum}, applying only to the six certified rectangles,
not uniformly over the entire open all-scale target.

Use scripts/recheck_band_037.py for read-only exact reconstruction of a saved
band through the owned wrapper with a new log label in the research workspace; use the standard-library read-only command described in the packet REPRODUCTION.md for its immutable payload. It never reruns old C157
entry points or overwrites numerical objects. Full source identity/read scope
is in DEPENDENCIES.md and SOURCE_HASHES_{revision}.json. All inspection stays
inside this generation workspace. Final independent acceptance is NONE here.
'''
    current('RESUME.md',revision,resume)
    graph='''flowchart TD
 C155[C155 full proof: ratio, low frequency, energy] --> COVER[1122 exact closed leaves]
 C157[C157 original closed box only] --> COVER
 INPUT[Six exact dyadic source families] --> H1[Six complete continuous H1 certificates]
 GEO[Exact quartic geometry, tails and node bounds] --> H1
 IEEE[New orbit-summed arithmetic audits] --> H1
 POINT[Six full-rho continuous observations] --> PHYS[Six strictly positive full-Green physical margins]
 H1 --> PHYS
 PHYS --> UNION[All541 original new leaves: exact band unions]
 UNION --> COVER
 COVER --> MAIN[Complete original e1 A158 candidate]
 MAIN --> AXES[Six signed axes and full resonance pairing]
 AXES --> REVIEW[Root-managed independent review pending]
'''
    current('DEPENDENCY_GRAPH.mmd',revision,graph)
    save(f'AUTHOR_FREEZE_{revision}.json',state)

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
    copy(O/'REPRODUCTION_055.md',packet/'REPRODUCTION.md')
    bodies=['CONTINUOUS_CERTIFICATE_PROOF_006.md','CONTINUOUS_CERTIFICATE_PROOF_017.md','GEOMETRY_026.md','NODE_INPUT_PROOF_021.md','OBSERVATION_GEOMETRY_031.md','FREQUENCY_POLYNOMIAL_034.md','ROUNDING_INVARIANTS_035.md','REDUCTION_AND_TRANSFER_001.md','PHYSICAL_CLOSURE_019.md','COVERAGE_PROOF_028.md','DEPENDENCIES_022.md','BUDGETS_052.md','REPRODUCTION_055.md','DIRECT_RECTANGLE_COVER_059.md']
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

For read-only exact reconstruction on Windows, from payload/ run Python3.12:
python results/c158/scripts/recheck_band_037.py 11, and similarly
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

    print(json.dumps(dict(status='COMPLETE_AUTHOR_CANDIDATE_PENDING_ROOT_REVIEW',revision=revision,counts=ledger['counts'],minimum_new_band_margin=str(minimum))),flush=True)

if __name__=='__main__':main(sys.argv[1])

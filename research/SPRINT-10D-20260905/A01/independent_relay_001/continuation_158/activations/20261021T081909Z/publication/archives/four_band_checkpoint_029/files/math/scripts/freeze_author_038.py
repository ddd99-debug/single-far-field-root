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
    selected += [ROOT/f'data/c158.refs/coordinator/{n}' for n in ['PHYSICAL_CLOSURE_006.md','COVERAGE_LOGIC_AUDIT_005.json','SPATIAL_INTERPOLATION_007.md','NODE_ERROR_SHARPENING_008.md','FREQUENCY_UNION_012.md']]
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
    current('DEPENDENCIES.md',revision,dep)
    cov=read(O/'COVERAGE_PROOF_028.md')
    start=cov.index('## Carried exclusions');end=cov.index('## Reproduction and first outstanding implication')
    cov='# Complete exact coverage proof\n\nThe premises below have been discharged by the six completed actual physical certificates. No independent acceptance is asserted.\n\n'+cov[start:end]
    cov+=f'\n## Executed closure\n\nThe exact checker coverage_union029 produced {ledger_name} with all541 original new responsibilities fully covered and zero unpaid leaves. Its SHA256 is {ledger_hash}. Complete physical values and strict margins are listed in COMPLETION_{revision}.md. The root-managed independent review is the first remaining acceptance arrow.\n'
    current('COVERAGE_PROOF.md',revision,cov)
    # Supporting statements precede the original complete target statement.
    parts=['# C158 complete author proof candidate\n\nCHECKPOINT: author mathematical/numerical package complete; independent native review pending. The original K, unit waves, all0<rho<1, all0<k<=20 and exactly six signed axes are retained. Numerical implementation premises are explicit; no Goal/publication or independent-acceptance action is taken.\n',dep]
    red=read(O/'REDUCTION_AND_TRANSFER_001.md').split('The first unproved arrow for A158 is:')[0]
    parts.append(red)
    for name in ['GEOMETRY_026.md','FREQUENCY_POLYNOMIAL_034.md','NODE_INPUT_PROOF_021.md','ROUNDING_INVARIANTS_035.md','OBSERVATION_GEOMETRY_031.md']:
        parts.append(read(O/name))
    continuous=read(O/'CONTINUOUS_CERTIFICATE_PROOF_017.md')
    parts.append(continuous[continuous.index('## Statement, exact fields, and source classes'):continuous.index('## Physical implication, scope, and first open arrow')])
    parts += [completion,cov,read(O/'PHYSICAL_CLOSURE_019.md')]
    original=read(ROOT/'data/c158.md');assert read(O/'STATEMENT.md')==original
    parts.append('# Main theorem: the original complete target\n\n## statement\n\n'+original+'\n\n## proof\n\n'+
        'For d=e1, the accepted C155 ratio and low-frequency theorems and its strict necessary collision-energy inequality exclude every parameter outside the stated closed rectangle. Inside it, the exact Cartesian ledger covers every point, including all seams, corners and k=20. The575 analytic carried leaves and6 original C157 leaves have their stated proper exclusions. Each of the other541 leaves has a complete closed-band union; at every parameter in that leaf one of its certified families gives a strictly positive true outer-wall real trace after the complete29G+8T/5 physical error is subtracted. Scaling identifies this trace with the original U_(rho K). The full Rellich/uniqueness argument therefore excludes equality of the complete complex far fields everywhere in the original domain for e1. Signed coordinate covariance gives the other five axes with the same coefficient-one incident waves. The full shell Green identities give the negative actual pairing and positive distance for the complete normal-trace image, without excluding any resonance or multiplicity. Thus the entire mathematical A158 target follows under the explicit numerical implementation premises. Independent native acceptance and operational publication/Goal conditions remain root-managed; they are not asserted by this author.\n')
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

PROOF.md/blueprint.md contain the complete derivations and original full
statement. DEPENDENCIES.md, COVERAGE_PROOF.md, COVERAGE_LEDGER.json and the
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
        proof_sha256=sha(O/'PROOF.md'),coverage_ledger_sha256=ledger_hash,statement_sha256=sha(ROOT/'data/c158.md'))
    current('STATE_DELTA.json',revision,state)
    resume=f'''# C158 same-author final mathematical handoff

The entire author candidate is frozen in PROOF_{revision}.md and current
PROOF.md/blueprint.md, with exact original STATEMENT.md. All six physical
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
band through the owned wrapper with a new log label. It never reruns old C157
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
    print(json.dumps(dict(status='COMPLETE_AUTHOR_CANDIDATE_PENDING_ROOT_REVIEW',revision=revision,counts=ledger['counts'],minimum_new_band_margin=str(minimum))),flush=True)

if __name__=='__main__':main(sys.argv[1])

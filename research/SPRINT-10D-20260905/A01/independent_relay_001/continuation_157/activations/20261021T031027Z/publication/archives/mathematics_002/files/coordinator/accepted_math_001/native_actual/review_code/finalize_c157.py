"""Assemble the audit report using the local required persistence functions."""
from review_c157 import ROOT, RUN, OUT, PACKET, server, record
from fractions import Fraction as F
import json, math, hashlib, shutil

def read(n):return json.loads((PACKET/n).read_text())
def sqrtup(x):
    den=2**100;return F(math.isqrt(x.numerator*den*den//x.denominator)+1,den)

def main():
    # Independently pay the retained anchor subbox as well as the stronger
    # full-box implication. This does not rerun either whole surface.
    surf=read('SURFACE_ENCLOSURE_004.json');old=read('ANCHOR_SUBBOX_CERTIFICATE_003.json')
    maxima=[F(float.fromhex(x)) for x in surf['node_maxima_hex']]
    tau=F(1,20);h=F(1,64)
    E0=4*2*tau/(tau-h)*7000*(h/(2*(tau-h)))**16
    E1=300*E0
    m0=maxima[0]+F(1,5000000);mu=maxima[1]+F(1,25000);mv=maxima[2]+F(1,25000)
    G=F(61,10)*m0+F(17,5)*E0
    T=F(17,5)*(F(61,10)*sqrtup(mu*mu+mv*mv)+F(17,5)*sqrtup(F(2))*E1)
    dr=F(1,10**6);dk=F(1,10**5)
    dkap=F(129,8)*dr+F(153,200)*dk+dr*dk
    finite=F(9,10)-137*dkap-7500*dr
    error=F(35,2)*(G+470*dkap)+F(5,4)*(T+6100*dkap)
    margin=finite-error
    assert G==F(*old['centre_G_upper']) and T==F(*old['centre_T_upper'])
    assert margin==F(*old['strict_margin_rational'])>F(469,1000)
    subbox=dict(G=str(G),T=str(T),margin=str(margin),margin_diagnostic=float(margin),
                advertised_margin=[469,1000],source='independent exact assembly from complete anchor maxima and independently enclosed finite point')
    (OUT/'independent_subbox.json').write_text(json.dumps(subbox,indent=2),encoding='utf8')
    record('events','retained anchor subbox exact assembly',status='completed',**subbox)
    statements=server.memory_query(RUN,'statement_checks',limit=1000,reverse=False)['items']
    refs=server.memory_query(RUN,'reference_checks',limit=1000,reverse=False)['items']
    critical=[];gaps=[]
    for entry in statements+refs:
        r=entry['record'];critical+=r.get('critical_errors',[]);gaps+=r.get('gaps',[])
    assert len(statements)==30 and len(refs)==2 and not critical and not gaps
    summary=(
      'CERTIFIED_NUMERIC. The submitted proof establishes Re U_(rho K)(x0;k,e1)>701/1000 throughout the original closed rho-k box, under its explicitly stated IEEE binary64 round-to-nearest arithmetic/sqrt, gradual-underflow, no-overflow and real-dot-product premises. The coefficient-one incident wave, direction e1, exact quartic surface and single frozen observation are preserved; no frequency, resonance or multiplicity is excluded. '
      'Thirty sequential proof items comprising 124 deduction checks passed. The full-mode uniqueness/scaling arguments, physical trace equivalence, source separation, complex chart bounds, spatial interpolation, frequency tails, physical surface norms and both Green terms support the claimed continuous error estimate. The cited coercivity and multiplier results match the definitions and hypotheses in the [primary paper](https://people.bath.ac.uk/eas25/scom.pdf). Required arXiv-tool queries were attempted but blocked by the connector approval policy; fallback web search located primary copies, and the supplied primary PDF/text provided the exact statements. '
      'All 131 manifest entries matched. Exact audit reruns reproduced the stored allowances. Independent rational assembly verified all 192 frequency stripes, all 384 anchor stripes and all 32 point patches, giving G=0.00296646269766048..., T=0.03724764727402717... and a full-box lower margin of 0.7015273436984076.... The corrected point audit003 and certificate002 apply to the same saved DCT data. All 8192 point nodes were independently reevaluated with identical DCT coefficients; one complete 18432-node frequency surface stripe was reevaluated with batch differences below 7e-15. The other surface stripes were checked through complete logs, evaluator review and rigorous error bounds, not independently reevaluated. An independent exact-rational interval calculation confirmed the anchor point exceeds 9/10, and its subbox assembly exceeds 469/1000. '
      'The nonzero physical trace therefore proves inequality of the complete complex far fields for the same plane wave. No unresolved proof error or gap was found. This is a numerical-certificate audit, not a formal binary/hardware proof or root adjudication; the overall CB/homothetic-family problem remains open. Detailed checks and reproduction records accompany this report in results/'+RUN+'/.'
    )
    payload=dict(verification_report=dict(summary=summary,critical_errors=critical,gaps=gaps),verdict='correct',repair_hints='')
    validation=server.validate_verification_output(payload)
    assert validation['valid'],validation
    record('verification_reports','synthesis',payload=payload,validation=validation)
    written=server.write_verification_output(RUN,payload)
    assert json.loads((OUT/'verification.json').read_text())==payload
    result=f'''# C157 independent verification

Terminal verdict: **CERTIFIED_NUMERIC**

Verification JSON verdict: `correct`.

## Theorem and hypotheses

For the exact quartic K, every rho in [19/25,77/100] and k in [16,65/4],
the original coefficient-one plane wave in direction e1 satisfies
Re U_(rho K)(r_*e2;k,e1)>701/1000. The closed endpoints and all resonances
are included. The retained smaller box also satisfies its 469/1000 margin.

## Dependencies and proof

The attributed physical foundation gives existence, all-mode uniqueness,
scaling and trace/far-field equivalence. The primary Spence et al. source
matches the applied multiplier/coercivity definitions and assumptions.
Exact quartic charts, source separation, one-coordinate complex analysis,
Chebyshev interpolation, exponential tails and arithmetic allowances pay
continuous physical H1 boundary errors for the exact finite-source field.
The exterior multiplier estimate and both Green terms pay its entire
physical error. The whole-rectangle point certificate then gives the
strict response margin. See SEQUENTIAL_REVIEW.md (30 items,124 checks),
reference_review.json and DEPENDENCY_GRAPH.mmd.

## Exact computation evidence

The independent full rational assembly is in independent_assembly.json.
Its margin is approximately0.7015273436984076, strictly above0.701.
The displayed weaker G,T bounds alone give the exact lower bound0.7015175.
The separately reconstructed anchor subbox margin is approximately{float(margin)}.
All131 frozen manifest entries match, as do60 separately checked
certificate dependency hashes. Hash identity is not the mathematical argument.

Six exact audit/analytic/Lebesgue scripts were rerun in scratch and their
JSON fields match. Exact interval reconstruction of the anchor point and
the geometric constants is in independent_constants.json. Its anchor
interval is contained in the supplied anchor certificate.

All8192 point nodes were reevaluated; saved DCT coefficients match exactly.
The first full18432-node frequency stripe was reevaluated; its largest
batch difference is below7e-15. All192 frequency and384 anchor stripe
records and their coverage were checked. The other surface nodes were
not independently reevaluated. These sample/replay comparisons are
cross-checks; the rigorous bound uses the continuous and arithmetic proofs.
Owned process IDs and completion events are in replay_events.jsonl,
point_stripe_replay.jsonl and independent_constants.json.

## Arithmetic and scope limitations

Acceptance retains the submitted numerical premises: binary64 round-to-nearest
basic arithmetic and correctly rounded square root, gradual underflow,
no overflow, and classical real dot products with arbitrary association.
The proofs include additive underflow and allow fused operations in the
dot-product bounds. Runtime identity is not a formal binary or hardware proof.
No model helpers, formalization, root-state modification or unrelated
parameter search occurred. Superseded audits and failed partial runs were
reviewed as history, not accepted as active certificate dependencies.

Required arXiv retrieval was attempted and blocked by connector policy.
Fallback web search located primary copies; direct PDF retrieval timed out.
The supplied, manifest-bound primary PDF/text supplied the exact statements.
Memory/output connector approval was unavailable; the repository's local
memory_init, memory_append, validate_verification_output and
write_verification_output implementations performed persistence in this workspace.

## First unsupported implication

None within the stated local theorem under the declared arithmetic premises.
The broader CB/homothetic-family problem and root adjudication remain outside
this audit's conclusion.

## Reproduction

Run review_c157.py with the verification virtualenv to check the frozen
manifest. Run replay_c157.py with that virtualenv; it launches the designated
bundled numerical Python on scratch copies and records every owned child PID.
Run point_and_stripe_c157.py and independent_constants_c157.py using the
bundled numerical Python with OPENBLAS_NUM_THREADS=1 and
PYTHONDONTWRITEBYTECODE=1. They write only review-owned outputs.
No frozen inputs are rewritten. The complete original surface reproduction
requires the reviewed original drivers and their declared historical metadata
paths; this audit instead independently reconstructed their exact assembly.
The verification.json is schema-validated and written using the required local
write_verification_output function. CHECKSUMS.sha256 binds the static audit files.
'''
    (OUT/'RESULT.md').write_text(result,encoding='utf8')
    delta=dict(run_id=RUN,RH_MODE='AUDIT_RH',history_visibility='submitted proof, frozen packet, binding manifest and cited primary source',
               terminal_verdict='CERTIFIED_NUMERIC',verification_verdict='correct',critical_errors=0,gaps=0,
               frozen_target_unchanged=True,canonical_state_modified=False,root_adjudication='pending',global_CB_status='OPEN',
               claim_scope='Exact submitted full closed box and retained subbox under declared numerical premises',
               evidence=['verification.json','SEQUENTIAL_REVIEW.md','reference_review.json','independent_assembly.json','independent_constants.json','independent_subbox.json','replay_events.jsonl','point_stripe_replay.jsonl'],
               full_frequency_surface_independently_reevaluated=False,full_anchor_surface_independently_reevaluated=False,
               independently_reevaluated_frequency_surface_nodes=18432,independently_reevaluated_point_nodes=8192)
    (OUT/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2),encoding='utf8')
    graph='''flowchart TD
  F[Physical foundation: uniqueness and scaling] --> P[Exact exterior PDE error]
  S[Exact source and coefficient dyadics] --> P
  S --> A[Source inclusion and coefficient norms]
  Q[Exact quartic geometry] --> A
  Q --> C[Complex charts and kernel branches]
  A --> C
  C --> I[Spatial interpolation and frequency tails]
  E[Reviewed evaluator and complete 192-stripe log] --> N[Nodal maxima]
  R[Exact arithmetic audit] --> N
  N --> H[Continuous physical G and T bounds]
  I --> H
  Q --> H
  M[Primary multiplier identity and both Green terms] --> B[Physical error below 17.5G+1.25T]
  P --> B
  H --> B
  O[8192 point nodes and saved DCT coefficients] --> V[Whole-rectangle finite field real part above 4/5]
  D[Corrected audit003 and parameter interpolation] --> V
  V --> T[Full-box physical real part above 701/1000]
  B --> T
  F --> T
  T --> U[Complete complex far fields unequal]
  F --> U
  T --> Z[Retained subbox above 469/1000]
'''
    (OUT/'DEPENDENCY_GRAPH.mmd').write_text(graph,encoding='utf8')
    # Bind review-owned sources together with a static copy of the channel records.
    sources=OUT/'review_sources';sources.mkdir(exist_ok=True)
    for name in ['review_c157.py','replay_c157.py','point_and_stripe_c157.py','independent_constants_c157.py','record_checks_c157.py','finalize_c157.py']:
        shutil.copyfile(ROOT/name,sources/name)
    mem=OUT/'memory_snapshot';mem.mkdir(exist_ok=True)
    for p in (ROOT/'memory'/RUN).iterdir():
        if p.is_file():shutil.copyfile(p,mem/p.name)
    # Final read-only frozen byte check.
    manifest=json.loads((ROOT/'../../coordinator/review_packet_001/FILE_MANIFEST.json').read_text())
    assert all(hashlib.sha256((PACKET/r['relative_path']).read_bytes()).hexdigest()==r['sha256'] for r in manifest['files'])
    files=[p for p in OUT.rglob('*') if p.is_file() and p.name not in ['log.md','prompt.md','CHECKSUMS.sha256'] and '__pycache__' not in p.parts]
    checks=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(OUT).as_posix()+'\n' for p in sorted(files))
    (OUT/'CHECKSUMS.sha256').write_text(checks,encoding='utf8')
    print(json.dumps(dict(**written,validation=validation,statement_items=30,reference_checks=2,checksummed_files=len(files),subbox_margin=float(margin))))

if __name__=='__main__':main()

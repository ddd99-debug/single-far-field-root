"""Append-only research snapshot and current navigation; never canonical control."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime,timezone
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158'
def save(n,v):
    p=O/n;assert not p.exists();p.write_text(v if isinstance(v,str) else json.dumps(v,indent=2)+'\n',encoding='utf8')
ledger=json.loads((O/'COVERAGE_LEDGER.json').read_text())
unpaid=[r for r in ledger['leaves'] if r['responsibility']=='UNCOVERED']
envelope=[min(F(r['kappa'][0]) for r in unpaid),max(F(r['kappa'][1]) for r in unpaid)]
assert envelope==[F(54549,5000),F(247,15)]
point=json.loads((O/'certificate_006/POINT_CERTIFICATE.json').read_text())
diagnostics=[]
for folder in ['families_004','families_008','families_009','families_010','families_011']:
    for p in sorted((O/folder).glob('diagnostic_*.json')):
        d=json.loads(p.read_text());diagnostics.append(dict(path=p.relative_to(ROOT).as_posix(),**{k:v for k,v in d.items() if k!='samples'}))
state=dict(verdict='CHECKPOINT',activation='C158_20261021T081909Z',at=datetime.now(timezone.utc).isoformat(),
    RH_MODE='RETHLAS_ONLY',HISTORY_VISIBILITY='V2_FULL_HISTORY',counts=ledger['counts'],unpaid_kappa_envelope=list(map(str,envelope)),
    first_open_arrow='Every unpaid coverage leaf -> a complete continuous H1 bound and strictly positive full physical observation margin',
    physical_certificates_completed=0,independent_acceptance=False,Goal_mutations=0,control_mutations=0,model_children=0,verifier_calls=0,
    completed=['All58 primary binding size/SHA checks','All10 restored additional binding size/SHA checks','Exact all-scale reduction and complete Green transfer derivation','Exact1122 closed-cell ledger','New exact-dyadic fixed-source frequency candidates','New rational source/symmetry/tail/rounding audits','Complete65536-node continuous approximant observation certificate'],
    ongoing=['Complete409600-node surface006 production; no partial maximum promoted'],candidate_diagnostics=diagnostics,
    observation_lower=str(F(*point['real_lower'])),limitations=['Full A158 unresolved','Numerical premises explicit; no hardware formal verification','Five wide family008 candidates remain uncertified; centre15 repairs recorded separately'])
save('STATE_DELTA_012.json',state);(O/'STATE_DELTA.json').write_text(json.dumps(state,indent=2)+'\n')
if not (O/'RESUME_000.md').exists():save('RESUME_000.md',(O/'RESUME.md').read_text())
resume='''# C158 current author state, revision012

Same activation and sole author. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. Root alone owns Goal/publication/final
independent verification. No children, verifier, servers or control edits.

Full C155 carried proof, actual statement/acceptance/native; C157 author proof,
all submitted appendices, surface/frequency/rounding/weighted proofs and the
relevant actual code have been read. All58 bindings and all10 additional
restored files were byte-checked. The missing C157 imports ARE now restored
and inspected; new C158 copies adapt their code and output paths.

Reduction and full-Green transfer are in REDUCTION_AND_TRANSFER_001.md.
The exact closed ledger has1122 leaves:44 C155 ratio,531 energy,6 original
C157 box,541 uncovered. Its unpaid kappa envelope is[54549/5000,247/15].
No untested leaf has been excluded. Six signed-axis closure is by orthogonal
covariance, never conjugation.

Candidate004 at kappa0=16.5,h=.25 is frozen in certificate_006/INPUT.json.
Its complete point certificate gives Re u_h>.67618 on rho[.75,5/6],
kappa[16.25,16.75]. Source inclusion and symmetry are checked exactly.
Analytic tails and whole-surface error proofs are in
CONTINUOUS_CERTIFICATE_PROOF_006.md and certificate_006/ANALYTIC.json.
The improved audit007 pays value error<1.796e-6 and derivative error<4.344e-4
for the SAME nodes; old audits are preserved. Surface006 is still running:
256 patches,409600 nodes, explicit sign/swap symmetry, P16/n40. Its parent
and creation-time identities are in OWNED_COMPUTATIONS.json. Do not restart.
After completion run scripts/assemble_008.py through the ownership wrapper;
it checks every patch and point coefficient, then computes exact G,T and
physical margin. Transfer29G+8T/5 applies ONLY at kappa<=50/3 and k<=20.

Wider family008 intervals[10.5,11.5],...,[15.5,16.5] cover the unpaid
envelope as candidates. Centres11--14 and16 have promising sampled residuals;
centre15 fails coefficient interpolation. Fixed rank alone does not bound
frequency variation: the explicit scalar-column counterexample is in MCP
memory. Ridge009 and full-dictionary ridge010 improve but do not cure it.
Targeted011 rescales only the auxiliary source dictionary by14/15; all
physical geometry/input remain unchanged. Its output needs inspection.
No new candidate inherits a continuous or arithmetic bound from another.

All writes stay under this workspace; no old C157 entry point is executed.
The bundled Python path is recorded in each owned command. Python's long-
path issue is handled locally with extended input paths; duplicate-prefix
failure005 is preserved. No approval refusal was bypassed. MCP memory is
working and separate from ordinary research files.

First open arrow: every unpaid leaf -> complete continuous H1 certificate
and strictly positive full physical observation margin. Full A158 and its
root-managed independent review remain outstanding.
'''
save('RESUME_012.md',resume);(O/'RESUME.md').write_text(resume)
result='''# C158 research result, revision012

CHECKPOINT

The exact reduction, full-Green transfer and rational coverage ledger are
established as author research. A new exact-PDE source family has a completed
continuous approximant observation certificate with lower bound>.67618;
its whole-surface continuous H1 production is running. Five broader frequency
families are promising candidates; the local centre15 representation failure
and concrete repairs are retained. No new physical leaf is yet promoted.

Hypotheses and target: the original quartic K, all0<rho<1, all0<k<=20,
six signed coordinate axes, coefficient-one incidence, full complex far field.
Dependencies and computations: see CONTINUOUS_CERTIFICATE_PROOF_006.md,
REDUCTION_AND_TRANSFER_001.md, COVERAGE_PROOF_001.md, and RESULTS_INDEX.json.
Explicit numerical premises are binary64 nearest basic arithmetic/sqrt,
gradual underflow, classical real dot products allowing association/FMA.

First open arrow: every unpaid leaf -> complete continuous H1 bound and a
strictly positive full physical observation margin.541 leaves are uncovered.
No independent acceptance, Goal mutation or full A158 success is claimed.
'''
save('RESULT_012.md',result);(O/'RESULT.md').write_text(result)
graph='''flowchart TD
 C155[C155 complete carried proof] --> RED[All-scale reduction]
 C155 --> ENERGY[Exact energy exclusions]
 C157[C157 accepted original closed box only] --> LEDGER[1122 closed leaves]
 RED --> LEDGER
 ENERGY --> LEDGER
 INPUT[New exact dyadic source family] --> ANALYTIC[New source geometry and tails]
 INPUT --> ROUND[New arithmetic audit]
 INPUT --> NODES[Whole surface production pending]
 ANALYTIC --> H1[Continuous H1 assembly pending]
 ROUND --> H1
 NODES --> H1
 INPUT --> POINT[Complete continuous approximant observation]
 H1 --> PHYS[Full-Green physical margin pending]
 POINT --> PHYS
 PHYS --> LEDGER
 LEDGER --> A158[All unpaid leaves required for A158]
 A158 --> ROOT[Independent review and publication owned by root]
'''
save('DEPENDENCY_GRAPH_012.mmd',graph);(O/'DEPENDENCY_GRAPH.mmd').write_text(graph)
original=(ROOT/'data/c158.md').read_text(encoding='utf8')
save('STATEMENT.md',original)
blueprint='''# C158 working proof blueprint, revision012

CHECKPOINT: incomplete, never independently submitted.

## Established author components

See REDUCTION_AND_TRANSFER_001.md for the exact all-scale reduction and
complete Green transfer. See COVERAGE_PROOF_001.md for the rational ledger.
CONTINUOUS_CERTIFICATE_PROOF_006.md supplies the actual new family,
continuous tails, rounding, symmetry and observation arguments. Its surface
run and exact assembly must finish before any new physical claim.

# Main target, still unresolved

## statement

'''+original+'''

## proof

First open arrow: every uncovered ledger leaf must receive a complete
continuous H1 certificate and strictly positive full physical observation
margin. The present artifacts do not yet establish that arrow.
'''
save('blueprint_012.md',blueprint);(O/'blueprint.md').write_text(blueprint)
# Index all present artifacts. Dynamic files are clearly excluded from fixed checksums.
dynamic={'OWNED_COMPUTATIONS.json','SURFACE_RUN.jsonl','surface_006.log','refresh_state_012.log','RESULTS_INDEX.json','CHECKSUMS.sha256'}
records=[];checks=[]
for p in sorted(O.rglob('*')):
    if not p.is_file():continue
    raw=p.read_bytes();rel=p.relative_to(O).as_posix();dig=hashlib.sha256(raw).hexdigest()
    isdynamic=p.name in dynamic
    records.append(dict(path=rel,bytes=len(raw),sha256_at_snapshot=dig,dynamic=isdynamic))
    if not isdynamic:checks.append(dig+'  '+rel)
save('RESULTS_INDEX_012.json',dict(status='CHECKPOINT',at=state['at'],artifacts=records,dynamic_note='Running logs and ownership history may append after this snapshot'))
(O/'RESULTS_INDEX.json').write_text((O/'RESULTS_INDEX_012.json').read_text())
save('CHECKSUMS_012.sha256','\n'.join(checks)+'\n');(O/'CHECKSUMS.sha256').write_text((O/'CHECKSUMS_012.sha256').read_text())
print(json.dumps(dict(status='CHECKPOINT',artifacts=len(records),counts=state['counts'],envelope=state['unpaid_kappa_envelope'])))

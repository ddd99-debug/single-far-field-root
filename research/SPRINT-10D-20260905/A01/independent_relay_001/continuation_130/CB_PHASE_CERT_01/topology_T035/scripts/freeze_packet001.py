from pathlib import Path
import json,hashlib,shutil
from datetime import datetime,timezone
W=Path.cwd().resolve(); R=W/'results/c018_topology/T035'; P=R/'review_packet001'
assert not P.exists(), 'immutable packet already exists'
P.mkdir(parents=True)
statement='''# Declared scoped theorem: actual transverse phase and finite growth

Fix k>0,d in S2 and coefficient-one p(x)=exp(ik d.x). Normalize y=k O^T x with Oe3=d. Let
D1={4(y1²+y2²)/9+4y3²/25<1}, D2={(y1²+y2²)/32+y3²/36<1}.
Their full sound-soft scattered fields are defined on their OWN complete connected exteriors and have project farfields s_j(r theta)=exp(ir)F_j(theta)/(4pi r)+O(r^-2). All angular modes are retained. Only the scattered fields are outgoing.

For the ACTUAL responses to exp(iy3), put
Theta=int_S2 theta1² Re(F1 conjugate(F2)) dtheta,
K4=int_S2 theta1^4 |F1 F2| dtheta.
The declared exact interval result is 352<Theta<353 and K4<4940.

For the SAME rigid path D1(tau)=D1+tau e1, D2 fixed, and E_y(tau)=||F1_tau-F2||²_L2(S2)/2, it follows that
E_x(tau)-E_x(0)>=88 tau²/k²>0 for every 0<tau²<=2/5,
where E_x=E_y/k² and physical displacement is tau/k.

The complete path is lawful for |tau|<=1: separation at least(4sqrt2-7/2)/k; inner/outer reaches9/(10k),16/(3k); the physical image of B_(1/2)(5e3) witnesses distinctness. Each entire material, boundary and own exterior is connected and each material is ball-like. No unknown field is evaluated in an opponent solid.

GEOMETRY.md specifies a six-chart C^{6,1/2} norm. In it the normalized normal speed eta=5omega1/sqrt(25-16omega3²) has norm<=57078377648739; integrated physical normal-speed cost is <=57078377648739 |tau|/k in the transported atlas. The local normal-graph acceleration is -II(e1_T,e1_T), not zero, and its separate norm bound is1008384671794389. Only the local graph range paid in GEOMETRY.md is asserted; the full finite path is rigid translation.

Scope: this is a finite actual-response calibration at a confocal pair already excluded for equal data. It rejects improvement along the specified small transverse rigid path. It is not a general shape obstruction, controlled near-root, new matching state/range, CB/SC counterexample or whole-class uniqueness. Worldwide/corpus firstness is not claimed. No native review or service verdict is a mathematical premise.
'''
(P/'STATEMENT.md').write_text(statement,encoding='utf-8')
mapping={
 'PROOF.md':R/'lead/M003_COMPLETE_CERTIFICATE_PROOF.md',
 'GEOMETRY.md':R/'authors/C/GEOMETRY_AND_STRONG_COST_003.md',
 'TASK.md':W/'data/c018_topology/T035.refs/USER_TASK_ORIGINAL.md',
 'corpus/lead/M001_RADIAL_ALGEBRA_AND_SCHEME.md':R/'lead/M001_RADIAL_ALGEBRA_AND_SCHEME.md',
 'corpus/lead/M002_RADIAL_SERIES_PROOF.md':R/'lead/M002_RADIAL_SERIES_PROOF.md',
 'corpus/authors/A/ANGULAR_CERTIFICATE_PROOF.md':R/'authors/A/ANGULAR_CERTIFICATE_PROOF.md',
 'corpus/authors/A/V002_EXTENSION_AND_RETURN.md':R/'authors/A/V002_EXTENSION_AND_RETURN.md',
 'corpus/authors/A/angular_certificate.py':R/'authors/A/angular_certificate.py',
 'corpus/authors/A/angular_extension_12_17.py':R/'authors/A/angular_extension_12_17.py',
 'corpus/authors/B/CARRYING_HIGH_MODE_PROOF.md':R/'authors/B/CARRYING_HIGH_MODE_PROOF.md',
 'corpus/authors/B/exact_bounds_v3.ps1':R/'authors/B/exact_bounds_v3.ps1',
 'corpus/authors/B/exact_bounds_RETURN_v3.json':R/'authors/B/exact_bounds_RETURN_v3.json',
 'corpus/scripts/integrate_certificate_001.py':R/'scripts/integrate_certificate_001.py',
 'corpus/scripts/integrate_certificate_002.py':R/'scripts/integrate_certificate_002.py',
 'corpus/lead/certificate002/RESULT.json':R/'lead/certificate002/RESULT.json',
 'FAILED_RUN001_ERROR.txt':R/'lead/certificate001/ERROR.txt',
 'FAILED_RUN001_REPAIR.md':R/'lead/INTEGRATION_REPAIR_001.md'}
for n in range(18):
 mapping['corpus/authors/A/MODE_%02d.json'%n]=R/('authors/A/MODE_%02d.json'%n)
 mapping['corpus/lead/certificate002/RADIAL_MODE_%02d.json'%n]=R/('lead/certificate002/RADIAL_MODE_%02d.json'%n)
for name in ['PROOF_A.md','STATEMENT_A.md','ENDPOINT_DETAIL_A.md','DEPENDENCIES_AND_DELTA_A.md','SOURCE_BINDINGS.json']:
 mapping['corpus/dependencies/T025/'+name]=W/'results/c018_topology/T025/review_packet005'/name
for name in ['ACTUAL_RESPONSE_AND_FAILURE.md','authors/B/TRANSVERSE_ACTUAL_PHASE_TEST_008.md','authors/C/BRACKET_ZERO_AND_TRANSVERSE_TEST_005.md']:
 mapping['corpus/dependencies/T034/'+name]=W/'data/c018_topology/T035.refs/T034'/name
bindings=[]
for dest,src in mapping.items():
 assert src.is_file(),str(src)
 p=P/dest;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,p)
 bindings.append({'packet':dest,'source':str(src.relative_to(W)).replace('\\','/'),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(P/'SOURCE_BINDING.json').write_text(json.dumps(bindings,indent=2)+'\n',encoding='utf-8')
deps='''# Complete dependency and evidence boundary

Read STATEMENT, PROOF and GEOMETRY fully. The carrying originals are corpus/lead/M001 and M002; full A angular proof/extension and both scripts; full B CARRYING_HIGH_MODE_PROOF; full T025 PROOF_A with endpoint supplement and normalization statement. T034 full originals are supplied for exact predecessor/normalization comparison, not acceptance. The proof reconstructs the required forward/separation, radial, tail, output and path chain. No existential old DtN constant is a numerical certificate input.

The complete machine inputs are all18 actual angular MODE files. The integration scripts and actual RESULT/RADIAL_MODE returns supply exact rational numbers; audit/reproduction, not file labels, establishes their relation. ALL finite/output intervals, both interfaces19/20, high-n>=18 and ordinary-N20 tails are carrying. The optional B n>=12 and N24 variants are NOT imported. Output degree64 means64/65 by parity. Run001 failed; run002 is a precision-only repair with the same fixed object/order.

The new proposed increment relative to supplied T034 is the actual full-error positive Theta enclosure and paid finite growth, not standard spheroidal series, band algebra, rigid transport, old confocal exclusion or a new matched state. Broad novelty UNKNOWN.

Proof-only files contain original AUTHOR_RESEARCH labels and possibly generic references to a later verifier. Record this exposure; do not treat it as a verdict or instruction. Current known-denied verifier remains NOT_SUBMITTED and is not retried. No reviewer/peer/root acceptance report is included. No Lean claim.

Reproduce safely by copying corpus to your OWN review directory, then execute the existing bundled Python on the copied scripts/integrate_certificate_002.py. This writes copied lead/certificate002 only. To reproduce A, run copied authors/A/angular_certificate.py then angular_extension_12_17.py; compare exact MODE bytes/values and integration rational result fields. Runtime timestamps in aggregate output may differ. Do not alter this frozen packet. The installed interpreter path is C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe; this is an existing-runtime path, not an installation or permission workaround.

Standard functional dependencies: compact selfadjoint spectral theorem/minmax, smooth exterior outgoing uniqueness/Rellich and elliptic traces as reconstructed T025, elementary exact Bessel/Legendre recurrences, convergent series, Cauchy formula and Taylor theorem. DLMF radial-series prior was consulted for provenance; it supplies no numerical constants and is not a missing proof black box. No public/private remote theorem service is used.
'''
(P/'DEPENDENCIES.md').write_text(deps,encoding='utf-8')
entries=[]
for p in sorted(P.rglob('*')):
 if p.is_file():entries.append({'path':p.relative_to(P).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(P/'FROZEN_BINDING.json').write_text(json.dumps({'created_utc':datetime.now(timezone.utc).isoformat(),'object':'T035 fixed actual phase/growth certificate001','files':entries},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'packet':str(P),'files_bound':len(entries),'binding_sha256':hashlib.sha256((P/'FROZEN_BINDING.json').read_bytes()).hexdigest()}))

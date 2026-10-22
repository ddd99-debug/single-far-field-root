# stage11r2b natural round report — 20261022T064505Z

execution_backend: PHAROS. Worker stage11r2b, continuation round33.
Assignment: relative scalar price near a supplied actual strong seed.
Status: **bounded assignment completed; AUTHOR_UNVERIFIED**.
No native gate, accepted new fact, nonlinear closure, or original pair.

## Work completed

Produced one complete theorem/proof packet in
workers/stage11r2b/results/launch-20261022/C_RELATIVE_SCALAR_PRICE/:
S.md, P.md, RESULT.md, SOURCE_READINGS.md and SELF_AUDIT.md.
The result gives an affirmative author answer to the assigned scalar
question, including the full moving-wall calculus, quantitative
denominator, fixed analytic norm, genuine inward/complex target
continuation and explicit noncontraction limitation.

The input is precisely

    ||U_D-U_B||_(H¹(C_8a))≤e

on an entire fixed two-sided real collar, on which the actual U_B
has its fixed homogeneous continuation and the actual separated D
has fluid. Constants depend on the fixed outer geometry, its actual
source/continuation, original k,d and named norms. They do not use
D's potentially degenerating resonant inverse once e is supplied.

For the constant outward move Σ_t=y+tN(y), let

    q=∂_NU_B, β=Im(bar(q)Λ_B^-q),
    p_q=k||F_(E_B^+q)||²/(16π²)>0.

The full derivative is β and ∫_Σβ=-p_q. The incoming sign is
checked using transpose reciprocity on the same complex q. The
actual expansions, in a fixed analytic wall norm, are

    hat(δ_t)=tβ+O(e+t²),
    P_t=t²p_q+O(te+e²+t³).

With C_* bounding the complete signed-mean error, the proof sets

    c_*=min(1,p_q/(4C_*)),
    t_0≤min(t_pre,b/4,1,p_q/(4C_*)),
    0<t≤t_0,          0≤e≤c_*t.

These exact conditions give

    ∫_(Σ_t)δ_t≤-p_qt/2,
    ∫_(Σ_t)δ_t²≥p_q²t²/(8 area(Σ)).

Consequently the exact A36 minimum-L² scalar solution obeys

    ||hat(σ_t)||_Aρ≤C(e+t)^3/t²≤Ct,

with a fixed positive analytic radius and every fixed C^j price
also O(t). Taking t=e/c_* gives an O(e) scalar price.

The outgoing target is exactly

    Z_t=U_(B_t)-U_D-E_(B_t)^+(Q_tσ_t).

It satisfies the exact actual scalar compatibility and has a fixed
positive inward real collar and smaller fixed complex tube, with
the entire complex FF4 controlled. Its complete norm is bounded by
C[(e+t)+(e+t)^3/t²], hence O(e) for t=e/c_*. The contribution
U_(B_t)-U_B is retained and paid at O(t).

## Why the width and price do not hide missing input

The input H¹ error becomes analytic smallness on a smaller real
collar because it solves homogeneous Helmholtz on the whole larger
collar; harmonic extension in one extra real variable gives explicit
factorial bounds. This is not finite-Sobolev analyticity by fiat.

The moving full incoming/outgoing exterior inverses are controlled
by fixed-domain Neumann perturbation of B's complete inverse, with
the exact sphere DtN retained. The separate analytic-boundary step
uses Costabel–Dauge–Nicaise's exact local estimate, its proof and
constant-dependence remark. The actual parallel charts have uniform
analytic moduli, normal coefficient and local H² constant. A finite
sequence of radius losses gives fixed positive output widths. Normal
product overlaps glue the real inward continuation before interior
balls glue the complex tube. No analytic inner wall is assumed.

The source remains the original coefficient-one plane. In particular
Q_t=j_(p,t)+Λ_t^+T_t and Im∫bar(T_t)j_(p,t)=-P_t remain explicit.
All original walls, shell fluid and full FF4 radiation are retained.

## Quantified limitation and remaining cost boundary

Writing s=p_qβ/∫β², the proof also gives

    σ_t=t s+O(e+t²),
    Z_t=-tE_B^+[q(1+s)]+O(e+t²).

The leading target is zero exactly when β is constant. If β is
nonconstant and an actual sequence satisfies e=o(t), the canonical
target is genuinely of order t; such a move can enlarge an order-e
input. This is a conditional statement and does not invent a seed
sequence.

An exact constant scalar solution σ_t^c=P_t/∫δ_t has
σ_t^c=-t+O(e+t²) and target O(e+t²). Its successive actual parallel
wall moves add to t+σ_t^c=O(e+t²): it largely undoes the preparation.
Neither option gives a residual contraction relative to e.

Still unpaid: producing the strong input for a finite actual D;
inner forward/resonant inverse and conormal-division costs; control
norms and physical realization; nonlinear remainders; same-design
safe radii; next-step strong input on a common domain; and summable
geometry. There is no changing-reference iteration theorem here.

The previous seed remains an unverified object, not a predecessor.
If its complex-collar estimate is valid, a fixed Cauchy conversion
gives e≤C_seed[Q_m+E_m(h)]. There is still no rate versus h². The
choice t=e/c_* does not fit t≪h² without an independent error/radius
comparison; e≪t² and t≪h² need still more. h=0 remains illegal.
Sphere fact c9b870abbc056ca4 retains its full countertest force:
small scalar price does not produce a forbidden exact pair.

## Native publication and exact readback

- Single complete GM proof_attempt: **d6fff0c4df14375b**.
- Native timestamp: 2026-10-22T06:44:21.736779+00:00.
- Actual gm_get readback at 06:44:44 UTC: **unverified**, fact_id null.
- Complete framed evidence: **56,427 characters**. Native claim and
  evidence matched the submitted strings exactly; each of the five
  exact local file bodies was present in the native evidence.
- NATIVE_GM_EVIDENCE.md, NATIVE_GM_READBACK.json and PUBLICATION.json
  preserve the exact object and comparison. The standalone evidence
  file's one administrative trailing newline was removed so its
  content is byte-for-byte the submitted evidence.
- S.md SHA256:
  2207e0b053acd28043ce7bb521191779846ea8cb0a184a9ca82f8bd7be087250.
- P.md SHA256:
  298085f7d89b8a534df09d376557d05ca2d55941626edb49c75107889360c942.
- Complete evidence SHA256:
  149183486e4ef5ab9708a2dad16a088896ef400dab34ed9923dce40be6463519.

Readback is storage integrity, not a verifier verdict.

## Route judgment and recommended next step

Worth continuing: **yes**, at the precise bounded scalar-preconditioning
scope. This appears to resolve the requested relative-price mechanism
under a supplied strong actual collar error, including its width and
target budget, without the inner inverse dependence the task warned
against. It is suitable for a whole independent reading if main chooses.

The most carrying review points are P §3's uniform analytic-boundary
and complete gluing argument, §4's incoming flux sign, §§5–7's
actual-D-independent bounds, and §8's exact limitations. The next
mathematical interface remains the separately assigned same-body inner
response and actual error/safety rate. Do not infer an iteration or
request a new gate from this packet alone. No successor is started.

## Reading and conduct

The exact source ledger records personal reading ranges, including
accepted A36's full statement, the relevant edce/9c source and fixed
inverse passages, A37's actual derivative formulas, N39's actual
target report, the two assigned architecture cards, and prior own
seed context. No author result or independent no-gap opinion was
promoted to an accepted premise.

The analytic primary paper's latest listed arXiv version was checked;
the exact Part I PDF and its proof §§2.6–2.7 were read. Native theorem
searches returned unrelated hits and are honestly recorded as such.
No mathematical computation was required. PDF extraction and hashes
were document handling only.

TASK.md was re-read before the report and remains the same bounded
assignment, SHA256
3d3ce4459d030d588343cdf40058afec81fd86c6aa4ba4e7d9a69620586ea375.
No fact_submit, helper/new actor, source/mode/port construction,
external message/upload, private sibling memory, root strategy edit,
model/account/Goal or 2D action occurred. Main retains control and
macro review. The original pair is not established as a fact.

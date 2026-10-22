# max2 — complete whole low-Airy gate report (pending native verdict)

The current authorized assignment is one whole-theorem native gate of GM44e05845d2469d87. The full payload is frozen and one native submission is in flight. No verdict or new fact is claimed here. The final timestamped report will append the complete verdict and native/source readback, then release the sole turn.

Route worth continuing: uncertain pending the native verdict. No successor is authorized by this assignment.

## Exact frozen submission ledger

```json
{
  "worker": "max2",
  "task": "sole whole low-Airy native gate",
  "source_id": "44e05845d2469d87",
  "source_original": "f8682eb1a636b997",
  "statement_exact_metadata": true,
  "partition": {
    "statement_start_index": 36138,
    "statement_chars": 2852,
    "proof_chars": 43208,
    "manuscript_chars": 46060,
    "all_source_characters_preserved": true,
    "proof_sections": "title/provenance, sections 1-9 and 11-12; section 10 is the exact statement"
  },
  "expected_sha256": {
    "adopted": "924d4c1c9b07e06f564f06c9c77a2eca5ed7602a65f8ccb50376219ca8cb0719",
    "audit": "e4be2e01a0e3b2090d3eb2e6fa1847ddd7f49f36c4ed487679f83e6d9ebb61ac",
    "original": "d8ea992585d151e15ddd0dd74c51c81cdd11e0f07b2d335781de12c8d74acfed"
  },
  "predecessors": [
    "459d8bd60c5aab79",
    "e0460bad3d8c889a",
    "0cd40f0fda527b7d",
    "4a6b18fc73ef4082",
    "16c7be934476f547",
    "51d952a7eaff5c6e",
    "842659e279146cc0"
  ],
  "external_refs": [],
  "glossary_introduces": {},
  "mathematical_edits": 0,
  "quantifier_changes": 0,
  "substantive_gap_identified": false,
  "preserved": "SAME459d sequence; epsilon=1/1000; fixed 0<delta<=epsilon/40000; ONE S_*,t_*,K_*,c_*; EVERY selected K>=K_*; EVERY direction and real phase; EVERY S_*<=sigma<=t_*K^(1/3)",
  "skills": [
    "query-memory",
    "verify-proof"
  ],
  "read": [
    "TASK.md",
    "PROBLEM.md",
    "expert_guidance/GUIDANCE.md",
    "recent local notes and events",
    "targeted GM and fact searches",
    "entire1242-line adopted manuscript",
    "entire509-line independent audit",
    "exact adoption diff",
    "seven full native statements",
    "e046 proof section2",
    "0cd proof sections4-5 source estimates",
    "4a proof sections2.1 and2.4",
    "51d proof section1 physical-current input"
  ],
  "mathematical_computations": 0,
  "new_actors": 0,
  "scope": "One entire authorized native submission and any necessary same-theorem repair; no successor.",
  "gate_start_finding": "b9bfa414e21cca65",
  "payload_sha256": "81deebf041ec3080d8000401231fc25a5ffd980278f1e21dcd913116d83b69d2",
  "statement_sha256": "9e56cf0cfbc18c2b5450f358ce9baedfe1f3e164b5a08cfa607516cfcefe7b8a",
  "proof_sha256": "5fc3c68a1115deeeffab0bc50ba336b2c3277958b593aaddf82b7c3b3e6d424b",
  "audit_sha256": "f8533c08208ba5eadc0cc787db49f7cb79c2fecfdf8e5604121be39a2ab2098b",
  "submissions_dispatched": 1,
  "repairs": 0,
  "status": "native_verdict_pending"
}
```

## Complete gate audit

# Whole low-Airy native-gate audit — max2

Source: GM 44e05845d2469d87; original author source f8682eb1a636b997.
Status before submission: frozen complete candidate; native verdict pending.

## Scope and source binding

The entire 1242-line independently adopted manuscript and 509-line audit were read. Exact local source, audit, editorial diff, original max2 manuscript and max3 report hashes match TASK.md. Section 10 is copied without any character change into the statement. Every other manuscript character is retained in the proof, in source order. The earlier candidate/no-gate words describe max3's provenance; current TASK.md separately authorizes this whole submission. There is no mathematical edit and no changed quantifier.

The fixed data are k>0, d, epsilon=1/1000, and any fixed 0<delta<=epsilon/40000. The same once-selected complete459d root sequence precedes all parameters. A single S_*,t_*,K_*,c_*>0 must cover every selected K>=K_*, every unit direction and every weight S_*<=sigma<=t_*K^(1/3), simultaneously in every real phase. The full signed walls and original coefficient-one phases remain in the submission.

## Mathematical checks at the actual consumer scope

1. Physical normalization: w=q/k equals K^(-1) times the normal derivative of U(LY), because K=kL. Positive physical arclength is L times positive rescaled arclength. Hence Pi=P/(k^2 L) exactly. Laboratory normal coordinates compensate rotations; actual radii and O(E_K) finite jets are supplied by459d.
2. Geometry: the favorable normal ±e is an exact transverse extremum on each actual wall. Both tangency longitudinal positions are O(E_K^2). This controls every illuminated point and each entire shadow path relative to the favorable endpoint without an uncontrolled exp(C|z|) factor.
3. Positive tensor: e046 proof section2 gives the exact signed interpolation identity and epsilon/800 diagonal tensor lower bound. On v in[1/sigma,2/sigma], the determinant-one matrix in(24) has smallest singular value at least1/2. Keeping the interpolation integral gives W>=b_kappa R with R=sigma^-4(1+|z|) times all four endpoint exponentials. Both tensor squares are retained where a.n vanishes.
4. Full illumination: 0cd(24) and4a(16) have exactly the rescaled-current normalization used. The four positive error integrals extend over the entire illuminated scale. Their normalized bounds are sigma/K, t^3 log(2+1/t)+t^3, (sigma/K)^2, and t^3+t^4. The log strip never truncates illumination.
5. Full shadow:16c(A) is invoked only at fixed eta=1/2. Gamma>=gamma_0 ell follows from both path actions. Choose T_0, then D with2alpha D>=8, then finite M>T_0D+3. The entire farther shadow has normalized squared mass O(K^-13/3); the near additive remainder has O(K^-14/3). The crossed pressure term is O(K^-13/6), safely O(K^-2). Both trace and chi are paid absolutely on the full shadow.
6. Original phase: the endpoint complex square uses exactly2K d.Y_j. Under u=sigma v, amplitude W^(1,1) is uniformly bounded in growing q sigma, and the phase derivative is at least cK/sigma. The middle stationary region is controlled by sigma^4 exp(-c sigma). Only scalar real-weight/root transport uses O((1+sigma)E_K exp(C sigma E_K)); K E_K is not treated as small.
7. Fixed transverse caps: choose kappa before forward constants. The complete inner wall and complete negative outer wall have a uniform height gap below a fixed illuminated outer cap. The unweighted actual real-phase Gram has a constant positive eigenvalue, obtained from GO trace and original-phase nonstationary integration. This beats all adverse walls at fixed sufficiently large sigma.
8. Backward caps: their arclength phase has f''=-(d.n)/rho>=kappa/(2rho^*)>0, including a=-d. Splitting at |f'|=K^-1/2 proves an O(K^-1/2) complex-square bound with uniform moving-cap constants. The whole adverse walls are bounded using51d(2).
9. Parameters: geometry and cutoffs, eta,T_0,D,M, then one bounded-z use at Z=2, then t_*, then S_*, then one K_* for all variables. The fixed overlaps in angle and z cover S^1. e046(C) is used once at2S_* and842 once at[t_*/2,t_*], increasing only the final finite threshold.
10. No extra premise: no209, local2c, global theorem, or critical243 is added. The latter is prospective downstream overlap only. No conditional4a tightness claim is promoted, and no eta depending on K is substituted.

## Dependency and reference ledger

-459d8bd60c5aab79: fixed complete balanced sequence, exact phases, finite jets and endpoints.
-e0460bad3d8c889a: complete positive tensor identity and one fixed compact overlap; its larger-delta negative witness remains at its original range.
-0cd40f0fda527b7d: one bounded-z theorem at Z=2, illuminated actual-current estimate and finite-order shadow approximation.
-4a6b18fc73ef4082: precise actual-source normalization and fixed-order source scopes.
-16c7be934476f547: complete actual action norm at eta=1/2.
-51d952a7eaff5c6e: complete current norm and fixed illuminated GO formula.
-842659e279146cc0: one fixed compact subcritical overlap.

Direct external_refs=[]; all source estimates are cited through native accepted facts. Inherited ER06/ER09/DGS07/DLMF statements, normalizations and publication scope are recorded in full in the separately preserved independent audit. No new literature theorem, source lower bound or varying-shape theorem is imported.

## Gate assessment and remaining scope

No concrete defect was identified in this check; this is an audit judgment, not native acceptance. The entire unchanged theorem is ready for its authorized single native gate. All feedback, including any failure, must be retained; any repair must preserve this same whole theorem.

This is an auxiliary W pressure theorem. Even native acceptance would not establish the original arbitrary smooth connected planar single-plane-wave uniqueness target or any equality of full far fields. The bounded assignment ends after full verdict/native readback, a complete timestamped report, explicit GM RELEASE, and natural stop.

Mathematical computations:0. New actors:0.


## Complete independent source audit

# Independent whole-manuscript audit: the uniform low-Airy bridge

Reader/adopter: max3. Project: sff2d-connected. 2026-10-21 UTC.
Evidence status: **independent adoption of one complete proof attempt;
UNVERIFIED, no new fact, no verifier call.**
Route worth continuing: **yes**.

## 1. Decision and exact scope

I independently adopt the complete low-Airy theorem and proof in GM
f8682eb1a636b997, subject only to the explicit editorial corrections below.
I found no substantive defect, extra source assumption, or quantifier loss.
This is a mathematical review judgment. The fact graph does not yet contain
this new theorem, and this audit does not promote it.

The adopted theorem fixes epsilon=1/1000, any fixed
0<delta<=epsilon/40000, the original k,d and coefficient-one plane, and
any ONE entire sequence from fact_id459d8bd60c5aab79. It asserts ONE choice
of S_*>=1,t_*>0,K_*,c_*>0 such that
\[
 \Pi_+(\sigma,a)-\Pi_-(\sigma,a)\succeq c_*\sigma^{-4}I_2
\]
for every selected K>=K_*, every S_*<=sigma<=t_*K^(1/3), every a in S^1,
and simultaneously every real phase vector. The full definitions and
complete proof appear in the adopted manuscript; none of those quantifiers
is weakened here.

I read the entire 1447-line max2 report, including the whole 1227-line
manuscript, and all 341 lines of the advisory feasibility note. The source
manuscript was recovered separately from its complete GM evidence. Its
45016-character text has the specified SHA256
d8ea992585d151e15ddd0dd74c51c81cdd11e0f07b2d335781de12c8d74acfed.
The report's embedding starts at line 220 and ends at line 1446; its
additional final blank line is outside that source text.

The report's assessment and the advisory note were treated as awareness.
The proof was checked against the seven native inputs listed in section 9.
The detailed checks below use the source's unchanged display numbers (1)--(74).
Every new calculation remains inside this single proof attempt.

## 2. Fixed geometry, normalization, and full weight envelopes

Define the rescaled field by U_tilde(Y)=U(LY). Then
partial_(nu_Y)U_tilde=L q_x, and therefore
K^(-1)partial_(nu_Y)U_tilde=q_x/k, with K=kL.
Together with ds_x=L ds_Y, this proves that the factor k^2 L in (3) is exact.
The signed normal is n(theta) on
both actual walls because the angle arguments in (2) compensate their
spatial rotations. In particular the illumination I=[-pi/2,pi/2] and
V_0=-2i cos(theta) on I are independent of the root perturbations.
The actual radii in the adopted proof are stated explicitly as
s_K rho_+(theta+phi_K) and rho_-(theta+psi_K).

The finite-jet and endpoint bounds in (6) are supplied by the statement
of native459d, not inferred from small optical-phase changes. Both actual
endpoint longitudinal coordinates are O(E_K^2); for the outer body native459d
actually gives O(E_K^3). Multiplication by sigma<=T_0 K^(1/3) makes the
real-weight error sigma E_K^2 tend to zero. No claim concerning smallness
of K E_K is involved.

The support gap in (13) follows from
h>=1 and |p|<=16/3: the reference gap is at least
epsilon-(16/3)delta>epsilon/2. Uniform O(E_K) perturbations pay its
actual version after one threshold. The same geometry gives h_{K,+}>=3/4.
The curvature-height comparison (14) was checked on both orientations of
the shorter normal-angle arc. The integral of rho sin(v) from 0 to u,
0<=u<=pi, is between rho_*(1-cos u) and rho^*(1-cos u).
It applies to the entire wall, including a.n<=0.

For the forward sector c=a.d>=kappa, let s=a.e, q=|s|, z=sigma s and x=|z|.
The favorable endpoint has normal nu_f e, with nu_f s=q. Because it is the
exact transverse support point, s e.Y<=s e.Y_f on the ENTIRE wall.
For an illuminated point at angular distance v from its nearer angular
endpoint,
\[
 d.Y=d.Y_\nu-\int_0^v\rho(u)\cos u\,du
       \le d.Y_\nu-\rho_*\sin v.
\]
The difference d.Y_nu-d.Y_f is O(E_K^2), including when nu is the
unfavorable endpoint. Hence
\[
 a\cdot Y-b_f\le C E_K^2-(2\kappa\rho_*/\pi)v.
\]
This verifies the full illuminated envelope (18)--(19), with no
exp(C|z|) loss.

The source distance ell_g is the shorter ARCLENGTH distance to tangency.
Its nearer endpoint need not be the nearer angular endpoint when curvature
varies. This causes no gap: both arc lengths dominate rho_* times their
angular lengths, and consequently ell_g>=rho_*v for the smaller angular
distance v. This is the only comparison used in the illuminated error.
On shadow the chosen path is the shorter arclength path. Its longitudinal
displacement is at most ell, which gives (20) with the same favorable
transverse endpoint. Both geometrically different endpoints are covered.

The positive normalization is
\[
 d_\sigma=\sigma^{-4}(1+x),\qquad
 {\cal R}=d_\sigma\sum_{j,\nu}e^{2\nu r_jz}.
\]
The actual endpoint version differs by at most exp(C sigma E_K).
This factor is uniformly bounded, and tends to one on sigma<=T_0N.
Its use never changes an original physical phase.

## 3. Independent weighted-tensor calculation

The exact identity and tensor lower bound in (7) have the precise
consumer J_j of (4); native e046 proof section 2, displays (10)--(11),
were checked directly. In particular the primitive A_f vanishes at BOTH
illumination endpoints and there is no boundary term missing from that
signed identity. The tensor certificate already assumes the same
delta<=epsilon/40000. Its larger-delta negative witness is unaffected.

At the favorable endpoint of the interpolation, p=p'=0 and h=1,h'=0,
so X_xi(theta_nu)=nu(1+xi epsilon)e. The segment 1/sigma<=v<=2/sigma
lies in illumination for sigma>=4. Its height decreases by at most
rho^*v; therefore its exponential weight has the lower bound (23).

For clarity, the map in (24)--(25) sends
\[
 (q,c\sin v)^T\longmapsto
 (q\cos v-c\sin v,\ q\sin^2v+c\sin v\cos v)^T.
\]
Its determinant is cos^2v+sin^2v=1 and its squared Frobenius norm is
1+2cos^2v+sin^4v<=3. The larger singular value is at most sqrt(3),
and the product of the two singular values is one. The asserted lower
singular-value bound 1/2 is therefore valid. It follows that
\[
 F\ge\tfrac14\sin^2v(q^2+c^2\sin^2v)
   \ge q^2v^2/16+\kappa^2v^4/64.
\]
This remains positive at the point q cos v=c sin v where a.n=0.
Keeping both tensor squares is essential there.

Multiplication by sigma and integration over an interval of length
1/sigma yields a lower bound proportional to
sigma^(-4)(1+x^2), since q^2/sigma^2=x^2/sigma^4.
The constant B_kappa in (26) is conservative: kappa^2<=1 and the
q^2 coefficient 1/16 is no smaller than kappa^2/64.
The interpolation integral must still be kept. For x>=0,
\[
 \int_0^1 e^{2(1+\xi\epsilon)x}\,d\xi
 \ge \frac{e^{2(1+\epsilon)x}}{1+2\epsilon x}.
\]
This follows at x>0 from exp(y)>=1+y, and at x=0 by continuity.
Since 2epsilon<=1 and 2(1+x^2)>=(1+x)^2,
\[
 \frac{1+x^2}{(1+2\epsilon x)(1+x)}\ge\tfrac12.
\]
Also the sum of four endpoint exponentials is at most
4exp(2r_+x). Thus b_kappa=B_kappa/8 in (22) works for ALL x>=0,
including arbitrarily growing x. Combining with the exact factor 2 in
(7) gives 2 DeltaJ >=epsilon W/200, as in (27).
There is no hidden division by the signed normal or by the actual current.

## 4. Complete illuminated source error

The actual illuminated estimate (8) is exactly native0cd proof (24);
native4a proof (16) provides the same normalization. The preceding
native proof derivation retains the l=1 term and the O(K^(-1)) remainder.
It is not the weaker l=m=0 truncation and it is explicitly used only on
illumination. Similarity reduces the two actual bodies to the two fixed
reference bodies with incidence and frequency varying in the accepted scope.

For the positive measure dmu=e^(2sigma a.Y)|a.n|ds_Y, both encodings
are bounded by 2|V_0||r|+|r|^2. I recomputed the four integrals (29).
The K^(-1) cross term gives K^(-1)(q sigma^(-2)+sigma^(-3));
the square of that part gives K^(-2)(q sigma^(-1)+sigma^(-2)).
Their ratios to d_sigma are exactly bounded by C sigma/K and
C(sigma/K)^2.

For the transition cross term, u=Nv gives
\[
 A_2=qN^{-3}\int_0^\infty e^{-a_\kappa t u}
                     \frac{u}{(1+u)^2}\,du
     +N^{-4}\int_0^\infty e^{-a_\kappa t u}
                     \frac{u^2}{(1+u)^2}\,du .
\]
Splitting the first integral at 1 and 1/t gives
C log(2+1/t); the second is at most C/t.
The fourth integral is bounded by C(qN^(-3)+N^(-4)).
The important normalization identities are
\[
 \frac{qN^{-3}}{d_\sigma}=\frac{t^3x}{1+x},\quad
 \frac{N^{-4}/t}{d_\sigma}=\frac{t^3}{1+x},\quad
 \frac{N^{-4}}{d_\sigma}=\frac{t^4}{1+x}.
\]
Thus the stated b(t)=t^3 log(2+1/t)+t^4 pays all transition terms
uniformly, because log(2+1/t)>=log 3 for 0<t<=1.
The cross term inside the square of the error was paid by
(r_1+r_2)^2<=2r_1^2+2r_2^2. These computations prove (33).

Extending the positive upper integrals to infinity is legitimate after
using the full-arc envelope; it is not a geometric extension of the wall.
There is no illuminated truncation at D log K/N. For fixed sigma, the
part v of order 1/sigma remains in these integrals as K grows.

## 5. Complete shadow and squared/crossed remainders

Native16c(A) is used only at eta=1/2. It applies to the entire actual
current, not to a selected path or a separately normalized branch. Every
path action is at least gamma_0 times its length, with
gamma_0=lambda(rho^*)^(-2/3), so the minimum action is at least
gamma_0 times the shorter length. This proves (34) even at a path switch.

The fixed choices satisfy
T_0<=gamma_0/4, alpha=gamma_0/2-T_0>=gamma_0/4>0,
2alpha D>=8, and M>T_0D+3. They are consistent and finite.
Native0cd proof (26) supplies a single positive lambda_0 before M is
selected: polynomial factors in any fixed finite Airy derivative list
are absorbed by reducing a common exponential rate. The constants may
depend on M. No uniformity as M tends to infinity is used.

On ell>D log K/N, the weight left after applying the full norm is at
most exp(-2alpha N ell). The norm K^(7/3) and the normalization
d_sigma^(-1)<=T_0^4N^4 give
\[
 11/3-2\alpha D\le-13/3.
\]
This is the full far-shadow estimate (35), including path interference
in |w|^2 and all possible complex-square products.

On the near shadow, the finite sum obeys
|V_app|<=C_M N^(-1) exp(-lambda_0 N ell).
Since |a.n|<=q+C ell there, its positive squared norm is at most
C E_f(qN^(-3)+N^(-4)). The additive remainder has squared normalized
norm at most
\[
 C_M K^{-2M+2T_0D+4/3}\le C_MK^{-14/3}.
\]
This exponent does not omit the normalization cost. A fixed upper
bound for length and normal factor suffices.

With the approximation set to zero on farther shadow, its full error
has squared normalized norm O(K^(-13/3)). Its cross term is bounded by
2 sqrt(A_j B_j), with A_j the approximate squared norm, and B_j the
error squared norm. Since A_j/(E_fd_sigma)<=C(t^3+t^4)<=C,
the cross term is O(K^(-13/6)), which is O(K^(-2)).
This is a bound for the linear pressure error, not a misuse of the
squared-error exponent. Adding the approximate mass proves (41).
Both trace and chi are bounded absolutely by that complete shadow mass.
No lower shadow bound, relative phase estimate, or discarded lap is needed.

## 6. Original complex square and scalar root transport

For each body the actual GO complex square is (42):
the phase is exactly 2K d.Y_j, including its endpoint constant.
On an endpoint chart set u=sigma v. The coefficient after division
by E_f d_sigma has the factor sigma^3/(1+q sigma) in (43),
because the positive angular measure is |dtheta|=dv=du/sigma.
Its undifferentiated polynomial part is
bounded by C u^2(q sigma+u)/(1+q sigma).
A derivative falling on the signed normal contributes a bound
C u^2/(1+q sigma); one falling on sin^2v contributes
C u(q sigma+u)/(1+q sigma). Radius/cutoff derivatives have another
1/sigma. The derivative of the real exponential has a uniformly bounded
factor 2a.partial_vY. Each contribution has an integrable polynomial
times exp(-a_kappa u). This proves the W^(1,1) bound (44) uniformly in
growing q sigma, at both endpoints.

The exact endpoint phase derivative is
-2K rho(v) cos(v)/sigma, and its second derivative has size
O(K/sigma^2). Thus
\[
 \|1/\varphi'\|_\infty\le C\sigma/K,\qquad
 \|\varphi''/(\varphi')^2\|_\infty\le C/K.
\]
The amplitude vanishes at u=0 and at the cutoff end. Integration by
parts therefore costs C(sigma/K+1/K), as claimed. The middle of
illumination is allowed to contain the stationary point. Its weight
bound, after normalization, is C sigma^4 exp(-c sigma); the supremum
over sigma>=S is a decreasing envelope tending to zero.
This proves (47) without pretending the whole phase is nonstationary.

Only the scalar J_j is transported to reference geometry.
The mean-value inequality
|exp(2sigma a.Y)-exp(2sigma a.X)|
<=C sigma E_K exp(C sigma E_K) exp(2sigma a.X),
together with the radius error O(E_K), gives (48).
The full reference absolute GO mass is bounded by
C exp(2r_j|z|)d_sigma, yielding (49).
No factor exp(2iK d.Y) is transported: K E_K=O(log K) is never
declared small.

For completeness, if E is the sum of the positive source errors,
the reconstruction can be written directly as
\[
 \|D_K-2\Delta J I_2\|
 \le E+2\sum_j|J_j^{act}-J_j|+\tfrac12\sum_j|\mathcal C_j|.
\]
Indeed for any real symmetric B,
||B||=(|tr B|+|chi(B)|)/2. This calculation uses BOTH lines of (50).
It proves the complete relative estimate (51) with the explicit
r_kappa(K) in (52).

Its preliminary K_0 is independent of S. The only S-dependent
quantity before final selection is the upper envelope of the middle
exponential term; all geometric comparisons use sigma<=T_0N,
and D,M and the fixed charts were chosen already.
At fixed positive t the b(t) term remains. The proof correctly absorbs
it by selecting one small t_*; it does not claim a false o_K(1) GO
approximation at that endpoint.

## 7. Fixed illuminated caps and all adverse walls

For |a.d|<=2kappa, at kappa=0 the first left side in (53) is at least
epsilon(1-1/7500)>epsilon/2, and the second is rho_*.
Since 4g_0<=epsilon/2 and <=rho_*/2, continuity supplies a strictly
positive fixed kappa. Thus choosing kappa before the forward constants
does not create a circular definition.

The favorable outer tangency height exceeds the complete inner
support by at least g_0. Formula (14) bounds the entire negative outer
wall by h_{K,+}-rho_*, while the favorable endpoint is at most
rho^*(1-q) below h_{K,+}. This verifies both inequalities in (55).

The fixed illuminated interval of (56)--(57) is separated from
tangency by v_b/2>0, has a.n>=1/2, and loses at most g_0/4 in height.
The trace of its actual unweighted Gram has the fixed lower bound T_b
in (58). Its leading chi has phase derivative of magnitude at least
K rho_* and bounded amplitude derivative. Integration by parts gives
O(K^(-1)); the actual fixed-illumination GO error has the same order
in BOTH encodings. Hence its smallest eigenvalue is at least T_b/4
for one K threshold independent of sigma,a and the phase vector.
The two possible endpoint cutoffs are a fixed finite set.

For c<=-kappa, the fixed cap centered at normal a has
d.n<=-kappa/2, a.n>=1/2 and height loss at most r_b.
Its leading trace is bounded below by the fixed T_B in (64).
Using actual rescaled arclength ell,
Y_ell=T and T_ell=-n/rho, so
f''=(d.Y)''=-(d.n)/rho>=kappa/(2rho^*).
The amplitude has uniformly bounded supremum and derivative L^1 norm
as the cap moves. Split at |f'|=K^(-1/2). Monotonicity of f' bounds
the central piece by C K^(-1/2). On the other at most two intervals,
the integration-by-parts boundary and derivative terms are
O(K^(-1/2)); the second-derivative term has that bound because
integral f''/|f'|^2<=2K^(1/2). This proves (66) even at a=-d.
No phase-dependent choice of cap or stationary-point exclusion is made.

The full-wall subtraction in both sectors can be checked in the Loewner
order. On the chosen outer cap,
exp(2sigma a.Y)(a.n)>=exp(2sigma h_cap)/2.
Because 0<=zeta<=1 and WW^T is positive semidefinite, the cap contributes
at least exp(2sigma h_cap)B/2. Any remaining positive outer contribution
may be dropped. For the complete inner wall,
-Pi_- is bounded below by
-exp(2sigma h_{K,-})integral|w_-|^2 I_2;
this safely includes its favorable negative-signed portion too.
The entire negative outer wall is bounded in the same way.
Using native51d(2), each costs at most M_0 times its maximum weight.
The gaps are 3g_0/4 and 3r_b respectively, giving exactly the factors
exp(-3sigma g_0/2) in (60) and exp(-6sigma r_b) in (67).

Both cap Grams have constant positive size before weighting.
Thus one fixed S_T,S_B makes each bracket positive for every K
above its uniform source threshold, even when sigma is held fixed.
The failed N^(-3)-cap argument is not present.
The positive extracted exponents have bases at least
3/4-g_0/4 and 3/4-r_b, so they are at least one for sigma>=0.
Weakening a fixed lower bound to c sigma^(-4) is legitimate for sigma>=1.

## 8. One final threshold and fixed overlaps

The actual order of choices is acyclic:

1. Fix k,d,epsilon,delta and the complete exact459d sequence.
2. Fix common geometry bounds, g,g_0,kappa and all endpoint/cap cutoffs.
3. Fix the native decay rate lambda_0 and eta=1/2, then T_0,D,M.
   Evaluate the model constant m_kappa and all source/error constants.
4. Invoke native0cd(T) once at Z=2, fixing S_bd,t_bd,K_bd,c_bd.
5. Choose t_*<=min(T_0,t_bd,t_c(r_+)/2) with
   C_kappa b(t_*)<=m_kappa/8.
6. Choose one S_*>=max(4,S_bd,S_T,S_B) with
   omega_kappa(S_*)<=m_kappa/8.
7. Choose one K_* beyond all previous thresholds so that
   r_kappa(K)<=m_kappa/8 and t_*K^(1/3)>=2S_* for every K>=K_*.
8. Invoke e046(C) at the now fixed 2S_* and842 at the now fixed
   [t_*/2,t_*], increasing K_* by the finite maximum of their thresholds.

There is no dependence of steps 2--4 on S_* or t_*.
The derivative of b is
t^2[3log(2+1/t)-1/(2t+1)+4t]>0 on t>0:
its positive logarithm term already dominates the subtracted term.
Hence the error chosen at t_* controls every smaller positive t.
All quantities in r_kappa(K) tend to zero, in particular
(1+T_0K^(1/3))E_K exp(C T_0K^(1/3)E_K).
Selecting the eventual threshold applies to every selected root above it,
without requiring continuity, monotonic root choices, or reselection.

The forward unbounded-z estimate covers c>=kappa, |z|>=1.
The paid Z=2 estimate covers c>=kappa, |z|<=2, since c>0 fixes the
positive square root in its direction parametrization.
The overlap 1<=|z|<=2 is fixed. The other sectors
|c|<=2kappa and c<=-kappa overlap the forward sector on fixed angular
intervals and cover the entire circle. All four lower bounds are matrix
bounds; taking the minimum in (74) is simultaneous in every real phase.

The compact-weight overlap is [S_*,2S_*]. The compact-subcritical
overlap is [t_*N/2,t_*N], lying above S_* by the final threshold.
Native842 is never used with a moving interval tending to zero.
The source norm16c(B) fixed-t tightness is also never used here.

## 9. Exact predecessor and inherited-reference ledger

The native dependencies were checked by reading their full statements
(or their exact supplied clauses) and the indicated consumer proof
sections. The audit does not claim to reverify their unrelated conclusions
or every ancestor in their DAG.

| Native fact | Exact accepted input consumed | New uses and limitations |
|---|---|---|
| 459d8bd60c5aab79 | Statement (1)--(5): fixed whole root sequence, strict nesting, exact zero-weight identities, fixed-jet O(E_K) bounds and endpoint coordinates | Adopted (1)--(6),(13),(16)--(20),(48); no root reselection or original-phase replacement. |
| e0460bad3d8c889a | Proof section 2 (10)--(11): positive tensor and exact signed deformation identity; statement (C) | New weighted mass (22)--(27); (C) used once at 2S_* only. Its larger-delta witness is retained. |
| 0cd40f0fda527b7d | Statement (T), with Z=2; proof section 4 (22)--(25), section 5 (26) | Paid bounded-z band; whole illuminated error and fixed finite-order shadow approximation. Its bounds are actual-current estimates. |
| 4a6b18fc73ef4082 | Proof section 2.1 (10)--(11), section 2.4 (16) and actual-source normalization | Confirms arbitrary prescribed fixed remainder order, common shadow decay and low-order global GO estimate. No conditional tightness clause is promoted. |
| 16c7be934476f547 | Statement (A), ONE fixed eta=1/2 | Complete positive shadow norm including both paths. Statement (B) is not sent to t=0. |
| 51d952a7eaff5c6e | Statement (2), proof section 1 (5)--(6) | Complete unweighted norm and uniform fixed-illumination GO estimate. Its coarse exponential cap lower bound is unused. |
| 842659e279146cc0 | Full accepted all-angle conclusion on any FIXED compact subcritical interval | Only the single interval [t_*/2,t_*] after t_* is fixed. |

No additional external theorem is used directly in the adopted proof.
For traceability the inherited actual-source lineage of the native inputs is:

- ER06: Fatih Ecevit and Fernando Reitich, *Analysis of Multiple Scattering
  Iterations for High-frequency Scattering Problems. I: The Two-dimensional
  Case*, MPI-MiS Preprint 137/2006, Theorem 2.1, (2.12)--(2.13);
  source normalization (2.6)--(2.9). It keeps incidence explicit.
- ER09: the published article of the same authors and title,
  Numerische Mathematik 114 (2009), 271--354,
  DOI10.1007/s00211-009-0249-z, Theorem 2.1, Corollary 2.1,
  Remark 2.1, source setup (2.5)--(2.6). The weaker normalized remainder
  exponent -1-min(2P/3,Q) is the one retained by native0cd.
- DGS07: Victor Dominguez, Ivan G. Graham and Valery P. Smyshlyaev,
  *A hybrid numerical-asymptotic boundary integral method for
  high-frequency acoustic scattering*, Numerische Mathematik106 (2007),
  471--510, DOI10.1007/s00211-007-0071-4, section5,
  Theorem5.1, Remark5.2, Corollary5.3 and its matching proof
  through (5.15). Native0cd's low-order choice P=1,Q=0 uses the
  normalized remainder -min(2(P+1)/3,Q+1)=-1.
- DLMF Chapter9: standard Airy normalization and first-zero modulus
  already included in native16c. This audit introduces no new Airy
  function assertion or ground-state estimate.

These entries explain inherited provenance, rather than new black-box
premises. No fresh source theorem was searched for or imported, and no
arXiv identifier is invented for the non-arXiv older sources.
The complete consumer estimates are explicitly stated in section2 of
the adopted proof. No new direct external_refs entry is needed for this
fact-based adoption; no fact_submit is authorized.

File hashes read for this audit:

- 459d: 3ea78fbae2b0f02e5ec4495f034f3284338a4b67baeb960a03220fc2128b596b
- e046: 4566eda98806c990c7ecf83ee090eb223c8529dff639fe4c08025400734e1e8c
- 0cd: 8ddf891c337ae1db5e3ae2d16dd264486bf3f4c70dd3111a3d0d2b4369be6017
- 4a: 3132a44dfb3e4ababaadbd7a8e535a5bcb35449f086b4cf267384df8c6c5d30e
- 16c: 3ad6b93e79a19be107355ad3294c255fb5704ac09476f1a2b22bd334c52de208
- 51d: 88a8c02f4ac0ff3b0a0101965d23496de1c84d7c055468b02df241662e37cd64
- 842: 04ed7f2df4493e6fcd752b2613a637f3403799b32785b3478af65e4b3dc99b02

## 10. Exact change ledger

The source's 74 display numbers and full proof architecture are preserved.
There is no substantive repair or replacement hypothesis.

1. Credit the original author and independent adopter, identify the source
   GM/hash, and update status language to independent adoption, still unverified.
2. State explicitly rho_{K,+}=s_K rho_+(theta+phi_K) and
   rho_{K,-}=rho_-(theta+psi_K) alongside Y_j'=rho_{K,j}T.
3. Specify that distances in the normalized current inputs are arclengths
   on the rescaled wall Y_j, not physical distances on L Y_j.
4. Expand “standard Airy function” by its ODE and positive-axis normalization,
   as already specified in native16c.
5. Correct the source's typographical “[2i,d.n+O(K^-1)]” in display (11)
   to “[2i d.n+O(K^-1)]”. This is the original physical GO coefficient
   explicitly stated in native51d, not a change of normalization.
6. Replace “Jacobian” in the prose introducing (43) by the explicit positive
   factor dv=du/sigma. The formula and its powers are unchanged.
7. Update the final proof/status paragraphs to identify the independent
   adoption and the required stop without a verifier call or successor task.

The theorem statement, parameter range, all constants/formulas (other than
the comma typo), exact roots, original phases, full walls, source orders,
angular coverage and both finite overlaps are unchanged.
The exact two-file diff is retained as a provenance artifact.

## 11. First unpaid step, preservation and bounded handoff

No substantive unrepairable gap was found, so there is no “first failed
formula” to report. The first unpaid correctness step is acceptance of this
ENTIRE new low-Airy theorem by the native verifier under a later separate
assignment. This audit is not that acceptance, and it cannot be cited as a
fact downstream.

The previously completed conditional global manuscript
W_global_actual_source_residual.md remains at SHA256
5ff0e532eed83a569edffaafdeafca1c8d7b9627be925535c6b73e84cea7bbf5.
Its frozen local selector remains at SHA256
2f81a85d20cf36ee85641677b6f8448ad6771d666a28dd3654bae8830fd36f35.
Neither is a dependency here, and neither is promoted by this adoption.
Their separate LP/construction questions remain outside this bounded task.
The history's actual-source, same-unit-plane, exact-root and full-feedback
architecture is preserved; no three-dimensional result enters the proof.

Route worth continuing: **yes**, by main considering one later whole
native gate of the adopted theorem. No submission is made or requested
during this task. No additional finite-window branch or successor is
started. The original general smooth connected-obstacle uniqueness target
remains unproved. Mathematical computations: zero; new actors: zero.


## Complete submitted statement

## 10. Main candidate theorem, with full quantifiers

Fix \(k>0\), \(d\in S^1\), its counterclockwise quarter-turn \(e\),
\(\epsilon=1/1000\), and any \(0<\delta\le\epsilon/40000\).
For \(\theta\in\mathbb R\) let

\[
\begin{gathered}
 n(\theta)=-\cos\theta\,d+\sin\theta\,e,
 \quad T(\theta)=\sin\theta\,d+\cos\theta\,e,\\
 h(\theta)=1+(89/24)\cos^4\theta-(81/40)\cos^6\theta,\\
 p(\theta)=-(5/3)\sin2\theta+(28/15)\sin4\theta+(9/5)\sin6\theta,\\
 H_+=1+\epsilon h,\quad H_-=1+\delta p,\quad
 X_j=H_jn+H_j'T,\quad \rho_j=H_j+H_j'',\quad j=+,-.
\end{gathered}
\]

Primes denote \(\theta\) derivatives. Let \(B_j\) be the bounded
interiors of these analytic strictly convex curves. Choose ONCE any
entire exact balanced sequence supplied by fact_id 459d8bd60c5aab79
for these data. For every sufficiently large integer \(m\), write
\(K=K_m>0\), \(L=K/k\), \(N=K^{1/3}\), and
\(E_K=\log(2+K)/K\). The fixed sequence has a constant \(C_*>0\)
and real parameters \(s_K>0,\phi_K,\psi_K\) satisfying

\[
 |K_m-\pi m/(161\epsilon/60)|\le C_*\log(2+\pi m/(161\epsilon/60)),
 \qquad |s_K-1|+|\phi_K|+|\psi_K|\le C_*E_K.
\]

For counterclockwise rotation \(R_\omega\), set

\[
 A_+=Ls_KR_{\phi_K}B_+,\quad A_-=LR_{\psi_K}B_-,\quad
 Y_+(\theta)=s_KR_{\phi_K}X_+(\theta+\phi_K),\quad
 Y_-(\theta)=R_{\psi_K}X_-(\theta+\psi_K).
\]

Let \(U_j=e^{ikd\cdot x}+s_j\) be the independently solved total
sound-soft field in the complete exterior of \(A_j\), satisfying
\((\Delta+k^2)U_j=0\), zero trace on the entire boundary, and the
outgoing two-dimensional Sommerfeld condition for \(s_j\). Both
incident coefficients are exactly one. Let \(\nu_j\) point from
material into exterior and let \(q_j=\partial_{\nu_j}U_j\).
For \(Q(v)=(\Re v,\Im v)^T\), \(\tau\ge0\), and \(a\in S^1\), define

\[
 P_j(\tau,a)=\int_{\partial A_j}e^{2\tau a\cdot x}(a\cdot\nu_j)
                        Q(q_j)Q(q_j)^Tds,
 \qquad \Pi_j(\sigma,a)=P_j(\sigma/L,a)/(k^2L),
 \qquad D_K=\Pi_+-\Pi_-.
\]

Here \(ds\) is exact positive physical arclength and \(I_2\) is the
real two-by-two identity. The fixed sequence has strict nesting and
\(P_+(0,a)=P_-(0,a)\) for every \(a\).

**Candidate conclusion.** There exist fixed constants
\(S_*\ge1\), \(t_*>0\), \(K_*>0\), and \(c_*>0\), depending only
on the preceding fixed data and sequence, such that

\[
 \boxed{\quad D_K(\sigma,a)\succeq c_*\sigma^{-4}I_2
 \quad\text{for every selected }K_m\ge K_*,
 \quad S_*\le\sigma\le t_*K_m^{1/3},\quad a\in S^1.\quad}       \tag{69}
\]

Equivalently,
\(P_+(\sigma/L,a)-P_-(\sigma/L,a)
 \succeq c_*k^2L\sigma^{-4}I_2\) in that full range.
The matrix inequality means inequality of quadratic forms for every
real phase vector, simultaneously. Directions and phase vectors may
depend on \(K\). No part of the geometry, sequence, original incidence,
or phase is chosen again after the constants are selected.



## Complete submitted proof

# Same-sequence complete all-angle low-Airy bridge

Original author: max2. Independent whole-proof adopter: max3.
Project: sff2d-connected. 2026-10-21 UTC.
Source: GM f8682eb1a636b997, complete 1227-line manuscript embedded in
worker_report/max2/20261021T191552Z.md; source SHA256
`d8ea992585d151e15ddd0dd74c51c81cdd11e0f07b2d335781de12c8d74acfed`.

**Status: complete independently adopted proof attempt, UNVERIFIED.**
max3 read the whole source report and manuscript and independently checked
every new estimate against the cited accepted inputs. No substantive defect
was found. The separate audit records the checks and exact changes. This is
an adoption judgment, not a verifier verdict or a new fact. The assignment
authorizes the full shared-memory/report handoff, but no `fact_submit`.
Every new estimate below stays inside this single candidate. Only the
explicitly cited native facts are accepted inputs.

## 1. Fixed objects and normalization

Fix the original physical frequency \(k>0\), incidence \(d\in S^1\), and
its counterclockwise quarter-turn \(e\). Fix

\[
 \epsilon=1/1000,\qquad 0<\delta\le\epsilon/40000.
\]

For real normal angle \(\theta\), set

\[
\begin{split}
 C&=\cos\theta,\quad n=-\cos\theta\,d+\sin\theta\,e,
 \quad T=\sin\theta\,d+\cos\theta\,e,\\
 h&=1+\frac{89}{24}C^4-\frac{81}{40}C^6,\\
 p&=-\frac53\sin2\theta+\frac{28}{15}\sin4\theta
       +\frac95\sin6\theta,\\
 H_+&=1+\epsilon h,\quad H_-=1+\delta p,\quad
 X_j=H_jn+H_j'T,\quad \rho_j=H_j+H_j'',\quad j\in\{+,-\}.
\end{split}                                                    \tag{1}
\]

Primes denote \(\theta\) derivatives. The interiors \(B_j\) of these
curves are analytic strictly convex bodies. Choose ONCE any entire exact
balanced sequence from **fact_id 459d8bd60c5aab79**. Write its parameters as

\[
\begin{gathered}
 K=K_m,\quad L=K/k,\quad N=K^{1/3},\quad E_K=\log(2+K)/K,\\
 |K_m-\pi m/(161\epsilon/60)|\le C_*\log(2+\pi m/(161\epsilon/60)),\\
 |s_K-1|+|\phi_K|+|\psi_K|\le C_*E_K,\\
 A_+=Ls_KR_{\phi_K}B_+,\qquad A_-=LR_{\psi_K}B_-,\\
 Y_+(\theta)=s_KR_{\phi_K}X_+(\theta+\phi_K),\qquad
 Y_-(\theta)=R_{\psi_K}X_-(\theta+\psi_K).
\end{gathered}                                                   \tag{2}
\]

Here \(R_\omega\) is counterclockwise spatial rotation, \(C_*\) is
fixed, and the sequence is indexed by every sufficiently large integer
\(m\). In laboratory normal angle,

\[
 \rho_{K,+}=s_K\rho_+(\theta+\phi_K),\qquad
 \rho_{K,-}=\rho_-(\theta+\psi_K),\qquad
 Y_j'=\rho_{K,j}T,\quad ds_Y=\rho_{K,j}\,d\theta>0.
\]

Let \(U_j\) be the independently solved total sound-soft field on the
complete exterior of \(A_j\), with incident wave exactly
\(e^{ikd\cdot x}\), zero boundary value on the complete wall, and outgoing
scattered field in the two-dimensional Sommerfeld sense. The normal
\(\nu_j\) points from material to exterior, so
\(\nu_j(LY_j(\theta))=n(\theta)\). Define

\[
\begin{split}
 q_j&=\partial_{\nu_j}U_j,\quad
 w_j(\theta)=q_j(LY_j(\theta))/k,\quad
 W_j=(\Re w_j,\Im w_j)^T,\\
 V_j&=e^{-iKd\cdot Y_j}w_j,\\
 P_j(\tau,a)&=\int_{\partial A_j}e^{2\tau a\cdot x}
       (a\cdot\nu_j)Q(q_j)Q(q_j)^T\,ds,\qquad
 Q(v)=(\Re v,\Im v)^T,\\
 \Pi_j(\sigma,a)&=P_j(\sigma/L,a)/(k^2L)
   =\int e^{2\sigma a\cdot Y_j}(a\cdot n)W_jW_j^T\,ds_Y,\\
 D_K(\sigma,a)&=\Pi_+(\sigma,a)-\Pi_-(\sigma,a).
\end{split}                                                     \tag{3}
\]

All walls, signs, and arclengths in (3) are complete physical ones.
Demodulation is only an identity; the factors \(e^{iKd\cdot Y_j}\)
are retained wherever a complex square occurs. The accepted sequence has
strict nesting and \(P_+(0,a)=P_-(0,a)\) for every \(a\).

Put \(I=[-\pi/2,\pi/2]\), the illuminated arc. For \(\sigma>0\) and
\(a\in S^1\), define the reference signed scalars

\[
 J_j(\sigma,a)=\int_I e^{2\sigma a\cdot X_j}
                   (a\cdot n)C^2\rho_j\,d\theta,
 \qquad \Delta J=J_+-J_- .                              \tag{4}
\]

The analogous scalars with \(X_j,\rho_j\) replaced by
\(Y_j,\rho_{K,j}\) are denoted \(J_j^{\rm act}\).
For a real symmetric two-by-two matrix \(B\), set

\[
 \chi(B)=B_{11}-B_{22}+2iB_{12},\qquad
 \lambda_{\min}(B)=\frac{\operatorname{tr}B-|\chi(B)|}{2}.
                                                               \tag{5}
\]

The two encodings of \(Q(w)Q(w)^T\) are \(|w|^2\) and \(w^2\).

## 2. Accepted inputs, with their consumer scopes

No new external theorem is invoked. The following consequences are read
from the indicated native statements and proofs, including their physical
normalization and incidence-uniform scope.

**Geometry, fact_id 459d8bd60c5aab79.** All fixed finite support/radius jets
of (2) are \(O(E_K)\) perturbations of (1). At
\(\theta_\nu=\nu\pi/2\), \(\nu\in\{+1,-1\}\), put
\(r_+=1+\epsilon\), \(r_-=1\). Then

\[
 X_j(\theta_\nu)=\nu r_je,\quad
 Y_j(\theta_\nu)=\nu r_je+O(E_K),\quad
 d\cdot Y_j(\theta_\nu)=O(E_K^2).                       \tag{6}
\]

The outer longitudinal bound is in fact \(O(E_K^3)\), but (6) suffices.

**Exact positive signed model, fact_id e0460bad3d8c889a, proof §2.**
Let \(f=H_+-H_-=\epsilon h-\delta p\),
\(H_\xi=H_-+\xi f\), \(X_\xi=H_\xi n+H_\xi'T\), and
\(\rho_\xi=H_\xi+H_\xi''\), for \(0\le\xi\le1\).
The accepted tensor \(T_f\), expressed in the orthonormal basis \((n,T)\),
obeys

\[
 T_f\succeq\frac{\epsilon}{800}
                       \operatorname{diag}(C^2,C^4),\qquad
 \frac{\Delta J}{\sigma}
  =2\int_0^1\!\int_I e^{2\sigma a\cdot X_\xi}
                         \rho_\xi a^TT_fa\,d\theta\,d\xi.       \tag{7}
\]

In that proof \(T_f=C^2\operatorname{sym}(n(f n+f'T)^T)
-\operatorname{sym}(A_fT^T)\),
\(A_f(\theta)=\int_{-\pi/2}^{\theta}\cos^2u\,n(u)(f+f'')(u)du\),
and \(\operatorname{sym}(B)=(B+B^T)/2\). Thus the tensor and its
identity have exactly the signed scalars (4) as consumer. Also
\(\rho_\xi\ge3/4\). The polynomial positivity and the larger-allowed-
\(\delta\) negative certificate in e046 are not recomputed or altered.

**Actual current estimates, fact_ids 0cd40f0fda527b7d and
4a6b18fc73ef4082.** Their proofs, respectively (22)--(26) and §2.1/§2.4,
give the following on the two actual similarities (2). All arclengths in
these normalized current estimates are measured on the rescaled wall
\(Y_j\). If \(\ell_g\) is boundary arclength distance to the nearer tangency and
\(V_0=2i\min(d\cdot n,0)\), then on all illumination

\[
 |V_j-V_0|\le C\left[K^{-1}
              +N^{-1}(1+N\ell_g)^{-2}\right].           \tag{8}
\]

There is a fixed \(\lambda_0>0\) with this further property. For every
prescribed finite \(M>0\), a finite actual Airy truncation
\(V_{{\rm app},j}\) can be chosen on fixed shadow tangency charts so that

\[
 |V_{{\rm app},j}|\le C_MN^{-1}e^{-\lambda_0N\ell},\qquad
 |V_j-V_{{\rm app},j}|\le C_MK^{-M}.                    \tag{9}
\]

Here \(\ell\) is distance through shadow to its nearer tangency. To
recall the order/rate distinction in these accepted inputs, the finite
sum has terms
\(K^{-1/3-2l/3-m}b_{lm}\Psi^{(l)}(N\zeta)\);
\(\zeta<0\) on shadow and has a simple tangency zero. Each fixed
derivative of \(\Psi\) has a polynomial times a common exponential
decay bound. Reduce that exponential rate once; its finite polynomials
are then absorbed in constants depending on the finite truncation.
This gives \(\lambda_0\) before \(M\), exactly as in 0cd proof (26).
The additive remainder can have any fixed power \(K^{-M}\). There is
no uniform assertion in the truncation order.

All constants are uniform over the two reference bodies, incidence, and
the compact scale interval \([1/2,2]\). Exact similarity reduces the
actual source to frequency and incidence on those fixed bodies. Neither
(8) nor (9) asserts an independently chosen boundary density, a relative
error after cancellation, or nonvanishing of the current.

**Complete shadow upper bound, fact_id 16c7be934476f547 (A).**
Let \(a_1>0\) be the modulus of the first negative zero of the standard
Airy function \(\operatorname{Ai}\), let
\(\lambda=(\sqrt3 a_1/2)/2^{1/3}\). Here the standard Airy function
satisfies \(\operatorname{Ai}''(x)=x\operatorname{Ai}(x)\) and
\(\operatorname{Ai}(x)\sim x^{-1/4}e^{-2x^{3/2}/3}/(2\sqrt\pi)\)
as real \(x\to+\infty\). Let \(\Gamma_j\) be
\(\lambda\) times the minimum of the two integrals
\(\int \rho_{K,j}^{-2/3}ds_Y\) along the two shadow paths from tangency.
Set \(\Gamma_j=0\) on illumination. For every FIXED \(0<\eta<1\),

\[
 \int e^{2(1-\eta)N\Gamma_j}|w_j|^2ds_Y\le C_\eta K^{7/3}.
                                                               \tag{10}
\]

This applies to the entire actual current and both paths, including
their interference. Only (A), not a fixed-positive-\(t\) tightness
limit, is used for the estimates below.

**Complete norm and fixed illumination, fact_id 51d952a7eaff5c6e (2)
and proof §1.** Uniformly in this family,

\[
 \int |w_j|^2ds_Y\le M_0,\qquad
 w_j=e^{iKd\cdot Y_j}[2i\,d\cdot n+O_\mu(K^{-1})]
       \quad\text{on }d\cdot n\le-\mu<0.                \tag{11}
\]

Its coarse \(e^{-CK}\) cap lower bound is not used.

**Bounded transverse variable, fact_id 0cd40f0fda527b7d (T).** Apply it
ONCE with \(Z=2\). It supplies fixed \(S_{\rm bd}\ge5\),
\(t_{\rm bd}>0\), \(K_{\rm bd}>0\), such that on this same sequence

\[
 D_K\left(\sigma,\sqrt{1-z^2/\sigma^2}d+(z/\sigma)e\right)
  \succeq c_{\rm bd}\sigma^{-4}I_2,
 \quad S_{\rm bd}\le\sigma\le t_{\rm bd}N,\quad |z|\le2,
 \quad c_{\rm bd}=\frac{11\epsilon}{16(1+\epsilon)^4}.    \tag{12}
\]

The proof of (12) is not repeated. The new forward estimate will be
used only for \(|z|\ge1\), leaving the fixed overlap \(1\le|z|\le2\).

## 3. Uniform geometry and the comparison norm

After one preliminary threshold on the fixed sequence, choose
\(0<\rho_*\le\rho^*<\infty\) bounding all actual radii and all
interpolated reference radii above and below, and bounding the needed
finite jets. All thresholds below may be increased from this one.

The support of \(Y_j\) in direction \(a\) is denoted \(h_{K,j}(a)\).
Since \(h\ge1\), \(|p|\le16/3\), and all support perturbations are
\(O(E_K)\), we can fix

\[
 g=\epsilon/2>0,\qquad h_{K,+}(a)-h_{K,-}(a)\ge g,
 \qquad h_{K,+}(a)\ge3/4                               \tag{13}
\]

for every direction and all sufficiently large selected \(K\).

For later signed comparisons, the exact curvature-height bounds are

\[
 \rho_*(1-a\cdot n(\theta))
 \le h_{K,j}(a)-a\cdot Y_j(\theta)
 \le\rho^*(1-a\cdot n(\theta)).                         \tag{14}
\]

To prove them, let \(n(\theta_a)=a\) and take the shorter normal-angle
arc between \(\theta\) and \(\theta_a\), of length \(u\in[0,\pi]\).
The height difference is the integral of \(\rho\sin v\) along this
arc from \(v=0\) to \(v=u\). Integrating the radius bounds gives
\(\rho_*(1-\cos u)\) and \(\rho^*(1-\cos u)\); here
\(\cos u=a\cdot n(\theta)\). This proves (14) on the entire wall.

Choose a fixed sufficiently small \(0<\kappa<1/8\) as specified in
§8. For the forward region set

\[
 c=a\cdot d\ge\kappa,\quad s=a\cdot e,\quad q=|s|,
 \quad z=\sigma s,\quad x=|z|,\quad t=\sigma/N,
 \quad d_\sigma=q\sigma^{-3}+\sigma^{-4}.
\]

Define the reference and actual positive comparison quantities

\[
\begin{split}
 \mathcal R(\sigma,a)
   &=d_\sigma\sum_{j=\pm}\sum_{\nu=\pm1}e^{2\nu r_jz},\\
 \mathsf E_{j,\nu}&=e^{2\sigma a\cdot Y_j(\theta_\nu)},\qquad
 \mathcal R_K=d_\sigma\sum_{j,\nu}\mathsf E_{j,\nu}.
\end{split}                                                     \tag{15}
\]

In particular \(d_\sigma=\sigma^{-4}(1+x)\), and
\(\mathcal R\ge\sigma^{-4}\). Equation (6) gives

\[
 e^{-C\sigma E_K}\mathcal R\le\mathcal R_K
      \le e^{C\sigma E_K}\mathcal R.                    \tag{16}
\]

For any fixed \(T_0\), \(\sup_{\sigma\le T_0N}\sigma E_K\to0\).
This comparison concerns real spatial weights only.

Let \(\nu_f\) have \(\nu_fs=q\); when \(s=0\), choose \(\nu_f=1\).
Put \(b_{j,f}=a\cdot Y_j(\theta_{\nu_f})\) and
\(\mathsf E_{j,f}=e^{2\sigma b_{j,f}}\).
The points with normals \(\pm e\) are the exact transverse extrema
of every actual wall. Hence, at every boundary point,

\[
 s\,e\cdot Y_j\le s\,e\cdot Y_j(\theta_{\nu_f}).       \tag{17}
\]

For an illuminated point let \(v\in[0,\pi/2]\) be its angular
distance to the nearer endpoint of \(I\). On the corresponding half
arc,
\(d\cdot Y_j=d\cdot Y_j(\theta_\nu)
-\int_0^v\rho_{K,j}(\theta_\nu-\nu u)\cos u\,du\).
Using (6), (17), and \(\sin v\ge2v/\pi\), we obtain

\[
 a\cdot Y_j\le b_{j,f}+CE_K^2-(2\kappa\rho_*/\pi)v.
                                                               \tag{18}
\]

Also \(|a\cdot n|\le q+v\), \(|V_0|=2\sin v\le2v\),
and \(\ell_g\ge\rho_*v\). Thus, for a fixed \(a_\kappa>0\),
uniformly on the ENTIRE illuminated arc and \(\sigma\le T_0N\),

\[
 e^{2\sigma a\cdot Y_j}\le C\mathsf E_{j,f}e^{-a_\kappa\sigma v},
 \quad |a\cdot n|\le q+v,\quad |V_0|\le2v.             \tag{19}
\]

Here \(\sigma E_K^2=o(1)\) was absorbed in a uniform constant.
For a shadow point, follow its nearer shadow arclength path, of length
\(\ell\), from endpoint \(\theta_\nu\). The longitudinal displacement
has absolute value at most \(\ell\). Equations (6) and (17) yield

\[
 a\cdot Y_j\le b_{j,f}+CE_K^2+\ell.                    \tag{20}
\]

Both (19) and (20) use the favorable transverse extremum to avoid any
uncontrolled factor \(e^{C|z|}\). They cover both endpoints; they do not
identify the actual optical phases at the two endpoints.

## 4. The new weighted positive-model margin

Define the nonnegative quantity

\[
 \mathcal W=\sigma\int_0^1\!\int_I e^{2\sigma a\cdot X_\xi}
 \rho_\xi\{C^2(a\cdot n)^2+C^4(a\cdot T)^2\}\,d\theta\,d\xi.
                                                               \tag{21}
\]

We prove the uniform estimate

\[
 \mathcal W\ge b_\kappa\mathcal R\quad
 (\sigma\ge4,\ c\ge\kappa),\qquad b_\kappa>0.          \tag{22}
\]

Take only the favorable illuminated segment
\(\theta=\theta_{\nu_f}-\nu_fv\),
\(1/\sigma\le v\le2/\sigma\). At its endpoint
\(X_\xi(\theta_{\nu_f})=\nu_f(1+\xi\epsilon)e\); this follows from
the exact endpoint values and first derivatives of the supports in (1).
The height along this segment is at least
\((1+\xi\epsilon)q-\rho^*v\). Consequently

\[
 e^{2\sigma a\cdot X_\xi}\ge
       e^{-4\rho^*}e^{2(1+\xi\epsilon)x}.              \tag{23}
\]

On the same segment the quadratic expression in braces in (21) is

\[
 F=\sin^2v\{(q\cos v-c\sin v)^2
                       +\sin^2v(c\cos v+q\sin v)^2\}. \tag{24}
\]

There is no division by the signed normal factor. The two expressions
inside the squared norm arise from applying

\[
 \begin{pmatrix}\cos v&-1\\ \sin^2v&\cos v\end{pmatrix}
 \quad\text{to}\quad \begin{pmatrix}q\\c\sin v\end{pmatrix}.
\]

This matrix has determinant one and Frobenius norm at most \(\sqrt3<2\).
Its smallest singular value is therefore at least \(1/2\). Since
\(v\le1/2\) and \(\sin v\ge v/2\),

\[
 F\ge\frac14\sin^2v(q^2+c^2\sin^2v)
   \ge\frac{q^2v^2}{16}+\frac{\kappa^2v^4}{64}.        \tag{25}
\]

Multiply (23)--(25) by \(\sigma\rho_*\) and integrate over the
segment, whose length is \(1/\sigma\). With
\(B_\kappa=\rho_*\kappa^2e^{-4\rho^*}/64>0\), this gives

\[
 \mathcal W\ge B_\kappa\sigma^{-4}(1+x^2)
                         \int_0^1 e^{2(1+\xi\epsilon)x}d\xi.
                                                               \tag{26}
\]

For \(y\ge0\), \((1-e^{-y})/y\ge1/(1+y)\), with continuous
interpretation at zero; this follows from \(e^y\ge1+y\). Hence

\[
 \int_0^1e^{2(1+\xi\epsilon)x}d\xi
      \ge\frac{e^{2r_+x}}{1+2\epsilon x}.
\]

As \(2\epsilon\le1\),
\((1+x^2)/[(1+2\epsilon x)(1+x)]\ge1/2\).
On the other hand \(\mathcal R\le4e^{2r_+x}\sigma^{-4}(1+x)\).
Equation (22) follows with \(b_\kappa=B_\kappa/8\).

Now (7) gives the COMPLETE signed margin

\[
 2\Delta J\ge\frac\epsilon{200}\mathcal W
       \ge m_\kappa\mathcal R,\qquad
 m_\kappa=\epsilon b_\kappa/200>0.                     \tag{27}
\]

The interpolation in \(\xi\) is essential in (26); replacing it by a
fixed-weight lower bound would discard the large-\(|z|\) endpoint mass.
Both signed endpoints and both bodies already occur in the exact identity
(7). Only its nonnegative tensor integral was restricted in proving (22).

## 5. Entire illuminated arc: actual source error at scale 1/sigma

Use the positive measure

\[
 d\mu_j=e^{2\sigma a\cdot Y_j}|a\cdot n|ds_Y.
\]

On illumination write \(\mathfrak r_j=V_j-V_0\). Both square errors
are bounded pointwise by the same expression:

\[
 \big||V_j|^2-|V_0|^2\big|,
 \ |V_j^2-V_0^2|
       \le2|V_0||\mathfrak r_j|+|\mathfrak r_j|^2.      \tag{28}
\]

From (8), (19), and uniform arclength/angular comparability, the integral
of (28) over each complete illuminated arc, divided by
\(C\mathsf E_{j,f}\), is bounded by the sum of the following four
integrals, with \(a_\kappa\) fixed:

\[
\begin{split}
 A_1&=K^{-1}\int_0^\infty e^{-a_\kappa\sigma v}(q+v)v\,dv,\\
 A_2&=N^{-1}\int_0^\infty e^{-a_\kappa\sigma v}
                          (q+v)v(1+Nv)^{-2}\,dv,\\
 A_3&=K^{-2}\int_0^\infty e^{-a_\kappa\sigma v}(q+v)\,dv,\\
 A_4&=N^{-2}\int_0^\infty e^{-a_\kappa\sigma v}
                          (q+v)(1+Nv)^{-4}\,dv.
\end{split}                                                     \tag{29}
\]

The upper endpoint was extended to infinity only after taking positive
absolute bounds. The square of the sum in (8) was bounded by twice the
sum of squares, so no missing mixed source term is being omitted.

Direct exponential integration gives

\[
 A_1\le C K^{-1}(q\sigma^{-2}+\sigma^{-3}),\qquad
 A_3\le C K^{-2}(q\sigma^{-1}+\sigma^{-2}).             \tag{30}
\]

For \(0<t=\sigma/N\le1\), put \(u=Nv\) in \(A_2\).
The integral of \(e^{-a_\kappa tu}u/(1+u)^2\) is bounded by
\(C\log(2+1/t)\): split at \(u=1\) and \(u=1/t\), use \(1/u\)
in the middle and the substitution \(y=tu\) in the tail.
The integral with \(u^2/(1+u)^2\) is at most \(C/t\). Therefore

\[
 A_2\le C[qN^{-3}\log(2+1/t)+N^{-4}/t],\qquad
 A_4\le C(qN^{-3}+N^{-4}).                              \tag{31}
\]

The last estimate uses the finite integrals of \((1+u)^{-4}\) and
\(u(1+u)^{-4}\). Since \(d_\sigma=\sigma^{-4}(1+x)\) and
\(x=q\sigma\), (30)--(31) give, respectively,

\[
\begin{array}{c|c}
 \text{term}&\text{bound after division by }d_\sigma\\ \hline
 A_1&C\sigma/K\\
 A_2&C[t^3\log(2+1/t)+t^3]\\
 A_3&C(\sigma/K)^2\\
 A_4&C(t^3+t^4).
\end{array}                                                     \tag{32}
\]

For example \(qN^{-3}/d_\sigma=t^3x/(1+x)\), and
\((N^{-4}/t)/d_\sigma=t^3/(1+x)\). These are uniform also when
\(q\) or \(x\) varies with \(K\).

Define \(b(t)=t^3\log(2+1/t)+t^4\). If

\[
 \mathcal E_{\rm ill}=
  \sum_j\int_I(2|V_0||\mathfrak r_j|+|\mathfrak r_j|^2)d\mu_j,
\]

then (16), (29)--(32) imply, for \(1\le\sigma\le T_0N\) and
\(T_0\le1\),

\[
 \mathcal E_{\rm ill}/\mathcal R
    \le C_\kappa b(t)+C_\kappa[\sigma/K+(\sigma/K)^2].  \tag{33}
\]

The bounded factor from (16) has been included in \(C_\kappa\).
The integration in (29) retains the full \(1/\sigma\) illuminated
scale, including the part outside every \(D\log K/N\) strip.

## 6. Entire shadow: fixed high order near the endpoints and full tail

For the actual geometry, each path action is at least
\(\lambda(\rho^*)^{-2/3}\) times its arclength. Thus

\[
 \Gamma_j\ge\gamma_0\ell,\qquad
 \gamma_0=\lambda(\rho^*)^{-2/3}>0.                     \tag{34}
\]

This uses both paths: the smaller action is still at least
\(\gamma_0\) times the shorter arclength. Fix \(\eta=1/2\), then choose

\[
 0<T_0\le\min(1,\gamma_0/4,\lambda_0/4),\quad
 \alpha=(1-\eta)\gamma_0-T_0>0.
\]

Next choose a fixed \(D>0\) with \(2\alpha D\ge8\), and finally a
fixed finite \(M>T_0D+3\). These choices precede \(S,t_*,K\).
Put \(\ell_0=D\log K/N\). At large \(K\), the two shadow pieces
with \(\ell\le\ell_0\) lie within the fixed charts of (9).

For the ENTIRE farther shadow, (10), (20), and (34) give

\[
\begin{split}
 \int_{\ell>\ell_0}e^{2\sigma a\cdot Y_j}
               |a\cdot n|\,|w_j|^2ds_Y
 &\le C\mathsf E_{j,f}K^{7/3-2\alpha D},\\
 \frac{1}{\mathsf E_{j,f}d_\sigma}
 \int_{\ell>\ell_0}e^{2\sigma a\cdot Y_j}
               |a\cdot n|\,|w_j|^2ds_Y
 &\le C K^{11/3-2\alpha D}\le C K^{-13/3}.             \tag{35}
\end{split}
\]

Indeed \(d_\sigma^{-1}\le\sigma^4\le T_0^4N^4\), which explains
the exponent \(11/3=7/3+4/3\). No angular restriction is placed on
this farther shadow, and the switching of the minimizing path in
\(\Gamma_j\) causes no omitted interval.

Define the shadow comparison current by

\[
 w_{{\rm app},j}=e^{iKd\cdot Y_j}V_{{\rm app},j}
       \quad(\ell\le\ell_0),\qquad
 w_{{\rm app},j}=0\quad(\ell>\ell_0).                 \tag{36}
\]

No PDE property is assigned to (36). Near either endpoint,
\(|a\cdot n|\le q+C\ell\). Equations (9), (20), and
\(T_0\le\lambda_0/4\) show that

\[
 \mathsf A_j:=\|w_{{\rm app},j}\|_{L^2(d\mu_j;\,\mathrm{shadow})}^2
   \le C\mathsf E_{j,f}(qN^{-3}+N^{-4}).                \tag{37}
\]

This follows by integrating
\(N^{-2}(q+C\ell)e^{-2(\lambda_0-T_0)N\ell}\) from zero to
infinity on each of the two endpoint pieces.

Let \(r_j^{\rm sh}=w_j-w_{{\rm app},j}\) on shadow. On the near
part, its pointwise bound is \(C_MK^{-M}\). Using (20) and
\(e^{2\sigma\ell_0}\le K^{2T_0D}\), its squared positive norm obeys

\[
 \frac{\|r_j^{\rm sh}\|_{L^2(d\mu_j;\,\ell\le\ell_0)}^2}
      {\mathsf E_{j,f}d_\sigma}
   \le C_MK^{-2M+2T_0D+4/3}\le C_MK^{-14/3}.          \tag{38}
\]

The last power may be weakened to the displayed exponent because
\(M>T_0D+3\). The length and \(|a\cdot n|\) were bounded above
by fixed constants. On the far part \(r_j^{\rm sh}=w_j\), so (35)
and (38) give

\[
 \mathsf B_j:=\|r_j^{\rm sh}\|_{L^2(d\mu_j;\,\mathrm{shadow})}^2,
 \qquad \mathsf B_j/(\mathsf E_{j,f}d_\sigma)\le C_MK^{-13/3}.  \tag{39}
\]

The squared remainder in (39) is not misidentified with a linear
pressure error. Cauchy--Schwarz gives, for either square encoding,

\[
 \int\big||w_j|^2-|w_{{\rm app},j}|^2\big|d\mu_j,
 \quad\int|w_j^2-w_{{\rm app},j}^2|d\mu_j
       \le2\sqrt{\mathsf A_j\mathsf B_j}+\mathsf B_j.    \tag{40}
\]

By (37), \(\mathsf A_j/(\mathsf E_{j,f}d_\sigma)\le C(t^3+t^4)\),
which is bounded on \(0<t\le T_0\). Thus the normalized right-hand
side of (40) is \(O(K^{-13/6})+O(K^{-13/3})=O(K^{-2})\).
In particular the COMPLETE shadow mass satisfies

\[
 \mathcal E_{\rm sh}:=\sum_j\int_{\rm shadow}|w_j|^2d\mu_j,
 \qquad \mathcal E_{\rm sh}/\mathcal R
                \le C_\kappa(t^3+t^4)+C_\kappa K^{-2}. \tag{41}
\]

All signed shadow trace and \(\chi\) terms are bounded by this positive
mass. This includes inner contributions, negative outer contributions,
and nonoscillating products between the two physical propagation paths.
No shadow lower bound or relative phase estimate has been assumed.

## 7. Original-phase chi, scalar root transport, and the relative estimate

The illuminated GO complex square for body \(j\), with its original
phase, is

\[
 \mathcal C_j=-4\int_I e^{2\sigma a\cdot Y_j}(a\cdot n)
                   C^2\rho_{K,j}e^{2iKd\cdot Y_j}\,d\theta.
                                                               \tag{42}
\]

Choose fixed smooth endpoint cutoffs supported in
\(0\le v<2v_0<\pi/4\), equal to one for \(v\le v_0\).
Complete them by a middle cutoff on \(I\). These cutoffs are fixed
before any asymptotic parameters. At each endpoint put \(u=\sigma v\).
After division by \(\mathsf E_{j,f}d_\sigma\), the amplitude including
the positive change-of-variable factor \(dv=du/\sigma\) is

\[
 A(u)=-4\frac{\sigma^3}{1+q\sigma}
  e^{2\sigma(a\cdot Y_j(v)-b_{j,f})}
       (a\cdot n(v))\sin^2v\,\rho_{K,j}(v)\zeta(v),
 \qquad v=u/\sigma,                                    \tag{43}
\]

where \(\zeta\) is the chosen endpoint cutoff. The same formula applies
to the lower endpoint after using positive \(dv\) in the integral.
Equations (18)--(19), \(|a\cdot n|\le q+v\), and
\(\sin v\le v\) give

\[
 |A(u)|\le C_\kappa(1+u)^3e^{-a_\kappa u}.
\]

The derivative of the exponential in (43) with respect to \(u\) is
its value times \(2a\cdot\partial_vY_j\), a bounded factor. Also
\(|\partial_u(a\cdot n)|\le C/\sigma\),
\(|\partial_u\sin^2v|\le2u/\sigma^2\), and the radius and cutoff
derivatives have factors \(1/\sigma\). It follows term by term from
(43) that

\[
 \int_0^\infty(|A(u)|+|A'(u)|)du\le C_\kappa.           \tag{44}
\]

For example the undifferentiated polynomial factor is bounded by
\(C u^2(q\sigma+u)/(1+q\sigma)\); its differentiated factors are
bounded by polynomials of degree at most three with the same
exponential envelope. This proves (44) uniformly as \(q\sigma\) grows.

The phase is the EXACT \(\varphi(u)=2Kd\cdot Y_j(v)\). On the chosen
endpoint chart,

\[
 |\varphi'(u)|\ge c_0K/\sigma,\qquad
 |\varphi''(u)|\le C_0K/\sigma^2.                       \tag{45}
\]

Indeed \(\partial_v(d\cdot Y_j)=-\rho_{K,j}\cos v\) on each
illuminated endpoint chart, and \(\cos v\) has a fixed positive lower
bound. Finite geometric derivatives give the second inequality.
The amplitude vanishes at \(u=0\), due to \(\sin^2v\), and at its
other endpoint, due to the cutoff. One integration by parts using
\(1/(i\varphi')\), followed by (44)--(45), proves

\[
 \left|\int A(u)e^{i\varphi(u)}du\right|
  \le C_\kappa(\sigma/K+1/K)\le C_\kappa\sigma/K.
                                                               \tag{46}
\]

On the middle illuminated portion, (18) gives directly an absolute
bound \(C\mathsf E_{j,f}e^{-a_\kappa v_0\sigma}\). Dividing by
\(\mathsf E_{j,f}d_\sigma\) costs at most \(\sigma^4\). Therefore
there exists a nonincreasing function tending to zero,

\[
 \omega_\kappa(S)=C_\kappa\sup_{y\ge S}
                           y^4e^{-a_\kappa v_0y},
\]

such that, for \(\sigma\ge S\ge1\),

\[
 \sum_j|\mathcal C_j|/\mathcal R
       \le C_\kappa\sigma/K+\omega_\kappa(S).          \tag{47}
\]

This treatment allows the original phase to have a stationary point in
the middle. It does not make an oscillatory assertion about the full
shadow current, whose \(\chi\) was controlled absolutely in (41).

It remains to move the scalar GO integrals from actual to reference
geometry. The normal, \(C\), and angular interval are unchanged in
the laboratory coordinates. Uniform \(O(E_K)\) differences of positions
and radii give, by the mean-value formula for the exponential,

\[
 |J_j^{\rm act}-J_j|
 \le C(1+\sigma)E_Ke^{C\sigma E_K}
       \int_I e^{2\sigma a\cdot X_j}|a\cdot n|C^2d\theta.
                                                               \tag{48}
\]

The reference version of (19) has zero longitudinal endpoint error.
Its absolute integral in (48) is at most
\(C_\kappa e^{2r_j|z|}(q\sigma^{-3}+\sigma^{-4})\), by integrating
\(e^{-a_\kappa\sigma v}(q+v)v^2\). Consequently

\[
 \sum_j|J_j^{\rm act}-J_j|/\mathcal R
       \le C_\kappa(1+\sigma)E_Ke^{C\sigma E_K}.        \tag{49}
\]

No approximation to \(e^{iKd\cdot Y_j}\) is involved in (48)--(49).
In particular \(KE_K=O(\log K)\) has never been treated as small.

Write \(\mathcal E=\mathcal E_{\rm ill}+\mathcal E_{\rm sh}\).
By (28), (41), and the signed definitions (3),

\[
\begin{split}
 |\operatorname{tr}D_K-4(J_+^{\rm act}-J_-^{\rm act})|
       &\le\mathcal E,\\
 |\chi(D_K)-(\mathcal C_+-\mathcal C_-)|&\le\mathcal E.
\end{split}                                                     \tag{50}
\]

The operator norm of a real symmetric matrix is at most half the sum
of the absolute trace and the modulus of \(\chi\). Combining
(33), (41), (47), (49), and (50) proves the required NEW full-matrix
relative estimate:

\[
 \boxed{\quad
 \frac{\|D_K(\sigma,a)-2\Delta J(\sigma,a)I_2\|}
      {\mathcal R(\sigma,a)}
  \le C_\kappa b(\sigma/N)+\omega_\kappa(S)+r_\kappa(K),
 \quad S\le\sigma\le T_0N,\quad c\ge\kappa,\quad |z|\ge1.
 \quad}                                                        \tag{51}
\]

Here \(S\ge4\). There is a single preliminary threshold \(K_0\),
independent of \(S\), for which (51) holds for every selected
\(K\ge K_0\) and every indicated \(\sigma,a\). All geometric
perturbation bounds used above were taken uniformly over
\(\sigma\le T_0N\), and the truncation and cutoff thresholds depend
only on the already fixed choices. The function \(r_\kappa(K)\to0\)
can be chosen to be a fixed constant times

\[
 \frac{T_0N}{K}+\left(\frac{T_0N}{K}\right)^2+K^{-2}
       +(1+T_0N)E_Ke^{CT_0NE_K}.                       \tag{52}
\]

All constants in (51)--(52) were fixed by the geometry, \(\kappa\),
and the preliminary \(T_0,D,M\). They do not depend on the eventual
\(t_*\), on \(S\), or on \(\sigma,a,K\). In fact the estimates before
(51) also make sense for bounded \(z\); the new assertion is restricted
as shown so that (12) is used directly in its paid range.

Since \(b(t)\to0\) as \(t\downarrow0\), (51) is an absorbable
small-\(t\) error. It is not claimed to be \(o_K(1)\) at a fixed
positive \(t\). This distinction preserves the actual Fock correction
at the upper endpoint \(\sigma=t_*N\).

## 8. Transverse directions: a fixed illuminated real-phase Gram

We now make the earlier choice of \(\kappa\) precise without reference
to the forward constants. Put
\(g_0=\min(\epsilon/8,\rho_*/8)>0\).
Choose \(0<\kappa<1/8\) so small that

\[
\begin{split}
 (1+\epsilon)\sqrt{1-4\kappa^2}-1-(16/3)\delta&\ge4g_0,\\
 \rho_*-\rho^*(1-\sqrt{1-4\kappa^2})&\ge4g_0.
\end{split}                                                     \tag{53}
\]

Such a positive choice exists: at \(\kappa=0\) the first left-hand
side is at least \(\epsilon(1-1/7500)>\epsilon/2\), and the
second is \(\rho_*\), whereas \(4g_0\le\epsilon/2,\rho_*/2\).
Fix it once, and use this value in §§3--7.

Suppose \(|c|=|a\cdot d|\le2\kappa\). Then
\(q=|a\cdot e|\ge\sqrt{1-4\kappa^2}>0\). Choose
\(\nu_f\) by \(\nu_fs=q\) and let
\(b_f=a\cdot Y_+(\theta_{\nu_f})\). From (6),

\[
 b_f\ge(1+\epsilon)q-CE_K,\qquad
 h_{K,-}(a)\le1+(16/3)\delta+CE_K.                     \tag{54}
\]

For the entire negative outer wall, (14) yields height at most
\(h_{K,+}(a)-\rho_*\), while (14) applied at
\(\theta_{\nu_f}\) gives
\(h_{K,+}(a)-b_f\le\rho^*(1-q)\). By (53)--(54), at one
uniform threshold,

\[
 h_{K,-}(a)\le b_f-g_0,\qquad
 \sup_{a\cdot n\le0}a\cdot Y_+\le b_f-g_0,
 \qquad b_f\ge3/4.                                    \tag{55}
\]

These are inequalities for whole walls, not selected pieces.

Choose a fixed \(v_b>0\) so small that \(3v_b/2<1/4\) and

\[
 \rho^*\{2\kappa(3v_b/2)+(3v_b/2)^2/2\}\le g_0/4.
                                                               \tag{56}
\]

Choose a nonzero fixed smooth \(0\le\zeta_b\le1\), supported in
\((v_b/2,3v_b/2)\). On the favorable illuminated chart
\(\theta=\theta_{\nu_f}-\nu_fv\), its support has

\[
 d\cdot n=-\sin v\le-\mu_b<0,\quad
 a\cdot n=q\cos v-c\sin v\ge1/2,
 \quad a\cdot Y_+\ge b_f-g_0/4.                       \tag{57}
\]

Here \(\mu_b=\sin(v_b/2)\). The normal bound follows from
\(q\ge\sqrt{1-4\kappa^2}\), \(|c|\le2\kappa<1/4\), and
\(v<1/4\). For the height bound, direct differentiation gives

\[
 a\cdot[Y_+(v)-Y_+(0)]
       =-\int_0^v\rho_{K,+}(u)(c\cos u+q\sin u)du
       \ge-\rho^*(2\kappa v+v^2/2),
\]

so (56) applies even when \(c\) is negative.

Define the ACTUAL unweighted matrix

\[
 B_{K,\nu_f}=\int\zeta_b(v)W_+(v)W_+(v)^Tds_Y.
\]

By (11), with its original phase, its trace is

\[
 \operatorname{tr}B_{K,\nu_f}
   =4\int\zeta_b(v)\sin^2v\,\rho_{K,+}(v)dv+O(K^{-1})
   \ge T_b-O(K^{-1}),
\quad
 T_b=4\rho_*\sin^2(v_b/2)\int\zeta_b(v)dv>0.          \tag{58}
\]

The leading \(\chi\) is the same integral with a minus sign and
the factor \(e^{2iKd\cdot Y_+(v)}\). Its amplitude and first
derivative have fixed bounds. The exact phase derivative has magnitude
\(2K\rho_{K,+}\cos v\ge K\rho_*\), and its second derivative is
\(O(K)\). Integration by parts, with the compact cutoff, bounds
this leading \(\chi\) by \(C/K\). The actual GO error in (11)
also contributes \(O(K^{-1})\) to both encodings. After one threshold,

\[
 B_{K,\nu_f}\succeq b_T I_2,\qquad b_T=T_b/4>0.        \tag{59}
\]

There are only two cutoffs, for the two endpoint choices; their uniform
constants contain no dependence on \(\sigma\), \(a\), or a real phase
vector. In particular this Gram has constant size, not \(N^{-3}\).

Use (57), (59) for the positive outer contribution. Drop other positive
outer terms and favorable inner negative terms. Bound the ENTIRE inner
wall and the ENTIRE negative outer wall by (11) and (55). This gives

\[
 D_K(\sigma,a)\succeq e^{2\sigma(b_f-g_0/4)}
       [b_T/2-2M_0e^{-3\sigma g_0/2}]I_2,
       \qquad |c|\le2\kappa.                          \tag{60}
\]

All signs have now been accounted for. Since \(b_f-g_0/4>0\), choose
a fixed \(S_T\ge1\) so that the bracket is at least \(b_T/4\) for
\(\sigma\ge S_T\). Then, at the same uniform geometric/source
threshold,

\[
 D_K(\sigma,a)\succeq (b_T/4)\sigma^{-4}I_2,
             \quad \sigma\ge S_T,\quad |c|\le2\kappa. \tag{61}
\]

Only \(\sigma\ge1\) and the fact that the exponential in (60) is
at least one were used in the last weakening. No inequality comparing
a fixed exponential in \(\sigma\) with a shrinking \(N^{-3}\) was used.

## 9. Backward directions, including the stationary case a=-d

Suppose \(c\le-\kappa\). Fix

\[
 r_b=\min(g/4,\rho_*/16,\rho_*\kappa^2/128,1/8)>0.
                                                               \tag{62}
\]

Let \(n(\theta_a)=a\). Choose a fixed
\(0<v_B\le\min(\kappa/4,1/4,\sqrt{r_b/\rho^*})\), and a
nonzero smooth \(0\le\zeta_B\le1\) supported in \((-v_B,v_B)\).
Use the translated normal-angle cutoff
\(\zeta_a(\theta)=\zeta_B(\theta-\theta_a)\) in its local chart.
On its support, (14) and the choice of \(v_B\) give

\[
 a\cdot Y_+\ge h_{K,+}(a)-r_b,\quad a\cdot n\ge1/2,
 \quad d\cdot n\le-\kappa/2.                          \tag{63}
\]

For the last inequality use
\(|n-a|\le|\theta-\theta_a|\le v_B\le\kappa/4\).
The cutoff length has a fixed positive lower bound in arclength.
Consequently the actual GO formula (11) gives, for
\(B_a=\int\zeta_a W_+W_+^Tds_Y\),

\[
 \operatorname{tr}B_a\ge T_B-O_\kappa(K^{-1}),\qquad
 T_B=\kappa^2\rho_*\int\zeta_B(v)dv>0.                \tag{64}
\]

The leading complex square is

\[
 \int A_a(\ell)e^{2iKf_a(\ell)}d\ell,\qquad
 A_a=-4\zeta_a(d\cdot n)^2,\quad f_a=d\cdot Y_+,
\]

where \(\ell\) is rescaled arclength along the cap. Its amplitude
has uniformly bounded supremum and first-derivative \(L^1\) norm.
The exact phase satisfies

\[
 f_a''=-\rho_{K,+}^{-1}d\cdot n
                  \ge\kappa/(2\rho^*)>0.              \tag{65}
\]

This follows from \(Y_\ell=T\) and \(T_\ell=-n/\rho\).
It expressly permits \(f_a'=0\), including at \(a=-d\).

For completeness, put \(h_K=K^{-1/2}\). Since \(f_a'\) is strictly
increasing, the subset \(|f_a'|\le h_K\) has length at most
\(2h_K/ (\kappa/(2\rho^*))\); its integral is \(O(K^{-1/2})\).
On the at most two complementary intervals, integrate by parts with
\(1/(2iK f_a')\). The boundary and amplitude-derivative terms are
\(O((Kh_K)^{-1})\). The remaining term has the same bound because
monotonicity gives
\(\int f_a''/|f_a'|^2d\ell\le2/h_K\) on those intervals.
Thus the leading \(\chi\) is \(O(K^{-1/2})\), uniformly in \(a\).
The error from the actual current in (11) is \(O(K^{-1})\).
Equations (5), (64) now yield, at one uniform threshold,

\[
 B_a\succeq b_BI_2,\qquad b_B=T_B/4>0.                 \tag{66}
\]

The whole inner wall lies below \(h_{K,+}(a)-g\) by (13), and the
whole negative outer wall lies below \(h_{K,+}(a)-\rho_*\) by (14).
By (62) both heights are at most \(h_{K,+}(a)-4r_b\). Using (11),
(63), and (66) gives the complete signed bound

\[
 D_K(\sigma,a)\succeq e^{2\sigma(h_{K,+}(a)-r_b)}
             [b_B/2-2M_0e^{-6\sigma r_b}]I_2,
                 \qquad c\le-\kappa.                 \tag{67}
\]

Since \(h_{K,+}(a)\ge3/4\) and \(r_b\le1/8\), the exponential
is at least one. Choose a fixed \(S_B\ge1\) so that the bracket is
at least \(b_B/4\) for \(\sigma\ge S_B\). Then

\[
 D_K(\sigma,a)\succeq(b_B/4)\sigma^{-4}I_2,
              \quad \sigma\ge S_B,\quad c\le-\kappa.  \tag{68}
\]

The matrix Gram was established before extracting the least weight on
the cap. No cap or threshold was chosen separately for a real phase.

## 11. Constant order, finite overlaps, and proof of (69)

First fix the physical objects and the entire 459d sequence. Then fix
the uniform geometric bounds, \(g,g_0,\kappa\), and all cutoffs in
§§7--9. In particular (53) is imposed before the forward constants
are evaluated. Equations (22), (27) determine the positive fixed
model margin \(m_\kappa\).

Use the actual-source constants in §2. Fix \(\eta=1/2\) and the
preliminary \(T_0\) in §6, then \(D\), then \(M\). All constants
\(C_\kappa,\omega_\kappa,r_\kappa\) in (51) are now fixed.
Use (12) with \(Z=2\), keeping its fixed constants.

Let \(t_c(r_+)=\lambda r_+^{-2/3}>0\), with \(\lambda\) from §2.
Choose one fixed

\[
 0<t_*\le\min(T_0,t_{\rm bd},t_c(r_+)/2)
 \quad\text{such that}\quad C_\kappa b(t_*)\le m_\kappa/8.
                                                               \tag{70}
\]

This is possible because \(b(t)\to0\). It controls all smaller
positive \(t\), since
\(b'(t)=t^2[3\log(2+1/t)-1/(2t+1)+4t]>0\).
Next choose a fixed

\[
 S_*\ge\max(4,S_{\rm bd},S_T,S_B),\qquad
                    \omega_\kappa(S_*)\le m_\kappa/8. \tag{71}
\]

Finally choose \(K_*\) larger than the finitely many geometry, source,
cutoff and Gram thresholds already used, larger than \(K_{\rm bd}\),
and so large that for every selected \(K\ge K_*\),

\[
 r_\kappa(K)\le m_\kappa/8,\qquad t_*N\ge2S_* .        \tag{72}
\]

The assertions on all such \(K\), rather than a subsequence, follow
from the uniform estimates and the limits explicitly displayed in
(16), (35), (38), (46), (49), and (52).

For \(c\ge\kappa\) and \(|z|\ge1\), (27), (51), and (70)--(72)
give

\[
 D_K\succeq(m_\kappa-3m_\kappa/8)\mathcal R I_2
          \succeq(m_\kappa/2)\sigma^{-4}I_2.           \tag{73}
\]

For \(c\ge\kappa\), \(|z|\le2\), unit length implies
\(a=\sqrt{1-z^2/\sigma^2}d+(z/\sigma)e\); hence (12) applies.
Its overlap with (73) is the fixed interval \(1\le|z|\le2\).
The transverse and backward estimates (61) and (68) cover respectively
\(|c|\le2\kappa\) and \(c\le-\kappa\). These sectors have the
fixed overlaps \(\kappa\le c\le2\kappa\) and
\(-2\kappa\le c\le-\kappa\), and together cover all of \(S^1\).
Set

\[
 c_* =\min(m_\kappa/2,c_{\rm bd},b_T/4,b_B/4)>0.        \tag{74}
\]

Equations (12), (61), (68), and (73) prove (69) as the complete
independently adopted argument. All four estimates are matrix inequalities with uniform
constants, so the conclusion includes phase and direction sequences
depending arbitrarily on \(K\).

The requested finite overlaps with the existing weight ranges are also
fixed before the final threshold. Apply **fact_id e0460bad3d8c889a (C)**
once at the single finite upper weight \(2S_*\). Its positivity
overlaps (69) on \([S_*,2S_*]\). Apply **fact_id 842659e279146cc0** once
to the fixed compact interval \([t_*/2,t_*]\subset(0,t_c(r_+))\).
Its all-angle positivity overlaps (69) on
\([t_*N/2,t_*N]\), which lies above \(S_*\) by (72).
Increase \(K_*\) to the maximum of these TWO additional thresholds
and the earlier finite maximum. This changes none of the previously
fixed constants or roots. It uses neither a varying compact interval
nor an exchange of \(\forall S\,\exists K_S\) with a uniform quantifier.

## 12. Dependency, completeness, and evidence audit

The direct input graph for (69) is:

- **459d8bd60c5aab79:** once-chosen balanced physical sequence, finite jets,
  laboratory normals, and exact glancing positions.
- **e0460bad3d8c889a:** the exact complete signed-model tensor identity (7)
  and its fixed small-\(\delta\) margin. Its compact conclusion is used
  once more only for the explicit finite overlap.
- **0cd40f0fda527b7d:** (12) at the single fixed choice \(Z=2\), plus
  the accepted current estimates (8)--(9) in its proof §§4--5.
- **4a6b18fc73ef4082:** the same actual high-order source normalization,
  fixed-order remainder and low-order GO bound, at their precise §2 scope.
- **16c7be934476f547 (A):** full actual shadow upper norm at the ONE fixed
  value \(\eta=1/2\), including both paths.
- **51d952a7eaff5c6e (2), proof §1:** complete unweighted current norm and
  fixed illuminated GO formula with the original physical phase.
- **842659e279146cc0:** used only at the already fixed compact interval
  \([t_*/2,t_*]\) for the final overlap, never with constants sent to zero.

The following are NEW internal parts of this candidate, rather than
preexisting accepted conclusions: the weighted comparison (22)--(27);
the entire-illumination and entire-shadow estimates (33), (41);
the growing-angle original-phase and root transfer (47)--(51);
the fixed transverse illuminated Gram and complete signed comparison
(55)--(61); and the final finite uniform assembly. The backward argument
is written in full at its new \(\sigma\)-uniform scope, including its
stationary phase, rather than inferred from a fixed-positive-\(t\) result.

The helper note `literature/notes/low_airy_all_angle_feasibility.md` was
read in full and used as advice for the decomposition. Its proposed
(G), (R), and fixed-cap mechanisms have all been proved internally above;
the note is not a mathematical predecessor. The endpoint upper/inverse
fact 209e370a8eed8fc1 is not needed. No new literature result, numerical
calculation, source lower bound, or general varying-shape theorem is used.

Every error estimate used a positive measure before restoring the signed
matrix. Both encodings in (50) are controlled. The original physical
phases occur explicitly in (36), (42), (58), and §9, and have never been
replaced by reference phases. The source truncation has fixed order,
chosen after its fixed logarithmic width; its squared remainder and
cross terms are separately paid in (38)--(40). Entire negative outer and
inner-wall costs are paid in (60) and (67), not discarded as small pieces.

The two previously invalid extrapolations are avoided for stated reasons.
The illuminated \(D\log K/N\) cutoff would omit most mass when
\(\sigma\) is fixed; (29) integrates the whole illuminated arc at scale
\(1/\sigma\). A shrinking \(N^{-3}\) transverse Gram would not beat
a fixed-\(\sigma\) negative term; (59) instead has a fixed positive
eigenvalue. Neither repair changes the physical sequence.

This is one bounded auxiliary pressure result. Even if accepted later,
it would not prove the original arbitrary smooth connected-obstacle
single-plane-wave uniqueness theorem. It asserts no equality of complete
far fields, no all-weight conclusion for a single actual member, and no
critical or supercritical continuation. Those scopes remain separate.

**Current evidence status:** all accepted inputs above are native facts;
the complete new theorem remains an UNVERIFIED proof attempt after this
independent whole-manuscript adoption. No verifier turn was used or requested
in this assignment. A later native gate requires a separate assignment from
main and must retain this one whole theorem. The present bounded task ends
after the complete proof, independent audit, shared finding and report.
The original general uniqueness target remains unproved.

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

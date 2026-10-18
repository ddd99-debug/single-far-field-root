# C147 mixed support-tube/endpoint-ball front test 003

**AUTHOR_RESEARCH.** Bounded complementary helper calculation; not native independent acceptance and not an original-pair exclusion. Requested Astra / ultra; actual backend/model/effort attestation UNKNOWN. Same C147 T0=2026-10-18T17:54:43.887Z and T_stop=2026-10-19T03:54:43.887Z. No subordinate model, verification request, Goal change, or native dispatch was made.

## 1. Fixed coordinates and unchanged input

Use the actual original support point A and orthonormal frame (nu,t,l). Write a=z_n-i z_t, b=z_n+i z_t, s=z_l relative to A. The operator is

\[
L=4\partial_a\partial_b+\partial_s^2+\kappa^2.
\]

Set a0=2B*>0 and R=Rg, preserving the original chosen R<B*. The complete old ball and tube are exactly

\[
G=\{g<0\},\qquad
g=\tfrac12|a-a_0|^2+\tfrac12|b|^2+|s|^2-R^2,
\]
\[
T=\{x>0,\ u>0,\ xu>y^2\},\qquad
x=\Re a,\ u=\Re b,\ y=\Im s,
\quad r_T=y^2-xu.
\]

In particular the factors 1/2 in the null-coordinate expression for the Hermitian ball are retained. G is wholly in x>0 because a0-sqrt(2)R>0. The actual complete fields on T and G have their original open-overlap identity. No Q value or normal trace is chosen afresh.

## 2. First mixed growth domain: a fully explicit obstruction

For 0<=lambda<1 consider

\[
f_\lambda=g-\lambda r_T,\qquad
\Omega_\lambda=T\cup\{x>0,\ f_\lambda<0\}.
\tag{M1}
\]

This starts at the complete T union G. It is nested: outside T with x>0 one has r_T>=0, so increasing lambda decreases f_lambda. For lambda<1 the quadratic part of f_lambda is positive definite: the (x,u) block has eigenvalues proportional to 1+lambda and 1-lambda, and the y coefficient is 1-lambda. Thus the new piece is an actual bounded ellipsoid, not just a drawing of a path.

Direct differentiation gives the full complex symbol

\[
\Theta_\lambda=4(f_\lambda)_a(f_\lambda)_b+(f_\lambda)_s^2
=(\bar a-a_0+\lambda u)(\bar b+\lambda x)
 +(\bar s+i\lambda y)^2.
\tag{M2}
\]

It has an explicit regular characteristic cap outside the old tube and ball. Put

\[
D_\lambda=\lambda^2a_0^2+2(1-\lambda^2)R^2,
\quad
u_\lambda=\frac{-\lambda a_0-\sqrt{D_\lambda}}{1-\lambda^2}<0,
\quad x_\lambda=a_0-\lambda u_\lambda>0,
\]
\[
Y_\lambda:\quad a=x_\lambda,\ b=u_\lambda,\ s=0.
\tag{M3}
\]

The quadratic identity

\[
(1-\lambda^2)u_\lambda^2+2\lambda a_0u_\lambda=2R^2
\]

shows f_lambda(Y_lambda)=0. Also (f_lambda)_a=0, (f_lambda)_s=0, while

\[
2(f_\lambda)_b=u_\lambda+\lambda x_\lambda=-\sqrt{D_\lambda}\ne0.
\]

Hence the front is smooth there but its conormal is purely in the b direction and Theta_lambda=0. For every lambda>0,

\[
r_T(Y_\lambda)=-x_\lambda u_\lambda>0,
\qquad g(Y_\lambda)=\lambda r_T(Y_\lambda)>0.
\tag{M4}
\]

This is a specific failure of the proposed *whole-ellipsoid* noncharacteristic sweep. It does not refute another smaller front whose omitted cap has separately paid coverage.

There is also an exact PDE-alone hostile test for (M1). Let c=sqrt(2)R and

\[
V_\sigma(a,b,s)=e^{\sigma i\kappa s}
\left((a+c)^{-1}+(b+c)^{-1}\right).
\tag{M5}
\]

It solves L V_sigma=0, is holomorphic on all T union G, and has the full sharp symmetry: Cartesian conjugation exchanges a and b. But for every lambda>0 the point

\[
a=a_0+\lambda c,\quad b=-c,\quad s=0
\]

lies strictly inside the new ellipsoid, since f_lambda=-lambda^2 R^2-lambda a0 c<0, and is a genuine pole of (M5). Thus no theorem using only complete T/G holomorphy and Helmholtz can supply all of Omega_lambda. This test does not satisfy the original quartic Q-zero requirement, is not a legal CB pair, and is not an obstruction theorem for the actual physical fields. Any successful use of their extra Q/physical information must be proved explicitly.

## 3. Comparison with actual A0, A1, 015 and old leaves

The cap is outside the actual A0, not merely outside its sufficient support tube. The actual original source point A belongs to the wall, and

\[
q_A(Y_\lambda)=ab+s^2=x_\lambda u_\lambda<0.
\tag{M6}
\]

Consequently the full real incidence disk contains A strictly inside its radius. Moreover

\[
x_\lambda+u_\lambda
=\frac{a_0-\sqrt{D_\lambda}}{1+\lambda}>0,
\]

because R<B*=a0/2 implies D_lambda<a0^2 for lambda<1. The real center lies strictly on the exterior side of the supporting plane. The failure of A0 is therefore its actual disk condition, not an uncertain real-center condition.

This exclusion is stable locally. At A, the wall tangent t has

\[
\partial_{v_t}\Im q_v(Y_\lambda)|_{v=A}=-(x_\lambda-u_\lambda)\ne0.
\]

The real implicit function theorem adjusts a nearby wall source to maintain Im q=0, while Re q remains strictly negative. A full small ambient neighborhood of Y_lambda is outside A0.

The original A1={dist(Y,F)<d1} uses its unchanged compact F and chosen d1. In any fixed Cartesian origin set M1=max_F|Y|+d1. Since x_lambda and |u_lambda| tend to infinity as lambda tends to 1, |Y_lambda| tends to infinity; hence these cap points eventually lie outside A1 as well. This uses its true compact F, not a changed support apex or a smaller d1. They already lie outside the complete original G by (M4). The 015 contracted pieces lie in A0 union G, so they are excluded too.

**Leaf boundary:** the complete original leaf proof was read. It pays full ambient neighborhoods of each specified compact a-path in Re a>0 along L={(a,0,0)}. Its transverse domains are centered at (b,s)=(epsilon,0), with radius rho_C>epsilon obtained from actual seed and tube suprema and harmonic measure. It explicitly asserts no uniform neighborhood at a=0 or infinity and no Q-zero trace along the leaf. No global bound for the union of all such neighborhoods is supplied. Although u_lambda is unbounded, it would be invalid to infer exclusion from that entire unenumerated leaf atlas by treating it as bounded. For any fixed finite recorded family one can compare |u_lambda-epsilon_j| against its actual rho_j, but those inequalities have not been furnished here. Thus (M3) is proved outside A0/A1/G/015 for lambda sufficiently near 1; exclusion from the complete old zero atlas is **not** claimed. These cap points have also not been shown to lie on Q.

## 4. One geometric revision: remove the cap degeneracy explicitly

The failure in (M2) suggests replacing the symmetric ellipsoid cap by a one-sided profile in x. Fix x_L>0, for example x_L=B*, without changing R or any old domain. For epsilon>0 set

\[
h_\varepsilon=r_T-\varepsilon(x-x_L),
\qquad \widetilde\Omega_\varepsilon
=T\cup G\cup\{x>x_L,\ h_\varepsilon<0\}.
\tag{M7}
\]

The complete active face is the graph

\[
u=\frac{y^2}{x}-\varepsilon\left(1-\frac{x_L}{x}\right),
\qquad x>x_L.
\]

Its symbol is exact:

\[
\Theta_\varepsilon
=4(h_\varepsilon)_a(h_\varepsilon)_b+(h_\varepsilon)_s^2
=x(u+\varepsilon)-y^2
=-r_T+\varepsilon x
=\varepsilon x_L>0\quad\text{on }h_\varepsilon=0.
\tag{M8}
\]

Thus epsilon in [epsilon0,epsilon1], epsilon0>0, has the actual uniform symbol lower bound epsilon0*x_L on this face. This revision supplies genuinely new geometric information: its principal face has none of the null-cap points of (M1).

Its first unproved premise is now **complete input**, not this symbol. For every epsilon>0 it requests a global strip

\[
0\le r_T<\varepsilon(x-x_L)
\]

outside T, with no restrictions on Im a, Im b or Re s. G pays only its bounded portion. For an explicit family inside that strip, fix x>x_L, choose

\[
-\varepsilon(1-x_L/x)<u<0,
\quad a=x+iM,\quad b=u-i(u/x)M,\quad s=0.
\tag{M9}
\]

Then h_epsilon<0 for every real M, but

\[
q_A=u(x+M^2/x)<0.
\]

These points are outside both T and A0, and for large |M| outside the unchanged G and bounded A1. The old compact-leaf theorem supplies no automatic membership for the growing transverse b coordinate in (M9). Therefore the required full side is not supplied by the stated union.

Restricting (M7) to a compact box does not dispose of this premise. For example the end face Re a=x_R and the lateral face Im a=M0 have conormals only in the a variable, so both have zero principal symbol for 4 partial_a partial_b+partial_s^2. At their negative-b portions outside G they are not covered by T. If an actual old leaf chart or A1 chart covers one, its complete width and overlap identity must be inserted; otherwise the end face remains unpaid. Noncharacteristic s-faces would likewise need their full sides. This is the precise cap/edge information missing from a finite relay based on (M7), rather than an appeal to an unknown uniform scale.

## 5. Same-Q test and exact remaining arrow

For the original fixed-t 017 path, still denoting its quartic root by x(B), the null coordinates are

\[
a(B)=x(B)-r+B,\quad b(B)=x(B)-r-B,\quad s(B)=0.
\]

Where X=Re a(B)>x_L and U=Re b(B)<0, its required modified-front parameter is explicitly

\[
\varepsilon_{\rm req}(B)=-\frac{XU}{X-x_L}>0.
\tag{M10}
\]

This is a geometric intersection calculation only. No complete field has been constructed at that parameter by (M7). If a finite cap/side certificate eventually pays such a new neighborhood, its Q chart must have a relative-open overlap with the original zero component through the original continued algebraic branch. Neither the field on a remote support leaf nor the fact that the terminal point lies on Q gives that overlap automatically.

**Result:** the mixed ellipsoid sweep (M1) has a specific regular characteristic cap, with strict actual A0 exclusion and eventual A1 exclusion. Its revised principal face (M7) has the uniform noncharacteristic symbol (M8), but the complete transverse and end-side inputs are unproved. No same-Q point beyond the full original zero atlas, finite middle transport, actual correction budget, T_QN conclusion, or original-pair exclusion is obtained. The first remaining arrow for this revised scheme is a finite, actually covered collection of caps and side strips for (M7), attached to the original same-Q component and compared with every old labeled chart.

## 6. Reading and scope ledger

The six C147 inputs and the exact original-domain/017 dependencies were already read for HELPER_INPUT_AUDIT_001.md; they were not revalidated. Additional targeted reads for this task:

- `continuation_146/activations/20261018T142126Z/inputs/prior/C145_COMPLETE_PROOF.md`, complete support-leaf check and section 5 of derivation 021.
- `continuation_146/activations/20261018T142126Z/inputs/prior/C145_SCOPE_021.md`, complete scope correction.
- `continuation_146/activations/20261018T142126Z/native/generation/results/c146/review_004/dependencies/COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md`, complete proof and bounds.
- `continuation_147/activations/20261018T175443Z/native/generation/data/c147.refs/literature/Persson_1981.txt`, introduction and start of section 2 only, to confirm scope; no new external theorem is invoked in (M1)-(M10).

All paths above are relative to `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/`. Formulae (M1)-(M10) are direct symbolic calculations, not numerical certification. No old radius, physical quantifier, source, root label, incident coefficient, hidden-fluid region or resonance kernel has been removed or modified.

# closurebudget R4 — complete frozen-path inverse author packet

execution_backend: PHAROS. AUTHOR_RESEARCH / UNVERIFIED.
No native gate or exact-pair claim. One whole mathematical object.

<!-- BEGIN S.md -->

# Complete inverse and modal-load budget on the frozen compensated phase path

execution_backend: PHAROS. Worker closurebudget, continuation R4.
AUTHOR_RESEARCH / UNVERIFIED. One whole result and proof; no native gate.

## 1. The physical object and the distinction being resolved

Fix the preassigned k>0, d in S², and p(x)=exp(ik d·x), with coefficient
exactly one. Freeze the ONE first-H output (D,B#) of native
fact ac6edaca56e3ddfa, with its actual finite even n, positive h, routes,
rounded junctions, source rows, three cavity modes, original six numerical
knobs u_h, and complete physical fields. No parameter is selected again.
Put t=h³exp(-mu_ch/h)>0. The first-H outer motion did not change D.
All three connectedness conditions defining a legal CB material, every
fluid component, and every complete wall are retained.

The master observation is the complete FF4 H²(S²) norm together with
H² on 50/k<|x|<52/k; Yplus uses 46/k<|x|<54/k. Ambient motions are
supported inside 44/k; the full outgoing weak form is closed at 45/k.
FF4 means w(r omega)=exp(ikr)F_w(omega)/(4pi r)+O(r^-2).
Ordinary far-field columns below equal FF4 columns divided by 4pi.

Let P compactly contained in P+ be an exposed annular phase patch,
separated from all mouths, rounding, routes, cavity and tuning supports.
The actual wall there is the housing wall. Let N be a fixed ambient
collar of P+ with the same separations. Native ac6/affc provide this
exposed chart on the frozen body. Write q=partial_nu U_D, with material
normal nu, and H=div_Gamma nu. On the annular support q never vanishes.

There are two different questions:

* whether the COMPLETE inverse stays bounded by an explicit multiple of
  its original resonant scale t^-2;
* whether a particular forced field has a small complete cavity response.

The first is proved below for a substantially larger exposed-motion
allowance than the generic 1/K_D Neumann allowance. The second retains
three complex moments and is not implied by N37 area balance.

## 2. Frozen full-space constants

Use the complete pulled-back zero-material H¹ space V inside 45/k,
with the actual three reference cavity moments ell_i. Let
W=intersection ker ell_i, and B_0 the symmetric complex-bilinear
outgoing form. Its sphere DtN includes every spherical harmonic.
Let Q_0=(B_0 restricted to W times W)^-1. The moment-normalized lifts
w_0=(w_01,w_02,w_03) satisfy ell_i(w_0j)=delta_ij and
B_0(w_0j,W)=0. Define Z_0=(B_0(w_0i,w_0j)) and M_0=t^-2 Z_0.

Take actual baseline caps

    ||Q_0|| <= q0,       ||w_0||_(C³ -> V) <= W0,
    ||w_0||_(C³ -> H¹(N)) <= t L0,
    ||Tr_45 w_0|| <= t T0,
    lambda_min((t^-1 F_0)^*(t^-1 F_0)) >= g0 > 0.       (S1)

Here F_0 is the full ordinary far-field column operator and star uses
the entire L²(S²) inner product. Matrix and column norms are operator
norms; C^3 in a column domain denotes three complex coordinates, not a
regularity norm. Constants absorb no deletion of the third column. One can take
g0=g_K/2 from the frozen ac6 Gram reserve. P§1 constructs L0 and T0
from the SAME-root complete aperture measures and separated kernels.
The constants can be bounded using that finite design; there is no
additional demand to shrink its already frozen h.

Let V_P be the chosen exposed extension, and V_G an arbitrary other
smooth complete-wall extension. We retain this latter possibility;
ordinary motion outside P is not assumed exposed. Put

    a=||V_P||_C¹,        b=||V_G||_C¹.

On a fixed actual geometry ball choose C_P,C_G so that the exact
coefficient perturbation splits as Delta B=Delta_P B+Delta_G B and

    |Delta_P B(x,y)| <= C_P a ||x||_H¹(N)||y||_H¹(N),
    |Delta_G B(x,y)| <= C_G b ||x||_V||y||_V.             (S2)

The split can be telescopic for composed maps. All conversion constants
from the native reference and all extension norms are included.
Let C_F bound ordinary far-field extraction from the H¹ norm for
outgoing differences supported inside the sphere, and put

    D_P=2q0 C_P L0,       D_G=2q0 C_G W0,
    delta=D_P a+D_G b/t,
    delta_* = min(1, sqrt(g0)/(2 C_F)).                  (S3)

If a coefficient is zero, its associated restriction is omitted.

## 3. A real-path certificate for the complete inverse

At every state of any real smooth path satisfying the geometry ball and

    q0(C_P a+C_G b) <= 1/2,       delta <= delta_*,       (S4)

the complete complement, lifts, full radiation Gram and full inverse
exist, and obey

    ||Q|| <= 2q0,
    ||w-w_0||_V <= t delta,
    ||w||_H¹(N) <= t(L0+delta),
    ||F/t-F_0/t||_L² <= C_F delta,
    G=F^*F >= (g0/4)t² I.                              (S5)

All identities are exact:

    Z-Z_0=(Delta B(w_i,w_0j))_ij,
    Z=Re Z-ikG,
    R_V Fload = Q(Fload|W)+w Z^-1 (Fload(w_j))_j.        (S6)

In the last formula Q is valued in W. The two terms have opposite
moment sources, so their sum solves the COMPLETE outgoing problem.
In particular, with W_*=W0+t delta_*,

    ||R_V||_(V* -> V) <= K_* :=
          2q0 + 4 W_*²/(k g0 t²).                      (S7)

There is also a certificate for preserving the LITERAL old cap:
let K_D be the old full-inverse cap, R0=||M_0^-1||,
R_M=4/(k g0), C_M=C_P(L0+delta_*)L0, and

    C_res=2q0² C_P
       +(D_P/t)(R_M W_*+W0 R0)
       +(W0 W_*/t²)R_M R0 C_M.                        (S7a)

For b=0, ||R_V-R_0||<=C_res a. Thus also requiring
a<=K_D/C_res gives ||R_V||<=2K_D. Its ratio has no explicit t²
penalty when K_D and C_res have their displayed t^-2 scale.
For a general mixed path, (S7) is the certified cap; if the literal
old 2K_D is required, K_*<=2K_D must be checked separately or the
actual operator-difference bound must be paid.

No root retuning or moment cancellation is required for (S7).
Re Z is allowed to change. Real radiation positivity bounds Z^-1
even when the real normalized matrix has a large variation.
For b=0 the inverse allowance in a has NO explicit t² factor.
For general ordinary motion this sufficient real-Gram test allows
b of order t, with all actual extension constants retained. It does
not assert that arbitrary complete-wall motion has an h-uniform price.

For reference the complete normalized-Schur debit before using flux is

    ||M-M_0|| <= C_P a (L0+delta)L0
                    + C_G b (W0+t delta)W0/t².         (S8)

The second term is why a normalized-matrix Neumann test can be much
worse than the real radiation test. A large upper bound in (S8) is
not evidence of singularity or impossibility.

## 4. The actual N37 path and its explicit sufficient amplitude

Choose ONE actual smooth balanced profile r, integral r dS=0, supported
strictly inside the allowed annulus. Native 91c17995419db195 supplies
a positive tensor K with div(KJ)=r, J=Im(conj(q)grad q), and a finite
carrier h_N=sum a_j cos(N phi_j), with the whole compensator

    g_N=H h_N²+2h_N Re[Lambda_D(q h_N)/q].               (S9)

All quotients have supported smooth extensions. Lambda_D is complete.
The carrier baseline is scaled along with the phase tensor.
Given epsilon=theta e0>0 and sigma=sqrt(epsilon N), use the real path

    rho_P(tau)=tau sigma h_N+(tau² sigma²/2)g_N,
    rho_G(tau)=tau² epsilon f_D,       0<=tau<=1.         (S10)

Here f_D is any specified real ordinary profile on the complete inner
wall, with its actual full-wall extension; it may instead be included
in rho_P when supported in P. The outer graph is tau² epsilon f_B
on B#, and uses its OWN full inverse and true q_B, not partial_N U_D.
The inverse result is independent of whether these profiles approximate
the actual residual.

With actual extension/carrier caps A_H,j,A_G,j,A_F,j,

    A_j:=integral ||dot V_P||_C^j <=
            A_H,j sqrt(epsilon) N^(j+1/2)
                   + A_G,j epsilon N^(j+4),
    B_j:=integral ||dot V_G||_C^j <= A_F,j epsilon.      (S11)

These also bound state sizes. The g_N bound is the native conservative
C^j bound O(N^(j+3)); no frequency cost is suppressed.
If the ordinary profile is included in the exposed extension, add its
A_F,j epsilon term to A_j and omit that term from B_j; allocate its
share of r_P as well when using the sufficient inequalities below.
Choose positive r_P,r_G within the actual geometry ball such that

    q0 C_P r_P<=1/4,       D_P r_P<=delta_*/2,
    q0 C_G r_G<=1/4,       D_G r_G/t<=delta_*/2.         (S12)

Thus r_P need not contain t², while r_G may be chosen proportional to t.
A concrete sufficient inverse condition is

    epsilon <= min{
       r_P²/(4 A_H,1² N³),
       r_P/(2 A_G,1 N⁵),
       r_G/A_F,1 }.                                   (S13)

A geometry requirement at C² is charged separately by the same formula
with j=2, N³ replaced by N⁵ and N⁵ by N⁶, and its own radii.
For a purely exposed path the literal 2K_D test adds
r_P<=K_D/C_res from (S7a).
In particular this removes the old explicit t^4 carrier factor from
the INVERSE test. It does not remove C² geometry, N37 approximation,
profile price, complete conormal or cumulative-tail tests.
No numerical pass for the frozen actual residual e0 is claimed.

## 5. Original load, complement, and the three complex path moments

The sphere load L_p(z)=<partial_r p-Lambda_45 p,Tr z> is exactly fixed.
At every path state put

    v=Q(L_p|W),  beta=(L_p(w_j))_j=4pi F(-d),
    alpha=Z^-1 beta,           u=v+w alpha.             (S14)

Thus u is the pulled coefficient-one total field on ALL fluid.
Differentiating, with F_tau=-dot B_tau(u_tau,.), gives

    dot Q=-Q dot B_W Q,
    dot w=-Q(dot B(w,.)|W),
    dot v=-Q(dot B(v,.)|W),
    dot Z=(dot B(w_i,w_j))_ij,
    dot beta=(-dot B(w_j,v))_j,
    dot alpha=Z^-1 (F_tau(w_j))_j,
    dot u=Q(F_tau|W)+w Z^-1 (F_tau(w_j))_j.             (S15)

These retain the original linked load, complete background, all Gram
cross terms and ALL three coefficients.
For purely exposed loads, |Fload(z)|<=A||z||_H¹(N) gives

    ||R_V Fload||_V <=
       [2q0+4 W_*(L0+delta_*)/(k g0 t)] A.              (S16)

The local and exterior responses have finite caps without this explicit
t^-1 loss, as proved in P§4. The full response still has it.
Along the original-plane path, the exact stronger diagnostic is

    integral ||dot u||_V <=
      2q0 integral ||F_tau|W|| +
      4W_*/(k g0 t²) integral |(F_tau(w_j))_j|.          (S17)

For pure exposed motion, a sufficient way to eliminate the explicit
t^-1 resonance factor in this bound is
integral |F_tau(w)| <= C t² integral A_tau.
N37 does not impose this moving-state condition.

## 6. Compensation is not modal orthogonality

Let kappa_j=partial_nu w_0j on the exposed patch. For any supported
Dirichlet datum z, the exact moment formula is

    ell(E_D z)=Z_0^-1 (integral kappa_j z dS)_j.         (S18)

For an exposed ordinary profile f_D, the leading compensated datum is

    z_eff=i r/(4 conj(q))-q f_D,
    m_j=integral kappa_j z_eff dS.                      (S19)

For arbitrary full-wall motion the exact formula is (S15); a
boundary-only formula also needs the transported-moment term in P§6.
For each j, kappa_j/conj(q) is NOT constant on any nonempty exposed
open patch on which q is nonzero. Consequently there are actual
area-balanced smooth r in the N37 class with m_j(r,0) nonzero.
This is proved using exterior continuation and the original plane,
not an abstract freely chosen matrix example. It gives no lower bound
for the specific residual-selected profile and no obstruction to all
controls.

The common kernel of the mean and the six real components of these
phase moments is nontrivial and has a completely explicit smooth
finite-Gram projection (P§7). Its price contains the inverse of that
actual finite Gram. Restricting to it changes the effective control
map; occupancy by the frozen actual target is unproved.

The root equations involve a DIFFERENT symmetric matrix. Define

    E^c z=E_D z-w_0 Z_0^-1 (integral kappa_j z)_j,
    Lambda^c z=Lambda_D z-kappa^T Z_0^-1
                                      (integral kappa_j z)_j.

For exposed f, Z_f[f]_ij=integral f kappa_i kappa_j dS, and the EXACT
finite-N compensated second matrix is

    D_N,ij := Z_f[g_N]_ij+Z_ff[h_N,h_N]_ij
      = integral h_N {
           (kappa_i kappa_j/q) Lambda_D(q h_N)
          +(kappa_i kappa_j/conj(q))
                                  conj(Lambda_D)(conj(q)h_N)
          -kappa_i Lambda^c(kappa_j h_N)
          -kappa_j Lambda^c(kappa_i h_N) } dS.          (S20)

Incoming conjugation in this formula is not a transpose. Neither the
finite-rank correction nor the outgoing radiation term is deleted.
In particular the actual (3,3) entry is given by (S20) with i=j=3.
The compensator cancels the curvature contribution, not this entry.

Writing R=|q| and grad theta=Im(grad q/q), set

    H(K)_ij=Re integral K:{
       R² grad(kappa_i/R) symtensor grad(kappa_j/R)
                -kappa_i kappa_j grad theta tensor grad theta} dS.

The calculation reconstructed in P§8 gives, at this frozen body,

    N Re D_N=(1/2)H(K)+O(C_K t²/N).                     (S21)

Hence the compensated root drift at order epsilon is H(K)/4,
plus the actual ordinary derivative Re Z_f[f_D] when exposed.
The zero mean of div(KJ) does not prescribe these six entries.
No nonzero value of H(K) for the actual chosen target is asserted.

## 7. Optional actual root retuning, with its costs and changed map

If exact preservation of Re Z=t²A_m is required, use the ORIGINAL six
real tuning controls, not their old numerical values. Let

    L=D_u Re Z(0,u_h): R^6 -> Sym_3(R),  ||L^-1||<=l0.

It is the accepted same-root Jacobian. P§9 gives an explicit contraction
on an actual ball |delta u|<=r_u with

    ||D_u Re Z-L||<=1/(2l0),    2l0 d(a,b)<=r_u,
    d(a,b)=C_rP t² a+C_rG b.                            (S22)

All radii are selected inside the already available root/control and
geometry regions, at the SAME h. The resulting unique real root branch
satisfies

    |delta u|<=2l0 d(a,b),
    integral |dot u_knob| <=
                 C_root(t² A_1+B_1).                  (S23)

Insert b+||extension(delta u)||_C¹ in (S4); shrink r_P,r_G by the
displayed constants to obtain a common feasible path neighborhood.
Thus root restoration is locally feasible and paid. Its C^j displacement
debit is C_tune,j C_root(t² A_1+B_1), in addition to (S11).
It does not prove affordable target control or restore the unretuned
N37 map.

For pure exposed phase, the effective retuned observed response is

    (i/4) Obs E_D[r/conj(q)]
                      -(1/4) Obs U_u L^-1 H(K),         (S24)

when the finite-frequency/Taylor errors specified in P§10 tend to zero.
Ordinary, first-knob and mixed terms are given explicitly there.
At finite N the exact jet (S20) and the full chain rule are used.
The retuning response is not discarded or identified with (S19).

## 8. Reach of this whole result

This is an AUTHOR derivation of a complete inverse-preservation
certificate for this actual localized phase path, with a separately
charged arbitrary ordinary motion and optional actual six-root branch.
It is not another conditional endpoint theorem.

There is no missing Schur entry preventing the local inverse bound:
full Gram positivity is sufficient while Re Z varies. The remaining
source-specific issue for small complete response is the actual vector
F_tau(w); the remaining root-preservation issue is (S20)/(S21), paid
by genuine retuning if desired. Zero area mean pays neither.

The old literal native513 endpoint hypotheses are unchanged. Replacing
its generic inverse reserve by this new one would require a complete
consumer, including real profile costs, full-wall/conormal budgets,
actual residual decrease and cumulative geometry. The specific frozen
target has not been shown affordable, and no trajectory or exact
equal-FF4 pair is produced.

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof of the complete physical-path inverse and load budget

execution_backend: PHAROS. AUTHOR_RESEARCH / UNVERIFIED.
All arguments below belong to this one whole object. No author finding
is used as an accepted intermediate lemma.

## 1. What is available on the already frozen ac6 body

Native ac6edaca56e3ddfa P8.1-P8.2 fixes the finite design, then selects
one positive h satisfying its SAME-root complement, root, full Gram,
complete aperture, geometry and exposed-chart thresholds. In particular
its (8.3)-(8.5) keep all three complete aperture measures, their total
variations and spreads, the linked load, and the background. Its first
H step moves only the outer body. We work on this very inner body D.

The exposed feedback chart of native affc6ad13adab66d is separated from
the complete mouths and routes at this h. Shrink the compact phase
support within that chart, then choose the fixed collar N. This is an
ordinary restriction of a known open patch, not a new h threshold.
The annulus may be small and its constants may depend badly on the
finite design. Those constants are retained.

For completeness the local small factor in (S1) can be reconstructed
without using R35's final retuned conclusion. At the frozen root the
physical lift outside the housing C has the exact representation

    w_0j(x)/t = integral_(A_h) P_y^C(x) dmu_h,j(y).      (P1)

Here A_h is the UNION OF ALL actual aperture traces, with their full
physical densities and areas, and mu_h,j=t^-1 Tr w_0j dS. Native
ac6/affc give their actual finite total-variation bound M_TV. On the
separated collar N, the complete housing Poisson kernel and its first
x derivatives are bounded, uniformly in y on all mouths. The complete
smooth Dirichlet Green and local boundary estimates of native
9c6765dbbdd8695f, Part I, supply these bounds. Thus

    ||w_0||_(C^3 -> H¹(N)) <=
      t sqrt(3) M_TV C_Poisson,N =: t L0.               (P2)

The same argument at the fixed sphere gives t T0. Higher fixed local
derivatives of kappa_j/t are bounded by the corresponding separated
kernel seminorms. There is no junction estimate here: N misses them.
The native reference-to-physical pullback at u_h is included in all
H¹ conversion constants. The full zero-moment inverse q0 and global
lift cap W0 are the actual native complement quantities. Their proofs
include every tube/cavity/exterior mode. The native complete Gram
reserve gives g0. This verifies the actual inputs (S1), without declaring
that an unrelated eventual h_R35 threshold holds at the selected h.

The complete weak form on the fixed reference V is

    B_Theta(x,y)= integral (A_Theta grad x dot grad y
                                  - k² J_Theta x y)
                       - <Lambda_45 Tr x,Tr y>,
    A_Theta=J_Theta DTheta^-1 DTheta^-T,
    J_Theta=det DTheta.                                (P3)

This is bilinear; the anti-dual formulation is obtained by conjugating
the test. Theta is identity near the fixed sphere. All moments ell_i
are fixed in the reference coordinates. In physical coordinates their
densities are transported with the Jacobian; this will matter for
non-exposed motion. Coefficient bounds on det and inverse matrices give
(S2). For a composed exposed and ordinary map, subtract first the
pure-exposed form and estimate the remaining ordinary change globally.
No disjointness between ordinary motion and tuning is assumed.

Take the geometry ball inside ||DTheta-I||<1/2 and the fixed support
and separation margins. The inverse map follows from the contraction
x=y-V(x); positive determinant and the same straight displacement
homotopy give an ambient isotopy. If two ambient maps are composed,
apply this argument to each with its paid norm-conversion constants.
The complete material, wall and exterior connectedness are preserved.
For simultaneous inner and outer maps, use the original positive gap
and the two displacement suprema to keep nesting and connected shell.
Full-wall graph extensions, channel widths and reaches have their
actual h-dependent constants; the exposed extension need not use the
remote minimum rounded-wall collar.

## 2. Complement and Schur algebra on the complete space

Let Delta B=B-B_0. On W the first condition in (S4) gives

    Q=(I+Q_0 Delta B_W)^-1 Q_0,  ||Q||<=2q0.           (P4)

This Neumann argument is only on the COMPLETE complement, where q0
has already been paid. Define w_j=w_0j+d_j, d_j in W, by

    B(d_j,z)=-Delta B(w_0j,z),   z in W.

In column-operator notation (S2) and (P2) yield

    ||d||_V <= 2q0(C_P a t L0+C_G b W0)=t delta.        (P5)

This proves the first three bounds in (S5). The difference d is
homogeneous outgoing outside the support sphere. The fixed sphere
Dirichlet map takes its trace to the complete ordinary far field; its
L² bound gives ||F-F_0||<=C_F ||d||. The smallest singular value of
F/t is at least sqrt(g0)-C_F delta>=sqrt(g0)/2. This proves the
full Gram inequality, including all its off-diagonal entries.

Because ell(w_j)=e_j and w_j-w_0j is in W, symmetry gives exactly

    B(w_i,w_j)=B(w_i,w_0j),
    B_0(w_i,w_0j)=B_0(w_0i,w_0j).

Subtracting proves the first identity in (S6), and (S8) follows by
using the two LOCAL factors on Delta_P and two GLOBAL factors on
Delta_G. There is no t^-2 loss in the exposed part.

For real geometry the coefficients of the volume part of (P3) are
real. For c in C^3, w_c=sum c_j w_j has moment c. Hence

    B(w_c,conj(w_c))=c^* Z c,
    Im B(w_c,conj(w_c))=-k ||F c||²_L²(S²).            (P6)

The second identity is the outgoing flux on the complete sphere.
Polarization gives (Z-Z^*)/(2i)=-kF^*F. Bilinear reciprocity Z^T=Z
then makes F^*F real symmetric and Z=Re Z-ikG. In particular

    |Zc| |c| >= |Im(c^* Zc)|
                >= (k g0 t²/4)|c|².                 (P7)

This bounds Z^-1 on the REAL physical path, irrespective of Re Z.
No complex-parameter positivity is claimed.

For any continuous bilinear load Fload, write
v_F=Q(Fload|W) and gamma_j=Fload(w_j). For every z in V,
decompose z=w ell(z)+z_perp. Then

    B(v_F,z)=Fload(z)-sum gamma_i ell_i(z),
    B(w Z^-1 gamma,z)=sum gamma_i ell_i(z).

Their sum solves the full equation and has no remaining moment source.
Uniqueness follows from (P4),(P7), or full exterior uniqueness.
Using ||gamma||<=||Fload|| ||w|| proves (S7).
This is an operator bound on ALL V* loads, not only on three modal
loads or on observation data.

For the literal cap comparison, take b=0 and telescope the exact
resolvent expression from (S6). The complementary difference has
norm at most 2q0² C_P a. Write d=w-w_0 and use
M^-1-M_0^-1=-M^-1(M-M_0)M_0^-1 for the modal term. The three
resulting norms are bounded by

    t^-2 ||d|| (R_M W_*+W0 R0),
    t^-2 W0 W_* R_M R0 ||M-M_0||.

Here ||d||<=t D_P a and ||M-M_0||<=C_M a.
Their sum is C_res a in (S7a). Since the old inverse is at most
K_D, its literal 2K_D cap follows under the additional stated
radius. This proof does not replace the old K_D by a larger
unannounced cap. For arbitrary ordinary motion we retain (S7)
and explicitly require any comparison to the old eligible-class cap.

In particular local support does not improve the size of the arbitrary
full inverse to O(1). It improves the radius on which its O(t^-2)
bound is preserved. There is no logical need to keep its real Schur
matrix at the old root to do so.

## 3. The phase amplitude and the old sufficient threshold

Native91c P8 gives ||h_N||_C^j<=H_j N^j and
||g_N||_C^j<=G_j N^(j+3), for the same total carrier and actual q.
Differentiate (S10) with respect to tau and integrate the nonnegative
upper bounds. The carrier contributes sigma H_j N^j, the compensator
contributes sigma² G_j N^(j+3)/2, and the ordinary term contributes
epsilon ||f_D||_C^j. After actual extension norms this is (S11).
Thus (S12)-(S13) imply the inverse tests at every tau, not just at the
endpoint. These inequalities are directly checkable on specified
profiles; no monotonicity or lower decay rate for the native m_N is used.

The earlier generic allowance was a C² displacement of size at most
const/K_D, with K_D proportional to 1+t^-2. Squaring its carrier
condition produced the explicit t^4 epsilon factor, before profile
constants. For this path (S13) instead uses r_P independent of that
explicit t² allowance. If the C² geometry radius is fixed separately,
its carrier test is epsilon<=r_geom²/(4 A_H,2² N^5), with no inverse
factor. Actual geometric radii and profile constants can still depend
on h or on n; this comparison does NOT prove total affordability.

For a full-wall ordinary extension the sufficient inverse test here is
epsilon A_F,1 <= const times t. This is a conservative real-Gram test,
not a lower bound on permissible ordinary control. More favorable
support-specific lift/receiver estimates can replace it when actually
proved, but are not assumed for a profile on channels or the cavity.

## 4. The unchanged plane and the complete response costs

The physical incident plane has unchanged sphere Cauchy data. Therefore
L_p in (S14) is literally independent of the interior ambient map.
The complement identities from §2 with this load reconstruct
u=v+w alpha. In physical coordinates

    -(Delta+k²)w_j = sum Z_ij sigma_i,
    -(Delta+k²)v = -sum beta_i sigma_i,

where sigma_i are the complete transported moment densities. The
equation Z alpha=beta cancels all of them. The scattered part of u
is outgoing, and its incident coefficient remains one. The sphere
Wronskian gives beta_j=4pi F_j(-d). This is the native complete
load identity, preserved by (P3), not an independently prescribed
cavity loading.

Differentiate the defining equations against z in W. This gives the
first three derivative equations in (S15). Differentiate
Z=B(w,w); terms with dot w in W vanish, giving dot Z=dot B(w,w).
Also dot beta_j=L_p(dot w_j)=B(v,dot w_j)
=-dot B(w_j,v). Differentiating Z alpha=beta now gives

    Z dot alpha=dot beta-dot Z alpha
               =-dot B(w,v+w alpha)=F_tau(w).          (P8)

Combining dot v+dot w alpha with this proves the last formula in
(S15). In particular the actual dangerous vector is not merely
dot Z, nor merely a prescribed effective boundary trace. It includes
the forced complement and the original load through u.

For a localized load bounded by A||z||_H¹(N), the complementary
solution has global norm <=2q0 A and the modal load norm is at most
t L_* A, with L_*=L0+delta_*. This proves (S16), while

    ||R_V Fload||_H¹(N) <= [2q0+4 L_*²/(k g0)] A,
    ||Obs R_V Fload||_Yplus
       <= C_obs[2q0 C_tr+4 T_* L_*/(k g0)] A,          (P9)

where T_*=T0+C_tr delta_*.
The observation bound is for the master H² norms: represent outgoing
fields from the full 45/k sphere, differentiate its Green/FF4 kernels
through order two on the annulus starting at 46/k and on all S², and
use the bounded full sphere DtN. Positive separation bounds these
kernels and their derivatives. No C⁰-to-H² upgrade is presumed.

Let P_s be the H^-1/2 norm of the fixed sphere load. At every certified
state, the original-plane field has caps

    U_global = 2q0 C_tr P_s
                   + (4 W_* T_*/(k g0 t)) P_s,
    U_local  = 2q0 C_tr P_s
                   + (4 L_* T_*/(k g0)) P_s.          (P10)

Derivative versions of (S2), after shrinking its initial ball and
enlarging constants once, give

    F_tau=F_P,tau+F_G,tau,
    |F_P,tau(z)| <= C'_P U_local ||dot V_P||_C¹ ||z||_H¹(N),
    ||F_G,tau|| <= C'_G U_global ||dot V_G||_C¹.         (P11)

Consequently a complete sufficient total-variation budget is

    integral ||dot u||_V <=
     [2q0+4 W_* L_*/(k g0 t)] C'_P U_local A_1
                         + K_* C'_G U_global B_1.     (P12)

The second term is allowed to have a generic explicit t^-3 loss.
The sharper (S17), using the actual vector, can improve it; no
cancellation is asserted without evaluating that vector.
Global endpoint norms and path variation are different quantities.

For purely exposed complex coefficient variations, a useful auxiliary
Taylor ball can also be paid without the full inverse Neumann radius:
use (P4),(P5) and the exposed part of (S8), then require
||M_0^-1|| C_P a(L0+D_P a)L0<=1/2. This is a positive explicit local
ball at the frozen h. On a smaller such ball, Q,w/t locally, F/t,
beta/t and M are bounded holomorphic functions; global w is bounded.
Matrix inversion and u=v+w M^-1(beta/t)/t give global C³ forward
bounds with an explicit 1/t loss and separated-observer C³ bounds
without it. These are fixed-body constants. We do not require this
complex ball for the real inverse theorem.

## 5. Complete conormal, area and geometry costs

Write u_tau=U_(D_tau) composed Theta_tau on the fixed reference.
Its boundary trace is identically zero, so its gradient there is
nu partial_nu u_tau. With

    lambda_tau=|DTheta_tau^-T nu|,

the scalar physical normal derivative and physical area satisfy exactly

    q_tau composed Theta_tau=lambda_tau partial_nu u_tau,
    dS_tau=(det DTheta_tau)lambda_tau dS.               (P13)

Differentiate both factors in each formula. The derivative of the
area is not a substitute for the scalar-normal factor. Inverse-map
derivatives follow by differentiating Theta^-1 composed Theta=Id.
On a small fixed low-order ball, chain and product rules bound each
fixed C^j seminorm by finite polynomials in the actual lower and
required higher map seminorms.

For precision, let C_wall,j be the complete Dirichlet regularity
constant obtained from the fixed actual finite atlas and its smallest
collar, the path coefficient bounds through order j+6, and the
H¹ caps in (P10)-(P12). All channels and rounded junctions occur
in this atlas. Differentiating the pulled weak equation, applying
the complete local H^(j+4) Dirichlet estimates, then the
H^(j+5/2) normal trace and its embedding into C^j gives the sufficient
bound

    integral ||partial_tau(q_tau composed Theta_tau)||_C^j
      <= C_wall,j {
         (1+t^-1) A_(j+6) + (1+t^-1) K_* B_(j+6) }.    (P14)

Constants also retain the lower path seminorm bounds used by the
products; (P14) is a bound on any declared bounded finite-order box.
It makes no h-uniform assertion about complete-wall regularity.
On the exposed patch alone (P9) and local estimates remove the
global cavity entrance, but that improvement is not used for the
whole wall. Every fixed j has an explicit finite algebraic frequency
cost in (S11); no convergence of their sums is concluded.

The outer path is separately governed by its actual complete solver
for B#, its own geometry collars, and its true q_B. The first-H prefix
has inner cost zero and a paid outer cost. It is not removed from a
cumulative ledger. For the physical residual U_B-U_D the ordinary
derivative is E_D(q f_D)-E_B(q_B f_B); every two-wall Taylor remainder
is charged in its two full maps. The present result proves no residual
approximation estimate merely from these inverse bounds.

## 6. The exact modal moment and an actual balanced countertest

Take a smooth z supported in P. The outgoing y=E_D z and a lift w_j
have no sphere contribution in the bilinear Green difference.
In the volume Lw_j=-sum_i Z_ij sigma_i and Ly=0.
On the material wall, the fluid outward normal is -nu. Hence

    -sum_i Z_ij ell_i(y) = -integral_P kappa_j z dS.

Symmetry of Z proves (S18), including its sign and absence of complex
conjugation. The zero-moment solution E^c in S6 follows immediately.

The first N37 jet has datum -q h_N. Its modal numerator is
-integral kappa_j q h_N, which is superalgebraically small as N
increases, with its actual separated derivative constants: integrate
by parts using grad phi_j/|grad phi_j|² on each compact support.
The second jet has the EXACT datum

    z_2,N=2i h_N Im(conj(q)Lambda_D(q h_N))/conj(q).     (P15)

Native91c P6e, with complex test kappa_j/conj(q), gives

    (N/2) integral kappa_j z_2,N
      = (i/4) integral kappa_j r/conj(q)
                                      +O(C_j t/N).   (P16)

The t is the exposed lift factor; C_j contains the actual finite
seminorms of kappa_j/t, q^-1, carrier, density and true DtN.
Thus the nonoscillatory phase response retains (S19). Compensating
the complete real part of the q-boundary jet is not orthogonality to
the three source tests.

There is a direct physical test that the mean is insufficient. Fix j.
Suppose kappa_j/conj(q)=c on a nonempty open exposed patch. Both w_j
and c conj(U_D) have zero Dirichlet trace there and identical material
normal derivatives. They solve homogeneous Helmholtz near that patch.
Extend their difference by zero across a smaller smooth patch: zero
Dirichlet and normal trace remove both distributional jumps. Interior
unique continuation, in the complete connected housing exterior,
gives w_j=c conj(U_D) throughout that exterior. At infinity w_j=O(1/r)
whereas conj(U_D)=exp(-ikd·x)+O(1/r). Therefore c=0. Then w_j has
zero far field, contradicting (S1)'s positive full Gram. The ratio is
not constant.

Choose two small disjoint smooth nonnegative bumps chi_1,chi_2 inside
the phase annulus, normalized by their ACTUAL area integrals, where
one real or imaginary component of the ratio has different averages.
Then

    r=eta(chi_1/integral chi_1 - chi_2/integral chi_2)    (P17)

is real, smooth, area-balanced and has a nonzero j-th phase moment.
Take eta small enough for the native N37 profile ball; its positive
carrier construction applies to this actual r on this actual body.
This refutes only the proposed universal cancellation from mean zero.
It does not refute cancellation for a specially chosen target profile,
and does not prove a uniform lower size for its moment.

For an ordinary motion touching the reference moment support, do not
apply (S18) to the material derivative without transport. If V_f is
its ambient velocity and W_f=E_D[-q f] its Eulerian derivative, then
dot u=W_f+V_f dot grad U_D on the reference fluid. Thus at the base

    F_f(w)= integral_Gamma kappa(-q f) dS
                         + Z_0 ell(V_f dot grad U_D).  (P18)

The second term is absent for an exposed extension. This identity
follows by taking moments of the exact derivative equation (P8).
It also specifies the full correct ordinary-moment matrix when f has
cavity or tuning support. At moving states the reference density,
pullback and velocity are used consistently; (S15) avoids any ambiguity.

## 7. What additional real moment constraints can and cannot do

Normalize the phase weights by t, which does not change their kernel.
On an open annulus O compactly inside the allowed support region,
take a real basis psi_0,...,psi_(s-1) for the span of

    1, Re(kappa_j/(t conj(q))), Im(kappa_j/(t conj(q))), j=1,2,3,

as functions on O, with s<=7 and psi_0=1. Here first choose a smooth
nonnegative chi compactly supported in the allowed annulus, put
O={chi>0}, and take profiles supported in a fixed compact subset
of O. The basis is for the span on this O. The finite Gram

    J_ab=integral chi psi_a psi_b dS

is positive definite for the independent basis. For any such real r,
let m_a=integral psi_a r and put

    r_perp=r-chi sum_(a,b) psi_a (J^-1)_ab m_b.         (P19)

Every mean/modal moment of r_perp is zero, and

    ||r_perp||_C^j <= ||r||_C^j
       + C_j(chi,psi) ||J^-1|| |m|.                  (P20)

The same profile, not a different profile at each order, has all these
bounds. An elementary alternative proves nontriviality: take eight
disjoint bumps and solve the at most seven homogeneous real equations;
a nonzero coefficient vector gives a nonzero smooth kernel profile.
Native N37 realizes either sign of any such profile after paying its
positive baseline tensor. Thus the extra linear phase-moment
constraints are feasible as constraints on profiles.

They do not preserve a given target response automatically: the
subtracted finite profiles also have physical E_D responses.
Nor do they force the tensor constraint H(K)=0, which depends on
K and not only on its divergence.

For a proposed compensating family of real ordinary velocities f_a,
form the six-row real matrix of (P18) divided by a chosen consistent
scale. A prescribed modal debit can be canceled by that family iff
its real vector lies in this actual matrix range. For independent
columns a right inverse has its smallest-singular-value price; for
dependent columns use the range pseudoinverse. This is a finite
check, not an asserted full rank theorem for the current target.
Retuning solves six REAL SCHUR equations and therefore is not by
itself a solution to these three COMPLEX LOAD equations.

## 8. Complete finite-N Schur Hessian and its tensor average

The exposed shape derivative has no moment-source transport. By
the divergence calculation for (P3), using the fluid normal -nu,

    Z_f[a]_ij=integral_P a kappa_i kappa_j dS.           (P21)

The Eulerian lift derivative has zero moments and datum -a kappa_j,
so w'_j[a]=-E^c[a kappa_j]. Near P its source vanishes. The scalar
normal derivative and area derivative along a normal graph give

    kappa'_j[a]=-Lambda^c(a kappa_j)-H a kappa_j,
    (dS)'=H a dS.

There is no first normal-speed correction at the base for the
normal-graph Hessian; tangential traces of w_j vanish. Therefore

    Z_ff[a,a]_ij = -integral {
        a kappa_i Lambda^c(a kappa_j)
       +a kappa_j Lambda^c(a kappa_i)
       +H a² kappa_i kappa_j} dS.                     (P22)

Insert the TOTAL g_N from (S9) into (P21). Its H term cancels the
last term of (P22), leaving exactly (S20). The incoming conjugation,
full outgoing DtN and finite-rank moment correction all remain.
This exact identity alone is sufficient to evaluate the root debit
at any finite N, without relying on an asymptotic author claim.

Here is an internal derivation of (S21), credited to the R36 author
calculation as a strategy, not used as its theorem. The native91c
P6a-P6e calculus gives Lambda=L+iK_rad, L real and bilinearly
symmetric with symbol -|xi|, and K_rad smooth-kernel. The difference
Lambda^c-Lambda also has a smooth kernel on P times P, because its
two kappa factors are smooth and Z_0 is invertible. Smooth-kernel
quadratic forms of the noncritical carriers decay faster than any
fixed power of N by integrations by parts in the two variables.
Their finite seminorms, including the full resonant correction, are
retained in the constant.

Put s_ij=kappa_i kappa_j. Symmetrize the remaining L quadratic form
in (S20). Its kernel is the kernel of L times

 A(x,y) =
  [s(x)q(y)/q(x)+s(y)q(x)/q(y)
    +s(x)conj(q(y))/conj(q(x))
    +s(y)conj(q(x))/conj(q(y))]/2
        -kappa_i(x)kappa_j(y)-kappa_j(x)kappa_i(y).

Its value and first y derivative vanish at y=x. Its second derivative
there is twice

    B_ij=|q|² grad(kappa_i/|q|) symtensor grad(kappa_j/|q|)
              -kappa_i kappa_j grad theta tensor grad theta.    (P23)

To check this, substitute grad q/q=l+i v and
grad conj(q)/conj(q)=l-i v, where l=grad log|q| and v=grad theta,
expand all four products, and collect
grad kappa_i symtensor grad kappa_j
-grad(kappa_i kappa_j) symtensor l
+kappa_i kappa_j(l tensor l-v tensor v).
This is exactly (P23). Vanishing lower diagonal jets make coordinate
and covariant Hessians agree.

With the native convention D=-i partial, the quadratic kernel
multiplier contracts with minus one half of the xi-Hessian of
-|xi|. Thus the remaining operator has principal order -1 symbol

    |xi|^-1 B_ij:(I-xihat tensor xihat).               (P24)

Lower symbols contribute order at most -2. For a quantitative
remainder, use the native finite-phase Fourier shift N dphi.
Taylor expansion on |eta|<=N|dphi|/2 bounds the third symbol
remainder by C N^-2 |eta|³. On its complement smooth compact
coefficient/amplitude Fourier decay bounds the integral by the
corresponding finite seminorms, for instance derivatives through
order 24 suffice after the cutoffs. Each kappa or its derivative
carries t from (P1), so the resulting finite constant can be written
C_K t². The full smooth-kernel correction is included.
The cosine diagonal average contributes 1/2. Every doubled and
mixed phase has nonzero gradient and one further integration by
parts costs another N^-1. The complete tensor sum is K, so

    N D_N=(1/2) integral K:B dS+O(C_K t²/N).

Take real parts to obtain (S21). This proof uses only the precise
calculus already proved in native91c, not an unaccepted uniform
retuned-map result. C_K is a fixed-body/profile finite constant;
no favorable cross-design bound is inferred.

Neither div(KJ)=0 nor integral div(KJ)=0 makes (P23) integrate to
zero. The exact entry (S20) is the appropriate test if an actual
numeric cancellation is proposed. We do not declare H(K) nonzero
at the unknown residual-selected K.

## 9. A paid real root branch at the frozen h

Use the original six ambient controls and their exact transport, with
the exposed and ordinary maps composed in a declared order. Write
Z(f,g,u_h+z) for the resulting complete Schur matrix. It is defined
from the complement before imposing any root equation. On a small
real/complex coefficient product ball the complement inverse exists
by (P4); inverse/determinant coefficients and this inverse are smooth.
Differentiating its complete defining equations bounds all finite
parameter derivatives. No full inverse occurs in these root derivatives.

Let L=D_u Re Z(0,0,u_h), ||L^-1||<=l0, as supplied by the accepted
same-root construction. Choose an actual available root radius r_u
and phase/ordinary radii such that:

  (i) all maps remain in the accepted root/geometry region;
 (ii) the complement estimate holds on the whole product ball;
 (iii) a bound C_L on second parameter derivatives satisfies
       C_L(a+b+r_u)<=1/(2l0);
 (iv) 2l0 d(a,b)<=r_u.

Here a,b are suprema on the product ball, and C_L is evaluated on
a preliminary fixed ball then retained when shrinking. Such finite
caps follow from (P3),(P4) and the actual control vector fields.
At z=0, the two-sided identity and (P5) give

    ||Re Z(f,g,u_h)-Re Z_0||
                   <= C_rP t² a+C_rG b = d(a,b).       (P25)

For example take C_rP=C_P (L0+delta_*)L0 and enlarge C_rG to
C_G W_*W0, while initially enforcing (S4). To define the whole
root product ball before (S4) on retuned states, first use the
complement estimate and the same finite global caps; shrink the
ball as needed. This ordering avoids assuming the desired root.

For each (f,g), the map

    z -> z-L^-1[Re Z(f,g,u_h+z)-t² A_m]

has Lipschitz constant at most 1/2 and sends the radius-r_u ball
into itself. Its unique fixed point is real and satisfies
|z|<=2l0 d(a,b). The reference moments and the ORIGINAL six
controls are unchanged; their numerical values have changed.

To apply the Gram theorem to this branch, let C_tune,1 bound its
ambient extension and set b_total=b+C_tune,1|z|. Sufficient joint
conditions are explicitly

    q0[C_P a+C_G{b+2 C_tune,1 l0 d(a,b)}]<=1/2,
    D_P a + D_G{b+2 C_tune,1 l0 d(a,b)}/t <=delta_*,
    2l0 d(a,b)<=r_u,                                  (P26)

in addition to the geometry and derivative conditions above.
They have a positive neighborhood for THIS t; locally a can have
a nonvanishing explicit t^0 allowance, and b a t allowance, provided
the independent root-region margins are paid. No new h is selected.

The implicit equation differentiated along the path gives

    dot z=-(D_u Re Z)^-1 Re(Z_f dot f+Z_g dot g).

On (P26), the local lift factors give
||Z_f dot f||<=C t² ||dot V_P||_C¹ and the global factors give
||Z_g dot g||<=C ||dot V_G||_C¹. Product-map derivative corrections
are included in these constants; the local map stays separated from
the source/tuning region. This proves (S23) and its geometric C^j
extension debit. Root supports have their actual available control
margin; |z|=O(t²a+b) is not silently compared to ch² without (i).

Retuning also changes the forward variation ledger in a useful but
nonfree way. On the root branch M=A_m-ik G/t², so its derivative
has no real-root part. From the lift equation and (S23),

    ||dot w||_V <= C(t dot a+dot b),
    ||partial_tau(F/t)|| + |partial_tau(beta/t)|
                            <= C(dot a+dot b/t).

Here dot a,dot b mean the nonnegative velocity norm bounds.
If c=M^-1(beta/t), differentiate the full matrix equation:

    dot c=M^-1[partial_tau(beta/t)-dot M c].

Full Gram differentiation retains dot F^* F+F^* dot F.
Thus |dot c|<=C(dot a+dot b/t), and the complete pulled field satisfies
the sufficient bound

    ||dot u||_V <= C[(1+t^-1)dot a+(1+t^-2)dot b].      (P27)

This can improve the generic ordinary debit in (P12), but it belongs
to the retuned physical map. Its conormal version still has the
complete collar constants and higher derivative prices of §5.

## 10. Exact root jets and the response which retuning changes

For the actual finite path set A=sigma h_N and
C=sigma² g_N+2epsilon f_D, so rho(tau)=tau A+tau² C/2.
For simplicity the following partial derivatives use one declared
normal-graph chart; for overlapping ambient compositions the same
chain rule applies to their exact coefficient chart. Let

    eta=dot u_knob(0)=-L^-1 Re Z_f[A],
    zeta=ddot u_knob(0)
       =-L^-1 Re{Z_f[C]+Z_ff[A,A]
                    +2Z_fu[A,eta]+Z_uu[eta,eta]}.      (P28)

For complete-wall ordinary C, use its actual full coefficient
derivative, not the exposed boundary formula (P21).
The full original-plane derivatives are

    U_1=U_f[A]+U_u eta,
    U_2=U_f[C]+U_ff[A,A]+2U_fu[A,eta]
                                +U_uu[eta,eta]+U_u zeta.         (P29)

Every term has its complement/load/receiver/Gram derivative from
(S15); no term is dropped because controls have disjoint supports.
Partial FORM mixed derivatives may vanish for disjoint supports,
but mixed Schur and field derivatives generally do not.

For pure exposed phase, let eta_N=-L^-1 Re Z_f[h_N].
Noncritical integration by parts in (P21), with kappa_i kappa_j
having the t² factor, gives |eta_N|<=C_L t² N^-L for every fixed L.
By (S20)-(S21), the second root contribution without its mixed
eta_N terms is

    -(sigma²/2)L^-1 Re D_N
                  =-(epsilon/4)L^-1 H(K)
                              +O(epsilon C t²/N).     (P30)

The mixed terms are bounded by their actual finite derivative caps
times N-polynomial factors and |eta_N|. They are not identically
zero. Combining native N37's second field jet with (P29),(P30)
gives the effective observed expression (S24).

This limit requires paying the FIRST retuned jet as well as the
nonlinear remainder. One explicit finite error ledger is:

    sigma ||Obs(U_f[h_N]+U_u eta_N)|| / epsilon;
    C_K/N;
    (sigma²/epsilon)
       [C_mix,1 ||h_N||_C² |eta_N|+C_mix,2 |eta_N|²];
    C_3 ||rho||_C²³/epsilon;
    C_2 [sigma³ ||h_N||_C² ||g_N||_C²
                       +sigma^4 ||g_N||_C²²]/epsilon.  (P31)

One can take C_mix,1 to bound
2||Obs U_fu||+2||Obs U_u|| l0 ||Re Z_fu|| and C_mix,2 to bound
||Obs U_uu||+||Obs U_u|| l0 ||Re Z_uu|| on the stated ball.
The second-line constant also includes the product
||Obs U_u|| l0 C_K t² from (P30).
The C_2,C_3 are for the entire actual retuned map and therefore
include the implicit-control chain rule. Its inverse/geometry ball
must also hold. These are finite frozen-body constants obtained
from §9 and the complete differentiated weak equation. If ordinary
motion is present, expand C in (P28)-(P29); its derivatives and all
mixed products add with their actual norms.

One must NOT reuse the old unretuned m_N to assert the first line of
(P31). A newly chosen retuned sequence can use the norm of its full
first jet, which is superalgebraically small; this is a changed
amplitude selection, not a property proved for the frozen proposed
epsilon. For the question here, (P28)-(P31) are the actual tests.
At an endpoint where they hold, the drift in (S24) has order epsilon,
the same order as the intended phase response. Scaling the whole
carrier does not eliminate it.

For two signs K^+=lambda K0+L_r and K^-=lambda K0-L_r, linearity
of H gives the same common term -(lambda/4)Obs U_u L^-1H(K0)
and opposite r-dependent terms. Positivity/mean balance alone
does not set the common term to zero. This is why an unchanged
N37 target map cannot simply be attached to the retuned budget.
We neither prove nor assume infeasibility of the additional
positive-tensor equations H(K^+)=H(K^-)=0.

## 11. Physical parameter order and final audit

The order used throughout is:

1. inherit the actual ac6 output, n,h,u_h, unit incident p, all original
   rows/routes/mouths, complete Gram and master X/Yplus;
2. choose exposed support/collar within its EXISTING chart and extract
   the actual baseline/extension constants (S1)-(S3);
3. declare actual ordinary profiles and their full-wall extensions;
   no normalized actual-target profile bound is presumed;
4. compute r_P,r_G and the separate geometry/full-wall reserves;
   if roots are required, first pay the actual product ball and (P26);
5. use one actual balanced profile and its entire positive carrier
   tensor; choose N and epsilon satisfying (S13), geometry, and the
   appropriate approximation/Taylor tests;
6. evaluate the exact moving modal vector in (S15) when a small
   COMPLETE response is required; if moments are projected or roots
   retuned, use that altered map in the target problem;
7. charge all fixed C^j, inverse-map, area, scalar-normal, inner,
   outer, root, background and cumulative-prefix costs.

No subsequent line returns to step 1 to choose a different h or pair.
There is a positive small path neighborhood for the inverse and for
the optional root branch. This is concrete forward progress at the
frozen body. It does not prove the actual residual e0 lies in that
neighborhood after its true profile price and useful damping are paid.

Stress tests passed at author level: arbitrary Re Z variation is
allowed, but complex paths cannot use real flux positivity; global
ordinary motion uses its own b/t debit; every Gram cross term and
third mode survives; the full inverse and global cavity response
remain resonant; area balance has an actual physical countertest;
moving moments include source transport; retuning changes numerical
roots and the physical response; all observation bounds use master
H² norms. No high-frequency numerical experiment is needed.

The target theorem and same-state nonlinear/cumulative affordability
remain OPEN. The precise new deliverable is the whole complete
inverse certificate plus its actual source and root ledgers.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# Result of the frozen-path inverse investigation

execution_backend: PHAROS. AUTHOR_RESEARCH / UNVERIFIED.
This entire S/P packet is a new author result. No gate was authorized.

The complete inverse can be protected along the actual exposed N37
path without the generic displacement allowance 1/K_D. The proof
keeps the full zero-moment complement and all three physical lifts.
Exposed support gives TWO t_h factors in the Schur perturbation; the
full real radiation Gram stays positive. Consequently the inverse
remains bounded by the explicit K_* of S(7), of scale t_h^-2, on an
exposed radius with no explicit t_h² factor. S(7a) also gives the
actual additional radius that preserves the literal old 2K_D cap.

For the compensated carrier this replaces the old inverse-driven
t_h^4 amplitude certificate by S(13). It is a sufficient allowance,
not a bound on optimal control or a proof that the actual target fits.
Full-wall ordinary motion is charged separately: the real-Gram
certificate permits a conservative C¹ size proportional to t_h,
with its actual full-wall extension price. Its certified K_* must be
compared to the old eligible-class cap if that literal cap is required.

The modal-load obstruction is distinct. Exact moving-state formulas
are S(15)-(17). N37 mean zero does not annihilate the three complex
moments in S(19). P6 proves this on the ACTUAL body: a constant
kappa_j/conj(q) would force an outgoing lift to equal a multiple of
conj(U_D) at infinity, contradicting the unit plane and positive Gram.
Two area-normalized physical bumps therefore give admissible balanced
profiles with nonzero modal load. This is not a claim that the
residual-selected profile has a nonzero or expensive moment.

Extra phase moment constraints are feasible as a finite-codimension
smooth profile restriction, with the actual finite-Gram projection
and its cost in P7. Their target occupancy is unpaid. Ordinary moment
correction has an explicit range/pseudoinverse test, including cavity
moment transport; no full-rank assumption is inserted.

The exact compensated Schur Hessian S(20) includes the (3,3) entry,
the full DtN, incoming conjugation and the finite-rank complementary
correction. Its averaged six-real-entry debit is H(K)/4 at the
epsilon scale. If the six root EQUATIONS must remain exact, P9
constructs a genuine local branch with cost O(t_h² A_1+B_1), subject
to the actual root-region margins. Old numerical roots are not called
retuned. P10 retains every first/second knob term and the surviving
phase-response drift -(1/4) Obs U_u L^-1 H(K).

The complete global response remains potentially O(t_h^-1) for
localized loads. Complete-wall conormal constants retain the actual
thin-channel and rounded-junction geometry. Preserving the inverse
does not remove these costs.

What remains unproved is the simultaneous actual-target/profile,
useful-damping, full conormal/geometry and cumulative-cost comparison
on this frozen first-H output. The native513 endpoint assumptions
are unchanged; no trajectory or exact equal-FF4 pair is produced.

Route worth continuing: YES, as a precise consumer input. The next
useful calculation is the actual residual-selected ordinary support
and moving modal vector, together with the relevant choice of
fixed-knob versus retuned target map. Repeating generic full-inverse
Neumann smallness or qualitative density would not resolve that test.

<!-- END RESULT.md -->

<!-- BEGIN PARAMETER_COST_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "baseline": {
    "fact": "ac6edaca56e3ddfa",
    "state": "literal first-H output (D*,B#)",
    "selection": "n,h,u_h,k,d and source design inherited, never reselected",
    "transmission": "t=h^3 exp(-mu_ch/h)>0",
    "incident": "p=exp(ik d.x), coefficient one",
    "modes": 3,
    "full_complement": true,
    "full_gram": true,
    "all_fluid": true
  },
  "order": [
    "Freeze the actual ac6 output, source design, unit plane, master observer and existing root values.",
    "Choose nested exposed support/collar inside the existing affc chart, separated from all mouths/routes/rounding/cavity/tuning.",
    "Extract q0,W0,L0,T0,g0,C_P,C_G,C_F and actual extension caps; declare ordinary profiles.",
    "Select independent geometry and inverse radii; if root equations are required pay the actual original-control product ball.",
    "Choose the whole balanced tensor/carrier, N and epsilon=theta e0 satisfying the displayed inequalities.",
    "Evaluate moving modal loads and all complete costs; use the retuned target map if roots are changed."
  ],
  "inverse": {
    "complement": "q0(C_P a+C_G b)<=1/2",
    "lift_change": "||w-w0||<=t delta; delta=D_P a+D_G b/t",
    "constants": "D_P=2q0 C_P L0; D_G=2q0 C_G W0",
    "radiation": "delta<=delta_*=min(1,sqrt(g0)/(2 C_F))",
    "full_gram": "F*F >= t^2 g0 I/4, all cross terms",
    "full_inverse": "K_*=2q0+4(W0+t delta_*)^2/(k g0 t^2)",
    "literal_old_cap": "For pure exposed b=0 also a<=K_D/C_res with C_res in S7a, then <=2K_D. Mixed path must check K_*<=2K_D or pay its exact difference.",
    "real_schur": "Re Z may vary; no unretuned roots asserted",
    "complex_taylor": "Separate normalized-M Neumann condition in P4; real Gram positivity not used at complex parameters"
  },
  "path": {
    "carrier": "rho_P(tau)=tau sqrt(epsilon N) h_N+tau^2 epsilon N g_N/2",
    "ordinary": "rho_G(tau)=tau^2 epsilon f_D",
    "outer": "rho_B(tau)=tau^2 epsilon f_B on actual B#, with true q_B",
    "whole_compensator": "g_N=H h_N^2+2h_N Re(Lambda_D(q h_N)/q)",
    "all_order_cost": "A_j<=A_H,j sqrt(epsilon)N^(j+1/2)+A_G,j epsilon N^(j+4); B_j<=A_F,j epsilon",
    "inverse_amplitude": "epsilon<=min(r_P^2/(4 A_H,1^2 N^3),r_P/(2 A_G,1 N^5),r_G/A_F,1)",
    "geometry_amplitude": "Separate C2 version with N^5,N^6 and actual geometry radii",
    "ordinary_inverse_allowance": "conservative r_G proportional to t, plus actual full-wall extension/geometry prices",
    "new_vs_old": "No explicit t^4 factor from inverse smallness in exposed carrier condition; no assertion that all other constants are favorable"
  },
  "source": {
    "load": "L_p fixed on sphere; beta=L_p(w)=4pi F(-d)",
    "full_solution": "u=v+w Z^-1 beta, v=Q(L_p|W); all moment sources cancel",
    "moving_modal_vector": "F_tau(w)=-dot B_tau(u_tau,w_tau)",
    "full_path_derivative": "dot u=Q(F_tau|W)+w Z^-1 F_tau(w)",
    "localized_global_cost": "[2q0+4W_*L_*/(k g0 t)]A",
    "generic_ordinary_path_cost": "K_* C_G' U_global B_1 (can carry t^-3)",
    "modal_phase": "m_j=(i/4) integral kappa_j r/conj(q)",
    "exposed_ordinary": "subtract integral kappa_j q f_D",
    "general_ordinary_transport": "add Z ell(V_f.grad U_D) as in P18",
    "small_response_test": "integral |F_tau(w)|<=C t^2 integral A_tau is sufficient for removing the explicit localized t^-1 factor; not automatic",
    "mean_countertest": "actual nonconstant kappa_j/conj(q), two physical area-normalized bumps",
    "moment_projection": "P19 finite real Gram of 1,Re/Im kappa_j/(t conj(q)); inverse-Gram cost retained; actual-target occupancy open"
  },
  "root": {
    "constraint": "Re Z(f,g,u_h+z)=t^2 A_m in the frozen reference-moment convention",
    "jacobian": "L=D_u Re Z(0,0,u_h), ||L^-1||<=l0",
    "checks": [
      "actual root/geometry region",
      "complete complement product ball",
      "C_L(a+b+r_u)<=1/(2l0)",
      "2l0 d(a,b)<=r_u",
      "P26 complete radiation condition after tuning extension"
    ],
    "drift_bound": "d(a,b)=C_rP t^2 a+C_rG b; |z|<=2l0 d",
    "path_cost": "integral |dot z|<=C_root(t^2 A_1+B_1)",
    "all_order_geometry": "additional C_tune,j C_root(t^2 A_1+B_1)",
    "exact_phase_debit": "D_N in S20; N Re D_N=H(K)/2+O(C_K t^2/N)",
    "effective_response_drift": "-(1/4) Obs U_u L^-1 H(K), plus ordinary and all mixed terms",
    "jet_scope": "P28-P31; old unretuned m_N is not automatically a retuned first-jet certificate"
  },
  "complete_physical_costs": {
    "scalar_conormal": "q_tau o Theta=lambda_tau partial_nu u_tau",
    "area": "dS_tau=det(DTheta) lambda_tau dS, lambda_tau=|DTheta^-T nu|",
    "whole_wall": "P14 includes actual full-wall atlas/collars, high derivatives, t^-1 localized and generic remote costs",
    "outer": "separate complete B# solver and true q_B",
    "prefix": "first H paid outer prefix retained; inner prefix zero",
    "cumulative": "not established; native513 endpoint hypotheses unchanged"
  },
  "first_unpaid_arrow": "Actual residual-selected profiles, useful damping, moving moments, full physical costs and cumulative allowances on this same frozen output.",
  "numeric_pass_fail": "Not available: native source is existential and no numeric instance/profile data were supplied; no parameter reselection was made."
}

<!-- END PARAMETER_COST_LEDGER.json -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Source, scope and reading ledger

execution_backend: PHAROS. Reading is not independent verification.

Current steering was read before the proof: TASK.md; PROBLEM.md;
expert_guidance/GUIDANCE.md current header and relevant current sections;
OPERATOR.md current first45 lines; current activation
PARALLEL24_COMMON.md and INTERFACE.md in full; pinned
PHAROS_LONG_TERM_TASK.md in full; SOURCE_INDEX.md first55 lines.
The long historical guidance archive was not re-reviewed in full.
The latest TASK and current common instruction prohibit a gate and
private-memory access; both were obeyed. Sources and working deductions
are preserved in this new public author packet instead.

Native retrievals:

| Native fact | Scope read and used |
|---|---|
| ac6edaca56e3ddfa | Complete statement; P6.1 and P8.1-P8.2 freshly read. Actual frozen first-H output, original root/complement/Gram/aperture thresholds, exposed chart and literal inner inverse test. |
| affc6ad13adab66d | Full native S/P saved; P6 complete source/root/complement/aperture mechanism freshly read through (6.5), and exposed mechanisms recalled from preserved R2 reading and ac6 P8. No claim of another entire proof review. |
| edd0edcc980e8fcc | Full native S/P saved. P1-P6 and P8 beginning read freshly in full at their relevant scope. The prebranch complete form/complement and two-sided identity motivate the new proof. Its retuned theorem is never relabeled fixed-knob. |
| 91c17995419db195 | Full native S/P saved. Complete statement, P5, P6d-P6e/P7 test scope and P8 cost passages read/recalled. Uses complete compensator, finite-phase calculus and arbitrary fixed complex tests, not free target occupancy. |
| 9c6765dbbdd8695f | Full native S/P saved. Part I0/I2 and II4 freshly read; II1/II2/II5 mechanisms recalled from prior complete source ledger. Complete weak inverse, all-harmonic sphere, separated Green kernel and correct scalar-normal pullback. |
| edce6d1507222d53 | Full native S/P saved; statement Part1 and convention freshly read. Complete outgoing source/Green/FF4 convention only. |
| 51343c4890a489e9 | Prior saved native statement and TASK's exact scope retained. Only a boundary distinction: its literal endpoint hypotheses are not altered. No endpoint proof is imported. |

Awareness, never a correctness premise:

- Own R3 AUTHOR504320fe8fcbfb0e and obstacle7da2c5cdaa047f78
  located by native GM search; full existing source ledger and helper
  INNER_PHASE_INVERSE_BUDGET_ADVICE.md read. R3 files are unchanged.
- Own R2 AUTHORa6d61530ec489372 homogeneous carrier/whole compensator
  costs recalled; all costs required here are reconstructed in P3.
- R36 AUTHORaaf41e13aec2cb9c retrieved natively and saved in full.
  Its statement notation and complete P5-P6 tensor/root mechanism
  read at exact scope. The needed exact Hessian and symbol calculation
  are reconstructed in P8-P10, not cited as an accepted theorem.
- R37/R39 summaries were located to avoid claiming the local forward
  mechanism as novel or redoing their entire regularity scope.
  No global author theorem from those packets is used.

New work relative to those sources:

1. An explicit full V*->V inverse certificate on the actual real
   phase path, including separate generic ordinary motion, by complete
   radiation singular values rather than small normalized Re Z.
2. A literal 2K_D local inverse-difference radius and its amplitude
   comparison at the frozen first-H body.
3. Exact complete path-load identities and transport correction for
   arbitrary ordinary motion.
4. Actual-body countertest to automatic modal cancellation, together
   with a priced finite-Gram phase-moment projection.
5. One coherent root/inverse/physical-cost ledger, distinguishing
   fixed-knob and actual retuned maps at finite N.

Skills read/applied: query-memory, obtain-immediate-conclusions,
direct-proving, construct-counterexamples. One whole author object is
required by the current task; no intermediate fact fragments were
published. No external literature result was needed beyond the exact
native predecessors. No browser retrieval or computation was run.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Whole-packet self-audit

AUTHOR_RESEARCH only. This is not an independent verification verdict.

- Native source status: ac6, affc, 91c, edd0, 9c and edce are retrieved
  from the native graph. Their preserved historical author headers are
  not edited. R36 and helper advice remain unverified awareness.
- The frozen n,h and original first-H pair are never reselected.
  Baseline caps are reconstructed from their actual same-root inputs,
  not from an unrelated eventual small-h threshold.
- The real-Gram proof applies to real physical paths. A distinct
  normalized-Schur complex ball is used only when Taylor bounds need it.
- The full inverse is still O(t^-2); all of W and the three moment
  coordinates occur in the exact inverse formula. Its two moment
  sources cancel exactly. No projection replaces the physical PDE.
- The literal 2K_D requirement has its own S(7a) comparison. A generic
  mixed-path K_* is not silently identified with that old cap.
- For ordinary motions outside the exposed collar the b/t debit is
  retained. Arbitrary full-wall source/field/conormal costs can remain
  large. All extension norms and complete collar constants are paid.
- The original load is fixed only on the enclosing sphere. Its modal
  vector changes with the lifts, and its Wronskian relation to the
  complete far-field columns is retained.
- All complex bilinear signs in the moment formula were checked by
  Green's identity with fluid wall normal -nu. Material source
  transport is included for generic ordinary motion, P(18).
- The mean-zero countertest is on the actual physical body and is only
  a counterexample to universal automatic moment cancellation.
  It supplies neither a uniform lower bound nor a no-go for the target.
- The finite-Gram projection removes at most seven real functionals
  and has a nontrivial smooth kernel. Its price and its change of
  physical response are explicit. It does not solve the target inverse.
- The curvature terms in the compensated Schur Hessian cancel.
  The remaining exact DtN/moment correction and the full (3,3) entry
  remain. The tensor calculation is reconstructed internally.
- Actual root restoration uses the six original controls and changes
  their values. Its root-region reserve, derivative cap, geometry,
  full-Gram test, and all implicit-chain terms are separate checks.
- The retuned first-jet error cannot use the old unretuned m_N without
  a comparison. P(31) states this explicitly. The drift survives.
- Full scalar normal and physical area Jacobians are distinct and
  correctly retained. Master FF4 and annular H² observation bounds
  come from differentiated separated sphere kernels.
- No mathematical computation, external source theorem, fact_submit,
  new actor, Goal operation, account/configuration access, private
  memory access or automatic successor occurred.
- No residual decrease, first reentry, cumulative endpoint or exact
  pair is newly claimed. The route status is not an acceptance verdict.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "round": "closurebudget R4",
  "status": "AUTHOR_UNVERIFIED_COMPLETE",
  "baseline_unchanged": true,
  "new_verified_facts": [],
  "new_author_results": [
    "Complete real-path inverse certificate, S7, and literal 2K_D pure-exposed radius S7a",
    "Actual-body failure of automatic mean-zero modal cancellation",
    "Finite-Gram phase moment projection and paid six-root branch with changed physical response"
  ],
  "first_unpaid_arrow": "Actual residual-selected profiles, useful damping, moving moments, full physical costs and cumulative allowances on this same frozen output.",
  "route_worth_continuing": "yes",
  "gate_authorized": false,
  "gate_invoked": false,
  "computation": false,
  "private_memory_access": false,
  "goal_mutation": false,
  "new_actors": false,
  "automatic_successor": false
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  AC6[Native ac6: frozen first H] --> B[Actual baseline caps and exposed patch]
  AFFC[Native affc: same-root source and full aperture measures] --> B
  INV[Native 9c and edce: full weak form, kernels and flux] --> I[Author full inverse certificate]
  R35[Native edd0: prebranch complement and localized identity] --> I
  B --> I
  N37[Native 91c: whole compensated phase and finite-phase calculus] --> P[Actual path amplitude and exact modal tests]
  I --> P
  P --> RT[Paid optional six-root branch and response drift]
  P --> COST[Complete geometry, field and conormal ledger]
  RT --> COST
  COST --> OPEN[OPEN: actual-target affordability and cumulative consumer]

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN WORKING_NOTES.md -->

# Public working record for this bounded round

TASK forbids private-memory access. This file preserves the reasoning
and branch decisions as part of the public author packet.

Started from the R3 inverse bottleneck and the inner-phase budget
advice. Checked the actual native R35 prebranch proof rather than
importing a retuned observation theorem. Reconstructed its two-lift
Schur identity on the frozen ac6 body.

First candidate: normalized M perturbation small. It works for exposed
motion, but gives an unnecessary b/t² penalty for arbitrary ordinary
motion. Replaced the REAL-path inverse step by direct complete Gram
positivity, giving the explicit b/t receiver debit. Complex-parameter
Taylor bounds still use their own small normalized-M ball.

Second check: preserved inverse does not imply small complete forced
response. Differentiated v,w,beta,Z,alpha exactly; the key vector is
-dot B(u,w), with original incident loading and full complement.
This retains localized t^-1 and generic remote response costs.

Third check: mean-zero alone. Direct Cauchy continuation proves each
actual kappa_j/conj(q) nonconstant on an exposed open patch. Two
area-normalized bumps supply a physical balanced profile countertest.
This is a counterexample to the automatic-cancellation assertion only.

Additional moment kernels exist and are explicitly projectable, but
their actual-target occupancy is not known. Root constraints are
different; computed the finite-N complete Schur Hessian and rebuilt
the tensor average from native N37 calculus. Paid an actual six-root
branch and kept its drift in the response.

Self-audit added the literal old 2K_D comparison, the generic ordinary
moment-transport term and the retuned first-jet error test. These
prevent silently enlarging the eligible class or reusing the old
amplitude sequence for a changed map.

No numerical experiment was needed. The remaining work is target
consumption of this improved inverse radius together with actual
profiles/moving moments/full costs, not another qualitative density
or conditional-endpoint statement.

<!-- END WORKING_NOTES.md -->


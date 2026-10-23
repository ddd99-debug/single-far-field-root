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

# Whole-wall transport on a fixed exterior observer, and the unpaid migration budget

Execution backend: PHAROS. Worker stage11r2b, continuation round38.
Status: AUTHOR_RESEARCH; no native submission or acceptance. This is a
geometry/forward candidate and a precise incomplete return for H. It does
not assert H, qualify a design for H, or construct an equal-FF4 pair.

## Physical objects and the observer chosen before the seed

Fix k>0 and d in S² and retain p(x)=exp(ik d·x), with coefficient one.
A legal CB material is a nonempty bounded path-connected open subset of
R³ with connected compact embedded one-sided C∞ complete boundary and
connected own exterior. For each such J let U_J=p+s_J be its complete
sound-soft solution, let ν_J point from material into fluid, and put
q_J=∂ν_J U_J. The outgoing scattered field has the FF4 expansion
s_J(rω)=exp(ikr)F_J(ω)/(4πr)+O(r^-2), for every real ω in S².

Use the master INTERFACE fixed at 18:56 UTC, before seed qualification.
Set R_s=44/k, R=45/k and

    A_obs={x:50/k<|x|<52/k},
    A_plus={x:46/k<|x|<54/k},
    ||v||_X=(||v||_{H²(A_obs)}²+||F_v||_{H²(S²)}²)^(1/2). (S1)

The corresponding Y_plus norm replaces A_obs by A_plus. The proof
also gives its forward upper bounds, with its own operator constant;
it does not infer a relative Y_plus/X bound.

X is the real Hilbert observation norm of outgoing Helmholtz fields on |x|>R,
identified by their actual field and FF4 pair. Its completion may be
used. These domains and both norm weights are fixed now. No complex
spatial or angular enlargement is asserted. All deformations below
are the identity outside B_{R_s}; the same complete observer works
throughout every path.

Take any ONE actual finite-design, positive-h seed (D_*,B_*) supplied
by fact_id 0344a2af43a272ae, at the precise be009316fe50f7a8 construction.
The word seed here means accepted seed eligibility, not H eligibility.
Both bodies lie inside B_{40/k}; B_* is the torus of major radius
32/k and minor radius 8/k. Write δ>0 for its separation reserve,
ρ_*>0 for the smaller complete wall reach, and c_*>0 for a radius
of embedded balls along each protected interior portion of every
open channel. The mouths and their connections are part of the
same full fluid. The accepted values permit
ρ_*≥c_m h²/k and c_*≥c'_m h/k after decreasing the positive constants.
The common fluid is G_{B_*}; B_*\closure(D_*) is also connected.
Put R_*=U_{B_*}-U_{D_*}, e_*=||R_*||_X, and let Ψ be the accepted
exposed phase chart with constants λ,r and its larger protected patch.

## A noncircular geometric and forward class

Let Φ be an orientation-preserving smooth ambient diffeomorphism,
isotopic to the identity through maps fixed outside B_{R_s}. Its
images are D_Φ=Φ(D_*), B_Φ=Φ(B_*). Fix beforehand lower and upper
bounds l>0, L≥1, K_j<∞ for the derivative orders being controlled,
with

    |Φ(x)-Φ(y)|≥l|x-y|,  ||DΦ||∞≤L,
    ||D^j Φ||∞≤K_j (j≥2).                                (S2)

Here and below a finite-order assertion uses only finitely many K_j;
smoothness, not a uniform bound in j, is required. An infinite list
of bounds is optional and is not identified with a Gevrey class.

For J in {D_*,B_*}, let Ω_J=B_R\closure(J) and
V_J={u in H¹(Ω_J):u|∂J=0}, with its ordinary H¹ norm. Put
F=DΦ, n=det F, A=n F^-1 F^-T. On V_J define

    B_{J,Φ}(u,v)=∫ΩJ(A∇u·∇bar(v)-k²n u bar(v))
                    -<T_R γ_Ru,γ_Rv>,
    ℓ_{p,J}(v)=<∂r p-T_Rp,γ_Rv>,                         (S3)

where T_R is the full outgoing exterior-sphere DtN, including all
spherical harmonics. Let M_J(Φ)=||B_{J,Φ}^-1||_{V_J*→V_J}.
The input class may require M_J(Φ)≤Mbar_J and explicit C¹ margins
on q_{D_Φ}∘Φ∘Ψ. These are tests on an actual operator and field;
no approximation price, successful output, root or decreasing
residual is in the definition. For instance requiring
||q_{D_Φ}∘Φ∘Ψ-q_{D_*}∘Ψ||_{C¹}≤ε_q, with ε_q as in P§7,
is a forward/phase test independent of H. The original identity
map satisfies strict versions of appropriately chosen bounds.

This class allows full ordinary inner AND outer normal velocities.
Every pair of real smooth functions on the two complete walls
extends to one smooth ambient velocity in their disjoint collars.
No housing open patch is fixed by definition. This removes the
specific stationary-J/fixed-B restriction; it does not prove that
the resulting class contains a root or a net-improving endpoint.

## Candidate forward and geometry conclusions

1. Every image pair is legal, strictly nested, and has connected
shell and common fluid G_{B_Φ}. Its wall separation is at least
lδ and its channel ball radii at least lc_*. A complete wall reach
lower bound is

    ρ(Φ)≥l²/(L/ρ_*+K_2).                                (S4)

The exact surface Jacobian and scalar conormal pullback are

    J_Γ=det(F)|F^-Tν_J|,
    q_{J_Φ}∘Φ=|F^-Tν_J| ∂ν_J w_{J,Φ},
    w_{J,Φ}=B_{J,Φ}^-1 ℓ_{p,J}.                          (S5)

In particular q_{B_Φ} is the actual outer conormal. It is not a
normal derivative of U_{D_Φ} on the outer wall.

2. The complete residual map Fcal(Φ)=(U_{B_Φ}-U_{D_Φ})|_X is C³
in each local C¹ ambient chart. For smooth shape directions its
actual derivative at any pair is

    D R[f_D,f_B]=E_D^+(q_D f_D)-E_B^+(q_B f_B),            (S6)

for real normal velocities, with E_J^+ the complete outgoing
Dirichlet solution operator of J. No Schur matrix, source, receiver,
Gram or real reaction is frozen in (S3).

Here are explicit inverse-dependent C³ constants. For n≥0 put
d_n=3!L^(3-n)/(3-n)! for n≤3, and d_n=0 otherwise, and

    a_n=Σ_{r+s+t=n} n!/(r!s!t!) d_r s!t! l^(-s-t-2),
    C_n=a_n+k²d_n.                                       (S7)

The sum only uses r≤3. Use one upper bound F_p for both ||ℓ_{p,J}||
and an outer trace/output constant O_X, defined and bounded in P§3.
On a segment with the same l,L and inverse bounds M_J set

    W_{0,J}=M_J F_p,
    W_{1,J}=F_p M_J² C_1,
    W_{2,J}=F_p(2M_J³C_1²+M_J²C_2),
    W_{3,J}=F_p(6M_J⁴C_1³+6M_J³C_1C_2+M_J²C_3).

Then ||D^n Fcal||≤O_X(W_{n,D}+W_{n,B}) for 1≤n≤3,
using C¹ ambient directions. The full second-order Taylor remainder
is at most O_X(W_{3,D}+W_{3,B})||V||_{C¹}³/6. The first-order
remainder uses the analogous W_2 coefficient divided by two.
These are bounds on the complete physical problem, and are not
asserted uniform in m,h or sharp on a special target.

3. For each fixed j, whole-wall scalar conormals are locally C¹ in
C^{j+4} ambient maps into C^j of the fixed complete reference wall.
P§6 supplies the finite-order constants in terms of M_J, the
explicit coefficient derivatives, fixed collar elliptic/trace
constants and geometric jets. In particular a path has

    ||q_{J,Φ_t}∘Φ_t-q_{J,Φ_0}∘Φ_0||_{C^j}
       ≤∫₀ᵗ K_{q,j,J}(s)||dot Φ_s||_{C^{j+4}} ds.        (S8)

Area, profiles, coordinates, inverse coordinates and finite regraph
costs are given by the partition recurrences in P§§1–2. They include
the whole wall, mouths, channels and tuning supports. Mean-zero
profiles use physical area; simple composition alone need not
preserve their mean. No R18 regularity reset follows from (S8).

4. For any smooth finite ambient flow in this class, all the above
costs hold through a finite sequence of ordinary graph charts.
The maximum residual is bounded by

    sup_t e_t ≤ e_*+C_mig,
    C_mig=O_X F_p∫ C_1(t)(M_D(t)²+M_B(t)²)
                                      ||dot Φ_t||_{C¹}dt. (S9)

P§6 bounds complete source total variations and higher q norms on
the same path. Compactness of a specified smooth legal path makes
its inverse and finite-order costs finite. This gives no comparison
of C_mig with e_* and no residual decrease.

5. The observer comparison from the accepted historical norm Y is
paid by an enclosing toroidal surface in its fixed collar:

    ||U_{B_*}-U_{D_*}||_X ≤ C_cmp ||U_{B_*}-U_{D_*}||_Y,   (S10)

where C_cmp depends only on k, the fixed torus, δ and its fixed
complex width η, before m,h. The full angular H² cost is obtained
from the complete source-surface representation, not from a C⁰
far-field estimate alone. This one-way comparison is not a
relative estimate of inner traces by X.

## Explicit finite migration test and the exact failure

Choose one smooth radial cutoff χ, equal to one on |x|≤42/k and
zero on |x|≥44/k. Let Φ_t be the time-t flow of
v(x)=aχ(x)x, with a=10^-3, 0≤t≤1. On both bodies Φ_t(x)=λ_t x,
λ_t=exp(at). The path is a concrete full-wall motion: its gap,
channel ball radii and reach there are respectively λ_t times
their initial values; all topology and the fixed observer persist.
It can exceed the initial h² reach and needs no global single
normal-graph assertion. The solution identities are exactly

    U_{λJ,k}(λx)=U_{J,λk}(x),
    q_{λJ,k}(λy)=λ^-1 q_{J,λk}(y),
    F_{λJ,k}=λ F_{J,λk}.                                 (S11)

The right sides are analytic comparison problems on the fixed
reference body. Every physical pair along the path uses the same
original k,d,p; this identity does not add incident measurements.

This is a geometrically legal test corridor, NOT an H corridor.
Neither its endpoint residual nor its phase-chart margin is paid:
0344 supplies small mismatch at k, not a relative bound on the
frequency interval [k,exp(a)k]. Its path maximum is (S9), with
the actual full inverse on this path. No endpoint root is assumed.

The seed's generic complete inverse has the scale

    c_m t_h^-2 ≤ M_D(Id) ≤ C_m(1+t_h^-2),
    t_h=h³ exp(-μ/h),                                    (S12)

up to the fixed pullback norm equivalence; P§8 reconstructs the
two bounds from the entire accepted three-moment/complement split.
Consequently the generic Neumann-series whole-wall test gives the
sufficient bound ||Φ-Id||_{C¹}≤c_m t_h², before graph-extension
and q costs. This is a conservative certificate, NOT
a necessary wall-displacement bound or an optimal response price.
No estimate in the supplied seed compares its own residual to
this certificate or bounds the complete migration at the scale
of that residual. Localized R35 cancellation does not extend it.

The first unpaid geometric/forward arrow is therefore an ACTUAL
whole-wall local step or finite itinerary, on one fixed m,h, with the required geometry
and phase margins AND a forward/residual ledger compatible with
the original e_* net budget. The present formulas let a proposed
itinerary be tested but do not select one or make it affordable.
An exact-endpoint no-root screen does not by itself exclude a first
halving step; leaving every small neighborhood is not an added H
requirement here. Target approximation price and full regularity reentry remain
the other lanes' questions. This return is CHECKPOINT / H UNPROVED.

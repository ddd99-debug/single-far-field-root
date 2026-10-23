# Complete stage11r2b38 whole-wall geometry/forward return

AUTHOR_RESEARCH. H eligibility remains unproved. No native gate authorized.

<!-- BEGIN S.md -->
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

<!-- END S.md -->

<!-- BEGIN P.md -->
# Complete candidate proof and the first unpaid arrow

AUTHOR_RESEARCH. This entire argument is one candidate for the main
consumer, not a collection of accepted intermediate facts. No gate is
authorized. The accepted inputs are identified by fact_id; author A42,
R36, R37 and the task diagnostics are used as questions/method credit,
not as mathematical premises.

## 0. The stationary-housing screen, at its actual scope

Use the seed notation in S. Accepted be009316fe50f7a8 and
0344a2af43a272ae supply the actual continuation W=U_B to G_C, with
C the torus of minor radius b=8/k-δ, and an untouched exposed
housing neighborhood. These are conclusions of the accepted full
physical construction, including its original load and all modes.

We reconstruct the small A42 screen needed here. On the layer
B\closure(C), use toroidal angular coordinates and normal depth
0<s<δ. The volume factor is

    J_s=(a-s)(R_0+(a-s)cos θ), R_0=32/k, a=8/k.

Since δ≤1/(2k), its minimum/maximum ratio is at least 21/40.
For u with zero trace on both walls, the interval Dirichlet
inequality on every normal segment, followed by integration in
the two angles, gives

    ∫|∇u|²≥(21/40)π²δ^-2 ∫|u|²>k²∫|u|².               (0.1)

Tangential energy is nonnegative. If g=W|∂C vanished identically,
the Helmholtz energy identity and (0.1) would give W=0 in the
layer, hence U_B=0 in its connected exterior by analytic
continuation. Along x=td the original plane gives
U_B(td)=exp(ikt)+O(t^-1), a contradiction. Thus g is not zero.
It is analytic on the connected analytic torus, so neither its
complex pair nor its modulus can vanish on a whole open patch
unless g vanishes identically. In particular every eligible
untouched open patch J contains an x_0 with W(x_0)≠0.

At the seed, G_C is a connected subset of G_D and is connected
to G_B through the complete toroidal layer. If its residual had
zero complete far field, Rellich and continuation in this actual
G_C would give U_D=W up to J. Their traces there would give
0=g|J, a contradiction. Consequently e_*>0. This reasoning uses
no equality on an unconnected hidden fluid component.

The same local obstruction applies to a fixed B and a retained
wall patch meeting a ball V with |W|≥a_0>0 only when that patch's
fluid side is in the known domain of W and in the component of
that domain intersected with the new exterior which reaches
infinity. It does not apply by assertion across material. This
is exactly the necessary scope of the packet's local nonzero
housing zone; no lower movement amount δ or h² is inferred.

The class of S contains arbitrary smooth velocities on both
complete walls. The extension in §2 acts on J as well as on the
mouths, tubes, cavity and outer wall. B is an actual movable
material. Thus this class is not the stationary-J/fixed-B class.
It does not follow that a root occurs in it. For a moved outer
body we never continue the old W to an inner wall: our common
fluid for data comparison is always the actual G_{B_Φ}.
This is an EXACT-ENDPOINT screen. It does not rule out a first
fixed-fraction H improvement inside such a neighborhood and does
not oblige a first H step to leave every nonzero housing ball.
This completes the screen; none of the remaining proof is a
general impossibility argument.

## 1. Complete topology, reach, channels and ambient cost

A global ambient diffeomorphism maps the full material, its
complete boundary, its material side and its own exterior
bijectively to the corresponding new objects. Therefore it
preserves all connectedness, embeddedness, one-sidedness and
nonemptiness assertions. It also maps
B_*\closure(D_*) onto B_Φ\closure(D_Φ). Strict containment and
the lower Lipschitz bound give wall distance at least lδ.
Because D_Φ is contained in B_Φ, the common own-fluid intersection
is G_{B_Φ}, connected and unbounded. Hidden channels of G_D
remain part of that body's own connected fluid; they are not
silently identified with G_B.

Here is a quantitative reach argument, including nonlocal sheets.
For either reference wall Γ of reach at least ρ_*, tangent balls
of radius ρ_* on both sides imply, for x,y in Γ,

    |ν(x)·(y-x)|≤|y-x|²/(2ρ_*).                           (1.1)

One can use any smaller radius then pass to the endpoint. The
normal at Φ(x) is F(x)^-Tν(x)/|F(x)^-Tν(x)|. Taylor's formula
with the global second derivative bound gives

    Φ(y)-Φ(x)=F(x)(y-x)+r,
    |r|≤K_2|y-x|²/2.

Also |F^-Tν|≥1/L. Dotting with the new unit normal and using
(1.1) bounds the absolute normal chord by
(L/ρ_*+K_2)|y-x|²/2. The lower Lipschitz bound replaces
|y-x|² by l^-2|Φ(y)-Φ(x)|². Thus every image chord obeys
the tangent-ball inequality with radius ρ'=l²/(L/ρ_*+K_2).

To see why this controls global reach, let z have distance less
than ρ' from the compact image wall and let x' be a nearest
point. Its chord to z is sν(x'), |s|<ρ'. For every other y',

    |z-y'|²-|z-x'|²
       =|y'-x'|²-2sν(x')·(y'-x')
       ≥(1-|s|/ρ')|y'-x'|²>0.

The nearest point is unique. The limiting chord inequality also
bounds the principal curvatures by 1/ρ', so the normal-coordinate
map is nonsingular for |s|<ρ'. This proves the full normal tubular
radius, not just a curvature estimate.

If an initial open fluid ball B_c(z) lies in a channel, the
image contains B_{lc}(Φ(z)): the inverse map is l^-1-Lipschitz.
Its image remains connected to both mouth neighborhoods. This
is a channel thickness certificate that is meaningful after a
noncircular deformation; no circular-radius parametrization is
asserted for the image. Protected centerline subsegments and
overlapping endpoint neighborhoods cover each complete channel.
All their positive distances and overlaps are transported in
the same way. The area element is the two-dimensional cofactor
Jacobian J_Γ=det(F)|F^-Tν|, between l² and L².

We give a finite-order cost calculus to make repeated coordinate
changes explicit. Derivative tensors use operator norms. Let
P_j be the set of partitions of {1,...,j}. If derivatives of f
and g are bounded by a_i and b_i on the relevant domains, then

    ||D^j(f∘g)||≤Comp_j(a,b)
       :=Σ_{π∈P_j} a_|π| ∏_{B∈π} b_|B|.                (1.2)

This follows by differentiating once and recording whether the
new derivative hits the outer derivative or a preexisting
derivative of g; those possibilities generate each labelled
partition exactly once. Zeroth-order sup norms are evaluated
on the actual image. For a diffeomorphism with minimum singular
value l and derivative bounds K_i, its inverse bounds satisfy

    H_1=l^-1,
    H_j=l^-1 Σ_{π∈P_j, |π|≥2}K_|π|∏_{B∈π}H_|B|,
       j≥2.                                             (1.3)

Indeed differentiate Φ∘Φ^-1=Id j times and isolate
DΦ D^jΦ^-1; all other blocks have sizes below j. These
recurrences include all mixed terms. They will also apply to
surface coordinates after including the finite atlas maps.

For a time-dependent compactly supported smooth velocity v_t,
let Φ_t solve dot Φ_t=v_t∘Φ_t and put
v_i(t)=||D^i v_t||∞, L_1(t)=∫₀ᵗv_1(s)ds. Directly integrating
the two-point equation and its derivative gives

    e^-L1(t)|x-y|≤|Φ_t(x)-Φ_t(y)|≤e^L1(t)|x-y|,
    ||Φ_t-Id||∞≤∫₀ᵗv_0,
    A_1(t)=e^L1(t).

For j≥2, finite admissible upper bounds are recursively

    A_j(t)=∫₀ᵗ exp(∫_s^t v_1)
           Σ_{π∈P_j, |π|≥2}v_|π|(s)∏_{B∈π}A_|B|(s)ds. (1.4)

The initial higher derivatives vanish. Differentiate the flow
equation and apply (1.2), then variation of constants, to prove
(1.4). This gives each required fixed C^j cost on the same
reference ambient space; (1.3) gives all inverse costs. The
finite partition sums, time integrals and geometric constants
are part of the ledger, not suppressed as a free composition.

## 2. Independent full-wall controls and finite regraphs

At a current pair choose complete normal collars of widths

    b_J<min(reach(∂J)/4, gap/8,
                 dist(∂J,R³\B_Rs)/4).

The two collars are disjoint. With a fixed smooth cutoff ζ equal
to one near zero and zero for |s|≥1, set on each collar

    V(y+sν_J(y))=ζ(s/b_J) f_J(y)ν_J(y).                  (2.1)

Extend by zero and add the two disjoint extensions. This realizes
any prescribed pair of real smooth normal velocities, including
values on all mouths, channels and tuning supports. The only
smallness needed for the linear path Id+tV to be a diffeomorphism
is, for example, ||DV||∞<1/2; the global contraction argument
x=y-tV(x) proves bijectivity. Shape-space control restrictions
from a later phase construction are extra and are not assumed
by this geometric assertion.

For precision define Ext_{J,j} to be the operator norm of the
explicit linear map (2.1) from the fixed physical C^j wall norm
to C^j of its ambient collar. It is bounded from the following
finite data: the derivatives through j of the wall's normal
coordinate charts and their inverses, of ν_J, and of ζ; every
normal-cutoff derivative contributes b_J^-i. Applying the
Leibniz rule and (1.2) gives, for a sufficiently large constant
C_j depending only on dimension and the chosen finite atlas,

    Ext_{J,j}≤C_j(1+b_J^-1)^j
       (1+||ν_J||_{C^j}+||Ξ_J||_{C^j}
                              +||Ξ_J^-1||_{C^j})^(2j+2). (2.2)

Here Ξ_J denotes the finite full three-dimensional normal
coordinate maps with compactly supported chart cutoffs; their
norms include those cutoffs. This overestimate follows by
bounding each of at most j+1 product factors and each partition
by the displayed maximum. Thus ||V||_{C^j} is at most
Σ_J Ext_{J,j}||f_J||_{C^j}. No h-independent Ext is asserted.

One global normal graph is unnecessary for a finite flow. To
quantify regraphing, fix a time t_i and its current complete
wall Γ_i. On a shorter interval put Ψ_t=Φ_t∘Φ_{t_i}^-1 and
V_t=Ψ_t-Id. Let π_i,d_i be the nearest projection and signed
distance on its normal collar. Define

    p_t=π_i∘Ψ_t|Γ_i,
    f_t=(d_i∘Ψ_t|Γ_i)∘p_t^-1.                            (2.3)

If ||V_t||∞<ρ_i/16 and
C_{π,i}(||DV_t||∞+||V_t||∞/ρ_i)<1/4, the projection in local
surface charts has derivative within 1/4 of the identity.
C_{π,i} is obtained by differentiating π_i and the fixed charts
on the collar of width ρ_i/4. It is a geometric constant with
no PDE dependence. The local inverse function theorem makes
p_t a local diffeomorphism. Its homotopy from the identity is
inside the same collar; on a compact connected wall its covering
degree is one. It is therefore a global diffeomorphism.
Formula (2.3) is the actual normal graph, after reparameterization.

Every derivative of p_t, its inverse and f_t is bounded by (1.2)
and (1.3), with the derivatives of π_i,d_i and the finite wall
charts inserted. In the coordinate inverse recurrence, replace
l by the coordinate minimum singular value ≥3/4. Derivatives
of π_i,d_i themselves follow from the inverse of
(y,s)↦y+sν_i(y); apply (1.3) to its three-dimensional coordinate
version on each compact chart. Thus each C^j regraph norm is a
finite stated polynomial in the current geometric jets, the
positive collar radius and ||Ψ_t||_{C^j}. A scalar wall field
changes coordinates by composition with p_t^-1 and pays (1.2).
The complete physical field on A_obs is unchanged by this
coordinate operation. It has exactly zero residual cost.

On a fixed smooth finite flow, (1.4) and (S4) give a common
ρ_min>0 and finite upper bounds on all needed chart derivatives.
Take C_π to dominate the finitely many projection constants at
the relevant finite derivative order. Set

    D_flow=∫₀¹(v_0/ρ_min+v_1)dt,
    τ=min(1/64,1/(64C_π)).

Subdivide so each interval's integral is ≤τ. Then the relative
map has displacement ≤ρ_min τ and derivative difference
≤exp(τ)-1≤2τ. The conditions above hold after increasing C_π
to cover these displayed numerical factors. At most
1+ceil(D_flow/τ) intervals suffice. Products of their chart
maps are bounded by iterating (1.2), or directly by the ambient
flow/inverse bounds. This is an explicit finite atlas procedure,
not a requirement that total migration be below the initial reach.

## 3. Fixed observer and historical-norm comparison

All maps are fixed near the sphere S_R, and every obstacle remains
inside B_Rs. For any outgoing field outside S_R, its trace z in
H^{1/2}(S_R) determines its complete field outside and its complete
FF4. In spherical harmonics its radial factors are
h_l^(1)(kr)/h_l^(1)(kR), for all l,m. None of the denominators
vanishes for kR>0 by the spherical Wronskian. At r≥46/k>R=45/k,
the series and its spatial derivatives through order two are
bounded maps from H^{1/2}(S_R) into H²(A_plus), and hence into
H²(A_obs). The reciprocal Hankel factor gives convergence of
the full far-field series with angular derivatives through order
two, in particular in H²(S²).
These full outgoing-sphere bounds, including their high harmonic
tail, are proved in accepted 9c6765dbbdd8695f, P I§0 and its
fixed-domain foundation. We use that construction, not a
truncation of the radiation operator.

Here is an explicit convergent operator-norm definition, if a
bound rather than the qualitative smoothing statement is wanted.
Use L²-normalized harmonics on the unit sphere and write a trace
z(Rω)=Σ z_lm Y_lm(ω), with its H^{1/2} norm defined by weights
(1+l(l+1))^(1/2), including the fixed R-dependent normalization.
For each basis trace, let P_lm be its full outgoing extension and
G_lm its FF4. A valid squared trace-to-Y_plus norm is bounded by

    Σ_lm (1+l(l+1))^(-1/2)
       [||P_lm||H2(A_plus)²+||G_lm||H2(S2)²].            (3.1)

This follows by the weighted Cauchy-Schwarz inequality in the
Hilbert output. The fixed-argument Hankel polynomial expansion
gives a geometric factor at most C(45/46)^l times a fixed
polynomial in l for the spatial term and a factorially decaying
factor for G_lm. The sum converges, with all low modes retained.
Sphere-area and the chosen Sobolev norm equivalence factors are
included. The identical sum on A_obs defines an X bound.

Equivalently a separated Green representation on a sphere
between 45/k and 46/k gives these bounds. Let O_ext,X and
O_ext,+ denote the two finite fixed trace/output bounds. The
trace norm of u in H¹(Ω_J) on S_R is at most T_*||u||H1,
using only the fixed obstacle-free collar
44/k<|x|<45/k. The same T_* works for D_* and B_* and all
finite designs. Define O_X=O_ext,X T_*, O_+=O_ext,+ T_* and
F_p=T_*||∂r p-T_Rp||H^-1/2(SR). These are actual fixed
sphere quantities, with no hidden shape/seed dependence.

For comparing the old seed norm, use the complete outer parallel
torus Σ_+ at normal distance δ/8 from ∂B. It lies strictly
inside the accepted real collar K. The outgoing seed residual
is defined on and outside Σ_+. If ||v||Y≤ε, its value there
is ≤ε, and its first real derivative is at most C_η ε by
the Cauchy estimate on a smaller complex disk in O_η; one can
take C_η=2sqrt(3)/η after restricting the coordinate disks.
Green representation on Σ_+ controls v and its spatial derivatives
through order two on A_plus. For example its kernel is the actual free outgoing
fundamental solution exp(ik|x-y|)/(4π|x-y|); its derivatives
through total order three are bounded since Σ_+ and A_plus have
fixed positive separation. Multiplying their suprema by area(Σ_+)
and the square root of volume(A_plus), and summing the finite
derivative components, gives C_near(k,δ,η). For the full angular
H² bound, take the FF4 coefficient of this same Green formula.
Its source kernels are exp(-ikω·y) and its y-normal derivative.
Their angular derivatives through order two are bounded by fixed
polynomials in k and supΣ+|y|. Thus the whole far-field H² norm
is bounded by C_far(k,Σ_+)(1+C_η)ε. This step is essential:
the historical C⁰ FF4 bound alone would not control angular H².
Taking the square root of the sum of the two squared constants
proves (S10), and also the one-way historical Y→Y_plus bound.

The initial 60/k H¹/max draft is preserved under
superseded_observer_draft/. No descent was proved or executed
there. Equations (3.1) and the full derivative source estimate
are the paid strengthening to the master 50/k–52/k H²/H²
Hilbert observation. The final S/P use only the master norm.

All surfaces and kernels used in this comparison were fixed
before m,h. This proves only Y→X on the actual seed outgoing
field. It does not bound q, inner traces, or a continued field
by X, and does not change X during an update.

## 4. The full physical weak problem and coefficient derivatives

Accepted 9c6765dbbdd8695f, P I§0 and II§§1–4, supplies the
complete exterior weak inverse, fixed-load pullback, collar
regularity and physical conormal construction. We reproduce
the equations and their quantitative consequences for both
complete bodies and finite paths.

The full outgoing sphere DtN has multipliers
k(h_l^(1))'(kR)/h_l^(1)(kR). Its imaginary parts are positive.
Replacing it by the Laplace multipliers -(l+1)/R and removing
the negative mass gives a coercive form. The volume mass and
the difference of the sphere operators are compact perturbations.
The imaginary energy identity, all harmonic coefficients and
unique continuation in the connected own exterior give zero
kernel. Thus the physical problem is invertible at every
smooth real image obstacle. Change of variables by Φ gives
exactly (S3). It keeps the entire Dirichlet wall and the entire
outgoing exterior, without an interior nonresonance assumption.

The load is fixed: Φ=Id near S_R and the same physical plane p
is used there. The solution of (S3) is therefore precisely
w_{J,Φ}=U_{J_Φ}∘Φ. No other incident solution has been inserted.
All changes of complete physical sources and resonant feedback
are inside the coefficients and inverse of B_{J,Φ}.

For a matrix F with singular values in [l,L], the determinant
derivative of order n≤3 is bounded by
d_n∏||E_i||, with d_n as in S. This follows by differentiating
its three columns; there are 3!/(3-n)! terms. It vanishes for
n>3. The matrix inverse derivative is exactly

    D^n(F^-1)[E_1,...,E_n]
      =(-1)^n Σ_{σ∈Sym(n)}F^-1 E_{σ1}F^-1 ... E_{σn}F^-1,

of norm at most n!l^(-n-1)∏||E_i||. Apply the product rule
to det(F)F^-1F^-T. Assigning the n labelled derivatives to
the three factors gives exactly a_n in (S7). With E_i=DV_i,
the resulting form derivative has norm at most
C_n∏||V_i||C1. Neither its volume mass nor its metric term
is omitted. These formulas also prove smooth dependence into
bounded operators V_J→V_J* on any open diffeomorphism chart.

At a fixed base the inverse extends to a neighborhood by its
Neumann series. If ||B_Φ-B_Φ0||≤1/(2M_J(Φ0)), its norm is
at most 2M_J(Φ0). This is an explicit local inverse certificate.
Along a specified smooth legal compact path, invertibility at
each point and local inverse continuity give a finite maximum
of M_J(t). This compactness statement supplies finiteness only;
the value of that maximum is not estimated by the initial
residual or the initial inverse without another argument.

## 5. All mixed response terms and the actual normal derivative

Differentiate B_Φ w_Φ=ℓ_p. For labelled directions with index
set I, write w_I for their mixed derivative and B_A for the
coefficient derivative on a subset A. Then exactly

    B_Φ w_I=-Σ_{∅≠A⊆I}B_A w_{I\A}.                    (5.1)

This identity contains every product and inverse derivative.
Taking norms gives
W_n≤M Σ_{r=1}^n binom(n,r) C_r W_{n-r}, W_0=MF_p.
Expanding n=1,2,3 gives the four W's printed in S. Since the
output trace/observer is fixed, applying O_X proves the C³
bounds. Taylor's integral remainder gives the cubic coefficient
1/6 and quadratic coefficient 1/2. The coefficient bounds
and inverse cap must hold on the whole segment, not merely
at its initial point.

This exact full-operator calculation is why no independent
assertion about keeping the Schur real part, old Gram, receiver,
load, or six-parameter root is needed. They are not used as
reduced coordinates in this proof. In particular the proof
does not import R37 or extend the R35 two-local-factor estimate
to mouths/tubes. If a consumer later chooses a retuned path,
that actual additional ambient displacement must enter (5.1).

To identify the physical derivative, let V have normal wall
component f and let z be its material derivative. The Eulerian
derivative z-V·∇U solves homogeneous Helmholtz in the physical
fluid, is outgoing, and has wall trace -fq. The wall trace
follows by differentiating U_t(Φ_t y)=0. Thus it equals
-E_J^+(qf). Subtracting inner from outer proves (S6), with the
actual q_B. A tangential component changes the material
parameterization but not this Eulerian shape response.

For completeness, at a purely normal base variation,

    dot(q∘Φ)=-Λ_J(qf)-H_J qf,
    H_J=div_Γν_J.                                       (5.2)

The first term is ∂ν of the Eulerian derivative. The second
is f∂ννU=-H_J qf since the wall trace and its tangential
derivatives vanish. The scalar conormal and the density
q dS must not be confused: the latter has an additional
H_J f q area term. Formula (S5) gives their exact nonlinear
versions. Since ∇w is normal on the reference zero wall,

    ν_new∘Φ=F^-Tν/|F^-Tν|,
    ∇U_new∘Φ=F^-T∇w,

whose dot product is (S5). There is no division by q anywhere.

## 6. Whole-wall finite-order regularity, source and path bounds

Here we specify the constants in (S8), including their potential
deterioration at the full thin-channel wall. Fix four nested
complete reference collars W_0⊂W_1⊂W_2⊂W_3 of Γ_J in Ω_J,
with positive separations of their artificial boundaries.
All their chart sizes and derivatives are recorded. They may
depend on the actual positive-h seed. For a fixed integer s≥2
set

    λ_ell=l³/L²,
    B_s=1+||A||W^{s-1,∞}+k²||n||W^{s-2,∞}.

The matrix formulas of §4 and the spatial partition rule (1.2)
bound B_s explicitly from l and the derivatives of Φ through
order s. Let P_s be a bound, computed by the same finite
differentiations, such that

    ||div(A'[V]∇w)+k²n'[V]w||H^{s-2}(Wi)
        ≤P_s||V||C^s ||w||H^s(Wi).                       (6.1)

The Leibniz rule proves (6.1): at most s-1 spatial derivatives
hit A'[V], at most s hit w, and at most s derivatives hit V.
The finite chart multipliers are included in P_s.

Let E_s dominate the local Dirichlet estimates on the three
nested collar pairs:

    ||w||H^s(Wi)≤E_s(||L_Φw||H^{s-2}(Wi+1)+||w||H1(ΩJ)),
    w|ΓJ=0,
    L_Φ=div(A∇·)+k²n.                                   (6.2)

Its dependencies are precisely λ_ell^-1, B_s, k, the fixed
collar separations and their chart/cutoff derivatives through
s+1. It is a local elliptic constant, not the full outgoing
inverse M_J. No uniformity in these data is claimed.

To justify (6.2), flatten a chart. Tangential difference
quotients tested against their opposite quotients give the
second derivatives with at least one tangential index, using
ellipticity to absorb the leading gradient and Cauchy bounds
for coefficient/cutoff commutators. The strong equation

    a^{33}∂33w=f-Σ_{(i,j)≠(3,3)}a^{ij}∂ijw
                     -Σ_{i,j}(∂i a^{ij})∂jw-k²nw

recovers the remaining second derivative, since a^{33} has
a positive lower bound determined by λ_ell and the chart.
Iterate tangential differentiation and then this normal
equation. At stage s the coefficient derivatives used are
at most s-1 and the forcing derivatives at most s-2.
Nested cutoffs bound lower local norms by the H¹ term on
the right. This is the complete-wall finite-order argument
of accepted 9c6765dbbdd8695f II§2, repeated at arbitrary
fixed s. It applies also on the mouth and rounding charts;
their small sizes enter E_s rather than being excluded.

This proof makes E_s a finite function of the displayed atlas
data. It does NOT evaluate it numerically on a selected design
or claim that the displayed inputs are h-independent. Defining
an inverse or a local elliptic constant is legitimate forward
accounting; treating an unevaluated value as an affordable H
constant would be an additional unpaid step.

For the actual homogeneous w, apply (6.2) on W_2⊂W_3:
||w||Hs(W2)≤E_s M F_p. For its derivative z, the local equation
is L_Φz=-L'_Φ[V]w and its global H¹ norm is at most
M²C_1F_p||V||C1. Hence on W_1

    ||z||Hs≤E_sF_p(M²C_1+P_sE_sM)||V||C^s.               (6.3)

For differences and derivative remainders the exact equations
are, with ΔL=L_{Φ+V}-L_Φ,

    L_Φ(w_{Φ+V}-w_Φ)=-ΔL w_{Φ+V},
    L_Φ(w_{Φ+V}-w_Φ-z)
      =-ΔL(w_{Φ+V}-w_Φ)-(ΔL-L'_Φ[V])w_Φ.                (6.4)

The first equation, (6.1) and the uniform homogeneous H^s
bound give a Lipschitz difference on W_1. The second, including
BOTH source terms, gives a quadratic remainder on W_0.
Subtract the differentiated equations at two bases to obtain
continuity of the derivative. Thus the assertions concern
Fréchet dependence, not just formal smooth paths.

Take s=j+4. Let T_{q,j} be the fixed trace/Sobolev norm from
H^s(W_0) to the C^j normal trace on Γ_J. It is finite because
the trace has Sobolev order s-3/2=j+5/2 on a surface of
dimension two. Put a_Φ=|F^-Tν_J| and let A_{q,j}, A'_{q,j}
bound its C^j norm and derivative norm from C^s maps to C^j.
The matrix inverse formula, the fixed normal jets and the
lower bound a_Φ≥1/L give these constants by finite product
and quotient differentiation. Absorb the ordinary C^j
product-rule constant into T_{q,j}. Then one admissible
constant in (S8) is

    K_{q,j,J}=T_{q,j}F_p[
        A_{q,j}E_s(M²C_1+P_sE_sM)+A'_{q,j}E_sM].        (6.5)

All factors, their domains and derivative orders have now
been specified. In particular
||q_new∘Φ||Cj≤T_{q,j}A_{q,j}E_sMF_p.
No assumption that an exposed-patch constant controls the
buried or mouth wall occurs here.

The complete physical source norm is bounded by

    ||q_new dS_new||TV
       ≤L² area(Γ_J) T_{q,0}A_{q,0}E_4 M F_p.            (6.6)

This is the entire wall source in the representation and FF4
identity of fact_id edce6d1507222d53, part1. Its normal,
original incident field and full far-field normalization
are exactly those in S. No hidden-fluid boundary is dropped.

Integrating the first derivative from §5 proves (S9). More
locally one may use the actual M_J(t) and coefficient bounds
at each time. Independently,

    e_t≤O_X F_p(M_D(t)+M_B(t)),                           (6.7)

because the plane cancels in the difference of total traces.
Use the smaller of (S9) and (6.7) if helpful. The same
argument with O_+ gives upper bounds in the master Y_plus.
It gives no relative Y_plus/X bound: the two upper bounds
cannot be divided to bound a ratio with a possibly small
denominator. These are upper bounds for the maximum residual/source during a path;
they contain no sign or net-improvement information.

## 7. Phase supports, physical area, and the boundary of reentry

Use the accepted chart Ψ and the exact stronger estimate in
0344 P§8: on |s|≤r,

    q_*(Ψ(s))=λ(s_1+i s_2)+E_*(s),
    ||E_*||C0≤λr/16,  ||DE_*||∞≤λ/16.                    (7.1)

If the transported scalar conormal differs in these chart
coordinates by at most λr/32 in value and λ/32 in derivative,
the new error in (7.1) is bounded by 3λr/32 and 3λ/32.
The zero equation s=-E(s)/λ is a contraction of the disk
of radius r/4 into itself; its derivative norm is ≤3/32,
and it has exactly one solution there. On the full chart
the derivative is invertible and integration on straight
segments gives injectivity. On r/2≤|s|≤r its error is at
most 3/16 of the main term and its angular derivative error
at most 3/32. Thus

    |q|≥(13/16)λ|s|≥13λr/32,
    ∂θarg q≥[1-3/16-3/32-(3/16)(3/32)]/(1+3/16)²>1/4.

Homotopy to λ(s_1+i s_2) does not vanish on any annular
circle, giving winding +1. These are actual current q
conditions on Φ∘Ψ, with no division at its zero. The
composition constant from C¹(Γ_D*) to C¹ of Ψ's disk is
fixed. Therefore (6.5) gives the sufficient path condition

    C_Ψ∫ K_{q,1,D}(t)||dot Φ_t||C5 dt
             ≤min(λr/32,λ/32).                           (7.2)

One may use C6 as a conservative input norm. The support
sets and their larger protected neighborhoods are transported
by Φ; their positive mutual clearances are at least l times
the original values. Whole-wall motion need not leave the
old Euclidean annulus fixed. Chart changes pay §2.

The physical area changes by J_Γ. If a real profile r_0 has
zero integral on the reference annulus, its transported
density profile

    r_Φ(Φ(y))=r_0(y)/J_Γ(y)                              (7.3)

has zero physical area integral. Its derivatives pay the
inverse-Jacobian derivatives and (1.2), (1.3). Pure composition
r_0∘Φ^-1 would not generally have zero mean. This is only a
transport identity; it does not prove that a newly selected
target profile satisfies the same Gevrey input ball, that a
changed DtN/phase compensator has the required bounds, or
that an R18 output returns to its input class. Those are the
separate reentry question. Likewise (7.2) is sufficient
control of known charts, not a certificate for a long path
for which its integral has not been bounded.

## 8. What the accepted seed pays for the complete inverse

We extract an actual seed scale rather than leave the size
of M_D entirely unspecified. Use the whole three-moment
decomposition of accepted be009 P§§4–5, at the edited 0344
design and its SAME original six-control root. Its fixed
control pullback has uniformly bounded H¹ norm equivalence
for small positive h. Identify bilinear forms with the
sesquilinear convention by conjugating the test argument;
conjugation is an isometry and changes no norm.

Let W_h be the complete zero-moment complement, with inverse
norm at most K_c, and let w_1,w_2,w_3 be its full orthogonal
lifts. Their H¹ operator norm from C³ is at most K_w and
the moment map has norm at most K_ℓ, independent of small h
at this fixed design. The exact full split is

    u=v+Σ_j α_j w_j, v∈W_h,
    Z_h=t_h²(A_m-ik Gtilde_h),
    Gtilde_h≥g_m I/2,
    ||Z_h||≤K_Z t_h².                                   (8.1)

These statements include the full receiver Gram, the real
root and every complementary mode. Given any full dual
load f, solve the complement equation for v. Orthogonality
gives Z_hα=(f(w_i))_i and hence

    ||B_h^-1 f||H1
       ≤[K_c+2K_w²/(kg_m t_h²)]||f||.                   (8.2)

No physical-load restriction was imposed in this operator
bound. For the reverse estimate take any |z|=1 and u=Σz_jw_j.
Its moment vector is z, so ||u||≥K_ℓ^-1. Its full dual
residual is the moment functional with coefficient Z_h z,
of norm at most K_ℓ K_Z t_h². Consequently

    ||B_h^-1||≥1/(K_ℓ² K_Z t_h²).                       (8.3)

Transferring by the fixed small T_{u_h} gives (S12) for the
actual physical reference domain and fixed sphere. These
are complete inverse bounds; the lower bound does not
assert that a special observed response or actual residual
requires that worst-case amplification.

For the original plane the load in the three lifted directions
is O(t_h), by the accepted identity b_h=4πF_h(-d). Thus the
actual total H¹ field has the better O(1+t_h^-1) bound.
Both facts are consistent: the unit-plane load is special,
but a generic whole-wall derivative need not retain the
two exposed t_h factors proved in R35. A full-wall proof
would have to retain the changing source, reaction, Gram
and receiver or obtain a comparable estimate directly from
the full operator. Nothing in R35 supplies this globally.

The generic C¹ Neumann test from §4 becomes
||Φ-Id||C1≤c_m t_h², with another factor from (2.2) when
starting with ordinary graph controls. The generic C³ bound
in §5 has leading size C_m(1+t_h^-8). These are sufficient
conservative estimates. They are NOT lower bounds for
all admissible motion, target price, or finite migration.
The accepted error Q_m+E_m(h) has no proved comparison with
these thresholds at that same m,h. Shrinking h at fixed m
does not remove Q_m, and choosing another m changes the
other constants. This is why these full forward estimates
alone do not qualify a seed for H.

## 9. A concrete finite corridor, and why it remains unusable for H

Choose a fixed smooth radial χ(x)=χ_0(k|x|), equal to one
for k|x|≤42 and zero for k|x|≥44, and let
v(x)=aχ(x)x, a=10^-3. It is smooth at the origin because
χ_0 is constant there. The time-one flow exists globally
and is fixed off B_Rs. On every seed point |x|≤40/k its
trajectory is exp(at)x; throughout it stays below 41/k,
so the cutoff is exactly one there. Both entire bodies,
including all hidden channels and tuning features, are
therefore dilated by λ_t=exp(at).

This gives precise geometric bounds, stronger here than
(S4): separation λ_tδ, reach λ_tρ_*, channel thickness
λ_t c_*, area λ_t² area(Γ_J). In their physical local
charts each derivative of the complete boundary embedding
is λ_t times the original one. The global cutoff's
ambient derivatives are bounded by the fixed numbers
v_j=a||D^j(χ x)||∞, and their integrated transport costs
are (1.4). All connectedness assertions hold. At sufficiently
small h its displacement is much larger than c_m h²/k.
Thus the initial reach is a local-chart scale, not an
absolute bound on possible legal migration.

The full physical maps exist along this path and are smooth
in every finite seminorm. Their actual inverse maxima M_path,J
are finite by §4. They give the definite maximum upper
bound (S9), or
O_XF_p(M_path,D+M_path,B), and the full source upper bounds
(6.6), all on this same path. The estimate
M_path,J≤2M_J(Id) would require the smallness test of §4
on the entire path and is NOT justified for the fixed a
by the seed's small t_h² scale. Merely naming M_path does
not pay its contribution to an H ledger.

The exact change-of-scale identity follows directly from
the PDE. At physical wave number k, define
u(x')=U_{J,λk}(x'/λ). Then (Δ_{x'}+k²)u=0, the complete
boundary on λJ is zero, its incident part is
exp(iλk d·x'/λ)=p(x'), and its scattered part is outgoing.
Exterior uniqueness identifies u=U_{λJ,k}. Differentiating
spatially and expanding at infinity gives all of (S11).
In particular its residual FF4 is

    F_{B_t,k}-F_{D_t,k}
       =λ_t[F_{B_*,λ_tk}-F_{D_*,λ_tk}].                  (9.1)

The accepted approximation is at k alone. Its finite design
and three-mode resonance are not claimed to approximate the
outer field over this frequency interval. No inference of
a small relative right side of (9.1), or of (7.2), follows.
The same equality gives an explicit expression for the
whole q change, λ_t^-1q_{J,λ_tk}-q_{J,k}; it is not known
to preserve the exposed phase margins to time one.

We tried two actual routes. First, the local full-wall
Neumann/Taylor route proves the formulas above but returns
to the unpaid same-seed residual/trust-radius comparison.
Second, this finite dilation route has completely explicit
geometric escape from a tiny chart and a full physical
operator path; its unpaid estimate is the relative nearby-
frequency response and phase preservation in (9.1), not
topology or a missing coordinate regraph. No counterexample
to the existence of some successful double-wall itinerary
is claimed by either failure.

As a stress test of a stronger erroneous inference, choose
a compactly supported ambient translation equal to x↦x+b
near both bodies. Exterior uniqueness gives exactly

    U_{J+b}(x)=exp(ikd·b)U_J(x-b),
    F_{J+b}(ω)=exp(ik(d-ω)·b)F_J(ω).                     (9.2)

It preserves every gap, channel and local phase modulus,
and the full residual FF4 L² norm. The angular H² norm is
not invariant under this multiplier; its product-rule bound
and inverse bound are at most C(1+k|b|)². Since e_*>0 and the
fixed-X map is continuous, every sufficiently small nonzero
translation also has e_b>e_*/2. It is an explicit smooth
legal full-wall path satisfying arbitrarily small local
geometry/forward bounds but failing the prescribed half
improvement. This refutes only the inference 'an admissible
migration path supplies the descent'; it does not refute
targeted double-wall control. The identity path gives the
same warning but is not the only example.

## 10. Exact coupling to the original-residual consumer

For a proposed single graph update, let V be its complete
ambient displacement as in §2. The geometry lane supplies
the graph-extension, inverse, output and q bounds. A consumer
would still have to prove, for that SAME V and same seed,

    ||R_*+D R_*[f_D,f_B]+(implemented phase term)||X
                                                        ≤e_*/4,
    (actual nonlinear + phase implementation error)      ≤e_*/4,

together with the whole-segment inverse/geometry conditions,
(7.2) or another paid phase-chart certificate, and the full
regularity input hypotheses at the updated state. For an
ordinary ambient step the nonlinear error includes exactly
O_X(W_2,D+W_2,B)||V||C1²/2; the phase lane must supply
its further terms. These displayed inequalities are a
coupling requirement, not assumptions of an H theorem here.

For a finite preparatory corridor, define its ACTUAL increment
ΔR_pre=R_pre-R_* in this same X. The final correction must
approximate -R_pre to absolute tolerance e_*/2. It is not
enough to contract by a fixed fraction of ||R_pre|| after
having enlarged the residual. The bound
||R_pre||≤e_*+C_mig and the maximum source cost (6.6)
are what this lane returns. If a later proof contracts each
microstep by a uniform q<1, it must carry out at least a
number N with q^N(e_*+C_mig)≤e_*/2 and pay the sum of all
geometric and source costs. No such uniform contraction or
finite successful itinerary has been established here.

At finite t all traces in this proof are the exact zero
traces of actual physical solutions. The fixed observer
therefore solves a moving-output-domain issue. It does not
by itself transfer zero traces to a hypothetical infinite
limit. No exact endpoint, uniform m estimate, shrinking h
iteration, strong target inverse, or regularity reset is
part of this result.

The concrete first unpaid arrow is a selected whole-wall
local step or finite path with a quantitatively usable full forward/phase ledger
relative to its ORIGINAL e_*, on one finite m and positive h.
The local and finite-corridor attempts isolate it in (8.2),
(7.2), (9.1) and the final budget above. This is a precise
failure of the requested H eligibility construction; the
general full-wall forward formulas are an author candidate
available for a future complete consumer, not H itself.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# Result: whole-wall forward candidate; H eligibility not established

AUTHOR_RESEARCH / CHECKPOINT. No native gate or new fact. No finite
design and positive h have been qualified for H.

The complete candidate S/P develops a full ambient-motion formulation
for the actual inner and outer bodies. It uses the MASTER observation
norm fixed at 18:56 UTC: H² on 50/k<|x|<52/k and full complex FF4
in H²(S²), combined as a Hilbert norm. The larger annulus is
46/k<|x|<54/k; every permitted path is supported inside 44/k and
the complete outgoing weak-form sphere is at45/k.

The candidate contains the whole-wall fixed-load weak problem and
all mixed derivatives through order three; true q_D and q_B scalar
transport; complete source norms; positive reach, channel and gap
bounds; independent ordinary controls on both full walls; and finite
normal regraph/composition costs for every fixed derivative order.
The historical Y-to-master-X comparison pays spatial and angular
derivatives by a separated complete surface representation. It does
not identify the initial draft norm with the master or infer Y_plus/X
relative control by dividing two upper bounds.

The geometric screen is limited to its legitimate scope. The old
stationary-J/fixed-B class has an exact-endpoint obstruction under
the stated reachable continuation conditions. It does not rule out
a first halving step. The new class allows both full walls to move,
but that permission is not an escape or root theorem. The shell is
fluid for D and material for B; the common fluid is G_B.

A concrete dilation path preserves the complete CB topology and
scales the positive channel, reach and separation bounds. It fits
the master's44/k support and can exceed the tiny initial h² graph
radius. Its actual solution is exactly expressible by the reference
body at nearby frequencies. This exposes a specific missing estimate:
the accepted seed controls only its mismatch at the original k,
not the relative response or phase margins on that interval.
The path is therefore a geometric test corridor, not an H corridor.

For the local attempt the full accepted moment/complement split gives
c_m t_h^-2≤M_D≤C_m(1+t_h^-2), t_h=h³exp(-μ/h). Generic whole-wall
Neumann/Taylor estimates consequently have a sufficient tiny trust
radius and a C³ upper bound with t_h^-8. These are conservative
certificates, not necessary movement or target-price lower bounds.
R35's two exposed factors are not silently applied to mouths/tubes.

The first unpaid arrow is an actual local step or finite itinerary
on one same positive-scale seed for which the complete forward and
phase integrals are compatible with the ORIGINAL residual budget.
The draft supplies the tests, not their joint feasibility. The
target price and regularity reset are deliberately left to the
assigned lanes. No general impossibility is asserted.

Recommended next step: main should evaluate any actual control/path
proposed by the price lane against this common-norm ledger and the
reentry lane, before deciding whether one complete H consumer exists.
Another isolated statement that every fixed geometry has finite
constants would not resolve the missing arrow. Do not gate this
partial geometry package as if it were H.

Route worth continuing: **uncertain** for an H consumer; **yes** as
the full-wall forward accounting framework. This worker now returns
at TASK's natural boundary for main's single-consumer coordination.


<!-- END RESULT.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Author self-audit — not independent verification

1. Original k,d,p and FF4 remain unchanged. The nearby frequency in
   the dilation identity is a mathematical reference representation;
   every physical path point has the same original incident plane.
   No extra measurement is used.
2. Both complete walls move under one ambient diffeomorphism. Because
   their collars are disjoint, this allows independent ordinary real
   velocities on every wall point. Hidden fluid, mouths, tubes,
   rounding and tuning supports are included.
3. The shell is not a common physical fluid. G_B is the common fluid.
   Only the initial analytic W is continued to G_C in the short
   stationary-housing screen, whose actual overlap is stated.
4. The screen concerns exact endpoints. It is not used to reject a
   first fixed-fraction step or demand gratuitous initial migration.
   Merely allowing B to move does not prove a root is reachable.
5. The master observer was revised during this round. The discarded
   60/k H¹/max draft is preserved. The final P§3 proves the H²/H²
   output bound by a convergent full harmonic estimate and the
   historical norm comparison by a complete surface representation.
   No completed descent was transferred between norms.
6. The fixed weak-form load retains the physical source. There is
   no reduced Schur truncation in the moving-wall theorem. The
   initial inverse scale calculation uses all three accepted moments,
   the entire complement, full Gram and actual six-control root.
7. R37 is not a predecessor. Its local theorem is not extended by
   changing a support label. R35's localized cancellation is credited
   only at its accepted scope. N37 is not mixed with retuning.
8. Scalar q and the density q dS have different transport factors.
   Both are explicit. The outer derivative uses q_B, not ∂ν_B U_D.
9. Geometric reach includes nonlocal chords. Channel thickness is
   defined through transported embedded fluid balls and connectivity,
   not an assumption that deformed cross-sections remain circular.
10. Flow, inverse, normal graph, reparameterization and profile area
    costs use finite partition recurrences and recorded collar data.
    No universal bound in derivative order or a Gevrey reset is proved.
11. The constants E_s depend on the actual complete small wall charts;
    they are not evaluated for a chosen m,h and are not h-uniform.
    M_path is finite for the specified smooth path, but its usable
    size relative to e_* is unpaid. Naming these constants is not H
    qualification. The result explicitly returns that failure.
12. The whole-inverse lower bound is not an observed-response or
    target-price lower bound. The t_h² trust radius is a sufficient
    Neumann certificate, not a necessary maximum possible movement.
13. The translation stress test preserves FF4 L², not its angular
    H² norm. Continuity in the actual fixed X proves failure of
    halving for small translations. This is a counterexample only
    to the inference from path admissibility to descent.
14. A dilation path preserves legal geometry but has no proved
    endpoint improvement or phase reentry. The nearby-frequency
    mismatch in P(9.1) is the precise unpaid estimate for that path.
15. No m,h instance, inequality feasibility, regularity class reset,
    convergent iteration, exact second wall, or target pair is claimed.
    The toroidal seed has its accepted topology; no near-sphere
    uniqueness conclusion is generalized or contradicted.
16. All new mathematics remains AUTHOR_RESEARCH. No fact_submit,
    new actor, mathematical computation, upload, Goal mutation,
    source overwrite, shared master edit or external message occurred.

Potential reviewer focus, if main incorporates this into one complete
consumer: P§2 quantitative regraph constants; P§3 full H² angular
observation map; P§6 complete-wall finite-order local estimates and
their dependence on the small chart sizes; P§8 norm equivalence in
the complete inverse scale; and the absence of a claimed H itinerary.


<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_READINGS.md -->
# Exact source-reading and execution scope

This ledger records access and use, not a new correctness verdict.

## Current direction

Read TASK.md in full at entry and again after the candidate. Its SHA-256
is fcd7c908e926d8a6852108c8f2f5cef47f89e562167e9320ca2ffdb1f49a3a72.
Read the complete pinned PHAROS_LONG_TERM_TASK.md (its final portion
was recovered after a combined display truncated), complete
MATHEMATICAL_DIAGNOSTICS.md and READING_LEDGER.json. The task's
SHA-256 is d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5.
SOURCE_INDEX.md current carrying-object/source-status sections were
read; the long all-facts inventory was not represented as full proof
reading. Read current PROBLEM.md in full, preserving its original
physical statement and honoring the newer activation's direction.

Read the current top of expert_guidance/GUIDANCE.md at entry and
again at postdraft. The later read caught the master's18:56 observer
decision. Read INTERFACE.md completely both before and after that
update. The latter SHA-256 is
943c301372924a7a58b647f88e05fa89d27cf90f9ee8cb004bee5a030f4876e1.
Its18:46 geometry and18:52 literature advice are advice, not facts.
The new norm is implemented explicitly in S and P§3. Neither the
shared master nor root strategy was edited.

Read only this worker's own notes/events tails and R37 source ledger.
The complete earlier R35/R36/R37 bodies were not newly audited and
are not new dependencies. Indexed gm_search recalled the master
observer plan8b81d1f5d5d8b677, its reconciliationd515ffda4633ecf5,
localization failures and accepted scopes. fact_search was performed
before the new proof; no existing fact was presented as a paid H
whole-wall itinerary.

## Fresh native facts and carrying proof scope

All four facts were freshly retrieved with fact_get(with_proof=true),
omitting the project argument as TASK requires. Their exact native
JSON strings are preserved under sources/<fact_id>/READBACK.json;
separate S/P snapshots retain the historical author headers. Native
fact identity, not those headers, determines accepted status.

* 0344a2af43a272ae: entire S and entire P1–662 personally read this
  round. Used its actual finite design, same root, topology/scales,
  exposed chart and the stronger P§8 approximation for phase stability.
  No new source construction, uniform design constant or error/price
  comparison is inferred.
* be009316fe50f7a8: entire S; P194–527 and945–1096 personally read,
  covering complete physical routing/smoothing, topology, six controls,
  whole complementary inverse, exact three-moment Schur, original
  load, full Gram and geometry ledger. Earlier local logs record
  whole-source reading; this round does not claim fresh rereading of
  the long curved transmission proof528–713 or all quadrature details.
  Their accepted construction is used through the precise seed
  statement, with no new asymptotic transmission rate.
* 9c6765dbbdd8695f: entire S; P169–338,864–1345 and2152–2196 read.
  These are the complete load-bearing fixed inverse/weak-form,
  material derivative, finite-order collar, conormal, normal chart
  and fixed-frequency foundation mechanisms used here. Its rank,
  genericity and X-exclusion argument is not used or claimed newly
  read. New higher-order and finite-path bookkeeping is internal
  to the present P, not relabeled as an accepted conclusion.
* edce6d1507222d53: S1–180 and P1–190 read; its accepted part1
  complete source/FF4 identity and normal convention are cited.
  The translation–rotation inequalities and two-wall consumer
  are not used or claimed read in full this round.

The specifically assigned public A42.md was read at S1–220 and
P§7 lines613–671, plus its section index. Its source/nonzero housing
screen is reconstructed inline in P§0. It is not a predecessor.
No sibling private local memory was read. N48 was not independently
reaudited; the supplied packet's stated limited role suffices because
the new argument does not use it.

## Literature check and its limits

Applied the search-math-results procedure to whole-wall shape
differentiability. Two Matlas queries returned adjacent results,
but did not retrieve the intended EIJH theorem. This was not an
outage and was not treated as absence of a theorem. The exact
primary paper was then retrieved from
https://arxiv.org/pdf/2011.10344v1 and its arXiv abstract page
https://arxiv.org/abs/2011.10344 checked: only v1 was listed.

P. Escapil-Inchauspé and C. Jerez-Hanckes, Shape differentiability
of Helmholtz scattering problems via explicit shape calculus (2020),
arXiv:2011.10344v1. PDF and once-extracted text are retained at
downloads/2011.10344v1/. pdftotext reported an xref reconstruction
warning but produced the text; the relevant definitions/formulas
were readable. Read text172–356,625–746 and1040–1127: definitions
of the complete exterior, total/outgoing fields and Sobolev spaces,
Theorem3's material-field conclusion, the classic shift mechanism,
and the continuity argument. For the sound-soft branch β=0 the
material solution has local H^{s+1} differentiability with
s=min(q,k_reg), where k_reg is a regularity index, not our wave
number. Smooth geometry and the fixed plane satisfy those local
conditions. The result is local and supplies no finite migration
or uniform full-channel cost. No Cauchy-data notation from the
paper is substituted for our exact scalar q formula.

This paper is context/method comparison only. The candidate's
load-bearing forward mechanism is derived from the accepted native
9c fact and its complete carrying proof. No new external theorem
is imported as an ungrounded predecessor or submitted to a gate.
The user's named quantitative Runge paper is being handled by
other lanes; it was not used to infer a target price here.

## Procedures and status

Query-memory, obtain-immediate-conclusions, direct-proving,
construct-counterexamples and search-math-results skill files were
read. The concrete screen and bounds were kept within one complete
proof candidate instead of generating routine facts. The failed
local and finite-corridor attempts are explicitly preserved.

No native fact_submit is allowed in this assignment. The candidate
must not be used downstream as accepted truth unless main incorporates
it into a full independently accepted consumer. File checks and
SHA-256 bindings are provenance checks, not mathematical verification.
No mathematical computation or new agent was started.


<!-- END SOURCE_READINGS.md -->



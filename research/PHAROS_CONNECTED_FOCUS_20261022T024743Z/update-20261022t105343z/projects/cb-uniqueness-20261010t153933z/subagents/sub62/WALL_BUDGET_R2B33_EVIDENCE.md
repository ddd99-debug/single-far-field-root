# Complete R2B33 author packet: relative scalar price

AUTHOR_UNVERIFIED. One complete proof attempt; no gate, accepted new fact, nonlinear closure or original pair.

<!-- BEGIN S.md -->
# Relative scalar price after a small outward observation-wall move

Worker stage11r2b, continuation round33. execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. One complete theorem candidate, no native gate.**
All new assertions below belong to the accompanying single proof attempt.

## Actual fields, fixed geometry and the supplied error

Fix the original k>0 and d in the unit sphere before geometry, and keep
p(x)=exp(ik d·x), with coefficient exactly one. A legal CB body is a
nonempty bounded path-connected open material in R^3 with compact,
connected, embedded, one-sided C∞ complete boundary and connected
complete own exterior. For such a body C, U_C=p+s_C is its actual
sound-soft field, and s_C is outgoing. All far fields use FF4:

    v(rθ)=exp(ikr) F_v(θ)/(4πr)+O(r^(-2)).

Fix a legal B with real-analytic complete wall Σ and material-outward
unit normal N. Choose a>0 so that

    Ψ(y,s)=y+sN(y),  y∈Σ, |s|<8a,

is an embedded complete normal collar. Put C_r=Ψ(Σ×(-r,r)). Assume
the actual U_B has a homogeneous Helmholtz continuation to C_8a,
agreeing with its exterior field, with finite H^1 norm there. This is
a fixed positive continuation collar, not extension by zero. Fix its
analytic wall atlas and a sphere S_R outside the entire collar.

Let D be any actual legal body with closure(D) compactly contained in B,
dist(closure(D),Σ)>8a, and connected B\closure(D). No bound on D's
forward inverse, resonances, reach, conormal, or high derivatives is
assumed. The input is the actual complete-collar error bound

    ||U_D-U_B||_(H^1(C_8a)) ≤ e.                         (1)

Thus the difference is a homogeneous Helmholtz field on that entire
two-sided real collar. A weak norm of its trace on Σ is not (1).

For t≥0 sufficiently small let Σ_t={y+tN(y):y∈Σ} and let B_t be the
actual outward parallel body. Its normal obeys N_t(y+tN(y))=N(y).
Write a hat for scalar pullback to Σ and

    J_t(y)=det(I+t D_ΣN(y)),     dS_t=J_t dS.

Use the full outgoing and incoming exterior Dirichlet solvers E_t^±
on G_(B_t), and Λ_t^±=∂_(N_t) E_t^±, with
E_t^- f=conjugate(E_t^+ conjugate(f)). Define on the entire Σ_t

    T_t=U_D|Σ_t,     Q_t=∂_(N_t)U_D|Σ_t,
    R_t=Λ_t^- T_t,  δ_t=Im(conjugate(Q_t) R_t),
    P_t=γ ||F_(E_t^+ T_t)||_L2(S²)^2,    γ=k/(16π²).

The input physical D does not move in these definitions. U_(B_t), in
contrast, denotes the actual sound-soft field of the moved body B_t
under that same p.

Define fixed reference quantities

    q=∂_N U_B|Σ,
    β=Im(conjugate(q) Λ_B^- q),
    p_q=γ ||F_(E_B^+ q)||_2²,
    A_Σ=area(Σ),       B_β=∫_Σ β² dS.

## Named analytic and complete-field norms

Fix finitely many analytic real wall charts κ_l, with smaller compact
parameter patches K_l whose interiors cover Σ. For a positive radius ρ,
let V_l(ρ) be the complex ρ-neighborhood of K_l in C², contained in
the domain of the complexified chart. These neighborhoods are invariant
under conjugation. A_ρ is the space of scalar functions whose chart
representations have compatible holomorphic extensions to V_l(ρ), with
norm the maximum of their suprema. The same reference charts, after
y↦y+tN(y), define the norm for pulled-back data on Σ_t. Smaller radii
are used whenever a derivative or a boundary solve requires a loss.

For b,τ>0, write C_b^τ={z∈C³:dist(z,closure(C_b))<τ}. For any fixed
v_*>0 define Q_(v_*)={ζ∈C³:ζ·ζ=1, |Im ζ|≤v_*}. For an outgoing
field v with an actual Helmholtz extension to C_b and a holomorphic
extension to a neighborhood of closure(C_b^τ), put

    ||v||_X = ||v||_(H^1(C_b))
              +sup_(C_b^τ)|v|+sup_(Q_(v_*))|F_v|.       (2)

The complex far field is its full Green representation on S_R.
This norm uses no angular truncation. The choices b,τ below are fixed
before D,e,t. Constants may also depend on the specified v_*.

## The relative-price theorem

There are positive fixed radii ρ,b,τ, a preliminary interval t_pre>0,
and constants C_*, C_δ, C_P≥1, depending only on B, its actual U_B,
the supplied collar, fixed atlas, k,d,R and the specified norms, with
the following properties. They do not depend on the inner body D
except through the supplied number e in (1).

First, q is not identically zero and

    p_q>0,      ∫_Σ β dS=-p_q<0,      B_β>0.            (3)

For 0≤t≤t_pre, 0≤e≤1, all estimates below are in the indicated fixed
smaller analytic spaces or in the complete norm (2):

    ||hat(T_t)-tq||_Aρ ≤ C(e+t²),
    ||hat(Q_t)-q||_Aρ ≤ C(e+t),
    ||hat(R_t)-tΛ_B^-q||_Aρ ≤ C(e+t²),
    ||hat(δ_t)-tβ||_Aρ ≤ C_*(e+t²),
    ||hat(δ_t)||_Aρ ≤ C_δ(e+t),                         (4)

    |∫_(Σ_t)δ_t dS_t +t p_q| ≤ C_*(e+t²),
    P_t≤C_P(e+t)²,
    |P_t-t²p_q| ≤ C(te+e²+t³),
    1/2≤J_t≤2.                                        (5)

The constants C in this statement are fixed constants of the same
allowed kind. Enlarge C_* to cover both occurrences in (4)–(5), and set

    c_* = min{1, p_q/(4C_*)},
    0<t_0≤min{t_pre, b/4, 1, p_q/(4C_*)}.             (6)

The interval can be decreased further by the fixed geometric safety
bounds in the proof. The exact joint-limit conditions are

    0<t≤t_0,                0≤e≤c_* t.                 (7)

Under (7), the actual signed mean and squared denominator satisfy

    ∫_(Σ_t)δ_t ≤ -p_q t/2,
    ∫_(Σ_t)δ_t² ≥ p_q²t²/(8A_Σ).                       (8)

In particular the A36 minimum-L² real scalar solution is well-defined:

    σ_t=P_t δ_t / ∫_(Σ_t)δ_t².

It obeys the exact physical scalar equation and the quantitative price

    ∫_(Σ_t)σ_tδ_t=P_t,
    ||hat(σ_t)||_Aρ
       ≤ [8A_Σ C_P C_δ/p_q²] (e+t)^3/t² ≤ C t,
    ||hat(σ_t)||_Cj(Σ) ≤ C_j t       for every fixed j≥0.  (9)

The radius ρ is independent of e,t,D. Consequently this is an actual
analytic scalar velocity, not merely an analytic approximation in L².
After the fixed decrease of t_0, the graph of this velocity over Σ_t
is also an actual analytic legal observation wall, separated from D.
No zero trace on that new graph is asserted.

The complete outgoing scalar-corrected target is exactly

    z_t=-T_t-Q_tσ_t,
    Z_t=E_t^+z_t
       =U_(B_t)-U_D-E_t^+(Q_tσ_t)       on G_(B_t).    (10)

With λ_t=i(Q_t-Λ_t^-T_t) and
ell_t(f)=Re∫_(Σ_t) f conjugate(λ_t), one has ell_t(z_t)=0.
The same Z_t has a genuine homogeneous continuation to the fixed
complete C_(2b) and a holomorphic extension to C_b^τ, and

    ||Z_t||_X ≤ C[(e+t)+(e+t)^3/t²] ≤ C t.             (11)

It extends inward across every point of Σ_t by at least b/2. In
particular its H^1 norm on that whole smaller inward collar is paid.
The U_(B_t)-U_B contribution is retained and costs O(t).

For every positive e≤c_*t_0, the actual choice t=e/c_* gives

    t+||hat(σ_t)||_Aρ+||Z_t||_X ≤ C e.                 (12)

All full DtN and original incident work terms remain in (8)–(12).

## Exact first-order limitation and the undoing alternative

Put s=p_qβ/B_β and V=E_B^+[q(1+s)]. On possibly smaller fixed
radii, still denoted by ρ,b,τ, the same estimates give

    ||hat(σ_t)-t s||_Aρ ≤ C(e+t²),
    ||Z_t+t V||_X ≤ C(e+t²).                           (13)

V is zero if and only if β is constant on the complete Σ. Thus,
whenever β is nonconstant and an actual sequence satisfies e=o(t),
the canonical corrected target has a nonzero order-t leading term.
For such a sequence it can exceed the original order-e error. These
conditional asymptotics assert no existence of that sequence.

There is also an exact constant real scalar solution

    σ_t^c=P_t / ∫_(Σ_t)δ_t.

It has

    |σ_t^c+t|≤C(e+t²),
    ||E_t^+[-T_t-Q_tσ_t^c]||_X ≤ C(e+t²).              (14)

The successive observation moves are exactly the parallel displacement
t+σ_t^c, because N_t(y+tN)=N(y). Hence the improvement over the
artificial O(t) residual comes with an actual net wall move O(e+t²):
to first order this solution undoes the preparatory displacement.
The estimate (14) is not a residual contraction relative to e.

## Scope and correctness boundary

This is a scalar preconditioning proposition for supplied actual strong
collar error. It proves neither production of (1), nor an inner physical
inverse, control synthesis, contraction, preservation of this input in
an iteration, summable geometry, or a second exact zero wall. Constants
for those inner-body tasks can still depend on D, its resonant inverse,
conormal division, control support, reach and channel sizes.

For the author's earlier toroidal seed the available bound is only
e≤C_seed[Q_m+E_m(h)], with a fixed norm-conversion constant, at finite
design m and strictly positive h. No comparison
with h² is provided here. In particular (12) does not allow t≪h² unless
the same supplied error already obeys e≪h²; the stronger simultaneous
requirements e≪t² and t≪h² demand an independent rate. h=0 is illegal.

The accepted sphere-neighborhood uniqueness fact c9b870abbc056ca4
continues to exclude any forbidden exact sphere pair. Applying this
scalar estimate to a sphere would not supply any of the missing inner
or nonlinear arrows, or turn approximate fields into an exact pair.

Direct native inputs are 3079f11ab880c409 (actual scalar compatibility),
edce6d1507222d53 part I (full radiation/Green identities and exterior
solvability), and the fixed-inverse/finite regularity content of
9c6765dbbdd8695f. The uniform analytic continuation step is proved
separately using the exact local boundary estimate recorded in P §3.
Neither the A37, N39, nor previous seed author object is a premise.

<!-- END S.md -->

<!-- BEGIN P.md -->
# Complete proof attempt: relative scalar price

execution_backend: PHAROS. **AUTHOR_UNVERIFIED.**
This is one integrated proof of S.md. Every new step below is internal
to this candidate. There is no fact_submit authorization in this task.

## 1. Geometry, actual sources and fixed exterior inverses

Use all definitions and hypotheses of S.md. In the embedded normal
collar choose a fixed smooth cutoff χ(s), equal to one for |s|≤2a
and zero for |s|≥4a. Extend V(Ψ(y,s))=χ(s)N(y) by zero. For
|t| ||DV||_∞<1/2 the map Φ_t=I+tV is a smooth global ambient
diffeomorphism: its differential is invertible, the Lipschitz bound
makes it injective, and it is proper and equal to the identity outside
a compact set. Its image is both open and closed in R³, so it is onto.
It fixes D and a neighborhood of S_R and infinity. On Σ it is y+tN(y).

Thus B_t=Φ_t(B), its material, entire boundary, own exterior and full
shell B_t\closure(D) have the required connectedness and topology.
For t≥0 it adds exactly the normal layer 0≤s<t to B. Choose the
preliminary interval smaller if needed so its boundary is separated
from D by at least 7a. The shape of D is unchanged.

For a tangent vector v, D(y↦y+tN)v=(I+tD_ΣN)v is tangent to the
original tangent plane. Consequently N_t(y+tN)=N(y), and the complete
area Jacobian is J_t=det(I+tD_ΣN). In principal directions it is
(1+tκ_1)(1+tκ_2), with the sign of κ_i fixed by D_ΣN. On a sufficiently
small fixed interval it lies in [1/2,2], and

    J_t=1+tH+O(t²),  H=div_ΣN,
    ∂_tJ_t=H_t J_t,

where H_t is the curvature sum on Σ_t pulled back to Σ. These are
identities for actual surface area, not an assumed fixed measure.

Analyticity is a local wall assertion. The charts κ_l+tN∘κ_l are
holomorphic on fixed smaller complex chart neighborhoods for all small
real t. Their real differential stays nondegenerate. The analytic
normal and chart inverses have fixed positive widths and uniform
factorial coefficient bounds there. No compactly supported analytic
ambient cutoff is asserted or needed; Φ_t is used only for geometry
and the fixed weak problem.

Here is the full outer inverse and its precise uniformity. Let
X=B_R\closure(B), and let H be the H¹ space with zero trace on Σ.
The outgoing weak form is

    a_0(u,v)=∫_X(∇u·∇bar(v)-k²u bar(v))
                 -〈T_R^+u|S_R,bar(v|S_R)〉.

T_R^+ is the exact outgoing sphere DtN containing every harmonic.
Native edce6d1507222d53 part I supplies exterior Dirichlet solvability
and uniqueness. The explicit fixed-domain construction in native
9c6765dbbdd8695f, internal Part I §0, also applies here: the positive
imaginary parts of the full sphere coefficients kill the entire outer
trace of a homogeneous solution, followed by continuation; the form
is a Fredholm perturbation of its coercive Laplace form. It has a
bounded inverse M_+ on H to H*. Conjugation gives the complete incoming
inverse M_- with no interior nonresonance assumption.

Pullback by Φ_t retains the unchanged sphere operator and changes the
volume coefficients to

    A_t=det(DΦ_t) DΦ_t^(-1) DΦ_t^(-T),
    j_t=det(DΦ_t).

They differ from their values at zero by O(t) in each fixed finite
coefficient norm. If M=max(M_+,M_-), choose t_pre so that

    M C_form t_pre≤1/2.

The inverse identity and Neumann series then bound both complete
weak inverses by 2M throughout the interval. A fixed H¹ boundary
lifting gives

    ||E_t^±f||_(H¹(B_R\closure(B_t)))
                  ≤ C_ext ||hat(f)||_(H^(1/2)(Σ)).      (15)

Finite local Dirichlet regularity and trace estimates on smaller
complete collars are uniform for this family. To see the relevant
dependence, flatten with the fixed collar charts after pullback,
subtract the boundary lift, apply tangential difference quotients,
and recover the last two normal derivatives from the uniformly
positive normal principal coefficient. At each specified finite
order the coefficients remain in a bounded fixed smooth set. Applying
the same estimates to parameter difference equations justifies first
and second parameter differentiation in any fixed finite norm when the
data and this fixed one-parameter family are smooth. The inverse
derivatives follow by differentiating the identity that the associated
form operator times its inverse is the identity.

Only B's inverse is used in (15). No inverse for D is estimated: U_D
is an already supplied actual solution, and its only variable bound
will be (1).

## 2. Full-collar smallness supplies analytic smallness locally

Put w=U_D-U_B on C_8a. Both terms solve the same homogeneous equation
there, so (Δ+k²)w=0. For an interior real ball B_3(x,r) in this
collar, the function H(x',s)=exp(ks)w(x') is harmonic on the relevant
four-dimensional ball. Its local L² norm is bounded by C(k,r)e.
The Poisson kernel for a smaller four-ball, differentiated at an
interior point, gives

    |∂^αw(x)|≤C e K^|α| |α|!                           (16)

on any fixed smaller complete collar, for example C_6a. The constants
depend on the positive distance to the edge of C_8a and k. One can
obtain the same estimate by the convergent complex Green kernel on a
surrounding ball. In either derivation the bound uses the PDE on an
open domain; it is not a consequence of membership in a finite Sobolev
space alone.

For completeness the convergence implication is quantitative. The
Taylor coefficient of multiindex α is bounded by
C e K^|α| |α|!/α!. The sum of these coefficients times z^α, grouped
by degree n, is at most C e (3K max_i|z_i|)^n. On a smaller ball it
therefore converges geometrically, with sup norm at most C'e. The
complex extensions on overlapping small balls centered at real points
agree: the intersections are convex and have a nonempty real open
intersection whenever the complex balls intersect. They equal the
same real field there. This gives one bounded holomorphic extension
on a fixed complex tube of a smaller real collar.

Applying the same argument to the fixed continued U_B gives finite
constants of the same kind for it. Composing with the fixed analytic
charts, with Ψ(y,t), and taking a finite number of derivatives loses
a fixed part of this radius but keeps, uniformly in small t,

    ||w(Ψ(·,t))||_Aρ0
      +||N·∇w(Ψ(·,t))||_Aρ0 ≤ C e.                    (17)

The larger intermediate radius ρ0 is fixed before D and t. Taylor
expansion in the normal variable, using U_B|Σ=0, gives

    U_B(Ψ(y,t))=tq(y)+O_Aρ0(t²),
    N(y)·∇U_B(Ψ(y,t))=q(y)+O_Aρ0(t).                  (18)

All remainders in this proof are inequalities in named norms, with
the fixed constants just described. The notation does not hide a
D-dependent asymptotic constant.

## 3. A separate uniform analytic lift and inward continuation

We need an analytic boundary estimate in addition to (15)–(18).
Here is the exact external input and why its constants are uniform
for this observation-wall family.

Martin Costabel, Monique Dauge and Serge Nicaise, Analytic Regularity
for Linear Elliptic Systems in Polygons and Polyhedra,
arXiv:1002.1772v3, Proposition 2.1, states the following local finite
analytic estimate. If a second-order elliptic system L has analytic
coefficients on a domain and an analytic boundary portion, and analytic
boundary operators T,D of order one and zero cover its principal
operator in the Shapiro–Lopatinskii sense, then for two nested bounded
local domains W compactly contained in W' relative to that boundary
portion, there is a constant A, independent of u and integer j≥2,
such that each H² solution satisfies

    |u|_(H^j(W))/j!
      ≤ A^(j+1) { Σ_(l=0)^(j-2) (1/l!)
          [|Lu|_(H^l(W'))+||Tu||_(H^(l+1/2)(Γ'))
                         +||Du||_(H^(l+3/2)(Γ'))]
                   +||u||_(H¹(W')) }.                 (19)

Its detailed proof is in the same authors' Corner Singularities and
Analytic Regularity for Linear Elliptic Systems, Part I: Smooth
domains (2010), Theorem 2.7.1, equation (2.68), primary PDF
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf.
Their boundary ellipticity definition is Definition 2.2.31. The local
H² estimate is (2.47); the nested estimates, analytic commutator
induction, normal-derivative recovery and inhomogeneous data are in
§§2.4 and 2.6. Remark 2.6.8 specifies continuous dependence on the
local H² constant, chart radius, inverse normal coefficient and the
analytic coefficient moduli. The exact statement, definitions and
these proof passages were personally read for this candidate.

In this application L=-Δ-k², acting on real and imaginary parts, and
the only boundary operator is Dirichlet. In a flattened half-space the
decaying principal solution at nonzero tangential frequency ξ' is a
multiple of exp(-|ξ'|x_3); its trace is that multiple. Thus Dirichlet
is a covering boundary operator. Flattening each actual analytic
Σ_t gives a uniformly positive normal principal coefficient and
uniform analytic coefficient moduli in fixed smaller charts from §1.
The local H² constant is uniform by the same finite coefficient
perturbation and boundary estimate used after (15). Remark 2.6.8 and
the proof of (19) therefore give one A for this small compact t-family.
The theorem is local; no analyticity of the auxiliary ambient cutoff
or of a spherical artificial boundary is being assumed in the charts.

Suppose the pulled-back datum f has holomorphic chart norm at most H
on a fixed radius r. Cauchy estimates on smaller nested chart patches
give

    ||f||_(H^(l+3/2)(Γ')) ≤ C H K_r^(l+2)(l+2)!.

The half-integer norm is bounded by the next integer norm on the
fixed patch; only a polynomial factor in l changes. Inserting this
in (19), using Lu=0 and (15), and then taking two more derivatives
for Sobolev embedding yields constants K_r',C_r such that

    sup_(closure(W)) |∂^α E_t^±f|
                  ≤ C_r H (K_r')^|α| |α|!.             (20)

Indeed the divided factorial terms in the finite sum are bounded by
H times an exponential in l times a fixed polynomial in l; their
sum and the extra embedding factors are absorbed into a larger
exponential. These constants do not depend on H, f, t or D.

The boundary Taylor series from (20) converge to the exterior solution
on the exterior side: Taylor's remainder along an interior segment is
bounded by the same factorial estimate. They define homogeneous
analytic solutions across the boundary on balls of fixed positive
radius. To justify complete gluing, use a finite refinement by normal
chart boxes. Each component of an overlap of two such boxes is an
overlap of wall patches times a two-sided normal interval, and meets
the exterior side. The continuations agree there, so analytic identity
glues them on the whole overlap. They give one real Helmholtz field
on a complete two-sided collar of uniform width about Σ_t. The PDE
continues because its analytic expression vanishes on an exterior
open set. Applying the interior ball argument of §2 to that now
defined real collar supplies a single holomorphic complex tube, with
the same amplitude bound C_rH. This last step avoids assuming that
arbitrary boundary-centered complex overlaps meet the old exterior.

We have proved, for each fixed input radius r, a smaller output radius
r'>0 and complete continuation width b_r>0 with

    ||hat(Λ_t^±f)||_A(r')≤C_r||hat(f)||_A(r),
    ||continued E_t^±f||_(holomorphic smaller collar)
                                  ≤C_r||hat(f)||_A(r).  (21)

Incoming continuation is also obtained by conjugating the outgoing
solution with conjugated real boundary data. In holomorphic charts
conjugation means f#(z)=conjugate(f(conjugate(z))), not conjugation
of the complex variable alone.

For outgoing fields the same right side controls their complete FF4
on every fixed Q_(v_*). Namely (15) and local interior estimates give
the Cauchy data on an enclosing sphere. Its full exterior Green
formula expresses F(ζ) as an integral of exp(-ikζ·y) times these
data and its normal derivative kernel. The kernel is entire in ζ,
and bounded on the compact Q_(v_*). The estimate uses the entire
integral and introduces neither a mode cutoff nor a free source.

Only finitely many uses of (21) are made below: for E_B^±q, for the
incoming solve of T_t, and for outgoing lifts of Q_tσ_t and the
comparison remainders. Begin with the radius from §2 and successively
decrease it for each of these uses, products, and a first normal
derivative. Their minimum remains positive. Choose b>0 so all these
continuations contain C_(3b) for t≤b/4, and choose τ>0 so the
resulting complex tubes contain a neighborhood of closure(C_b^τ).
One may shrink b again to make b<a/16. Keep the analytic chart
norm on a common final radius ρ. This fixes all radii before e,D,t.

No uniform analytic-family conclusion has been inferred from native
9c's finite shape statement. It is (19)–(21), with uniform analytic
geometry and the complete fixed inverse, that pays this additional
conclusion.

## 4. Full moving-wall calculus and the strictly negative derivative

We first identify the exact derivative, including the changing incoming
problem. This also checks the sign independently of the norm estimates.
Take any smooth normal direction η at an actual wall, let U be the
fixed physical field, and set v=E^-T, R=∂_Nv, A=Q-R. A dot denotes
material scalar pullback differentiation; a prime denotes the
Eulerian field derivative. Differentiating v_t|Σ_t=U|Σ_t gives

    v'|Σ=η(Q-R),        v'=E^-[η(Q-R)].                 (22)

The incoming radiation condition is retained by differentiating the
full fixed-sphere problem of §1. In particular the datum is η(Q-R),
not ηQ with the DtN frozen. Differentiating normal orthogonality and
unit length gives dot(N)=-∇_Ση. With L_Σ=Δ_Σ+k², Helmholtz in
normal coordinates gives ∂_N²U=-HQ-L_ΣT and
∂_N²v=-HR-L_ΣT. Hence

    dot(T)=ηQ,
    dot(Q)=-HηQ-ηL_ΣT-∇η·∇T,
    dot(R)=Λ^-[η(Q-R)]-HηR-ηL_ΣT-∇η·∇T.              (23)

Equivalently, on a fixed pulled-back scalar datum g,

    dot(Λ^-)[g]=-Λ^-(ηΛ^-g)-HηΛ^-g
                          -ηL_Σg-∇η·∇g.              (24)

These formulas include the normal, moving domain, complete DtN and
scalar pullback. Direct differentiation of Im(bar(Q)R) yields

    dot(δ)=Im{bar(Q)Λ^-[ηA]}
       +Im{A[η overline(L_ΣT)+∇η·∇bar(T)]}-2Hηδ.      (25)

For a transported test ψ the derivative of the actual integral is
∫ψ(dot(δ)+Hηδ), because dot(J)=HηJ. These formulas are justified
in each fixed finite norm by §1. They are not used as an unproved
analytic parameter calculus.

At the reference field U=U_B and wall Σ, T=0, Q=q and R=0. For η=1,
(23)–(25) reduce to

    dot(T)=q,  dot(Q)=-Hq,  dot(R)=Λ_B^-q,
    dot(δ)=β=Im(bar(q)Λ_B^-q).                         (26)

The area term in the integral derivative vanishes at this basepoint.

The field q cannot be identically zero. If both U_B and its normal
derivative vanished on the whole wall, zero continuation through a
wall patch would have no distributional value or normal jump. Local
elliptic regularity and unique continuation would give U_B=0 on its
connected exterior. This contradicts U_B=p+O(1/r), since |p|=1.

We record both the radiation sign and the conjugation on the SAME q.
The complete bilinear exterior Green identity gives transpose
reciprocity ∫fΛ_B^+g=∫gΛ_B^+f. This follows because the leading
outgoing-outgoing Wronskian at infinity cancels, and the remainder
tends to zero. Since Λ_B^-g=overline(Λ_B^+bar(g)),

    ∫bar(q)Λ_B^-q
      =overline(∫qΛ_B^+bar(q))
      =overline(∫bar(q)Λ_B^+q).

The outgoing skew Green/FF4 identity in native
edce6d1507222d53 part I gives

    Im∫bar(q)Λ_B^+q=γ||F_(E_B^+q)||_2²=p_q.

Therefore ∫β=-p_q. The right side is strictly negative: zero far
field would make E_B^+q zero by exterior uniqueness, forcing q=0.
Conjugating the incoming field would initially give the radiation
norm of E_B^+bar(q); reciprocity is precisely what makes that
quadratic radiation norm equal to the one displayed here. Neither
conjugation nor the negative incoming sign has been omitted. This
proves (3) and the mechanism suggested in the assignment.

## 5. Uniform expansions for the actual field, without a D inverse

By (17)–(18), in a fixed intermediate analytic norm,

    hat(T_t)=tq+O(e+t²),
    hat(Q_t)=q+O(e+t).                                 (27)

There is a convenient way to obtain the incoming expansion that uses
the full moving solver without differentiating it in an analytic
Banach norm. Let v^-=E_B^-q, continued as in §3. Its actual trace on
Σ_t is q+O(t), and its normal trace there is Λ_B^-q+O(t), in fixed
smaller analytic norms. For t≥0 the whole exterior G_(B_t) is
contained in G_B. Consequently v^- restricted there remains the
same actual incoming field. The difference

    E_t^-T_t - t v^-

is the complete incoming solution on G_(B_t) whose actual datum is
T_t-t v^-|Σ_t. By (27) this datum has analytic size O(e+t²).
Apply (21) to the difference, and take the normal trace. We obtain

    hat(R_t)=tΛ_B^-q+O_Aρ(e+t²).                       (28)

There is no replacement of Λ_t^- by Λ_B^- on arbitrary data: the
comparison is an exact solution subtraction with its full boundary
error estimated.

On conjugation-invariant chart domains a product with conjugation
on the real wall is holomorphically represented with f#. Thus
δ_t has extension

    [hat(Q_t)# hat(R_t)-hat(Q_t)hat(R_t)#]/(2i).

Insert (27)–(28). Products of the error terms are bounded by
C[(e+t²)+t(e+t)+(e+t)(e+t²)]≤C(e+t²) when e,t≤1.
This gives the δ expansion in (4). Its norm is at most C_δ(e+t).
Multiplying by J_t=1+O(t) and integrating gives

    m_t:=∫_(Σ_t)δ_t=-p_q t+O(e+t²).                    (29)

Increase C_* to give the stated single bound for (4) and (29).

The analogous outgoing comparison uses v^+=E_B^+q. The field
E_t^+T_t-t v^+ has actual boundary datum O(e+t²), so (15), (21)
and the full far-field map give

    F_(E_t^+T_t)=t F_(E_B^+q)+O_L²(e+t²).              (30)

Expanding its squared norm gives

    |P_t-t²p_q|
       ≤C[t(e+t²)+(e+t²)²]≤C(te+e²+t³),

and P_t≤C_P(e+t)². This proves (4)–(5). All constants were fixed
using only the reference outer geometry, its continuation, and the
whole-collar number e.

Choose c_*,t_0 as in (6), with all preliminary geometric and analytic
thresholds retained. Under (7), C_*(e+t²)≤p_qt/2. Equation (29)
gives m_t≤-p_qt/2. Cauchy–Schwarz with the actual area, which is at
most 2A_Σ, gives

    ∫_(Σ_t)δ_t² ≥ |m_t|²/area(Σ_t)
                       ≥p_q²t²/(8A_Σ).               (31)

This proves (8). The denominator is allowed to tend to zero, at its
explicit t² rate. No fixed positive off-root scalar margin is claimed.

## 6. Exact scalar compatibility, original incident work and price

All pairings here have the physical area of Σ_t. The bounded-domain
Green identity in the whole shell B_t\closure(D), whose inner normal
is the negative of D's material-outward normal, gives

    Im∫_(Σ_t)bar(T_t)Q_t=0.                            (32)

The inner wall contributes zero because the actual U_D vanishes on
its entire boundary. The identity retains every fluid branch and
uses no outgoing assertion for the total field.

With λ_t=i(Q_t-Λ_t^-T_t), transpose reciprocity and the same outgoing
radiation identity give

    ell_t(T_t)=-P_t,
    ell_t(Q_tσ)=∫_(Σ_t)σδ_t      for real σ.            (33)

These are exactly the accepted A36 scalar identities, fact
3079f11ab880c409; (32) and the explicit algebra also check them here.
For example conjugate(λ_t)=-i bar(Q_t)+iΛ_t^+bar(T_t),
and taking the real part in the two products yields (33).

The original source is explicit. Since s_D is outgoing on G_(B_t),

    Q_t=j_(p,t)+Λ_t^+T_t,
    j_(p,t)=∂_(N_t)p-Λ_t^+(p|Σ_t)=∂_(N_t)U_(B_t),
    Im∫_(Σ_t)bar(T_t)j_(p,t)=-P_t.                    (34)

Thus the incident plane's work balances the full positive radiation.
The coefficient-one p has not been varied, renormalized, replaced by
a free source, or treated as outgoing.

Define σ_t=P_tδ_t/D_t, where D_t=∫δ_t². It is a real actual wall
function, satisfies the scalar equation exactly, and minimizes the
real L² norm among its solutions: Cauchy–Schwarz gives
||σ||_2≥P_t/||δ_t||_2, with equality for this function. Equations
(4), (5), and (31) give, in the fixed analytic norm,

    ||hat(σ_t)||_Aρ
       ≤8A_Σ C_P C_δ (e+t)^3/(p_q²t²).

Since e≤c_*t, this is at most
[8A_Σ C_P C_δ/p_q²](1+c_*)³ t. Cauchy estimates in the fixed
complex charts give every finite C^j bound in (9), including all
physical chart and normal-transport factors. The denominator is a
single positive real number; it produces no spatial pole in the
holomorphic extension.

For legality of a subsequent scalar graph, the same analytic bound
gives a fixed C¹ bound C_1t. Decrease t_0 so this is within a fixed
normal-graph safety neighborhood of the uniformly embedded Σ_t and
within, for example, one quarter of the fixed D separation. The
map y↦y+(t+hat(σ_t)(y))N(y) is then an embedded analytic complete
wall with a compactly supported ambient isotopy fixing D. It defines
a legal observation body with the same topology and connected shell.
This establishes only a permissible real scalar displacement. It
does not assert that its actual total-field trace vanishes.

## 7. The actual outgoing target, its collar and budget

By uniqueness in the complete exterior G_(B_t),

    E_t^+(-T_t)=U_(B_t)-U_D,

because the right side is the difference of two scattered fields for
the same p, is outgoing, and has the stated trace. This is not the
nonoutgoing field -U_D. Therefore (10) is an exact equality, and
(33) gives ell_t(z_t)=P_t-∫σ_tδ_t=0. The accepted A36 range
description may be applied at its stated Sobolev closure scope if an
inner control patch is additionally supplied; no quantitative inner
control conclusion is used in this proof.

First retain the moving reference difference. On G_(B_t),

    U_(B_t)-U_B=E_t^+[-U_B|Σ_t].                       (35)

The datum is O_Aρ(t) by (18). The lift from §3 gives an actual
continuation of this difference through the whole Σ_t, with norm
O(t) on the fixed output collar and complex tube. Since U_B already
has its prescribed continuation, this also defines U_(B_t)'s actual
continuation there. It agrees with the exterior field, rather than
being an independently specified Cauchy extension.

Second, U_B-U_D=-w has norm O(e) on the output complex collar by §2.
It is outgoing on G_B and its whole boundary trace at Σ is O(e).
The full fixed outgoing inverse and exterior sphere representation
therefore give its complete complex FF4 norm O(e). Restriction to
G_(B_t) changes neither the field nor its far field.

Third, the actual datum Q_tσ_t has analytic norm at most
C(e+t)^3/t², since Q_t is uniformly bounded by (27). Apply (21)
again to get an actual inward continuation and the full far-field
bound for E_t^+(Q_tσ_t), at that amplitude. Combining these three
fields, with their true signs, yields

    continued Z_t
      =(continued U_(B_t)-U_B)-w
                           -continued E_t^+(Q_tσ_t),

and hence exactly (11). Their extensions agree with (10) on the
exterior, so the combination is the continuation of that same field.
The choices at the end of §3 put it in C_(2b); since t≤b/4, the
normal region |s-t|<b/2 is inside C_b. This supplies the claimed
uniform complete inward collar. The complex tube and H¹ budget are
those in (2). No analytic width has been deduced from a finite C^j
bound on σ_t.

For positive e≤c_*t_0, take t=e/c_*. Equations (9) and (11) imply
(12), with another fixed constant. This choice requires no e≪t²
condition. It does require the actual strong error in (1), with its
domain fixed before e is supplied.

## 8. First-order target and why this is not contraction

Let B_β=∫_Σβ²>0 and s=p_qβ/B_β. From (4), J_t=1+O(t), and e≤c_*t,

    D_t=t²B_β+O(te+e²+t³)
                  =t²B_β+O(t(e+t²)).                  (36)

The same bound holds for P_t-t²p_q. Equation (31) prevents division
by a smaller denominator. Subtracting p_q/B_β from P_t/D_t gives

    |P_t/D_t-p_q/B_β|≤C(e/t+t).

Multiplying by hat(δ_t)=tβ+O_Aρ(e+t²), using its O(t) norm, yields

    hat(σ_t)=t s+O_Aρ(e+t²).                           (37)

Use the exact solution subtraction from §5 also for outgoing analytic
data q and qs. In (35), comparison with -tE_B^+q has boundary error
O(t²) on Σ_t. For the correction, (27), (37) give
hat(Q_tσ_t)=tqs+O_Aρ(e+t²). The field tE_B^+(qs), restricted to
G_(B_t), has that leading trace and an additional O(t²) evaluation
error. The full exterior solve and the fixed inward extensions give

    U_(B_t)-U_B=-tE_B^+q+O_X(t²),
    E_t^+(Q_tσ_t)=tE_B^+(qs)+O_X(e+t²).

Since w=O_X(e) at the supplied scope, their difference proves (13).

To check the zero-leading-term criterion, if V=E_B^+[q(1+s)] is zero,
its boundary trace q(1+s) is zero. The analytic q has no open patch
of zeros: U_B and ∂_NU_B would both vanish on that patch, and the
same Cauchy continuation argument as in §4 would contradict p at
infinity. Thus its nonzero set is dense on Σ. Continuity implies
s=-1 everywhere. Hence β is constant. Conversely if β is constant,
∫β=-p_q gives β=-p_q/A_Σ and B_β=p_q²/A_Σ, so s=-1 and V=0.

If β is nonconstant, v_0=||V||_X>0. Equation (13) gives the explicit
conditional lower bound

    ||Z_t||_X≥t v_0-C(e+t²).                           (38)

For any actual sequence satisfying e/t→0 and t→0, the target is
therefore at least v_0t/2 eventually. This shows exactly how an
outward preparatory move can create a leading residual larger than
the original e. It does not manufacture such a sequence, and no
claim that β is nonconstant for every reference is needed.

For the alternative constant scalar, let σ_t^c=P_t/m_t. By (8)
it is a well-defined negative real constant. It satisfies the same
exact scalar equation. Equations (29)–(30) yield

    |P_t+t m_t|≤C(te+e²+t³),
    |σ_t^c+t|≤C(e+e²/t+t²)≤C'(e+t²).                  (39)

Using (27) and this constant gives, in fixed analytic norm,

    ||hat(T_t+Q_tσ_t^c)||≤C(e+t²).

Its outgoing lift and continuation have that norm by (21), proving
(14). The actual normal N_t is N at corresponding points; hence
moving Σ_t by σ_t^c gives exactly Ψ(Σ,t+σ_t^c). Equation (39)
proves the geometric undoing statement. In particular, at the
reference comparison e=0 it moves outward by t and then back by
t+O(t²); the remaining target is O(t²). It has not supplied an
independent inward adjustment of the original reference.

Both (38) and (39) concern the complete fields and exact scalar
identities. They do not suppress U_(B_t)-U_B or interchange it with
an unchanged U_B. The estimate at t proportional to e is C e, with
no constant less than one. Therefore no residual contraction follows.

## 9. Dependency, physical and scale audit

The new lower scalar denominator and upper price are uniform over all
actual D satisfying (1) and the fixed outer separation. The proof
uses no resolvent, normalization or conormal estimate on the inner
body. It only evaluates its actual field in the supplied complete
collar. All source dependence there has already been measured by e.
The outer constants include B's complete incoming/outgoing inverse,
its actual U_B continuation norm, p_q>0, the analytic atlas and
width, the fixed collar and the named norm constants. No assertion
of uniformity over arbitrary changing reference B is made.

The following costs remain separate and may depend strongly on D:
constructing (1) under the original plane; source amplitudes and a
degenerating resonant inner inverse; controls supported where q_D
does not vanish; their division and high norms; physical realization
of complex directions; nonlinear remainders; the inner safe normal
radius, annular geometry and topology; and the next-step strong
collar error on a common domain. No one of these quantities is
bounded by (9)–(12).

In particular the earlier toroidal author seed is not a predecessor.
If its asserted sup bound on the fixed complex neighborhood of a
complete real collar holds, Cauchy estimates on a smaller fixed real
collar give the present H¹ bound with
e≤C_seed[Q_m+E_m(h)], where C_seed is fixed by that collar. This is
only a conditional norm conversion, not acceptance of the seed.
Its design m is finite and h>0, and no rate relative to h² is
established. To fit t=e/c_* inside
an inner h² safety scale in a later coupled construction, that same
error would need an additional comparison to h². To ask instead for
e≪t² and t≪h² is to demand a stronger independent joint rate; there
is no diagonal choice justified by merely E_m(h)→0. Nor is h=0
a legal CB endpoint. This proof does not change any of these facts.

The accepted fact c9b870abbc056ca4 has its full arbitrary-competitor
quantifier for a fixed strong analytic neighborhood of each sphere.
Our scalar proposition is consistent with it: a small scalar price
and an O(e) target do not give an exact inner response or nonlinear
closure. If a sphere approximation is supplied, this proof supplies
only the stated scalar correction, not a forbidden same-FF4 pair.

No A37 or N39 author theorem has been adopted as an accepted brick.
A37's actual shape formulas were read as a comparison and rederived
in §4. Its off-root fixed-positive-P blow-up uses a different limit:
here P_t=O((e+t)²), and the explicit inequality e≤c_*t makes the
ratio small. N39's analytic-boundary mechanism was read as a guide;
the exact primary input, its applicability, moving-family constants,
and the new amplitude estimate were established in §§2–3 and 7.
No gate, new mode/source, physical inner construction, iteration, or
automatic successor is part of this bounded result.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# R2B33 result: a relative scalar price from a supplied strong collar

execution_backend: PHAROS. **AUTHOR_UNVERIFIED; no gate, no new fact.**

The bounded question has an affirmative complete author proof. For a
fixed analytic legal reference B with a fixed actual continuation
collar, the norm needed is the H¹ norm of U_D-U_B throughout that
entire two-sided collar. No D-resolvent bound is used once this norm
e is supplied.

The constant outward normal direction works. Put

    q=∂_N U_B,
    β=Im(conjugate(q)Λ_B^-q),
    p_q=k||F_(E_B^+q)||²/(16π²)>0.

The full moving-wall derivative at the reference is β, and its
complete physical-area integral is -p_q. Normal, pullback, incoming
DtN and area derivatives are all retained. For the actual nearby
field the uniform expansions are

    hat(δ_t)=tβ+O(e+t²),
    P_t=t²p_q+O(te+e²+t³).

For explicitly defined fixed c_*,t_0>0 and

    0<t≤t_0,          0≤e≤c_*t,

the squared scalar denominator is at least p_q²t²/(8 area(Σ)).
The exact A36 minimum-L² scalar solution therefore satisfies

    ||hat(σ_t)||_(fixed analytic radius)
           ≤C(e+t)^3/t²≤Ct.

The proof independently pays analytic regularity using the Helmholtz
equation on the full input collar and a primary local analytic-boundary
estimate with uniform moving-chart constants. It does not infer a
width from a finite smooth norm or from native 9c's finite shape scope.

The corrected target is the actual complete outgoing field

    Z_t=U_(B_t)-U_D-E_(B_t)^+(Q_tσ_t),

with exact scalar compatibility, a fixed positive inward real collar,
a fixed smaller complex tube, and its whole complex FF4. Its norm is
at most C[(e+t)+(e+t)^3/t²]. Taking t=e/c_* gives both scalar price
and target O(e). The contribution U_(B_t)-U_B is explicitly paid.

The limitation is quantified, not just stated. With
s=p_qβ/∫β², one has

    σ_t=t s+O(e+t²),
    Z_t=-t E_B^+[q(1+s)]+O(e+t²).

The leading target vanishes exactly when β is constant. In the
nonconstant case an actual e=o(t) sequence would have an order-t
corrected target, potentially larger than e. A second exact scalar
choice, the constant σ_t^c=P_t/∫δ_t, satisfies

    σ_t^c=-t+O(e+t²),
    ||E_(B_t)^+[-T_t-Q_tσ_t^c]||≤C(e+t²).

Its net actual parallel-wall displacement is t+σ_t^c=O(e+t²):
it largely undoes the preparatory move. Neither solution proves a
contraction of the physical residual.

The supplied strong input, inner inverse, actual physical realization,
high control norms, nonlinear remainder, next-step domain/width and
geometric safety budget remain independent obligations. The toroidal
seed's Q_m+E_m(h) still has no h² rate, and h=0 remains illegal.
The sphere countertest c9b870abbc056ca4 remains fully consistent.

This object merits an independent whole reading at its exact bounded
scope if main chooses. No successor, helper, gate, or coupled iteration
has been started.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_READINGS.md -->
# Exact source readings and dependency boundary

execution_backend: PHAROS. Worker stage11r2b, continuation round33.
The new result is AUTHOR_UNVERIFIED. Reading, author self-review and
native GM readback are not mathematical acceptance.

## Steering and recall

- TASK.md was read first and completely. Its scope is the relative
  scalar price near a supplied strong actual seed, with no gate,
  helper, additional source design, or automatic successor.
- The fixed PROBLEM.md and current expert_guidance/GUIDANCE.md were
  read, including the current overrides and Do not cite section.
  The long initial batch truncated later output; subsequent bounded
  reads recovered the relevant guidance and analysis-card passages.
  Historical conflicting scheduling/direction text is not treated
  as a current assignment.
- Own local notes/events were recalled. No other worker's private
  local_memory or configuration was accessed.
- Indexed native gm_search recalled A37, the old same-body seed,
  N40 and the near-root architecture issue. Native fact_search was
  used before this proof to identify the scalar compatibility facts.
  The initial large search output was truncated and not counted as
  reading every returned fact; selected objects were then retrieved.
- Native gm_get of 81e3d38f61567b59 confirmed A37 is unverified with
  fact_id null, and supplied its exact public packet path. Its full
  evidence was retrieved, but only the passages itemized below were
  personally read. Retrieval is not whole-proof reading.

## Native facts actually used

| Fact | Personal reading in this round | Exact use |
|---|---|---|
| 3079f11ab880c409 | Entire statement; proof's complete scalar/radiation/incident-work §§7–9, displayed from returned proof lines 241–360 | A36 exact scalar identity, minimum scalar construction and its scope. No bounded inner inverse is inferred. |
| edce6d1507222d53 | Statement part I and its normalization; returned proof lines 1–109 | Complete exterior solvability, full radiation/Green convention, uniqueness and smooth traces. Later torque/crossing results are not used. |
| 9c6765dbbdd8695f | Entire returned main statement; internal rank statement lines 48–160 and fixed-inverse/local-regularity argument lines 181–259 of returned proof | The complete fixed exterior inverse and finite-order moving-coefficient estimates. No analytic-family theorem is inferred from its finite shape conclusion. The singular kernel/transversality proof is not used. |
| c9b870abbc056ca4 | Statement's initial geometric/analytic class and complete final theorem | Scope countertest: a fixed strong analytic neighborhood of each sphere has singleton full CB fiber against arbitrary legal competitors. No new proof or extension of that theorem. |

Frozen author-status text inside an accepted fact's statement does not
change its native accepted status. Only the indicated accepted content
is used as a predecessor. The new analytic-radius and relative-price
steps are internal to this author proof attempt.

## Public project findings and cards read as context

- A37 public P.md, in
  workers/stage11a/results/launch-20261022/C_ACTUAL_OUTER_WALL_SCALAR_REMOVAL/:
  lines 1–205, including its radiation setup, actual moving solver,
  full derivative and area formulas. These are rederived in P §4,
  not used as an accepted lemma. No whole A37 review is claimed.
- control/focus-review-1200-20261022/A37_WHOLE_SCALAR_INDEPENDENT_READ.md:
  the complete bounded card. It records an independent no-gap opinion
  at A37's fixed-positive-residual scope, not native acceptance. The
  assignment's shorter possible filename did not exist; only this
  named control directory was searched for the actual A37 card.
- worker_report/stage11n/20261022T053117Z.md: complete report.
  N39 actual target and denominator were read at their exact scope.
  Its public THEOREM_AND_PROOF.md lines 294–374 and source ledger's
  analytic-source entry were read to locate the precise boundary
  estimate. Its proposed theorem is not a predecessor. Its weak
  trace/interpolation/propagation route is not repeated.
- control/focus-review-1200-20261022/STRONG_RESIDUAL_COLLAR_SCALE.md:
  current judgment, exact physical/corrected fields, moving-domain
  and scalar obligations, additive loss ledger, physical-update
  budgets and scope. Bounded rereads included 1–120, 65–110,
  108–141, 120–255 after the initial oversized output. This card is
  architectural advice, not a source theorem for our estimates.
- control/focus-review-1200-20261022/NONLINEAR_CLOSURE_FEASIBILITY.md:
  all 183 lines, with the later 120–183 reread separately. It fixes
  the intended distinction between scalar price, inner realization,
  nonlinear remainder, next-domain input and summable geometry.
- Own worker_report/stage11r2b/20261022T055648Z.md: complete report.
  Own same-body seed S.md lines 1–110 and own local record were
  recalled. The preceding author construction retains its existing
  reading/derivation history, but its full 81,009-character packet
  was not freshly re-audited here. It remains context only; no
  downstream step assumes its truth. Only a conditional norm
  conversion and the missing h²-rate boundary are stated.

No independent-reading credit from another reader is transferred to
this author. In particular, there is no new whole opinion on A37,
N39, R2A14, the seed, N37, or the historical C043/C137/R019 corpus.

## Primary external analytic-boundary input

The search-math-results workflow was used for the one actual external
step. Two native search_arxiv_theorems queries targeted the local
factorial analytic-boundary estimate and the exact Costabel–Dauge–
Nicaise title/arXiv identifier. They returned unrelated theorem hits;
no successful Matlas match or nonexistent theorem ID is claimed.
The precise already-located primary source was then read directly.

Martin Costabel, Monique Dauge, Serge Nicaise, Analytic Regularity for
Linear Elliptic Systems in Polygons and Polyhedra,
arXiv:1002.1772v3, Proposition 2.1. Current metadata at
https://arxiv.org/abs/1002.1772 was checked: latest listed version v3,
28 October 2011, journal reference M3AS 22 (2012), 1250015.
The existing shared text is
literature/papers/1002.1772v3.txt, SHA256
93f811f6c2315fff6bedec1af91250ee3fd0fe6a19c46feec2e3ae3a13da236e.
Read its §2 setup and exact Proposition 2.1 at lines 599–647. Its
own text refers to the following detailed proof; no polygonal or
weighted-space conclusion is imported into this smooth-wall problem.

The same authors, Corner Singularities and Analytic Regularity for
Linear Elliptic Systems, Part I: Smooth domains (2010), Theorem 2.7.1,
equation (2.68), and Remark 2.6.8. Primary author URL:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf.
The browser fetch timed out; a direct public curl download succeeded.
It was saved to this worker's downloads/ and extracted exactly once.

- downloads/CoDaNi_Analytic_Part_I.pdf SHA256:
  768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c.
- downloads/CoDaNi_Analytic_Part_I.txt SHA256:
  6fabd500ec077fde65bed97205d8ce69dd20e081b5bbc8f5fcdb7bf9ccd6088e.

Personal exact text readings:

- 4378–4415: boundary ellipticity and covering definition 2.2.31.
- 4702–4782: local regularity context, base H² estimate (2.47),
  nested-domain estimate (2.48), and its cutoff proof entrance.
- 5000–5635: the analytic commutator/tangential induction, recovery
  of normal derivatives, inhomogeneous boundary data, uniformity
  remark 2.6.8, and full Theorem 2.7.1 proof through its finite-cover
  conclusion. This is the carrying proof sequence, not just its
  theorem statement.

P §3 states the full local estimate used, expands pure Dirichlet
covering for Helmholtz, checks analytic chart/coefficient and local
H² uniformity for the actual moving outer walls, and derives the
fixed inward/complex radius and amplitude bounds. The estimate's
continuous dependence is used at its actual stated scope. No input
about analytic inner walls, a global resonant inverse for D, or an
unproved analytic family is imported.

For any future authorized fact submission, the relevant structured
external reference is CDN: authors [Martin Costabel, Monique Dauge,
Serge Nicaise], title Analytic Regularity for Linear Elliptic Systems
in Polygons and Polyhedra, arxiv 1002.1772v3, year 2011,
cited_for Proposition 2.1; proof source Part I: Smooth domains,
Theorem 2.7.1/(2.68) and Remark 2.6.8. This is metadata for a possible
future reviewer, not a request or authorization for a gate.

## Conduct and exact files

TASK.md SHA256:
3d3ce4459d030d588343cdf40058afec81fd86c6aa4ba4e7d9a69620586ea375.
PROBLEM.md SHA256:
5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb.
GUIDANCE.md snapshot SHA256:
57fcdd885621743722965b2ca6956d9a52e8772522ea90bb18efcab0fdd99fdc.

Skills actually applied: query-memory, direct-proving, and the targeted
search-math-results workflow. The immediate-conclusions procedure was
also read while normalizing the scalar mechanism; all new deductions
remain internal to the one public object, as the current task requests.
Developer-provided exact skill files were read at their listed paths;
no skill/config tree was scanned.

No mathematical computation, fact_submit, new actor, helper, external
message/upload, root strategy edit, private sibling-memory access,
model/account/Goal operation or 2D action occurred. The native GM
publication and its exact readback are recorded separately in
PUBLICATION.json. This is the bounded scalar result's stopping point.

<!-- END SOURCE_READINGS.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Author self-audit of the relative-price proposition

execution_backend: PHAROS. This is **author self-review**, not an
independent opinion and not verifier acceptance.

1. The limit is joint. The upper bound P_t=O((e+t)²) is essential.
   A37's fixed-positive-P unlocking has a different ratio and is not
   contradicted. The present exact conditions are e≤c_*t and
   0<t≤t_0; no e≪t² condition is silently used.

2. Incoming sign is checked on the same complex q. Transpose
   reciprocity converts ∫qΛ^+bar(q) into ∫bar(q)Λ^+q before
   conjugation yields the negative flux. The derivative integral is
   -p_q, not +p_q and not an unproved equality of two unrelated
   radiation norms.

3. Moving geometry is not frozen. N_t=N for this parallel motion,
   J_t=det(I+tD_ΣN), and the full derivative for general η is
   reconstructed. The incoming derivative datum is η(Q-R). The
   area derivative is Hηδ and vanishes only at the reference zero
   trace. The quantitative denominator uses actual area.

4. Full-collar H¹ is the explicit input. The analytic gain comes
   from the homogeneous PDE on a strictly larger two-sided domain.
   A weak wall trace does not imply that input. Interior estimates
   carry constants depending on the fixed width, not on D.

5. The analytic boundary estimate is separately sourced and proved
   applicable. Its Dirichlet covering condition, chart radii,
   analytic coefficient moduli, inverse normal coefficient and H²
   constant are uniform on the fixed small outer family. The
   complete fixed outer inverse is controlled by a Neumann series.
   The finite number of analytic-radius losses is retained; each
   output radius is positive and fixed before D,e,t. There is no
   claim of an infinite iteration with these radii.

6. Both continuation gluings were checked. Boundary Taylor germs
   glue in normal product boxes with exterior overlap. Only after
   obtaining a real complete collar is the complex tube glued from
   interior balls. No material zero extension is substituted for a
   Helmholtz continuation.

7. U_(B_t) is distinct from U_B. Its field difference is the exact
   outgoing lift of -U_B|Σ_t and has an O(t) budget. The target
   retains this contribution. -U_D is never called outgoing.

8. Original work and all channels remain. The bounded shell identity
   uses the entire inner wall, and Q_t=j_(p,t)+Λ_t^+T_t keeps the
   coefficient-one plane. The complete sphere DtN, full Green
   integral and full FF4 are used. There is no shell-eigenvalue or
   angular-mode deletion.

9. The denominator is genuinely allowed to vanish. The proof gives
   ∫δ_t²≥p_q²t²/(8 area(Σ)), then pays P_t and the analytic numerator.
   It never asserts an absolute off-root margin near a root. The
   scalar denominator is spatially constant, so it does not create
   a holomorphic singularity in a wall chart.

10. The first-order stress test exposes the limit. The canonical
    target is -tE_B^+[q(1+s)] plus O(e+t²); its leading term is zero
    exactly when β is constant. The constant compatible correction
    gives O(e+t²) but undoes the wall move. No step establishes an
    improvement factor below one relative to the original e.

11. The physical inner costs are not smuggled into outer constants.
    No D inverse or inner conormal is used in the estimates. They
    reappear only in the list of unpaid physical realization and
    nonlinear costs. The legal observation-graph conclusion is a
    geometric statement; it does not mean a second zero wall.

12. The old seed is context only. A conditional conversion of its
    complex-collar sup norm to the present H¹ norm retains a fixed
    conversion factor. It supplies no h² comparison, no safe inner
    response, and no legal h=0 endpoint. The accepted sphere
    uniqueness theorem remains a countertest against overclaiming.

13. This packet is one self-contained substantial result; no local
    algebraic claim has been submitted as a separate fact. A36,
    edce and the finite outer regularity content of 9c are cited at
    exact accepted scopes. A37, N39 and the prior seed are not
    adopted as verified predecessors. The new whole object remains
    AUTHOR_UNVERIFIED until any separately authorized native review.

14. No mathematical computation was needed. Downloading/extracting
    one primary PDF, reading text, file hashes and exact GM byte
    comparisons are document handling. No new actor, fact_submit,
    external message/upload, root strategy edit, other-worker private
    memory, model/account/Goal action or 2D action occurred.

<!-- END SELF_AUDIT.md -->

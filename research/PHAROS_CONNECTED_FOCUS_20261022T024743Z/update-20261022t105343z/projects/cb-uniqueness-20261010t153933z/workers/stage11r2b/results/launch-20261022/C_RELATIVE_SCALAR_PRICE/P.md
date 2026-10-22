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

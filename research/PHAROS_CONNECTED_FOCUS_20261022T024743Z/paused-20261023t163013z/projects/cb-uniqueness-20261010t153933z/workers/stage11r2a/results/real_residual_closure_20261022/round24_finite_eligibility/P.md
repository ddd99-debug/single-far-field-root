# Proof of the complete R24 candidate

AUTHOR_UNVERIFIED. All new claims in this proof belong to one whole
consumer. They are not separate accepted lemmas. The only predecessors
are affc6ad13adab66d and 9c6765dbbdd8695f. No new external result is used
as a black box. Norms and physical objects are those of S.md.

## 1. Fixed data, and what is being enlarged

Use affc in its actual fixed-h scope. Its S9 is (S5) here. Its proof
§§6–8 gives the complete smooth same-root family on K, positive geometric
lower bounds, a uniform complementary inverse, and a full inverse bound
C_m(1+2/(kgK t*²)). Its source and actual chart estimates are its P§§5,7.
Its P§9 gives the all-endpoint floor (S7). These assertions are used at
the SAME selected n,h*, with their complete original-plane fields.

In particular none of the following argument takes a derivative of a
small-h transmission error. All differentiation is at this fixed positive
h*. We keep its finite, possibly expensive, physical constants.

Let ξ0(τ)=(σ0(τ),A0(τ)). The definition (S3) and the displayed symmetric
interpolation determine ξ0 before any physical residual comparison. To
check the interpolation explicitly, write c=ρ(e1+ie2), and
d=b/ρ+ikG(e1+ie2). The optical identity gives Im d1=Re d2. Thus the
first two columns in S are compatible with a real symmetric A; the third
row is also retained. This is affc's formula (3.5) with Q=[e1,e2], so
the same A0, not another choice of six controls, is being used.

Choose κK>0 smaller than the distance of this compact curve from each
strength or matrix boundary of K. The τ endpoints themselves need no
two-sided extension. The transverse distance is positive: the exceptional
strengths and other strengths have the strict margins in affc, and its A
box was chosen with one unit of extra room. Set a preliminary offset
radius δp,0=min(κK/4,1). In all estimates below, increase every majorant
to at least one; this avoids division by zero when a derivative vanishes.

The baseline complete walls admit a finite parameter atlas with common
fluid collars, positive reach r0, gap g0≥δ, channel scale c0>0, and
finite derivative bounds E_j at each fixed j. These come from affc's
explicit rounded defining functions and six-control maps, not from
compactness of arbitrary smooth neighborhoods. Take r0 also below the
reach of B0 and all protected-support clearances. Let M0≥1 dominate
the full weak inverse norms for every Dτ, the fixed B0, the complementary
inverse norms, and the finite moment coordinate inverses, in their stated
pulled-back H¹ norms. Affc gives such an M0 by its P(8.6). The actual
fixed B0 inverse is the outgoing inverse used in accepted 9c, Part II.

## 2. Independent source margins on a parameter tube

This step concerns the full c(ξ), including its third component.
For all ξ∈K and c in C³,

    k gK |c|² ≤ |Im(c*(A-ikG)c)| ≤ |c| |(A-ikG)c|.

Hence ||(A-ikG)^-1||≤1/(kgK). Let H1,F1,b1 be upper bounds for the
linear maps from the real strength vector to H in Y+, F in all the
fixed smooth angular norms used for the load, and b, respectively.
They are finite sums of norms of the fixed actual Poisson columns.
Put Hmax=max_K||H||, Fmax=max_K||F||, bmax=max_K|b| and
C_c=bmax/(kgK). These are source quantities on a known finite box.
Since G=F*F,

    ||G(σ)-G(σ')||≤2Fmax F1 |σ-σ'|.                         (P1)

The resolvent identity, applied to the exact finite matrices, gives

    |c(ξ)-c(ξ')|≤L_c (|σ-σ'|+||A-A'||),
    L_c=(b1+(1+2kFmax F1)C_c)/(kgK).                        (P2)

For each fixed j, define
Kp,j=max_τ||K_y_p∘Ψτ||_Cj(|z|≤r_s). It is finite because all these
charts lie a positive distance from every endpoint. The product rule
and (P2) give, with σmax=max_K max_p|σ_p|,

    ||(q_src,ξ-q_src,ξ0(τ))∘Ψτ||_C1
       ≤ L_src (|v|+||E_A||),
    L_src=Σ_p |r_p| Kp,1 (C_c+σmax L_c),                    (P3)

enlarging this sum if the chosen Euclidean norm convention requires a
factor sqrt(m). This is a definite known finite bound. Similarly the
source observation changes by at most
(H1 C_c+Hmax L_c)(|v|+||E_A||). The source tube will satisfy
L_src δp≤λ*r_s/64. It follows from affc's 1/32 source bounds that
the entire tube is source-admissible, with value and derivative defects
strictly less than λτ r_s/16 and λτ/16, respectively. In particular
it is not the arbitrary Cartesian box K with q zeros assumed on it.

The same inequality holds for every τ with the SAME offset z. Thus
transporting an offset along ξ0 does not silently leave this source
region. Source admissibility has been proved before applying a physical
controller and without a successful-output test.

## 3. Finite parameter transport, including actual roots and moments

For ξ(θ)=ξ0(τ)+θz, 0≤θ≤1, construct an ambient map Fτ,z from Dτ to Dξ.
It is the literal radius deformation followed by the change of the same
six-root map. This construction is uniform for |z|≤δp,0.

Here are the quantitative ingredients, which also specify how to compute
its finite bounds. The strength floor on K is σmin>0, so

    |∂θβ_p|≤|v_p|/(μσmin).

For the rounded defining function F_(h*,β), the wall velocity is
-cutoff (∂θF)∇F/|∇F|². The zero-level gradient lower bound in affc
is uniform on K. At inner lips use its tangent dual-vector construction
to preserve the reference cavity K0 as a set. This includes the moving
mouth rims and smoothed-min rounding; it is not a fixed-mouth model.
The resulting radius velocity bounds are

    ||V_rad||_Cj ≤ C_rad,j h*^(2-2j)|∂θβ|.                  (P4)

All constants include the original physical k factors, route charts,
cutoffs and defining-function derivatives. Its flow and inverse derivatives
are obtained from the differentiated flow equation. In a convenient
notation, if v_j(t) bounds ||V(t)||_Cj, then

    B1(t)=exp(∫_0^t v1),
    Bj(t)≤exp(∫_0^t v1) ∫_0^t
       Σ_(π partition of {1,...,j}, |π|≥2)
          v_|π|(s) Π_(Q∈π) B_|Q|(s) ds,  j≥2.             (P5)

The term of highest derivative has been integrated by Gronwall. Every
block Q on the right has size <j, so (P5) is a finite recursion.
The inverse uses the reverse flow. Include the C0 displacement integral
and fixed support diameter when using full map norms.

For clarity we give the root derivative computation as well. Pull back
the complete weak form and the moments by these radius maps. Because
K0 is preserved as a set, the moment densities on it vary smoothly;
their Jacobians and coefficient derivatives are all kept. Use the finite
moment Gram inverse to put the complementary spaces on fixed coordinates.
If A_W(ξ,u) is the resulting operator, its inverse derivatives obey

    ∂^α A_W^-1 = -A_W^-1
       Σ_(0<β≤α) binom(α,β) (∂^β A_W)
                                      (∂^(α-β) A_W^-1).    (P6)

The starting norm is the accepted uniform complementary inverse. The
coefficient derivatives are finite products of derivatives of the explicit
geometry, moments and cutoffs. Formula (P6) also applies to the moment
Gram inverse. Consequently it bounds all partial derivatives of the
lifts and of the full root equation

    f(ξ,u)=Re Z(h*,β(σ),u)-t*²A=0.

The u-Jacobian inverse has bound J_L=2||L_tune^-1|| in the accepted
small-h root ball. Here L_tune is affc's nonsingular six-control linear
map, distinct from its outgoing residual field L. Differentiation gives

    u'=-f_u^-1 f_ξ ξ'.                                    (P7)

At order r, isolate f_u u^(r) and bound the other terms by

    U_r ≤ J_L Σ r! F_(a,|b|)/[a! Π_j b_j!(j!)^b_j]
                              Π_(j<r) U_j^b_j,            (P8)

where a+Σ_(j<r)j b_j=r; F_(a,|b|) bounds the indicated derivatives
of f along the prescribed parameter path and the term f_u u^(r) is
omitted from the sum. Multivariate parameter derivatives use (P6)
and the same product rule. Thus no divided small-h asymptotic and no
discarded moment derivative is hidden in the root cost.

Composing the radius flow with T_u(ξ) and T_u(ξ0)^-1 gives Fτ,z.
The supports can be chosen disjoint from all protected source charts
and from B0: all moving mouths lie in the fixed source caps, and all
tuning controls lie on the protected cavity patch. In particular Fτ,z
is the identity on those charts, on a neighborhood of B0, and outside
|x|<44/k. Equations (P4)–(P8), with the finite composition rule, give
known constants K_j≥1 such that

    ||Fτ,z-Id||_Cj≤K_j |z|,  |z|≤δp,0.                     (P9)

This bound follows because the parameter-segment velocity is bounded by
a constant times |z|; its integrated flow derivatives have the same
linear estimate on the bounded preliminary box. Uniform bounds for the
whole Fτ,z family and its inverse follow at every fixed order as well.

We use the notation Comp_j for the explicit finite sums in the chain
rule

    D^j(f∘g)[h1,...,hj]
      =Σ_π D^|π|f(g)[D^|Q1|g[h_Q1],...,D^|Qp|g[h_Qp]].    (P10)

All occurrences of Comp_j below mean this sum with nonnegative norm
bounds substituted, including lower orders. Inverse jets are bounded
by differentiating f∘f^-1=Id and isolating the highest derivative.
These are finite recursions, not unspecified higher-order constants.

Let Ccomp≥1 dominate the C6 norm of composition by every preliminary
Fτ,z. Then the effective map ΦD∘Fτ,z from Dτ to D(x), and the map
ΦB from B0 to B(x), have total displacement bounded by

    v_eff := K6 |z| + Ccomp (||bD||_C6+||bB||_C6).           (P11)

The support remains in the same ball. This gives a single physical
reference for all subsequent perturbation estimates.

## 4. Actual complete-wall fields, full X, and higher finite seminorms

We give the argument on either baseline body E=Dτ or E=B0; all constants
are uniform on this finite baseline family. Let V=I+v be an effective
ambient map, F_v=I+Dv, J_v=det F_v, and
A_v=J_v F_v^-1 F_v^-T. On the fixed truncated exterior and its zero
inner-trace H¹ space use the entire outgoing form

    B_v(u,w)=∫(A_v∇u·∇conj(w)-k²J_v u conj(w))
                    -〈T_45 γu,γw〉,
    l_p(w)=〈∂r p-T_45 p,γw〉.                              (P12)

The outer sphere is fixed, so l_p is unchanged, with uniform norm Lp.
In particular a pulled-back old field is not being declared the new
solution. The actual new solution is obtained from B_v^-1 l_p; uniqueness
of the physical exterior problem identifies it with U_(V(E))∘V.

On ||v||_C6≤1/4, differentiating the finite matrix expressions gives
a constant C_A≥1, depending on k and the fixed norm convention, with

    ||B_v-B_0||_(H¹→H¹*)≤C_A||v||_C1,
    ||A_v-I||_W^(3,∞)+||J_v-1||_W^(3,∞)≤C_A||v||_C6.      (P13)

The analogous first through any prescribed number of parameter
derivatives follow by differentiating these expressions, with all
products retained. Choose a preliminary r_pre>0 so small that

    r_pre≤1/8,   M0 C_A r_pre≤1/4.                          (P14)

It will also satisfy the elementary geometry conditions of §5. A definite
choice is the minimum of 1/8, 1/(4M0 C_A), g0/8,
1/[8(1+r0)], and one eighth of the fixed positive support/chart clearance.
If an atlas uses rescaled norms, include its stated finite conversion
constants in these denominators before taking the minimum.
The Neumann series on the full space gives

    ||B_v^-1||≤2M0,
    ||u_v-u_0||_H¹≤2M0² C_A Lp ||v||_C1.                  (P15)

This includes all resonances and the entire complementary field.
It is not replaced by a three-mode inverse. The same argument on
the transported moment complement works because M0 also dominates
its inverse; transported moments are fixed in these coordinates.

Here is a direct strengthening to the master observer. The difference
u_v-u_0 has zero incident load and is outgoing outside the unchanged
sphere S_(45/k). Its trace g_v has H^(1/2) norm bounded by (P15) and
its outgoing normal trace is T_45 g_v in H^(-1/2). For |x|>45/k the
complete Green formula expresses the difference using these two traces
and Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|). The kernel and its x derivatives
through order two are smooth on S_(45/k) times the closed Y+ annulus,
whose distance is at least 1/k. Their trace-dual norms are uniformly
finite. Replacing Φ_k by exp(-ikω·y) in this same representation gives
the complete FF4; all angular derivatives through order two have finite
trace-dual norms on S²×S_(45/k). Thus a known constant Cobs satisfies

    ||outgoing(g_v)||_Y+≤Cobs||g_v||_H^(1/2).                (P16)

No angular truncation or inward continuation is used. The normal term
uses the full bounded T_45. Together with the trace constant, (P15)
gives a known L_X≥1 such that

    ||R(x)-[U_B0-U_Dτ]||_Y+ ≤ L_X v_eff.                    (P17)

We may take L_X to be the sum of the two products
2Cobs Ctrace M0² C_A Lp, enlarged for the baseline coordinate norms.
The same constant bounds the perturbation of a nominal Dξ,B0 pair
by ΦD,ΦB, after its uniform nominal norms are included. If needed,
increase M0 initially to the whole K family's bound, already supplied
by affc P(8.6). This choice is made before δp,δa.

For conormals we spell out the finite regularity estimate. On nested
complete fluid-side collars, flatten each baseline wall. The real leading
coefficients remain uniformly elliptic and have bounded W^(3,∞) norms
by (P13) and the baseline atlas. Tangential difference quotients of the
zero-trace weak equation control second derivatives containing a
tangential index. Cauchy's inequality absorbs their commutator terms.
The strong equation gives the remaining second normal derivative by
division by the positive normal coefficient. Repeat with a tangential
derivative, and then with two; differentiate the strong equation to
recover the missing third and fourth normal derivatives. Cutoffs on
the nested collars contribute only already controlled lower derivatives.
This gives, with a finite known atlas constant C4,

    ||w||_H4(Wsmall)≤C4(||L_v w||_H2(Wlarge)+||w||_H1),     (P18)

for zero wall trace. Only coefficient derivatives through order three
enter. The detailed implementation is also in accepted 9c Part II,
equations R13–R15; we use its actual finite-norm scope, not a Gevrey
estimate. Applied first to u_0,u_v and then to their difference, whose
local source is -(L_v-L_0)u_0, it gives

    ||u_v-u_0||_H4(Wsmall)
       ≤ C4[2M0² C_A Lp+C_A N4] ||v||_C6,                 (P19)

where N4 is a uniform baseline H4 field bound on a larger collar,
itself obtained from (P18) and M0Lp. There is no unknown new high norm
on the right.

The physical normal factor is essential. On the baseline wall,

    q_(V(E))∘V = a_v ∂ν_E u_v,
    a_v=|F_v^-T ν_E|.                                    (P20)

The tangential derivative of the zero trace of u_v vanishes, so this
identity follows by transforming its gradient and the unit normal.
There is no surface Jacobian in (P20). Trace H4→H^(5/2)(∂E) and the
two-dimensional Fourier Sobolev estimate H^(5/2)→C1 give, using the
finite C2 bounds on a_v, a known L_Q≥1 such that

    ||q_D(x)∘ΦD∘Ψτ-q_Dτ∘Ψτ||_C1≤L_Q v_eff.               (P21)

We used Fτ,z=Id on Ψτ. On B0 the corresponding bound holds for
q_B(x)∘ΦB; no substitution of q_D for q_B is made. The constants include
the known uniform Ψτ composition bounds. Equations (P18)–(P20) are
valid for every member of the C6 ball. Infinite-dimensional compactness
has not been invoked.

For completeness, the all-finite-seminorm version required by this branch
is derived by the same induction, not inferred from C6 continuity alone.
At order r+2 the tangential quotient argument uses derivatives of the
flattened coefficients through r+1 and of the source through r. Solve
for the highest pure normal derivative in the strong equation, as in
(P18). The product rule bounds its commutators by already obtained
derivatives. With a fixed sequence of nested collars this yields finite
functions C_r of the lower ellipticity constant, collar separations,
baseline E_(r+3), and ||v||_C^(r+3), such that

    ||w||_H^(r+2)(Wsmall)
       ≤ C_r[||L_v w||_H^r(Wlarge)+||w||_H1].              (P22)

One can define C_r recursively by the finite quotient/product sums
just described, the reciprocal normal coefficient and the previous C_l.
Coefficient derivatives in these sums are the determinant/inverse
recursions from (P13). For an arbitrary fixed j, choose r=j+2 and take
the normal trace and two-dimensional Sobolev embedding. It follows
that the actual complete q has a C^j bound depending on finitely many
N_l and baseline data. More regularity than necessary is allowed.
This proves every claimed finite field/normal bound, with no factorial
estimate and no interchange of infinitely many derivative orders.

All parameter and ordinary mixed terms have an equally explicit ledger.
Differentiate the inverse identity as in (P6), now for the FULL B_v,
using initial bound 2M0. Then differentiate the equation and use (P22)
on its full product-rule sources. This bounds each fixed-order mixed
derivative by the corresponding input jets. In particular, for a real
normal velocity pair (fD,fB), its Eulerian wall traces are -q_D fD and
-q_B fB. Hence the actual residual derivative is exactly

    DR[fD,fB]=E_D(q_D fD)-E_B(q_B fB),                     (P23)

where E_D,E_B are the complete outgoing Dirichlet solution operators on
the current bodies. Differentiation of (P12) retains all mixed terms.
The proof of (P17) and the controller estimate below uses the exact
nonlinear solutions, so no finite Taylor remainder is discarded.

Actual tuning data are recorded on the real transported moment system.
If ψ_j are the nominal moment right inverses, transport both the
functionals and ψ_j through ΦD, including the volume Jacobian. The
whole zero-wall space splits into their moment span and the actual
moment nullspace. Solve for the B_v-orthogonal lifts w_j^x and the
complementary field v^x, and set Z^x_ij=B_v(w_i^x,w_j^x),
b_i^x=l_p(w_i^x), and G^x from their actual full far fields. Bilinear
versions of the same form give this symmetric Schur representation.
Solving Z^x α=b^x and adding v^x gives exactly B_v^-1l_p. The complement
is never omitted. The transported moment Gram and complement inverses
are controlled by the Neumann and finite matrix inverse identities.
Consequently ||Re Z^x-t*²A||≤C_Z(||bD||_C6), with finite C_Z from
the same formulas. We do not divide this inequality by t*² or assert
the perturbed body is still nominally tuned. All these quantities are
recomputed at the next state under the same off-root convention.

## 5. Geometry, actual charts and physical supports

First reduce r_pre, without changing h*, to give the following uniform
geometric reserves. If ||Dv||∞≤ε1<1 and ||D²v||∞≤ε2, a baseline wall
of reach r0 is mapped to a wall of reach at least

    r_image ≥ (1-ε1)² / [(1+ε1)/r0+ε2].                   (P24)

Here is a verification. The reach bound gives
|ν_y·(z-y)|≤|z-y|²/(2r0) for baseline wall points. Taylor's integral
remainder for V(z)-V(y) has norm at most ε2|z-y|²/2. Use the transformed
normal F_y^-Tν/|F_y^-Tν| and |V(z)-V(y)|≥(1-ε1)|z-y| to obtain
the corresponding chord inequality with the right side of (P24).
Each tangent ball of a smaller radius misses the wall by this inequality.
If a point at that distance had two nearest wall points, equality of
the squared distances would violate that same chord inequality at one
nearest point. This proves the lower tubular radius. Taking r_pre small
enough gives, conservatively, r_image≥r0/4.

The maps I+v are global diffeomorphisms by the contraction equation
x=y-v(x); ||Dv||∞<1/2 gives positive orientation and inverse derivative
bound two. Their isotopies preserve the entire material, wall and own
exterior connectivity and one-sidedness. Two independent ambient maps
with total C0 displacement at most g0/4 preserve nestedness and a gap
at least 3g0/4. Positive channel cross sections retain at least a
fixed fraction of their nominal inradius by the same bi-Lipschitz
bound; their image collars have the reach just proved. The full
materials stay in the fixed support ball. Choose r_pre below these
gap, support and chart-clearance thresholds as well as (P14).

Set Q_x=q_D(x)∘ΦD∘Ψτ. If L_Q v_eff≤λ*r_s/64, (S6), (P21) and r_s<1
give

    Q_x(z)=λτ(z1+i z2)+E_x(z),
    ||E_x||∞≤(5/64)λτ r_s≤λτ r_s/12,
    ||DE_x||∞≤(5/64)λτ≤λτ/12.                            (P25)

The map z↦-E_x(z)/λτ is a contraction of the disk |z|≤r_s/6 into
itself, so it has a unique zero there. Integration of the derivative
along any segment in |z|≤r_s gives injectivity and lower Lipschitz
constant 11λτ/12. In particular the zero is transverse with positive
index. For r_s/2≤r≤r_s, put z=re^(iθ). Then
|E_x|≤λτ r/6 and |∂θE_x|≤λτ r/12. Thus

    |Q_x|≥5λτ r/6,
    ∂θ arg Q_x
      =Im(conj(Q_x)∂θQ_x)/|Q_x|²
      ≥(1-1/6-1/12-1/72)/(1+1/6)²=53/98>1/2.            (P26)

The straight homotopy to λτ z has no zero on such circles, giving
winding +1. This is a new actual q statement, not transport of an
old q as a solution.

For |w|<ρq=λ*r_s/4, z↦λτ^-1(w-E_x(z)) is a contraction of
|z|≤r_s/2 into itself. Its unique inverse value lies in |z|≤r_s/3.
Define the ACTUAL inverse chart

    χ_x(w)=ΦD(Ψτ(Q_x^-1(w))).                             (P27)

It satisfies q_D(x)(χ_x(w))=w. The chosen domain and support annulus
are fixed once, before any update. They stay strictly inside the
protected exposed collar, separated from all mouths and tuning supports.
Repeated differentiation of Q_x(Q_x^-1(w))=w gives

    ||D Q_x^-1||≤12/(11λ*),
    I_j ≤ [12/(11λ*)]
       Σ_(π,|π|≥2) ||D^|π|Q_x|| Π_(Q∈π) I_|Q|, j≥2.     (P28)

Use (P22) and (P10) for all finite Q_x and χ_x jets. Their geometric
rank has a positive lower bound: Ψτ has the accepted positive metric
lower bound, ΦD has singular values ≥1/2, and DQ_x has norm bounded
by 13λ^*/12. The area density

    μ_x(w)=|∂1χ_x(w)×∂2χ_x(w)|

therefore has a positive uniform lower bound, a finite upper bound,
and each higher derivative is bounded by finite products of χ_x jets.
Reciprocal derivatives follow by differentiating μ_x·μ_x^-1=1.
With one fixed smooth positive reference density μ_ref on the common
q disk and a real profile rhat supported in ρq/4<|w|<ρq/2, set

    r_x(χ_x(w))=μ_ref(w) rhat(w)/μ_x(w).                    (P29)

Then ∫r_x dS=∫μ_ref rhat dw exactly. Its finite C^j price is the
product/composition bound from (P28)–(P29), with no replacement of
the scalar normal factor (P20) by this area density. This optional
profile bookkeeping supplies no unclaimed Gevrey or target inverse.

## 6. One simultaneous choice of input tolerances

All constants used so far are fixed by the original source data, the
accepted physical instance at h*, preliminary K, explicit complete
geometry, and full operator bounds. They do not depend on a chosen
ambient input or its successful update. Let the majorants K6,Ccomp,
L_X,L_Q,L_src be at least one. Select

    δp = min{δp,0/2, r_pre/(4K6),
              M/(896 L_X K6), λ*r_s/(128 L_Q K6),
              λ*r_s/(128 L_src)},

    δa = min{r_pre/(4Ccomp),
              M/(896 L_X Ccomp), λ*r_s/(128 L_Q Ccomp),
              d_n/(8 L_X Ccomp), g0/8}.                   (P30)

Every entry is a strictly positive number already defined. The formulas
are a simultaneous finite ledger, not sequential attempts to make an
unknown target price fit by changing h. With strict inequalities in
the state definition, they give

    v_eff<r_pre/2,
    L_X v_eff<M/448,
    L_Q v_eff<λ*r_s/64,
    L_src δp≤λ*r_s/128.                                 (P31)

The last source bound is even stronger than that requested in §2.
Consequently all source, geometry, actual conormal, weak inverse and
support estimates above hold. Combining (S5) and (P17) gives

    ||R(x)-(1-τ)Λ||_X < M/32+M/448=15M/448<M/28.         (P32)

This is the promised physical-input-to-target implication for EVERY
allowed parameter and every allowed pair of smooth full-wall maps.
In particular it is not proved by checking only the two known endpoints.
The slack to the declared cone boundary is at least M/448.

For the floor compare first with the nominal ξ state, for which (S7)
already holds on the entire K. The purely ambient perturbation costs
at most L_X Ccomp δa≤d_n/8, by the same (P17) with the nominal inverse
bound included. Since ||ℓ||=1,

    ℓ(R(x))≥3d_n/4-d_n/8=5d_n/8.                         (P33)

This extra condition is compatible with every other selection in (P30).
It only reduces input tolerances; h* and X remain fixed.

## 7. The actual controller and every fixed-order cost

Fix an eligible input x. Set a=1-τ, τ+=1-a/4 and
τ(t)=τ+t(τ+-τ). Keep z fixed. Along this segment σ=σ0(τ(t))+v and
A=A0(τ(t))+E_A stay in the independent parameter tube, because (P30)
and all source estimates were uniform for 0≤τ≤1. Positivity, all six
root equations, the common root ball, and all geometry bounds persist.

For the selected T, bD,bB stay fixed. Let V_nom,t denote the complete
nominal wall velocity built from the radius velocity and the derivative
of T_u. Formula (P4) with β'(τ), and (P6)–(P8) with the complete
root derivative, give constants V_j^nom such that

    ∫_0^1 ||V_nom,t||_Cj dt≤V_j^nom |τ+-τ|≤V_j^nom.       (P34)

These constants are computed on the preliminary compact parameter tube,
not from the observed path's success. They include h*^(2-2j), all
root/moment derivatives, and every moving-mouth term. A derivative
with respect to τ of the parameter offsets is zero, not discarded.

The actual inner velocity for time dependent allowed bD(t) is exactly

    V_D,t=[∂tΦD,t + DΦD,t V_nom,t]∘ΦD,t^-1.              (P35)

For B use V_B,t=∂tΦB,t∘ΦB,t^-1. Thus for each j a cost bound is the
chain-rule polynomial (P10), integrated in t, of the following
PRE-UPDATE CONTROL DATA:

    sup_t ||bE(t)||_C^(j+1),
    ∫_0^1||∂t bE(t)||_C^j dt,  E=D,B,
    V_l^nom, 0≤l≤j,
    inverse jets of I+bE(t).                              (P36)

Their inverse jets are computed recursively from ||DbE||<1/2 and
the displayed higher seminorms. The C6 bound (S8) is imposed at every
time; for each fixed j the input carries the finite quantities (P36).
The selected T has ∂t bE=0 and uses only the given N_j. This is one
unchanged finite-seminorm interface at x0 and x1.

The cumulative ambient maps and their inverses are controlled by (P5)
applied to (P35). Their differences from the initial map and all
compositions back to the fixed complete reference walls use (P10).
For every fixed j the resulting bound C_path,j is a finite recursively
specified function of N_(j+2), the corresponding optional control data,
and the frozen constants. No new physical scale is chosen.

Finite regraphs can be counted from these same costs. Take a normal
radius below r0/16 and subdivide time whenever the integrated C0
velocity divided by that radius plus integrated C1 velocity reaches
a fixed small number εg. The number of intervals is at most

    1+ceil{[16∫(||V_D||+||V_B||)_C0/r0
                    +∫(||V_D||+||V_B||)_C1]/εg}.          (P37)

On each subinterval the complete-wall normal projection to its starting
wall has nonsingular derivative, by the tubular bound and its C1
closeness. The normal projection, its inverse, graph heights and all
transition jets are bounded by (P10) and the inverse-jet recursion,
using r0/4 and the actual higher wall bounds. Multiplication by the
finite count (P37) pays the cumulative regraph costs. This does not
claim the entire corridor is one tiny normal graph over D0.

Equations (P12), (P15), (P22), (P27)–(P29) apply at EVERY time. They
pay the true complete fields, both conormals, actual new supports/area,
all needed real collars and complete inverses. Their time derivatives
and mixed costs use (P6) for the full operator and the exact (P35).
The sphere, A and A+ remain fixed. There is no complex/deep domain
loss because no such continuation was used.

The ordinary-control format is substantive. At any input with strict
(S8), every chosen real compactly supported smooth ambient direction
on either complete wall admits a sufficiently small nonzero path
bE(t)=bE+tηvE satisfying (S8), after a harmless smooth time cutoff if
desired. Its higher control seminorms are finite input data (P36).
A normal velocity on any chosen complete-wall patch has such an
ambient extension in the proved positive collar. Thus no open inner
or outer patch is declared immovable. There is no all-order cap
obstructing a given smooth direction. The theorem gives no global
exit beyond this particular neighborhood; later migration requires
another actual estimate.

## 8. Static eligibility, exact original-residual comparison and first return

Write c=1/28. The derived uniform estimate (P32) gives for every state
with a=1-τ,

    (a-c)M≤||R(x)||_X≤(a+c)M.                             (P38)

For an eligible input a≥2/9>c, so its actual original residual has
a strictly positive lower bound. At the controller endpoint a+=a/4,
(P32) and (P38) imply

    ||R(Tx)||_X/||R(x)||_X≤(a/4+c)/(a-c).                  (P39)

The derivative of the last expression is -5c/[4(a-c)²]<0. Its maximum
on [2/9,1] is therefore at 2/9, where it equals 23/47<1/2.
During the monotone segment 0≤a(t)≤a, so the path maximum divided
by the original residual is at most (a+c)/(a-c)≤65/47. The proof
does not remove or reset any ambient map and does not pre-increase
the residual. Every endpoint and intermediate field in (P39) is an
actual physical field for the original plane.

The same estimates hold for the optional time dependent ambient inputs
of §7, because their uniform physical bound (P32) was already proved
for every point of the allowed ball; their additional path costs are
(P35)–(P37). The output marked state remains in G with its new bE(1)
and recorded higher finite seminorms. For selected T, bE and all N_j
are literally unchanged.

Now instantiate, not merely assume, the next-input conditions. At x0,
τ=0,z=0,bD=bB=0. At x1=T(x0), τ=3/4,z=0,bD=bB=0. The following
checks apply with the SAME ledger at both points:

- σ0(τ),A0(τ) are the source-defined positive/full-Gram parameters;
  zero offsets satisfy every transverse source margin strictly.
- The actual nominal roots are the unique six roots at the fixed h*.
  No ambient retuning is needed; actual off-root deviations equal zero.
- The complete actual physical geometry and fields have the bounds
  derived in §§3–5. Their actual q charts, inverse charts, support
  annulus, area and both complete inverses satisfy the very same rules.
- Ambient input norms are zero, all N_j=2, and every permitted ordinary
  control has the same full-wall extension and finite-seminorm format.
- For x0, a=1; for x1, a=1/4. Both obey a≥2/9, with lower-guard slack
  at least 1/36. The endpoint τ=0 is allowed; we do not claim a
  two-sided τ neighborhood there.
- By (S5) the actual cone defect at both is ≤M/32<M/28. The cone
  slack is M/224. Every forward τ segment stays inside [0,1].

These are all the hypotheses of MODULE. In particular that module has
no hidden premise a≥8/9, no Gevrey width, no affordable phase profile,
and no success-defined residual threshold. Therefore the next invocation
at x1 is justified by the identical statement and gives x2 at τ=15/16.
It is a full fixed-fraction physical module, not an arbitrary available
movement or a geometry-only neighborhood.

This proves the candidate's MODULE plus its specified FIRST RETURN.
The new content is the certified open physical input format and its
quantitative target consequence, not a third selected decrease.

## 9. Countertests and the exact next unresolved requirement

The selected controller changes a to a/4. Therefore its output meets
the scalar part of E precisely when a≥8/9. The actual x0 has this
property; x1 does not. In particular x2 has a=1/16 and fails E.
If one adds a≥8/9 to the INPUT of a theorem with eligible-output
conclusion, that stronger input is not satisfied by x1. We have not
called that stronger theorem the module or silently dropped its premise.

Also (P33) rules out ANY nonempty universal selfmap inside G that
contracts the same norm by a fixed q<1. Repeated finite applications
would give ||R_j||≤q^j||R_0||<5d_n/8 for some finite j, contradicting
the floor. No convergence, compactness or summability theorem is
needed for this contradiction. Allowing tiny full-wall perturbations
does not remove the floor by itself.

The first remaining requirement for continuing this selected sequence
beyond its second correction is an independently proved different
eligible controller at x2, or a larger actual physical region with a
new target estimate and a paid handoff. It is not supplied here.
Full ordinary motions remain in the allowed control format; there is
no assertion that their already bounded small range reaches an exact
root, or that merely allowing their supports proves such an exit.

For the first-instance reading explicitly requested in TASK R24, the
candidate has MODULE and every same-input hypothesis at x1. For a
universal-return reading of H it does not close H; the exact failed
predicate is a1≥8/9. Both quantifier statements are displayed in S§1
so independent review can decide the consumer scope without a naming
shortcut. No accepted H, invariant iteration or original exact CB pair
is claimed until the appropriate complete native consumer is accepted.

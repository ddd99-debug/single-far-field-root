# Localized exposed-wall motion with actual nonlinear retuning

execution_backend: PHAROS. Worker stage11r2b, continuation round35.
**AUTHOR_UNVERIFIED.** One complete proposition and proof attempt.
No fact_submit is authorized or performed. The assertions below are
not a new accepted fact.

## Fixed physical data and the map being tested

Fix the preassigned k>0, d in S² and the sole incident plane
p(x)=exp(ik d·x), with coefficient exactly one. A legal CB material
is a nonempty bounded path-connected open subset of R³, with
connected compact embedded one-sided C∞ complete boundary and
connected own exterior. Its actual total field U_D=p+s_D solves
the sound-soft Helmholtz problem throughout that complete exterior.
The full complex far-field convention is

    s_D(rθ)=exp(ikr) F_D(θ)/(4πr)+O(r^-2).

Freeze ONE finite design supplied by accepted fact
**be009316fe50f7a8**. Its objects are the fixed outer solid torus
B, inner housing solid torus C, δ>0, all finite routes, mouth
locations, row weights, one degree-one cavity with its entire
three-dimensional resonant kernel, all six protected real tuning
profiles, and the fixed real symmetric Schur target A_m. None of
these is chosen again as the wall motion or h changes.

The accepted reference materials are D_(h,0), with actual tuned
materials D_h=T_(u_h)(D_(h,0)), where u_h∈R⁶ is the accepted root,
|u_h|=O_m(h³). The six-parameter maps T_u are precisely those of
the seed. Put

    t=t_h=h³ exp(-μ/h),

where μ² is the first Dirichlet eigenvalue of the unit disk.
The accepted complete moment-normalized lifts are w^0_(h,j),
j=1,2,3, and the complete complementary field is v_h^0, at u_h.
The three moments, their fixed reference cavity eigenfunctions
φ_j, the zero-moment space W_h, and the bilinear outgoing form
are those of be009. No kernel or complement mode is deleted.

For clarity the observation data, also frozen, are

    K={x:dist(x,∂B)≤δ/4},
    O_η={z∈C³:dist(z,K)<η},
    ||v||_Y=max(sup_(O_η)|v|,4π||v^∞||_(C⁰(S²))).

Here η is the same positive width chosen in be009, v is outgoing,
and v^∞ is its ordinary far field, so 4πv^∞ is FF4. Y consists of
these pairs of holomorphic field and continuous far-field data.
The physical fields will be interpreted as an affine map into Y;
their differences belong to Y. No background field is subtracted
from a physical equation or from a field derivative.

Choose P compactly contained in a slightly larger open patch P⁺
of Γ_C=∂C. Its closure has positive physical separation from all
mouths, rounding regions, entire routes, the cavity and the six
tuning supports. Equivalently one can choose a fixed tubular
neighborhood N of P⁺ disjoint from all those sets, in which the
actual wall equals Γ_C for every sufficiently small positive h.
The normal ν_C points from material into fluid. This support
condition concerns the frozen geometry, not the unknown field q.

Choose once a normal cutoff χ supported in N and equal to one
at Γ_C. For real smooth f supported in P define the ambient map

    Φ_f(y+sν_C(y))=y+sν_C(y)+χ(s) f(y)ν_C(y),

extended by identity, with a fixed tangential cutoff if needed.
All such choices are made before h. Put

    D_h(f,u)=Φ_f(T_u(D_(h,0))).

Use the fixed physical C²(Γ_C) norm, from any fixed finite atlas.
Let E be the closure of C_c^∞(P;R) in that norm. C³ statements mean
Fréchet differentiability on a ball in E, restricted to smooth
f for the actual C∞ materials. The finite regularity index is
therefore **L=2**, chosen before h.

## Proposition being proved

There are r_m>0, h_m>0 and C_m<∞, depending on this frozen design,
P⁺ and its separation, but independent of 0<h<h_m, with the
following properties.

For every real f∈C_c^∞(P) with ||f||_(C²)<r_m there is a real
six-vector u_h(f), unique in the local branch specified in the
proof, satisfying

    u_h(0)=u_h,
    Re Z_h(f,u_h(f))=t_h² A_m,                         (S1)
    |u_h(f)-u_h|≤C_m t_h² ||f||_(C²).                 (S2)

Here Z_h(f,u) is the ENTIRE actual outgoing 3×3 Schur matrix
obtained from the same three reference moments after pullback by
Φ_f∘T_u. The target is exactly the original real target in those
coordinates, including all six independent real matrix entries.
It is not a closed-cavity surrogate.

The family f↦u_h(f) is C³ on the whole r_m ball and

    sup_(||f||<r_m) ||D^j u_h(f)||≤C_m t_h²,
                                  j=1,2,3.             (S3)

The physical D_h(f,u_h(f)) is legal CB. Every route, mouth,
rounding region and protected polar patch is untouched by Φ_f;
the original tuning changes only its original six supports.
B is unchanged, B\closure(D_h(f,u_h(f))) is connected, and

    dist(closure(D_h(f,u_h(f))),∂B)≥δ/2.                (S4)

The same K and the same complex O_η remain valid observation
sets. A literal preservation of the old numerical lower bound δ
would be false for arbitrary outward f on Γ_C; (S4) is the fixed
positive gap retained here. This is an h-independent reduction,
not an h-dependent shape ball.

The COMPLETE original-plane observation map

    F_h(f)=U_(D_h(f,u_h(f)))-U_(D_h(0,u_h)) ∈Y

is C³ and satisfies

    ||F_h(f)||_Y≤C_m||f||_(C²),
    sup_(||f||<r_m) ||D^j F_h(f)||_(E^j→Y)≤C_m,
                                  j=1,2,3.             (S5)

In particular, with the actual first and second derivatives
including all retuning, receiver, Gram, original load and
background changes,

    ||F_h(f)-D F_h(0)[f]
               -(1/2)D²F_h(0)[f,f]||_Y
                       ≤C_m||f||_(C²)³.                (S6)

The same estimate holds about every f₀ in the smaller r_m/2 ball
for increments a whose entire segment stays in the r_m ball.
This is the cubic-size remainder after the full quadratic Taylor
polynomial. P§8 specifies the actual linear and quadratic terms.

The following internal bounds identify what pays (S1)–(S6).
They are included in the one proposition, not separate facts.
For a bounded rescaled vector s∈R⁶ set u=u_h+t_h²s. On an
h-independent product neighborhood in (f,s), the complete
complementary inverse is uniformly bounded. With all lifts pulled
back to the original V_h, one has

    ||w_h(f,s)-w_h^0||_(H¹)≤C_m t_h(||f||_(C²)+t_h|s|),
    ||w_h(f,s)||_(H¹(N))≤C_m t_h,
    ||Z_h(f,u_h+t_h²s)-Z_h(0,u_h)||
                  ≤C_m t_h²(||f||_(C²)+|s|).            (S7)

The reference ambient H¹ norm in (S7) is on the one fixed
truncation ball, using zero extensions through material. The
last estimate is proved from an exact localized two-sided Schur
identity; it is not a normalized-Schur hypothesis.

Let A_h be the union of all complete aperture traces on Γ_C,
which is fixed by both ambient maps. At the retuned parameters,

    μ_h(f)=t_h^-1 Tr_(A_h) w_h(f,u_h(f)) dS

is the vector of full physical aperture measures. Its total
variation is uniformly bounded, and

    ||μ_h(f)-μ_h(0)||_TV≤C_m h^(3/2)||f||_(C²),
    sup_(||f||<r_m)||D^j μ_h(f)||_(E^j→TV)
                       ≤C_m h^(3/2),  j=1,2,3.         (S8)

These are estimates for the entire trace densities, not just
their first transverse modes or their masses. For real parameters
the exact identities remain

    b_h=4π F_h^lift(-d),
    G_h=(F_h^lift)*F_h^lift,
    Z_h=Re Z_h-ikG_h.                                  (S9)

F_h^lift denotes all ordinary far-field columns of the physical
lifts, and the star uses the full L²(S²) inner product. All cross
terms remain. Along the branch,

    λ_min(t_h^-2G_h)≥c_m>0.                            (S10)

The large cavity amplitudes are not suppressed: α_h=t_h^-1c_h.
The actual exterior receiver columns carry the compensating
factor t_h; both factors, the load and the complementary field
are estimated in P, including their derivatives.

## Exact scope

This proposition removes the generic exponential full-inverse
penalty only for this specified localized forward channel, with
the actual small retuning branch. It asserts no uniform inverse
for arbitrary complete-wall or cavity-supported forcing and no
bound for arbitrary six-control excursions. The seed's ch²
complex-control ball is used at its accepted baseline scope and
is not enlarged by a geometric argument.

There is no target controllability, real outer-wall compatibility,
cost bound uniform over changing designs m, favorable comparison
of the actual residual with r_m, infinite iteration, exact second
zero wall or distinct equal-FF4 pair. The exposed zero from
round34 is not a predecessor and is not required. No zero
persistence assertion is added. The fixed-target support
obstruction of A42 is not revisited or contradicted.

The accepted predecessors used at their stated proof scopes are
be009316fe50f7a8 (the seed), 9c6765dbbdd8695f (fixed-space weak
forms and shape dependence), and edce6d1507222d53, part 1
(complete outgoing fields, source/Green and FF4 conventions).
A42 cb0e6543b9e6508a and the wall-safety card receive method
credit only; all carrying localized estimates are proved in P.

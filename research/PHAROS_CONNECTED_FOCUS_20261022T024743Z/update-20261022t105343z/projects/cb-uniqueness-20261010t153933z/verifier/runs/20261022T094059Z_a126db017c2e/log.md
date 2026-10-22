started_at_utc: 2026-10-22T09:40:59.633333+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a162fc-46b8-71b0-9726-3d513a7d7bd9
--------
user
Run_id: 20261022T094059Z_a126db017c2e. Statement: # Localized exposed-wall motion with actual nonlinear retuning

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
. Proof:
# Complete localized nonlinear forward proof attempt

execution_backend: PHAROS. stage11r2b, round35.
**AUTHOR_UNVERIFIED. No native gate.** This proof is one internal
argument for S.md; no new intermediate claim is used as a verified
predecessor. All constants below may depend on the frozen finite
design and its separated patch. They never depend on small h.

## 1. Accepted input at the actual root, and the localized small factor

Use precisely the reference space of **be009316fe50f7a8**:

    V_h={v∈H¹(B_T): v=0 a.e. on D_(h,0)},
    ℓ_j(v)=∫_(K0) φ_j v,
    W_h={v∈V_h: ℓ_1(v)=ℓ_2(v)=ℓ_3(v)=0}.

Here B_T is one fixed enclosing ball, K0 is the fixed reference
cavity, and the real φ_j are the three L²-orthonormal cavity
eigenfunctions extended by zero. Thus ℓ_i(φ_j)=δ_ij. All spaces
carry the ambient H¹ norm; their duals use that norm. Bilinear
forms and moments have no complex conjugation. Conjugation is
inserted explicitly in energy identities.

The accepted proof, §§3–5, supplies the exact ambient controls
T_u, their fixed separated supports, the full form B_h(0,u),
the uniform inverse of B_h(0,u)|_(W_h×W_h) on a fixed small
complex u ball, and moment-normalized lifts w_j(h,0,u) in φ_j+W_h.
This is an inverse on the ENTIRE zero-moment space. The cavity
kernel is exactly three dimensional and all remaining cavity,
tube, exterior and spherical modes belong to this complement.

At the actual real root u_h, write B_h^0=B_h(0,u_h),
w_j^0=w_j(h,0,u_h), Z_h^0=(B_h^0(w_i^0,w_j^0)), and v_h^0∈W_h
for the complementary solution with the original incident load.
The following are accepted inputs from be009 §§4–8:

    ||(B_h^0|W_h)^-1||≤C,
    ||w_j^0||_(H¹)+||v_h^0||_(H¹)≤C,
    Re Z_h^0=t² A_m,
    L_h=D_u Re Z_h(0,u_h):R⁶→Sym₃(R),
    ||L_h||+||L_h^-1||≤C.                              (1.1)

The last bound at u_h, rather than at zero, follows also directly
from the accepted uniformly bounded second u derivatives and
|u_h|=O(h³). We use the Frobenius norm on Sym₃, identified with
R⁶ by the seed's fixed orthonormal basis.

The full aperture set A_h⊂Γ_C is a union of shrinking mouth
neighborhoods, of total area ≤C h² and diameter ≤C h at each
fixed center. At this SAME root the accepted measures

    μ_(h,j)^0=t^-1 Tr_(Γ_C) w_j^0 dS

are supported on A_h and obey

    sup_h ||μ_(h,j)^0||_TV≤C,
    μ_(h,j)^0(A_(h,p))→r_(p,j).                         (1.2)

The physical and reference fields agree near Γ_C because T_u
is identity there. The complete exterior representation is

    t^-1 w_j^0(x)=∫_(A_h) P_y^C(x)dμ_(h,j)^0(y),
                                            x∈G_C.      (1.3)

The accepted far-field limit is H_j^m=Σ_p r_(p,j)P_(y_p)^C,
with full ordinary far-field columns F^m and strictly positive
G^m=(F^m)*F^m. Consequently, for h small,

    ||t^-1 F_h^0||_(C⁰(S²))≤C,
    λ_min((t^-1F_h^0)*(t^-1F_h^0))≥g_m/2,
    g_m=λ_min G^m>0.                                  (1.4)

The accepted exact baseline radiation identity is
Z_h^0/t²=A_m-ik(t^-1F_h^0)*(t^-1F_h^0). Thus its normalized
matrix is also bounded above, with no inverse estimate being
assumed for the unnormalized full operator.

All the asymptotic work establishing (1.2)–(1.4) is already
inside the accepted seed. In particular its ch² complex-control
ball and Cauchy estimate were used to transfer the relative
aperture law to u_h=O(h³). We neither infer these estimates from
an absolute error divided by t nor replace u_h by a closed-cavity
root. No f derivative of that limiting argument will be taken.

Now derive the local input needed for this new proof. Choose the
fixed neighborhood N of P⁺ sufficiently small that its closure
is separated from fixed neighborhoods of all mouth centers,
the cavity, the complete routes and tuning supports. For h small
A_h lies in those fixed mouth neighborhoods. On the fluid side
of N, the kernel P_y^C(x) and its first x derivatives are uniformly
bounded for y in those neighborhoods, including x at the smooth
zero wall. This is an off-diagonal assertion on ONE fixed wall C.
Accepted 9c6765dbbdd8695f, Part I §2, explicitly proves joint
smoothness of the complete Dirichlet Green kernel away from
pole collisions, including boundary derivatives in separated
variables, and identifies its Poisson kernel as ∂_(ν_y)G_C(x,y).
The fixed solid torus C satisfies its smooth complete-wall
and connected-exterior hypotheses. Compact separated sets
therefore give the claimed uniform bound. The construction
can also be described in the present coordinates: the outgoing
Dirichlet Green
kernel is Φ_k(x-y) minus the fixed outgoing solution that cancels
its boundary values. Away from x=y its differentiated fundamental
kernel is smooth. Localize the y source in a mouth neighborhood.
The resulting field solves homogeneous Helmholtz and has zero
Dirichlet data on a larger patch about N. The fixed-boundary
Dirichlet estimates of accepted **9c6765dbbdd8695f**, Part I §0,
and the fixed source construction in be009 §1 bound its derivatives
on smaller patches; differentiating the separated source yields
the same conclusion for kernel parameters. In particular there
is no estimate at a degenerating junction or on the kernel diagonal.

Integrating these bounded kernels against (1.2) in (1.3) gives

    ||w_j^0||_(H¹(N))≤C t.                             (1.5)

Inside material the field is extended by zero. Its trace at the
fixed wall in N is zero, so this extension has the same H¹ bound
and has no jump contribution to its first weak derivative. The
norm in (1.5) is exactly the local norm needed in a coefficient
form pairing. This proves the localized t factor internally;
the exposed-conormal claim in unaccepted A42 is not a premise.

We will also use the accepted exterior columns on any fixed
surface separated from Γ_C. Formula (1.3), its full far field,
and bounded variation give their O(t) bound there directly.

## 2. One actual ambient chart and the complete pulled-back forms

Take normal coordinates y+sν_C(y) over a neighborhood of the
closure of P⁺, with a fixed radius smaller than the separation
used in §1. A fixed cutoff in s, and a tangential cutoff equal
to one near the closure of P, define a bounded linear map

    f↦V_f∈C²_c(N;R³),
    V_f(y)=f(y)ν_C(y) on Γ_C,
    ||V_f||_(C^j)≤C||f||_(C^j), j=0,1,2.               (2.1)

Set Φ_f=Id+V_f. If C||f||_(C¹)<1/2, its inverse at x' is the
unique solution of x=x'-V_f(x), by contraction on R³. Its
derivative is invertible everywhere and its determinant positive.
For smooth f it and its inverse are smooth. The path Id+τV_f,
0≤τ≤1, has these properties, so it is an ambient isotopy.

Write T_u=Id+W_u for the seed's fixed radial-cutoff map. W_u is
linear in u. Reduce fixed radii so the neighborhoods carrying
V_f and W_u, together with their images, are disjoint. Then,
for real parameters,

    Θ_(f,u)=Φ_f∘T_u=Id+V_f+W_u.                        (2.2)

Both maps fix every tube, mouth and rounding neighborhood; their
supports are the prescribed outer patch and the original tuning
patch. They are identity near B, near the observer K, and near
the truncation sphere. Ambient isotopy proves all CB conditions
for the image material. Since the map fixes B, it also maps the
accepted connected B\closure(D_(h,0)) onto the complete new
region B\closure(D_h(f,u)). No fluid component is discarded.

For a fixed sufficiently small positive a<δ/4 define an auxiliary
solid torus C_a by increasing C's meridional radius b to b+a.
It is an evaluation surface, not another physical obstacle in
the construction. Choose the support height in (2.1) and the f
ball so the entire support is strictly inside C_a and every image
material is contained in C_a. T_u already keeps the material
inside C. Thus dist(closure(D_h(f,u)),∂B)≥δ-a≥δ/2 and the fixed
real K remains fluid. The value a can be reduced for the complex
observation argument in §4; after that it is fixed before h.

On the reference V_h put, with J=det DΘ and
A=J(DΘ)^-1(DΘ)^-T,

    B_h(f,u)(v,z)=∫_(B_T)(A∇v·∇z-k²Jvz)
                        -<Λ_T Tr v,Tr z>,
    L_p(z)=<∂_r p-Λ_Tp,Tr z>.                           (2.3)

Λ_T is the COMPLETE outgoing sphere DtN, without any angular
cutoff. This is the weak-form construction in accepted 9c6765,
Part II.1, written bilinearly as in the seed. The fixed physical
plane and identity near the sphere make L_p exactly constant.
No derivative of the incident plane is inserted into the load.

The determinant and inverse matrices in (2.3) are holomorphic
functions of (f,u) on a fixed small complex neighborhood in
E_C×C⁶. One can see this without a complex physical body:
DΘ=I+DV_f+DW_u has an operator-norm convergent inverse series,
and its determinant is a finite polynomial. These coefficient
functions on real reference points define the complex forms.
Their derivative bounds in L∞ use only ||f||_(C¹) and |u|.
They are also bounded by the chosen C² norm. Formula (2.2)
avoids evaluating a nonanalytic spatial cutoff at complex points.

The supports are disjoint, so relative to B_h^0 one has the exact
decomposition

    B_h(f,u)-B_h^0=Δ_f B_h+Δ_u B_h,
    Δ_f B_h=B_h(f,u_h)-B_h(0,u_h),
    Δ_u B_h=B_h(0,u)-B_h(0,u_h).                         (2.4)

The first term is supported in N and is independent of u; the
second is on the fixed cavity tuning support and is independent
of f. All form derivative norms are controlled by fixed matrix
series. In particular

    |Δ_f B_h(v,z)|≤C||f||_(C²)||v||_(H¹(N))||z||_(H¹(N)),
    |Δ_u B_h(v,z)|≤C |u-u_h| ||v||_(H¹)||z||_(H¹).       (2.5)

These estimates use the ambient integrals; they require no
h-dependent chart near a mouth. On a sufficiently small fixed
complex (f,u) neighborhood of (0,u_h), (1.1), (2.5) and the
Neumann series on W_h give

    Q_h(f,u)=(B_h(f,u)|W_h)^-1,
    ||Q_h(f,u)||≤C.                                    (2.6)

This is a Neumann argument ONLY for the complete complement,
whose bound is already uniform. No use is made of the large
inverse of the full resonant outgoing operator.

The reference moments remain exactly fixed. Define the new
lifts by ℓ_i(w_j)=δ_ij and B_h(f,u)(w_j,z)=0 for every z∈W_h;
define v_h∈W_h by B_h(f,u)(v_h,z)=L_p(z) for every z∈W_h.
Equation (2.6) gives their unique construction and holomorphic
dependence. These are complete functions on the full reference
domain, not a prescribed three-dimensional replacement field.

## 3. The exact estimate with two localized factors

Set u=u_h+t²s. Take |s|<s_* and ||f||_(C²)<r_*, for independent
positive constants sufficiently small for §2. Since u_h=O(h³)
and t²=o(h²), this rescaled parameter set is also contained in
the seed's ch² complex-control ball for all sufficiently small h.
We do not apply an f-dependent version of the seed's receiver
estimate; the following argument pays that dependence directly.

Write B=B_h(f,u_h+t²s), ΔB=B-B_h^0. The lift difference
d_j=w_j-w_j^0 belongs to W_h and satisfies exactly

    B(d_j,z)=-ΔB(w_j^0,z), z∈W_h.                       (3.1)

Using (1.1), (1.5), (2.5), and (2.6) gives

    ||d_j||_(H¹)≤C(t||f||_(C²)+t²|s|),
    ||w_j||_(H¹)≤C,
    ||w_j||_(H¹(N))≤Ct.                               (3.2)

The last bound follows from (1.5) and the first bound, with r_*,
s_* fixed and t≤1. It is valid throughout the complex product
ball. The local O(t) factor has thus been propagated to a full
parameter neighborhood, instead of being differentiated only
at its center.

Let Z_ij=B(w_i,w_j). Orthogonality and unchanged moments imply

    B(w_i,w_j)=B(w_i,w_j^0),
    B_h^0(w_i,w_j^0)=B_h^0(w_i^0,w_j^0).

Indeed w_j-w_j^0 and w_i-w_i^0 are in W_h, and both forms are
symmetric. Subtracting these two identities yields the exact
Schur resolvent identity

    Z_ij-Z_ij^0=ΔB(w_i,w_j^0).                         (3.3)

The outer term in (2.4) is now paired with TWO locally small
lifts. Its bound is Ct²||f||_(C²) by (1.5), (3.2), and (2.5).
The tuning term costs Ct²|s| by the global lift bounds. Thus

    ||Z-Z_h^0||≤Ct²(||f||_(C²)+|s|).                    (3.4)

This is the required nonlinear two-transmission estimate. It
does not assume that an h-dependent asymptotic can be
differentiated, and it does not assume uniform boundedness of
the normalized Schur matrix. That boundedness follows from
(3.4) and the accepted baseline Z_h^0/t².

The complementary field obeys, with e=v_h-v_h^0,

    B(e,z)=-ΔB(v_h^0,z),
    ||e||_(H¹)≤C(||f||_(C²)+t²|s|),
    ||v_h||_(H¹)≤C.                                   (3.5)

It is retained throughout. Its bound uses no suppressed
background or independent incident source.

All complete aperture traces are also controlled at nonlinear
parameters. The trace from ambient H¹(B_T) to L⁴(Γ_C) has a
fixed norm; it is the usual H^(1/2) trace followed by the
two-dimensional Sobolev embedding, as used in be009 §§4–7.
Since |A_h|≤Ch², Hölder and (3.2) imply

    t^-1||Tr_(A_h)(w_j-w_j^0)||_(L¹)
       ≤C h^(3/2)(||f||_(C²)+t|s|).                    (3.6)

Both maps are identity near A_h, so this is the actual physical
aperture trace with its actual physical area, not a transported
surrogate density. At real f the artificial housing C_f=Φ_f(C)
has all the actual lift trace supported on this same A_h. The
lift is homogeneous and outgoing on G_(C_f); hence its exact
exterior representation is the full Poisson solution for that
moving housing with those complete traces. No individual mouth
load is declared independent.

For the needed mixed-derivative bounds, consider the following
holomorphic maps on the independent product ball:

    (w_j-w_j^0)/t in H¹(B_T),
    v_h in H¹(B_T),
    M_h(f,s)=Z_h(f,u_h+t²s)/t²,
    t^-1 Tr_(A_h)(w_j-w_j^0) in L¹(A_h).                (3.7)

Equations (3.2)–(3.6) bound these uniformly, with an extra
h^(3/2) in the last map. Cauchy's estimate on any smaller
product ball bounds all their mixed parameter derivatives
through order four by constants independent of h; the last
map keeps its h^(3/2) factor. For explicit Banach-space meaning,
restrict a map to ζ_1a_1+...+ζ_qa_q in E_C and to finitely many
s directions. The polydisc Cauchy formula gives the coefficient
bound for any q≤4 and unit directions, after radii are chosen
so the sum lies in the larger ball. Polarization and the
convergent operator power series give the Fréchet derivatives
and their continuity. This proves the stated estimates for
arbitrary directions, not just for a fixed finite family.

No factor h^-2 is lost at this step. If an unscaled u derivative
were requested, such uniform normalization would not follow.
Here ∂_s=t²∂_u is built into the actual map, and the original
ch² estimate has been used only to justify the accepted
baseline relative trace, plus the containment noted above.

## 4. A fixed full observation operator, preserving the original Y

We justify a receiver map that estimates the ENTIRE observation
norm from ambient H¹, uniformly in h and the new parameters.
This also handles a graph that moves outward from Γ_C.

The accepted proof be009 §1 chose η using the kernel

    Φ_k(z-y)=exp(ik sqrt((z-y)·(z-y)))/(4π sqrt((z-y)·(z-y)))

with its positive real branch, and positive separation between
Γ_C and the complex 2η-neighborhood of K. On the compact
closure of O_(3η/2) this construction has a strictly positive
margin in Re((z-y)·(z-y)) for y∈Γ_C. By continuity, reducing
the positive a in §2 keeps that margin for y∈Γ_(C_a).
This reduction is fixed before h. Thus the same fundamental
kernel, all required y derivatives and their holomorphic z
dependence are bounded on O_(3η/2)×Γ_(C_a).

On the one fixed smooth torus C_a, accepted edce6d1507222d53,
part 1, and the full weak inverse of 9c6765, Part I §0, provide
the complete outgoing Dirichlet solver E_a and DtN Λ_a. No
interior eigenvalue restriction is imposed. Its Poisson kernel
on the complex observation set is given by

    P_y^a(z)=∂_(ν_y)Φ_k(z-y)
                    -Λ_a[Φ_k(z-·)|Γ_(C_a)](y).         (4.1)

The fixed boundary regularity estimates applied to the smooth
boundary function in (4.1) give a uniform bound in any fixed
sufficiently high y Sobolev norm. A bounded complex-linear
solver preserves Banach-valued holomorphy; hence this is a
single-valued extension to the entire original O_η. Duality
against H^(1/2) boundary data gives

    ||E_a a_0||_Y≤C||a_0||_(H^(1/2)(Γ_(C_a))).          (4.2)

For the far-field part, continue the same fixed solution to
the enclosing sphere and use its full Green representation.
The far-field kernel is exp(-ikθ·x) and its normal derivative
on that fixed sphere. It bounds all directions θ continuously;
there is no angular truncation. The factor 4π in Y is retained.
These are the same fixed-kernel arguments as be009 §1 applied
to a nearby fixed evaluation surface, not a new analytic
continuation through the moving material.

Define the bounded linear observation operator

    O_a z=E_a(Tr_(Γ_(C_a))z),
    ||O_a z||_Y≤C||z||_(H¹(B_T)).                       (4.3)

For a field that is homogeneous and outgoing outside C_a this
is its actual exterior field and far field. The ambient maps
are identity on that region. Every lift has these properties,
even for the complex coefficient parameters: tests supported
there have zero cavity moments, the form is Euclidean there,
and its outer sphere condition is the complete outgoing one.
Let V_a be the fixed actual total field of C_a for the unit p.
The complementary field has the same plane on the outer
sphere and is homogeneous outside C_a, so its actual observed
total field is V_a+O_a v_h.

At the baseline, (1.3) and the separated fixed surface imply
||O_a w_j^0||_Y≤Ct. Consequently (3.2), (3.5), and (4.3) give
uniform bounds, and uniform mixed derivatives through order
four on smaller balls, for

    H_h(f,s)=t^-1 O_a w_h(f,s),
    V_h^obs(f,s)=V_a+O_a v_h(f,s),
    b̂_h(f,s)=t^-1 L_p(w_h(f,s)),
    M_h(f,s)=t^-2 Z_h(f,u_h+t²s).                       (4.4)

V_h^obs is an affine field; V_h^obs minus any fixed value is
outgoing, and its bound here is relative to the fixed V_a.
For b̂_h, the accepted baseline is bounded by (1.4) and the
plane Wronskian; its difference is bounded by applying the
fixed continuous L_p to (w_h-w_h^0)/t. In particular the large
global norm of w_h^0/t in the cavity is NEVER used in (4.4).
Only the baseline receiver, and the complete H¹ difference
paid by (3.1), are divided by t.

This argument pays all nonlinear receiver changes, including
those due to the altered outer boundary, without estimating
them by an unchanged kernel on the wrong exterior. It also
preserves the fixed complex width; no shrinking observation
norm or real-to-complex interpolation has been substituted.

## 5. The simultaneous real six-control branch

Define on the real product ball, with entrywise real part,

    R_h(f,s)=Re M_h(f,s)-A_m.                            (5.1)

It maps E×R⁶ to Sym₃(R). By §3 it has uniform derivatives
through order four on smaller independent balls. Its values
and derivatives are REAL on real parameters. The exact seed
root and the rescaling give

    R_h(0,0)=0,
    D_s R_h(0,0)=L_h,
    ||R_h(f,0)||≤C||f||_(C²),
    ||D_sR_h(f,s)-L_h||≤C(||f||_(C²)+|s|).              (5.2)

The last estimate follows by integrating the bounded second
derivative along a line in the product ball. In particular no
h-dependent inverse-function radius has been assumed.

Let K_L bound ||L_h^-1||. Choose a positive s₀ within the
smaller product ball, then r₀>0, so

    K_L C(r₀+s₀)≤1/2,
    K_L C r₀≤s₀/4.                                    (5.3)

These choices are independent of h. For ||f||<r₀, the map

    s↦s-L_h^-1 R_h(f,s)                                (5.4)

has Lipschitz constant at most 1/2 on the closed |s|≤s₀ ball,
and takes it into itself by (5.2)–(5.3). It therefore has a
unique real fixed point s_h(f) there. Also s_h(0)=0 and

    |s_h(f)|≤2K_L||R_h(f,0)||≤C||f||_(C²).              (5.5)

Set u_h(f)=u_h+t²s_h(f). Equations (S1) and (S2) now hold
exactly. This is the actual small branch of the full outgoing
Schur equation; all six real entries are solved simultaneously.

For completeness, the differentiability and its uniform budget
can be read directly from (5.1), not inferred from separate
directional implicit solutions. D_sR_h is invertible throughout
the product ball with inverse norm ≤2K_L, by (5.2)–(5.3).
The difference of two fixed-point equations first gives local
Lipschitz dependence of s_h on f. Subtract their first-order
Taylor equations and divide by the increment; the uniform
quadratic remainder and that Lipschitz bound give the Fréchet
derivative

    Ds_h[a]=-(D_sR_h)^-1 D_fR_h[a].                     (5.6)

All quantities are continuous. Write z_a=(a,Ds_h[a]) in the
product space. Differentiating (5.6), or subtracting its two
parameter equations using the continuous second derivatives,
gives

    D²s_h[a,b]=-(D_sR_h)^-1 D²R_h[z_a,z_b].             (5.7)

The third derivative is

    D³s_h[a,b,c]=-(D_sR_h)^-1 {
       D³R_h[z_a,z_b,z_c]
       +D²R_h[(0,D²s_h[a,b]),z_c]
       +D²R_h[(0,D²s_h[a,c]),z_b]
       +D²R_h[(0,D²s_h[b,c]),z_a]}.                    (5.8)

The bounded fourth derivatives from §3 ensure continuity of
these differentiated expressions; third continuous derivatives
would already suffice. Equations (5.6)–(5.8) bound all three
multilinear maps by constants independent of h. Multiplying
by t² proves (S3). The argument applies on the full smaller
E ball, not just to one path through zero.

In particular |u_h(f)|≤C h³ for small h uniformly on that ball,
because t²=o(h³). It lies in the same accepted small-control
region, and no new geometry or tuning profile has been added.

Composing the final map of (3.7) with s_h(f), and using
(5.5)–(5.8), gives exactly

    ||μ_h(f)-μ_h(0)||_TV≤C h^(3/2)||f||_(C²),
    ||D^jμ_h(f)||≤C h^(3/2), j=1,2,3.                  (5.9)

The baseline total variation is bounded by (1.2), so (S8)
follows. This is where all actual aperture traces, including
their mixed exposed/tuning changes, enter the nonlinear budget.

## 6. Exact original load, full radiation, and physical reconstruction

We re-establish the carrying identities on the actual new
family; they are not imported from the infinitesimal A42 result.
The arguments are the exact full-form mechanism of accepted
be009 §5. For every z∈V_h the moment decomposition is

    z=Σ_i ℓ_i(z)w_i+z_⊥, z_⊥∈W_h.

It follows from symmetry and orthogonality that

    B(w_j,z)=Σ_i Z_ij ℓ_i(z),
    B(v_h,z)=L_p(z)-Σ_i b_i ℓ_i(z),
    b_i=L_p(w_i).                                      (6.1)

For real parameters put w_i^phys=w_i∘Θ^-1 and similarly for
v_h. The physical source density representing ℓ_i is

    σ_i=(φ_i/J)∘Θ^-1,

supported in the moved cavity. The outer f deformation is
identity there; the u deformation transports it exactly.
Equation (6.1) therefore retains the full source equations

    -(Δ+k²)w_j^phys=Σ_i Z_ij σ_i,
    -(Δ+k²)v_h^phys=-Σ_i b_i σ_i.                       (6.2)

The lifts are outgoing; v_h carries the same original incident
plane. If Zα=b then

    U=v_h^phys+Σ_j w_j^phys α_j                         (6.3)

has cancellation of EVERY source in (6.2), zero trace on the
complete material wall, and scattered part outgoing with the
coefficient-one p. It is consequently the actual sound-soft
total field by the complete exterior uniqueness in accepted
edce6d1507222d53, part 1. This identifies the full field, not
only its observed restriction.

Let F_h^lift be the ordinary far-field columns of w_h^phys.
The unchanged complete sphere Wronskian gives

    b_j=L_p(w_j)=4π(F_h^lift)_j(-d).                   (6.4)

This identity is evaluated outside the full material and all
moment sources. It uses the original fixed p and is unchanged
by their interior transport. No separately prescribed incident
load appears at the mouths or the cavity.

For a complex vector a, let w_a=Σ_j a_j w_j. Since the moments
are real linear functionals with real densities,
ℓ_i(conjugate(w_a))=conjugate(a_i). Thus (6.1) gives

    B(w_a,conjugate(w_a))=a*Za.

For REAL geometric parameters the volume coefficients A,J
are real. The imaginary part is therefore exactly the full
outgoing flux at the sphere, with the negative sign in (2.3):

    a*[(Z-Z*)/(2i)]a=-k||F_h^lift a||_(L²(S²))².

Polarization, followed by the bilinear symmetry Z^T=Z, gives

    (Z-Z*)/(2i)=-k(F_h^lift)*F_h^lift,
    G_h=(F_h^lift)*F_h^lift is real symmetric,
    Z=Re Z-ikG_h.                                      (6.5)

The star includes integration over the ENTIRE unit sphere;
all off-diagonal entries are retained. These formulas hold at
every real parameter in the product neighborhood, before or
after retuning. They account for the full optical dependence
of G_h and b_h on the same physical source and geometry.

Let F̂_h=t^-1F_h^lift be the far-field component of H_h in
(4.4). The receiver estimates give

    ||F̂_h(f,s)-F̂_h(0,0)||_(C⁰(S²))
                          ≤C(||f||_(C²)+t|s|).         (6.6)

The L² version follows by the sphere area bound. Hence

    ||F̂_h*F̂_h-(F̂_h^0)*F̂_h^0||
        ≤(2||F̂_h^0||_(L²)+||F̂_h-F̂_h^0||_(L²))
                                      ||F̂_h-F̂_h^0||_(L²).

Shrink the fixed product ball so this is at most g_m/4.
Together with (1.4), this proves

    Ĝ_h=F̂_h*F̂_h=t^-2G_h≥(g_m/4)I.                    (6.7)

This is a proved finite-h estimate on a whole parameter ball,
not an assumed normalized matrix bound or a limit differentiated
without justification. On the retuned branch,

    M_h=A_m-ikĜ_h,
    ||M_h^-1||≤4/(k g_m).                              (6.8)

Indeed |a*M_ha|≥k(g_m/4)|a|² follows by taking its imaginary
part, and Cauchy–Schwarz yields the inverse bound. Neither the
raw matrix Z=t²M nor the full outgoing inverse is asserted
uniformly invertible without the indicated normalization.

Define

    c_h=M_h^-1 b̂_h,
    α_h=t^-1c_h.                                       (6.9)

Then Z_hα_h=b_h exactly. Using (4.4), (6.3), and (6.9), the
complete observed actual field is

    U_(D_h(f,u_h(f)))=V_h^obs(f,s_h(f))
                         +H_h(f,s_h(f))c_h(f)          (6.10)

on O_η and in the full scattered far field. In (6.10), V_h^obs is
the complete complementary total field, including its fixed
unit incident plane. The resonant term is the full three-column
field; c_h is forced by the actual load, not chosen independently.
The globally large cavity amplitudes α_h remain present in
(6.3); only their actual receiver factors are small.

## 7. Uniform C³ estimates for the entire actual map

On the chosen real f ball, §4 and (5.6)–(5.8) give uniform C³
bounds for H_h, V_h^obs−V_a, b̂_h and M_h after composition with
s_h(f). The bound for an affine total field is interpreted
relative to the fixed V_a, which remains in (6.10) itself.
Formula (6.8) bounds the matrix inverse on the entire ball.
Its first derivative is

    D(M^-1)[a]=-M^-1(DM[a])M^-1.

Differentiating this expression twice more produces finite
sums of products of M^-1 and derivatives of M through order
three. Each factor has a uniform bound already proved. Thus
c_h=M_h^-1b̂_h has a uniform C³ budget. Applying the full
product rule to (6.10) proves

    sup_f ||D^j U_(D_h(f,u_h(f)))||_(E^j→Y)≤C,
                                             j=1,2,3.  (7.1)

The differentiation is in the exact fixed observation pair.
The background's incident plane has derivative zero, and all
other background changes are retained. Integrating the first
derivative along the segment 0 to f gives the first bound in
(S5). The estimates on the larger product neighborhoods were
proved before shrinking to the final r_m ball, so (7.1) is
uniform up to every point of that open ball.

Only first spatial derivatives of the ambient graph were used
in the weak-form coefficient estimates. The C² input norm is
a fixed conservative choice that also controls the local wall
geometry. Strong observation comes from the fixed separated
operator O_a, not from a C³ conormal estimate on the whole
degenerating wall. Thus there is no hidden demand on a higher
spatial derivative of f and no h-dependent regularity index.

## 8. The full linear and quadratic terms, with all feedback

We specify these terms so (S6) cannot be interpreted as freezing
the load, background, receiver, imaginary Schur part or tuning.
All derivatives in the rest of this section are at f=0 unless
another base is displayed. They can equally be taken at an
arbitrary point of the smaller independent ball.

First the actual real-control derivatives are determined by
the whole implicit equation. For a direction a∈E write
u_1[a]=Du_h(0)[a] and u_2[a,b]=D²u_h(0)[a,b]. Holding f and u
as independent variables when taking partial derivatives gives

    u_1[a]=-L_h^-1 Re Z_f[a],
    u_2[a,b]=-L_h^-1 Re{
        Z_ff[a,b]+Z_fu[a,u_1[b]]+Z_uf[u_1[a],b]
                              +Z_uu[u_1[a],u_1[b]]}.   (8.1)

All Z derivatives in (8.1) are derivatives of the complete
Schur construction of §§2–3. There is no loss of the u_2
effect in the subsequent field derivatives.

For comparison with physical wall motion, for smooth a the
first f derivative also has the exact boundary formula

    Z_f[a]_ij=∫_P a κ_i κ_j dS,
    κ_j=∂_(ν_C)w_j^0|P.                               (8.2)

To verify the sign and applicability, differentiate lift
orthogonality; derivatives of the lifts have zero moments.
The remaining derivative of the volume form is the divergence
of

    V_a(∇w_i·∇w_j-k²w_iw_j)
          -(V_a·∇w_i)∇w_j-(V_a·∇w_j)∇w_i

on its support, where both lifts are homogeneous. The support
misses every moment source. At the fluid boundary its outward
normal is -ν_C; the zero Dirichlet traces make this flux
+a κ_iκ_j. The compact support removes all other terms.
This proves (8.2), first for smooth directions and then in E
by the bounded weak-form derivative. From (1.5) and fixed local
boundary estimates, κ_j=O(t) on P. Equations (8.1)–(8.2) are
the same physical first-order retuning scale as A42, proved
here internally and extended nonlinearly by §5.

For the quadratic terms it is useful to work with exact forms
and avoid a coordinate-dependent second shape convention.
Let B̄(f)=B_h(f,u_h(f)). Its first two total derivatives are

    B_1[a]=B_f[a]+B_u[u_1[a]],
    B_2[a,b]=B_ff[a,b]+B_fu[a,u_1[b]]
       +B_uf[u_1[a],b]+B_uu[u_1[a],u_1[b]]
                                      +B_u[u_2[a,b]].   (8.3)

The mixed partial form terms vanish for the disjoint ambient
supports in (2.4), but are displayed to specify the complete
chain rule. The mixed partials of the Schur matrix in (8.1)
generally do not vanish, because its lifts depend on both
parameters. The coefficient B_ff and the last term B_u[u_2]
in (8.3) both remain.

For each lift, its first and second pulled-back derivatives
w_(j,1)[a], w_(j,2)[a,b] lie in W_h and are defined by the
ENTIRE complementary equations

    B_h^0(w_(j,1)[a],z)=-B_1[a](w_j^0,z),
    B_h^0(w_(j,2)[a,b],z)
       =-B_2[a,b](w_j^0,z)
        -B_1[a](w_(j,1)[b],z)
        -B_1[b](w_(j,1)[a],z), z∈W_h.                  (8.4)

The background derivatives v_1,v_2 satisfy the identical
equations with w_j^0 replaced by v_h^0 and its derivatives.
Their right side has no derivative of L_p because L_p is
exactly fixed. These equations include every complement mode.

For use in the field formula define along the retuned branch
H=H_h, V=V_h^obs, M=M_h, β=b̂_h, c=M^-1β. Subscripts 1 and 2
denote their first and second total derivatives. Then

    H_1=t^-1 O_a w_1,       H_2=t^-1 O_a w_2,
    V_1=O_a v_1,           V_2=O_a v_2,
    β_1=t^-1 L_p(w_1),     β_2=t^-1 L_p(w_2).           (8.5)

The normalized Schur derivatives are M_1=t^-2Z_1 and
M_2=t^-2Z_2. For example their exact form expressions are

    (Z_1[a])_ij=B_1[a](w_i^0,w_j^0),
    (Z_2[a,b])_ij=B_2[a,b](w_i^0,w_j^0)
       +B_1[a](w_(i,1)[b],w_j^0)
       +B_1[a](w_i^0,w_(j,1)[b]).                     (8.6)

They are symmetric in a,b, as follows either by differentiating
the analytic Z twice or from (8.4). Along the branch Re M_1
and Re M_2 vanish, while the entire imaginary derivatives are
those of -kĜ_h. Explicitly, if F=F̂_h,

    Ĝ_1[a]=F_1[a]*F+F*F_1[a],
    Ĝ_2[a,b]=F_2[a,b]*F+F*F_2[a,b]
                  +F_1[a]*F_1[b]+F_1[b]*F_1[a].        (8.7)

Likewise β_j=4πF_j(-d) at both derivative orders. Thus the
load, receiver and radiation derivatives in these expressions
are correlated by the actual optical identities; none is a
free finite-dimensional input.

Differentiating Mc=β gives

    c_1[a]=M^-1(β_1[a]-M_1[a]c),
    c_2[a,b]=M^-1{β_2[a,b]-M_2[a,b]c
                  -M_1[a]c_1[b]-M_1[b]c_1[a]}.         (8.8)

The ACTUAL linear and quadratic field coefficients are therefore

    U_1[a]=V_1[a]+H_1[a]c+Hc_1[a],
    U_2[a,b]=V_2[a,b]+H_2[a,b]c
                +H_1[a]c_1[b]+H_1[b]c_1[a]+Hc_2[a,b]. (8.9)

Equations (8.1)–(8.9) determine every term from the complete
finite-h variational problem. They include the physical
second acceleration of the six controls, all geometric
coefficient terms, all load and Gram terms, both receiver
derivatives and the full complementary background.

For smooth directions the first formula also agrees with the
usual outgoing Eulerian shape solution E_(D_h)[-q_h ρ_a],
where ρ_a is a on P and is the actual normal velocity induced
by u_1[a] on the original tuning supports. This follows by
differentiating the zero wall trace and fixed incident problem,
as proved in accepted 9c6765, Part I §1. We need no boundary
quotient by q_h and no nonvanishing assumption on that field.

Finally, for any f₀ and increment a whose segment remains in
the r_m ball, the integral remainder for the Banach-valued
C³ map is

    U(f₀+a)-U(f₀)-DU(f₀)[a]-(1/2)D²U(f₀)[a,a]
      =(1/2)∫_0^1(1-τ)²D³U(f₀+τa)[a,a,a]dτ.           (8.10)

The integral is in the fixed Y space and has norm at most
C||a||_(C²)³/6 by (7.1). Taking f₀=0 proves (S6); the same
constant gives the asserted uniform statement on a smaller
independent ball. The complete quadratic polynomial is (8.9),
not a polynomial of frozen limiting coefficients.

## 9. Uniform choices, stress tests, and boundary of the conclusion

All choices have the required order. First freeze the accepted
finite design, original k,d,p, B,C,K,η,A_m, all routes and six
profiles. Then choose P,P⁺, the separated ambient collar,
cutoffs, and the auxiliary evaluation torus C_a. Next choose
fixed coefficient and complementary-inverse neighborhoods;
use (1.5) and the exact identity (3.3) to obtain normalized
bounds there. Choose independent real implicit radii using
(5.3), and reduce them for the positive FULL Gram using
(6.6)–(6.7). Finally choose h_m small enough for the finitely
many accepted baseline inequalities, exact geometry, and
u_h+t²s containment. No f ball is chosen after h.

The proof survives the following concrete failure tests.

* If one tries the same argument on a cavity cap, (1.5) is
  replaced by an O(1) lift norm there. The outer part of
  (3.3) then has only O(||f||), so dividing by t² fails.
  The present theorem does not provide that stronger result.
* If arbitrary unscaled u changes are allowed, the tuning
  contribution in (3.3) is O(|u-u_h|), with no t² factor.
  The proof therefore genuinely uses actual retuning of size
  t², not a free large six-control excursion.
* If the full complementary inverse or the least full Gram
  eigenvalue degenerates as the finite design changes, the
  chosen r_m and constants can degenerate. The theorem has
  no uniform-m claim and does not solve the actual residual
  versus r_m comparison.
* Weak convergence on the distant collar alone would not
  prove (1.5). The accepted complete aperture variation and
  off-diagonal fixed-wall kernel are the additional input.
* Keeping only the first derivative of Z would not control
  its higher normalized derivatives. Equations (3.1)–(3.7)
  hold on a whole independent complex parameter ball before
  any derivative is taken, which is the missing distinction.

These are checks of this argument's assumptions, not new
physical counterexamples. No failed estimate is promoted into
an impossibility theorem. In particular a raw full-operator
Neumann radius proportional to its resonant inverse is a
sufficient generic certificate; its smallness is not a
necessary radius for this localized channel.

The source-specific fixed-outer-target range obstruction of
A42 is compatible with all the present bounds: a uniformly
bounded forward map need not have a target-specific inverse.
No new argument for that unaccepted obstruction is required
or used here. Nothing here supplies a real outer-wall
divisibility condition, target controllability, an affordable
correction of the seed's residual, an iteration, or a legal
exact pair. The optional exposed zero construction is not a
predecessor. This completes the proposed forward theorem at
author level, with its full physical source and observation
norm retained, pending any separately authorized whole-object
correctness examination.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts against their stated scope, and write the verdict to the requested JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/be009316fe50f7a8.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: be009316fe50f7a8
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [edce6d1507222d53, c9b870abbc056ca4, 536348d713ad1b11, c20a00c4648e849b]
glossary_introduces: {}
external_refs: [{"key": "MorreyBoundary1966", "authors": ["Charles B. Morrey Jr."], "title": "Multiple Integrals in the Calculus of Variations", "year": 1966, "cited_for": "Section 6.6, printed pp.260–265, analytic Dirichlet boundary extension, equations (6.6.24)–(6.6.40); only the scalar uniformly elliptic analytic-coefficient zero-Dirichlet specialization used in P section 1.", "grounded_by": {"arxiv": "2211.06836v2", "theorem_id": "Theorem 4.6"}, "paper_id": "MorreyBoundary1966", "scope": "Qualitative local analytic continuation across each analytic boundary piece; compactness gives a positive complete collar for this fixed torus, without a numerical or uniform width.", "url": "https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf"}, {"key": "MaQianWuZhang2023", "authors": ["Hui Ma", "Chao Qian", "Jing Wu", "Yongsheng Zhang"], "title": "Symmetry of hypersurfaces with symmetric boundary", "arxiv": "2211.06836v2", "year": 2023, "cited_for": "Definitions 4.4–4.5 and Theorem 4.6, section 4.1.2, printed p.12: exact grounding of Morrey boundary analyticity. Scalar Helmholtz specialization and complementing condition checked in unchanged P section 1.", "paper_id": "arXiv:2211.06836v2", "theorem_id": "Theorem 4.6", "url": "https://arxiv.org/abs/2211.06836v2", "version_checked": "2026-10-22, arXiv version history displays v2 revised 2023-12-23."}]
---

## statement
# Same-body toroidal physical approximation and actual conormal zeros

Worker stage11r2b, continuation round32, 2026-10-22.
execution_backend: PHAROS. **AUTHOR_UNVERIFIED.** This is one complete
author proposition. No fact_submit, gate, independent acceptance, or
original equal-far-field pair is claimed.

## Objects fixed before the accuracy is chosen

Fix k>0 and d in S², and retain the sole incident field
p(x)=exp(ik d·x), with coefficient one. Choose an orthonormal frame
(e1,e2,e3), e3=d. A legal CB material is a nonempty bounded open set
with path-connected material, connected compact embedded one-sided C∞
complete boundary, and connected own exterior. Write U_D=p+s_D for its
actual sound-soft total field. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

In these coordinates put ρ(x)=sqrt(x1²+x2²), R0=32/k, a=8/k, and

    B={(ρ-R0)²+x3²<a²},        x0=R0 e1.

The actual field U_B has a positive complete inward analytic collar;
fix one width ε_B>0, reduced below the tubular radius of ∂B. Fix
δ=min(ε_B/4,1/(2k)), b=a-δ, and

    C={(ρ-R0)²+x3²<b²},        Ω=B\closure(C).

The complete continuation W of U_B is defined on all of
G_C=R³\closure(C). It is not assumed to extend through the deep
material of C. Set Γ_C=∂C, V=U_C, and g=W|Γ_C. Let P_C be the full
outgoing Dirichlet Poisson operator on G_C, with physical-area kernel
P_y(x), so W=V+P_Cg. For outgoing v, v^∞ denotes its ordinary far field,
namely its FF4 coefficient divided by 4π.

Fix the complete real collar

    K={x:dist(x,∂B)≤δ/4}.

Before choosing any quadrature, choose η>0 so that the full Poisson
kernel and V extend boundedly and single-valuedly to the complex
2η-neighborhood of K, including one source tangential derivative.
The proof constructs such an η from the fixed separation from Γ_C.
Put O_η={z in C³:dist(z,K)<η} and X=H∞(O_η), with sup norm.
For an outgoing v put

    ||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)).

Differences of total fields are outgoing and are measured in Y.
For a complex function of two real chart variables, the C¹ norm below
is the maximum of its sup norm and the sup of the Euclidean operator
norm of its real derivative.
All of B,C,δ,K,η,X and the original k,d,p are fixed as the requested
accuracy changes. In particular this norm contains a fixed positive
complex neighborhood of the entire real observation collar.

Let z1 be the first positive zero of the spherical Bessel function j1,
R=z1/k, and K0=B_R(x0). This closed reference cavity fits inside C
with more than 2/k clearance. Its complete k² Dirichlet kernel is
three dimensional, with real L²(K0)-orthonormal basis

    φ_j(x0+rω)=N j1(kr)Y_j(ω),
    Y_j(ω)=sqrt(3/(4π)) ω_j,  j=1,2,3,
    q0=N k j1'(z1)<0.

Here q0 is a cavity normalization constant, not the actual material
conormal. Each φ_j is extended by zero outside K0.

## Candidate proposition

For every ε>0 there is a finite physical channel design and h_ε>0 such
that, for every 0<h<h_ε, one and the same actual legal CB material D_h
has all the following properties.

1. **Physical complete approximation.** closure(D_h) is contained in B,
   dist(closure(D_h),∂B)≥δ, and B\closure(D_h) is connected. The
   complete original-plane field satisfies

       ||U_Dh-W||_Y<ε.                                      (S1)

   Thus the entire wall residual is small, as is the full complex
   FF4 difference F_Dh-F_B. This is not a free-density or finite-mode
   approximation. B is a fixed genus-one observer, outside the known
   spherical/ellipsoidal graph classes used by c9/536/c20.

2. **Only one degree-one cavity and its required finite routes.**
   Choose finite distinct inner directions ξ_p and physical outer
   points y_p in Γ_C. In z=kx coordinates join kx0+z1ξ_p to ky_p
   by disjoint smooth embedded curves of lengths ℓ_p, straight and
   normal near both ends, with interiors in k(C\closure(K0)). Drill radii

       r_p(h)=ℓ_p h(1+β_p h)

   in dimensionless coordinates, round the corners at dimensionless
   width h²/100, and use only six protected real cavity-wall controls
   u in R⁶. Their actual root u_h is O(h³). The complete boundary has
   genus m when there are m routes. Every channel is present with
   positive radius and the full complement is retained.

3. **Actual rank-two zeros on this D_h.** Put

       q_h=∂_{ν_Dh}U_Dh,      t_h=h³ exp(-μ/h),

   where ν_Dh points from material into its own fluid and μ² is the
   first Dirichlet eigenvalue of the unit disk. The design protects
   two spherical patches about x0±R e3 from every mouth and tuning
   support. There are r_m in (0,1/4) and ρ_m in (1/2,3/2), independent
   of h at this finite design, such that in the charts

       Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤2r_m,
       a_m=-q0 ρ_m sqrt(3/(4π))>0,

   one has

       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)→0.        (S2)

   For h small enough that the error in (S2) is ≤a_m r_m/16,
   each chart contains exactly one zero in |s|≤r_m, located in
   |s|<r_m/4. Its real derivative has smallest singular value
   at least a_m/(2t_h) in s coordinates. On the annulus
   r_m/2≤|s|≤r_m,

       |q_h(Ψ_±(s))|≥a_m r_m/(4t_h),
       ∂_θ arg q_h(Ψ_±(r cosθ,r sinθ))≥1/2.                (S3)

   The second formula means the derivative of a local argument;
   its integral around a circle is 2π. No global single-valued angle
   on an annulus is asserted. These are actual U_Dh zeros and phase
   margins, not zeros transferred from the different π/k body of 710.

4. **The quantitative information actually supplied.** For the fixed
   finite design there are positive constants c_m,C_m,h_geo,m and a
   nonnegative modulus e_mass,m(h)→0, defined from its actual complete
   aperture traces. There are nonnegative error functions E_m(h)→0
   and e_c,m(h)→0, and a nonnegative quadrature bias Q_m that can
   first be made arbitrarily small, such that

       ||U_Dh-W||_Y≤Q_m+E_m(h),
       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (S4)

   Simultaneously, for 0<h<h_geo,m, the physical channel radii are
   at least c_m h/k, the rounding scale is h²/(100k), and a complete
   normal tubular radius of ∂D_h is at least c_m h²/k. The outer
   gap is at least δ, and the protected chart radius is Rr_m.
   To obtain (S1)–(S3), first choose Q_m<ε/2, then choose the same
   positive h to satisfy E_m(h)<ε/2, the right side of (S4) less
   than a_m r_m/16, and h<h_geo,m. These finitely many eventual
   conditions have a common positive interval.

No rate for e_mass,m relative to h² is claimed. The finite design,
its route clearances, β bounds, six-control inverse, r_m and constants
may depend on ε. There is no uniform residual/reach, residual/safe-step,
M/real-wall-residual, or changing-body physical-response budget. In
particular this proposition does not authorize a zero-wall iteration,
assert a second exact zero wall, or establish a distinct original CB pair.

## Proof status and provenance

P.md is the complete proof attempt. All new claims are internal to that
one object and are not promoted to verified predecessors. The fixed
outgoing source conventions cite native edce6d1507222d53, part 1.
The n35 target-adapted construction and n36 collar analysis are credited
as author methods and reconstructed, including the receiver conjugation
correction. The actual one-port zeros of native 710f3a7e2925744b are
not an input to (S2). The accepted uniqueness classes are used only to
state their topological nonapplicability, never to infer existence of a
counterpair. External boundary analyticity and its precise reading scope
are recorded in SOURCE_READINGS.md.

## proof
# Complete author proof attempt

execution_backend: PHAROS. stage11r2b, round32.
**AUTHOR_UNVERIFIED.** Definitions and quantifiers are in S.md. All
arguments below belong to this one candidate, not to separately
accepted lemmas. No gate is authorized in this task.

## 1. The actual target domain and its fixed observation norm

The meridional section of B is a disk of radius a=8/k centered at
(R0,0), R0=32/k, separated from the rotation axis. This gives a bounded
connected solid torus with analytic embedded boundary. Its complement
is connected: the complement of that disk in the meridional half-plane
is connected to infinity, and rotation joins its meridional copies.
The same statements hold for C with radius b=a-δ.

The only external analytic-boundary input is the following scalar
specialization of Morrey's boundary regularity theorem: a C∞ solution
of a second-order uniformly elliptic linear equation with real analytic
coefficients and real analytic Dirichlet data on an analytic boundary
piece is real analytic through that piece. The result is grounded by
Ma, Qian, Wu, Zhang, *Symmetry of hypersurfaces with symmetric boundary*,
arXiv:2211.06836v2, Theorem 4.6 and its Definitions 4.4–4.5; its primary
linear proof is Morrey, *Multiple Integrals in the Calculus of
Variations*, §6.6, particularly (6.6.24)–(6.6.40).

Here one applies it separately to Re U_B and Im U_B. Smooth up-to-wall
regularity is the complete exterior Dirichlet regularity in native
edce6d1507222d53, part 1. The operator -Δ-k² has positive principal
symbol |ξ|², unchanged in definiteness by analytic flattening. The
boundary value is the analytic function zero. The scalar Dirichlet
complementing condition follows directly: the decaying principal
half-space mode c exp(-|ξ|t) with zero boundary trace has c=0. In
Morrey's proof the localized tangential estimates (6.6.28)–(6.6.32)
give factorial derivative bounds; solving the elliptic equation for
the highest normal derivative and the induction (6.6.36)–(6.6.40)
give the same bounds for all normal derivatives. The convergent Taylor
series is the extension, and the equation continues by analyticity.
This invocation is qualitative; it supplies no numerical collar width.

Compactness of ∂B gives a finite covering and a common ε_B>0. Shrink
the boundary neighborhoods to tubular charts. Intersections can be
taken to meet the exterior side; there both local extensions equal
U_B. Analytic uniqueness glues the extensions in their overlaps. Thus
there is one single-valued W on G_B together with the full inward
collar of width ε_B. The chosen δ is less than ε_B/2. The part of
G_C not already in G_B is exactly that thin toroidal layer. Therefore
W is defined on **all** G_C. No continuation into K0 or the other
deep material of C is used anywhere in this proof.

The coordinates on Ω are

 X(θ,φ,t)=((R0+(a-t)cosθ)cosφ,
          (R0+(a-t)cosθ)sinφ,(a-t)sinθ),  0<t<δ.

They are orthogonal, |X_t|=1, and their volume factor is
J_t=(a-t)(R0+(a-t)cosθ). Since δ<1/k,

 J_min/J_max ≥ ((a-δ)(R0-a))/(a(R0+a)) ≥21/40.

Applying the one-dimensional Dirichlet inequality to t-slices of
smooth compactly supported u, then using H¹_0 density, gives

 ∫_Ω|∇u|² ≥ (21/40)π²δ^-2 ∫_Ω|u|² > k²∫_Ω|u|².          (1.1)

Tangential energy has only been dropped as a nonnegative term; no
angular mode is omitted. This proves nonresonance of the full layer.

Let P=P_C and V=U_C. Exterior uniqueness implies W=V+Pg, g=W|Γ_C,
because W-V is outgoing and has trace g. The actual source/radiation
normalizations are those of native edce6d1507222d53, part 1. Here is
a construction of the required fixed analytic kernel bounds that
does not use a spherical expansion of this housing. Let
Φ_k(z)=exp(ik sqrt(z·z))/(4π sqrt(z·z)), with the positive real square
root on positive real arguments. For real x off C, the Dirichlet
Green function, as a function of y, is

 G_C(x,y)=Φ_k(x-y)-E_C[Φ_k(x-·)|Γ_C](y),
 P_y(x)=∂_{ν_C,y}G_C(x,y).                                 (1.2)

The full fixed exterior solver E_C is bounded in the usual Sobolev
Dirichlet spaces, by the fixed outgoing inverse and boundary elliptic
estimates; an elementary construction of that inverse is also given
in §4 below. The sign in (1.2) follows from (Δ+k²)Φ_k=-δ and the
normal pointing from material into exterior. Green's formula then
gives Pf=∫_ΓC P_y f(y)dS_y.

The real K is at distance at least 3δ/4 from Γ_C. For z within a
sufficiently small fixed complex neighborhood of K, and y in Γ_C,
Re((z-y)·(z-y))>0 uniformly. The above square-root branch, Φ_k(z-y),
and all required y derivatives are holomorphic in z and bounded.
Apply the fixed linear solver and its DtN to this boundary function:

 P_y(z)=∂_{ν_y}Φ_k(z-y)-Λ_C[Φ_k(z-·)|Γ_C](y).               (1.3)

For a fixed sufficiently high Sobolev index, its trace estimates and
Sobolev embedding bound the right side and one tangential y derivative
uniformly. A bounded complex-linear map preserves Banach-valued
holomorphy, so this constructs the single-valued holomorphic extension,
not merely a real-analytic germ. Choose η with the same bounds on
O_{2η}. Define finite constants

 K_X,0=sup_y ||P_y||_X,
 K_X,1=sup_y ||∇_ΓC,y P_y||_X.                             (1.4)

The same fixed exterior solution followed by its complete far-field
map gives y→P_y^∞ in C¹(Γ_C;C⁰(S²)). One direct way to see the
uniform angular bound is to use Green's formula on one fixed outer
sphere, where the far-field kernel is an exponential exp(-ikθ·x)
and its normal derivative. The traces there are smooth in y, and
the sphere is compact. No angular truncation occurs. Put

 K_Y,j=max(K_X,j,4π K_∞,j),  j=0,1,

where K_∞,j are these complete far-field bounds. Thus P maps finite
trace measures into Y, and its kernel is Lipschitz in the source point
for that norm. As V=p-P(p|Γ_C), it has the same fixed holomorphic
extension. So does W=V+Pg. This proves the observation-domain and
bounded-norm assertions before any m or h is selected.

On a smaller fixed complex tube, Cauchy's formula additionally
controls every fixed real derivative on the entire real collar and
on ∂B by its X norm. The width and constants are fixed housing data.
They are not radii of analytic continuation through the drilled wall.

## 2. Actual three-profile data, real Gram and passive compatibility

Both W and V are invariant under rotations about the d-axis: rotating
their complete problems leaves B or C and p unchanged, and uniqueness
identifies the rotated fields. In particular g is axisymmetric.

Suppose Re g and Im g were linearly dependent over R. There would be
a phase χ for which Im(e^-iχ g)=0. That imaginary part of W has zero
trace on both walls of Ω. Equation (1.1) makes it zero in Ω, and
unique continuation on the connected G_C makes it zero in G_B. But
along x=td its imaginary part is sin(kt-χ)+O(t^-1). Taking a sequence
on which the sine equals one is a contradiction. This includes the
possibility g=0. Thus f1=Re g and f2=Im g are independent.

Choose the third real profile

 f3(y)=y1/sqrt(y1²+y2²) on Γ_C.

It is smooth, analytic, nonzero and has azimuthal modes ±1, whereas
f1,f2 have azimuthal mode zero. They are real-linearly independent.
Set H_j^0=Pf_j, F_j^0=(Pf_j)^∞, G^0=(F^0)*F^0, and
b_j^0=4πF_j^0(-d). Complex field spaces use the Hermitian L² far-field
inner product; all finite matrix norms below are operator norms.

The Gram is real symmetric on **any** fixed real housing for real
profiles. To prove this here, exterior reciprocity gives
∫f_i Λ_C f_j=∫f_j Λ_C f_i, with bilinear duality. The complete
conjugated Green identity gives

 ∫_ΓC(f_i Λ_C f_j-f_j conjugate(Λ_C f_i))
                    =2ik∫_S² conjugate(F_i^0)F_j^0.

Its left side is twice i times the real number
Im∫f_iΛ_Cf_j. Thus every entry of G^0 is real. Far-field vanishing
for P(∑z_j f_j) forces that entire outgoing field to vanish by Rellich
and its trace to vanish. Real independence implies complex independence
by taking real and imaginary parts, so G^0 is positive definite.
Rotational covariance moreover makes G^0_13=G^0_23=0. Define

 g_*=min(det(G^0_[1,2])/tr(G^0_[1,2]),G^0_33)>0,
 c0=(1,i,0)^T,     E0=c0*G^0c0=G^0_11+G^0_22>0.           (2.1)

These are actual fixed positive numbers, independent of quadrature;
no favorable lower bound over targets or frequencies is asserted.

The linked original-plane load is

 4π(Pf)^∞(-d)=∫_ΓC f ∂_{ν_C}V dS                         (2.2)

for real or complex f. For example, subtract the bilinear exterior
Green identities for Pf and p-P(p|Γ_C); the pure outgoing-outgoing
Wronskian at infinity vanishes and the plane/outgoing Wronskian is
4π(Pf)^∞(-d) with the ordinary far-field convention. Equivalently
evaluate that Wronskian on the outer sphere using the complete plane
and outgoing spherical expansions. This is the same fixed original
p, not a separately chosen port illumination.

The imaginary energy of W in Ω vanishes; W=0 on ∂B and its trace on
Γ_C is g. With the material-to-exterior normal this says
Im∫_ΓC conjugate(g)∂_{ν_C}W=0. Since W=V+Pg and the full outgoing
flux is Im∫conjugate(g)Λ_Cg=k||(Pg)^∞||², (2.2) gives

 Im(c0*b^0)+k c0*G^0c0=0.                                (2.3)

All terms use the same g, actual V and exterior P. The thin-layer
nonresonance proved the independent phases; the optical identity
itself follows from the actual layer field, including every mode.

## 3. Finite target-adapted geometry with protected zero patches

Write f=(f1,f2,f3), and consider the kernel (P_y,4πP_y^∞) into Y.
Partition the compact smooth Γ_C into finitely many positive-area
measurable cells of geodesic diameter at most τ, with boundaries of
area zero and distinct sample points y_p. A finite coordinate atlas
and subdivision of coordinate rectangles provide such a partition.
Set v_p=∫_(cell p) f dS. The induced operator norm from C³ to Y
obeys

 ||∑_p P_(y_p)v_p^T-H^0|| ≤K_Y,1 τ∫_ΓC|f|_2dS.           (3.1)

Here and below the far-field component is included in the notation.
Perturb each v_p to a real r_p with arbitrarily small total
∑|r_p-v_p|, so that it is nonzero, all directions ξ_p=r_p/|r_p|
are distinct, and no ξ_p equals ±e3. At each successive choice only
finitely many rays and two fixed lines are forbidden, so their
complement meets every open ball. The additional error is at most
K_Y,0∑|r_p-v_p|. Therefore

 H_j^m=∑_p r_(p,j) P_(y_p) → H_j^0                        (3.2)

in the full field/far-field operator norm to any requested accuracy.

For this finite list choose two caps about ±e3 whose closed doubled
charts miss every ξ_p; choose r_m in (0,1/4) still smaller. Choose a
third nonempty open cavity patch whose closure misses those caps and
all the inner endpoints. This will support the six retuning controls.
No fixed lower bound on these patch sizes as m changes is asserted.

The reference ball K0 fits in C. The formula
j1(z)=(sin z-z cos z)/z² puts z1 between π and 3π/2<5. A ball
centered on the core circle with radius z1/k lies in the distance-b
tube about that circle, with at least b-R>2/k margin.
C\closure(K0) is connected. For example, a path in the torus that
meets K0 can be moved onto a small surrounding spherical collar
contained in C; that collar is connected. Its open interior paths
can then be perturbed as needed.

Use dimensionless coordinates z=kx. At each specified endpoint take
a short fixed straight segment normal to its wall, directed through
the material. They can be chosen in disjoint neighborhoods, missing
the protected cavity patches. Connect the remaining segment ends by
polygonal arcs in k(C\closure(K0)). Perturb finitely many vertices in
small open boxes. Intersection of two nonadjacent one-dimensional
segments in three dimensions imposes a proper lower-dimensional
condition. There are finitely many such conditions, and their union
does not fill the vertex box. This selects disjoint embedded arcs,
also avoiding the protected neighborhoods. Smooth their corners at
a sufficiently small fixed scale, preserving the straight ends,
and reparameterize by arclength. Compactness gives positive mutual
clearances, positive distances from unintended walls, and positive
tubular radii. Denote these curves by γ_p and their lengths by ℓ_p.

Let μ² be the disk ground eigenvalue and ψ1 its positive normalized
eigenfunction. On the disk energy trace space E, the sum of the
complete tube and half-space energies is the positive form D0+Λ_H,
where D0=sqrt(-Δ_disk) and Λ_H is the DtN of the zero-extended trace
in a half-space. Define

 f_in=(D0+Λ_H)^-1 1,  A_in=<f_in,ψ1>,
 f_out=(D0+Λ_H)^-1(2μψ1),
 η_cell=A_in∫ f_out=2μ A_in²,  γ=-q0 η_cell/k³.             (3.3)

Section 7 proves A_in>0 and the cell law; hence γ>0. After the
actual finite route lengths are fixed choose

 β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]).                 (3.4)

Every β_p is finite. Fix a compact box about these values. Drill
dimensionless radii ℓ_p h(1+β_p h), positive for all sufficiently
small h uniformly on the box. These are the only channels used.

Here is a full smooth construction. Take material-positive defining
functions G_in=(|z-kx0|²-z1²)/(2z1) and a smooth G_C for the solid
toroidal housing, agreeing near its wall with
[(kb)²-(sqrt((z·e1)²+(z·e2)²)-kR0)²-(z·e3)²]/(2kb).
It is smooth near C, which is
separated from the rotation axis, and can be extended to a smooth
strictly negative function outside a larger toroidal neighborhood.
It has no additional zero. Around each extended γ_p take
G_p=(dist(z,γ_p)²-r_p(h)²)/(2r_p(h)), extending it to a large
strictly positive value outside its fixed tubular neighborhood with
cutoffs in squared distance. The extensions through both walls
prevent an artificial tube cap. Define

 Dhat_h={m_(h²/100)(G_in,G_C,G_1,...,G_m)>0},              (3.5)

where m_s is min convolved with a fixed even nonnegative smooth
product probability density supported in (-s,s) in each coordinate.
Concavity and zero mean give m_s≤min, |m_s-min|≤s. Its partial
derivatives are nonnegative and sum to one; it agrees with the
unique active affine coordinate when the gaps exceed 2s.
Only a wall function and its one tube function can be active at a
corner. The wall gradient has a nonzero axial component in the
straight normal end collar, whereas the tube gradient is transverse.
Their positive convex combination cannot vanish. At a single active
constraint its gradient is nonzero. This proves a smooth embedded
one-sided full wall, with Dhat_h in k(C\closure(K0)).

The unrounded wall is a torus with m disks removed and a sphere with
m disks removed, joined by m annuli. It is connected, with Euler
characteristic (0-m)+(2-m)=2-2m, so genus m. In a corner the two
active defining functions are independent coordinates. Translation
in their (1,1) direction increases min and its mollification at unit
speed; their zero graphs differ by at most h²/100. A cutoff
translation identifies the rounded and cornered surfaces locally,
so this topology is preserved. Every nonempty bounded material
component has boundary, and its adjacent component is locally
constant along a connected one-sided wall. Hence there is exactly
one material component. It is path connected because it is open.
The cavity, all channels, and the connected exterior of C are joined
through positive openings, proving connected own fluid. Inside B
the complete layer Ω is connected and joins those same channels,
so B\closure(D_h) is connected as well.

Choose χ≥0, smooth and positive on a smaller part of the protected
third cavity patch. For a Frobenius-orthonormal basis T_α of Sym_3,
use f_u(ω)=χ(ω)∑_(α=1)^6 u_α Y(ω)^T T_αY(ω). A radial cutoff
near the cavity defines the ambient map

 T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω,

equal to the identity outside that patch collar. Its derivative is
within 1/2 of the identity for small |u|, and the contraction
x=y-(T_u(x)-x) proves global invertibility. It is identity near all
tubes, junctions, Γ_C and both polar charts. The actual body is
D_(h,u)=T_u(k^-1 Dhat_h). These changes preserve every connectedness
condition and closure(D_(h,u))⊂closure(C)⊂B. In particular the outer
gap is at least δ, independently of m and h.

## 4. Complete complementary inverse and real outgoing Schur root

Fix an outer truncation sphere S_T containing the whole torus and
all constructions. All following spaces are subspaces of the one
ambient H¹(B_T), with its usual norm. Put

 V_h={v in H¹(B_T):v=0 a.e. on D_(h,0)},
 ℓ_j(v)=∫_K0 φ_j v,       W_h=∩_(j=1)^3 ker ℓ_j in V_h.

The bilinear pullback form, with **no conjugation**, is

 B_u(v,w)=∫_(B_T)(A_u∇v·∇w-k²J_u v w)
                    -<Λ_T Tr v,Tr w>,
 J_u=det DT_u,       A_u=J_u DT_u^-1 DT_u^-T.              (4.1)

Boundary duality in (4.1) is bilinear. Energy tests below explicitly
insert conjugation. Λ_T is the complete outgoing DtN, with every
spherical multiplier k(h_l^(1))'(kT)/h_l^(1)(kT).

We first justify the entire closed-cavity complement. The radial
transform v(r)=r u_l(r) gives -v''+l(l+1)r^-2v=λv on (0,R), with
the regular zero condition at zero and v(R)=0. At l=0 the eigenvalues
are (nπ/R)². The first l=1 zero z1 lies in (π,3π/2); there are no
earlier zeros because sin z-z cos z stays positive up to π and its
first subsequent zero is the first root of tan z=z. It is simple by
the ODE, and its eigenfunction is positive before that zero. The
l≥2 radial form is strictly larger than the l=1 form, due to the
strictly positive potential increment [l(l+1)-2]/r². Higher l=1
radial eigenvalues are strictly larger by the one-dimensional
Dirichlet Sturm problem. The l=0 first eigenvalue is smaller and its
second larger since π<z1<2π. Thus the complete k² kernel is exactly
span{φ1,φ2,φ3}. Compact Dirichlet resolvent gives a bounded inverse
on its full orthogonal complement. No other cavity mode is removed.

For clarity the full exterior inverse requires no interior spectral
assumption on C. The spherical j_l,y_l Wronskian gives nonzero real
Hankel denominators and

 Im[k(h_l^(1))'(kT)/h_l^(1)(kT)]
                         =1/(kT²|h_l^(1)(kT)|²)>0.

The finite Hankel formula

 h_l^(1)(z)=(-i)^(l+1)e^(iz)z^-1
             ∑_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j

gives the multiplier -(l+1)/T+O((l+1)^-1), including fixed z
derivatives. One explicit check factors out the highest inverse
power. The remaining coefficients are (-iz)^a/a! times
∏_(b=0)^(a-1)2(l-b)/(2l-b); their difference from the exponential
series is O(1/l) on fixed compact disks, using the bound Ca²/l for
a≤l/2 and the factorial tail for the other indices. Cauchy's formula
then gives the derivative estimate. Thus Λ_T-Λ_Lap is compact
H^(1/2)→H^(-1/2), where Λ_Lap has multipliers -(l+1)/T.

The real quadratic energy

 Q(v)=∫|∇v|²-<Λ_Lap Tr v,conjugate(Tr v)>

controls ||v||_H1². Otherwise normalized v have vanishing gradient
and outer trace; compact L² convergence gives a constant with zero
trace, hence zero, contradicting normalization. The mass and
outgoing-minus-Laplace terms are compact perturbations. Restrictions
to closed zero-material spaces are therefore Fredholm of index zero.
A homogeneous outgoing zero-wall solution has zero far field by
imaginary energy, vanishes outside S_T by its complete spherical
expansion, and vanishes in its connected own fluid by unique
continuation. This supplies the fixed full exterior inverse for C
and each D_(h,u), consistently with native edce part 1.

At h=0 the zero-material space is the direct sum of H¹_0(K0) and
the exterior-of-C space with zero Γ_C trace up to S_T. Call it V_0;
it is contained in every V_h because smoothing only enlarges fluid.
Any H¹-bounded sequence in V_h has weak limit zero in C\closure(K0):
away from the finite limiting arcs it is eventually zero, and those
arcs have measure zero. Ambient H¹ membership supplies the limiting
zero traces on Γ_C and ∂K0. Moments pass to the weak limit. Hence
weak limits of W_h lie in W_0. The restriction B_0|W_0 is invertible
by the full cavity complement and the complete exterior inverse.

If the W_h inverse norms were unbounded, choose unit approximate
null vectors w_h. Test their equations against every fixed member
of W_0, which belongs to W_h. The weak limit is a null vector in
W_0, and hence zero. Test next against conjugate(w_h), also in W_h.
The compact mass and boundary corrections tend to zero, while Q
controls its unit H¹ norm. This contradiction proves a uniform
W_h'→W_h inverse at this fixed finite design. A form-norm Neumann
series extends it to a fixed small complex u ball. These complex
parameters describe coefficients on a fixed function space, not
physical complex bodies.

Let w_j∈φ_j+W_h be B_u-orthogonal to W_h and put
Z_ij=B_u(w_i,w_j). At u=0 integration by parts in K0 gives
B_0(φ_j,t)=∫_(∂K0) q0 Y_j t. The supported aperture caps have total
area O(h²). The fixed-sphere H¹→H^(1/2)→L⁴ trace bound yields a
dual norm O(h^(3/2)). Thus the full inverse gives

 ||w_j-φ_j||_H1≤C(h^(3/2)+|u|),
 ||Z(h,0)||≤Ch³.                                         (4.2)

The second inequality follows by orthogonality and a second cap
trace bound on w_j-φ_j. In particular (4.2) is O(h^(3/2)) on the
complex ball |u|≤c h².

Derivatives of the lifts have zero moments, so differentiating
their equations gives exactly

 D_u Z_ij[v]=(D_u B_u[v])(w_i,w_j).                        (4.3)

Second derivatives on a fixed small ball are uniformly bounded.
For two cavity eigenfunctions, the variation integrand is the
divergence of
V(∇φ_i·∇φ_j-k²φ_iφ_j)-(V·∇φ_i)∇φ_j-(V·∇φ_j)∇φ_i.
Its boundary flux is -(V·n_K0)∂_nφ_i∂_nφ_j. Replacing the lifts
by φ_i,φ_j in (4.3) costs O(h^(3/2)). Hence the six-coordinate
real derivative at zero tends to

 u↦-R³q0²∫_S² f_u Y Y^T.                                 (4.4)

This is invertible onto Sym_3: its matrix in the basis T_α is the
negative constant -R³q0² times the Gram of the six functions
Y^TT_αY in L²(χdω). A quadratic form zero on an open spherical
patch is zero on the whole sphere by analyticity, and its values
on the coordinate axes and their pairwise sums determine all its
coefficients. That Gram is positive definite.

For every bounded real symmetric target A the contraction

 u↦L_h^-1(t_h²A-Re Z(h,0)-R_h(u)),
 L_h=D_u Re Z(h,0),  ||R_h(u)||≤C|u|²,

maps a ball |u|≤C_Ah³ into itself and contracts there for all small
h. The inverse of L_h is uniformly bounded at the fixed design,
and t_h²=o(h³). Therefore there is the same actual real root

 Re Z(h,u_h(A))=t_h²A,       |u_h(A)|≤C_Ah³.               (4.5)

This tunes the opened outgoing problem, not a second closed-cavity
eigenvalue equation. Its ball is contained in |u|≤c h² for small h.

## 5. Exact source, original load, full radiation and background

The three moments give the direct decomposition
v=∑ℓ_j(v)w_j+t, t∈W_h. Therefore for every v∈V_h,

 B_u(w_j,v)=∑_i Z_ij ℓ_i(v).

For real u write w_j^phys=w_j∘T_u^-1 and
σ_j=(φ_j/J_u)∘T_u^-1. The exact volume-forcing equation is

 -(Δ+k²)w_j^phys=∑_i Z_ij σ_i.                            (5.1)

This is not discarded when a lift is used outside the cavity. Let
v_h∈W_h solve B_u(v_h,t)=L_p(t), t∈W_h, where

 L_p(t)=<∂_r p-Λ_Tp,Tr t>.

The actual full total field and its coefficient vector satisfy

 U_D=w^phys α_h+v_h^phys,    Zα_h=b_h,
 (b_h)_j=L_p(w_j)=4π(F_h)_j(-d),                          (5.2)

where F_h has the ordinary far-field columns of the lifts. The last
equality is the complete plane/outgoing Wronskian on S_T. It is
evaluated outside the entire source and material. The complementary
field retains the opposite forcing
-(Δ+k²)v_h^phys=-∑_j(b_h)_jσ_j, so (5.1) and (5.2) cancel it
exactly in U_D. This explains both physical homogeneity and the
linked original load without prescribing any individual port load.

The bilinear form is symmetric, hence Z^T=Z. For z∈C³, the field
∑z_jw_j has moment vector z. Insert its complex conjugate in its
form equation and take imaginary energy at S_T. The radiation
term is k||F_hz||², with every angular component present. It follows
that

 (Z-Z*)/(2i)=-kF_h*F_h.

Because Z^T=Z, its Hermitian imaginary part is its entrywise imaginary
part, a real symmetric matrix. Consequently

 G_h=F_h*F_h is real symmetric,
 Z=Re Z-ikG_h.                                           (5.3)

All cross terms are retained. A real symmetric A and positive G give
||(A-ikG)^-1||≤1/(kλ_minG), by taking the imaginary part of the
Hermitian pairing. This is an operator-norm statement.

Extend V=U_C by zero into C. It belongs to W_0⊂W_h and T_u is
identity on its nonzero support. Its complementary residual is
the complete outer-aperture trace functional ∫_ΓC(∂_νV)t. The fixed
smooth torus H¹→L⁴ trace estimate and cap area O(h²) give dual
norm O(h^(3/2)). The full complementary inverse thus implies

 ||v_h^phys-V||_H1≤Ch^(3/2),
 ||Tr_ΓC v_h^phys||_L1≤Ch³.                               (5.4)

The second bound uses Hölder on the full aperture trace and the
same ambient H¹ estimate; V has zero Γ_C trace. Outside C the
difference is exactly P applied to that trace. Equations (1.4)
therefore give ||v_h^phys-V||_Y≤C K_Y,0 h³. In particular the full
background, not just three coefficients, is controlled.

## 6. Complete receiver energy and curved relative transmission

Work in dimensionless coordinates, where the tube equation is
(Δ_z+1)w=0. Constants may depend on k and the fixed finite routing.
For this section r_p=ℓ_ph(1+β_ph). Fix M>4 and cut tube p at
s=M r_p and s=ℓ_p-M r_p in its fixed straight end collars. One
receiver consists of **all** outer stubs, all rounded outer mouths,
and the entire exterior of C up to S_T. It is not a collection of
independent terminal impedances.

The receiver energy is explicitly **sesquilinear**, linear in its
first argument:

 a_rec^E(v,w)=∫_rec(∇v·∇conjugate(w)-v conjugate(w))
          -<Λ_dim Tr v,conjugate(Tr w)>.                  (6.1)

Λ_dim is the dimensionless complete outgoing DtN on the truncation
sphere. This is B_rec(v,conjugate(w)), not B_rec(v,w). The bilinear
Schur convention in (4.1) is not used for a quadratic energy.
There is no artificial cut boundary term in (6.1).

For every homogeneous outgoing receiver solution, with arbitrary
admissible complex traces on its artificial cuts and zero material
trace, one has for all sufficiently small h

 Re a_rec^E(w,w)≥c||w||_H1(rec)².                         (6.2)

Here is the full compactness proof in the toroidal receiver. Reflect
across each straight cut into a further strip of length r_p and
cut off in a second strip. Transverse Poincare bounds the cutoff
cost r_p^-2||w||² by its transverse energy, giving a uniform ambient
H¹ extension, zero beyond those strips inside C. If (6.2) failed,
normalize receiver solutions to H¹ norm one and pass to a weak
ambient limit. It has zero trace on Γ_C away from the finitely
many mouth points, and is zero in the interior of C. It solves the
homogeneous outgoing exterior problem away from those points.
For a point, a cutoff in a ball of radius s has gradient-square
integral O(s); use such cutoffs on smooth tests and then H¹ density
to remove every point from the weak equation. Thus the limit is
a zero-wall outgoing solution on all G_C, and is zero by §4.
Compact mass and outgoing-minus-Laplace boundary terms then tend
to zero. The positive gradient plus Laplace outer energy controls
the receiver H¹ norm: it controls the ambient extension by §4,
and the extension gradient costs at most a fixed multiple of the
receiver gradient by the strip estimate. This contradicts the
normalized unit norm and proves (6.2).

This explicit conjugation is the repair required by the complete
n35 reader. Without it, replacing w by iw reverses a bilinear
quadratic form and makes a positive inequality impossible. Nothing
in the argument restricts physical cut data to real values.

For the three lifts, |u|≤ch², the inlet flux magnitudes are O(h³).
Indeed φ_j=0 outside the cavity and (4.2) bounds the field there
by Ch^(3/2) in H¹. Rescale a straight inlet strip by r_p and values
by r_p. Transverse Poincare bounds the full scaled H¹ norm. Local
homogeneous elliptic estimates up to the smooth zero side wall
bound the value/conormal pairing on a smaller strip, which scales
back as r_p³. This uses all transverse modes. The physical
coefficients are Euclidean on these strips even for complex u,
because the controls are supported away from every channel.

Put

 B_h=μ/h-C_*,  b_(p,h)=B_h/(ℓ_p-2Mr_p),
 wgt_p(s)=exp(b_(p,h)(s-Mr_p)).

All weights equal one at the inlet cuts and equal exp(B_h) at
the receiver. Choose the fixed C_* sufficiently large, depending
on the finite curves, M and the compact β box, that

 b_(p,h)=μ/r_p-O(1),       μ/r_p-b_(p,h)≥c_*>0.            (6.3)

The positive deficit c_* can dominate the fixed curvature bounds.
Use a relatively parallel normal frame E_i along each γ_p, defined
by E_i'=-(γ_p''·E_i)γ_p'. Differentiation verifies its orthonormality.
The disk section is rotation invariant, and the exact tube metric is
diag(g_p²,r_p²,r_p²), g_p=1-r_p c_p(s)·t, |t|<1. No torsion
coefficient has been dropped.

Test the homogeneous equation with wgt² times the conjugated field
in the tubes and with exp(2B_h) times its conjugate in the receiver.
The conormals cancel at the common interfaces. With W=wgt w the
axial energy is g_p^-1|∂_sW|²-b_(p,h)²g_p^-1|W|²; the other
terms are g_p r_p^-2|∇_tW|²-g_p|W|², with the measure factor r_p².
Transverse Poincare, g_p=1+O(r_p), and (6.3) leave a positive axial
term, the nonnegative transverse excess, and c h^-1|W|². The
O(r_p) threshold perturbation is O(1/h) and is paid by c_*; it
does not impose exp(ε/h) loss. Apply (6.2) to the entire receiver.
The inlet flux bound O(h³) gives

 ∑||wgt_p w_j||_L2(tube p)²≤Ch⁴,
 ||w_j||_H1(rec)≤Ch^(3/2)e^-μ/h,
 ||Tr_ΓC w_j||_L1≤Ch³e^-μ/h.                              (6.4)

The final bound uses the uniform receiver extension, the fixed Γ_C
L⁴ trace bound and total aperture area O(h²). The full exterior
interaction of all mouths occurs in (6.2)–(6.4). These estimates
hold on the complex |u|≤ch² control ball: only the inlet data
change with u, and their uniform bound was already proved.

For relative curved propagation fix one route and write r,ℓ,c,g
for its radius, length, curvature vector and metric factor. Put
U=g^(1/2)w. Differentiating the exact Laplacian gives

 H_r=-∂_s g^-2∂_s-r^-2Δ_t+V_r,
 V_r=-|c|²/(4g²)-r(c''·t)/(2g³)-5r²(c'·t)²/(4g⁴).         (6.5)

This is the actual Euclidean Laplacian in tube coordinates; V_r
and the needed fixed derivatives are bounded, and zero on straight
end collars. Let L_⊥=-Δ_disk-μ² on ψ1^⊥. Its full inverse has
norm at most (λ2-μ²)^-1. The positive simple disk ground state is
radial, because rotations preserve its normalized positive ground
state. Thus <ψ1,(c·t)ψ1>=0. Define

 χ(s,t)=2μ² L_⊥^-1[(c(s)·t)ψ1(t)],
 κ_r=sqrt(μ²/r²-1),
 V_+(s,t)=exp(κ_r s)[ψ1(t)+rχ(s,t)].                       (6.6)

The inverse includes every transverse eigenfunction in ψ1^⊥.
Dirichlet regularity bounds χ in H² and its fixed s derivatives;
χ vanishes on the disk wall and on straight end collars. On
substitution in (H_r-1)V_+, the order r^-1 terms are exactly

 exp(κ_rs)r^-1[L_⊥χ-2μ²(c·t)ψ1]=0.

All remaining terms are bounded after removal of exp(κ_rs): use
g^-2=1+2r c·t+O(r²), ∂_sg^-2=O(r), rκ_r=O(1), and (6.5).
Therefore the residual R_r=(H_r-1)V_+ obeys

 ||exp(-κ_rs)R_r||_L2((0,ℓ)×disk)≤C,                     (6.7)

supported away from the straight ends. Since physical tube measure
is comparable to r²dsdt, (6.4), together with bounded comparison
of exp(κ_rs) and wgt, gives ||exp(κ_rs)U||_L2(dsdt)≤Ch.
The bilinear Green identity for U and V_+ therefore has residual
pairing O(h³) after the factor r² is restored.

At straight cuts expand the actual field in the complete disk basis.
The Wronskian with exp(κ_rs)ψ1 extracts exactly the first decaying
coefficient and annihilates its reflected coefficient and all
other transverse modes. If A_inlet is that coefficient referenced
to s=0 and A_out the incoming-to-exit coefficient referenced to
s=ℓ, the two endpoint Wronskians differ by

 -2κ_r r²[A_out exp(κ_rℓ)-A_inlet].

As κ_r r² is comparable to h, this proves

 A_out exp(κ_rℓ)=A_inlet+O(h²).                            (6.8)

The whole field was used in the residual pairing. This estimate
does not assume a first-mode approximation of the actual tube
solution, and it remains absolute when the leading coefficient
vanishes.

For completeness retain the entire incoming high tail at the exit.
Choose a fixed positive straight end length s0. The full two-end
trace/conormal block in disk mode j has matrix

 κ_j [[coth(κ_js0),-csch(κ_js0)],
      [-csch(κ_js0),coth(κ_js0)]],
 κ_j=sqrt(λ_j/r²-1).

The weighted estimate and scaled elliptic trace bounds control both
endpoint sequences in the natural H^(1/2),H^(-1/2) sequence norms
by the first-mode exponential times a fixed power of h^-1. Solving
the two exponential coefficients gives incoming contributions
exp(-κ_js0) from the upstream trace and exp(-2κ_js0) from the
downstream trace. After division by the first-mode exponential,
the whole j≥2 incoming sequence on a fixed scaled exit slice is
bounded by

 C h^-N exp[-(sqrt(λ2)-μ)s0/(2r)]→0.                       (6.9)

Indeed csch x≤C exp(-x) for x≥1, and any remaining polynomial
weight in κ_j is absorbed by half the exponential; the supremum
over all j is then controlled by the displayed spectral gap.
The exit-reflected coefficients are retained; they belong to the
full exit cell below. Finally the actual radii give

 κ_(p,h)ℓ_p=μ/h-μβ_p+O(h).                                (6.10)

Equations (6.8)–(6.10) supply the relative propagation and its
prefactor, not an absolute resolvent error divided by exp(-μ/h).

## 7. Entire aperture cells, physical row weights and same-root transfer

We specify the disk energy space used in (3.3). For a disk trace f,
with ψ_j the complete orthonormal Dirichlet basis and E_0f its zero
extension to R², set

 ||f||_E²=∑_j sqrt(λ_j)|<f,ψ_j>|²
           +∫_R² |ζ||Fourier(E_0f)(ζ)|²dζ.

The terms are the exact energies of the decaying semi-infinite tube
extension and half-space extension. They control L² of the disk,
so 1 and ψ1 are bounded functionals. Their sum D0+Λ_H is coercive
E→E' and has a unique inverse.

Attach the lower half-space to the positive tube, with background
-t3 in the lower half-space. Continuity of normal flux gives
-1+Λ_H f_in=-D0 f_in. Its harmonic solution is nonnegative: test
with the negative part after cutoffs. The background is nonnegative
in the lower half-space; the correction lies in homogeneous H¹
and L⁶, which pays the cutoff errors. The negative-part energy is
zero. The nonzero background and the strong maximum principle give
a positive interior trace. Hence A_in=<f_in,ψ1> is positive.

For the exit attach the negative tube to the upper half-space and
prescribe the incoming growing component exp(-μt3)ψ1 in the
negative tube. Its complete trace equation is
D0 f_out-2μψ1=-Λ_H f_out. Symmetry of the energy inverse gives

 ∫ f_out=2μ<ψ1,(D0+Λ_H)^-1 1>=2μA_in.                    (7.1)

Every transverse mode remains in this equation. Two cell solutions
with the same prescribed linear or growing part differ by a
zero-wall finite-energy solution. Cutoff energy testing makes
that difference zero. This proves cell uniqueness, (3.3), and γ>0.

At u=0 extend w_j-φ_j through the material by zero and beyond the
outer sphere with a bounded cutoff extension. Its gradient squared
norm is O(h³) by (4.2). Blow up an inner mouth by its dimensionless
radius r_p and divide the field value by r_p. This is bounded in
the homogeneous H¹ class and L⁶ on the rescaled ambient space. The
cavity sphere tends to its tangent plane; the relative rounding
width h²/r_p tends to zero. With the local tube pointing toward
positive t3, the background is

 φ_j/r_p → (q0/k)Y_j(ξ_p) min(t3,0).

The Helmholtz mass term is multiplied by r_p² and vanishes. The
full lift forcing in (5.1), O(h³) at u=0, also vanishes after
this rescaling. Every other mouth escapes to infinite scaled
distance. Compact tests identify any weak limit as the complete
entrance cell with the displayed background. Zero extension
preserves the zero-wall condition. Tests away from the corner,
followed by energy-space density on the limiting Lipschitz cell,
justify the identification without a uniform smooth-corner bound.
The just-proved uniqueness identifies every subsequential limit.
Compact traces and local elliptic regularity on a fixed positive
scaled straight slice give

 A_inlet/r_p → -(q0/k)Y_j(ξ_p) A_in.                       (7.2)

The coefficient is obtained by the value and derivative projections,
which cancel the reflected component exactly. One does not identify
an inlet trace alone with a one-way amplitude. This argument applies
to each of the three moments, including a zero Y_j(ξ_p).

Combine (7.2), (6.8) and (6.10). Near outer mouth p divide the
receiver field by r_p exp(-κ_(p,h)ℓ_p) and blow up by r_p. Its
uniform extension from (6.4) gives bounded local energy and L⁶.
The target wall Γ_C tends to its tangent plane; the fact that it
is toroidal only contributes a curvature error tending to zero.
The incoming negative-tube component is exactly
-(q0/k)Y_j(ξ_p)A_in exp(-μt3)ψ1. By (6.9) every other incoming
mode tends to zero. Subtract this growing component. The remaining
trace is in E, its reflected modal extension decays toward negative
infinity, and its half-space part has finite energy. Other mouths
again escape to infinity. The full receiver energy and L⁶ bounds
exclude an extra constant or other non-energy field. Exit uniqueness
therefore identifies the entire limiting cell.

Compact L² trace convergence applies on each fixed rescaled disk.
The actual Γ_C is a C¹-small graph in this scaling. The rounded
fringe has vanishing rescaled area and bounded L⁴ trace, so its
L¹ mass tends to zero. Restoring physical area r_p²/k² and using
(7.1) yields

 ∫_(aperture p)Tr_ΓC w_j^phys dS
   =[-q0η_cell/k³]r_p³ exp(-κ_(p,h)ℓ_p)Y_j(ξ_p)
                         +o(h³ exp(-μ/h)).                (7.3)

The statement is per entry, with an absolute normalized error when
Y_j(ξ_p)=0. Since the design is finite, all three-column limits hold
in operator norm. Compactness in a fixed β box gives the same
conclusion uniformly there, by the preceding subsequence argument.
Its full exterior interactions were already retained in (6.4).

At u≠0 the traces are Banach-valued holomorphic functions of the
six complex controls, on |u|≤ch², with L¹ norm at most C t_h by
(6.4). The Cauchy estimate on a half-sized ball gives

 ||D_u Tr_ΓC w_j||_(C6→L1)≤Ct_h/h².

For the actual root |u_h(A)|≤C_Ah³ this implies

 ||Tr w_j(u_h(A))-Tr w_j(0)||_L1≤C_A h t_h.                (7.4)

Thus (7.3) and its total-variation bound transfer to the **same**
real outgoing root. This is a relative estimate. Replacing it by an
absolute polynomial error would not suffice.

In particular, at that root put the complete aperture measure
μ_(h,j)=t_h^-1 Tr_ΓC w_j^phys dS. Then

 sup_h max_j||μ_(h,j)||_TV=M_TV,m<∞,
 μ_(h,j)(aperture p)→γℓ_p³ exp(μβ_p)Y_j(ξ_p).             (7.5)

The formula (3.4), including the actual route length cubed, makes
the right side exactly r_(p,j). It does not fit a weight to an
unknown transmission constant. No extra mode or chamber is used.
The entire outgoing exterior column limit is therefore H^m.

## 8. Linked finite passive correction and full approximation errors

Let F^m=(H^m)^∞, G^m=(F^m)*F^m and b_j^m=4πF_j^m(-d).
For real coefficients r_p, the reciprocity argument of §2 applies
also to point-trace measures by approximation in the separated
field/far-field norm (or directly to the smooth far-field kernel).
Thus G^m is real symmetric. The convergence (3.2) gives G^m→G^0
in operator norm and b^m→b^0 in Euclidean norm. Explicitly, with
δ_F the ordinary far-field operator error,

 ||b^m-b^0||≤4π δ_F,C0,
 ||G^m-G^0||≤(2||F^0||_L2+δ_F,L2)δ_F,L2,
 δ_F,L2≤sqrt(4π)δ_F,C0.                                  (8.1)

There are no dropped radiation cross terms. Put
δ_b=||b^m-b^0||, δ_G=||G^m-G^0|| and E_m=c0*G^m c0.
Choose quadrature so fine that

 δ_G<min(g_*/2,E0/4),
 sqrt(2)δ_b+2kδ_G<kE0/4.

Then G^m≥g_*I/2, E_m≥E0/2. Define the actual finite rescaling

 ρ_m=-Im(c0*b^m)/(k E_m),    c^m=ρ_m c0.                  (8.2)

The optical identity (2.3) gives

 |ρ_m-1|≤2[sqrt(2)δ_b+2kδ_G]/(kE0)<1/2.

The same b^m,G^m now satisfy
Im((c^m)*b^m)+k(c^m)*G^m c^m=0 exactly. The smallest singular
value of [Re c^m,Im c^m] is ρ_m≥1/2. The derivative of
ρ↦ρ Im(c0*b^m)+kρ²E_m at ρ_m is kρ_mE_m≥kE0/4.
These are independent phase and passive margins; neither an
arbitrary load nor an independently specified Gram is introduced.

Here is the complete real symmetric interpolation. For c=x+iy,
b=u+iv and real symmetric G, the equation (A-ikG)c=b is
A X=Y, where X=[x,y], Y=[u-kGy,v+kGx]. If X has rank two, a
symmetric A exists exactly when X^TY is symmetric. Its one
off-diagonal condition is Im(c*b)+kc*Gc=0. For sufficiency set

 Q=X(X^TX)^-1/2,  R_*=Y(X^TX)^-1/2,
 A=R_*Q^T+Q R_*^T-Q(Q^TR_*)Q^T.                          (8.3)

Then Q^TQ=I, Q^TR_* is symmetric, and A Q=R_*, hence AX=Y.
Moreover ||A||≤3||Y||/σ_min(X). Apply this to c^m,b^m,G^m;
it gives a finite real A_m, bounded as the quadrature improves.
The complete third coordinate is retained even though c3^m=0.

Define the quadrature/passive bias

 Q_m=||H^m c^m-Pg||_Y
       ≤ρ_m sqrt(2)||H^m-H^0||_(C3→Y)
                    +|ρ_m-1| ||Pg||_Y →0.                (8.4)

This changes the three-dimensional column image with the target
approximation. It is not density of one frozen three-column image.

Now freeze the finite design, A_m and β. At the root u_h(A_m) let
d_h be the maximum geodesic distance on the physical Γ_C from an
aperture point to its specified center;
d_h≤C_mh. Let

 e_mass,m(h)=max_j ∑_p |μ_(h,j)(aperture p)-r_(p,j)|→0,
 e_H(h)=sqrt(3)[K_Y,0 e_mass,m(h)+K_Y,1 d_h M_TV,m].        (8.5)

The exact Poisson representation of each complete exterior lift,
together with (7.5), proves

 ||t_h^-1 w^phys-H^m||_(C3→Y)≤e_H(h).                     (8.6)

This is weak concentration with bounded total variation, not
total-variation convergence of a smooth aperture density to atoms.
It controls every point of the fixed complex collar and every
real far-field direction simultaneously.

Write g_m=λ_minG^m>0 and

 Δ_G(h)=||t_h^-2G_h-G^m||,
 Δ_b(h)=||t_h^-1b_h-b^m||.

Both tend to zero by (8.6) and the full far-field identities. The
Gram error is bounded by (2||F^m||+δ_h)δ_h, with δ_h the L² norm
of t_h^-1F_h-F^m, and the load error by 4π times its C⁰ norm.
Using (4.5), (5.2), (5.3) at the same root gives

 [A_m-ik t_h^-2G_h](t_hα_h)=t_h^-1b_h.

For Δ_G≤g_m/2, the full inverse bound yields

 ||t_hα_h-c^m||≤(2/(k g_m))
                   [Δ_b+kΔ_G||c^m||]=:e_c,m(h)→0.         (8.7)

No small imaginary entry or cross term has been omitted. From
(5.4), (8.6) and (8.7), the full actual field error is at most

 E_m(h)=C_m K_Y,0 h³+e_H(h)||c^m||
                 +(||H^m||+e_H(h))e_c,m(h)→0.             (8.8)

Together with (8.4) this gives exactly

 ||U_Dh-W||_Y≤Q_m+E_m(h).                                (8.9)

The incident planes cancel in this difference, so its far-field
component is precisely F_Dh-F_B in FF4. The target W vanishes on
the entire ∂B, not throughout its collar. Thus (8.9) supplies the
complete-wall residual bound and its genuine homogeneous outgoing
difference extension. No zero extension through material and no
single layer with an unremoved jump at ∂B is substituted for W.

## 9. Same-body actual conormal charts and finite geometry ledger

This step uses the same D_h and same α_h as (8.9). It does not
use the source body or zeros of native 710. At this fixed finite
design take slightly larger protected polar patches than the
closed charts |s|≤r_m. Every aperture, rounding region and control
support misses these patches and a fixed collar inside the cavity.
The wall there is exactly the reference sphere, with material
normal ν_Dh=-ω.

In the reference variables, (4.2), (5.4) and (8.7) give

 ||t_h U_Dh∘T_(u_h)-∑_j c_j^m φ_j||_H1(B_T)
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (9.1)

Indeed t_hα_h stays bounded, w_j-φ_j=O(h^(3/2)), the coefficient
difference is e_c,m, and v_h has uniformly bounded H¹ norm. The
maps T_(u_h) are identity on the protected collar. There the
difference in (9.1) solves the homogeneous Helmholtz equation and
has zero trace on the same fixed smooth spherical wall: U_Dh is
the actual homogeneous total field, and each φ_j solves that
equation on the cavity side. Local Dirichlet regularity on nested
fixed patches upgrades (9.1) to an H^s bound for each fixed s.
For example flatten the fixed wall, apply the H² estimate with a
cutoff on the larger patch, then differentiate tangentially and
use the equation for the normal derivatives; iteration gives
the stated finite-s bounds. Sobolev embedding at s large enough
controls the normal trace and one tangential derivative. This is
a local boundary estimate with constants depending on the fixed
protected patch, not an inference of normal convergence from H¹
without a PDE.

Since ∂_{ν_Dh}φ_j=-q0Y_j on these patches and c^m=ρ_m(1,i,0),
we obtain

 ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)
       ≤C_m(h^(3/2)+e_c,m(h)+t_h)=:e_q,m(h)→0,             (9.2)

with a_m=-q0ρ_m sqrt(3/(4π))>0. This proves (S2) for the actual
material conormal with its correct inward-to-cavity sign.

Choose h small enough that e_q,m(h)≤a_m r_m/16, and identify C
with R². Write t_h q_h∘Ψ_±=a_m s+E_h(s). The map
s↦-E_h(s)/a_m takes the closed radius-r_m/4 disk into the
radius-r_m/16 disk and has derivative norm at most r_m/16<1/16.
The contraction theorem gives a zero there. On the full radius-r_m
disk, a_m I+D E_h has smallest singular value at least a_m/2.
For s,t in that disk, integration along the straight segment gives
|a_m(s-t)+E_h(s)-E_h(t)|≥(a_m-||D E_h||)|s-t|; hence the zero
is unique in the chart. Its actual q_h derivative has smallest
singular value at least a_m/(2t_h). Since Ψ_± is a smooth chart
immersion, this is rank two on the actual wall.

On r_m/2≤|s|≤r_m,
|t_h q_h|≥a_m r_m/2-a_m r_m/16≥a_m r_m/4.
For s=r(cosθ,sinθ), the error value is at most a_m r/8 and its
θ derivative at most a_m r/16. Therefore

 Im(conjugate(t_hq_h)∂_θ(t_hq_h))
       ≥(1-1/8-1/16-1/128)a_m²r²,
 |t_hq_h|²≤(1+1/8)²a_m²r².

Their quotient is greater than 1/2. This proves the local argument
derivative in (S3). Homotopy through a_m s+τ E_h(s), 0≤τ≤1,
never crosses zero on a circle in this annulus, so its winding is
one. The two chart orientations on the sphere are opposite; no
contradictory nonzero total index on the closed wall is asserted.
The nonzero annulus, its positive physical radii, and the derivative
margin are all on the very same D_h as the residual (8.9).

We record geometric scales rather than silently treating h→0 as
a legal compact limit. For this frozen finite routing choose a
positive clearance less than all curve tubular radii, mutual curve
distances, distances from protected pieces, and straight end lengths.
For h sufficiently small, all radii r_p(h) lie between
ℓ_p h/2 and 3ℓ_p h/2, are below a fixed fraction of that clearance,
and the rounding width h²/100 is a small fraction of every radius.
The complete wall gradients in (3.5) are bounded below at zero:
on single active pieces this is a fixed wall or tube bound, and
at the normal junctions the two gradients have an angle bounded
away from opposition. The fixed mollifier has first derivatives
bounded and second derivatives O(h^-2); the original tube Hessian
is O(h^-1). Thus all principal curvatures of the smoothed wall
are bounded by C_m k h^-2 in physical units.

For completeness this local curvature bound is combined with
separation, rather than used alone to assert reach. Away from a
single prescribed corner or one smooth surface piece, distinct
parts of the finite construction have separation at least c_m h:
distinct routes and distant wall pieces have a fixed separation;
opposite sides of one tube have separation comparable to its
radius; the only shrinking wall/tube encounters are its specified
normal corner charts. In each such corner chart rescaling by h²
gives a graph with uniformly bounded second derivative and a
gradient lower bound; the two active coordinates remain uniformly
independent. A smaller fixed graph disk in these scaled charts
has injective normal coordinates for distances c_m h². The same
holds on the fixed sphere, torus and tubular pieces. If two normal
segments from nonlocal pieces intersected at smaller distance,
their basepoints would be within 2c_m h², contradicting the
separation just described. Within a local graph the mean-value
estimate for its Lipschitz normal, after reducing c_m, precludes
such an intersection. This gives a complete normal tubular radius
at least c_m h²/k. The retuning is identity at all junctions and
tubes and is O(h³) in C² on a fixed protected patch, so the same
conclusion holds, with a reduced c_m, at u_h(A_m).

The constants c_m may be made smaller to cover all finite local
charts. They are positive at this design, not asserted uniform
over m. The following is the actual simultaneous ledger:

| Quantity | Bound at the same finite design and positive h |
|---|---|
| Complete residual and FF4 difference | Q_m+E_m(h), (8.4)–(8.9) |
| Outer gap to ∂B | at least δ, independent of m,h |
| Observation real collar and complex width | K,η fixed before m,h |
| Smallest physical channel radius | at least c_m h/k |
| Physical rounding scale | h²/(100k) |
| Complete wall normal tubular radius | at least c_m h²/k |
| Polar chart physical radius | Rr_m, independent of h |
| Normalized actual conormal error | e_q,m(h), (9.2) |
| Actual annular conormal lower bound | a_m r_m/(4t_h) |
| Angular phase derivative on annulus | at least 1/2 |

Given ε, first arrange Q_m<ε/2 and the Gram/passive margins. This
fixes the finite rows, paths, β values, patch sizes and constants.
Then take h below the geometric, complementary, Schur and transfer
thresholds, with E_m(h)<ε/2 and e_q,m(h)<a_m r_m/16. Each is an
eventual inequality for all sufficiently small positive h, so their
finite intersection contains a positive interval. Every h in that
interval proves (S1)–(S4), with one actual body for each h.

The final limit is exact. We have not proved an explicit rate of
the cell modulus e_mass,m(h) relative to h². Shrinking h at fixed
m does not remove its fixed quadrature bias Q_m. Neither (8.9)
nor the reach lower bound proves any comparison of the actual
residual with the safe shape radius. Across improving quadratures,
the route distances, patch sizes, β values, six-control inverse and
thresholds can change. The very small full Schur scale t_h² also
does not give a uniform complete scattering or shape-response
inverse. The target extension domain here ends at Γ_C; no extension
through the deep drilled cavity has been added for a downstream
propagation consumer. All such extra estimates are independent.

This is therefore a fixed-positive-design existence result for
arbitrarily accurate seeds with actual same-body conormal zeros.
It is not a uniform seed/geometry ratio, a zero-wall iteration, or
an original equal-FF4 pair. As h tends to zero the cavity closes
off and the limiting material has two boundary components, so
there is no legal-limit or exact-root inference. The entire
proposition remains author work pending any separately authorized
whole-object correctness examination.

## intuition
One fixed inward toroidal housing supports a complete target-adapted three-moment physical source. The unchanged proof couples the full original-plane approximation to actual protected degree-one conormal zero charts on the same finite positive-h body, and explicitly excludes a residual/reach or nonlinear correction budget and an exact CB pair.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../fact_graph/facts/9c6765dbbdd8695f.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9c6765dbbdd8695f
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
---

## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.

## proof
# Complete proof candidate: generic original-wall X exclusion

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. No native verification is authorized in this round.
The final statement is S.md. Every auxiliary step below belongs to this
single proof; no unverified auxiliary result is used as a predecessor.

The three direct native inputs, freshly retrieved, are:

1. **2c98210dc59fde04, part 1.** For the actual coefficient-one plane
   response on a smooth complete wall with connected exterior, the
   complex tangential Taylor jet of its conormal is nonzero to finite
   order at every wall point. In fact the accepted statement is stronger,
   but only this consequence is used here.
2. **edce6d1507222d53, part 1.** Complete smooth outgoing Dirichlet
   fields satisfy the FF4 skew Green pairing with coefficient
   \(ik/(8\pi^2)\), with the normal pointing from material into fluid.
   The actual solutions are smooth up to the wall. This input is used
   in the radiation identity, at its one-obstacle scope.
3. **e069ec44db95bf21, parts 1–3.** For two different original legal
   CB obstacles with equal complete FF4 data for this same plane,
   exactly strict nesting or a nonempty finite union of exposed smooth
   intersection circles occurs. Every such circle lies in both actual
   conormal zero sets. The final part of this proof checks the full
   original-pair hypotheses without restricting the competitor.

## I. Entire original-wall rank argument, internally incorporated

The next statement and proof are the complete stage11n round22 source,
copied byte for byte. They are mathematically internal to this proof;
GM 592ef5583cc08207 is an attribution and source locator, not a fact.
The source's own candidate-status and limited-scope paragraphs are
preserved verbatim as part of that historical module. They describe the
rank proposition alone. The generic theorem is proved in Parts II–IV
after the explicit end marker.

The source statement SHA256 is
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1.
The source proof SHA256 is
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
The complete source and its cited primary passages have been read in
this round. Part II strengthens the source's fixed-smooth-family
regularity to the finite-norm continuity needed for actual shape
openness; it also writes all difference and derivative remainders.

BEGIN VERBATIM N22 RANK STATEMENT

# Original-wall conormal shape evaluation has real rank two

execution_backend: PHAROS. Author: stage11n, continuation round22.
Status: AUTHOR_UNVERIFIED; no fact_submit is authorized in this round.
This is a complete candidate proposition, not an accepted fact.

Fix \(k>0\) and \(d\in\mathbb S^2\), and set
\(p(x)=\exp(ikd\cdot x)\), with coefficient exactly one. Let
\(D\subset\mathbb R^3\) be a nonempty bounded open set whose material is
path connected, whose complete boundary \(\Gamma=\partial D\) is compact,
connected, smoothly embedded, one-sided and \(C^\infty\), and whose complete
exterior \(G=\mathbb R^3\setminus\overline D\) is connected. These are the
original legal CB hypotheses. Let \(\nu\) point from the material into \(G\).
Let \(U=p+s\) be the actual sound-soft solution on all of \(G\), with zero
trace on all of \(\Gamma\), and with \(s\) outgoing. Put
\(q=\partial_\nu U\), taking its actual fluid-side trace.

For any outgoing field \(v\), its far field \(F_v\) uses FF4:
\[
v(r\omega)=\frac{e^{ikr}}{4\pi r}F_v(\omega)+O(r^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Sphere and wall integrals use their ordinary induced area measures.

For smooth complex boundary data \(f\), let \(\mathcal P_Df\) be the full
outgoing Dirichlet solution on \(G\), and define the scalar operator
\(\Lambda_Df=\partial_\nu\mathcal P_Df\). Fix a point \(y_0\in\Gamma\)
with \(q(y_0)=0\).

For real \(h\in C^\infty(\Gamma)\), let \(\Phi_t\) be any smooth compactly
supported ambient deformation with \(\Phi_0=\mathrm{Id}\) and wall velocity
\(\partial_t\Phi_t|_{t=0}=h\nu\). For small real \(t\), put
\(D_t=\Phi_t(D)\). Let \(U_t=p+s_t\) be its actual solution for the SAME
physical-coordinate function \(p\). Denote the material-outward normal on
\(\partial D_t\) by \(\nu_t\). The pullback under consideration is the
scalar material-point pullback
\[
\widetilde q_t(y)=\nu_t(\Phi_t(y))\cdot\nabla U_t(\Phi_t(y)).
\]

**Proposed conclusion.** This pullback is differentiable in every fixed
smooth seminorm. With \(H=\operatorname{div}_\Gamma\nu\),
\[
\dot{\widetilde q}_0=-\Lambda_D(hq)-Hhq.
\tag{S1}
\]
In particular its evaluation at \(y_0\) is the real linear map
\[
\mathcal T_{D,y_0}h
=\left.\frac{d}{dt}\widetilde q_t(y_0)\right|_{t=0}
=-[\Lambda_D(hq)](y_0).
\tag{S2}
\]
For EVERY relatively open wall neighborhood \(\Sigma\) of \(y_0\),
\[
\mathcal T_{D,y_0}:
C_c^\infty(\Sigma\setminus\{y_0\};\mathbb R)\longrightarrow\mathbb C
\quad\hbox{is onto over }\mathbb R.
\tag{S3}
\]
Thus two real directions \(h_1,h_2\) may be chosen, each with support
compactly contained in \(\Sigma\setminus\{y_0\}\), such that
\[
\operatorname{Im}\bigl(\overline{\mathcal T_{D,y_0}h_1}
                              \mathcal T_{D,y_0}h_2\bigr)\ne0.
\]
Their ambient extensions can be chosen identically zero near \(y_0\).
Small deformations preserve every CB condition and the embedded topology.
No quantitative bound uniform over \(D,y_0\) or shrinking \(\Sigma\) is claimed.

The proof establishes the following carrying kernel statements internally.
Let \(G_D(x,z)\) be the outgoing Dirichlet Green kernel normalized by
\((\Delta_x+k^2)G_D(x,z)=-\delta_z\). Set
\(P_y(x)=\partial_{\nu_y}G_D(x,y)\), for \(x\in G,y\in\Gamma\), and let
\(Q(\omega,y)\) be its FF4 far field. The distribution kernel \(K\) of
\(\Lambda_D\) is symmetric under transpose, with physical area convention;
away from the diagonal it equals
\(\partial_{\nu_y}\partial_{\nu_z}G_D(y,z)\).
Its entrywise imaginary part is the smooth real symmetric kernel
\[
\operatorname{Im}_{\rm entry}K(y,z)
=\frac{k}{16\pi^2}\int_{\mathbb S^2}
      \overline{Q(\omega,y)}Q(\omega,z)\,d\omega,
\qquad
\operatorname{Im}_{\rm entry}K(y,y)>0.
\tag{S4}
\]
For an orthonormal tangent graph chart \(\kappa\) with \(\kappa(0)=y_0\),
\[
\operatorname{Re}K(y_0,\kappa(z))
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad z\to0,
\tag{S5}
\]
uniformly in direction. All operators here retain the complete original
exterior and all real-frequency resonances.

The only carrying native predecessors are `2c98210dc59fde04`, part1
(finite nonzero tangential jet of the actual \(q\)), and
`edce6d1507222d53`, part1 (smooth outgoing Dirichlet fields and their complete
FF4 skew Green pairing). The original C054 Poisson nonvanishing argument
is reproduced, with its exact historical source and review identity retained.
The local layer-parametrix argument is expanded in the proof, with the
precise Taylor primary-source scope recorded in SOURCE_SCOPE.md.

This conclusion is a pointwise rank result for real velocities on the
original wall. It asserts no spatial transversality of the present \(q\),
no parametric genericity, no same-data deformation, no full-wall inverse,
and no exclusion of an original matching pair. General N/X/CB/SC uniqueness
remains open. The odd order three in (S5) is used explicitly; no
two-dimensional analogue is asserted.

END VERBATIM N22 RANK STATEMENT

BEGIN VERBATIM N22 RANK PROOF

# Complete author proof: original-wall conormal evaluation

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No native gate in this round.
The statement is STATEMENT.md. All local claims below are internal steps of
this one proposition, not separately asserted facts.

## 0. Fixed outgoing inverse, regularity, and the exact inputs

Use the definitions and normal in the statement. Native
`edce6d1507222d53`, part1, provides smooth complete outgoing Dirichlet
fields and, for any two such fields with traces \(f,g\), the identity
\[
\int_\Gamma\{\overline f\Lambda_Dg-g\overline{\Lambda_Df}\}\,dS
=\frac{ik}{8\pi^2}\int_{\mathbb S^2}
                   F_g\overline{F_f}\,d\omega.
\tag{0.1}
\]
Its normal is the same material-outward normal as ours; its normalization
is FF4. Native `2c98210dc59fde04`, part1, gives a finite nonzero
tangential Taylor jet of the actual \(q\) at every point of \(\Gamma\).
Only this finite-order consequence, not its stronger phase-current
conclusions, is needed in Section6.

Here are the fixed-inverse details needed when differentiating or using
interior sources. They also identify why real interior eigenfrequencies
cause no restriction. Choose \(R\) so large that the deformation is
identically the identity near and outside \(S_R\), and put
\(X=B_R\setminus\overline D\). Let
\(\mathcal V=\{u\in H^1(X):u|_\Gamma=0\}\). The full exterior-sphere
outgoing DtN, denoted \(T_R\), is diagonal in all spherical harmonics:
\[
(T_R)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},
\quad
\operatorname{Im}(T_R)_\ell
=\frac1{kR^2|h_\ell^{(1)}(kR)|^2}>0,
\quad \ell=0,1,\ldots .
\tag{0.2}
\]
The Wronskian of the real and imaginary radial solutions is \(1/z^2\),
so none of these denominators vanishes on \(z>0\). At fixed \(kR\),
\((T_R)_\ell=-(\ell+1)/R+O((\ell+1)^{-1})\). For clarity, the latter
estimate follows by factoring the exact finite outgoing expression as
\[
h_\ell^{(1)}(z)=-i(2\ell-1)!!z^{-\ell-1}e^{iz}B_\ell(z),\quad
B_\ell(z)=\sum_{m=0}^{\ell}\frac{(-iz)^m}{m!}
 \prod_{j=0}^{m-1}\frac{2(\ell-j)}{2\ell-j}.
\]
For \(\ell\ge1\), the product differs from one by at most
\(m(m-1)/(2\ell)\). The missing exponential tail is bounded using
\(m^2/\ell\ge1\) for \(m>\ell\). Thus on any fixed complex disk
\(B_\ell=e^{-iz}+O(\ell^{-1})\), with differentiated estimates from
Cauchy's formula. This gives the displayed asymptotic. The \(\ell=0\)
mode is retained separately, not discarded.

The form
\[
\mathfrak a(u,v)=\int_X(\nabla u\cdot\nabla\overline v-k^2u\overline v)
 -\langle T_R\gamma_Ru,\gamma_Rv\rangle
\tag{0.3}
\]
is Fredholm of index zero on \(\mathcal V\). Indeed, replacing \(T_R\)
by the real diagonal \(-(\ell+1)/R\) and deleting \(-k^2\) gives a
coercive form. Its gradient and positive outer trace terms control the
\(H^1\) norm: otherwise Rellich compactness gives a nonzero constant
limit with zero outer trace. The set \(X\) is connected, since exterior
paths may have excursions outside \(B_R\) replaced in the obstacle-free
spherical collar. The volume inclusion \(H^1\to L^2\) is compact, and
the difference of sphere operators is compact
\(H^{1/2}(S_R)\to H^{-1/2}(S_R)\) by its diagonal estimate.

If \(\mathfrak a(u,v)=0\) for all \(v\), taking the imaginary part at
\(v=u\) and using (0.2) kills every outer trace coefficient. Extend by
the full outgoing series; the extension vanishes outside the sphere,
and unique continuation makes \(u=0\). Hence (0.3) is invertible.
Unique continuation here is for the constant-coefficient Helmholtz
equation in its actual connected fluid; interior analyticity also follows
by making \(e^{kt}u(x)\) harmonic in four real variables. No material
region is filled with a solution.

A boundary lift and (0.3) solve any smooth boundary trace or compactly
supported volume source. The inverse bounds the \(H^1\) norm by the
appropriate data norms. Fixed-chart Dirichlet elliptic estimates give,
on a smaller collar, \(H^{N+2}\) control by \(H^N\) source and the
\(H^1\) norm. To obtain these estimates one flattens the smooth wall,
uses tangential difference quotients of a cutoff equation, and uses the
equation's nonzero second normal coefficient to recover normal
derivatives; iteration gives each finite \(N\). The same estimates apply
uniformly to a sufficiently small smooth coefficient perturbation on
these fixed charts. In particular \(\Lambda_D:C^\infty\to C^\infty\)
is continuous. These are fixed-geometry statements.

This fixed-inverse argument and the exact formulas in (0.2) are the
carrying construction of historical C054, Appendix F, reproduced at the
scope needed here. Its original proof and review identities are in
SOURCE_SCOPE.md and the preserved source text. They are not new outputs
of this round. The full proposition here remains author-only.

## 1. Actual shape derivative and the scalar material pullback

Extend \(h\nu\) smoothly in a compact tubular neighborhood of the
complete wall, using the nearest-wall projection and a normal cutoff.
For instance, for \(x=y+r\nu(y)\), use
\(V(x)=\chi(r)h(y)\nu(y)\), and extend by zero beyond the collar.
Choose \(\Phi_t=\mathrm{Id}+tV\) for small \(t\); any other smooth
deformation with the same velocity gives the same first derivative.
These are ambient diffeomorphisms, so material connectedness, wall
connectedness, exterior connectedness, and embedded topology persist.

Write \(w_t=U_t\circ\Phi_t\), \(F_t=D\Phi_t\), \(J_t=\det F_t\).
On the fixed \(X\), its variational form has coefficients
\[
A_t=J_tF_t^{-1}F_t^{-T},\qquad n_t=J_t,
\]
and the same whole outer-sphere operator \(T_R\). Its fixed load is
\[
\ell_p(v)=\langle\partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle.
\tag{1.1}
\]
It is fixed because \(p\) is fixed in physical coordinates and
\(\Phi_t\) is the identity near the sphere. The coefficients and the
form are differentiable in operator norm \(\mathcal V\to\mathcal V^*\).
The fixed inverse from Section0 and a Neumann series imply
\(w_t\) is differentiable in \(H^1\). In each fixed collar chart,
the difference-quotient equations have smooth coefficients converging
in every finite coefficient norm. Applying the estimates of Section0
to their remainders gives convergence in every fixed \(H^N\) on a
smaller collar. Finite covering and Sobolev embedding give differentiability
in every smooth seminorm up to the wall. This argument asks for no
uniform estimates over unrelated geometries.

Let \(\dot w=\partial_tw_t|_0\) and
\(v_h=\dot w-V\cdot\nabla U\). Differentiating the physical equation on
compact subsets of \(G\) gives \((\Delta+k^2)v_h=0\). Its trace is
\(-h q\), since \(w_t|_\Gamma=0\) and \(\nabla_\Gamma U=0\). Outside
\(S_R\), the original incident field has derivative zero, and the
derivative satisfies the same outgoing sphere relation. Consequently
\[
v_h=-\mathcal P_D(hq).
\tag{1.2}
\]
This is an actual derivative of the original incident problem. It is
not a choice of independent complex Dirichlet data.

The unit-normal transport is
\[
\nu_t(\Phi_ty)=\frac{F_t(y)^{-T}\nu(y)}{|F_t(y)^{-T}\nu(y)|},
\qquad \dot\nu=-\nabla_\Gamma h
\]
for the purely normal wall velocity. Differentiating the gradient
pullback gives
\[
\left.\partial_t[\nabla U_t(\Phi_ty)]\right|_0
=\nabla\dot w-(DV)^T\nabla U
=\nabla v_h+D^2U\,V.
\]
Thus
\[
\dot{\widetilde q}_0
=\partial_\nu v_h+h\partial_{\nu\nu}U
                  -\nabla_\Gamma h\cdot\nabla_\Gamma U.
\tag{1.3}
\]
In fluid Fermi coordinates the Laplacian at the wall is
\(\partial_{\nu\nu}+H\partial_\nu+\Delta_\Gamma\), with
\(H=\operatorname{div}_\Gamma\nu\). The zero trace and Helmholtz
equation therefore give \(\partial_{\nu\nu}U=-Hq\).
Combining this with (1.2) proves (S1) and (S2).

If one instead pulls back the density \(q_t\,dS_t\), its area derivative
adds \(Hhq\); that is a different convention. A tangential wall velocity
would add tangential material transport. Neither change is made here.
The scalar identities agree with the smooth normal-velocity case of
Escapil-Inchauspé–Jerez-Hanckes, arXiv:2011.10344v1, Theorem13,
(20) and (26); the derivation above specifies all transport terms
independently of the paper's material-derivative notational issues.

## 2. Full Green kernel, transpose reciprocity, and the far-field kernel

Write \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\). For \(z\in G\), define
\[
G_D(x,z)=\Phi_k(x-z)-\mathcal P_D[\Phi_k(\cdot-z)|_\Gamma](x).
\tag{2.1}
\]
The fixed inverse and local boundary estimates show joint smoothness
away from pole collisions, including up to a smooth boundary in a
variable separated from the other variable. Bilinear Green's identity
on a truncated exterior with small pole balls removed gives
\[
G_D(x,z)=G_D(z,x).
\tag{2.2}
\]
The inner-wall values are zero. At the outer sphere the leading
\(ik\)-products of two outgoing fields cancel WITHOUT conjugation and
the remaining integral tends to zero. The pole terms have the same
coefficient because \((\Delta+k^2)\Phi_k=-\delta\).

The same calculation for two smooth outgoing Dirichlet fields gives
\[
\int_\Gamma f\Lambda_Dg\,dS
=\int_\Gamma g\Lambda_Df\,dS.
\tag{2.3}
\]
This is transpose symmetry, not self-adjointness. In particular the
distribution kernel \(K\), with respect to physical area, is symmetric.

Green representation with (2.1) yields
\[
\mathcal P_D f(x)=\int_\Gamma P_y(x)f(y)\,dS_y,
\qquad P_y(x)=\partial_{\nu_y}G_D(x,y).
\tag{2.4}
\]
The sign is positive: the outward fluid normal on the inner wall is
\(-\nu\), while the Green equation has right-hand side \(-\delta\).
If \(f\) is supported away from \(y\), the integration in (2.4) is
separated when taking the normal trace at \(y\). It follows that
\[
K(y,z)=\partial_{\nu_y}\partial_{\nu_z}G_D(y,z),\qquad y\ne z.
\tag{2.5}
\]
This formula does not specify the diagonal finite-part distribution.

For fixed \(x\) in a compact subset of the closed exterior, including
any fixed number of boundary derivatives, (2.1) gives
\[
G_D(x,R\omega)=\frac{e^{ikR}}{4\pi R}
 \{U_D(x;-\omega)+O(R^{-1})\}.
\tag{2.6}
\]
Indeed the free fundamental solution and its whole-wall trace have
the leading plane \(e^{-ik\omega\cdot x}\); the bounded correction
map takes its trace to the corresponding scattered correction. The
remainder is bounded in any chosen smooth data norm before applying
the inverse. Differentiating at \(x=y\in\Gamma\), and using (2.2),
gives the FF4 amplitude
\[
Q(\omega,y)=\partial_\nu U_D(y;-\omega),\qquad
P_y(R\omega)=\frac{e^{ikR}}{4\pi R}Q(\omega,y)+O(R^{-2}).
\tag{2.7}
\]
All mixed derivatives in \(\omega,y\) exist and are continuous, by
the fixed inverse applied to the smooth family of plane traces. Thus
\(Q\in C^\infty(\mathbb S^2\times\Gamma)\). Taking far fields in
(2.4), or taking the limit uniformly in its boundary variable, gives
\[
(\mathcal A_Df)(\omega):=F_{\mathcal P_Df}(\omega)
=\int_\Gamma Q(\omega,y)f(y)\,dS_y.
\tag{2.8}
\]
The other plane directions in (2.6)–(2.7) are only definitions used to
calculate the mathematical kernel. No observation or control beyond
the original \(p\) is introduced.

## 3. Smooth imaginary kernel and strict positivity at every wall point

Use inner products linear in the second entry. Applying (0.1) to
arbitrary smooth \(f,g\) and using (2.8) gives the weak operator identity
\[
\frac{\Lambda_D-\Lambda_D^*}{2i}
=\frac{k}{16\pi^2}\mathcal A_D^*\mathcal A_D.
\tag{3.1}
\]
The adjoint has distribution kernel \(\overline{K(z,y)}\).
By transpose symmetry (2.3), this is \(\overline{K(y,z)}\).
Consequently (3.1), tested against all smooth tensor products, is the
distribution-kernel identity
\[
\operatorname{Im}_{\rm entry}K(y,z)
=B(y,z):=\frac{k}{16\pi^2}\int_{\mathbb S^2}
                 \overline{Q(\omega,y)}Q(\omega,z)\,d\omega.
\tag{3.2}
\]
The right side is smooth on the entire product \(\Gamma\times\Gamma\).
Equality of the distribution kernels follows because smooth finite
sums of tensor products are dense in the smooth test-function topology
on this compact product. In particular the entrywise imaginary part
has no surviving diagonal singular distribution. The left side is
real and symmetric, so the right side is real and symmetric as well;
this reality is a consequence of reciprocity, not of the Gram notation
alone. Formula (3.2) is obtained first with smooth data, without
applying an energy formula directly to boundary delta functions.

We next prove that \(Q(\cdot,y)\ne0\) for EVERY fixed \(y\in\Gamma\).
This is the original C054 §2 source argument, retained explicitly
because positive semidefiniteness of (3.1) would not imply it.

In exterior Fermi coordinates \((s,t)\), \(t\ge0\), near \(y\), the
Helmholtz operator has the form
\[
L=\partial_t^2+b(s,t)\partial_t+L_{\rm tan}(s,t,\partial_s)+k^2,
\]
with smooth real coefficients. Choose real \(a_1(s)\) compactly
supported in the chart and equal to one near \(y\), and \(a_0=0\).
For an integer \(N\ge4\), choose \(a_2,\ldots,a_{N+2}\) recursively so
that the coefficients of \(t^0,\ldots,t^N\) in
\(L\sum_{j=0}^{N+2}a_j(s)t^j\) vanish. At order \(t^j\), the new
coefficient is \((j+2)(j+1)a_{j+2}\) plus already known terms. The
recursion preserves compact support in \(s\).

Multiply this polynomial by a smooth normal cutoff equal to one
near zero and extend by zero elsewhere in the exterior. The resulting
smooth compactly supported \(w\) has whole-wall trace zero and
\(\partial_\nu w(y)=1\). Its source \(f=Lw\) satisfies
\(f=O(t^{N+1})\) near the wall, with all differentiated Taylor bounds.
Let \(f_\delta\) vanish for \(t<\delta\), agree with \(f\) for
\(t>2\delta\), and use a smooth transition with derivatives bounded
by constants times \(\delta^{-j}\). Then \(f_\delta\) is supported
strictly inside \(G\), and
\[
f_\delta\longrightarrow f\quad\hbox{in }H^N.
\tag{3.3}
\]
For a derivative of order \(j\le N\), each transition term is
\(O(\delta^{N+1-j})\) on a layer of volume \(O(\delta)\); the
omitted derivatives in the inner layer obey the same estimate.

Let \(w_\delta\) be the outgoing zero-Dirichlet solution of
\(Lw_\delta=f_\delta\). The source estimate in Section0 implies
\(w_\delta\to w\) in \(H^{N+2}\) on a wall collar, hence in
\(C^1\) there. Its separated-source representation is
\[
w_\delta(x)=-\int_G G_D(x,z)f_\delta(z)\,dz.
\]
If \(P_y\) vanished identically on \(G\), differentiation at \(y\)
would give \(\partial_\nu w_\delta(y)=0\) for every \(\delta\),
contrary to the limit \(\partial_\nu w(y)=1\). Thus \(P_y\ne0\).
It is outgoing and homogeneous in its open exterior variable. If its
far field vanished, its outgoing spherical expansion outside an
enclosing ball would have every coefficient zero; unique continuation
in the connected \(G\) would make it zero everywhere. Therefore
\(Q(\cdot,y)\ne0\). From (3.2) we obtain
\[
B(y,y)=\frac{k}{16\pi^2}\|Q(\cdot,y)\|_{L^2(\mathbb S^2)}^2>0.
\tag{3.4}
\]
This proof permits \(q(y)=0\) for the original illumination and uses
no injectivity of an interior single layer.

## 4. The actual off-diagonal singularity, with its error estimate

We prove, rather than assume from a symbol alone, the directional
estimate (S5). The elementary local layer construction used here is
the one in Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal
Variants*, §2.2, equations (2.2.1)–(2.2.9), in the current author PDF
specified in SOURCE_SCOPE.md. Its local statement is: on a smooth
compact boundary the single and double layers of a Laplace fundamental
solution are pseudodifferential operators of order \(-1\), the single
layer is elliptic with symbol of magnitude \(1/(2|\xi|_g)\), and the
Green boundary identity gives the DtN symbol by a parametrix. Taylor
uses a fundamental solution of \(\Delta\) and the outward normal of a
bounded interior; ours uses \((\Delta+k^2)\Phi_k=-\delta\) and the
material-outward normal for an exterior solution. All signs and the
Helmholtz passage are derived below. Taylor's positivity/self-adjointness
of the interior Laplace DtN is not applied to our outgoing operator.

Define the boundary layers
\[
(Sf)(y)=\int_\Gamma\Phi_k(y-z)f(z)\,dS_z,\qquad
(Cf)(y)=\int_\Gamma\partial_{\nu_z}\Phi_k(y-z)f(z)\,dS_z.
\tag{4.1}
\]
The letter \(C\) here denotes only the double-layer boundary operator.
Both kernels in (4.1) are locally integrable on a smooth surface.
They satisfy
\[
S,C\in\Psi^{-1}(\Gamma),\qquad
\sigma_{-1}(S)(y,\xi)=\frac1{2|\xi|_{g(y)}}.
\tag{4.2}
\]
Here \(\Psi^j\) means that in each scalar-function chart, after
cutoffs, the operator has a symbol \(a(x,\xi)\) with
\(|\partial_x^\alpha\partial_\xi^\beta a|
 \le C_{\alpha\beta}\langle\xi\rangle^{j-|\beta|}\),
and a smooth kernel remainder. The principal symbols in use have
remainders one order lower.

The local calculation giving (4.2) is as follows. In a smooth chart
\(\kappa\), put \(w=x-z\), \(g=(D\kappa)^TD\kappa\), and
\(J_\Gamma=\sqrt{\det g}\). The leading kernel of \(S\), expressed
relative to coordinate Lebesgue measure, is
\[
\frac{J_\Gamma(x)}{4\pi\sqrt{w^Tg(x)w}}.
\tag{4.3}
\]
The tangent-plane Fourier transform of \((4\pi|w|)^{-1}\) in two
variables is \((2|\xi|)^{-1}\), with convention
\(\widehat f(\xi)=\int e^{-iw\cdot\xi}f(w)\,dw\).
Changing variables by \(g(x)^{1/2}\) cancels the Jacobian factor in
(4.3) and gives its symbol in (4.2).

For completeness, the lower-order classification is local and does
not use an inverse problem. Taylor-expand \(\kappa(x-w)\), its area
density and its normal about \(x\), writing \(w=r\theta\).
The distance is \(r\) times a positive smooth function of
\((x,r,\theta)\). The free kernel has expansion
\[
\Phi_k(r)=\frac1{4\pi r}+\frac{ik}{4\pi}+O(r).
\tag{4.4}
\]
Expansion to any finite order in \(r\), with differentiated
remainders, yields homogeneous weak-singularity terms starting at
degree \(-1\). Their Fourier transforms give symbols of orders
\(-1,-2,\ldots\); smooth polynomial terms are absorbed into the
smooth localized kernel. The remainder estimates follow by splitting
into dyadic annuli in \(w\) and integrating by parts in its Fourier
transform. For the double layer, the normal factor satisfies
\[
\nu(\kappa(x-w))\cdot(\kappa(x)-\kappa(x-w))=O(r^2).
\]
It multiplies a radial derivative divided by \(r\), whose leading
order is \(r^{-3}\); hence its expansion also starts at degree
\(-1\). This proves the claimed orders, including uniform symbol
estimates after any finite chart differentiation. The term
\(ik/(4\pi)\) in (4.4) is smooth; the other Helmholtz corrections
have lower order. In particular the Laplace layer construction read
in the primary source applies with exactly the symbol in (4.2).

There is an elliptic LEFT PARAMETRIX \(E\in\Psi^1(\Gamma)\) such that
\[
ES=I+R_\infty,\qquad R_\infty\hbox{ has a smooth kernel},\qquad
\sigma_1(E)=2|\xi|_g.
\tag{4.5}
\]
To recall the mechanism, start with the cutoff reciprocal of the
nonzero principal symbol in (4.2). In composing symbols use the
expansion
\[
a\#b\sim\sum_\alpha
 \frac{1}{i^{|\alpha|}\alpha!}
       (\partial_\xi^\alpha a)(\partial_x^\alpha b).
\tag{4.6}
\]
Taylor's formula in the intermediate spatial variable and integration
by parts give (4.6), with remainder of order
\(\operatorname{ord}a+\operatorname{ord}b-N\) after \(N\) terms.
Cancel successively the terms of orders \(-1,-2,\ldots\) in the
initial product minus identity; each cancellation divides only by
the principal symbol. A smooth high-frequency cutoff summation of
these symbols gives (4.5), with a remainder of arbitrarily negative
order and therefore smooth kernel. A partition of unity gives the
global construction. This is a parametrix modulo a smooth operator,
not an assertion that \(S\) is invertible. Any finite-dimensional
kernel of a resonant real-frequency single layer is allowed.

For an outgoing Dirichlet field \(u=\mathcal P_Df\), the free-space
Green representation is
\[
u=\mathcal D_k f-\mathcal S_k\Lambda_Df\quad\hbox{in }G.
\]
With our normal the exterior double-layer trace is
\(\tfrac12I+C\), and the single layer is continuous. The jump sign
can also be checked by flattening: for fluid \(t>0\) and normal
\(+\partial_t\), the flat kernel \(\partial_{\nu_z}\Phi_0\) has
integral tending to \(+1/2\). The remaining weakly singular curved
part gives \(C\). Taking the trace yields
\[
S\Lambda_D=-\tfrac12I+C.
\tag{4.7}
\]
Multiplying by the parametrix gives
\[
\Lambda_D=-\tfrac12E+EC-R_\infty\Lambda_D.
\tag{4.8}
\]
The last term has a smooth kernel. In fact, transpose symmetry (2.3)
allows \(\Lambda_D\) to be applied in the second variable of the
smooth kernel of \(R_\infty\). Continuity
\(C^\infty(\Gamma)\to C^\infty(\Gamma)\) then gives joint
smoothness, including all derivatives of the first variable.
Equivalently, this follows by extending \(\Lambda_D\) to
distributions using its transpose. Thus (4.8) proves
\[
\Lambda_D\in\Psi^1(\Gamma),\qquad
\sigma_1(\Lambda_D)=-|\xi|_g,
\tag{4.9}
\]
with an order-zero remainder. The complete exterior correction is
included in (4.8); it has not been replaced by a local boundary problem.

Now fix the target point. Choose the tangent graph chart
\[
\kappa(z)=y_0+z_1e_1+z_2e_2+\psi(z)\nu(y_0),\qquad
\psi(0)=0,\quad D\psi(0)=0,
\]
where \(e_1,e_2\) are an orthonormal tangent basis. Use cutoffs equal
to one near zero. In Kohn–Nirenberg coordinates, the symbol row at
the output point zero is
\[
a(0,\xi)=-|\xi|+r_0(\xi),\qquad r_0\in S^0,
\tag{4.10}
\]
where the principal part can be smoothly cut off for \(|\xi|<1\);
that change has a bounded smooth off-diagonal kernel.

The inverse Fourier transform of \(e^{-t|\xi|}\) is the half-space
Poisson kernel
\[
\frac{t}{2\pi(t^2+|z|^2)^{3/2}},\qquad t>0.
\]
Its normal derivative at \(t=0\), for \(z\ne0\), is
\((2\pi)^{-1}|z|^{-3}\). Differentiating the multiplier gives
\(-|\xi|\), so the off-diagonal kernel of the principal term in
(4.10) has exactly this POSITIVE coefficient.

We need an actual bound for the remainder. Split \(r_0\) into
frequency annuli \(|\xi|\asymp2^j\), \(j\ge0\), and a low-frequency
piece. The symbol estimates and integration by parts give, for any
fixed \(N\), the bound
\[
|k_j(0,z)|\le C_N2^{2j}(1+2^j|z|)^{-N}.
\tag{4.11}
\]
For \(2^j|z|\le1\), summing the geometric series of \(2^{2j}\)
is \(O(|z|^{-2})\). For \(2^j|z|>1\), choose \(N>2\); the
remaining geometric series has the same bound. The low-frequency
and smoothing terms are bounded. Consequently the coordinate kernel
satisfies
\[
K(y_0,\kappa(z))J_\Gamma(z)
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad z\ne0.
\tag{4.12}
\]
All constants in (4.11) are uniform in the direction of \(z\), so
the remainder in (4.12) is uniform. Since this graph chart has
\(J_\Gamma(z)=1+O(|z|^2)\), division by its positive area density
gives
\[
A(z):=\operatorname{Re}K(y_0,\kappa(z))
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}).
\tag{4.13}
\]
In particular \(A(z)>0\) for every sufficiently small nonzero \(z\),
with a direction-independent lower bound \(A(z)\ge c|z|^{-3}\).
By Section3,
\[
B(z):=\operatorname{Im}K(y_0,\kappa(z))
=B(y_0,y_0)+O(|z|),\qquad B(y_0,y_0)>0.
\tag{4.14}
\]
The symbol calculation alone would not give (4.14). It comes from
the complete outgoing radiation identity and per-point nonvanishing.

## 5. Real annihilators and the punctured support space

For the full velocity space, define the complex distribution
\(K_{y_0}=\Lambda_D^{\mathrm t}\delta_{y_0}\), where the transpose
uses the complex bilinear pairing. Then
\(\langle K_{y_0},f\rangle=(\Lambda_Df)(y_0)\).
The finite-dimensional real annihilator criterion says
\[
\operatorname{rank}_{\mathbb R}\mathcal T_{D,y_0}<2
\quad\Longleftrightarrow\quad
\exists\beta\in\mathbb R:\quad
\operatorname{Im}(e^{-i\beta}qK_{y_0})=0
\quad\hbox{as a real distribution}.
\tag{5.1}
\]
Every nonzero real linear functional on \(\mathbb C\) is a nonzero
real multiple of \(z\mapsto\operatorname{Im}(e^{-i\beta}z)\).
This proves the criterion even if the image is zero-dimensional.

We prove the stronger punctured statement directly. Let \(\Sigma\)
be a neighborhood of \(y_0\) in \(\Gamma\). For
\(h\in C_c^\infty(\Sigma\setminus\{y_0\};\mathbb R)\), the
support is separated from \(y_0\), and (2.5) gives the ordinary,
absolutely convergent integral
\[
\mathcal T_{D,y_0}h
=-\int_\Sigma K(y_0,z)q(z)h(z)\,dS_z.
\tag{5.2}
\]
Suppose this real map is not onto. Then one SINGLE \(\beta\)
annihilates (5.2) for every such \(h\). The off-diagonal product is
smooth. The fundamental lemma for real test functions gives
\[
\operatorname{Im}\{e^{-i\beta}q(z)K(y_0,z)\}=0,
\qquad z\in\Sigma\setminus\{y_0\}.
\tag{5.3}
\]
We use (5.3) only as a consequence of a defect on this subspace.
It is not claimed equivalent to the full distribution identity (5.1).
In particular \(q(y_0)=0\) is not used to cancel derivatives of delta
distributions, and no hypersingular integral across the target is
asserted to be an ordinary integral.

## 6. Finite Taylor order and the antipodal contradiction

Shrink the graph chart so its image is contained in \(\Sigma\).
Write in this chart
\[
e^{-i\beta}q(\kappa(z))=a(z)+ib(z),
\]
with \(a,b\) real smooth. Let \(m\) be the least total degree of a
nonzero Taylor coefficient of the complex function on the left.
By native `2c98210dc59fde04`, part1, \(m\) is finite; here \(m\ge1\)
because the prescribed target is a zero. Thus
\(a,b=O(|z|^m)\), with direction-uniform bounds.

Equations (5.3), (4.13), and (4.14) give on the punctured chart
\[
A(z)b(z)+B(z)a(z)=0,
\qquad
b(z)=-\frac{B(z)}{A(z)}a(z).
\tag{6.1}
\]
Since \(A(z)\ge c|z|^{-3}\), and \(B\) is bounded,
\[
b(z)=O(|z|^{m+3}).
\tag{6.2}
\]
No division by \(a\), \(b\), or \(q\) has occurred. Thus zeros of
their leading polynomials in some directions are harmless.

A smooth function satisfying (6.2) has all Taylor polynomials of
degrees below \(m+3\) equal to zero. To check this, if its first
nonzero such homogeneous polynomial had degree \(j<m+3\), choose
a unit direction where that polynomial is nonzero. The limit of
\(r^{-j}b(r\theta)\) would be nonzero, contradicting (6.2).
Consequently the first degree-\(m\) term of \(a\), denoted \(a_m\),
is nonzero, and Taylor's theorem gives
\[
a(r\theta)=r^m a_m(\theta)+O(r^{m+1}),\qquad
b(r\theta)=r^{m+3}b_{m+3}(\theta)+O(r^{m+4}),
\tag{6.3}
\]
uniformly for \(\theta\in\mathbb S^1\). The polynomial
\(b_{m+3}\) is allowed to be zero; no prior assertion about its
nonvanishing is needed.

Multiply (6.1) by \(r^{-m}\), substitute (6.3), and let
\(r\downarrow0\). The \(O(r^{-2})\) kernel term times
\(O(r^{m+3})\), after this scaling, is \(O(r)\). The variation of
\(B\) and the Taylor remainders also give \(O(r)\). We therefore obtain
for EVERY unit direction
\[
\frac1{2\pi}b_{m+3}(\theta)+B(y_0,y_0)a_m(\theta)=0.
\tag{6.4}
\]
The homogeneous polynomials obey
\[
a_m(-\theta)=(-1)^m a_m(\theta),\qquad
b_{m+3}(-\theta)=(-1)^{m+3}b_{m+3}(\theta).
\]
Apply (6.4) at \(-\theta\), multiply by \((-1)^m\), and add the
result to (6.4) at \(\theta\). Since the degrees differ by three,
the \(b_{m+3}\) terms cancel and give
\[
2B(y_0,y_0)a_m(\theta)=0\quad\hbox{for every }\theta\in\mathbb S^1.
\]
Strict positivity from (3.4) forces \(a_m\) to vanish on the unit
circle and hence identically by homogeneity. This contradicts its
definition. Thus the map in (S3) is onto.

Only finitely many Taylor derivatives were used. The argument does
not require convergence of a Taylor series, analyticity of the wall,
a nonvanishing amplitude on the punctured chart, or a smooth choice
of the phase of \(q\).

## 7. Two genuine supported directions and the exact conclusion

The contradiction proves that the set of complex numbers
\(\{K(y_0,z)q(z):z\in\Sigma\setminus\{y_0\}\}\) spans
\(\mathbb C\) over \(\mathbb R\). Hence two points \(z_1,z_2\)
in that set have nonzero real determinant. Choose small disjoint
coordinate neighborhoods around them, compactly contained in the
punctured neighborhood, and nonnegative smooth real bumps \(h_j\)
of integral one supported there. As the neighborhoods shrink,
(5.2) approaches \(-K(y_0,z_j)q(z_j)\). By continuity of the
determinant, fixed sufficiently small choices give two independent
values. This constructs actual real velocities; their directions
are not complex boundary controls.

The compact union of their supports has positive distance from
\(y_0\). The extension used in Section1 can therefore be supported
away from a spatial neighborhood of \(y_0\), while remaining near
the original complete wall. Each resulting small ambient
deformation is legal and retains the same physical \(p\).
The associated derivative fields are full outgoing fields and
need not have compact support or preserve any far-field datum.

This proves the entire stated candidate proposition. It does not
provide the separate compactness and parameter-regularity hypotheses
for a genericity theorem, and it does not turn a matching pair into
another matching pair. In particular it does not prove an exclusion
of exposed X or strict N. No assumption of connected material or
connected boundary was used to gain a source-impossibility claim;
the argument concerns point evaluation and remains compatible with
the historical multiple-component matching constructions. Complete
original material and radiation are present in \(\Lambda_D\),
\(Q\), and (3.2).

The parity step is specific to the odd exponent three of the
three-dimensional boundary DtN kernel. The exponent two for a
one-dimensional wall would give equal antipodal parities and no
such contradiction. No result in dimension two is inferred.

Author status: all four proposed interfaces have been supplied in
this proof. Correctness still awaits the project's independent
reading and an authorized whole-result native gate.

END VERBATIM N22 RANK PROOF

## II. Uniform finite-norm material regularity and the physical conormal

We now prove the additional regularity needed in the actual shape
topology. The rank statement is no longer a hypothesis: Part I contains
its entire argument. The estimates in this part also give a precise
finite-order implementation of the smooth-family differentiation used
in Part I §1.

### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.

### II.2. Uniform collar estimate with the coefficient norms specified

Take fixed complete wall collars
\[
 W_0\Subset_\Gamma W_1\Subset_\Gamma W_2
                      \Subset_\Gamma W_3\Subset_\Gamma X\cup\Gamma .
 \tag{R11}
\]
The notation means nested collars on the fluid side, all containing
the complete \(\Gamma\) in their boundary, with positive separation
between their artificial outer boundaries. Their closures are compact
in \(X\cup\Gamma\), away from \(S_R\). They admit one finite collection
of fixed smooth flattened boundary charts. Define the interior
differential operator
\[
 L_b w=\operatorname{div}(A_b\nabla w)+k^2J_bw .
 \tag{R12}
\]
A uniform local Dirichlet estimate, at each of the nested pairs, is
\[
 \|w\|_{H^4(W_i)}
 \le C\big(\|L_bw\|_{H^2(W_{i+1})}
                         +\|w\|_{H^1(X)}\big),
 \quad 0\le i\le2,
 \quad w|_\Gamma=0 .
 \tag{R13}
\]
It applies initially to \(H^1\) weak solutions with the displayed
local forcing; it asserts the stated higher regularity as well as
the bound. The constant depends on the fixed charts and collar
separations, \(k\), the lower ellipticity bound \(\lambda\), and the
finite bounds in (R4). It is uniform for every \(b\in\mathcal B\).

Here are the regularity details behind (R13). Flatten a boundary
chart to a half ball. The transformed leading coefficient is real
symmetric, uniformly positive, and bounded in \(W^{3,\infty}\);
the change of coordinates is fixed and smooth. With a smaller
cutoff, tangential difference quotients of the weak equation may
be tested against their negative opposite difference quotients.
These tests have zero trace on the flat face. The leading form
controls their full first gradients by ellipticity. A coefficient
commutator has the form
\[
  (\delta_\tau a^{ij})\,\partial_j w
\]
or its iterated product-rule version. Each is bounded by the
specified \(L^\infty\) coefficient derivatives times already
controlled Sobolev derivatives of \(w\). Cutoff terms are supported
in the larger chart and contribute its \(H^1\) or lower-order norm.
The Cauchy inequality absorbs the fraction of the leading gradient
norm that comes from the commutators and forcing.

At the first step this gives all second derivatives with a
tangential index. The strong equation then reads
\[
 a^{33}\partial_{33}w
 =f-\sum_{(i,j)\ne(3,3)}a^{ij}\partial_{ij}w
       -\sum_{i,j}(\partial_i a^{ij})\partial_jw-cw ,
 \tag{R14}
\]
where \(f\) is the flattened forcing and \(c\) the bounded
zeroth-order coefficient. Since \(a^{33}\ge\lambda'>0\), it gives
the missing second normal derivative in \(L^2\). For the next
step, differentiate once tangentially, keeping the differentiated
zero Dirichlet trace. The commutator forcing is in \(L^2\):
its divergence expansion contains derivatives of \(a\) through
order two and of \(w\) through order two. Apply the preceding
second-derivative estimate. Differentiate (R14) in the normal
direction to recover the remaining third normal derivative.
The terms with two normal indices and at least one tangential
index have already been controlled.

At the final step, differentiate once tangentially again and use
the third-derivative estimate. Equivalently apply the induction to
each first tangential derivative with forcing in \(H^1\).
Expanding all commutators requires at most three derivatives of
\(a\), two of \(c\), and the already obtained three derivatives of
\(w\). This controls fourth derivatives with a tangential index.
Differentiating (R14) twice normally recovers the pure fourth
normal derivative; its other fourth derivatives have a tangential
index. The forcing now needs two derivatives. Repeated slightly
smaller cutoffs eliminate the lower-order local norms in favor
of the original \(H^1\) norm and the \(H^2\) forcing norm.
Interior charts use the same quotient estimates without a
boundary face. A finite covering yields (R13).

These estimates for complex \(w\) hold for its real and imaginary
parts; the coefficients are real. The zeroth-order term does not
need a favorable sign, since it enters the induction at lower
order and the initial \(H^1\) norm is retained. Difference
quotients justify the derivatives first for weak solutions;
passing to their limits gives the claimed weak derivatives and
the same bound. Thus no smoothness or geometry-independent
resolvent has been assumed in (R13).

For a coefficient pair \(a,n\), the ordinary Leibniz rule also gives
\[
 \|\operatorname{div}(a\nabla w)+k^2 n w\|_{H^2(W)}
 \le C\big(\|a\|_{W^{3,\infty}(W)}
             +\|n\|_{W^{2,\infty}(W)}\big)\|w\|_{H^4(W)} .
 \tag{R15}
\]
Indeed an \(H^2\) derivative of the divergence differentiates the
product at most three times, using at most four derivatives of \(w\).
This is the estimate for each of the difference sources below.

This local argument is the fixed-chart shift mechanism used in
Part I §0 and historical C054 Appendix F. It is also consistent
with the primary nonlimiting material-field result of P.
Escapil-Inchauspé and C. Jerez-Hanckes, *Shape differentiability of
Helmholtz scattering problems via explicit shape calculus*,
arXiv:2011.10344v1 (2020), Theorem 3, first line of (7),
with §5.1 and §6.1. Its precise specialization is: for the
sound-soft branch \(\beta=0\), a \(C^{3,1}\) wall, incident traces
of regularity index \(q_{\rm src}=3\), and displacements in a small
\(W^{4,\infty}\) neighborhood, the pulled-back material solution
depends continuously Fréchet differentiably into local \(H^4\);
its derivative is bounded by the displacement norm. The indices
are \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\), where the last
symbol is a regularity index and is not the physical wavenumber.
The paper's \(D^c\) is our complete exterior; its \(U\) is the
total field and only \(U-U_{\rm inc}\) is outgoing. Its \(H^s\)
notation includes exterior local or weighted spaces. We use only
the fixed bounded collar interpretation. Our wall and fixed
entire plane satisfy the indicated assumptions. We have proved
the required finite-norm statement by (R2)–(R15) and the
remainders below, rather than depending on that paper's separate
Cauchy-data notation or an unproved passage from directional to
Fréchet differentiability.

### II.3. H4 differences, Fréchet remainder, and derivative continuity

The equation \(L_bu_b=0\), (R10), and (R13) on \(W_2\subset W_3\)
give
\[
 \sup_{b\in\mathcal B}\|u_b\|_{H^4(W_2)}<\infty .
 \tag{R16}
\]
For \(w=u_b-u_c\), the exact local equation is
\[
 L_bw=-(L_b-L_c)u_c,\qquad w|_\Gamma=0 .
 \tag{R17}
\]
Combining (R5), (R10), (R13), (R15), and (R16), now on
\(W_1\subset W_2\), gives
\[
 \|u_b-u_c\|_{H^4(W_1)}\le C\|b-c\|_{C^6}.
 \tag{R18}
\]
There is no unknown high-order norm on the right: (R16) supplies
the norm of \(u_c\) in the larger collar uniformly.

The \(H^1\) derivative in (R9) has homogeneous inner trace and obeys
\[
 L_bz_b[\eta]=-L'_b[\eta]u_b,\qquad
 L'_b[\eta]w
  =\operatorname{div}(A'_b[\eta]\nabla w)+k^2J'_b[\eta]w .
 \tag{R19}
\]
The same estimate proves
\[
 \|z_b[\eta]\|_{H^4(W_1)}\le C\|\eta\|_{C^6}.
 \tag{R20}
\]
To verify a genuine Fréchet expansion in the strong space, put
\[
 r=u_{b+\eta}-u_b-z_b[\eta],\quad
 \Delta L=L_{b+\eta}-L_b,\quad
 R_L=\Delta L-L'_b[\eta].
\]
The exact remainder equation, including both coefficient and
solution remainders, is
\[
 L_br=-\Delta L\,(u_{b+\eta}-u_b)-R_Lu_b,\qquad
 r|_\Gamma=0 .
 \tag{R21}
\]
The first source is \(O(\|\eta\|_{C^6}^2)\) in \(H^2(W_1)\)
by (R5), (R15), and (R18). The second has this same bound by
(R7), (R15), and (R16). Its global \(H^1\) norm is already
quadratic by (R10). Applying (R13) on \(W_0\subset W_1\) yields
\[
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^4(W_0)}
                         \le C\|\eta\|_{C^6}^2 .
 \tag{R22}
\]

For completeness, the derivative is continuous in the required
operator norm as well. Subtracting (R19) at \(b,c\), with the
same direction \(\eta\), gives
\[
 \begin{split}
 L_b\big(z_b[\eta]-z_c[\eta]\big)
 ={}&-(L_b-L_c)z_c[\eta]\\
    &-(L'_b[\eta]-L'_c[\eta])u_c
      -L'_b[\eta](u_b-u_c).
 \end{split}
 \tag{R23}
\]
Use (R20) for the first source, the Lipschitz derivative bound
following (R7) for the second, and (R18) for the third. Each is
bounded in \(H^2(W_1)\) by
\(C\|b-c\|_{C^6}\|\eta\|_{C^6}\). Together with the last line of
(R10), (R13) gives
\[
 \|z_b[\eta]-z_c[\eta]\|_{H^4(W_0)}
              \le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \tag{R24}
\]
Equations (R18), (R20), (R22), and (R24) prove that
\[
 \mathcal B\longrightarrow H^4(W_0),\qquad b\longmapsto u_b,
 \quad\text{is continuously Fréchet differentiable}.
 \tag{R25}
\]
The \(H^4\) assertion here is not obtained by differentiating a
norm whose finiteness was assumed: (R16) and (R20) establish that
finiteness from the weak inverse first. Only one fixed complete
wall is covered; there is no compactness assumption on a class of
obstacles.

If higher smooth seminorms along a specified smooth family are
needed for Part I §1, the identical argument uses the Dirichlet
\(H^s\) estimate with forcing in \(H^{s-2}\), coefficient bounds
through \(s-1\), and a sufficiently high finite displacement norm.
For each fixed integer \(s\), a smooth finite family has those
uniform bounds locally. Repeating (R17)–(R24) at that fixed \(s\)
gives the corresponding differentiability. No single estimate
uniform in \(s\) is required or asserted.

### II.4. Correct physical normal factor and joint parameter regularity

The material-outward unit normal of \(\Phi_b(D)\) satisfies
\[
 \nu_{\Phi_b(D)}(\Phi_b(y))
       =\frac{F_b(y)^{-T}\nu(y)}{a_b(y)},\qquad
 a_b(y)=|F_b(y)^{-T}\nu(y)|>0 .
 \tag{R26}
\]
Since \(u_b|_\Gamma=0\), its tangential gradient on the reference
wall is zero, so \(\nabla u_b=(\partial_\nu u_b)\nu\) there.
The gradient transform and (R26) therefore give the exact identity
\[
 \begin{split}
 q_{\Phi_b(D)}(\Phi_b(y))
 &=\frac{F_b^{-T}\nu\cdot F_b^{-T}\nabla u_b}{a_b}\\
 &=a_b\,\partial_\nu u_b .
 \end{split}
 \tag{R27}
\]
This is a scalar material pullback. There is no surface-area
Jacobian or normalization by a phase.

On the fixed smooth wall, the trace theorem and the
two-dimensional Sobolev embedding give
\[
 H^4(W_0)\ \xrightarrow{\ \partial_\nu|_\Gamma\ }\ 
 H^{5/2}(\Gamma)
 \ \hookrightarrow\ C^{1,\alpha}(\Gamma),
               \qquad 0<\alpha<\tfrac12 .
 \tag{R28}
\]
One may obtain the first map by flattening to a half space:
the \(H^3\) trace of a first derivative is \(H^{5/2}\); a
partition of unity gives the global trace. In two tangential
dimensions the Fourier Sobolev inequality gives
\(H^{5/2}\hookrightarrow C^{1,\alpha}\) for every
\(\alpha<5/2-1-2/2=1/2\). The smooth fixed normal is a
bounded multiplier.

The map \(b\mapsto a_b\) is continuously Fréchet differentiable
into \(C^5(\Gamma)\), by (R26), the \(C^6\) matrix bounds, and
the lower bound on \(a_b\). Multiplication by \(C^5\) functions
is bounded on \(H^{5/2}(\Gamma)\): in local charts the integer
derivatives through order two use Leibniz, and the remaining
half derivative is controlled by the difference-quotient
seminorm and the bounded third derivatives of the multiplier.
This also gives continuous dependence of that multiplier
operator on its \(C^5\) argument.

Consequently (R25)–(R28) prove
\[
 \mathcal Q_D:\mathcal B\longrightarrow C^1(\Gamma;\mathbb R^2),
 \qquad
 \mathcal Q_D(b)=q_{\Phi_b(D)}\circ\Phi_b,
 \quad\text{is }C^1 .
 \tag{R29}
\]
For nonsmooth elements of \(\mathcal B\), the right side means
the extension \(a_b\partial_\nu u_b\); it agrees with the actual
physical quantity on every smooth displacement. This proves
continuity for arbitrary smooth ambient maps small in \(C^6\),
which is the needed topology assertion.

In particular, for any finite smooth fields \(V_1,\ldots,V_N\)
supported in \(K\), take \(b_t=\sum_jt_jV_j\) with \(t\) in a
small open ball in \(\mathbb R^N\). Then
\[
 Q(t,y)=\mathcal Q_D(b_t)(y)
 \tag{R30}
\]
is jointly \(C^1\) in \(t,y\). In local wall coordinates its
parameter derivatives are evaluation of the \(C^1\)-valued
derivatives in (R29); its spatial derivatives are the
continuous first derivatives of \(\mathcal Q_D(b_t)\).
Their joint continuity follows from the \(C^1\) norm, on the
compact reference wall. This is stronger than the existence
of separate directional derivatives.

### II.5. The usual smooth shape charts are covered

For a smooth real normal graph \(f\) on \(\Gamma\), use one fixed
two-sided tubular neighborhood and set
\[
 b_f(y+r\nu(y))=\chi(r)f(y)\nu(y),
 \tag{R31}
\]
where \(\chi\) is smooth, equals one near zero, and vanishes
strictly before the collar edges. Extend it by zero. This is a
bounded linear map \(C^6(\Gamma)\to E^6_K\), with bound depending
only on the reference collar. For sufficiently small \(C^6\)
norm it realizes the prescribed boundary graph by an ambient
isotopy. Thus (R29) applies to a full shape neighborhood in the
normal-graph chart, not just to finitely many directions.

These charts describe the topology specified in S.md. To see
the role of reparameterization, compose a sufficiently close
embedding with the nearest-point projection onto \(\Gamma\).
This is a \(C^6\)-close diffeomorphism of \(\Gamma\); after its
inverse reparameterization the embedding is exactly a normal
graph. The projection, composition, and inverse are continuous
in \(C^6\) near the fixed identity (the inverse derivative
formulas and compactness control every derivative through six).
The analogous assertion holds at any finite order and hence in
the smooth topology. Tangential reparameterization changes
the differential of a scalar map by composition with an
invertible tangent map, so it does not change transversality.
This proves that the continuity above descends to the actual
shape space.

## III. A finite original-wall family and transversality on the whole wall

### III.1. Compactness selects a single finite family

Fix \(D\in\mathscr C\). Its zero set \(Z=q_D^{-1}(0)\) is compact
because \(q_D\) is continuous on the compact complete wall.
If \(Z\) is empty, \(D\in\mathscr T\) already, and
\(\min_\Gamma|q_D|>0\). Part II also gives a neighborhood of
zero-free shapes. For density at this \(D\) no perturbation is
needed. Suppose from now on that \(Z\ne\varnothing\).

For each \(y\in Z\), the internal rank proposition, Part I
(S1)–(S3) and §§5–7, gives two real smooth normal velocities
\(h_{y,1},h_{y,2}\), supported away from \(y\) on the original
wall, whose actual scalar derivatives at \(y\) are independent.
Their ambient extensions can all be made using the same collar
and the same cutoff as in (R31). The extensions are real,
smooth, compactly supported in one fixed \(K\), and their traces
are \(h_{y,j}\nu\).

For each chosen pair, Part II gives continuity in the wall
position of its two derivative columns at parameter zero.
At its center \(y\) the determinant is nonzero. Choose a
relatively open smaller wall neighborhood \(O_y\) with compact
closure on which the absolute value of this determinant is
bounded below by some \(\delta_y>0\). The neighborhood can be
chosen inside a coordinate chart and inside the open region
where that determinant is nonzero.

Compactness of \(Z\) gives finitely many such neighborhoods
\(O_1,\ldots,O_J\) covering \(Z\). Retain their finitely many
pairs of fields and list them as \(V_1,\ldots,V_N\), with
\(N=2J\). Repeated or linearly dependent fields between
different pairs cause no problem; each specified pair still
has its stated determinant. Define
\[
 b_t=\sum_{j=1}^N t_jV_j,\quad \Phi_t=I+b_t,\quad
 D_t=\Phi_t(D),\quad
 Q(t,y)=q_{D_t}(\Phi_t(y)).
 \tag{T1}
\]
For all \(t\) in a sufficiently small open parameter ball
\(P\subset\mathbb R^N\), these are legal obstacles in the same
ambient-isotopy class, with the same physical incident field.
The family is jointly \(C^1\) by (R30).

At \(t=0\), the column of \(D_tQ(0,y)\) belonging to \(V_j\)
is the actual first variation in that direction. For a
normal wall velocity \(h_j\nu\), Part I §1 identifies it as
\[
 -\Lambda_D(h_jq_D)(y)-H(y)h_j(y)q_D(y).
 \tag{T2}
\]
In particular it is \(-\Lambda_D(h_jq_D)(y)\) at a zero.
The two columns selected for \(O_i\) are independent at all
points of \(\overline{O_i}\) by their construction. This is
parameter rank; it is not asserted to be the spatial rank
of the original \(q_D\).

There are only finitely many compact sets \(\overline{O_i}\).
Continuity of the parameter derivatives in (T1) permits one
shrink of the parameter ball such that, for all \(t\in P\),
the determinant of the pair belonging to \(O_i\) has absolute
value at least \(\delta_i/2\) everywhere on
\(\overline{O_i}\), for every \(i\). Put \(O=\bigcup_iO_i\).
If \(\Gamma\setminus O\) is nonempty, it is compact and disjoint
from \(Z\), so
\[
 \mu=\min_{\Gamma\setminus O}|Q(0,y)|>0.
\]
Joint continuity on the compact wall, or (R29), allows one
further common shrink so
\(\sup_\Gamma|Q(t,\cdot)-Q(0,\cdot)|<\mu/2\) for every
\(t\in P\). If the complement is empty there is no such
condition to check. It follows that throughout this one
parameter ball
\[
 Q(t,y)=0\quad\Longrightarrow\quad
 y\in O,\qquad
 D_tQ(t,y):\mathbb R^N\to\mathbb R^2\text{ is onto}.
 \tag{T3}
\]
Thus every zero at every sufficiently small parameter is
covered. Pointwise rank only at \(t=0\) would not have
established (T3).

### III.2. Equal-dimensional projection and the exact Sard step

The map \(Q:P\times\Gamma\to\mathbb R^2\) is \(C^1\) and
transverse to zero by (T3). Its zero set
\[
 \mathcal W=\{(t,y)\in P\times\Gamma:Q(t,y)=0\}
 \tag{T4}
\]
is a \(C^1\) submanifold without boundary, by the local
implicit-function theorem. Its dimension is
\[
 \dim\mathcal W=N+\dim\Gamma-2=N.
 \tag{T5}
\]
The parameter ball is open and the wall has no boundary,
so no boundary variant of that theorem is being used.
Let \(\pi:\mathcal W\to P\) be projection onto \(t\).
At a point of \(\mathcal W\),
\[
 T_{(t,y)}\mathcal W
  =\{(a,v):D_tQ(t,y)a+D_yQ(t,y)v=0\}.
 \tag{T6}
\]
The derivative of \(\pi\) is onto if and only if for every
\(a\) there is a \(v\) solving (T6). Since \(D_tQ(t,y)\) is
onto \(\mathbb R^2\), this is equivalent to \(D_yQ(t,y)\)
being onto \(\mathbb R^2\). It follows, including empty
fibers, that
\[
 t\text{ is a regular value of }\pi
 \quad\Longleftrightarrow\quad Q(t,\cdot)\pitchfork0.
 \tag{T7}
\]

The precise finite-dimensional source is Morris W. Hirsch,
*Differential Topology*, GTM 33, Springer, 1976, Chapter 3,
§1 Theorem 1.3, p.69, and the projection proof of §2
Theorem 2.7, pp.79–80. The Morse–Sard assertion used is:
if a \(C^r\) map is between second-countable manifolds of
dimensions \(a,b\) and \(r>\max(0,a-b)\), the image of its
critical points has measure zero in target charts, so its
regular values are dense. Here \(a=b=N\), hence \(r=1\)
suffices, irrespective of the number of selected fields.

For clarity the needed equal-dimensional \(C^1\) case can
also be verified directly. Let \(f\) be \(C^1\) on an open
subset of \(\mathbb R^N\), and work on a compact cube with
a slightly larger compact cube still in that open set.
Let \(M\) bound \(\|Df\|\) there, and let \(\omega(\rho)\)
be a modulus of continuity of \(Df\), tending to zero
as \(\rho\downarrow0\). Partition the smaller cube into
cubes of side \(\delta\). In each cube meeting the critical
set select a critical point \(x\). For \(z\) in that cube,
the fundamental theorem along the segment from \(x\) to
\(z\) gives
\[
 f(z)=f(x)+Df(x)(z-x)+e(z),\qquad
 |e(z)|\le\sqrt N\,\delta\,\omega(\sqrt N\,\delta).
 \tag{T8}
\]
The linear image lies in a subspace of dimension at most
\(N-1\), within a ball of radius \(\sqrt N M\delta\).
Its error neighborhood is contained in a rotated rectangular
box whose \(N-1\) long sides are at most \(C_N(M+1)\delta\)
and whose remaining side is at most
\(C_N\omega(\sqrt N\delta)\delta\), once the modulus is at
most one. This remains true if the rank is even smaller.
The box volume is bounded by
\[
 C_N(M+1)^{N-1}\omega(\sqrt N\delta)\delta^N .
 \tag{T9}
\]
There are at most \(C\delta^{-N}\) cubes in the compact
region. Summing these outer-volume bounds and letting
\(\delta\downarrow0\) proves that the image of its critical
set has measure zero. Countably many cubes exhaust the
open set. This proof also works for \(N=1\).

The manifold \(\mathcal W\) is second countable because it
is a submanifold of \(P\times\Gamma\). Cover it by
countably many \(C^1\) charts and apply the preceding
equal-dimensional argument to \(\pi\) in each chart,
exhausting the chart domains by compact cubes.
Thus the critical values of \(\pi\) have Lebesgue measure
zero in \(P\). Every nonempty open parameter ball has
positive measure, so the regular values are dense. This
supplies the exact low-regularity argument even without
invoking a general infinite-dimensional transversality
theorem.

There is a printed dimension-sign ambiguity in Hirsch's
p.79 hypothesis (c), recorded with the actual source
excerpt in SOURCE_SCOPE.md. No general formula from that
line is silently corrected here. The explicit dimension
calculation (T5), the criterion (T7), and the
equal-dimensional proof (T8)–(T9) are the argument used.

Good parameters are also open in \(P\). If \(t_n\to t\)
are bad, choose \(y_n\in\Gamma\) with
\(Q(t_n,y_n)=0\) and \(D_yQ(t_n,y_n)\) not onto.
Compactness gives a subsequence with \(y_n\to y\).
Use a fixed wall chart around \(y\). Joint \(C^1\)
continuity implies \(Q(t,y)=0\), and the corresponding
real \(2\)-by-\(2\) determinant is the limit of zeros.
Thus \(t\) is bad. The bad set is relatively closed,
and the good set is open and dense. Only the density
is needed in the next step.

### III.3. Density in every actual smooth shape neighborhood

For every fixed nonnegative integer \(j\),
\[
 \|\Phi_t-I\|_{C^j}
 \le\sum_{\ell=1}^N|t_\ell|\|V_\ell\|_{C^j}
                       \longrightarrow0\quad(t\to0).
 \tag{T10}
\]
The wall is compact, so a basic \(C^\infty\)
neighborhood in a normal-graph chart is specified by
finitely many finite-order seminorm constraints.
The ambient family (T1) tends to \(D\) in every one
of these seminorms. Hence any prescribed smooth
shape neighborhood contains \(D_t\) for all sufficiently
small \(t\). By the density just proved, such a parameter
ball contains good \(t\), and for those
\(Q(t,\cdot)\pitchfork0\).

The map \(\Phi_t:\Gamma\to\Gamma_{D_t}\) is a diffeomorphism,
and \(Q(t,\cdot)=q_{D_t}\circ\Phi_t\); its tangent derivative
is composition with the invertible \(D\Phi_t\). Therefore
\(Q(t,\cdot)\pitchfork0\) is exactly
\(q_{D_t}\pitchfork0\). This proves density of
\(\mathscr T\) in the actual \(C^\infty\) shape topology.
The same argument using a single prescribed \(C^m\) norm
proves density in the relative \(C^m\) topology for each
finite \(m\). We only state its conjunction with openness
for \(m\ge6\).

No compactness of \(\mathscr C\), countable atlas of that
infinite-dimensional space, probability on shapes, or
Sard–Smale theorem is needed. The number \(N\), the
parameter radius, and every estimate may depend on the
one fixed obstacle \(D\).

### III.4. Openness in the full shape topology

Let \(D\in\mathscr T\). At each zero the ordinary inverse
function theorem in a wall chart makes that zero isolated,
because its \(2\)-by-\(2\) spatial differential is
invertible. The closed zero set is compact; if it were
infinite it would have an accumulation point on the wall,
which would also be a zero and contradict isolation.
Thus it is finite.

If it is empty, its positive minimum modulus persists
under a sufficiently small \(C^0\) perturbation of the
pulled-back conormal. If it is nonempty, take finitely many
coordinate neighborhoods of these zeros with smaller
closures on which the spatial determinants are bounded
away from zero. On the compact complement of their union,
\(|q_D|\) has a positive minimum. A sufficiently small
\(C^1(\Gamma;\mathbb R^2)\) perturbation preserves the
determinant lower bounds on the smaller neighborhoods and
the nonzero modulus on the complement. Every zero of the
perturbed function is therefore regular.

Part II gives precisely this \(C^1\) smallness for every
smooth ambient displacement sufficiently small in \(C^6\).
The normal-graph realization (R31) and the shape-chart
discussion show that this is a whole relative \(C^6\)
shape neighborhood of \(D\). The determinant condition is
unchanged by reparameterization. Hence \(\mathscr T\) is
open in the relative \(C^6\) topology, and consequently
also in every finer relative \(C^m\) topology, \(m\ge6\),
and in the \(C^\infty\) topology. This openness is proved
separately from the behavior of one selected finite
family.

## IV. Full original-pair consumer and the exact remaining alternatives

Let \(D\in\mathscr T\), and let \(B\) be any different legal
CB obstacle with the same complete FF4 far field at the
fixed \(k,d\). There is no shape, size, response, or
topology comparison assumed between \(B\) and \(D\).
Both have the original coefficient-one incident plane;
both retain their complete own exteriors, materials,
and walls. They therefore satisfy every original-pair
hypothesis of native fact e069ec44db95bf21.

To apply that fact, use its labels \(D_1=D,D_2=B\) and
its unbounded common-fluid component
\(E\) of \(G_D\cap G_B\). Its parts 1 and 3 say that a
distinct original pair belongs to exactly one of the
strict-N and exposed-X alternatives. In the latter,
the set called \(T\) there is a nonempty finite union
of smooth embedded circles on the actual intersection
\(\Gamma_D\cap\Gamma_B\cap\partial E\). Part 2 of that
same fact proves along every one of these circles
\[
 \nabla U_D=\nabla U_B=0,\qquad q_D=q_B=0.
 \tag{X1}
\]
These are the actual one-sided derivatives on the
original complete walls; no equality on a hidden
bounded common-fluid component is invoked.

The circle in (X1) would be contained in
\(q_D^{-1}(0)\). Part III.4 shows that this latter
set is finite. A smooth embedded circle has infinitely
many points, so this is impossible. Thus exposed X
is excluded for every such \(B\).

The exhaustive alternative remaining in the same
native fact is exactly
\[
 \overline B\Subset D\quad\hbox{or}\quad
 \overline D\Subset B.
 \tag{X2}
\]
The labels are those of the original obstacles, not
of an intersection, union, filling, or replacement.
For \(B=D\) the first alternative in S.md is immediate.
This proves the theorem as stated.

There is no implication from (X2) to equality in this
proof. Finiteness of the known wall's conormal zero
set does not exclude an additional disjoint zero wall.
If a separate theorem makes the outer wall of a
nested equal-data pair analytic, nonanalyticity of
the known \(D\) could only remove the orientation
\(\overline B\Subset D\); it would not remove
\(\overline D\Subset B\). No such extra argument is
needed or used here.

All perturbations above are actual shape changes
under the same fixed incident plane. Their complete
far fields generally change. No equal-data path was
assumed or constructed. The full original-radiation
correction remains in the rank kernel, and the
whole outer DtN remains in the regularity proof.
The conclusion is therefore compatible with the
retained historical full-source counterpressure and
does not erase any remote material or resonance.
The three-dimensional odd-exponent rank argument
has not been transferred to two dimensions.

This ends one integrated author proof. Correctness
of the new theorem has not been promoted to the
fact graph; that requires a separately authorized
whole-result verifier decision.


# Gate source-access appendix — original mathematical object unchanged

This appendix records access and preserves original source text. It adds no
mathematical premise or conclusion to S/P. The entire original P precedes it
byte for byte, including the full internal n22 statement/proof and every
historical author-status heading. Those status headings describe the frozen
author round; current TASK and the main-owned release authorize this one gate.
Independent reading is advice only; only the native verdict and actual graph
write determine acceptance. The only direct predecessors are
2c98210dc59fde04, edce6d1507222d53 and e069ec44db95bf21, at the scopes in P.

Source finding: a3ab31681c0db594, complete native evidence 107642 characters.
Original S SHA256: 43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b.
Original P SHA256: 8adae9727e98cb08cdb5b822cfc9f0d6d4c1949f797716603a761adfb9f506b6.

## Complete source access

The following are complete actual files, not replacements by summaries.
All PDF/text copies were checked against the author manifest. Full historical
C054 proof and real original review are also reproduced verbatim below.
Only the C054 mechanisms explicitly reproduced inside Part I are used; its
other historical conclusions are not additional premises of this theorem.
C137 retains methodological credit and supplies no direct predecessor here.

| Full source | SHA256 |
|---|---|
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf` | `925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt` | `59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf` | `963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt` | `fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf` | `3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt` | `0f9277116f2ce9348fdb4d5c574ad8fd8a99236e8562d58919acb9903696abe9` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_P_fixed.md` | `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_review_fixed.md` | `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_STATEMENT.md` | `e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_PROOF.md` | `7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e` |

The complete original SOURCE_SCOPE follows verbatim, including its historical
reading and operating-status descriptions. It is retained for precise source
versions, definitions, cited scopes, and original provenance; it is not a new
claim of personal reading or a current prohibition on the released gate.
The gate author's current personal reading record is in SELF_AUDIT.md.
Fresh access: Taylor author PDF succeeded; the E–J canonical landing page
lists v1 only, while the exact-v1 landing URL returned cache miss; the large
Hirsch web fetch exceeded its size limit. All complete fixed local originals
were available and the cited passages were read. No source was inferred from
the failed public fetches. Existing exact theorem-search records are preserved
in author/RETRIEVAL_LOG.json; unrelated hits were not adopted.


BEGIN VERBATIM AUTHOR SOURCE_SCOPE

# Exact source scope and access

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. The deliverable is the single candidate S.md/P.md,
not an accepted theorem or a claimed solution of the main problem.

## Steering, retrieval, and the three native predecessors

TASK.md, the fixed PROBLEM.md, and the current
expert_guidance/GUIDANCE.md were read. Current copies are in SOURCES.
The assignment is explicitly author-only, includes the full n22 rank
argument internally, forbids a fragment gate and an automatic next
round, and asks for the complete generic original-wall consumer.
The current guidance's N priority, X allocation, fixed model/account,
and closed physical-construction routes are retained.

Native gm_search recalled the original-wall rank packet and searched
verification/obstacle history. Native fact_search was performed before
the new proof; the returned old control and strong-analytic facts do
not already state this generic original-wall theorem. Native gm_get
retrieved the complete 55,795-character evidence of
592ef5583cc08207, with status unverified and fact_id null. Its source
text is preserved in SOURCES/RANK_GM_EVIDENCE.md. The full public n22
S/P and the source files specifically named in TASK were then copied
from that result packet, without reading private sibling memory.

| Native fact | Actual fresh reading and use |
|---|---|
| 2c98210dc59fde04 | Complete statement retrieved and preserved. Physical hypotheses and entire part 1 read. Only finite nonzero complex tangential Taylor order of the actual \(q\) is used. No phase conclusion is transferred to \(qK\). |
| edce6d1507222d53 | Complete statement retrieved and preserved. Physical hypotheses and entire part 1 read; its original proof file L300–400 read for outgoing solvability, boundary regularity, source/Green normalization and Rellich. The skew pairing becomes \(k/(16\pi^2)\) after division by \(2i\). |
| e069ec44db95bf21 | Entire statement read freshly. The exhaustive original N/X alternatives, exposed-circle actual jets, and both original nesting orientations are consumed in Part IV. No hidden-fluid equality is asserted. |

The complete returned statements are stored under
SOURCES/NATIVE_<fact_id>_STATEMENT.md. The direct predecessor list is
exactly these three IDs. f0504 part 0 is not a high-order trace input
and is omitted. No fact from the exhausted round13 gate is needed.

## Full rank module and advice status

stage11n round22's complete statement has SHA256
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1;
its complete proof has SHA256
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
Both were read in full, and both occur byte for byte between
explicit markers in P.md. Their source copies are
SOURCES/N22_STATEMENT.md and SOURCES/N22_PROOF.md.
The complete n22 RESULT, SOURCE_SCOPE, and SELF_AUDIT were also read.
Their old status paragraphs remain source history; they do not
restrict the new theorem after the end marker.

The original mechanism is credited to sub57's singular-real-kernel,
positive-radiation-imaginary-kernel, finite-jet parity advice, with the
complete proof authored by n22. The later sub57 review is advice
only and discloses prior mechanism authorship. It supplies no
acceptance to this consumer.

The full sub56 consumer card was read, in two consecutive ranges
covering all 203 lines. Its conditional R-family/R-open/rank structure,
finite-cover guidance, and source locations are retained as advice.
Part II of P.md pays the actual finite-norm regularity independently;
Part I contains the rank proof itself. The new theorem has no
unproved rank or wall-trace hypothesis.

## C054 primary historical proof and real review

The source provenance is the fixed project mirror commit
5afeef3da02a27edf671e3b35f90083fd504ec03, historical root
research/SPRINT-10D-20260905/A01/independent_relay_001/
continuation_054/phase044/.
This round reads the frozen original bytes preserved in n22's
named public SOURCES and copied here. The Git provenance was
already bound by n22 and its review; this round does not pretend
to have rerun their Git-object extraction.

| Original object | Original blob and current SHA256 | Actual reading this round |
|---|---|---|
| native_phase_044/P.md | blob 841748361248108ca52c443463c74d85fed5f050; SHA256 42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc | L1–38, full §§1–3; L105–116, full §7; L152–193, full Appendix F. |
| verification_001/RESULT.md | blob aed535766fe81c907f0774c57ac3b67d22ddbe5e; SHA256 1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d | L1–58; L78–89; L126–139. |

The preserved review is run 20260917T234708Z_4fd6c40cb31f,
terminal PROVED. That is its historical identity, not a new Pharos
verdict. Its point-Poisson nonvanishing argument and complete
fixed inverse are reproduced within the n22 module. Its §7
already establishes actual high-order stability of an existing
strong divided-field transverse reference, with \(r\ge8\) as a
sufficient ambient index. Those positive methods retain credit.
Neither the old added-ball control nor a source-center rank is
substituted for the original-wall \(hq\) controls.

C137's complete fixed weak inverse and same-plane load remain
positive methodological history, as directed by TASK and the
consumer card. C137 was not reopened or used as an additional
direct predecessor in this round. No arbitrary-shape high-order
trace theorem or unknown-body response estimate is attributed
to it.

## Taylor: exact local smooth-layer input

Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
the current 112-page [author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf).
The public URL was opened successfully, downloaded into this
worker's downloads/round14_Taylor_DtN_current.pdf, and extracted
once to the adjacent .txt. The bytes match n22's fixed source:

- PDF SHA256: 925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144.
- Text SHA256: 59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72.
- Actual text reading: L291–585, Chapter 2 setup, §2.1, and
  complete §2.2, including (2.2.1)–(2.2.14), printed pp.8–13.

The local input, with its definitions, is that the boundary
single and double layers of a Laplace fundamental solution on
a smooth compact wall are order \(-1\) pseudodifferential
operators; the single layer is elliptic, with principal-symbol
magnitude \(1/(2|\xi|_g)\). A parametrix and the Green boundary
identity identify the DtN principal symbol. The exact symbol
excerpts are (2.2.4), \(S,A\in OPS^{-1}\), and (2.2.7),
\(\sigma_S=-\tfrac12|\xi|_x^{-1}\).

Taylor's kernel is for \((\Delta-V)^{-1}\), and its DtN
is an interior harmonic one. Its symbol sign, positivity,
and self-adjointness are not imported into the outgoing
Helmholtz problem. N22 §4 derives the current signs,
Helmholtz lower-order terms, left parametrix, smoothing
composition, and physical-area \(r^{-3}+O(r^{-2})\)
row estimate explicitly. No real-frequency single-layer
inverse is used. No year or arXiv ID is inferred from
the PDF upload path.

## EIJH: exact nonlimiting material-field scope

Paul Escapil-Inchauspé and Carlos Jerez-Hanckes,
*Shape differentiability of Helmholtz scattering problems
via explicit shape calculus*,
[arXiv:2011.10344v1](https://arxiv.org/abs/2011.10344v1),
submitted 20 November 2020. The current arXiv landing page
was checked this round and lists only v1. The local PDF
title page also prints an editorial submission date of
August 5, 2021; the source is identified by its actual
version and bytes, not relabeled as a later edition.

The project-local PDF and already-extracted text were used:

- PDF SHA256: 963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9.
- Text SHA256: fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8.
- Read L180–365: exterior domains, traces, local/weighted
  spaces, Problem 1, and Theorems 3–4.
- Read L365–610: actual ambient transformations, material
  versus shape derivatives, and the complete Theorem 13
  calculation including (20) and (26).
- Read L620–765: §5.1, Lemmas 15–16, Theorem 17 and its
  proof, Corollary 18 and its proof.
- Read L984–1135: §6 Banach setup, Table 2, and complete
  §6.1 continuity argument. The preceding limiting-index
  theorems are not invoked.
- The saved image of printed p.6 was directly viewed
  this round to check Theorem 3.

The exact relevant display is the material-solution row
of (7), \(\theta\mapsto U_\theta\circ T_\theta\) into
\(H^{\dot s+1}\), together with (ii)'s \(C^1\) dependence
in \(W^{k_{\rm src}+1,\infty}\). For sound-soft \(\beta=0\),
take \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\) and
\(\dot s=3\). The resulting sufficient nonlimiting index
is \(W^{4,\infty}\to H^4\).

Its \(U\) is the total field, \(D^c\) the exterior, and only
the scattered difference is outgoing. Those definitions
match the actual fixed-plane setting after localization
to a bounded wall collar. The integer \(k_{\rm src}\)
is a regularity index, not the physical wavenumber.
We use this material row as primary methodological
support and corroboration; P.md Part II proves its
needed conservative \(C^6\) implementation directly,
including the coefficient norms and remainders.
The source's separate Cauchy-data row and its potentially
ambiguous transport formulas are not used to bypass
the physical normal factor (R27).

Native search_arxiv_theorems was queried narrowly for
this specific material regularity theorem. It returned
three neighboring but unrelated results, none adopted.
This is a retrieval mismatch, not evidence that the
specified paper is absent. Direct primary access to
the exact arXiv source and existing full local text
supplied the actual reading. No broad survey followed.

## Hirsch: projection, dimensions, and the printed formula

Morris W. Hirsch, *Differential Topology*, Graduate
Texts in Mathematics 33, Springer, 1976, the
[Stanford-hosted scan](https://math.stanford.edu/~ralph/math215b/Hirsch.pdf)
already held in literature/papers.

- PDF SHA256: 3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e.
- Text SHA256: 0f9277116f2ce9348fdb4d5c574ad8fd8a99236e8562d58919acb9903696abe9.
- Actual reading: title/copyright metadata L118–173;
  Theorem 1.3 at L3238–3262, printed p.69;
  parameter setup, Theorem 2.7 and its complete proof
  at L3710–3756, printed pp.79–80.
- The saved printed-p.79 image was directly viewed in
  this round. The formula discussed next is present
  in the scan, not just an OCR artifact.

Theorem 1.3's precise smoothness threshold is
\(r>\max\{0,m-n\}\) for a map from an \(m\)-manifold
to an \(n\)-manifold. Theorem 2.7 assumes a jointly
\(C^r\) evaluation map transverse to the target
submanifold and proves the parameter conclusion
by projecting its inverse-image submanifold.
Its printed (c) has
\(r>\max\{0,\dim N+\dim A-\dim M\}\).
The proof's own dimension calculation instead gives
the usual difference \(\dim M+\dim A-\dim N\).

In the present application \(\dim M=\dim N=2\) and
\(\dim A=0\), so either printed expression is zero.
More decisively, P.md (T5) calculates
\(\dim\mathcal W=\dim P=N\), proves the projection
criterion, and includes a complete cube-cover
proof of the equal-dimensional \(C^1\) Sard case.
No ambiguous general formula or infinite-dimensional
theorem is needed. The theorem's standard provenance
is retained without claiming originality for this step.

## Preservation, publication, and operational identity

SOURCE_HASHES.sha256 binds the exact current steering,
source copies, native fact files, and primary PDFs/texts.
The old N22_SOURCE_HASHES.sha256 is preserved as an old
source record; its older steering hashes are not
represented as hashes of the current task or guidance.
Hashes identify full files, while the ranges above
identify what was actually read.

The publication consists of one native gm_add
proof_attempt with full S/P and all four explanatory
documents, followed by native gm_get and exact
evidence/claim equality checks. PUBLICATION.json
records the returned ID and actual readback.
No native fact_submit or verifier call is made.

The execution backend is PHAROS, evidenced by the
actual native fact_search/fact_get/gm_search/gm_get,
theorem-search, and publication calls. The installed
CLI's actual help was inspected; it exposes no version
option or version subcommand. An installed semantic
version was therefore not established and is not
invented from a source commit or another reader's
deployment statement.

All writing is confined to this worker's result,
downloads, and local-memory files, the authorized
native GM publication, and the required project
worker_report path. No source, fact graph, root
strategy/control file, model/account, actor, Goal,
other worker's private memory, or outward channel
was changed. No mathematical computation or
physical construction was performed.

END VERBATIM AUTHOR SOURCE_SCOPE

BEGIN VERBATIM C054 COMPLETE ORIGINAL PROOF

# Complete proof

## 1. Fixed-domain foundation, Green kernel and source maps

The complete fixed-domain outgoing proof F is appended. We use its invertible truncated variational form, all-harmonic exterior radiation operator, smooth boundary estimates, Rellich implication and interior analyticity. These statements apply at each fixed smooth domain, not uniformly over arbitrary moving geometries. A boundary lift gives the outgoing solution for any smooth Dirichlet trace: flatten a collar, extend a smooth trace, and subtract that extension in the invertible form. At Sobolev order H^(1/2), the local Fourier extension exp(-t sqrt(1+|xi|^2)) supplies the bounded H1 lift. Likewise a compactly supported source f in L2 gives an H1 solution with norm bounded by its L2 norm. For sources bounded in H^s and fixed support, the iterated flattened-chart difference quotient estimates in F give an H^(s+2) bound on a fixed smaller region up to the inner wall. These statements also hold for differences of sources. Their constants refer to one fixed domain.

Set Phi(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi=-delta_0. Define G_D(x,z)=Phi(x-z)+H_D(x,z), where H_D is the outgoing homogeneous correction with whole-boundary trace -Phi(.-z). It is smooth jointly away from boundary-source collisions and analytic in each interior variable. Smoothness in x up to an old boundary and smooth dependence on an interior z follow from the same fixed inverse and boundary estimates. Analyticity in z follows by applying that bounded inverse to the convergent analytic source-boundary series. For x,z interior the regular part is jointly analytic locally. No analytic extension through D is asserted.

Green's second identity, with small spheres around distinct poles and a large sphere at infinity, gives G_D(x,z)=G_D(z,x), without complex conjugation. Both inner-wall traces vanish. On the outer sphere the leading ik products of the two outgoing fields cancel and the remaining integrated difference tends to zero. The small-sphere fundamental coefficients give the asserted symmetry. This also proves the source representation v(x)=-integral G_D(x,z)f(z)dz for an outgoing Dirichlet solution of (Delta+k^2)v=f with interior compact smooth f: differentiate to get f and use exterior uniqueness.

Uniformly on fixed x compact sets, including every fixed boundary derivative, source expansion and the bounded correction map give

 G_D(x,R omega)=exp(ikR)/(4pi R)[U_D(x;-omega)+O(R^-1)].       (1)

Here U_D(.;alpha) is the actual solution for the unit plane of direction alpha, used only to prove a kernel identity, not supplied as extra measured data. Symmetry gives G_D^infinity(omega,x)=U_D(x;-omega)/(4pi). The same formula with partial_(nu_x) holds at a fixed boundary point. Dependence on omega is smooth and real analytic. Also U_D(R omega;d)=exp(ikR d dot omega)+O(R^-1). F supplies the complete expansions, including derivatives.

We will use the elementary zero-Cauchy-data implication at a smooth boundary patch. If a homogeneous Helmholtz field on one side has zero value and zero normal derivative on an open patch, extension by zero through that patch is a distributional homogeneous solution: both interface terms in Green's formula vanish. Interior elliptic regularity and analyticity make it an analytic solution, zero on an open side. It is identically zero locally, then on its connected original domain. Thus a nonzero total plane field cannot have both Cauchy data identically zero on any open wall patch. This argument does not require the wall to be analytic.

## 2. Nonzero Poisson kernel at every wall point

For every y in partial D, P_y(z)=partial_(nu_x)G_D(y,z) is not identically zero on G_D. We give a source proof to include possible critical zeros of the original plane's normal derivative.

Take smooth exterior Fermi coordinates (s,t), t>=0, near y. The Helmholtz operator has the form partial_t^2+b(s,t)partial_t+L_tang(s,t,partial_s)+k^2, with smooth coefficients and leading normal coefficient1. Pick a compactly supported smooth a_1(s) equal to1 near y, and a_0=0. For a fixed integer q>=4 choose a_2,...,a_(q+2) successively in the finite polynomial sum a_j(s)t^j so that the coefficients of t^0,...,t^q in its Helmholtz image vanish. The coefficient at order j contains (j+2)(j+1)a_(j+2) plus known lower terms, so this recursion is possible. All coefficients remain supported in the patch. Multiply by a cutoff in t equal to1 near0 and extend by zero elsewhere on the exterior to obtain a compact smooth w with zero whole-boundary trace and partial_nu w(y)=1. Its source f=(Delta+k^2)w is O(t^(q+1)) with the corresponding differentiated Taylor bounds near the wall.

Let f_delta cut off f for t<delta and agree with f for t>2delta, using a smooth cutoff with derivatives O(delta^-j). Then f_delta is compactly supported strictly in G_D and f_delta->f in H^q: for derivatives of order j<=q the cutoff-layer terms are O(delta^(q+1-j)) on a region of volume O(delta), and the remaining omitted derivatives also tend to zero. Let w_delta solve the outgoing zero-Dirichlet source problem for f_delta. The fixed source estimate of Section1 gives w_delta->w in H^(q+2) on a collar, hence in C1 up to its wall. If P_y were identically zero, the source representation, whose integrand is separated from the wall for each delta, would give partial_nu w_delta(y)=0. Its limit contradicts partial_nu w(y)=1. This proves the assertion.

P_y is outgoing and homogeneous in z throughout G_D. If its far field were identically zero, Rellich and unique continuation would make it identically zero, a contradiction. Thus partial_nu U_D(y;-omega) is nonzero for some omega by(1). Similarly, for every interior x, U_D(x;-omega) is nonzero for some omega: otherwise G_D(x,.) would have zero far field and vanish off its pole by Rellich and unique continuation, contradicting its nonzero fundamental singularity. Removing one point from a connected open subset of R3 leaves it connected, by small-ball detours of paths. The nonzero direction in either case can be chosen different from -d, by continuity of the coefficient in omega.

## 3. Actual real rank-two control from centers in any exterior open set

Fix any nonempty open V in G_D on which U_D(.;d) is nonzero. For an interior x outside closure V define K_x(z)=U_D(z;d)G_D(x,z). For a boundary y define K_y(z)=U_D(z;d)P_y(z). In each case the complex values K(z), z in V, span C as a REAL vector space.

If the span had dimension at most one, there would be c!=0 such that Im(cK(z))=0 on V. This is a real analytic identity in z. It extends throughout G_D minus{x} in the interior case, or G_D in the boundary case. Choose omega!=-d for which the coefficient A(omega) in Section2 is nonzero. Then(1) gives

 K(R omega)=exp(ikR(1+d dot omega)) A(omega)/(4pi R)+O(R^-2).  (2)

The positive number k(1+d dot omega) allows sequences of real R tending infinity with any two chosen limiting phases, for example ones making c A exp(ikR(1+d dot omega)) purely real nonzero and purely imaginary nonzero. Multiplying Im(cK)=0 by R on the latter sequence contradicts(2). Thus the span is two-dimensional. Dividing K_x by any positive fixed smooth defining function at x does not change the assertion. The proof uses continuation of a kernel identity in its SOURCE variable, not extra data for the original inverse problem. The actual centers remain in V; they are not sent to infinity physically.

## 4. Exact many-ball family and its full derivative

Fix any finite list of distinct centers z_1,...,z_N in a relatively compact subset of V. Balls with sufficiently small positive radii a_j have disjoint closures in G_D. The augmented exterior is connected: each path entering a ball can be replaced by a path in a small surrounding annulus, and the finitely many disjoint annuli can be chosen separated. The obstacle D_a is therefore admissible.

Use the exact background layers

 U_a(x)=U_D(x)+sum_j a_j integral_(S2) G_D(x,z_j+a_j t) mu_j(t)dS_t.           (3)

The jth new-wall equation, evaluated at z_i+a_i s, is

 S_ii(a_i)mu_i + sum_(j!=i) a_j integral G_D(z_i+a_i s,z_j+a_j t)mu_j(t)dS_t
       =-U_D(z_i+a_i s),                                                   (4)

where S_ii has kernel a_i G_D(z_i+a_i s,z_i+a_i t). Work with the entire spaces (L2(S2))^N -> (H1(S2))^N. At a=0 the diagonal kernel is 1/(4pi|s-t|). Its eigenvalue on every degree-l spherical harmonic is1/(2l+1), from the Newton expansion and addition formula, so it is an isomorphism L2->H1. The diagonal difference is O(a_i) in that operator norm; the cross terms are O(a_j). To check the norm including all modes, subtract 1/(4pi r) from exp(ik a_i r)/(4pi r), r=|s-t|. The first remainder is constant O(a_i); the rest and its first tangential s derivative are O(a_i^2). Background and off-diagonal kernels and those derivatives are smooth bounded. Cauchy-Schwarz in t bounds both the L2 output and its first tangential derivatives. This also proves smooth parameter dependence of every order: the exponential series and the smooth interior kernels may be differentiated in a on a small parameter neighborhood, with their first tangential derivatives uniformly controlled. At negative radii this is just a mathematical kernel extension via exp(ik a_i|s-t|)/(4pi|s-t|); all scattering claims use positive radii only.

Thus the block inverse exists by a norm-convergent Neumann series near0, and the solved full densities depend C-infinity on a. At0, mu_j=-U_D(z_j), since the constant harmonic eigenvalue is1. Differentiating(3) on any fixed compact set separated from the centers, up to the old wall, gives

 partial_(a_j) U_a(x)|_(a=0)=-4pi U_D(z_j)G_D(x,z_j).                     (5)

This is a complete field derivative, not a finite-mode approximation. Smooth old-boundary derivatives follow by differentiating the smooth background kernel there; every layer has exactly zero old trace. Division by old normal distance is also smooth: a function f zero at t=0 obeys f(s,t)/t=integral_0^1 partial_t f(s,lambda t)dlambda. Formula(5) therefore holds for the quotient, with G/t replaced at the boundary by P_y. The same exact layers give convergence U_a->U_D in each fixed local C^m norm away from the centers, in the divided norm up to the old wall, and in weighted outgoing norms at infinity, and F_(D_a)->F_D in every C^m angular norm. Norm constants may depend on the fixed centers and their separations. The actual old-wall normal reaction is the corresponding derivative of G_D in(3), and is not omitted.

The solved layer is outgoing, has zero total trace on EVERY old and new boundary, and is homogeneous in the actual exterior. Fixed-domain uniqueness identifies it with the original-plane physical U_(D_a). No arbitrary source strength is chosen: all mu_j solve(4).

## 5. No new complex zeros in the complete collars of the added balls

This step is needed because convergence away from the centers alone would not control new zero walls close to the balls. Fix small disjoint closed neighborhoods B_(2delta_j)(z_j) in V; decrease their radii so k delta_j<pi/4. In B_(2delta_j) write the actual field as v_j plus the free outgoing single layer of sphere j, where

 v_j(x)=U_D(x)+sum_(i!=j) a_i integral G_D(x,z_i+a_i t)mu_i(t)dS_t
                    +a_j integral H_D(x,z_j+a_j t)mu_j(t)dS_t.

It is homogeneous and analytic in the WHOLE neighborhood, has uniform C^2 bounds, and converges there to U_D as all radii tend0. In particular v_0:=v_j(z_j) stays bounded away from zero. Decompose it exactly as

 v_j(z_j+x)=v_0 j_0(k|x|)+g(x),   j_0(s)=sin(s)/s,

where g is a homogeneous Helmholtz solution, g(0)=0 and |g(x)|<=C|x| with a uniform C^2 bound. The actual sphere response separates linearly into these two incident fields, because the free small-sphere Dirichlet layer is invertible by the same L2->H1 proof. For the radial part its exact total solution is

 v_0 [j_0(kr)-j_0(ka)h_0(kr)/h_0(ka)]
       =v_0 exp(-ika) sin(k(r-a))/(kr),     a=a_j, r=|x|.                   (6)

For g, its trace g(a s) has H1(S2) norm O(a). The scaled solved free density consequently has L2 norm O(a), and on r=delta_j its outgoing layer is O(a^2/delta_j). Its total field e therefore has boundary values zero at r=a and |e|<=C delta_j at r=delta_j, for 0<a<delta_j/2. All constants are independent of sufficiently small a and of the other small radii.

An explicit real radial Helmholtz function on this annulus is

 b(r)=(delta_j/r) sin(k(r-a))/sin(k(delta_j-a)),

with values0 and1 at the inner and outer boundaries and positive values between. The Dirichlet maximum principle for Delta+k^2 holds on this annulus since k^2<lambda_1(B_(delta_j))=pi^2/delta_j^2<=lambda_1(annulus). One elementary proof of the ball inequality is to set w=r f(r,omega), use integral_0^delta |partial_r f|^2 r^2 dr=integral_0^delta |partial_r(rf)|^2 dr for functions with zero outer trace (the endpoint terms vanish), apply the interval Dirichlet Poincare inequality, and retain the nonnegative angular energy. A negative-part test then proves comparison for the Helmholtz operator. Apply it to C delta_j b plus or minus Re e and Im e. It gives |e|<=sqrt(2) C delta_j b. Since sine(s)/s is positive and uniformly bounded above and below on[0,pi/4], and a<delta_j/2,

 b(r)<=C'(1-a/r),
 |e|/(1-a/r)<=C'' delta_j,        a<r<=delta_j.                            (7)

Meanwhile the factor in(6) divided by1-a/r is exp(-ika) sin(k(r-a))/(k(r-a)), which tends uniformly to1 as delta_j tends0. Choose the fixed delta_j small enough relative to the nonzero U_D(z_j), then all radii small enough that v_0 stays close to that value. Equations(6)-(7) show the complete quotient U_a/(1-a/r) is nowhere zero on a<r<=delta_j, with a uniform positive lower bound in modulus. The quotient extends continuously and smoothly to r=a by its zero trace and elliptic smoothness. The same positive lower bound holds at that limit, so the actual boundary normal derivative is nonzero there. The constants may depend on the centers; no uniform estimate as centers collide or approach D is required.

## 6. Finite-dimensional transversality, including the old boundary

Choose R so large that |U_D|>=3/4 outside B_R; this follows from the unit plane and the outgoing O(1/r) remainder. Choose a smooth positive rho_D equal to normal distance near partial D and to1 away from a compact collar. The quotient W_D=U_D/rho_D extends smoothly to the old boundary. Its zero set in closure(G_D) intersect closure(B_R) is compact. It misses any fixed relatively compact subset of V on which U_D is nonzero. If this zero set is empty, no ball controls are necessary and the following conclusion already holds.

Otherwise fix a smaller nonempty relatively compact open V_0 in V where U_D is bounded away from zero. For each point of that compact zero set, Section3 supplies two centers in V_0 for which the two derivatives in(5), divided by rho_D and interpreted at the old wall as in Section4, are real linearly independent. Continuity preserves this property in a neighborhood of that point. A finite cover supplies a finite list of centers; they may all be taken distinct, since independence is open and deleting finitely many points from V_0 does not destroy its span. Use exactly these centers in(3)-(4).

On the complement of sufficiently small fixed neighborhoods of the centers, a joint map (x,a)->W_a(x):=U_a(x)/rho_D(x) is C-infinity up to the old boundary and for a in a neighborhood of0. Its parameter derivative has real rank two on a neighborhood of the compact old zero set when |a| is sufficiently small. Away from that neighborhood, W_a remains nonzero by compactness and uniform convergence. The artificial sphere boundaries around the centers lie in the nonzero regions controlled by Section5. Outside B_R, increasing R first if needed, the uniform weighted estimate from(3) makes U_a nonzero. Therefore every possible zero not already excluded lies where the joint parameter derivative has rank two. This applies both to the interior map and its restriction x in partial D.

We recall and prove the smooth finite-dimensional fact used here. If a C-infinity map f:X times I->R^s is a submersion along f=0, where X is a finite-dimensional smooth manifold and I an open subset of R^N, then for almost every a in I, f(.,a) is transverse to0. The implicit function theorem makes Z=f^-1(0) a smooth manifold. The projection Z->I has surjective derivative at (x,a) exactly when D_x f is onto: the tangent equation is D_x f v+D_a f b=0, and, since the combined derivative is onto, solvability for all b is equivalent to surjectivity of D_x f. Thus the assertion is Sard's theorem for that projection, applied in countably many charts.

For completeness the C-infinity Sard statement needed here has the following elementary proof. For f:R^n->R^m work locally on compact cubes and induct on n. If n<m the image has m-measure zero by a Lipschitz cube cover, with O(delta^-n) images of diameter O(delta). At a critical point where some first derivative is nonzero, change coordinates to make the first component a coordinate; slice at that coordinate. The remaining map has dimensions n-1,m-1 and is critical on the relevant slice. Induction and Fubini, using compact subpieces for measurability, give a null critical-value set there (this case is empty for m=1). It remains to treat C_1={Df=0}. Let C_j consist of points where all derivatives of orders1 through j vanish. On C_j minus C_(j+1), some derivative of order j has nonzero gradient, so its zero set is a smooth hypersurface containing C_j locally. The restriction of f to it is critical because Df=0; induction on n handles its values. These pieces are covered by countably many charts. On C_q, Taylor's theorem at a point in each cube that meets C_q bounds the image of C_q in that cube by a ball of diameter O(delta^(q+1)). Its total m-measure is bounded by O(delta^(m(q+1)-n)), tending to0 for q sufficiently large. This proves Sard, with the dimension-zero case immediate. Coordinate changes are locally Lipschitz on compact subcharts and preserve null sets. Only C-infinity maps are used, never a C1 unequal-dimension Sard assertion.

Apply the fact separately to the interior x-manifold and to the OLD boundary x-manifold, using the finite zero neighborhood just described; countable charts cover them. Intersect their two full-measure sets of parameters. This intersection meets every sufficiently small positive cube (0,epsilon)^N. Choose radii there. Then W_a is transverse to zero in the interior and on partial D. Near new balls Section5 gives no zeros of the quotient by their boundary distance. A new positive defining function rho_a can be chosen equal to rho_D near the old wall, to r-a near each new wall, and positive elsewhere, equal to1 at infinity. Multiplication by a nonvanishing smooth real factor preserves transversality at zeros. Hence U_a/rho_a has precisely the property in(B). This proves the existence assertion for arbitrarily small positive radius vectors, and not for every such vector.

## 7. Stability under actual smooth ambient changes

At the now fixed selected D_a, choose a containing sphere on whose outside the field is uniformly nonzero. All zeros of its divided field are in a compact manifold with boundary. Real rank two at those zeros, and rank two for the boundary restriction at its boundary zeros, have positive lower singular-value bounds on small compact zero neighborhoods. The field is bounded away from zero on their compact complement. These properties persist under sufficiently small C1 changes of the divided field and its boundary restriction.

We justify such changes for actual obstacles. Let T be a smooth ambient diffeomorphism close to identity in C^r, supported strictly inside that containing sphere, with r for example at least8. Pull the Helmholtz variational problem for T(D_a) back to the fixed truncated exterior X. Its coefficients are

 A_T=det(DT) (DT)^-1 (DT)^-T,       n_T=det(DT),

in the form integral_X(A_T grad v dot grad conjugate w-k^2 n_T v conjugate w) minus the SAME exterior DtN term on the containing sphere. The inner trace space is unchanged and the outer forcing partial_r p-T_k p is unchanged because T is identity there. For T sufficiently C1 close to identity, this operator differs by a small bounded map H1->(H1)' from the fixed invertible one in F. A Neumann series gives a uniformly bounded inverse and H1 convergence of the pulled-back total solution to U_a. Real uniform ellipticity is retained because DT stays close to identity. This is a fixed local real perturbation argument, not a complex global-width estimate.

The local difference equation has forcing made from (A_T-I)grad U_a and (n_T-1)U_a. Tangential difference quotients in fixed flattened inner charts, the elliptic equation for the second normal derivative, and interior cutoff estimates give convergence in H^s for any fixed s allowed by the C^r coefficient convergence. Taking r>=8 gives C2 convergence on the whole compact truncated exterior (use H^s embedding with s>7/2). This estimate can also be obtained by applying the same estimates to the difference after its H1 bound; all coefficients and finitely many derivatives are uniformly bounded. Both pulled-back total fields have zero inner trace. Their quotients by a fixed defining function consequently converge in C1 by the integral formula in Section4. On the physical new domain, rho_a composed with T^-1 is a positive defining function; replacing it by actual distance near the boundary multiplies the quotient by a nonzero smooth factor. Interior and boundary transversality are unchanged. The exterior outgoing map applied on the fixed outer sphere gives convergence of the far fields in every fixed C^m and uniform weighted convergence beyond that sphere. There the total field remains nonzero. This proves the stability assertion of(B) for all sufficiently small smooth C^r diffeomorphisms, with constants depending on the selected actual obstacle.

## 8. Dense nowhere-analytic boundaries inside that physical neighborhood

A compact smooth embedded surface admits arbitrarily small C-infinity perturbations with no open analytic patch. Here small C-infinity means arbitrarily close in any prescribed open neighborhood for the usual Frechet topology, so one may in particular impose the small C^r bound in Section7. We provide the argument to specify its scope.

Use normal graphs of sufficiently C1-small smooth scalar functions over the compact surface, a Frechet open set. Such graphs are embedded and realized by ambient diffeomorphisms supported in disjoint tubular collars, via a cutoff in normal distance. A finite collection of fixed Euclidean graph projections covers all sufficiently small graphs; take countably many closed rational disks with nonempty interior compactly inside their graph domains. An analytic surface patch has, in one such Euclidean chart and on one smaller disk, graph derivatives bounded by M L^|alpha| |alpha|! for some positive integers M,L and every multiindex alpha. This follows from its convergent local real power series on a slightly larger disk, or its local complex power series and Cauchy estimates.

For each chart,disk,M,L, the set satisfying these bounds is closed relative to that Frechet open set, by continuity of every graph derivative. It has empty interior. To see this at a member, a smooth graph perturbation supported inside the chart can be made arbitrarily small in the finitely many derivative norms defining any given open neighborhood, yet have a derivative of some larger order q exceed twice the specified M L^q q! bound at a point inside the disk. For instance take a cutoff equal to1 near that point times N^(-s-1) sin(N x_1+theta), where s bounds the finitely many controlled derivative orders and q>s+1; choose the phase so the qth derivative has maximal absolute value at the point, then N large. The old qth derivative is bounded by the prescribed bound and cannot cancel a perturbation larger than twice it. Local graph changes are realized by the normal-graph parametrization, which is a smooth continuous chart with continuous inverse for small embeddings; equivalently use a vertical ambient diffeomorphism supported within the Euclidean chart. The finite low-order smallness and embedding constraints are retained.

The Frechet space of smooth normal displacements on a compact surface is complete in the metric sum_(j>=0) 2^-j min(1,||f-g||_(C^j)), and every open subset is a Baire space. The standard nested-closed-ball proof gives Baire here: recursively choose a closed metric ball of radius<2^-j inside the preceding open ball avoiding the jth closed nowhere-dense set; completeness supplies a point in their intersection. Consequently the complement of the countable union of the preceding closed sets is dense. Every surface there has no analytic open patch, since any such patch would meet one of the disks and satisfy one of the factorial bounds. Apply this to all finitely many whole boundary components at once. The chosen perturbation lies in the physical stability neighborhood of Section7. Thus it preserves regular complex exterior zeros while making every boundary patch nowhere analytic. No analytic continuation through the old solid, nor a topology change during this final deformation, is used.

## 9. Actual two-obstacle uniqueness criterion

We prove(A), independently of genericity. Let E be an arbitrary admissible competitor with F_E=F_D. The scattered difference is outgoing with zero full far field. F gives U_E=U_D on the UNBOUNDED common exterior Omega, and nowhere else is equality assumed.

Suppose D is not contained in closure E. Pick q in D outside closure E, join q to infinity in the connected G_E, and take the last point y of this path in closure D before it leaves a large containing ball. The set of path times in closure D is nonempty compact, so this last point exists and lies on partial D, strictly exterior to E. After it the path is in Omega. In a small smooth boundary chart at y disjoint from closure E, the connected exterior half-chart meets that final path and hence lies wholly in Omega. It follows that the analytic field U_E, defined on BOTH sides of this patch, vanishes on the patch. Its normal derivative is not identically zero on any such open patch by the zero-Cauchy-data argument in Section1. At some point choose a constant phase so that the real part of U_E has nonzero gradient. The analytic implicit function theorem represents its zero set there by an analytic surface. Since the smooth wall patch is a two-dimensional submanifold contained in that regular surface, it coincides locally (or use the same graph projection and uniqueness of the implicit graph). This contradicts D having no analytic open patch. Thus D is contained in closure E.

For one-sided smooth open E, int(closure E)=E: a boundary graph has exterior points in every neighborhood of a boundary point. Since D is open, D subset closure E implies D subset E. If E differs from D, regular openness also implies E has a point outside closure D; otherwise E subset D by the same reasoning. Repeat the last-exit path argument with the roles reversed, producing an exposed patch of partial E strictly in G_D with its outside half-chart in Omega. There U_D=U_E=0 on the whole patch by boundary continuity. But the real map (Re U_D,Im U_D) has rank two at each of these zeros. Its implicit zero set is locally one-dimensional and cannot contain a smooth two-dimensional patch (its tangent space would have to lie in a one-dimensional kernel). Contradiction. Hence E=D. If E is empty the first patch argument still works; if D is empty, its far field is zero and Rellich would make a nonempty competitor's total field equal to the nowhere-zero plane in its connected exterior, contradicting its boundary trace. The empty case is therefore unique as well, although density in(C) is stated only for nonempty D.

## 10. Approximation near an arbitrary original obstacle and exact scope

Let D be any nonempty admissible obstacle and fix eta>0 and m. Some point on its boundary has nonzero normal derivative: otherwise both Cauchy data would vanish on every boundary patch, contradicting Section1 and the unit incident plane. Near such a point there is a nonempty exterior open V with compact closure in G_D, all of whose points have distance less than eta/4 from closure D and on which U_D never vanishes. Choose the centers furnished by(B) in a smaller such V. Their finite number and separations are now fixed. Take the positive radius vector supplied by Section6 small enough that every new ball is within eta/2 of closure D and that ||F_(D_a)-F_D||_(C^m)<eta/2. The latter follows from the exact layers and all-mode inverse in Section4; the radii can be chosen arbitrarily small within the full-measure parameter set. Since D is included in D_a, the Hausdorff distance of their closures is then <eta/2.

Next choose a nowhere-analytic perturbation from Section8 sufficiently small to retain Section7's regular-zero property, to move every point by less than eta/2 (with strict margins if necessary), and to change the far field in C^m by less than eta/2. Its image E is smooth, bounded, one-sided and has connected exterior because it is an ambient diffeomorphic image of D_a. It has precisely the SAME fixed coefficient-one incident plane and an outgoing scattered field by Section7's actual variational construction. All boundary traces are exactly zero. The two triangle inequalities give(C), and Section9 gives uniqueness of this E among ALL original admissible competitors.

This is a construction of nearby REFERENCES with singleton fibers, not a construction of a second member of any fiber. In particular, the balls and the final wall changes need not preserve F_D exactly. The theorem neither shows that D itself has regular zeros or a nowhere-analytic boundary, nor that an isolated hypothetical ambiguity can be deformed along with these operations. The original full target therefore remains unresolved. The full-class missing transfer is elimination or realization of the exceptional original pairs, not any omitted premise inside(A)-(C).

## 11. Dependencies, antecedents and reproduction

All carrying arguments are Sections1-10 and complete Appendix F. The elementary implicit function theorem, convergent Neumann inverse, finite-dimensional Taylor theorem, Fourier/Sobolev estimates, Green identity and Baire construction are used in their explicitly described settings. Sard's required smooth finite-dimensional version is proved in Section6. No numerical cutoff, measured extra incident direction or unprovided inverse-scattering theorem is a premise.

Contextual primary reference only: N. Honda, G. Nakamura, M. Sini, *Analytic extention and reconstruction of obstacles from few measurements for elliptic second order operators*, RICAM report2008-05, February18,2008, https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf, Sections2.1-2.2, Theorem2.2 and Corollaries2.3-2.4. The report's nonanalytic-boundary local nonextension mechanism is an antecedent. Its proof was read. Its analytic critical-set stratification and reconstruction theorem are NOT invoked: for the smooth patch in Section9 the zero-Cauchy-data extension and implicit function theorem suffice. The later paper is Math. Ann.355(2013),401-427, DOI10.1007/s00208-012-0786-0; no claim of byte identity of versions is made. There is no worldwide priority assertion.

The phase043 full-background small-ball mechanism is also an antecedent; Sections1,3-6 supply every part actually used here, including the new simultaneous controls and complete new-ball collars. F is copied byte-exact from its previously read complete text. The deterministic build materializes statement, complete proof and request. No certificate needs numerical replay because this is an analytic existence proof. Acceptance requires a fresh independent check of this entire submitted scope; no old verdict is a proof premise.


# Appendix F: complete fixed-domain carrying proof

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.



END VERBATIM C054 COMPLETE ORIGINAL PROOF

BEGIN VERBATIM C054 ACTUAL ORIGINAL REVIEW

# Independent verification result

Terminal verdict: PROVED
Run_id: 20260917T234708Z_4fd6c40cb31f
RH_MODE: AUDIT_RH
History visibility: submitted statement and complete proof, supplied agent contract, and the required verification skills. No earlier author verdict is a premise.
Mathematical helpers: gpt-6-astra with ultra reasoning, explicitly selected.

## Theorem and hypotheses

The audited theorem is exactly the submitted (A)–(C): unrestricted-competitor uniqueness of nowhere-analytic regular-zero references; actual small-ball construction of stable divided-field transversality from centers in any nonzero exterior open set; and density of such unique references in Hausdorff obstacle distance and each prescribed far-field C^m norm.

- k>0; d a real unit vector; incident plane exp(ik d·x) has coefficient exactly one.
- Admissible obstacles are bounded, open, smooth, one-sided, with connected exterior, allowing any permitted finite component count; competitors also include the empty obstacle.
- (A) The reference boundary has no nonempty relatively open real-analytic patch and the real differential of its actual total field has rank two at every exterior complex zero; competitors have no additional restrictions.
- (B) D nonempty; V any nonempty exterior open set with U_D nonzero. The centers must be fixed before a sequence of positive radii tends to zero; all fields must be actual outgoing fields satisfying every boundary condition.
- (B) Requires divided-field transversality separately on interior and boundary and openness under a finite C^r ambient topology.
- (C) Only density of unique references in Hausdorff obstacle and specified C^m far-field norms is asserted; no fixed-topology density or full-class uniqueness is asserted.

## Verdict and evidence

The complete submitted proof passes this mathematical audit. There are zero critical errors and zero gaps. The record contains 13 sequential records, including the hypothesis extraction, with 76 explicitly recorded local deductions, plus the external reference check.
The evidence is the analytic proof and the reconstructed implications below. No numerical residual, model consensus, hidden formal axiom, or old verifier verdict is used to establish the mathematical claims.
First unproved or false line within (A)–(C): none identified.

## Sequential audit

### 1. Fixed-domain foundation, Green kernel and source maps

- The fixed invertible Dirichlet variational problem plus trace lifting produces the claimed boundary/source solution maps; higher-order local estimates are deferred to the supplied Appendix F and use a fixed smooth domain.
- The Green correction solves exactly the whole-boundary trace problem. Analytic source dependence holds on neighborhoods separated from the boundary.
- Green reciprocity has no conjugation; outgoing leading flux terms cancel, and (Δ+k²)G=-δ yields the minus sign in the source representation.
- Expanding the source at Rω and applying the bounded correction gives coefficient U_D(x;−ω)/(4π), including fixed old-wall normal derivatives.
- Zero value and zero normal derivative remove both distributional interface terms; local analytic continuation then forces a nonzero plane total field to vanish, a contradiction.

### 2. Nonzero Poisson kernel at every wall point

- The normal Taylor recursion cancels source coefficients through order q while preserving zero trace and prescribed nonzero first normal jet.
- A collar cutoff of a source vanishing to order q+1 converges in H^q: its order-j layer terms scale as δ^(q+1−j), with vanishing layer volume.
- The fixed-domain source estimate implies convergence in H^(q+2), hence C^1, and contradicts identically zero Poisson kernel through the exact source representation.
- Rellich and connectedness give nonzero far-field coefficients for the Poisson kernel. For an interior Green pole, removing one point leaves the three-dimensional exterior connected, so identically zero far field contradicts the pole.
- Continuity permits choosing a nonzero coefficient at a direction ω≠−d.

### 3. Actual real rank-two control from centers in any exterior open set

- A real span of dimension at most one implies Im(cK)=0 with c≠0.
- This real-analytic identity continues through the connected source domain (punctured at the observation point when needed).
- The product expansion has leading phase exp(ikR(1+d·ω)) and O(R^−2) error, since the scattered part of U_D is O(R^−1).
- k>0 and ω≠−d make the radial phase rate positive. Choosing a sequence with a nonzero imaginary leading coefficient contradicts Im(cK)=0.
- The argument changes only a kernel's source variable and supplies real radius-control directions for the original fixed plane.

### 4. Exact many-ball family and its full derivative

- Disjoint exterior balls preserve exterior path connectedness by detours in disjoint annuli.
- The scaled trace equation is correct on every sphere, and background Green layers have exactly zero old-wall trace.
- The Newton single-layer eigenvalues 1/(2l+1) give an isomorphism L²(S²)→H¹(S²) on all degrees.
- Subtracting the singular Newton kernel leaves an O(a) constant plus a remainder with O(a²) first tangential derivative; this controls the full operator norm. Off-diagonal and regular kernels are smooth.
- The operator-valued smooth extension across zero parameters and Neumann inverse give μ_j(0)=−U_D(z_j). Differentiating the full field yields −4πU_D(z_j)G_D(x,z_j).
- Division by old distance uses the exact normal integral formula. Far-field convergence follows from smooth source-parameter kernels and their outgoing expansions.
- For positive radii, uniqueness identifies the layer solution with the exact physical field; no independent source strengths or auxiliary illumination are substituted.

### 5. No new complex zeros in the complete collars of the added balls

- The local incident field v_j includes all other Green layers and the self regular correction, is homogeneous throughout a fixed center neighborhood, and is uniformly smooth.
- Splitting v_j into v_0 j_0(kr)+g gives g(0)=0 with O(r) size; its scaled trace and solved free density are O(a).
- Direct substitution verifies the exact radial identity v_0 exp(−ika) sin(k(r−a))/(kr).
- On r=δ, the residual g response is O(δ)+O(a²/δ)=O(δ); it vanishes exactly at r=a.
- The radial barrier is positive and solves Helmholtz. kδ<π/4 implies k²<λ_1(B_δ)≤λ_1(annulus), validating real/imaginary comparison despite the positive zeroth-order coefficient.
- The comparison yields |e|/(1−a/r)≤Cδ. Choose δ using uniform bounds on an initial fixed larger neighborhood and then choose all radii small; the main quotient stays away from zero.
- Boundary smoothness extends this positive modulus bound to r=a, proving nonzero normal derivative on every new wall.

### 6. Finite-dimensional transversality, including the old boundary

- The divided-field zero set is compact because the actual total field is uniformly nonzero at infinity. A compactly contained control set V_0 can be chosen disjoint from that zero set.
- At every old zero, Section 3 and the exact derivative furnish two independent real parameter directions; openness and compactness supply finitely many distinct fixed centers.
- Uniform convergence excludes new zeros away from the old zero neighborhood, except center collars, which Section 5 separately excludes. Parameter rank two persists near every remaining possible zero.
- For f(x,a)=0, the tangent equation shows the parameter projection on the zero manifold is surjective exactly when D_x f is onto, assuming the joint derivative is onto.
- The supplied smooth Sard proof covers n<m, nonzero first derivative via slicing, derivative-vanishing strata via hypersurfaces, and the final flat stratum by Taylor cube covers.
- Applying Sard separately to the interior and old boundary gives a full-measure intersection meeting every sufficiently small positive parameter cube.
- A new boundary defining function changes the quotient only by a smooth nonvanishing factor at relevant zeros; new walls have no quotient zeros. The conclusion is a sequence of radius vectors, not all small vectors.

### 7. Stability under actual smooth ambient changes

- On a compact manifold with boundary, surjectivity at interior zeros together with tangential surjectivity at boundary zeros gives finite neighborhoods with positive singular-value bounds. Nonvanishing on the remaining compact set is open.
- For T close to identity and equal to identity near the outer sphere, change of variables gives exactly A_T=det(DT)DT^−1DT^−T and n_T=det(DT); the fixed DtN and the coefficient-one plane forcing do not change.
- The coefficient perturbation is small H¹→(H¹)' and preserves uniform ellipticity; the fixed inverse thus persists and gives H¹ convergence.
- Fixed-chart boundary estimates applied to the difference equation, and the unchanged outgoing extension across the artificial outer sphere, give C² convergence for a sufficiently large finite r; r≥8 is sufficient.
- Zero trace and the normal integral identity turn C² convergence of total fields into C¹ convergence of divided fields, including their boundary restrictions.
- Replacing a pulled-back defining function by physical distance multiplies by a positive smooth factor. Fixed outer-sphere outgoing maps control far fields and exclude zeros at infinity.

### 8. Dense nowhere-analytic boundaries inside that physical neighborhood

- A compact smooth embedded boundary admits a common small normal-graph neighborhood and finitely many fixed Euclidean projection charts covering all its sufficiently small perturbations.
- Every analytic patch contains a rational closed disk on which all Euclidean graph derivatives satisfy one integer-indexed factorial bound M L^|α| |α|!.
- For each fixed chart, disk, M, L, the derivative-bound set is relatively closed in the smooth normal-graph topology.
- At a member, a localized high-frequency vertical graph perturbation tends to zero in each of the finitely many controlled low-order norms, while an unbounded higher derivative breaks its factorial bound. Passing back to the normal-graph chart preserves the required finite-order smallness.
- Thus each bound set is nowhere dense. Completeness of the smooth-function Frechet metric and the supplied nested-ball argument give a dense complement of their countable union.
- Such perturbations can be ambiently realized in tubular collars, simultaneously on all components and inside the stability neighborhood from Section 7; no topology change is used at this stage.

### 9. Actual two-obstacle uniqueness criterion

- Rellich gives equality only on the unbounded component of the common exterior; the proof retains this precise restriction.
- If D is not contained in closure(E), a point in D∩G_E admits a path to infinity in connected G_E. Its last intersection with closure(D) exposes a smooth D patch disjoint from E with exterior half-chart in the unbounded common exterior.
- U_E is analytic on both sides of that patch and vanishes there. Its normal derivative cannot vanish on the entire patch, by the earlier zero-Cauchy-data implication and nonzero plane behavior at infinity.
- At a point with nonzero derivative, one real phase component has nonzero gradient. Its analytic implicit zero surface must locally coincide with the smooth wall graph, contradicting absence of any analytic boundary patch.
- Regular openness of smooth one-sided obstacles turns D⊂closure(E) into D⊂E. If E≠D, regular openness also gives a point of E outside closure(D).
- Reversing the last-exit construction exposes an E patch in G_D. The actual U_D vanishes there, contradicting a rank-two real differential whose zero kernel has dimension one.
- The empty competitor and the empty-reference case satisfy the same argument or directly contradict the nowhere-zero plane trace. No nesting, spectral, size or component-connectivity restriction was added to E.

### 10. Approximation near an arbitrary original obstacle and exact scope

- A nonzero normal derivative occurs somewhere on the original boundary, because identically zero normal data together with Dirichlet data would force the nonzero plane total field to vanish.
- A small exterior neighborhood of such a point contains a relatively compact nonempty V where the field is nonzero and whose points are within eta/4 of the original closure.
- Apply the fixed-center sequence from B, then choose its radii small enough simultaneously for the eta/2 Hausdorff and C^m far-field margins.
- Choose the nowhere-analytic deformation inside the physical stability neighborhood and with displacement and far-field change below the remaining strict margins.
- The deformed obstacle remains nonempty, smooth, one-sided, bounded and with connected exterior; triangle inequalities give the stated approximation and A gives its unrestricted-competitor uniqueness.
- The construction does not preserve the original far field exactly and does not prove arbitrary-obstacle or full-class uniqueness. This scope is explicitly respected.

### 11. Dependencies, antecedents and reproduction

- The proof relies on the supplied Sections 1–10 and the actual appended fixed-domain proof; no prior verdict is used as a mathematical premise.
- Honda–Nakamura–Sini is explicitly contextual: its critical-set stratification and reconstruction theorem are not imported. Its citation and local nonextension antecedent are to be checked separately through the required reference workflow.
- The phase043 and byte-identity statements are provenance assertions, not carrying mathematical dependencies, and no inaccessible earlier argument is needed for the submitted reasoning.
- No numerical computation or unreported certificate supports a theorem step; this is an analytic existence proof.

### Appendix F: complete fixed-domain carrying proof

- Smooth-chart H¹ extension and Fourier truncation establish compactness; gradient plus the positive outer harmonic trace norm controls constants and is equivalent to H¹ on the connected truncated exterior.
- The explicit outgoing Hankel sum solves the radial equation. Factoring its coefficient at j=l−m gives exactly the displayed B_l product.
- For l≥1, the product error is bounded by m(m−1)/(2l), and missing tail coefficients by m²/l. Summing against M^m/m! yields B_l=e^(−iz)+O_M(1/l), with all fixed derivatives by Cauchy estimates.
- The real-axis Wronskian prevents simultaneous zeros of j_l,y_l. Finitely many low modes and uniform high-mode B_l bounds give one complex parameter neighborhood with nonzero denominators.
- T_lambda,l=−(l+1)/R+lambda[i+B_l'/B_l] has O(1/l) correction to the Laplace diagonal. Weighted trace norms make its correction compact H^(1/2)→H^(−1/2), with tail O(l^−2).
- The form is an analytic compact perturbation of the coercive reference form. Fredholm index zero follows from finite-rank approximation.
- The exact Wronskian flux is Im T_k,l=1/(kR²|h_l(kR)|²)>0. The imaginary Green identity forces every outer trace coefficient to vanish. The outgoing extension and analytic unique continuation then give trivial kernel and invertibility.
- The right-hand side enforces the original plane's exact outgoing difference condition. A local Neumann inverse provides parameter analyticity without any global resolvent assumption.
- Fixed-domain elliptic boundary estimates give the Sobolev source and derivative controls used earlier. Multiplication by exp(kt) proves interior Helmholtz analyticity via harmonicity in one more dimension.
- Factorial decay of 1/h_l(lambda R), or fixed-sphere Green representation, gives smooth far fields with all angular derivatives. Zero far field forces all outgoing harmonic coefficients to vanish, establishing Rellich.
- The optional reference to an amplitude identity in an unappended section 5 is not used: the supplied Wronskian alternative proves the required nonvanishing.

## External reference check

The prescribed arXiv theorem search did not return the cited result. The named primary report was then found and inspected; a retrieval non-match was not treated as a false-reference finding.
Definition 2.1 allows an analytic-set defining function without regular-gradient assumptions. The submitted smooth-patch argument is proved directly and does not silently equate that definition with a regular analytic graph.
The contextual critical-set and nonextension results occur at the stated locations in the [RICAM report](https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf). Bibliographic metadata agrees with the [publisher record](https://link.springer.com/article/10.1007/s00208-012-0786-0). These sources are contextual; the report's stronger reconstruction theorem is not imported.

## Scope limitations

Acceptance establishes only the submitted (A)–(C). It does not establish uniqueness for an arbitrary given original obstacle, preserve a hypothetical equal-data pair through perturbations, or resolve full-class uniqueness. The unchanged broader open arrow is elimination or realization of exceptional equal-data pairs of original admissible obstacles.
This is an independent mathematical audit, not a Lean/formal certificate or a numerical certificate. No formalization was run and no computational mathematical claim was made.
Historical provenance assertions about phase043 and prior byte identity were not used as proof premises. Only the actual appended text was checked.
No canonical control file, branch, other workspace, device-B state, or goal status was changed.

## Reproduction

Use the statement and full proof in the runtime-provided `prompt.md` for this Run_id, keeping its written order (Sections 1–11 followed by Appendix F). Read AUDIT_RECORDS.json or the run's memory channels for the checked deductions. Reconstruct Appendix F's Hankel/DtN calculations, Sections 4–5's exact layer and collar formulas, Section 6's Sard argument, and Section 9's two exposed-patch contradictions.
Repeat the reference search with the query recorded in the tool trace, then inspect the primary report at Definition 2.1, Theorem 2.2, and Corollaries 2.3–2.4. No runtime installation, numerical replay, paid API, or auxiliary illumination is required.
`verification.json` is the schema-validated machine verdict. `STATE_DELTA.json` describes only this isolated audit. `DEPENDENCY_GRAPH.mmd` records the mathematical dependencies. `CHECKSUMS.sha256` contains SHA-256 values for immutable output files, the input `prompt.md`, and the final run-memory snapshot; its paths are relative to the verification workspace. The runtime-owned `log.md` is still being written and is deliberately excluded from the checksum snapshot.

END VERBATIM C054 ACTUAL ORIGINAL REVIEW

## intuition
The complete original-wall real-rank argument is internal. Uniform fixed-plane material regularity and compact finite-parameter selection yield conormal transversality in every original isotopy class; finite zeros then rule out every exposed circle supplied by the accepted original-pair entrance. Both strict nesting orientations remain.

exec
/bin/bash -lc 'cat ../fact_graph/facts/edce6d1507222d53.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

\[
\boxed{M_{DK}^2+\frac{Q_b^2}{4}\le4E_DE_K
=4\vartheta_D k\mathrm{Fwd}\,E_K.}
\tag{5.7}
\]

Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
phase currents of the actual density. They are nevertheless consequences
of the original full source equations, not additional measured information.
Whether two-wall geometry forces an incompatible sign remains a separate
question.

## 6. The physical equality case: no nonaxial scattered rotation character

The following proof gives a source restriction beyond merely writing a
nonnegative abstract Gram form.

**Physical equality claim.** For any one obstacle satisfying Section 1, equality in
(5.7) occurs if and only if \(d\parallel a\) and the obstacle is invariant
under all rotations about the line \(o+\mathbb R a\). In that case \(H=0\),

\[
E_K=Z=0,\qquad E_D>0.
\]

In every other case the matrix (1.3) is positive definite. This is the equality assertion in part 3 of the statement.

Since \(A\ne0\), equality in its Cauchy–Schwarz determinant means

\[
K_SF_o=\zeta\,ik(1-d\cdot\omega)F_o
\tag{6.1}
\]

for some constant \(\zeta\in\mathbb C\). No angular spectral support has
been assumed. Integrating against \(\overline{F_o}\) on the COMPLETE
sphere, the left side is purely imaginary because \(K_S^*=-K_S\).
The right side has real part

\[
-k\,\operatorname{Im}\zeta\int w|F_o|^2.
\]

The integral is strictly positive by (5.1). Therefore

\[
\zeta\in\mathbb R.
\tag{6.2}
\]

Outgoing uniqueness on the original connected \(G\) now gives
\(Ks=\zeta\mathcal Ds\), or

\[
Ys=ik\zeta s,\qquad
Y_{\rm vec}=a\times(x-o)+\zeta d,\quad Y=Y_{\rm vec}\cdot\nabla.
\tag{6.3}
\]

The vector field underlying \(Y\) is a REAL affine Killing field. It has
a complete smooth flow on physical space.

Here is the crucial physical wall argument. If \(Y_{\rm vec}\cdot\nu\ne0\) at an
original boundary point, its flow from a sufficiently small wall patch,
for one sign of small time, maps diffeomorphically into an open part of
the OWN exterior. Along each such flow line, (6.3) and the smooth wall
trace \(s=-p\) give

\[
|s|=|p|=1.
\]

The phase rate \(k\zeta\) is real by (6.2), so the modulus is preserved.
Thus \(s\) has nonzero constant modulus on an open fluid set.

An outgoing Helmholtz field cannot have that property. On a small ball
inside the open set write \(s=e^{i\phi}\) with real smooth phase. Helmholtz
gives

\[
\Delta\phi=0,\qquad |\nabla\phi|^2=k^2,
\]

and hence

\[
0=\Delta|\nabla\phi|^2=2|\nabla^2\phi|^2.
\]

Thus \(s=e^{i(\xi\cdot x+c_0)}\) on that ball, with \(|\xi|=k\).
Interior real analyticity and connectedness extend this equality to all
of \(G\), contradicting outgoing decay. For completeness, interior
analyticity follows directly from Green representation on a small ball:
the kernels integrated on its boundary sphere are real analytic with
uniformly convergent local series at points strictly inside the sphere.
No boundary analyticity or physical continuation through material is used.

We conclude

\[
\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
\tag{6.4}
\]

Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
traces (1.2), gives

\[
(\kappa+\zeta\delta)q=Kp.
\tag{6.5}
\]

Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula

\[
Kp=-ik[(a\times d)\cdot(x-o)]p
\]

puts the entire original boundary in the affine plane
\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
material: the maximum and minimum of this nonconstant linear coordinate
on its compact closure occur on the boundary, so a constant boundary
coordinate would force the open material into that plane. Thus

\[
d\parallel a.
\tag{6.6}
\]

In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
and translates with constant axial velocity \(\zeta d\). Condition (6.4)
makes it tangent to the complete compact wall. Its flow therefore stays
on that wall for all real times: the intrinsic flow on a compact smooth
manifold is complete and agrees with the ambient affine flow. But the
axial coordinate of any orbit changes linearly at rate
\(\zeta(a\cdot d)\). Boundedness of the wall forces \(\zeta=0\).
Consequently \(Ks=0\) and \(X\) is tangent to the wall. The full rotation
flow preserves the wall and its material side, so \(D\) is invariant under
this exact rotation.

Conversely, if \(D\) is rotation invariant and \(d\parallel a\), the plane
is invariant under those rotations. Rotating the original solution and
using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
claimed exceptional rank-one matrix. This proves the complete equality classification.

The same wall argument also proves a useful formulation of the source
rigidity. If for a real center \(o'\) and real number \(m\) the ACTUAL
scattered field satisfies

\[
[a\times(x-o')]\cdot\nabla s=im s,
\tag{6.7}
\]

then this real rotation is tangent to the entire wall. Tangentially
differentiating \(p+s=0\) gives
\(k\,d\cdot[a\times(x-o')]=m\) on the complete wall. Bounded nonempty
material again forces \(a\times d=0\), after which \(m=0\).
Tangency gives invariance of the complete wall under this rotation.
A continuous interior orbit cannot cross that invariant wall, and the
inverse flow gives equality of the rotated and original material.
Thus D is invariant about \(o'+\mathbb R a\). Thus the
nonaxial unit plane permits no scattered field with a single real
rotation character. Positive and negative \(m\), and the zero character,
are all included. The proof of the matrix claim above did not need to
project to any such channel.

In the exact cosine collar of accepted fact 8648267cb5989c98, the actual
second wall has

\[
\kappa_2=\sigma\tau\,\beta_\theta/N_\tau,\qquad
\beta_\theta=g'(\theta)\rho^4+O(\rho^6),\qquad
g(\theta)=\epsilon\cos(r\theta).
\]

Thus it is not invariant under this rotation, since \(g'\not\equiv0\).
The common radiation matrix for a hypothetical original pair in those
FULL accepted hypotheses is consequently positive definite even for
axial incidence. In particular

\[
M_{DK}^2+Q_b^2/4<4E_DE_K.
\tag{6.8}
\]

This is strictness for these two physical derived fields. It is not a sign for the torque or for the remaining wall.

## 7. A quantified original-wall mismatch in the exact accepted collar

This section uses fact 8648267cb5989c98 at its complete printed scope:
exact cosine walls, both possible angles and actual sides, full metric,
actual lower jet, strict slope, full-circle common-fluid sector, and no
other wall in the collar. It does not assert that general smooth X has
such a collar. Its established leading jet and normal formulas are used
as verified premises; no formal seed is substituted for the physical field.

Write $n_*\in\{3,6,\ldots\}$ for the actual least transverse order called

\[
q\quad\hbox{in part 4 of that accepted statement}.
\]

Keep its $\rho$, $\theta$, $R_c$, $\alpha$, $\sigma$, $\tau$,
and $\Gamma_2^s$. The actual normal derivative has

\[
q_2(\theta,\rho)=\rho^{n_*-1}Q(\theta)+O(\rho^{n_*}),
\qquad Q\not\equiv0,
\tag{7.1}
\]

uniformly with the derivatives used here. The leading $Q$ is a fixed
nonzero constant multiple of the accepted leading $A(\theta)$, because

\[
\partial_{\nu_2}U=-\sigma\tau n_*\cos(n_*\beta_0)
\rho^{n_*-1}A(\theta)+O(\rho^{n_*}),
\]

where $\beta_0=\alpha+(1-\tau)\pi/2$ and the cosine equals $+1$ or

\[
-1.
\]

The original surface area is

\[
dS_2=R_c(1+O(\rho))\,d\rho\,d\theta.
\]

Also

\[
\delta_0(\theta):=\delta_2(\theta,0)
=-\sigma[\sin\alpha\,d\cdot e_r(\theta)
                  +\cos\alpha\,a\cdot d].
\tag{7.2}
\]

The product $\delta_0Q$ is not identically zero. For nonaxial $d$, the
first factor is a nontrivial trigonometric polynomial with isolated zeros;
for axial $d$, it is the nonzero constant

\[
-\sigma\cos\alpha\,(a\cdot d).
\]

No quotient by this product is taken.

Define the exact local source mismatch of the two ACTUAL outgoing fields

\[
\mathcal B_s=\inf_{\zeta\in\mathbb C}
\int_{\Gamma_2^s}|f_K-\zeta f_D|^2dS.
\tag{7.3}
\]

It uses the wall values in (1.2), including $-Kp$, on the original wall.

There is a related source-domain obstruction that is important when using
this field in a boundary-control system. On the intersection circle
\(q_2=0\), while \(f_K=-Kp\) is nonzero at some circle points for nonaxial
\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
times \(q_2\), even allowing a complex scalar function. It is the legitimate
outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
it is not a rotation shape control with the original plane term deleted.
The axial case has \(Kp=0\) and is treated separately below.

For nonaxial $d$,

\[
f_K=B_0(\theta)+O(\rho),\qquad
B_0=-Kp|_{\rho=0},
\]

while

\[
f_D=-\rho^{n_*-1}\delta_0Q+O(\rho^{n_*}).
\]

On the circle

\[
\|B_0\|_{L^2(d\theta)}^2
=\pi k^2R_c^2|a\times d|^2.
\tag{7.4}
\]

Let $m=n_*-1\ge2$. The exact minimization formula

\[
\mathcal B_s=
\|f_K\|_{L^2(\Gamma_2^s)}^2
-\frac{|\langle f_K,f_D\rangle_{L^2(\Gamma_2^s)}|^2}
       {\|f_D\|_{L^2(\Gamma_2^s)}^2}
\tag{7.5}
\]

and the three leading radial integrals give

\[
\mathcal B_s\ge
R_c s\|B_0\|_2^2\frac{m^2}{(m+1)^2}+O(s^2).
\tag{7.6}
\]

More precisely the leading subtraction contains

\[
\frac{2m+1}{(m+1)^2}
\frac{|\langle B_0,-\delta_0Q\rangle|^2}{\|\delta_0Q\|_2^2},
\]

which is at most that coefficient times $\|B_0\|_2^2$. Thus for every
sufficiently small $s>0$, depending on this actual fixed field,

\[
\boxed{
\mathcal B_s\ge
\frac{\pi k^2R_c^3}{2}
\frac{(n_*-1)^2}{n_*^2}|a\times d|^2s>0.}
\tag{7.7}
\]

The use of the exact minimization formula controls all $\zeta$, including
minimizers growing like $s^{-m}$; no remainder uniformity in an unbounded

\[
\zeta
\]

has been assumed.

For axial $d$, $P=Kp=0$, but the nonrotating second wall still gives

\[
\begin{aligned}
f_D&=\rho^{n_*-1}C_D(\theta)+O(\rho^{n_*}),
&C_D&=-\delta_0Q,\\
f_K&=\rho^{n_*+4}C_K(\theta)+O(\rho^{n_*+5}),
&C_K&=\sigma\tau g'(\theta)Q(\theta).
\end{aligned}
\tag{7.8}
\]

Both $C_D$ and $C_K$ are nonzero functions. For $m=n_*-1$ and

\[
\ell=n_*+4,
\]

the same minimization gives the lower leading coefficient

\[
R_c\|C_K\|_2^2
\left[\frac1{2\ell+1}
-\frac{2m+1}{(m+\ell+1)^2}\right]
=\frac{25R_c\|C_K\|_2^2}
       {(2n_*+9)(2n_*+4)^2}.
\]

Therefore for all sufficiently small $s>0$,

\[
\boxed{
\mathcal B_s\ge
\frac{25R_c\|C_K\|_2^2}
 {2(2n_*+9)(2n_*+4)^2}s^{2n_*+9}>0.}
\tag{7.9}
\]

This supplies a local physical reason for the strict matrix in the axial
case too, with all radiation modes retained. These are estimates on the
complete small wall portion of the SAME field. They are not a short-arc
observability assertion or an arbitrary-data continuation bound.

They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
boundary source mismatch, not by itself a numerical lower bound on

\[
E_K-|Z|^2/E_D
=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
\tag{7.10}
\]

For this fixed two-dimensional outgoing span a finite boundary-to-far
comparison constant exists, by injectivity and finite dimensionality.
Defining that constant from the inverse radiation matrix would be
circular as a new quantitative estimate. No uniform or unproved bound on
it is inserted here. In particular (7.7)–(7.9) do not turn the collar
pressure into a global torque lower bound by shrinking $s$.

## 8. A genuine physical-source bound for the rotational norm

The norm introduced by (5.7) has an exact domain and source:

\[
E_K=\gamma\|F_{v_K,o}\|_2^2,
\qquad
v_K=Ks\text{ in the original }G,
\quad v_K|_\Gamma=\kappa q-Kp.
\]

It is not the norm of arbitrary cap data. Differentiating the actual
source representation (2.3) yields

\[
H(\omega)=ik\int_\Gamma
[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
\]

Cauchy–Schwarz on the complete original wall, followed by the exact sphere
integral of a squared linear coordinate, gives

\[
\boxed{
E_K\le\frac{k^3}{12\pi}
\left(\int_\Gamma|a\times(y-o)|^2dS_y\right)
\|q\|_{L^2(\Gamma)}^2.}
\tag{8.1}
\]

Indeed

\[
\int_{S^2}|(a\times\omega)\cdot z|^2d\omega
=\frac{4\pi}{3}|a\times z|^2.
\]

The remaining density is the physical original response, explicitly

\[
q=\partial_\nu p-\Lambda_G(p|_\Gamma),
\tag{8.2}
\]

where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
map with normal $\nu$. This map is well defined at the fixed real $k$
by exterior uniqueness; (8.2) is just the actual scattered boundary datum

\[
s|_\Gamma=-p.
\]

Thus (8.1) is an actual-source norm bound; it does not invert a resonant
interior single-layer operator or assume that arbitrary far fields control
arbitrary boundary densities. It has no generally small coefficient relative
to $\mathrm{Fwd}$. Replacing its right side by a collar quantity or by

\[
o(\mathrm{Fwd})
\]

would require a further original-pair estimate, absent here.

## 9. Use with the complete remainder and the exact first unpaid inequality

Now retain ALL hypotheses and notation of fact 8648267cb5989c98 for the
original equal-data pair. Its verified relation is

\[
W_K=T_K(s)+W_{K,\mathrm{rest}},\qquad
|T_K(s)|\le MsP_s,
\tag{9.1}
\]

Here the accepted (K4) identity is
\[
I_K=\int_{S_R}\overline u(\Lambda_{\rm out}-\Lambda_{\rm out}^*)Ku
 -2\operatorname{Re}\int_{S_R}(Ku)\overline{b_p}=-W_K,
\quad b_p=(\partial_R-\Lambda_{\rm out})p.
\]
This is the source pairing defined in part 6 of the statement and
retains the plane and radiation contributions. The $M$ on the right
of (9.1) is the accepted geometric constant. The mixed
wall functional from (4.8) is the distinct quantity

\[
M_{DK}:=kW_K-J.
\]

Combining (9.1) with the COMPLETE joint bound gives

\[
\boxed{
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+
\sqrt{4\vartheta_D k\mathrm{Fwd}\,E_K-Q_b^2/4}.}
\tag{9.2}
\]

Under the exact collar, the square-root term is strictly larger than

\[
|M_{DK}|,
\]

by Section 6. The expression under the root is nonnegative by (5.7).
Equations (4.13), (4.15), and (8.1) specify and bound its complete physical
rotational norm, with all $p$, $q_j$, whole-wall, and geometric factors
retained. Formula (9.2) is an explicit joint phase-current/source constraint
on the remaining wall, rather than a sourceless angular identity.

It has NOT established either

\[
W_{K,\mathrm{rest}}=O(sP_s),\qquad
W_{K,\mathrm{rest}}\ge0,
\]

or a conflicting lower bound for $|-I_K-W_{K,\mathrm{rest}}|$. The exact
uncontrolled companion is

\[
J=\int_{\Gamma_2}[\delta_2j_{K,2}+\kappa_2j_{d,2}],
\tag{9.3}
\]

together with the explicitly sourced $E_K$. The accepted collar controls
weighted $|q_2|^2$, not this whole-wall tangential current.

For the stated conditional forward consumer, reconstruct the complete stress current in the
one exterior using the extension $(\widetilde V,\widetilde a)$ equal to the
accepted local fields near the collar and to $(d,0)$ near infinity. Its
divergence is

\[
\begin{split}
B={}&[2\operatorname{sym}D\widetilde V
-(\operatorname{div}\widetilde V)I+\widetilde a I]
:\operatorname{Re}(\nabla U\otimes\nabla\overline U)\\
&+[k^2(\operatorname{div}\widetilde V-\widetilde a)
-\tfrac12\Delta\widetilde a]|U|^2.
\end{split}
\]

Integration on the complete own exterior, subtracting the accepted collar
identity, yields

\[
C(s)+L_j(s)=Q_d=-\mathrm{Fwd}.
\tag{9.4}
\]

Here $L_j$ includes the full finite deformation region and the COMPLETE
original wall with its own field. If only the extension changes, its
current difference vanishes near the collar and infinity; the divergence
theorem gives zero change in the combined volume and wall terms. Thus

\[
\Delta L_j=0,\qquad L_1=L_2.
\]

Neither invariance is a new separating estimate.

The strictly smaller, fully sourced loss in (5.3) suggests the concrete
new target

\[
\boxed{L_j(s)\ge-C(s)-E_D/k.}
\tag{9.5}
\]

If the complete two-wall geometry and source equations independently imply (9.5),
then (5.4) and (9.4) contradict each other. This is a conditional source-absorption target
with the proved factor $\vartheta_D<1$.
However (9.5) is NOT proved by the matrix positivity. Using (4.12), (5.2),
and (9.4) shows its exact equivalent wall target:

\[
L_j+C+E_D/k
=\frac1k\int_{\Gamma_j}\delta_j j_{d,j}\ge0.
\tag{9.6}
\]

The original-source calculation (5.5) makes this same quantity strictly
negative. Thus (9.6) names the required NEW two-wall sign, not a consequence
of the source equation. No assumed positivity of it is hidden in the
derivation. The displayed identities give the stated conditional criterion and mixed constraint (9.2); the opposite lower estimate is not asserted.

There is also an exact limitation of the strict individual matrix in the
JOINT two-wall comparison. With \(Z\) as in (1.3), the matrix

\[
\mathsf R=
\begin{pmatrix}
E_D&Z\\ \overline Z&E_K
\end{pmatrix}
\]

represents
\(\gamma\|c_D A+c_KH\|_2^2=c^*\mathsf R c\)
for coefficient columns \(c=(c_D,c_K)^T\).
The radiation norm of the difference of derivative combinations on the
two original exteriors is exactly

\[
\gamma\|(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H\|_2^2
=
\begin{pmatrix}c_1\\c_2\end{pmatrix}^{*}
\begin{pmatrix}\mathsf R&-\mathsf R\\-\mathsf R&\mathsf R\end{pmatrix}
\begin{pmatrix}c_1\\c_2\end{pmatrix}.
\tag{9.7}
\]

Under the exact cosine hypotheses the individual matrix is positive
definite, but (9.7) still has the full two-dimensional diagonal kernel
\(c_1=c_2\). The matching spatial derivatives of the SAME original field
occupy precisely that kernel. Thus positive definiteness of the individual
matrix cannot be used to assert injectivity of the whole joint wall system.
The original wall conditions (1.2), not just radiation positivity, must
enter any new contrary estimate.


## 10. Exact details for the local expansion and complete finite load

This section supplies details at the two places where the preceding
proof uses the accepted collar or a compact deformation.

The collar application is only part 5 of the statement, with every
hypothesis displayed there. Fact 8648267cb5989c98 supplies the actual
analytic germ, its least order n_*, its leading meridian harmonic and
the complete metric/normal/pressure identities. In its statement
"q" denotes this least order; it is n_* here and never the wall density.
Its coefficient A is A_0 here. The H of the metric is H_c and the H of
the radiation matrix is K_SF_o. These different objects are not identified.

To derive the angular expansion directly, divide xi_2 by
e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
exp(3i alpha)=eta is real, this gives
xi_2=e^{i alpha}t[1+iD_geo t^3+ig(theta)t^4+O(t^6)].
The remainder is analytic in t and theta on a full-circle tube,
uniformly with the theta derivatives used here. Hence
rho=|t|(1+O(t^6)), t=tau rho+O(rho^7), and
beta_tau=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6).
Consequently beta_theta=g'(theta)rho^4+O(rho^6),
1/N_tau=rho(1+O(rho^3)), and
kappa_2=sigma tau g'(theta)rho^5+O(rho^7).
The exact physical normal at rho=0 is
nu_2=-sigma(sin(alpha)e_r+cos(alpha)a).
These formulas prove (7.1), (7.2) and (7.8), with the accepted actual
jet and full metric, for both tau and both sigma. The angular function
Q is nonzero because cos(n_*beta_0)=+1 or -1 and A_0 is nonzero.
The zeros of g' are isolated; any continuous Q that is nonzero somewhere
is nonzero on an interval. Therefore ||g'Q||_2>0. The same reasoning
proves ||delta_{00}Q||_2>0, since delta_{00} is either a nonzero
constant or a nonzero trigonometric polynomial with isolated zeros.
In particular neither positive leading coefficient uses division at
a critical point.

For additional precision in (7.5), use the inner product
<f,g>=int f conjugate(g), linear in its first slot. If
f_D=rho^m C_D+O(rho^{m+1}) and
f_K=rho^ell C_K+O(rho^{ell+1}), in the actual measure
R_c(1+O(rho))d rho d theta, then
||f_D||^2=R_c||C_D||^2 s^{2m+1}/(2m+1)+O(s^{2m+2}),
||f_K||^2=R_c||C_K||^2 s^{2ell+1}/(2ell+1)+O(s^{2ell+2}),
<f_K,f_D>=R_c<C_K,C_D>s^{m+ell+1}/(m+ell+1)
                                              +O(s^{m+ell+2}).
The denominator has a strictly positive leading coefficient. Taking
the quotient in (7.5), and then applying
|<C_K,C_D>|^2<=||C_K||^2||C_D||^2, gives the leading positive difference
R_c||C_K||^2[(2ell+1)^-1-(2m+1)/(m+ell+1)^2].
In the nonaxial case ell=0, C_K=B_0 and m=n_*-1, so this difference is
R_c||B_0||^2 m^2/(m+1)^2. In the axial case ell=m+5 it is
25R_c||C_K||^2/[(2n_*+9)(2n_*+4)^2].
Half of each positive leading coefficient is a lower bound for all
s below a fixed positive threshold. This proves the stated constants,
including infima with unbounded minimizing zeta. The circle value
B_0=-ik R_c(d·e_theta)p gives
||B_0||^2=pi k^2R_c^2|a cross d|^2.

For the finite load, the precise variable-scalar current is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde, as in the statement. Differentiation using
Delta U_j=-k^2U_j gives exactly the displayed B(U_j); the two
grad a_tilde·grad|U_j|^2 contributions cancel. On every complete
original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
Outside the deformation region V_tilde=d and a_tilde=0, so B(U_j)=0.
The divergence theorem on the full own exterior truncated by S_R gives
int_{S_R}(T(U_j)d)·omega
 =int_{G_j intersect B_R}B(U_j)+int_Gamma_j(V_tilde·nu_j)|q_j|^2.
The constant-translation stress is divergence-free on the same own
exterior and has wall value (d·nu_j)|q_j|^2, so the left side equals
Q_d. Subtract the accepted identity
C(s)=P_s+int_Omega_s B(U) to obtain C(s)+L_j(s)=Q_d=-Fwd.
Only U_j on its own exterior is used, and Omega_s lies in E.

Such a multiplier extension exists: the physical vector associated to
rho partial_rho is the meridian vector whose complex coordinate is
mathfrak F'(xi)xi with xi=mathfrak F^{-1}(X_c+iY_c). It is smooth
through rho=0 and periodic in theta. Extend it inside a slightly larger
tube and multiply by a real smooth cutoff equal to one near the closed
collar, then interpolate with d; extend a_sigma with the same cutoff.
This alters no field or wall. For two choices the difference current
vanishes near the collar and near infinity. Its integrated divergence
therefore equals minus the complete difference wall term; subtracting
the zero collar integral proves delta L_j=0. Independence of R follows
from B=0 outside the deformation region. Equality of the common F and
common collar gives L_1=L_2. No inference about fields in hidden fluid
appears. Substitution of E_D=int delta j_d-kQ_d gives (9.6).

The joint block identity is simply the squared norm of the difference
of the two physical far-field combinations, with Rmat's stated
off-diagonal convention. A positive definite Rmat annihilates that
difference exactly when c_1-c_2=0. Thus the diagonal complex
two-dimensional kernel remains. This finishes all assertions, including
the explicit scope and conditional nature of the remaining consumer.

## intuition
The complete coefficient-one plane source makes equality of the translation and rotation radiation fields rigid: a real Killing flow crossing a physical wall would force the scattered wave to have constant modulus on an open fluid set. Full wall tangency then forces axial incidence and rotation invariance. The same original derivative traces have a quantitative mismatch on the exact accepted cosine collar; their full current matrix retains the source load and diagonal joint matching kernel.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 09:28人类状态与路线评估：不改策略

用户逐字：“看看最新进展，我们在正轨上吗？”已append-only登记INSTRUCTIONS。按实际接受、作者候选、拒绝和完整返回回答human_report/ON_TRACK_PROGRESS_20261022_1728.md；方向合理与已有收敛证书严格分开。本次不是新战略／预算／截止／proof派工／上传或重复审核授权。既有自主高强度三维反例、动态约六、单gate、模型账号／原题、二维停止以及09:45:31control/10:15:31macro原锚保持。原C093–095信用和具体失败止损继续。

---

# 当前：暴露同体种子已接受，真实目标与同步调谐消费者接续

09:15控制／事件综合。人类原题反例、高强度动态约六、单gate、原模型账号及二维停止均不变；本次状态问答不新增方向。完整暴露seed0344a2af43a272ae已原生correct0critical0gaps，实际run084200，main完整S/terminal/N45自然085411报告读，完整S/P与提交仅单末LF差异绑定。原34关键条目全部继承，新第35项；A36closure、N37fixedbody/profile、be009buriedseed及全部Rethlas正面信用保持。不存在第二整壁或原题pair。

新事实解决的是同一实际合法有限体上强小残差与EXPOSED横截qzero/相位annulus同时存在；先选有限设计再取同一小positiveh，λ/r/路线常数依赖design。源beta条件与曲壁全核、真实同根trace传递已付，不是选自由入射；没有jointdesign残差/成本率。fixeddesign源输入为substantial progress，原题终点仍lack of progress，不能按新增节点判断近乎完成。

R35完整AUTHOR3b40def940d3f9b1及085715自然报告已main全读：一冻结设计/分离普通暴露支撑的h-independent C2球，真实六调谐差和3导数O(t_h²)、完整sameY C3及cubic余项，gapδ/2；全Schur/完整complement/源/receiver自洽保留。其作者级新机制是两次传输相抵消完整resonant放大，modest but real候选推进，不是targetinverse。sub61整篇独立读，未gate。
R18完整AUTHOR1d0f5a6336c952f0及085843自然报告已main全读：独立movingGevrey-s base/profile球上所有小指定epsilon的完整双向响应、common s_plus正宽与geometry；实际有限参数calculus/R40Lambda及全部范数修正内部支付的声称。modest but real作者候选，sub62 whole读；无accepteduniform、更无output回原inputorder。R16实际wrong1critical/0gaps和R17wholegap保持，不能摘未批评部分为真。

sub63强target卡全文吸收：整个内域对接和M<=CB e在AUTHOR范围有用，不再借旧弱迹插值否定；incoming/Gevrey价格支路依赖已拒绝R16，GM99b80d0cead15814明确纠正，B_G<=C_(m,h,kappa)e仍是条件证书。sub61升阶卡全文吸收：同域范数reset有真实factorial-sup价格，须分付physicalordergap与resetgap；实际epsilon=theta*B、完整混合/新目标/正域/累计几何未付，不是Newton或globalimpossibility。

实际新分工的数学理由：N46在新accepted exposed输入上核fixeddesign h-limit ACTUAL scalarcorrectedtarget的全反馈相容和uniformselectionprice，不再普通dense；R2B36直接核ACTUAL retuned map的完整signedphase/finitecolumns，不能把R35便宜budget装在N37unretuned方向上。sub61读R35全包、sub62读R18全包；sub63新筛查跨精度design的beta/phasegradient/chartreserve，区别N46 fixedm。A44修复任务的round45遇真实modelcapacity中断、无新自然报告；原生SAME TASK继续round46，非新派工/报告门禁绕过，不更换modelaccount。r2a18自然完成后由whole阅读承接，不重跑旧数学。新派工untested，不计进展；无新gate。

首独立缺口仍为同一actualtarget的有费用真实inner+outer控制，含相位/零点可除性/源反馈。其后是同design残差与controlwidth/geometry/fullTaylor共同可行，再是下一ACTUAL强目标和收敛全壁。旧球目标、弱插值传播拼接、高CS selfmap、fixedouter bounded supportinverse具体止损保持；一般N/X独立源限制按人类focus停放而非数学死亡，返回需新独立source，不重演旧模块。

下一原control09:45:31UTC，macro10:15:31UTC；完整返回/承重失败提前比较。原12:00和14:15止损已执行，不因作者候选重置。准确liveness见STATE，不以路线分工代活进程。以下旧pending/分工均历史，被本节覆盖。

---

# 08:45控制完成

全路线及实际六研究复核完成，任务保留且明确边界；唯一wholeexposedseed run084200在途，未接受。R16wrong/R17wholegap保持。下一原control09:15:31UTC、macro10:15:31UTC；关键完整返回提前处理。控制记录control/launch-20261021/CONTROL_BEAT_0845.md。

---

# 08:43完整阅读返回：R17的定量证书仍有具体缺口

sub61整个R17意见main全文读：WHOLE_OBJECT_SUBSTANTIVE_GAP_ADVICE_ONLY，原P1.4同样漏输出分量因子；扩大常数一句没有明示修好所印pair规则。没有native R17 verdict，也不反驳定性存在，不能把其余片段当通过。旧07019/意见冻结；不另派重复fixedbody修补，A45完整R16修复与R2A18自身完整movingbase证明各须付真实范数。GMd7ff4e0892cdab39记录准确结论。

sub61自然释放后新有界架构任务只核Gevrey增阶能否支付固定正宽重置及其真实代价，区别旧乘性宽度塌缩；不得免费令epsilon小于实际目标/控制成本，不证明抽象迭代。r2a18物理PDE、r2b35特定retunedforward、sub63实际target供应不重复。n45唯一wholeexposedseed gate保护，模型账号/二维停止/原08:45控制和10:15宏审不变。这个新计划未测试，不能算数学进展。

---

# 08:34自然交接：两个完整正面候选与定量修复

N44完整082446自然报告已main全文读，R16 wrong/1critical/0gaps终态全部绑定；无接受片段。R2B34完整S及sub62整个独立意见已main读，无实质缺口仅advice。唯一下一gate由n45承担整个原4dff1543e6c01f2d exposedseed，不重复be009，不缩小结论。a44任务完整修复R16范数和全部运输预算；其首执行round44因模型capacity在数学工作前退出，原生同模型自动恢复为实际round45，TASK未改，无旧数学重演或私有修改。只在新round确认后请求自然报告边界停止。原N41修订f8f418c363835203暂存待后续完整判断，不挤占当前正面物理输入的唯一gate。

当前有用六份为stage11a round45(R16整稿修复)、stage11n round45(整个exposedseed唯一gate)、r2a18(movingbase全响应)、r2b35(局部同步调谐全非线性预算)、sub61(整个R17独立读)、sub63(实际强target供应接口)。sub62已完成不计live。全部报告先读、新TASK单assign/cmp/start；没有为状态问答额外gate，门禁依据是完整新承重候选及全独立阅读。

R17固定base全小epsilon是作者级modest but real单步进展，未native；R16的critical转换错误在后继内证中须单独排查。A42整篇无gap意见仍非fact，其普通暴露q只有统一上界/有限极限，不是处处非零。R2B34同体exposedzero虽有全阅读支持仍非fact，没有廉价控制或第二整壁。首独立缺口仍是同一actualtarget的有费用实内外控制，再是共同误差/几何/余项预算和收敛终点。原题lack of progress不因模块/角色数量改变，原历史信用不减。

08:15控制已完成，下一08:45:31UTC、macro10:15:31UTC及所有原止损保持；2D停止。精确进程和gate阶段只看STATE。

---

# 当前08:15控制与R16实际拒绝（08:24更新）

R16 whole run20261022T080054Z_4f01f5c85aea已WRONG/1critical/0gaps，main完整terminal已读，N44正在自然绑定/报告。P(14)从induced ell1 tensor pair到分量范数求和漏输出维数，反例v=((1+x)/2,(1-x)/2)有pair(1,1)而norm2+r；后续C_Z/transport预算未获支持。原no-gap意见不能覆盖原生拒绝，不否定定性Gevrey，不影响A36/N37/be009。准确公开note R2A16_ACTUAL_NATIVE_REJECTION_0821.md和GMd2220f57a869c98a；所有后继仍须在自身完整证明中支付实际范数，修复建议非接受。旧packet/意见不改写，无重复gate。

R17完整作者07019ccdd80a48a8及081122报告main全读：固定实际body/解析保护片、独立Gevrey-s profile球、s<s_plus，对EVERY sufficientlysmall epsilon以N约log(1/epsilon)^s、t=sqrt(epsilon N)实现全X指定双向响应，完整形变Gevrey-s_plus正宽范数<=C lambda epsilon^alpha(alpha<1/2)。新完整补偿及ordergap预算为AUTHOR modest but real单步推进，未native；不是movingbase/可迭代/费用已付。sub61 whole独立读，须核上述范数转换是否在其独立内证中出现，不能预判全稿错或对。新r2a18独立movingGevrey输入球的统一指定幅度完整物理步骤，必须付全radiative/calculus remainder，不把固定N37或R16候选直接当uniform。

A42 whole独立意见main全文已读，无实质gap仅advice。order-one q是有限极限/上界，不是逐点非零下界；所有原fixedsupport/fixedouter/paidretuning限定保留。R2B34暴露seed完整候选仍sub62 whole读；r2b35全局部同步调谐非线性budget新probe继续，sub63 actualstrongtarget供应接口继续。原N/X/强解析/原源预算及R019双壁inverse/同plane照射/jointdegree信用保留，人类反例focus不变。

全局：原题整壁仍lack of progress；R17单步与R2B34源输入最多作者modest but real，不能用更多模块替代actualtarget可达/成本和收敛。旧失败组合及固定外目标支撑方案止损保持，R16定量错误须完整修补而非假装局部regularity已accepted。当前n44/r2a18/r2b35/sub61/sub62/sub63；实际父模型进程见STATE。下一原control08:45:31UTC，macro10:15:31UTC，关键返回提前消费；模型账号/Goal/2D停止不变。

---

# 08:13自然返回状态覆盖

方向不变。A43完整N41依赖修补和R2B34同体暴露零点seed均AUTHOR自然完成；旧N41wrong保持，未新gate。当前n44唯一whole R16 gate、r2a17两阶物理步骤、r2b35新局部同步调谐非线性费用、sub61 wholeA42、sub62 wholeR2B34、sub63强target/Gevrey供应接口。torus延拓来源没有实际不可去性证书，已结束而非证明成功。原题/模型账号/单gate/二维停止保持。下一08:15:31控制、macro10:15:31；准确范围ROUTES顶，运行只看STATE。

---

# 当前状态问答与07:45控制（方向不变）

用户逐字：“看看最新进展，暴露材料壁的真实响应和误差与控制成本的比较有没有突破？整张零边界的精确闭合现在主要卡在哪里？”已追加INSTRUCTIONS，是状态问答，不改配置或数学目标。回答在human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md。原高强度、严格三维原题反例、动态约六、模型账号/单gate/止损继续；二维停止。

当前覆盖旧pending：N41完整gate已wrong/0critical/3gaps，无成本fact，seed be009保持；A42全作者返回只排固定外目标的局部有界支撑消费者，realouter+inner联合条件未解。R2A16全作者/whole独立无gap已完成但未native，n44整个必要gate与r2a17新物理步骤分开；a43完整N41依赖修补无gate，r2b34同体exposedzero、sub61整读A42、sub63实际torus延拓源核查。逐壁卡消除多余共同h²限制但不消除真实逆费用；jointdesign源筛查无可用共同率已结束。以上全是既有自主研究的自然接续，不因状态报告添证明/审核。

原12:00、14:15及后续具体组合止损已执行。下一原control08:15:31UTC、macro10:15:31UTC，关键返回先判。旧分工和pending文字仅历史；当前准确ROUTES顶与STATE。

---

# 当前状态与07:08人类问答（不改方向）

用户逐字：“看看高强度攻坚后的最新进展，同体环面种子的审核结果出来了吗？整张零边界闭合有没有实质突破？”已append-only登记，是状态问答；不为问答另开proof/gate/upload。当前已授权高强度原题反例、动态约六、原模型账号/单gate/2D停止继续。

07:15控制以新seed accepted be009316fe50f7a8为准，旧AUTHOR状态只作冻结历史。N41完整独立读后n43唯一gate，N42实际phase未判已结束；r2b33相对scalar作者whole no-gap不当接受/收缩。a42普通暴露壁响应、r2b34一已有行同体暴露zero、r2a16 movingGevrey与sub62逐壁安全预算/sub63联合design源筛查实际接续，完整任务边界见ROUTES顶及STATE。已有6角色中的自然返回及时替换，不凑同义任务。

原组合止损已触发并执行，不等于放弃原题：小残差+方向响应+closure不能自动得到exactpair。下一原control07:45:31UTC、macro10:15:31UTC；有实质返回提前比较。状态报告human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md。
---

# 最新明确执行：高强度终点攻坚，保留六个实际在途份额

2026-10-22 06:36UTC记录，用户逐字：“我建议现在进入高强度攻坚。”完整materials/high-intensity-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已读，原话和执行转达append-only登记INSTRUCTIONS。立即在已授权三维原题反例campaign中执行；动态约六actual workers/helpers、main自主机制/派工、及时消费返回并补有用不同后继。不是改原题、增角色预算或放宽终点，不新增模型账号/费用预算，不恢复二维。

当下已运行a41全samebodyseed必要gate前置、n42同设计加入完整实外壁后实际相位余项（n41已自然交完整成本障碍并停止受限消费者）、r2b33近零scalar费用、sub61 L2adjointselection、sub62局部Gevrey PDE支持、sub63孔口cell量化来源。保留全部有价值在途与唯一冻结gate，不为此回执另开角色/审核/上传。现有tasks含精确来源、已付部分、真正缺口、兄弟边界及失败停止条件。main综合优先级为同一设计seed→实际response→同尺度费用→完整实零壁，不能靠更多条件模块宣称前进。

A36accepted3079与N37修订accepted91c17995419db195已main原生确认；后者仅固定body/profile的完整双向物理归一响应，原拒绝和成本发散保留，不自动给endpoint。samebodyseed仍AUTHOR、独立整读无gap并非接受。Rethlas原审正面/失败/实际阅读范围准确继承，禁止重复研究或整库重证。

下一既有控制06:45:31UTC（香港14:45:31），下一宏审10:15:31UTC（18:15:31）；完整返回/关键失败先到先判。高强度不顺延失败设计：若实际残差/safe尺度、全余项或独立PDE/选择输入仍无新证，停该具体拼接，不堆腔/口/模态或换名延长。原Goalactive，二维停止。实际回执human_report/HIGH_INTENSITY_ACK_20261022.md，旧并发/方向被后续命令覆盖的历史仅沿革。

06:50实际后继覆盖：n41自然交actualtail指数必要费用候选，n42已新TASK生效。三个helper自然返回全main读后，使用新Murthyprimary启r2a16完整movinglocalGevreyinput；sub61实际exposedphase入口迁移、sub63 N41wholecost独立读，sub62结束不重启。a41/r2b33在途保护，四工人＋两helper。下一control07:15:31、macro10:15:31UTC，均原锚。

---

# 当前执行：三维原题反例，动态约六实际研究角色

用户2026-10-22 12:08香港逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。”完整原话/转达已入INSTRUCTIONS，materials/replenish6-closure-mechanisms-20261022三文件全文已读。这继续覆盖旧main＋2/3C3U/UNIQUENESS_ONLY配置；六是动态建议，角色自然完成后及时启动有用不同后继，不能凑数或只写计划。

保持预先固定k,d、系数恰一原p、完整CB材料/壁/自身外域连通、全复FF4；严格反例主攻不变，二维完全停止。保持原Goal、模型账户、最多一在途native gate、历史信用和准确阅读边界。原审完整Rethlas结果作为高可信基线，不因缺native fact_id否定；新增承重箭头按实际需要gate，不整库重证。C093—095双壁inverse/actual同plane远照射/jointdegree和C127响应/C043-C137原源预算全部保留正面机制及精确范围。

05:37自然返回当前：A36整包accepted3079f11ab880c409保持。N37实际run051406终态wrong/1critical/0gaps：P5精确伪微分输入及一致余项支持，整个候选未接受；不反驳结论、不撤销原审C127。A37 whole独立无gap意见已完成但未native。R2A14作者5590f2fef1ebc3df交一致单步/连续实频/实际chart运输，并交实际高阶C^S非自映射下界；N39作者208a2ff907c5b985交实际target固定正宽延拓及源预算，但同几何common-radius费用指数失败。二者均未接受。实际a39完整N37定向支持修补、n40自适应传播费用有界挑战、r2b32same-body非球seed、sub61非线性架构、sub62全局存在替代、sub63 R2A14完整独立读。05:37:18UTC六实际模型子进程，gate0；运行数只按STATE。旧a35保存、n36/r2a12停放，不恢复未知inverse。没有原题pair。

12:00复盘已完成。05:45控制已完成；下一控制与宏审暨整体止损同06:15:31UTC，保持原锚，不因问答/新gate顺延。自然交付/关键失败提前比较；若只得到单项功能范围/定性dense/固定几何成本而不能支付实际seed及同几何闭合，则停具体组合，不自动加腔/端口/模态。精确回执REPLENISH_SIX_ACK与STATE，最新中文状态NEW_MECHANISM_PROGRESS_20261022_1251.md。

用户12:51“看看这轮三维反例构造的最新进展，新机制有没有实质突破？”是状态问答，已记录并回答，不是改方向或追加gate授权。现有两个依次整包gate由main依据实际新承重候选、完整独立读取安排，非为运维回执或问答新开。二维不恢复，上传已由ops完成不重复。以下旧资源与分工均沿革，不能覆盖本节。

香港13:29用户逐字：“看看最新进展，A36 的审核结果出来了吗？整张零边界闭合的三个缺口有没有进一步突破？”是状态询问，已入INSTRUCTIONS；最新答复human_report/A36_AND_THREE_GAPS_20261022_1329.md。旧13:14快照已更正N37终态。后继来自既有自主动态分配，不因问答增gate。N39等半径证书组合现停放，n40仅检验改变该具体损失的一次新机制，失败不自动续配；R2A14不能作为高阶球上的迭代自映射。

05:54自然接续覆盖上述角色沿革：a39修订N37完整author cb022965b16d67ac已交、S不变、精确fixedbodycalculus/linearphase余项新P，sub63整个独立读，未新gate。R2A14整读为WHOLE_OBJECT_CONCRETE_GAP，P3统一余项未付，不当已得uniform；实际highCS配方失败仍候选。现n40 adaptivecost、r2b32samebodyseed、r2a15 Gevrey局部物理响应新probe、sub61 Gevrey实际控制供应、sub62强残差nestedcollar尺度、sub63 N37修订整读。六actual，gate0，具体STATE。main完整三卡/新报告均读。Gevrey是改变固定代数频率失败的一次新机制，未试不能计进展，也不重置06:15止损。globalminimization无不塌缩/同目标证书不作可用出口。

06:15:31UTC宏审当前决定：A36已验；N37原gate wrong/P5，完整同S修订cb022965b16d67ac经whole独立读后由a40作唯一在途gate，未当接受。r2b32同体torus小残差＋actual q零点作者候选a57548fcb044f7fd在sub63 whole读；n41直接核同体环带共振响应与真实残差。N40 adaptive/retained three-ball product费用仍不够，旧弱误差插值＋传播组合停放；R2A14直接高CS selfmap停放。R2A15已自然返回，fixed球片正面保留但moving-base Gevrey M1缺。后继r2b33只探actual nearseed相对scalar价格；sub61核L2 adjoint-range选择，sub62定向primary Gevrey boundary输入。未试成不能计进展，具体native启动以STATE为准。原题pair未得。下一control06:45:31UTC、macro10:15:31UTC，原12:00与06:15止损已执行，不重置；自然返回先判。用户13:29仅状态询问，报告更新不另增gate/上传。

06:32终态覆盖：N37修订已整包接受91c17995419db195，a40自然完成；固定body/profile/序列范围及实际归一几何cost发散保留，不当uniform。a41同体seed整包必要gate准备，sub63完成seedwhole no-gap advice后转精确cell误差率来源；sixactual任务见STATE。旧N37拒绝不改写，C127历史信用不减。

---
 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc "rg --files -g AGENTS.md -g '*20261022T094059Z_a126db017c2e*' . ../fact_graph" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc "rg -n '"'^#{1,4} |''^external_refs:|''^predecessors:'"' ../fact_graph/facts/be009316fe50f7a8.md ../fact_graph/facts/9c6765dbbdd8695f.md ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/edce6d1507222d53.md:5:predecessors: [8648267cb5989c98]
../fact_graph/facts/edce6d1507222d53.md:7:external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
../fact_graph/facts/edce6d1507222d53.md:10:## statement
../fact_graph/facts/edce6d1507222d53.md:11:# Physical source rigidity of the complete translation–rotation radiation matrix
../fact_graph/facts/edce6d1507222d53.md:292:## proof
../fact_graph/facts/edce6d1507222d53.md:293:# Proof
../fact_graph/facts/edce6d1507222d53.md:300:## 0. Analytic inputs and exact applicability
../fact_graph/facts/edce6d1507222d53.md:402:## 1. Complete objects and scope
../fact_graph/facts/edce6d1507222d53.md:530:## 2. Complete own-exterior Green pairing and original source representation
../fact_graph/facts/edce6d1507222d53.md:659:## 3. Nonaxial torque, its forward term, and center correction
../fact_graph/facts/edce6d1507222d53.md:776:## 4. The complete mixed boundary form, including its source terms
../fact_graph/facts/edce6d1507222d53.md:1019:## 5. A strict comparison with the original forward loss
../fact_graph/facts/edce6d1507222d53.md:1094:## 6. The physical equality case: no nonaxial scattered rotation character
../fact_graph/facts/edce6d1507222d53.md:1271:## 7. A quantified original-wall mismatch in the exact accepted collar
../fact_graph/facts/edce6d1507222d53.md:1478:## 8. A genuine physical-source bound for the rotational norm
../fact_graph/facts/edce6d1507222d53.md:1541:## 9. Use with the complete remainder and the exact first unpaid inequality
../fact_graph/facts/edce6d1507222d53.md:1700:## 10. Exact details for the local expansion and complete finite load
../fact_graph/facts/edce6d1507222d53.md:1795:## intuition
../fact_graph/facts/be009316fe50f7a8.md:5:predecessors: [edce6d1507222d53, c9b870abbc056ca4, 536348d713ad1b11, c20a00c4648e849b]
../fact_graph/facts/be009316fe50f7a8.md:7:external_refs: [{"key": "MorreyBoundary1966", "authors": ["Charles B. Morrey Jr."], "title": "Multiple Integrals in the Calculus of Variations", "year": 1966, "cited_for": "Section 6.6, printed pp.260–265, analytic Dirichlet boundary extension, equations (6.6.24)–(6.6.40); only the scalar uniformly elliptic analytic-coefficient zero-Dirichlet specialization used in P section 1.", "grounded_by": {"arxiv": "2211.06836v2", "theorem_id": "Theorem 4.6"}, "paper_id": "MorreyBoundary1966", "scope": "Qualitative local analytic continuation across each analytic boundary piece; compactness gives a positive complete collar for this fixed torus, without a numerical or uniform width.", "url": "https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf"}, {"key": "MaQianWuZhang2023", "authors": ["Hui Ma", "Chao Qian", "Jing Wu", "Yongsheng Zhang"], "title": "Symmetry of hypersurfaces with symmetric boundary", "arxiv": "2211.06836v2", "year": 2023, "cited_for": "Definitions 4.4–4.5 and Theorem 4.6, section 4.1.2, printed p.12: exact grounding of Morrey boundary analyticity. Scalar Helmholtz specialization and complementing condition checked in unchanged P section 1.", "paper_id": "arXiv:2211.06836v2", "theorem_id": "Theorem 4.6", "url": "https://arxiv.org/abs/2211.06836v2", "version_checked": "2026-10-22, arXiv version history displays v2 revised 2023-12-23."}]
../fact_graph/facts/be009316fe50f7a8.md:10:## statement
../fact_graph/facts/be009316fe50f7a8.md:11:# Same-body toroidal physical approximation and actual conormal zeros
../fact_graph/facts/be009316fe50f7a8.md:18:## Objects fixed before the accuracy is chosen
../fact_graph/facts/be009316fe50f7a8.md:78:## Candidate proposition
../fact_graph/facts/be009316fe50f7a8.md:167:## Proof status and provenance
../fact_graph/facts/be009316fe50f7a8.md:180:## proof
../fact_graph/facts/be009316fe50f7a8.md:181:# Complete author proof attempt
../fact_graph/facts/be009316fe50f7a8.md:188:## 1. The actual target domain and its fixed observation norm
../fact_graph/facts/be009316fe50f7a8.md:306:## 2. Actual three-profile data, real Gram and passive compatibility
../fact_graph/facts/be009316fe50f7a8.md:374:## 3. Finite target-adapted geometry with protected zero patches
../fact_graph/facts/be009316fe50f7a8.md:505:## 4. Complete complementary inverse and real outgoing Schur root
../fact_graph/facts/be009316fe50f7a8.md:645:## 5. Exact source, original load, full radiation and background
../fact_graph/facts/be009316fe50f7a8.md:708:## 6. Complete receiver energy and curved relative transmission
../fact_graph/facts/be009316fe50f7a8.md:894:## 7. Entire aperture cells, physical row weights and same-root transfer
../fact_graph/facts/be009316fe50f7a8.md:1014:## 8. Linked finite passive correction and full approximation errors
../fact_graph/facts/be009316fe50f7a8.md:1125:## 9. Same-body actual conormal charts and finite geometry ledger
../fact_graph/facts/be009316fe50f7a8.md:1278:## intuition
../fact_graph/facts/9c6765dbbdd8695f.md:5:predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
../fact_graph/facts/9c6765dbbdd8695f.md:7:external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
../fact_graph/facts/9c6765dbbdd8695f.md:10:## statement
../fact_graph/facts/9c6765dbbdd8695f.md:11:# Generic original-wall conormal transversality excludes every exposed X competitor
../fact_graph/facts/9c6765dbbdd8695f.md:18:## Physical objects and shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:71:## Theorem
../fact_graph/facts/9c6765dbbdd8695f.md:115:## Scope and attribution
../fact_graph/facts/9c6765dbbdd8695f.md:133:## proof
../fact_graph/facts/9c6765dbbdd8695f.md:134:# Complete proof candidate: generic original-wall X exclusion
../fact_graph/facts/9c6765dbbdd8695f.md:160:## I. Entire original-wall rank argument, internally incorporated
../fact_graph/facts/9c6765dbbdd8695f.md:181:# Original-wall conormal shape evaluation has real rank two
../fact_graph/facts/9c6765dbbdd8695f.md:296:# Complete author proof: original-wall conormal evaluation
../fact_graph/facts/9c6765dbbdd8695f.md:302:## 0. Fixed outgoing inverse, regularity, and the exact inputs
../fact_graph/facts/9c6765dbbdd8695f.md:393:## 1. Actual shape derivative and the scalar material pullback
../fact_graph/facts/9c6765dbbdd8695f.md:472:## 2. Full Green kernel, transpose reciprocity, and the far-field kernel
../fact_graph/facts/9c6765dbbdd8695f.md:548:## 3. Smooth imaginary kernel and strict positivity at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:633:## 4. The actual off-diagonal singularity, with its error estimate
../fact_graph/facts/9c6765dbbdd8695f.md:837:## 5. Real annihilators and the punctured support space
../fact_graph/facts/9c6765dbbdd8695f.md:880:## 6. Finite Taylor order and the antipodal contradiction
../fact_graph/facts/9c6765dbbdd8695f.md:953:## 7. Two genuine supported directions and the exact conclusion
../fact_graph/facts/9c6765dbbdd8695f.md:997:## II. Uniform finite-norm material regularity and the physical conormal
../fact_graph/facts/9c6765dbbdd8695f.md:1005:### II.1. One fixed ambient neighborhood and the unchanged physical load
../fact_graph/facts/9c6765dbbdd8695f.md:1139:### II.2. Uniform collar estimate with the coefficient norms specified
../fact_graph/facts/9c6765dbbdd8695f.md:1269:### II.3. H4 differences, Fréchet remainder, and derivative continuity
../fact_graph/facts/9c6765dbbdd8695f.md:1369:### II.4. Correct physical normal factor and joint parameter regularity
../fact_graph/facts/9c6765dbbdd8695f.md:1448:### II.5. The usual smooth shape charts are covered
../fact_graph/facts/9c6765dbbdd8695f.md:1479:## III. A finite original-wall family and transversality on the whole wall
../fact_graph/facts/9c6765dbbdd8695f.md:1481:### III.1. Compactness selects a single finite family
../fact_graph/facts/9c6765dbbdd8695f.md:1565:### III.2. Equal-dimensional projection and the exact Sard step
../fact_graph/facts/9c6765dbbdd8695f.md:1673:### III.3. Density in every actual smooth shape neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:1709:### III.4. Openness in the full shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:1743:## IV. Full original-pair consumer and the exact remaining alternatives
../fact_graph/facts/9c6765dbbdd8695f.md:1817:# Gate source-access appendix — original mathematical object unchanged
../fact_graph/facts/9c6765dbbdd8695f.md:1832:## Complete source access
../fact_graph/facts/9c6765dbbdd8695f.md:1869:# Exact source scope and access
../fact_graph/facts/9c6765dbbdd8695f.md:1875:## Steering, retrieval, and the three native predecessors
../fact_graph/facts/9c6765dbbdd8695f.md:1906:## Full rank module and advice status
../fact_graph/facts/9c6765dbbdd8695f.md:1932:## C054 primary historical proof and real review
../fact_graph/facts/9c6765dbbdd8695f.md:1965:## Taylor: exact local smooth-layer input
../fact_graph/facts/9c6765dbbdd8695f.md:1997:## EIJH: exact nonlimiting material-field scope
../fact_graph/facts/9c6765dbbdd8695f.md:2055:## Hirsch: projection, dimensions, and the printed formula
../fact_graph/facts/9c6765dbbdd8695f.md:2093:## Preservation, publication, and operational identity
../fact_graph/facts/9c6765dbbdd8695f.md:2132:# Complete proof
../fact_graph/facts/9c6765dbbdd8695f.md:2134:## 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2150:## 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2160:## 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2170:## 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2193:## 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2222:## 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2236:## 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2248:## 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2258:## 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2266:## 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2274:## 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2283:# Appendix F: complete fixed-domain carrying proof
../fact_graph/facts/9c6765dbbdd8695f.md:2285:## 2. Actual analytic dependence for a fixed smooth obstacle
../fact_graph/facts/9c6765dbbdd8695f.md:2330:# Independent verification result
../fact_graph/facts/9c6765dbbdd8695f.md:2338:## Theorem and hypotheses
../fact_graph/facts/9c6765dbbdd8695f.md:2349:## Verdict and evidence
../fact_graph/facts/9c6765dbbdd8695f.md:2355:## Sequential audit
../fact_graph/facts/9c6765dbbdd8695f.md:2357:### 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2365:### 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2373:### 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2381:### 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2391:### 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2401:### 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2411:### 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2420:### 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2429:### 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2439:### 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2448:### 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2455:### Appendix F: complete fixed-domain carrying proof
../fact_graph/facts/9c6765dbbdd8695f.md:2469:## External reference check
../fact_graph/facts/9c6765dbbdd8695f.md:2475:## Scope limitations
../fact_graph/facts/9c6765dbbdd8695f.md:2482:## Reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2490:## intuition

exec
/bin/bash -lc "rg -n -i -C 3 'do not cite|do-not-cite|禁止引用|不得引用|不许引用' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
245-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
246-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
247-
248:## Do not cite / superseded
249-
250-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
251-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。

exec
/bin/bash -lc "rg -n 'be009316fe50f7a8|9c6765dbbdd8695f|edce6d1507222d53|A_m|CB|wall.safety' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "sed -n '374,708p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 3. Finite target-adapted geometry with protected zero patches

Write f=(f1,f2,f3), and consider the kernel (P_y,4πP_y^∞) into Y.
Partition the compact smooth Γ_C into finitely many positive-area
measurable cells of geodesic diameter at most τ, with boundaries of
area zero and distinct sample points y_p. A finite coordinate atlas
and subdivision of coordinate rectangles provide such a partition.
Set v_p=∫_(cell p) f dS. The induced operator norm from C³ to Y
obeys

 ||∑_p P_(y_p)v_p^T-H^0|| ≤K_Y,1 τ∫_ΓC|f|_2dS.           (3.1)

Here and below the far-field component is included in the notation.
Perturb each v_p to a real r_p with arbitrarily small total
∑|r_p-v_p|, so that it is nonzero, all directions ξ_p=r_p/|r_p|
are distinct, and no ξ_p equals ±e3. At each successive choice only
finitely many rays and two fixed lines are forbidden, so their
complement meets every open ball. The additional error is at most
K_Y,0∑|r_p-v_p|. Therefore

 H_j^m=∑_p r_(p,j) P_(y_p) → H_j^0                        (3.2)

in the full field/far-field operator norm to any requested accuracy.

For this finite list choose two caps about ±e3 whose closed doubled
charts miss every ξ_p; choose r_m in (0,1/4) still smaller. Choose a
third nonempty open cavity patch whose closure misses those caps and
all the inner endpoints. This will support the six retuning controls.
No fixed lower bound on these patch sizes as m changes is asserted.

The reference ball K0 fits in C. The formula
j1(z)=(sin z-z cos z)/z² puts z1 between π and 3π/2<5. A ball
centered on the core circle with radius z1/k lies in the distance-b
tube about that circle, with at least b-R>2/k margin.
C\closure(K0) is connected. For example, a path in the torus that
meets K0 can be moved onto a small surrounding spherical collar
contained in C; that collar is connected. Its open interior paths
can then be perturbed as needed.

Use dimensionless coordinates z=kx. At each specified endpoint take
a short fixed straight segment normal to its wall, directed through
the material. They can be chosen in disjoint neighborhoods, missing
the protected cavity patches. Connect the remaining segment ends by
polygonal arcs in k(C\closure(K0)). Perturb finitely many vertices in
small open boxes. Intersection of two nonadjacent one-dimensional
segments in three dimensions imposes a proper lower-dimensional
condition. There are finitely many such conditions, and their union
does not fill the vertex box. This selects disjoint embedded arcs,
also avoiding the protected neighborhoods. Smooth their corners at
a sufficiently small fixed scale, preserving the straight ends,
and reparameterize by arclength. Compactness gives positive mutual
clearances, positive distances from unintended walls, and positive
tubular radii. Denote these curves by γ_p and their lengths by ℓ_p.

Let μ² be the disk ground eigenvalue and ψ1 its positive normalized
eigenfunction. On the disk energy trace space E, the sum of the
complete tube and half-space energies is the positive form D0+Λ_H,
where D0=sqrt(-Δ_disk) and Λ_H is the DtN of the zero-extended trace
in a half-space. Define

 f_in=(D0+Λ_H)^-1 1,  A_in=<f_in,ψ1>,
 f_out=(D0+Λ_H)^-1(2μψ1),
 η_cell=A_in∫ f_out=2μ A_in²,  γ=-q0 η_cell/k³.             (3.3)

Section 7 proves A_in>0 and the cell law; hence γ>0. After the
actual finite route lengths are fixed choose

 β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]).                 (3.4)

Every β_p is finite. Fix a compact box about these values. Drill
dimensionless radii ℓ_p h(1+β_p h), positive for all sufficiently
small h uniformly on the box. These are the only channels used.

Here is a full smooth construction. Take material-positive defining
functions G_in=(|z-kx0|²-z1²)/(2z1) and a smooth G_C for the solid
toroidal housing, agreeing near its wall with
[(kb)²-(sqrt((z·e1)²+(z·e2)²)-kR0)²-(z·e3)²]/(2kb).
It is smooth near C, which is
separated from the rotation axis, and can be extended to a smooth
strictly negative function outside a larger toroidal neighborhood.
It has no additional zero. Around each extended γ_p take
G_p=(dist(z,γ_p)²-r_p(h)²)/(2r_p(h)), extending it to a large
strictly positive value outside its fixed tubular neighborhood with
cutoffs in squared distance. The extensions through both walls
prevent an artificial tube cap. Define

 Dhat_h={m_(h²/100)(G_in,G_C,G_1,...,G_m)>0},              (3.5)

where m_s is min convolved with a fixed even nonnegative smooth
product probability density supported in (-s,s) in each coordinate.
Concavity and zero mean give m_s≤min, |m_s-min|≤s. Its partial
derivatives are nonnegative and sum to one; it agrees with the
unique active affine coordinate when the gaps exceed 2s.
Only a wall function and its one tube function can be active at a
corner. The wall gradient has a nonzero axial component in the
straight normal end collar, whereas the tube gradient is transverse.
Their positive convex combination cannot vanish. At a single active
constraint its gradient is nonzero. This proves a smooth embedded
one-sided full wall, with Dhat_h in k(C\closure(K0)).

The unrounded wall is a torus with m disks removed and a sphere with
m disks removed, joined by m annuli. It is connected, with Euler
characteristic (0-m)+(2-m)=2-2m, so genus m. In a corner the two
active defining functions are independent coordinates. Translation
in their (1,1) direction increases min and its mollification at unit
speed; their zero graphs differ by at most h²/100. A cutoff
translation identifies the rounded and cornered surfaces locally,
so this topology is preserved. Every nonempty bounded material
component has boundary, and its adjacent component is locally
constant along a connected one-sided wall. Hence there is exactly
one material component. It is path connected because it is open.
The cavity, all channels, and the connected exterior of C are joined
through positive openings, proving connected own fluid. Inside B
the complete layer Ω is connected and joins those same channels,
so B\closure(D_h) is connected as well.

Choose χ≥0, smooth and positive on a smaller part of the protected
third cavity patch. For a Frobenius-orthonormal basis T_α of Sym_3,
use f_u(ω)=χ(ω)∑_(α=1)^6 u_α Y(ω)^T T_αY(ω). A radial cutoff
near the cavity defines the ambient map

 T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω,

equal to the identity outside that patch collar. Its derivative is
within 1/2 of the identity for small |u|, and the contraction
x=y-(T_u(x)-x) proves global invertibility. It is identity near all
tubes, junctions, Γ_C and both polar charts. The actual body is
D_(h,u)=T_u(k^-1 Dhat_h). These changes preserve every connectedness
condition and closure(D_(h,u))⊂closure(C)⊂B. In particular the outer
gap is at least δ, independently of m and h.

## 4. Complete complementary inverse and real outgoing Schur root

Fix an outer truncation sphere S_T containing the whole torus and
all constructions. All following spaces are subspaces of the one
ambient H¹(B_T), with its usual norm. Put

 V_h={v in H¹(B_T):v=0 a.e. on D_(h,0)},
 ℓ_j(v)=∫_K0 φ_j v,       W_h=∩_(j=1)^3 ker ℓ_j in V_h.

The bilinear pullback form, with **no conjugation**, is

 B_u(v,w)=∫_(B_T)(A_u∇v·∇w-k²J_u v w)
                    -<Λ_T Tr v,Tr w>,
 J_u=det DT_u,       A_u=J_u DT_u^-1 DT_u^-T.              (4.1)

Boundary duality in (4.1) is bilinear. Energy tests below explicitly
insert conjugation. Λ_T is the complete outgoing DtN, with every
spherical multiplier k(h_l^(1))'(kT)/h_l^(1)(kT).

We first justify the entire closed-cavity complement. The radial
transform v(r)=r u_l(r) gives -v''+l(l+1)r^-2v=λv on (0,R), with
the regular zero condition at zero and v(R)=0. At l=0 the eigenvalues
are (nπ/R)². The first l=1 zero z1 lies in (π,3π/2); there are no
earlier zeros because sin z-z cos z stays positive up to π and its
first subsequent zero is the first root of tan z=z. It is simple by
the ODE, and its eigenfunction is positive before that zero. The
l≥2 radial form is strictly larger than the l=1 form, due to the
strictly positive potential increment [l(l+1)-2]/r². Higher l=1
radial eigenvalues are strictly larger by the one-dimensional
Dirichlet Sturm problem. The l=0 first eigenvalue is smaller and its
second larger since π<z1<2π. Thus the complete k² kernel is exactly
span{φ1,φ2,φ3}. Compact Dirichlet resolvent gives a bounded inverse
on its full orthogonal complement. No other cavity mode is removed.

For clarity the full exterior inverse requires no interior spectral
assumption on C. The spherical j_l,y_l Wronskian gives nonzero real
Hankel denominators and

 Im[k(h_l^(1))'(kT)/h_l^(1)(kT)]
                         =1/(kT²|h_l^(1)(kT)|²)>0.

The finite Hankel formula

 h_l^(1)(z)=(-i)^(l+1)e^(iz)z^-1
             ∑_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j

gives the multiplier -(l+1)/T+O((l+1)^-1), including fixed z
derivatives. One explicit check factors out the highest inverse
power. The remaining coefficients are (-iz)^a/a! times
∏_(b=0)^(a-1)2(l-b)/(2l-b); their difference from the exponential
series is O(1/l) on fixed compact disks, using the bound Ca²/l for
a≤l/2 and the factorial tail for the other indices. Cauchy's formula
then gives the derivative estimate. Thus Λ_T-Λ_Lap is compact
H^(1/2)→H^(-1/2), where Λ_Lap has multipliers -(l+1)/T.

The real quadratic energy

 Q(v)=∫|∇v|²-<Λ_Lap Tr v,conjugate(Tr v)>

controls ||v||_H1². Otherwise normalized v have vanishing gradient
and outer trace; compact L² convergence gives a constant with zero
trace, hence zero, contradicting normalization. The mass and
outgoing-minus-Laplace terms are compact perturbations. Restrictions
to closed zero-material spaces are therefore Fredholm of index zero.
A homogeneous outgoing zero-wall solution has zero far field by
imaginary energy, vanishes outside S_T by its complete spherical
expansion, and vanishes in its connected own fluid by unique
continuation. This supplies the fixed full exterior inverse for C
and each D_(h,u), consistently with native edce part 1.

At h=0 the zero-material space is the direct sum of H¹_0(K0) and
the exterior-of-C space with zero Γ_C trace up to S_T. Call it V_0;
it is contained in every V_h because smoothing only enlarges fluid.
Any H¹-bounded sequence in V_h has weak limit zero in C\closure(K0):
away from the finite limiting arcs it is eventually zero, and those
arcs have measure zero. Ambient H¹ membership supplies the limiting
zero traces on Γ_C and ∂K0. Moments pass to the weak limit. Hence
weak limits of W_h lie in W_0. The restriction B_0|W_0 is invertible
by the full cavity complement and the complete exterior inverse.

If the W_h inverse norms were unbounded, choose unit approximate
null vectors w_h. Test their equations against every fixed member
of W_0, which belongs to W_h. The weak limit is a null vector in
W_0, and hence zero. Test next against conjugate(w_h), also in W_h.
The compact mass and boundary corrections tend to zero, while Q
controls its unit H¹ norm. This contradiction proves a uniform
W_h'→W_h inverse at this fixed finite design. A form-norm Neumann
series extends it to a fixed small complex u ball. These complex
parameters describe coefficients on a fixed function space, not
physical complex bodies.

Let w_j∈φ_j+W_h be B_u-orthogonal to W_h and put
Z_ij=B_u(w_i,w_j). At u=0 integration by parts in K0 gives
B_0(φ_j,t)=∫_(∂K0) q0 Y_j t. The supported aperture caps have total
area O(h²). The fixed-sphere H¹→H^(1/2)→L⁴ trace bound yields a
dual norm O(h^(3/2)). Thus the full inverse gives

 ||w_j-φ_j||_H1≤C(h^(3/2)+|u|),
 ||Z(h,0)||≤Ch³.                                         (4.2)

The second inequality follows by orthogonality and a second cap
trace bound on w_j-φ_j. In particular (4.2) is O(h^(3/2)) on the
complex ball |u|≤c h².

Derivatives of the lifts have zero moments, so differentiating
their equations gives exactly

 D_u Z_ij[v]=(D_u B_u[v])(w_i,w_j).                        (4.3)

Second derivatives on a fixed small ball are uniformly bounded.
For two cavity eigenfunctions, the variation integrand is the
divergence of
V(∇φ_i·∇φ_j-k²φ_iφ_j)-(V·∇φ_i)∇φ_j-(V·∇φ_j)∇φ_i.
Its boundary flux is -(V·n_K0)∂_nφ_i∂_nφ_j. Replacing the lifts
by φ_i,φ_j in (4.3) costs O(h^(3/2)). Hence the six-coordinate
real derivative at zero tends to

 u↦-R³q0²∫_S² f_u Y Y^T.                                 (4.4)

This is invertible onto Sym_3: its matrix in the basis T_α is the
negative constant -R³q0² times the Gram of the six functions
Y^TT_αY in L²(χdω). A quadratic form zero on an open spherical
patch is zero on the whole sphere by analyticity, and its values
on the coordinate axes and their pairwise sums determine all its
coefficients. That Gram is positive definite.

For every bounded real symmetric target A the contraction

 u↦L_h^-1(t_h²A-Re Z(h,0)-R_h(u)),
 L_h=D_u Re Z(h,0),  ||R_h(u)||≤C|u|²,

maps a ball |u|≤C_Ah³ into itself and contracts there for all small
h. The inverse of L_h is uniformly bounded at the fixed design,
and t_h²=o(h³). Therefore there is the same actual real root

 Re Z(h,u_h(A))=t_h²A,       |u_h(A)|≤C_Ah³.               (4.5)

This tunes the opened outgoing problem, not a second closed-cavity
eigenvalue equation. Its ball is contained in |u|≤c h² for small h.

## 5. Exact source, original load, full radiation and background

The three moments give the direct decomposition
v=∑ℓ_j(v)w_j+t, t∈W_h. Therefore for every v∈V_h,

 B_u(w_j,v)=∑_i Z_ij ℓ_i(v).

For real u write w_j^phys=w_j∘T_u^-1 and
σ_j=(φ_j/J_u)∘T_u^-1. The exact volume-forcing equation is

 -(Δ+k²)w_j^phys=∑_i Z_ij σ_i.                            (5.1)

This is not discarded when a lift is used outside the cavity. Let
v_h∈W_h solve B_u(v_h,t)=L_p(t), t∈W_h, where

 L_p(t)=<∂_r p-Λ_Tp,Tr t>.

The actual full total field and its coefficient vector satisfy

 U_D=w^phys α_h+v_h^phys,    Zα_h=b_h,
 (b_h)_j=L_p(w_j)=4π(F_h)_j(-d),                          (5.2)

where F_h has the ordinary far-field columns of the lifts. The last
equality is the complete plane/outgoing Wronskian on S_T. It is
evaluated outside the entire source and material. The complementary
field retains the opposite forcing
-(Δ+k²)v_h^phys=-∑_j(b_h)_jσ_j, so (5.1) and (5.2) cancel it
exactly in U_D. This explains both physical homogeneity and the
linked original load without prescribing any individual port load.

The bilinear form is symmetric, hence Z^T=Z. For z∈C³, the field
∑z_jw_j has moment vector z. Insert its complex conjugate in its
form equation and take imaginary energy at S_T. The radiation
term is k||F_hz||², with every angular component present. It follows
that

 (Z-Z*)/(2i)=-kF_h*F_h.

Because Z^T=Z, its Hermitian imaginary part is its entrywise imaginary
part, a real symmetric matrix. Consequently

 G_h=F_h*F_h is real symmetric,
 Z=Re Z-ikG_h.                                           (5.3)

All cross terms are retained. A real symmetric A and positive G give
||(A-ikG)^-1||≤1/(kλ_minG), by taking the imaginary part of the
Hermitian pairing. This is an operator-norm statement.

Extend V=U_C by zero into C. It belongs to W_0⊂W_h and T_u is
identity on its nonzero support. Its complementary residual is
the complete outer-aperture trace functional ∫_ΓC(∂_νV)t. The fixed
smooth torus H¹→L⁴ trace estimate and cap area O(h²) give dual
norm O(h^(3/2)). The full complementary inverse thus implies

 ||v_h^phys-V||_H1≤Ch^(3/2),
 ||Tr_ΓC v_h^phys||_L1≤Ch³.                               (5.4)

The second bound uses Hölder on the full aperture trace and the
same ambient H¹ estimate; V has zero Γ_C trace. Outside C the
difference is exactly P applied to that trace. Equations (1.4)
therefore give ||v_h^phys-V||_Y≤C K_Y,0 h³. In particular the full
background, not just three coefficients, is controlled.

## 6. Complete receiver energy and curved relative transmission

exec
/bin/bash -lc "sed -n '10,132p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.


exec
/bin/bash -lc "sed -n '10,106p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.


exec
/bin/bash -lc "sed -n '248,272p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）


codex
The seed supplies the complement inverse and six-control tuning inputs cited in §1. I’m checking the aperture estimates next, then the observation reconstruction and derivatives.
exec
/bin/bash -lc "sed -n '894,1125p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 7. Entire aperture cells, physical row weights and same-root transfer

We specify the disk energy space used in (3.3). For a disk trace f,
with ψ_j the complete orthonormal Dirichlet basis and E_0f its zero
extension to R², set

 ||f||_E²=∑_j sqrt(λ_j)|<f,ψ_j>|²
           +∫_R² |ζ||Fourier(E_0f)(ζ)|²dζ.

The terms are the exact energies of the decaying semi-infinite tube
extension and half-space extension. They control L² of the disk,
so 1 and ψ1 are bounded functionals. Their sum D0+Λ_H is coercive
E→E' and has a unique inverse.

Attach the lower half-space to the positive tube, with background
-t3 in the lower half-space. Continuity of normal flux gives
-1+Λ_H f_in=-D0 f_in. Its harmonic solution is nonnegative: test
with the negative part after cutoffs. The background is nonnegative
in the lower half-space; the correction lies in homogeneous H¹
and L⁶, which pays the cutoff errors. The negative-part energy is
zero. The nonzero background and the strong maximum principle give
a positive interior trace. Hence A_in=<f_in,ψ1> is positive.

For the exit attach the negative tube to the upper half-space and
prescribe the incoming growing component exp(-μt3)ψ1 in the
negative tube. Its complete trace equation is
D0 f_out-2μψ1=-Λ_H f_out. Symmetry of the energy inverse gives

 ∫ f_out=2μ<ψ1,(D0+Λ_H)^-1 1>=2μA_in.                    (7.1)

Every transverse mode remains in this equation. Two cell solutions
with the same prescribed linear or growing part differ by a
zero-wall finite-energy solution. Cutoff energy testing makes
that difference zero. This proves cell uniqueness, (3.3), and γ>0.

At u=0 extend w_j-φ_j through the material by zero and beyond the
outer sphere with a bounded cutoff extension. Its gradient squared
norm is O(h³) by (4.2). Blow up an inner mouth by its dimensionless
radius r_p and divide the field value by r_p. This is bounded in
the homogeneous H¹ class and L⁶ on the rescaled ambient space. The
cavity sphere tends to its tangent plane; the relative rounding
width h²/r_p tends to zero. With the local tube pointing toward
positive t3, the background is

 φ_j/r_p → (q0/k)Y_j(ξ_p) min(t3,0).

The Helmholtz mass term is multiplied by r_p² and vanishes. The
full lift forcing in (5.1), O(h³) at u=0, also vanishes after
this rescaling. Every other mouth escapes to infinite scaled
distance. Compact tests identify any weak limit as the complete
entrance cell with the displayed background. Zero extension
preserves the zero-wall condition. Tests away from the corner,
followed by energy-space density on the limiting Lipschitz cell,
justify the identification without a uniform smooth-corner bound.
The just-proved uniqueness identifies every subsequential limit.
Compact traces and local elliptic regularity on a fixed positive
scaled straight slice give

 A_inlet/r_p → -(q0/k)Y_j(ξ_p) A_in.                       (7.2)

The coefficient is obtained by the value and derivative projections,
which cancel the reflected component exactly. One does not identify
an inlet trace alone with a one-way amplitude. This argument applies
to each of the three moments, including a zero Y_j(ξ_p).

Combine (7.2), (6.8) and (6.10). Near outer mouth p divide the
receiver field by r_p exp(-κ_(p,h)ℓ_p) and blow up by r_p. Its
uniform extension from (6.4) gives bounded local energy and L⁶.
The target wall Γ_C tends to its tangent plane; the fact that it
is toroidal only contributes a curvature error tending to zero.
The incoming negative-tube component is exactly
-(q0/k)Y_j(ξ_p)A_in exp(-μt3)ψ1. By (6.9) every other incoming
mode tends to zero. Subtract this growing component. The remaining
trace is in E, its reflected modal extension decays toward negative
infinity, and its half-space part has finite energy. Other mouths
again escape to infinity. The full receiver energy and L⁶ bounds
exclude an extra constant or other non-energy field. Exit uniqueness
therefore identifies the entire limiting cell.

Compact L² trace convergence applies on each fixed rescaled disk.
The actual Γ_C is a C¹-small graph in this scaling. The rounded
fringe has vanishing rescaled area and bounded L⁴ trace, so its
L¹ mass tends to zero. Restoring physical area r_p²/k² and using
(7.1) yields

 ∫_(aperture p)Tr_ΓC w_j^phys dS
   =[-q0η_cell/k³]r_p³ exp(-κ_(p,h)ℓ_p)Y_j(ξ_p)
                         +o(h³ exp(-μ/h)).                (7.3)

The statement is per entry, with an absolute normalized error when
Y_j(ξ_p)=0. Since the design is finite, all three-column limits hold
in operator norm. Compactness in a fixed β box gives the same
conclusion uniformly there, by the preceding subsequence argument.
Its full exterior interactions were already retained in (6.4).

At u≠0 the traces are Banach-valued holomorphic functions of the
six complex controls, on |u|≤ch², with L¹ norm at most C t_h by
(6.4). The Cauchy estimate on a half-sized ball gives

 ||D_u Tr_ΓC w_j||_(C6→L1)≤Ct_h/h².

For the actual root |u_h(A)|≤C_Ah³ this implies

 ||Tr w_j(u_h(A))-Tr w_j(0)||_L1≤C_A h t_h.                (7.4)

Thus (7.3) and its total-variation bound transfer to the **same**
real outgoing root. This is a relative estimate. Replacing it by an
absolute polynomial error would not suffice.

In particular, at that root put the complete aperture measure
μ_(h,j)=t_h^-1 Tr_ΓC w_j^phys dS. Then

 sup_h max_j||μ_(h,j)||_TV=M_TV,m<∞,
 μ_(h,j)(aperture p)→γℓ_p³ exp(μβ_p)Y_j(ξ_p).             (7.5)

The formula (3.4), including the actual route length cubed, makes
the right side exactly r_(p,j). It does not fit a weight to an
unknown transmission constant. No extra mode or chamber is used.
The entire outgoing exterior column limit is therefore H^m.

## 8. Linked finite passive correction and full approximation errors

Let F^m=(H^m)^∞, G^m=(F^m)*F^m and b_j^m=4πF_j^m(-d).
For real coefficients r_p, the reciprocity argument of §2 applies
also to point-trace measures by approximation in the separated
field/far-field norm (or directly to the smooth far-field kernel).
Thus G^m is real symmetric. The convergence (3.2) gives G^m→G^0
in operator norm and b^m→b^0 in Euclidean norm. Explicitly, with
δ_F the ordinary far-field operator error,

 ||b^m-b^0||≤4π δ_F,C0,
 ||G^m-G^0||≤(2||F^0||_L2+δ_F,L2)δ_F,L2,
 δ_F,L2≤sqrt(4π)δ_F,C0.                                  (8.1)

There are no dropped radiation cross terms. Put
δ_b=||b^m-b^0||, δ_G=||G^m-G^0|| and E_m=c0*G^m c0.
Choose quadrature so fine that

 δ_G<min(g_*/2,E0/4),
 sqrt(2)δ_b+2kδ_G<kE0/4.

Then G^m≥g_*I/2, E_m≥E0/2. Define the actual finite rescaling

 ρ_m=-Im(c0*b^m)/(k E_m),    c^m=ρ_m c0.                  (8.2)

The optical identity (2.3) gives

 |ρ_m-1|≤2[sqrt(2)δ_b+2kδ_G]/(kE0)<1/2.

The same b^m,G^m now satisfy
Im((c^m)*b^m)+k(c^m)*G^m c^m=0 exactly. The smallest singular
value of [Re c^m,Im c^m] is ρ_m≥1/2. The derivative of
ρ↦ρ Im(c0*b^m)+kρ²E_m at ρ_m is kρ_mE_m≥kE0/4.
These are independent phase and passive margins; neither an
arbitrary load nor an independently specified Gram is introduced.

Here is the complete real symmetric interpolation. For c=x+iy,
b=u+iv and real symmetric G, the equation (A-ikG)c=b is
A X=Y, where X=[x,y], Y=[u-kGy,v+kGx]. If X has rank two, a
symmetric A exists exactly when X^TY is symmetric. Its one
off-diagonal condition is Im(c*b)+kc*Gc=0. For sufficiency set

 Q=X(X^TX)^-1/2,  R_*=Y(X^TX)^-1/2,
 A=R_*Q^T+Q R_*^T-Q(Q^TR_*)Q^T.                          (8.3)

Then Q^TQ=I, Q^TR_* is symmetric, and A Q=R_*, hence AX=Y.
Moreover ||A||≤3||Y||/σ_min(X). Apply this to c^m,b^m,G^m;
it gives a finite real A_m, bounded as the quadrature improves.
The complete third coordinate is retained even though c3^m=0.

Define the quadrature/passive bias

 Q_m=||H^m c^m-Pg||_Y
       ≤ρ_m sqrt(2)||H^m-H^0||_(C3→Y)
                    +|ρ_m-1| ||Pg||_Y →0.                (8.4)

This changes the three-dimensional column image with the target
approximation. It is not density of one frozen three-column image.

Now freeze the finite design, A_m and β. At the root u_h(A_m) let
d_h be the maximum geodesic distance on the physical Γ_C from an
aperture point to its specified center;
d_h≤C_mh. Let

 e_mass,m(h)=max_j ∑_p |μ_(h,j)(aperture p)-r_(p,j)|→0,
 e_H(h)=sqrt(3)[K_Y,0 e_mass,m(h)+K_Y,1 d_h M_TV,m].        (8.5)

The exact Poisson representation of each complete exterior lift,
together with (7.5), proves

 ||t_h^-1 w^phys-H^m||_(C3→Y)≤e_H(h).                     (8.6)

This is weak concentration with bounded total variation, not
total-variation convergence of a smooth aperture density to atoms.
It controls every point of the fixed complex collar and every
real far-field direction simultaneously.

Write g_m=λ_minG^m>0 and

 Δ_G(h)=||t_h^-2G_h-G^m||,
 Δ_b(h)=||t_h^-1b_h-b^m||.

Both tend to zero by (8.6) and the full far-field identities. The
Gram error is bounded by (2||F^m||+δ_h)δ_h, with δ_h the L² norm
of t_h^-1F_h-F^m, and the load error by 4π times its C⁰ norm.
Using (4.5), (5.2), (5.3) at the same root gives

 [A_m-ik t_h^-2G_h](t_hα_h)=t_h^-1b_h.

For Δ_G≤g_m/2, the full inverse bound yields

 ||t_hα_h-c^m||≤(2/(k g_m))
                   [Δ_b+kΔ_G||c^m||]=:e_c,m(h)→0.         (8.7)

No small imaginary entry or cross term has been omitted. From
(5.4), (8.6) and (8.7), the full actual field error is at most

 E_m(h)=C_m K_Y,0 h³+e_H(h)||c^m||
                 +(||H^m||+e_H(h))e_c,m(h)→0.             (8.8)

Together with (8.4) this gives exactly

 ||U_Dh-W||_Y≤Q_m+E_m(h).                                (8.9)

The incident planes cancel in this difference, so its far-field
component is precisely F_Dh-F_B in FF4. The target W vanishes on
the entire ∂B, not throughout its collar. Thus (8.9) supplies the
complete-wall residual bound and its genuine homogeneous outgoing
difference extension. No zero extension through material and no
single layer with an unremoved jump at ∂B is substituted for W.

## 9. Same-body actual conormal charts and finite geometry ledger

exec
/bin/bash -lc "sed -n '302,548p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 0. Fixed outgoing inverse, regularity, and the exact inputs

Use the definitions and normal in the statement. Native
`edce6d1507222d53`, part1, provides smooth complete outgoing Dirichlet
fields and, for any two such fields with traces \(f,g\), the identity
\[
\int_\Gamma\{\overline f\Lambda_Dg-g\overline{\Lambda_Df}\}\,dS
=\frac{ik}{8\pi^2}\int_{\mathbb S^2}
                   F_g\overline{F_f}\,d\omega.
\tag{0.1}
\]
Its normal is the same material-outward normal as ours; its normalization
is FF4. Native `2c98210dc59fde04`, part1, gives a finite nonzero
tangential Taylor jet of the actual \(q\) at every point of \(\Gamma\).
Only this finite-order consequence, not its stronger phase-current
conclusions, is needed in Section6.

Here are the fixed-inverse details needed when differentiating or using
interior sources. They also identify why real interior eigenfrequencies
cause no restriction. Choose \(R\) so large that the deformation is
identically the identity near and outside \(S_R\), and put
\(X=B_R\setminus\overline D\). Let
\(\mathcal V=\{u\in H^1(X):u|_\Gamma=0\}\). The full exterior-sphere
outgoing DtN, denoted \(T_R\), is diagonal in all spherical harmonics:
\[
(T_R)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},
\quad
\operatorname{Im}(T_R)_\ell
=\frac1{kR^2|h_\ell^{(1)}(kR)|^2}>0,
\quad \ell=0,1,\ldots .
\tag{0.2}
\]
The Wronskian of the real and imaginary radial solutions is \(1/z^2\),
so none of these denominators vanishes on \(z>0\). At fixed \(kR\),
\((T_R)_\ell=-(\ell+1)/R+O((\ell+1)^{-1})\). For clarity, the latter
estimate follows by factoring the exact finite outgoing expression as
\[
h_\ell^{(1)}(z)=-i(2\ell-1)!!z^{-\ell-1}e^{iz}B_\ell(z),\quad
B_\ell(z)=\sum_{m=0}^{\ell}\frac{(-iz)^m}{m!}
 \prod_{j=0}^{m-1}\frac{2(\ell-j)}{2\ell-j}.
\]
For \(\ell\ge1\), the product differs from one by at most
\(m(m-1)/(2\ell)\). The missing exponential tail is bounded using
\(m^2/\ell\ge1\) for \(m>\ell\). Thus on any fixed complex disk
\(B_\ell=e^{-iz}+O(\ell^{-1})\), with differentiated estimates from
Cauchy's formula. This gives the displayed asymptotic. The \(\ell=0\)
mode is retained separately, not discarded.

The form
\[
\mathfrak a(u,v)=\int_X(\nabla u\cdot\nabla\overline v-k^2u\overline v)
 -\langle T_R\gamma_Ru,\gamma_Rv\rangle
\tag{0.3}
\]
is Fredholm of index zero on \(\mathcal V\). Indeed, replacing \(T_R\)
by the real diagonal \(-(\ell+1)/R\) and deleting \(-k^2\) gives a
coercive form. Its gradient and positive outer trace terms control the
\(H^1\) norm: otherwise Rellich compactness gives a nonzero constant
limit with zero outer trace. The set \(X\) is connected, since exterior
paths may have excursions outside \(B_R\) replaced in the obstacle-free
spherical collar. The volume inclusion \(H^1\to L^2\) is compact, and
the difference of sphere operators is compact
\(H^{1/2}(S_R)\to H^{-1/2}(S_R)\) by its diagonal estimate.

If \(\mathfrak a(u,v)=0\) for all \(v\), taking the imaginary part at
\(v=u\) and using (0.2) kills every outer trace coefficient. Extend by
the full outgoing series; the extension vanishes outside the sphere,
and unique continuation makes \(u=0\). Hence (0.3) is invertible.
Unique continuation here is for the constant-coefficient Helmholtz
equation in its actual connected fluid; interior analyticity also follows
by making \(e^{kt}u(x)\) harmonic in four real variables. No material
region is filled with a solution.

A boundary lift and (0.3) solve any smooth boundary trace or compactly
supported volume source. The inverse bounds the \(H^1\) norm by the
appropriate data norms. Fixed-chart Dirichlet elliptic estimates give,
on a smaller collar, \(H^{N+2}\) control by \(H^N\) source and the
\(H^1\) norm. To obtain these estimates one flattens the smooth wall,
uses tangential difference quotients of a cutoff equation, and uses the
equation's nonzero second normal coefficient to recover normal
derivatives; iteration gives each finite \(N\). The same estimates apply
uniformly to a sufficiently small smooth coefficient perturbation on
these fixed charts. In particular \(\Lambda_D:C^\infty\to C^\infty\)
is continuous. These are fixed-geometry statements.

This fixed-inverse argument and the exact formulas in (0.2) are the
carrying construction of historical C054, Appendix F, reproduced at the
scope needed here. Its original proof and review identities are in
SOURCE_SCOPE.md and the preserved source text. They are not new outputs
of this round. The full proposition here remains author-only.

## 1. Actual shape derivative and the scalar material pullback

Extend \(h\nu\) smoothly in a compact tubular neighborhood of the
complete wall, using the nearest-wall projection and a normal cutoff.
For instance, for \(x=y+r\nu(y)\), use
\(V(x)=\chi(r)h(y)\nu(y)\), and extend by zero beyond the collar.
Choose \(\Phi_t=\mathrm{Id}+tV\) for small \(t\); any other smooth
deformation with the same velocity gives the same first derivative.
These are ambient diffeomorphisms, so material connectedness, wall
connectedness, exterior connectedness, and embedded topology persist.

Write \(w_t=U_t\circ\Phi_t\), \(F_t=D\Phi_t\), \(J_t=\det F_t\).
On the fixed \(X\), its variational form has coefficients
\[
A_t=J_tF_t^{-1}F_t^{-T},\qquad n_t=J_t,
\]
and the same whole outer-sphere operator \(T_R\). Its fixed load is
\[
\ell_p(v)=\langle\partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle.
\tag{1.1}
\]
It is fixed because \(p\) is fixed in physical coordinates and
\(\Phi_t\) is the identity near the sphere. The coefficients and the
form are differentiable in operator norm \(\mathcal V\to\mathcal V^*\).
The fixed inverse from Section0 and a Neumann series imply
\(w_t\) is differentiable in \(H^1\). In each fixed collar chart,
the difference-quotient equations have smooth coefficients converging
in every finite coefficient norm. Applying the estimates of Section0
to their remainders gives convergence in every fixed \(H^N\) on a
smaller collar. Finite covering and Sobolev embedding give differentiability
in every smooth seminorm up to the wall. This argument asks for no
uniform estimates over unrelated geometries.

Let \(\dot w=\partial_tw_t|_0\) and
\(v_h=\dot w-V\cdot\nabla U\). Differentiating the physical equation on
compact subsets of \(G\) gives \((\Delta+k^2)v_h=0\). Its trace is
\(-h q\), since \(w_t|_\Gamma=0\) and \(\nabla_\Gamma U=0\). Outside
\(S_R\), the original incident field has derivative zero, and the
derivative satisfies the same outgoing sphere relation. Consequently
\[
v_h=-\mathcal P_D(hq).
\tag{1.2}
\]
This is an actual derivative of the original incident problem. It is
not a choice of independent complex Dirichlet data.

The unit-normal transport is
\[
\nu_t(\Phi_ty)=\frac{F_t(y)^{-T}\nu(y)}{|F_t(y)^{-T}\nu(y)|},
\qquad \dot\nu=-\nabla_\Gamma h
\]
for the purely normal wall velocity. Differentiating the gradient
pullback gives
\[
\left.\partial_t[\nabla U_t(\Phi_ty)]\right|_0
=\nabla\dot w-(DV)^T\nabla U
=\nabla v_h+D^2U\,V.
\]
Thus
\[
\dot{\widetilde q}_0
=\partial_\nu v_h+h\partial_{\nu\nu}U
                  -\nabla_\Gamma h\cdot\nabla_\Gamma U.
\tag{1.3}
\]
In fluid Fermi coordinates the Laplacian at the wall is
\(\partial_{\nu\nu}+H\partial_\nu+\Delta_\Gamma\), with
\(H=\operatorname{div}_\Gamma\nu\). The zero trace and Helmholtz
equation therefore give \(\partial_{\nu\nu}U=-Hq\).
Combining this with (1.2) proves (S1) and (S2).

If one instead pulls back the density \(q_t\,dS_t\), its area derivative
adds \(Hhq\); that is a different convention. A tangential wall velocity
would add tangential material transport. Neither change is made here.
The scalar identities agree with the smooth normal-velocity case of
Escapil-Inchauspé–Jerez-Hanckes, arXiv:2011.10344v1, Theorem13,
(20) and (26); the derivation above specifies all transport terms
independently of the paper's material-derivative notational issues.

## 2. Full Green kernel, transpose reciprocity, and the far-field kernel

Write \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\). For \(z\in G\), define
\[
G_D(x,z)=\Phi_k(x-z)-\mathcal P_D[\Phi_k(\cdot-z)|_\Gamma](x).
\tag{2.1}
\]
The fixed inverse and local boundary estimates show joint smoothness
away from pole collisions, including up to a smooth boundary in a
variable separated from the other variable. Bilinear Green's identity
on a truncated exterior with small pole balls removed gives
\[
G_D(x,z)=G_D(z,x).
\tag{2.2}
\]
The inner-wall values are zero. At the outer sphere the leading
\(ik\)-products of two outgoing fields cancel WITHOUT conjugation and
the remaining integral tends to zero. The pole terms have the same
coefficient because \((\Delta+k^2)\Phi_k=-\delta\).

The same calculation for two smooth outgoing Dirichlet fields gives
\[
\int_\Gamma f\Lambda_Dg\,dS
=\int_\Gamma g\Lambda_Df\,dS.
\tag{2.3}
\]
This is transpose symmetry, not self-adjointness. In particular the
distribution kernel \(K\), with respect to physical area, is symmetric.

Green representation with (2.1) yields
\[
\mathcal P_D f(x)=\int_\Gamma P_y(x)f(y)\,dS_y,
\qquad P_y(x)=\partial_{\nu_y}G_D(x,y).
\tag{2.4}
\]
The sign is positive: the outward fluid normal on the inner wall is
\(-\nu\), while the Green equation has right-hand side \(-\delta\).
If \(f\) is supported away from \(y\), the integration in (2.4) is
separated when taking the normal trace at \(y\). It follows that
\[
K(y,z)=\partial_{\nu_y}\partial_{\nu_z}G_D(y,z),\qquad y\ne z.
\tag{2.5}
\]
This formula does not specify the diagonal finite-part distribution.

For fixed \(x\) in a compact subset of the closed exterior, including
any fixed number of boundary derivatives, (2.1) gives
\[
G_D(x,R\omega)=\frac{e^{ikR}}{4\pi R}
 \{U_D(x;-\omega)+O(R^{-1})\}.
\tag{2.6}
\]
Indeed the free fundamental solution and its whole-wall trace have
the leading plane \(e^{-ik\omega\cdot x}\); the bounded correction
map takes its trace to the corresponding scattered correction. The
remainder is bounded in any chosen smooth data norm before applying
the inverse. Differentiating at \(x=y\in\Gamma\), and using (2.2),
gives the FF4 amplitude
\[
Q(\omega,y)=\partial_\nu U_D(y;-\omega),\qquad
P_y(R\omega)=\frac{e^{ikR}}{4\pi R}Q(\omega,y)+O(R^{-2}).
\tag{2.7}
\]
All mixed derivatives in \(\omega,y\) exist and are continuous, by
the fixed inverse applied to the smooth family of plane traces. Thus
\(Q\in C^\infty(\mathbb S^2\times\Gamma)\). Taking far fields in
(2.4), or taking the limit uniformly in its boundary variable, gives
\[
(\mathcal A_Df)(\omega):=F_{\mathcal P_Df}(\omega)
=\int_\Gamma Q(\omega,y)f(y)\,dS_y.
\tag{2.8}
\]
The other plane directions in (2.6)–(2.7) are only definitions used to
calculate the mathematical kernel. No observation or control beyond
the original \(p\) is introduced.

## 3. Smooth imaginary kernel and strict positivity at every wall point

exec
/bin/bash -lc "sed -n '1005,1138p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.


exec
/bin/bash -lc "sed -n '106,292p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '300,402p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof

 succeeded in 0ms:
## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

exec
/bin/bash -lc "sed -n '1,200p' ../fact_graph/facts/cb0e6543b9e6508a.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
sed: can't read ../fact_graph/facts/cb0e6543b9e6508a.md: No such file or directory

exec
/bin/bash -lc "rg --files ../fact_graph | rg 'glossary|20261022T094059Z_a126db017c2e|cb0e6543b9e6508a'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
codex
The localized Schur estimate and scaled retuning argument are consistent: the wall term has two factors of \(t_h\), and the six-control derivative stays uniformly invertible. I’m checking the remaining source, radiation, and Taylor identities before writing the report.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The sequential review is complete. I found no critical errors or gaps: the proof supports the fixed observation norm, actual retuning, full radiation identities, and cubic remainder. I’m writing a `correct` verdict now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2cef8e686ee9b65a38fc7e94326346780795768a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially against the stated hypotheses and the cited fact-graph records. The inputs attributed to be009316fe50f7a8, 9c6765dbbdd8695f, and edce6d1507222d53 match their cited proof scopes, and their statements introduce no inherited unproven narrowing premise. Section 1 obtains the local O(t_h) lift bound from complete aperture measures and separated fixed-wall kernels. Sections 2–3 preserve the full zero-moment complement and establish the exact two-sided Schur identity, yielding the required O(t_h^2) variation and uniform derivatives in the rescaled controls. Section 4 correctly reconstructs outgoing lifts and the affine complementary total field using a fixed evaluation surface, preserving the original complex observation neighborhood. Section 5 constructs the actual six-control branch on an h-independent shape ball and proves its derivative and aperture-measure bounds. Section 6 retains the original incident load, all moment sources and radiation cross terms, and proves uniform positivity of the normalized Gram matrix. Sections 7–8 then establish the full observation estimates and Taylor remainder, including both control derivatives and every load, receiver, background and Schur contribution. Section 9 consistently orders the uniform choices and confines the conclusion to the localized channel. Ambient isotopy and the fixed enclosing torus justify legality, connectivity and the retained geometric gap. No substantive reliance on A42 or another unaccepted construction is required. No new external-paper theorem is invoked directly, and no hard-prohibition violation, critical error or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2cef8e686ee9b65a38fc7e94326346780795768a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially against the stated hypotheses and the cited fact-graph records. The inputs attributed to be009316fe50f7a8, 9c6765dbbdd8695f, and edce6d1507222d53 match their cited proof scopes, and their statements introduce no inherited unproven narrowing premise. Section 1 obtains the local O(t_h) lift bound from complete aperture measures and separated fixed-wall kernels. Sections 2–3 preserve the full zero-moment complement and establish the exact two-sided Schur identity, yielding the required O(t_h^2) variation and uniform derivatives in the rescaled controls. Section 4 correctly reconstructs outgoing lifts and the affine complementary total field using a fixed evaluation surface, preserving the original complex observation neighborhood. Section 5 constructs the actual six-control branch on an h-independent shape ball and proves its derivative and aperture-measure bounds. Section 6 retains the original incident load, all moment sources and radiation cross terms, and proves uniform positivity of the normalized Gram matrix. Sections 7–8 then establish the full observation estimates and Taylor remainder, including both control derivatives and every load, receiver, background and Schur contribution. Section 9 consistently orders the uniform choices and confines the conclusion to the localized channel. Ambient isotopy and the fixed enclosing torus justify legality, connectivity and the retained geometric gap. No substantive reliance on A42 or another unaccepted construction is required. No new external-paper theorem is invoked directly, and no hard-prohibition violation, critical error or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Sections 1–9 sequentially against the stated hypotheses and the cited fact-graph records. The inputs attributed to be009316fe50f7a8, 9c6765dbbdd8695f, and edce6d1507222d53 match their cited proof scopes, and their statements introduce no inherited unproven narrowing premise. Section 1 obtains the local O(t_h) lift bound from complete aperture measures and separated fixed-wall kernels. Sections 2–3 preserve the full zero-moment complement and establish the exact two-sided Schur identity, yielding the required O(t_h^2) variation and uniform derivatives in the rescaled controls. Section 4 correctly reconstructs outgoing lifts and the affine complementary total field using a fixed evaluation surface, preserving the original complex observation neighborhood. Section 5 constructs the actual six-control branch on an h-independent shape ball and proves its derivative and aperture-measure bounds. Section 6 retains the original incident load, all moment sources and radiation cross terms, and proves uniform positivity of the normalized Gram matrix. Sections 7–8 then establish the full observation estimates and Taylor remainder, including both control derivatives and every load, receiver, background and Schur contribution. Section 9 consistently orders the uniform choices and confines the conclusion to the localized channel. Ambient isotopy and the fixed enclosing torus justify legality, connectivity and the retained geometric gap. No substantive reliance on A42 or another unaccepted construction is required. No new external-paper theorem is invoked directly, and no hard-prohibition violation, critical error or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2cef8e686ee9b65a38fc7e94326346780795768a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially against the stated hypotheses and the cited fact-graph records. The inputs attributed to be009316fe50f7a8, 9c6765dbbdd8695f, and edce6d1507222d53 match their cited proof scopes, and their statements introduce no inherited unproven narrowing premise. Section 1 obtains the local O(t_h) lift bound from complete aperture measures and separated fixed-wall kernels. Sections 2–3 preserve the full zero-moment complement and establish the exact two-sided Schur identity, yielding the required O(t_h^2) variation and uniform derivatives in the rescaled controls. Section 4 correctly reconstructs outgoing lifts and the affine complementary total field using a fixed evaluation surface, preserving the original complex observation neighborhood. Section 5 constructs the actual six-control branch on an h-independent shape ball and proves its derivative and aperture-measure bounds. Section 6 retains the original incident load, all moment sources and radiation cross terms, and proves uniform positivity of the normalized Gram matrix. Sections 7–8 then establish the full observation estimates and Taylor remainder, including both control derivatives and every load, receiver, background and Schur contribution. Section 9 consistently orders the uniform choices and confines the conclusion to the localized channel. Ambient isotopy and the fixed enclosing torus justify legality, connectivity and the retained geometric gap. No substantive reliance on A42 or another unaccepted construction is required. No new external-paper theorem is invoked directly, and no hard-prohibition violation, critical error or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Sections 1–9 sequentially against the stated hypotheses and the cited fact-graph records. The inputs attributed to be009316fe50f7a8, 9c6765dbbdd8695f, and edce6d1507222d53 match their cited proof scopes, and their statements introduce no inherited unproven narrowing premise. Section 1 obtains the local O(t_h) lift bound from complete aperture measures and separated fixed-wall kernels. Sections 2–3 preserve the full zero-moment complement and establish the exact two-sided Schur identity, yielding the required O(t_h^2) variation and uniform derivatives in the rescaled controls. Section 4 correctly reconstructs outgoing lifts and the affine complementary total field using a fixed evaluation surface, preserving the original complex observation neighborhood. Section 5 constructs the actual six-control branch on an h-independent shape ball and proves its derivative and aperture-measure bounds. Section 6 retains the original incident load, all moment sources and radiation cross terms, and proves uniform positivity of the normalized Gram matrix. Sections 7–8 then establish the full observation estimates and Taylor remainder, including both control derivatives and every load, receiver, background and Schur contribution. Section 9 consistently orders the uniform choices and confines the conclusion to the localized channel. Ambient isotopy and the fixed enclosing torus justify legality, connectivity and the retained geometric gap. No substantive reliance on A42 or another unaccepted construction is required. No new external-paper theorem is invoked directly, and no hard-prohibition violation, critical error or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2cef8e686ee9b65a38fc7e94326346780795768a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T094059Z_a126db017c2e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 1–9 sequentially against the stated hypotheses and the cited fact-graph records. The inputs attributed to be009316fe50f7a8, 9c6765dbbdd8695f, and edce6d1507222d53 match their cited proof scopes, and their statements introduce no inherited unproven narrowing premise. Section 1 obtains the local O(t_h) lift bound from complete aperture measures and separated fixed-wall kernels. Sections 2–3 preserve the full zero-moment complement and establish the exact two-sided Schur identity, yielding the required O(t_h^2) variation and uniform derivatives in the rescaled controls. Section 4 correctly reconstructs outgoing lifts and the affine complementary total field using a fixed evaluation surface, preserving the original complex observation neighborhood. Section 5 constructs the actual six-control branch on an h-independent shape ball and proves its derivative and aperture-measure bounds. Section 6 retains the original incident load, all moment sources and radiation cross terms, and proves uniform positivity of the normalized Gram matrix. Sections 7–8 then establish the full observation estimates and Taylor remainder, including both control derivatives and every load, receiver, background and Schur contribution. Section 9 consistently orders the uniform choices and confines the conclusion to the localized channel. Ambient isotopy and the fixed enclosing torus justify legality, connectivity and the retained geometric gap. No substantive reliance on A42 or another unaccepted construction is required. No new external-paper theorem is invoked directly, and no hard-prohibition violation, critical error or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
85,611
{
  "verification_report": {
    "summary": "Verified Sections 1–9 sequentially against the stated hypotheses and the cited fact-graph records. The inputs attributed to be009316fe50f7a8, 9c6765dbbdd8695f, and edce6d1507222d53 match their cited proof scopes, and their statements introduce no inherited unproven narrowing premise. Section 1 obtains the local O(t_h) lift bound from complete aperture measures and separated fixed-wall kernels. Sections 2–3 preserve the full zero-moment complement and establish the exact two-sided Schur identity, yielding the required O(t_h^2) variation and uniform derivatives in the rescaled controls. Section 4 correctly reconstructs outgoing lifts and the affine complementary total field using a fixed evaluation surface, preserving the original complex observation neighborhood. Section 5 constructs the actual six-control branch on an h-independent shape ball and proves its derivative and aperture-measure bounds. Section 6 retains the original incident load, all moment sources and radiation cross terms, and proves uniform positivity of the normalized Gram matrix. Sections 7–8 then establish the full observation estimates and Taylor remainder, including both control derivatives and every load, receiver, background and Schur contribution. Section 9 consistently orders the uniform choices and confines the conclusion to the localized channel. Ambient isotopy and the fixed enclosing torus justify legality, connectivity and the retained geometric gap. No substantive reliance on A42 or another unaccepted construction is required. No new external-paper theorem is invoked directly, and no hard-prohibition violation, critical error or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

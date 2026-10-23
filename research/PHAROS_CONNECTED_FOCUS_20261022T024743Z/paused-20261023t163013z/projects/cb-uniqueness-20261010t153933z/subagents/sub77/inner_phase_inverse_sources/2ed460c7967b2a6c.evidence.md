# Complete stage11r2b round37 fixed-original-knobs author packet

Status: AUTHOR_UNVERIFIED. No gate or fact submission. Accepted R35 is consumed at its independent prebranch product scope; all new fixed-u conclusions are proved internally below.


===== S.md — COMPLETE =====

# Fixed original knobs: localized complete physical forward budget

execution_backend: PHAROS. Worker stage11r2b, continuation round37.
Status: AUTHOR_UNVERIFIED. This is one complete proposition with an
internal proof, not a new fact. No fact_submit or gate is authorized.
Accepted predecessor identities are stated below; their preserved
historical AUTHOR headers do not change their native accepted status.

## Fixed data, geometry, and normal-graph convention

Fix the preassigned k>0 and d in S². The only incident field is
p(x)=exp(ik d·x), with coefficient exactly one. A legal CB material
is a nonempty bounded path-connected open subset D of R³ with connected
compact embedded one-sided C∞ complete boundary and connected own
exterior G_D=R³\closure(D). Its actual total field U_D=p+s_D solves
(Δ+k²)U_D=0 on the entire G_D, vanishes on the entire boundary, and
s_D is outgoing. The full complex FF4 convention is

    s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

Freeze ONE finite admissible design of native be009316fe50f7a8:
the fixed outer torus B, housing torus C, gap δ>0, one degree-one
cavity with its full three-dimensional k² kernel, every finite route,
mouth, rounding prescription, row weight, and the original six real
cavity-wall tuning profiles. Freeze the original real symmetric target
A_m, the reference materials D_(h,0), and the accepted actual roots
u_h in R⁶ with |u_h|=O(h³). Their ambient tuning maps are T_u. Put

    D_h^0=T_(u_h)(D_(h,0)),      t=t_h=h³exp(-μ/h),

where μ² is the first Dirichlet eigenvalue of the unit disk.
The six knobs remain u_h throughout the f motion for each given h.
The values u_h are allowed to depend on h.

Fix one admissible support and ambient chart from accepted
edd0edcc980e8fcc, and use that same chart unchanged. Let P be an
open surface patch with compact closure
in a larger patch P⁺ of Γ_C=∂C. A fixed tubular neighborhood N of
the closure of P⁺ is separated by positive physical distances from
all mouths, roundings, entire routes, the cavity, and all six tuning
supports. For all sufficiently small h, the actual wall in N is Γ_C.
The material-to-fluid normal there is ν_C.

Choose fixed normal and tangential cutoffs supported in N and equal
to one where the graph is prescribed. They give a bounded linear
extension f↦V_f with V_f(y)=f(y)ν_C(y) on Γ_C and
||V_f||_(C^j)≤C||f||_(C^j), j≤2. In normal coordinates it is

    V_f(y+sν_C(y))=χ(s) f(y)ν_C(y)

on the relevant patch, extended by zero. Define

    Φ_f=Id+V_f,
    Θ_h(f)=Φ_f∘T_(u_h),
    D_h^fix(f)=Θ_h(f)(D_(h,0)).

The graph uses the original normal ν_C, with no quadratic wall
acceleration. Let E be the closure of C_c^∞(P;R) in the fixed physical
C²(Γ_C) norm, using a fixed finite atlas. Put ||f||_E=||f||_(C²).
The smooth elements define actual C∞ materials; the Banach extension
of the observation map is defined by the fixed-space forms in P.md.

Keep exactly the original observation sets and norm of be009/R35:

    K={x:dist(x,∂B)≤δ/4},
    O_η={z in C³:dist(z,K)<η},
    Y=H∞(O_η)×C⁰(S²),
    ||(v,v∞)||_Y=max(sup_(O_η)|v|,4π||v∞||_(C⁰(S²))).

Here v∞ is the ordinary far field, so 4πv∞ is FF4. For an outgoing
field with this continuation write Obs(v)=(v|O_η,v∞). For total
fields use the affine pair (U|O_η,s∞); its differences lie in Y.
No positive width, real collar, or angular direction is removed.

For a fixed legal smooth material D, let E_D[g] be the complete
outgoing homogeneous Helmholtz solution with complete boundary trace
g and material-to-fluid normal ν_D. Write q_D=∂_(ν_D)U_D and
H_Γ=div_Γ ν_D. All shape derivatives below keep the original p fixed.

## Proposition

There exist r_fix>0, h_fix>0 and C_fix<∞ depending on the frozen
finite design, the fixed separated support and cutoffs, but independent
of 0<h<h_fix, with all of the following conclusions jointly.

1. For every smooth real f in E with ||f||_E<r_fix, D_h^fix(f) is
legal CB, B\closure(D_h^fix(f)) is connected, and

    dist(closure(D_h^fix(f)),∂B)≥δ/2.

The complete material and all fluid branches are retained. B is fixed.
Every mouth, route, rounding and tuning support is unchanged during
the f motion. The same K, entire O_η and all FF4 directions are valid.

2. The actual original-plane map

    F_h^fix(f)=Obs(U_(D_h^fix(f))-U_(D_h^0))

has a C³ extension from smooth f to the open E ball of radius r_fix,
and

    ||F_h^fix(f)||_Y≤C_fix||f||_E,
    sup_(||f||_E<r_fix)||D^j F_h^fix(f)||_(E^j→Y)≤C_fix,
                                                   j=1,2,3.       (S1)

For every f₀ with ||f₀||_E<r_fix/2 and every increment a whose closed
segment f₀+τa, 0≤τ≤1, lies in the r_fix ball,

    ||F_h^fix(f₀+a)-F_h^fix(f₀)-DF_h^fix(f₀)[a]
                  -(1/2)D²F_h^fix(f₀)[a,a]||_Y
                                  ≤C_fix||a||_E³.                (S2)

3. These derivatives are derivatives of the fixed-u actual material
map. At the original base D=D_h^0 put q=q_D. For smooth real directions
a,b supported in P, extended by zero to the complete Γ_D, define

    W_a=E_D[-qa],       W_b=E_D[-qb],
    Q_ab=E_D[-a∂_ν W_b-b∂_ν W_a+H_Γ qab].

Then the exact first and mixed second coefficients are

    DF_h^fix(0)[a]=Obs(W_a),
    D²F_h^fix(0)[a,b]=Obs(Q_ab).                         (S3)

In particular Q_aa has trace -2a∂_νW_a+H_Γqa². There is no division
by q, nonvanishing-q assumption, or chosen second compensator.
These observed formulas extend continuously to E directions through
the derivatives in (S1). At any smooth base f₀ in the ball the
complete fixed-chart first and second boundary formulas are given in
P§7; the complete coefficient formulas below hold at every base.

## Complete physical reconstruction retained in the proposition

The following definitions and estimates specify the contents of
(S1)–(S3), rather than additional conditional assumptions.

Choose the same fixed enclosing ball B_T as the seed. Let K0 be its
reference cavity and φ_1,φ_2,φ_3 its real L²-orthonormal k² Dirichlet
eigenfunctions, extended by zero. On

    V_h={v in H¹(B_T):v=0 a.e. on D_(h,0)},
    ℓ_j(v)=∫_(K0)φ_jv,
    W_h={v in V_h:ℓ_j(v)=0 for j=1,2,3},

use the entire outgoing bilinear form B_h(f) pulled back by Θ_h(f).
It uses the complete sphere DtN Λ_T and the unchanged load

    L_p(z)=〈∂_r p-Λ_Tp,Tr z〉.

Let w_j(f) in φ_j+W_h be B_h(f)-orthogonal to W_h, let v(f) in W_h
satisfy B_h(f)(v,z)=L_p(z) for every z in W_h, and put

    Z_ij(f)=B_h(f)(w_i(f),w_j(f)),       b_j(f)=L_p(w_j(f)).
    
For real f let F^lift(f) be all three ordinary far-field columns of
w_j(f)∘Θ_h(f)^-1 and let G=(F^lift)*F^lift, using the full L²(S²)
inner product. Put

    M=t^-2 Z,     A=Re M,      Fhat=t^-1F^lift,
    Ghat=Fhat*Fhat,            β=t^-1b.

Then, on the whole real E ball,

    M(f)=A(f)-ikGhat(f),       A(f)^T=A(f) is real,
    A(0)=A_m,                 Ghat(f)≥g_*I,
    b_j(f)=4π(F^lift(f))_j(-d),           g_*>0,          (S4)

where g_* is independent of h. The matrix A(f) is allowed to vary;
none of its derivatives is asserted zero. The entire normalized
matrix M, receiver, original load and complementary background have
the uniform C³ bounds proved in P§§2–5.

A fixed auxiliary torus C_a enclosing all moved materials, with a>0
chosen before h, supplies a fixed operator O_a:H¹(B_T)→Y. It evaluates
outgoing homogeneous exterior fields on the original O_η and in
full FF4. Let V_aux be the affine observation of the actual total field
of C_a, and define

    H=t^-1 O_a(w_1,w_2,w_3),
    V=V_aux+O_a v,      c=M^-1β,      α=t^-1c.

The complete actual observed total field is

    Uobs(f)=V(f)+H(f)c(f).                              (S5)

Globally it is v^phys+Σ_j w_j^phys α_j. The three lift moment sources
and the complementary opposite sources cancel exactly. In particular
the large cavity amplitudes α=t^-1c are retained.

At an arbitrary base, subscripts a,b denote ordinary f derivatives
with u fixed equal to u_h. Every term in the second derivative is

    c_a=M^-1(β_a-M_a c),
    c_ab=M^-1(β_ab-M_ab c-M_a c_b-M_b c_a),
    Uobs_a=V_a+H_a c+H c_a,
    Uobs_ab=V_ab+H_ab c+H_a c_b+H_b c_a+H c_ab.           (S6)

Here V_a means D V[a]; the fixed affine auxiliary field is V_aux.
P uses V_[a] for this derivative to distinguish it from ambient maps.
The matrix derivatives are M_a=A_a-ikGhat_a and
M_ab=A_ab-ikGhat_ab, with their generally nonzero real parts.
All first/second load, receiver, background and Gram cross terms
are specified by the full complementary equations in P§6.

The full aperture measures also retain the bound

    μ_j(f)=t^-1Tr_(A_h)w_j(f)dS,
    ||μ_j(f)||_TV≤C,
    ||μ_j(f)-μ_j(0)||_TV≤Ch^(3/2)||f||_E,
    ||D^jμ_j(f)||_(E^j→TV)≤Ch^(3/2),   j=1,2,3,         (S7)

where A_h is the complete physical aperture set fixed by Φ_f.
No trace is replaced by a single transverse mode.

## Dependency and consumer scope

The proof consumes accepted edd0edcc980e8fcc at its entire prebranch
product-estimate scope and native be009316fe50f7a8,
9c6765dbbdd8695f and edce6d1507222d53 at the source, weak-form and
complete exterior scopes explicitly recorded in SOURCE_READINGS.md.
An eligible final finite design of accepted 0344a2af43a272ae is a
specialization: its full complement, same-root aperture estimates
and positive Gram satisfy these inputs. Its exposed zeros are not
assumed to persist under f.

This proposition makes no prescribed-carrier, signed-response,
positive-tensor moment, target-inverse, high-frequency, changing-design,
residual/radius comparison or iteration assertion. It provides no
h-independent inverse for arbitrary cavity or complete-wall forcing.
It changes neither the target observation norm nor the original
scattering data and produces no second zero wall or equal-FF4 pair.
The R36 author calculation is method awareness only; all new carrying
claims needed here are inside the present complete proof.


===== P.md — COMPLETE =====

# Complete fixed-original-knobs forward proof

execution_backend: PHAROS. stage11r2b round37.
Status: AUTHOR_UNVERIFIED. This is the internal proof of S.md.
There is no new verifier verdict. The accepted source identities are
edd0edcc980e8fcc, be009316fe50f7a8, 9c6765dbbdd8695f and
edce6d1507222d53, with 0344a2af43a272ae used only for the stated
eligible specialization. No unaccepted result is a premise.
All unnamed constants depend on the one frozen finite design and
fixed separated supports, and are independent of small positive h.

## 1. Native inputs and the precise independent parameter restriction

Write t=t_h. Use the exact reference spaces V_h,W_h and real moments
ℓ_j from S. The full cavity kernel has dimension three; W_h contains
every other cavity, tube, exterior and spherical mode. Norms are the
ambient H¹(B_T) norm, using zero extensions through reference material.

From accepted be009316fe50f7a8 P§§4–8, at the actual real root u_h
the symmetric outgoing form B^0=B_h(0,u_h) and its moment-normalized
lifts w_j^0 and complementary field v^0 satisfy

    ||(B^0|_(W_h×W_h))^-1||≤C,
    ||w_j^0||_(H¹)+||v^0||_(H¹)≤C,
    Re Z^0=t² A_m,                       |u_h|≤Ch³.      (1.1)

The complete physical aperture sets A_h⊂Γ_C have area at most Ch².
At this same root, the complete measures

    μ_j^0=t^-1 Tr_(A_h)w_j^0 dS

have uniformly bounded total variation. Their masses converge to the
fixed finite row entries at the mouth centers. These are the relative
same-root conclusions be009 (7.3)–(7.5), not absolute errors divided
by the exponentially small t. Outside C the exact lift representation
is

    t^-1 w_j^0(x)=∫_(A_h) P_y^C(x)dμ_j^0(y).            (1.2)

The complete ordinary far-field matrix Fhat^0=t^-1F^lift(0) converges
to that of the finite three-column receiver H^m. Its full Gram
G^m=(H^m)^∞* (H^m)^∞ has least eigenvalue g_m>0. Thus for one
sufficiently small h interval,

    ||Fhat^0||_(C⁰(S²))≤C,
    (Fhat^0)*Fhat^0≥(g_m/2)I,
    M^0=t^-2Z^0=A_m-ik(Fhat^0)*Fhat^0.                 (1.3)

All three columns and all Gram cross terms are part of (1.3).
The accepted seed originally uses a ch² complex-control ball to
transfer its relative traces to u_h=O(h³). We use that result only
at its accepted baseline. No f derivative of that limiting argument
is taken.

The accepted R35 fact edd0edcc980e8fcc contains a larger independent
coefficient family (f,s), u=u_h+t²s, before choosing a retuning branch.
Its S7 and P§§1–4 concern that product family. Its P(6.1)–(6.7)
identify the full source, load and real-parameter Gram before retuning.
The new family here is exactly the slice s=0. In particular no
implicit equation Re M=A_m is imposed as f varies.

We give the carrying estimates explicitly below, both to check that
restriction and to identify each use of the accepted proof. This is
not a substitution of the new map name into R35 S5. The final inverse,
physical reconstruction, derivatives and Taylor conclusion for this
different slice are established in §§4–8.

For the first local factor, the entire collar N is separated from
all mouth neighborhoods. The fixed-wall full Green/Poisson kernel
from accepted 9c6765dbbdd8695f Part I §2 is jointly smooth off the
diagonal, including separated boundary derivatives. The housing C
has a smooth complete wall and connected exterior, as required there.
Consequently the kernel in (1.2) and its first x derivatives are
bounded on the fluid side of N, for every source point in A_h.
The total-variation bound gives

    ||w_j^0||_(H¹(N))≤Ct.                              (1.4)

The zero trace on the housing wall makes its zero extension H¹;
no weak derivative jump is created. This is also the precise local
input proved in accepted R35 P(1.5). It is stronger than distant
collar convergence and is not obtained from that convergence alone.

## 2. Legal chart, complete complement, and both local lift factors

The prescribed ambient extension satisfies
||V_f||_(C²)≤C||f||_E. For a fixed small radius,
||DV_f||∞<1/2. For each x', the equation x=x'-V_f(x) is a
contraction on R³, giving the inverse of Φ_f. Its derivative is
invertible with positive determinant. The path Id+τV_f is an
ambient isotopy for 0≤τ≤1. Smooth f gives smooth maps and inverses.

The support of V_f and the support of T_(u_h)-Id are disjoint,
including their relevant images, after fixed collars have been
chosen as in accepted R35 P§2. Thus their composition has the
coefficient expression

    Θ_h(f)=Id+V_f+W_(u_h),   W_u=T_u-Id.                (2.1)

No spatially nonanalytic cutoff is evaluated at a complex point.
The maps fix all mouth, route and rounding neighborhoods, every
tuning support during the f motion, and neighborhoods of ∂B and
the enclosing sphere. They map the complete material, wall and
own exterior onto their complete images. All CB connectedness,
boundedness, embeddedness and one-sidedness properties follow
from the accepted base geometry and ambient isotopy.

They also fix B as a set. To check this explicitly, their support
lies compactly inside B and they are identity outside it; injectivity
and surjectivity then imply Θ_h(f)(B)=B. Therefore they take the
accepted connected B\closure(D_(h,0)) onto the full new shell.
No bounded fluid piece is omitted.

Use the admissible fixed auxiliary torus C_a and ambient cutoff
already chosen in R35: its meridional radius exceeds that of C by
a positive a<δ/4, the ambient support lies strictly inside C_a,
and a fixed graph radius keeps all moved materials inside C_a.
At f=0 the tuned materials lie in closure(C); on the
moved exposed patch their displacements are bounded by C||f||_E.
Consequently

    dist(closure(D_h^fix(f)),∂B)≥δ-a≥δ/2.              (2.2)

The original R35 choice of a already pays the complex-kernel margin
recalled in §3. Only the f radius may be reduced here; the given
ambient chart, support and cutoffs are not changed.

Let J_f=det DΘ_h(f) and K_f=J_f(DΘ_h(f))^-1(DΘ_h(f))^-T.
Write the entire pulled form as

    B(f)(v,z)=∫_(B_T)(K_f∇v·∇z-k²J_fvz)
                    -〈Λ_TTr v,Tr z〉.                 (2.3)

It is complex bilinear and symmetric. The sphere operator contains
all its modes. The original load
L_p(z)=〈∂_r p-Λ_Tp,Tr z〉 is independent of f because the actual
incident plane and the physical coordinates near the sphere are fixed.

On the complexification E_C, the coefficient maps in (2.3) are
holomorphic on a radius independent of h. Indeed the matrix inverse
of I+DV_f+DW_(u_h) is a norm-convergent geometric series, the
determinant is a polynomial, and the factors are uniformly bounded.
Their parameter derivatives are bounded in L∞ by the E norm.
These complex parameters describe forms on a real reference domain.
No physical complex material is defined.

Since the f perturbation is supported entirely in N, ΔB=B(f)-B^0
obeys exactly

    |ΔB(v,z)|≤C||f||_E||v||_(H¹(N))||z||_(H¹(N)).       (2.4)

The complete W_h inverse in (1.1), followed by a form-norm Neumann
series, gives a holomorphic inverse Q(f) on a fixed complex ball:

    Q(f)=(B(f)|_(W_h×W_h))^-1,       ||Q(f)||≤C.         (2.5)

This uses only the complement inverse. It does not apply a
h-uniform Neumann argument to the full resonant outgoing operator.

The lifts w_j(f) and complementary field v(f) in S now exist
uniquely and depend holomorphically on f. Their moments are fixed.
The difference d_j=w_j(f)-w_j^0 is in W_h and satisfies

    B(f)(d_j,z)=-ΔB(w_j^0,z),    z in W_h.
    
By (1.4), (2.4) and (2.5),

    ||d_j||_(H¹)≤Ct||f||_E,
    ||w_j(f)||_(H¹)≤C,
    ||w_j(f)||_(H¹(N))≤Ct.                             (2.6)

These are uniform estimates on the entire complex ball, not only
first-order estimates at zero. They are precisely the s=0 specialization
of the independent R35 (3.1)–(3.2). Both lifts in the next pairing
are now locally O(t).

Orthogonality, fixed moments and symmetry imply

    B(f)(w_i(f),w_j(f))=B(f)(w_i(f),w_j^0),
    B^0(w_i(f),w_j^0)=B^0(w_i^0,w_j^0).

Thus the complete two-sided identity is

    Z_ij(f)-Z_ij(0)=ΔB(w_i(f),w_j^0).                  (2.7)

Equations (1.4), (2.4) and (2.6) give

    ||Z(f)-Z(0)||≤Ct²||f||_E.                          (2.8)

The actual varying real part satisfies
||Re M(f)-A_m||≤C||f||_E; it is not set equal to A_m.
The identity contains every complement feedback because both w_i
are the exact moment-normalized lifts for their respective forms.

The complementary difference e=v(f)-v^0 belongs to W_h and obeys

    B(f)(e,z)=-ΔB(v^0,z),
    ||e||_(H¹)≤C||f||_E,          ||v(f)||_(H¹)≤C.       (2.9)

Its entire load and background are retained. No small local factor
is required or claimed for v^0 in this estimate.

For completeness, the ambient fixed-surface trace
H¹(B_T)→H^(1/2)(Γ_C)→L⁴(Γ_C) has a fixed norm. This is the trace
bound used in accepted be009 P§§4,7 and R35 P(3.6). Hölder on
|A_h|≤Ch² and (2.6) give

    t^-1||Tr_(A_h)(w_j(f)-w_j^0)||_(L¹)
                             ≤Ch^(3/2)||f||_E.         (2.10)

The ambient maps are identity near A_h, including the physical
area element. Thus (2.10) is for the entire physical trace density.
The moving artificial housing Φ_f(C) has the same apertures, and
the exact exterior lift representation is on its actual exterior.
We do not use an unchanged housing kernel to estimate moving-wall
receivers: that would miss a contribution of order ||f||_E.

The maps

    d_j/t in H¹(B_T),       v in H¹(B_T),
    M=Z/t² in C^(3×3),
    t^-1Tr_(A_h)d_j in L¹(A_h)                           (2.11)

are bounded and holomorphic on a fixed complex E_C ball; the last
bound includes h^(3/2). Shrink to half the ball. To make the
Banach derivative statement explicit, for q≤4 unit directions
a_1,...,a_q and a base in that half ball, choose a polydisc
|ζ_i|<ρ/(4q) so that f+Σζ_i a_i stays in the larger ball.
Cauchy's integral formula bounds each mixed coefficient by the
supremum times the product of reciprocal radii. The coefficient
series from (2.3),(2.5) is norm-convergent, so these are continuous
Fréchet derivatives. Therefore every derivative of (2.11) through
order four is uniformly bounded, and the last map keeps h^(3/2).
This pays (S7). It also shows why unscaled cavity-control
derivatives, which were not requested, would be a different problem.

## 3. Same original complex observation, full receivers and original load

We use the fixed observation operator justified in accepted R35
P§4, recording its actual domain. The seed be009 P§1 chose η with
positive kernel margin on O_(2η). On the compact closure of
O_(3η/2), its free kernel has

    Re((z-y)·(z-y))>0

with a uniform positive margin for y∈Γ_C. The fixed positive a
chosen in R35 and reused in §2 keeps this margin for y∈Γ_(C_a).
The branch sqrt((z-y)·(z-y)) positive on the real separated set
defines a single-valued holomorphic free kernel there.

The complete exterior Dirichlet inverse and boundary regularity of
accepted 9c6765 Part I §0 and edce6 part 1 apply to the one fixed
smooth torus C_a with connected exterior. No interior spectral
nonresonance hypothesis is needed. With its material-outward DtN
Λ_a, the complete Poisson kernel is

    P_y^a(z)=∂_(ν_y)Φ_k(z-y)
                   -Λ_a[Φ_k(z-·)|_(Γ_(C_a))](y).       (3.1)

The separated free boundary function has uniformly bounded
derivatives in y of every fixed order and is holomorphic in z.
The bounded fixed solver and its boundary estimates preserve that
holomorphy and bound (3.1) in a sufficient y Sobolev norm. Hence
duality against H^(1/2)(Γ_(C_a)) yields the complete original
complex observation bound. Green representation on one fixed
outer sphere yields the ordinary far field, with kernel
exp(-ikθ·x) and its normal derivative for all θ∈S². Therefore

    O_a z=Obs(E_(C_a)[Tr_(Γ_(C_a))z]),
    ||O_a z||_Y≤C||z||_(H¹(B_T)).                      (3.2)

There is no angular cutoff and the 4π in the Y norm is retained.
This uses the original O_η, not a reduced tube or real-trace
surrogate. The auxiliary C_a is an evaluation surface only.

All lifts are homogeneous and outgoing outside C_a: tests there
have zero cavity moments, the coefficients are Euclidean, and the
complete sphere condition is outgoing. The same statement holds
for complex coefficient parameters. Both ambient maps are identity
there. Thus O_a w_j is their actual observed exterior field.
The complementary solution carries the original incident plane;
outside C_a it equals the actual total field U_(C_a) plus the
outgoing solution of its trace on Γ_(C_a). Denote the fixed affine
observation of U_(C_a) by V_aux. Then define

    H=t^-1O_a(w_1,w_2,w_3),      V=V_aux+O_a v,
    β=t^-1(L_p(w_1),L_p(w_2),L_p(w_3))^T.             (3.3)

At zero, (1.2) and the separated observer kernel give
||O_a w_j^0||_Y≤Ct. Equations (2.6) and (3.2) give the bounded
normalized receiver and its differences. The original-plane
Wronskian at the seed root gives b^0=4πF^lift(0)(-d), so β(0)
is bounded by (1.3). Its difference is the fixed bounded
functional L_p applied to d_j/t. Consequently, on the complex
ball before any physical inverse is taken,

    ||H||+||V-V_aux||_Y+|β|+||M||≤C,
    ||H(f)-H(0)||+|β(f)-β(0)|+||M(f)-M(0)||
                                      ≤C||f||_E.       (3.4)

The norm of H is C³→Y, where C³ denotes the three-component
coefficient space. The Banach argument for (2.11) bounds all
Fréchet derivatives in (3.4) through order four on a smaller
fixed ball. These are exactly the independent prebranch
quantities of accepted R35 (4.4).

At no point is w_j^0/t bounded in the full cavity H¹ norm:
that norm can grow like t^-1. Only its known baseline exterior
receiver and the full lift DIFFERENCE d_j/t have been bounded.
This distinction retains the physical resonant amplification.

## 4. Varying-real-Schur inverse and exact physical reconstruction

For every z∈V_h, the fixed moment decomposition is
z=Σ_iℓ_i(z)w_i+z_perp, z_perp∈W_h. Symmetry and orthogonality give

    B(w_j,z)=Σ_iZ_ijℓ_i(z),
    B(v,z)=L_p(z)-Σ_i b_iℓ_i(z),      b_i=L_p(w_i).     (4.1)

For smooth real f, set w_j^phys=w_j∘Θ_h(f)^-1,
v^phys=v∘Θ_h(f)^-1 and σ_i=(φ_i/J_f)∘Θ_h(f)^-1.
The actual equations include all moment sources:

    -(Δ+k²)w_j^phys=Σ_i Z_ijσ_i,
    -(Δ+k²)v^phys=-Σ_i b_iσ_i.                         (4.2)

The sources are supported in the actual cavity. Since u_h is fixed
and Φ_f is identity there, σ_i itself is independent of f in this
particular family; Z and b are not. Formula (4.2), rather than
homogeneous lifts inside the cavity, is used throughout.

The complete sphere Wronskian is unchanged by the interior maps.
With the ordinary far-field columns F^lift, it gives exactly

    b_j=4π(F^lift)_j(-d).                              (4.3)

This is the load identity of accepted be009 P§5 and R35 (6.4).
The sphere is outside every moment source. Its incoming factor is
the prescribed p, so (4.3) cannot be replaced by free three-component
data or independently chosen mouth loads.

For a vector zeta∈C³, set w_zeta=Σ_j zeta_j w_j. Its moment vector
is zeta, and the real densities defining ℓ_i imply
ℓ_i(conjugate(w_zeta))=conjugate(zeta_i). By (4.1),

    B(w_zeta,conjugate(w_zeta))=zeta*Z zeta.

For real f the volume coefficients J_f,K_f are real. The imaginary
part of this form is minus the complete outgoing flux on the
sphere, namely -k||F^lift zeta||_(L²(S²))². Polarization gives

    (Z-Z*)/(2i)=-k(F^lift)*F^lift.

Since Z^T=Z, its Hermitian imaginary part is entrywise real
symmetric. Therefore

    G=(F^lift)*F^lift is real symmetric,
    Z=Re Z-ikG,
    M=A(f)-ikGhat(f),          A(f)=Re M(f).             (4.4)

These identities also hold for real E parameters by continuity
from smooth functions, or directly by weak energy. No radiation
positivity for complex parameters is invoked.

The full normalized far-field Fhat is a bounded component of H.
By (3.4),

    ||Fhat(f)-Fhat(0)||_(L²)≤C||f||_E.

If K_F bounds ||Fhat(0)||_(L²), the elementary matrix estimate is

    ||Ghat(f)-Ghat(0)||
       ≤(2K_F+C||f||_E)C||f||_E.                       (4.5)

Choose an independent positive r so the right side is at most
g_m/4 for ||f||_E<r. Then (1.3) gives

    Ghat(f)≥(g_m/4)I                                  (4.6)

on the whole real ball for every h in the common interval.
Every cross term enters (4.5); no individual receiver positivity
or diagonal substitute is used.

The actual varying A(f) is real symmetric. For any zeta∈C³,
zeta*A(f)zeta is real, regardless of how A depends on f. Thus

    |zeta*M(f)zeta|
       ≥|Im(zeta*M(f)zeta)|
       =k zeta*Ghat(f)zeta
       ≥(kg_m/4)|zeta|².

Cauchy–Schwarz implies |M(f)zeta|≥(kg_m/4)|zeta|. In dimension
three this gives invertibility and

    ||M(f)^-1||≤R_*=4/(kg_m).                          (4.7)

This proves the required inverse for the fixed-knob slice with
A(f) varying. It uses neither Re M=A_m away from zero nor the
vanishing of any derivative of A. The raw Z=t²M inverse still
has its t^-2 normalization, and no uniform full forcing inverse
has been asserted.

Define

    c(f)=M(f)^-1β(f),            α(f)=t^-1c(f).         (4.8)

Then Zα=b exactly. Substituting (4.8) into (4.2) cancels every
source. The field

    U=v^phys+Σ_jw_j^physα_j                            (4.9)

has zero trace on the complete wall, solves homogeneous Helmholtz
on the entire own exterior, and has the original coefficient-one
incident plane and an outgoing scattered part. Complete exterior
uniqueness, accepted edce6d1507222d53 part 1, identifies (4.9)
with the actual U_(D_h^fix(f)) everywhere in that exterior.
In particular on the fixed observation pair,

    Uobs(f)=V(f)+H(f)c(f).                             (4.10)

All three resonant coefficients, full background and large
cavity amplitudes remain. Equations (4.1)–(4.10) are a physical
reconstruction for every smooth real f in the common ball;
they are not a finite-dimensional model postulated in place of
the scattering field.

The normalized complex-matrix Neumann observation in author R36
P§3 is consistent with this proof: (2.8) and the bounded inverse
at zero would give it after an additional fixed shrink. We do
not need that author claim or a physical interpretation of a
complex Gram. The real energy proof (4.4)–(4.7) already covers
the entire chosen real parameter ball.

## 5. Actual inverse and product derivatives through order three

All differentiations in the rest of the proof hold u exactly equal
to u_h. They are derivatives of the independent f family constructed
above, not derivatives along a retuned branch with terms deleted.

On a slightly larger real ball than the eventual conclusion ball,
(3.4) gives uniform bounds through order three for H,V-V_aux,β,M.
The Gram positivity (4.6) and inverse bound (4.7) hold throughout
that ball. Matrix inverse differentiability follows directly from

    R(f+e)-R(f)=-R(f+e)[M(f+e)-M(f)]R(f),
    R=M^-1.                                           (5.1)

For example, (5.1) first gives continuity and a Lipschitz bound,
then division by a scalar increment and the C¹ remainder of M gives

    R_[a]=-R M_[a] R.

Further differentiation is justified because every factor is
continuous and differentiable. For complete clarity the second
and third derivatives are

    R_[a,b]=R M_[a]R M_[b]R+R M_[b]R M_[a]R
                                           -R M_[a,b]R,

    R_[a,b,e]=-R M_[a,b,e]R
       +Σ_(I,J) R M_[I] R M_[J] R
       -Σ_(i,j,l) R M_[i]R M_[j]R M_[l]R.             (5.2)

In the middle sum, (I,J) ranges over the six ordered complementary
splits of {a,b,e} of sizes (2,1) or (1,2). In the last sum,
(i,j,l) ranges over all six permutations of (a,b,e).
This includes derivatives of every occurrence of the inverse.
Continuity of these formulas proves C³, not merely directional
differentiability. Their norms are bounded uniformly by (3.4),(4.7).
No extension of real physical positivity to complex f is used.

It is convenient to retain the complete coefficients through
Mc=β. With brackets denoting f derivatives at any base,

    c_[a]=R(β_[a]-M_[a]c),

    c_[a,b]=R(β_[a,b]-M_[a,b]c
                       -M_[a]c_[b]-M_[b]c_[a]),

    c_[a,b,e]=R(β_[a,b,e]-M_[a,b,e]c
       -M_[a,b]c_[e]-M_[a,e]c_[b]-M_[b,e]c_[a]
       -M_[a]c_[b,e]-M_[b]c_[a,e]-M_[e]c_[a,b]).      (5.3)

These are full derivatives of the exact load equation. They retain
the variations of the real Schur part as well as the Gram part.

Here is a quantitative bound that pays every product. Increase
K≥1 so it bounds all derivatives of M,β,H,V-V_aux through order
three on this ball, in their relevant multilinear norms. Let
C_0=R_*K and recursively put

    C_1=R_*K(1+C_0),
    C_2=R_*K(1+C_0+2C_1),
    C_3=R_*K(1+C_0+3C_1+3C_2).                         (5.4)

Equations (4.8),(5.3) give |c|≤C_0 and
||D^j c||≤C_j, j≤3, with no omitted t factor.

Differentiate the actual observation (4.10). The first and second
derivatives are

    Uobs_[a]=V_[a]+H_[a]c+Hc_[a],
    Uobs_[a,b]=V_[a,b]+H_[a,b]c
                    +H_[a]c_[b]+H_[b]c_[a]+Hc_[a,b]. (5.5)

The third derivative is

    Uobs_[a,b,e]=V_[a,b,e]+H_[a,b,e]c
       +H_[a,b]c_[e]+H_[a,e]c_[b]+H_[b,e]c_[a]
       +H_[a]c_[b,e]+H_[b]c_[a,e]+H_[e]c_[a,b]
       +Hc_[a,b,e].                                  (5.6)

Thus valid uniform bounds for derivative orders 1,2,3 are

    K(1+C_0+C_1),
    K(1+C_0+2C_1+C_2),
    K(1+C_0+3C_1+3C_2+C_3),                           (5.7)

respectively. The constant incident field in V_aux has derivative
zero, and all varying complementary terms remain.

For nonsmooth f∈E, formulas (2.3),(2.5),(4.8),(4.10) define the
Banach extension. They agree with the actual material observations
for every smooth f, by §4. The maps are continuous, their derivatives
are continuous, and smooth functions are dense in E. This proves
the claimed C³ extension and its unique value on that dense set.
We assert legal C∞ material only for smooth f. All differentiations
are in the exact original Y pair.

## 6. Complete fixed-u Hessian at every base, including geometric coefficients

We now make the second derivative in (5.5) independently inspectable
from the full finite-h variational problem. Fix a real base f in the
ball. All objects on the right below are evaluated at this f.

Let B_[a]=D_fB(f)[a] and B_[a,b]=D_f²B(f)[a,b].
These contain only the fixed-u geometric derivatives; no tuning
profile moves. To specify the full geometric coefficient, set

    T=DΘ_h(f),       S=T^-1,       J=det T,
    X_a=DV_a,        X_b=DV_b.

Here V_a,V_b are the ambient extensions of directions a,b, not the
observed background. The chart is affine in f, so T_[a,b]=0.
Finite matrix differentiation gives

    S_[a]=-S X_a S,
    S_[a,b]=S X_a S X_b S+S X_b S X_a S,
    J_[a]=J tr(S X_a),
    J_[a,b]=J{tr(S X_a)tr(S X_b)-tr(S X_a S X_b)}.       (6.1)

For K=JSS^T, the complete derivatives are

    K_[a]=J_[a]SS^T+J(S_[a]S^T+S S_[a]^T),

    K_[a,b]=J_[a,b]SS^T
       +J_[a](S_[b]S^T+S S_[b]^T)
       +J_[b](S_[a]S^T+S S_[a]^T)
       +J(S_[a,b]S^T+S_[a]S_[b]^T
                    +S_[b]S_[a]^T+S S_[a,b]^T).       (6.2)

Insert (6.1)–(6.2) into (2.3): B_[a] has volume coefficients
K_[a],J_[a], and B_[a,b] has K_[a,b],J_[a,b], with the same
-k² sign on the mass term. The sphere term has zero derivative.
All these derivatives are supported in N and are bounded by the
products of the relevant E norms. In particular an affine ambient
graph does not imply B_[a,b]=0.

The lift derivatives w_j,[a] and w_j,[a,b] lie in W_h because
the moments are fixed. They are uniquely determined on the
ENTIRE complement by

    B(w_j,[a],z)=-B_[a](w_j,z),

    B(w_j,[a,b],z)=-B_[a,b](w_j,z)
       -B_[a](w_j,[b],z)-B_[b](w_j,[a],z),
                                                    z∈W_h.       (6.3)

The complementary background derivatives obey

    B(v_[a],z)=-B_[a](v,z),

    B(v_[a,b],z)=-B_[a,b](v,z)
       -B_[a](v_[b],z)-B_[b](v_[a],z),
                                                    z∈W_h.       (6.4)

There is no derivative of L_p; its evaluation on the varying
lifts, however, does have derivatives. Define

    H_[a]=t^-1O_a w_[a],
    H_[a,b]=t^-1O_a w_[a,b],
    V_[a]=O_a v_[a],           V_[a,b]=O_a v_[a,b],
    β_[a]=t^-1L_p(w_[a]),     β_[a,b]=t^-1L_p(w_[a,b]). (6.5)

The operator O_a in (6.5) uses the fixed auxiliary torus, so its
own derivative is zero. Moving receiver geometry is contained in
w_[a],w_[a,b]; no receiver derivative is discarded.

Moment orthogonality yields the exact Schur derivatives

    Z_[a],ij=B_[a](w_i,w_j),

    Z_[a,b],ij=B_[a,b](w_i,w_j)
       +B_[a](w_i,[b],w_j)+B_[a](w_i,w_j,[b]).          (6.6)

Their symmetric version is

    Z_[a,b],ij=B_[a,b](w_i,w_j)
       -B(w_i,[b],w_j,[a])-B(w_i,[a],w_j,[b]),          (6.7)

by (6.3). This exhibits both complete complementary resolvents
and makes the symmetry in a,b explicit. All bilinear pairings
in (6.6)–(6.7) have no complex conjugation.

At f=0, (6.6) also has the physical exposed-wall form

    Z_[a],ij=∫_P a κ_iκ_j dS,
    κ_j=∂_(ν_C)w_j^0|P.                              (6.8)

For the sign, on the source-free support of V_a the first form
variation is the divergence of

    V_a(∇w_i·∇w_j-k²w_iw_j)
       -(V_a·∇w_i)∇w_j-(V_a·∇w_j)∇w_i.

At the inner fluid boundary its outward normal is -ν_C. The zero
Dirichlet traces reduce the boundary flux to +aκ_iκ_j. The compact
support removes outer terms. This is the same calculation as
accepted R35 (8.2), now used for fixed u. It demonstrates concretely
that

    A_[a],ij=t^-2 Re∫_P aκ_iκ_j dS

is generally a retained quantity, not a zero imposed by a tuning
constraint. There is no need to assert it is nonzero for the
particular chosen design.

Put F=Fhat for the following two identities only, and use * for
the full L²(S²) adjoint. Real-parameter differentiation of (4.4)
gives

    Ghat_[a]=F_[a]*F+F*F_[a],

    Ghat_[a,b]=F_[a,b]*F+F*F_[a,b]
                       +F_[a]*F_[b]+F_[b]*F_[a].      (6.9)

All three columns and all entries of these products are kept.
Moreover the exact load identity differentiates as

    β_[a]=4πF_[a](-d),
    β_[a,b]=4πF_[a,b](-d).                             (6.10)

Thus M_[a]=t^-2Z_[a]=A_[a]-ikGhat_[a] and
M_[a,b]=t^-2Z_[a,b]=A_[a,b]-ikGhat_[a,b]. Equations
(6.3)–(6.10), (5.3), and (5.5) determine the full actual linear
and quadratic coefficients from the original fixed-u problem.
They include all geometric coefficient terms, all lift and
background derivatives, all load derivatives, both receiver
derivatives, and all radiation cross terms. None of A_[a],
A_[a,b] has been set to zero.

## 7. Identification with the actual normal-graph shape derivatives

For smooth f₀,a,b and fixed positive h, the full reference fields
and their parameter derivatives are smooth up to the wall.
To justify differentiating the trace, use the fixed-space
difference equations (6.3)–(6.4), or the corresponding equation
for the reconstructed full field, on that fixed smooth domain.
Their coefficients and sources depend smoothly in every fixed
spatial norm on the finite smooth parameters. The local
Dirichlet estimates of accepted 9c6765 Part I §§0–1, applied
to difference-quotient remainders, give convergence in each
fixed Sobolev order on a smaller wall collar. Sobolev embedding
then permits the trace differentiations below. The constants
in this identification may depend on fixed h and the chosen
smooth directions; the uniform E→Y bounds were already paid
in §§2–5 without such constants.

At the original base put D=D_h^0, U=U_D and q=∂_νU. On P the
boundary embedding is exactly

    x_(s,t)(y)=y+(s a(y)+t b(y))ν_C(y),

and elsewhere its velocity is zero. The mixed acceleration
of this embedding is zero. Define the Eulerian first derivatives
W_a,W_b on compact subsets of G_D. Differentiating the homogeneous
physical equation, and using the unchanged incident plane and
complete outgoing sphere condition, shows that W_a,W_b are
outgoing homogeneous solutions. Differentiating
U_(s,0)(x_(s,0)(y))=0 gives

    W_a|Γ_D=-a q,          W_b|Γ_D=-b q.                (7.1)

Complete outgoing uniqueness from edce6 part 1 therefore gives
W_a=E_D[-aq], W_b=E_D[-bq]. This identifies the ordinary DF with
the fixed-u actual shape solution, not with a retuned derivative.

Let Q_ab be the Eulerian mixed second derivative. It is again an
outgoing homogeneous solution. Twice differentiating the exact
zero trace, with the displayed affine embedding, gives

    Q_ab|Γ_D=-a∂_νW_b-b∂_νW_a-ab∂_(νν)U.             (7.2)

At a smooth zero Dirichlet wall the Fermi-coordinate Laplacian is
∂_(νν)+H_Γ∂_ν+Δ_Γ. Since U|Γ=0, Δ_Γ(U|Γ)=0 and k²U|Γ=0.
The homogeneous equation implies

    ∂_(νν)U=-H_Γq.

Substitution into (7.2) proves exactly

    Q_ab=E_D[-a∂_νW_b-b∂_νW_a+H_Γqab].                (7.3)

No derivative of the transported normal has been omitted:
(7.2) differentiates a scalar value along the fixed original
normal graph. There is no acceleration term in that graph.
The derivatives of the moving normal would enter a differentiated
conormal, which is a different quantity. For the diagonal direction
the trace is -2a∂_νW_a+H_Γqa². No gradient-square correction or
independent second compensator is inserted.

On the fixed observer the ambient chart is identity, so these
Eulerian derivatives equal the derivatives of (4.10). Thus
(7.1)–(7.3) and the complete coefficient formulas (5.5) describe
the same derivative, with every source/receiver/Gram/background
effect present in its solution. This proves (S3).

For precision at a nonzero smooth base f₀, write D₀=D_h^fix(f₀),
Γ₀=∂D₀, ν₀ its material normal and U₀ its actual total field.
At a point x₀(y)=y+f₀(y)ν_C(y) in the moved patch put

    X_a(x₀(y))=a(y)ν_C(y),       X_b(x₀(y))=b(y)ν_C(y),
    ρ_a=X_a·ν₀,                ρ_b=X_b·ν₀,

extending the vector fields by zero on the other wall pieces.
These are the actual fixed-chart velocities; they can have
tangential components relative to Γ₀. The embedding
x₀+sX_a+tX_b still has zero mixed acceleration. Its first and
second Eulerian derivatives satisfy

    W_a=E_(D₀)[-q_(D₀)ρ_a],
    Q_ab=E_(D₀)[-X_a·∇W_b-X_b·∇W_a
                              -D²U₀[X_a,X_b]].        (7.4)

The same scalar trace calculation proves (7.4), retaining both
tangential components and the full spatial Hessian. In particular
one must not reuse (7.3) with untransported a,b at a nonzero graph
as if ν_C were the new unit normal. Formula (7.4), or equivalently
(5.5)–(6.10) at f₀, is the complete arbitrary-base Hessian.
The uniform norms of its observed result are (5.7).

For general E directions the observed first and second derivatives
are the continuous multilinear extensions established in §5.
We do not impose a new classical high-order conormal regularity
claim on nonsmooth E elements. In particular q may vanish anywhere
on P without affecting the proof.

## 8. Uniform radii, full Taylor remainder, and eligible specialization

All constants can be chosen in an order independent of h:

1. Freeze the accepted design, k,d,p, all six profiles and roots,
   B,C,δ,K,η, the chosen R35 support P,P⁺,N, ambient cutoffs and E.
   Use the same admissible fixed auxiliary C_a as in R35, or a
   fixed admissible one satisfying its already available margin.
2. From be009 choose one sufficiently small baseline h interval
   on which (1.1)–(1.4) and all support separations hold, with fixed
   constants. These are uniform eventual conclusions at the one
   fixed design.
3. Choose the independent coefficient/complement ball in §2,
   reduce it for the fixed graph geometry and the C_a containment,
   and keep a smaller ball inside it for the uniform Cauchy
   derivatives. These choices use only those uniform constants.
4. Reduce a real ball inside that derivative ball so (4.5)≤g_m/4.
   Denote a still smaller positive radius by r_fix, leaving
   a positive independent margin to the larger balls.
5. Finally reduce h_fix, if necessary, to the minimum of the
   finitely many baseline and geometric thresholds. Use (5.4)–(5.7)
   to choose a single C_fix dominating all claimed constants.

No radius is chosen after a particular h has been selected.
The construction does not require the original u_h values for
different h to agree. For each h they are held fixed throughout.

Let Uobs be the C³ affine observation in (4.10). Its derivatives
of positive order are Y-valued. The fixed ball is convex, and
integrating DUobs along the segment from zero to f gives

    ||Uobs(f)-Uobs(0)||_Y≤C_fix||f||_E.

The derivative estimates in (S1) follow from (5.7). For any f₀
and a with the closed segment in the ball, the exact Banach-valued
integral remainder is

    Uobs(f₀+a)-Uobs(f₀)-DUobs(f₀)[a]
                   -(1/2)D²Uobs(f₀)[a,a]
      =(1/2)∫_0^1(1-τ)²D³Uobs(f₀+τa)[a,a,a]dτ.        (8.1)

The right side has norm at most C_3,obs||a||_E³/6, where C_3,obs
is the third bound in (5.7). This is in the full unchanged Y,
including the original O_η and every FF4 direction. It proves
(S2), in particular about every base in the smaller r_fix/2 ball.
There is no residual-dependent step choice hidden in (8.1).

For an eligible design furnished by accepted 0344a2af43a272ae,
its P§6 supplies exactly the same full complement, six-profile
root, complete same-root aperture measures, full three-column
source/load/Gram identities and positive limiting Gram as
be009, after its finite row edit and all design choices have
been frozen. Its P§7 gives fixed exposed neighborhoods separated
from all final endpoints and entire routes. Choose the present
support and ambient collar compactly in such an admissible
neighborhood, or use any previously fixed eligible R35 support.
These meet the precise hypotheses used in §§1–2. Its fixed design
constants may be small; their positivity, not uniformity over
different designs, suffices. Hence the same proposition applies
to that final design. No new exposed-zero persistence, phase
bound or physical response theorem is inferred.

## 9. Stress tests and exact conclusion boundary

The following checks isolate the distinctions needed in this proof.

* The inverse estimate (4.7) allows arbitrary variation of the
  actual bounded real symmetric A(f) within the proven family.
  It uses only symmetry and the proven positive full Gram.
  At the derivative level A_[a],A_[a,b],A_[a,b,e] remain inside
  every M derivative in (5.2)–(5.6). The retuned simplification
  Re M derivatives =0 has not been used.
* Only the complete zero-moment inverse is uniform in §2.
  The full field reconstruction still has α=t^-1c. The observed
  cancellation uses H=t^-1O_a w with O_a w=O(t), not a uniform
  full inverse for arbitrary cavity forcing.
* The first local t factor is derived from actual same-root
  complete aperture total variation and separated kernels.
  The second local t factor is propagated throughout the
  whole coefficient ball by the complementary resolvent.
  Without the support separation, (2.7) would not give t².
* The aperture variation has h^(3/2), but a changing housing
  kernel can produce order-one normalized receiver derivatives.
  The fixed O_a and full d_j/t bound correctly pay them;
  (2.10) is never used to claim a falsely small whole receiver.
* Real Gram positivity applies to real parameters. Complex
  coefficient balls in §§2–3 give derivative estimates only.
  No complex material, positive complex Gram, or physical
  complex-energy argument enters the proof.
* The normal graph convention fixes the original ν_C and has
  zero mixed wall acceleration. The generally different
  arbitrary-base velocities are explicitly retained in (7.4).
  The complete weak-form Hessian retains B_[a,b], source
  feedback, all three columns and all Gram/load derivatives.
* The bounds are for one frozen design. Their constants and
  r_fix can deteriorate with route clearance, support size,
  the complement inverse or g_m. They do not compare an
  actual seed residual to its own affordable radius.
* The output is the exact original Y. No N37 complex-direction
  far-field norm, uniform pseudodifferential kernel theorem,
  prescribed oscillatory carrier, signed tensor moment problem,
  target inverse or two-body descent has been proved here.

This completes the internal argument for the entire fixed-original-
knobs proposition. The author audit identifies no unpaid step in
this restricted forward budget. That is an author conclusion,
pending any separately authorized whole-object verification;
it is not a new fact or a solution of the project's original
CB uniqueness/counterexample problem.


===== RESULT.md — COMPLETE =====

# Result: fixed original knobs, complete localized forward budget

execution_backend: PHAROS. stage11r2b round37.
Status: AUTHOR_UNVERIFIED — complete affirmative internal proof.
No fact_submit or gate was authorized or performed. No new fact is claimed.

The proposed result is an h-independent C²-to-the-SAME-Y C³/Taylor
budget for the actual map
F_h^fix(f)=U_(D_h(f,u_h))-U_(D_h(0,u_h)).
All six physical knobs remain exactly at their original u_h values
for each h. No common h-independent six-vector is assumed.

One complete S/P now reconstructs the accepted R35 prebranch input
on s=0 and proves the new map's full reconstruction and estimates.
The retained real Schur matrix is A(f)=Re(Z(f)/t_h²), with A(0)=A_m.
It varies with f. The full positive radiation Gram gives

    M(f)=A(f)-ikGhat(f),      Ghat(f)≥(g_m/4)I,
    ||M(f)^-1||≤4/(kg_m).

The estimate only needs A(f) real symmetric. Its first, second and
third derivatives remain in every inverse and coefficient derivative.

The complete mechanism is paid internally:

* The same-root full aperture TV and the fixed separated kernel give
  one local O(t_h) lift factor. The complete complement resolvent gives
  the second throughout the independent graph ball. The exact two-sided
  Schur identity yields Z(f)-Z(0)=O(t_h²||f||C²).
* The full normalized receiver, original load and background are
  controlled on a coefficient ball before physical reconstruction.
  The fixed auxiliary observation operator preserves the entire
  original O_η, the same K and all complex FF4 data.
* Every moment source cancels in U=v^phys+w^phys α, with
  α=t_h^-1M^-1β. The original b=4πF_lift(-d), full three-column Gram,
  its cross terms, and large cavity amplitudes are retained.
* Explicit inverse, Mc=β and observation product rules through order
  three pay the actual C³ budget. Full first/second geometric
  coefficients and complete complementary equations identify the
  entire fixed-u Hessian.
* At the original base, DF[a]=Obs E_D[-qa] and
  D²F[a,b]=Obs E_D[-a∂νW_b-b∂νW_a+H_Γqab].
  At every smooth nonzero base the complete fixed-chart velocities
  and tangential components are retained in P(7.4).
* The full quadratic Taylor remainder is cubic in the fixed C² norm
  about every base of the smaller independent ball. Smooth shapes
  remain legal CB with connected complete shell and gap at least δ/2.

The author audit identifies no new unpaid PDE, receiver, source,
Gram or observation-norm hypothesis for this restricted forward
problem. This is a complete author proposition, not an accepted
corollary obtained by renaming retuned R35 S5.

Native accepted dependencies are edd0edcc980e8fcc, be009316fe50f7a8,
9c6765dbbdd8695f and edce6d1507222d53. The final finite design of
0344a2af43a272ae is an eligible specialization; its exposed zeros
are not asserted to persist under deformation.

R36 aaf41e13aec2cb9c remains AUTHOR_UNVERIFIED at retrieval. Its
independent product-family observation was read as author method,
and its complete native evidence was bound exactly to the prior
local artifact. No R36 conclusion is a premise, repaired, declared
false, or declared impossible here. Its common retuning drift and
positive-tensor moment question retain their separate status.

The new budget matches the ordinary fixed-u first shape derivative.
It supplies no prescribed carrier, signed high-frequency theorem,
positive-tensor feasibility, actual target inverse, changing-design
price, residual-to-radius comparison, two-body descent, iteration
or original equal-FF4 pair. N47/N48, R19 and A48 remain separate.

Route worth continuing: yes — this is a concrete completed forward
consumer for a different parameter choice. Recommended next step:
main may commission a whole-object independent reading of this S/P
and then decide on any verification. This round does not initiate
either action. The assigned natural stopping boundary is its report.



===== SOURCE_READINGS.md — COMPLETE =====

# Source readings and native dependency binding

execution_backend: PHAROS. stage11r2b round37, 2026-10-22 UTC.
This ledger records personal access and precise use, not correctness.

## Task and shared direction

TASK.md was read in full at entry and again after the complete draft.
The assignment remained fixed original u_h, the complete physical
C²-to-same-Y C³ budget, full normal-graph derivatives, and a natural
report boundary. It expressly forbids fact_submit/gate, new actors,
computation and an automatic successor. No such action was taken.
TASK_SNAPSHOT.md is the exact copied assignment, SHA-256:
b2d47146760d32fd622c421a96e1e8230d748bd6a58e6313eab6af4a8a575fb7.

Read ../../PROBLEM.md in full, preserving the preassigned k,d,
unit incident p, complete original CB conditions and FF4.
Read ../../expert_guidance/GUIDANCE.md lines 1–100 and 275–335,
including the current 10:15 synthesis, inherited 10:45:31 control
and 14:15:31 macro anchors, historical-credit instructions and
Do not cite section. This is not a claim to read the entire
historical guidance. These anchors are not a new worker deadline.

Read the entire specifically assigned
../../control/focus-review-1200-20261022/FIXED_KNOBS_FORWARD_APPLICABILITY.md.
SHA-256:
b75ffc87ec329f3f4561c27e73c6fd095855073710a821d21eae618f333aa102.
Its status is POSITIVE_APPLICABILITY_ADVICE_ONLY. It supplied the
precise question and source locations, not a theorem or hypothesis.

The private memory tail of this worker was read, including R35/R36
and prior cost boundaries. Indexed native gm_search recalled main
plan cd6429c012193d40 and the accepted R35 outcome. Native gm_get
read that plan in full. A targeted verification search retrieved
67058e3cc59aa357 with verdict correct and fact_id edd0edcc980e8fcc.
Native fact_search was used before proving; R35 was the relevant
accepted hit and no already accepted fixed-knobs theorem was used.
An initial broad output was truncated and was not counted as a
complete read; all carrying sources were recovered in bounded reads.

## Personally read accepted sources

1. edd0edcc980e8fcc — R35.
   Fresh native fact_get(with_proof=true) returned the whole S/P and
   its three direct predecessors. The entire S and P were personally
   read. Proof displays covered 1–328, 329–660 and 661–end, including
   the retuned branch and its actual derivative simplification.
   The original local S and P were compared to the fresh native
   strings: both equal native plus exactly one terminal LF.

   Used scopes: S7 and P1–415 for independent (f,s), whole complement,
   two local lift factors, exact two-sided Schur, aperture traces,
   coefficient derivatives, original complex observer, normalized
   receiver/load/background. P505–597 for all-real-product source
   reconstruction and full Gram positivity. The fixed-knobs versions
   of the later reconstruction, inverse, C³ and Taylor conclusions
   are proved afresh in new P§§4–8. R35 Re M derivative simplifications
   in its retuned branch are explicitly NOT transferred.

2. be009316fe50f7a8.
   Fresh whole native S/P fetched. Entire S personally read. P ranges
   1–125, 194–527 and 714–944 personally read; the middle range was
   recovered as 194–314 and 315–527 after a merged display truncated.
   These cover fixed observation construction, actual finite geometry
   and six supports, entire complement, exact outgoing root, moment
   sources and linked original load, full Gram, full aperture cells
   and same-root TV transfer, normalized receivers and positive Gram.

   Used exactly as a frozen finite-design input. Its long curved
   transmission proof 528–713 and final cavity-zero section were
   fetched but not reread this round; their accepted conclusions are
   used at the precise carrying scope in §§4–8. No claim of rereading
   the entire 1096-line proof is made.

3. 9c6765dbbdd8695f.
   Fresh whole native S/P fetched. Entire S read. P169–414 personally
   read for full outgoing inverse, fixed-boundary regularity, physical
   first derivative, complete Green/Poisson reciprocity and off-diagonal
   smoothness. P864–1125 read for actual ambient weak form, unchanged
   plane load, matrix coefficient dependence and local regularity.

   No generic-transversality or X conclusion is used. Its stronger
   C⁶-to-C¹ conormal framework is not relabeled as a C² theorem.
   The present uniform C²-to-Y assertion comes from the complete
   complement, normalized difference estimates and fixed separated
   observation operator. Its smooth fixed-h regularity is used only
   to identify physical first/second trace derivatives in new P§7.

4. edce6d1507222d53.
   Fresh whole native S/P fetched. S1–165 and P1–366 were personally
   read, including the complete source/Green normalization, exterior
   uniqueness, wall regularity and original density. P525–562 read
   for the complete two-outgoing flux identities.
   Only part 1 and the complete fixed exterior conventions are used.
   Translation/rotation inequalities and conditional two-wall
   conclusions are neither used nor claimed fully reread.

5. 0344a2af43a272ae.
   Fresh whole native S/P fetched. Entire S and P396–end personally
   read. P§6 checks that its final finite edited design has the
   accepted be009 complement, six-control root, same-root full
   aperture TV, full source/load/Gram and positive Gram margins.
   P§7 checks fixed exposed neighborhoods separated from final
   mouths and routes. This supplies only eligibility of the
   specialization, not a new exposed-zero or phase conclusion.

Every accepted native source retains its historical AUTHOR text.
Its fact-graph identity is the accepted status. No historical header
has been edited to manufacture or revoke correctness.

The new sources/ S/P snapshots equal the native strings plus exactly
two terminal LF characters (the file tool added a blank terminal
line). This was checked for every one of the ten snapshots, with
exact equality after only terminal-LF normalization. There are no
interior textual changes. SOURCE_BINDINGS.json records these checks.
SOURCE_SHA256SUMS records the current snapshot bytes. Native strings
and the earlier original R35 packet are not asserted byte-identical
without specifying those LF differences.

## Author awareness and methodological credit

R36 aaf41e13aec2cb9c was fetched natively: kind proof_attempt,
status unverified, fact_id null. Its 94,795-character evidence was
compared exactly to this worker's prior
C_RETUNED_SIGNED_PHASE/NATIVE_GM_EVIDENCE.md; equality was true.
Personal mathematical reading this round was P165–311: its independent
product-neighborhood consequence and complete physical derivatives.
The rest of that prior packet was not reread this round. Its earlier
round reading is not represented as a fresh full read.

R36 supplied author method awareness; new P carries the required
fixed-slice argument internally using accepted R35/native inputs.
No R36 theorem is used as a fact, no gate is performed on it, and
its retuned drift/moment feasibility is not decided here.

The full original three-mode/source/passivity credit of C049/C050
passes through be009/R35. C127's fixed-body response and C093–095's
full real-wall inverse/original-plane/joint-degree mechanisms retain
their historical scope; none is newly invoked as a whole-CB inverse.
The present proof imports no unaccepted N41, R16 or R17 estimate.
The N47/N48, R19 and A48 tasks are respected as separate questions;
their unpublished proofs and sibling private memories were not read.

Query-memory, obtain-immediate-conclusions and direct-proving skills
were read and applied as procedures. The complete proof, rather than
a sequence of routine algebra facts, is the single author result.
No new external mathematical result was imported, so no web/Matlas
reading or new external reference is claimed. Citations within the
accepted source proofs remain their source history; they are not
represented as newly consulted papers.

The actual backend calls were native Pharos fact_get, fact_search,
gm_search, gm_get and gm_add, plus local file/clock operations.
No installed CLI version was inferred from private configuration.
No fact_submit, mathematical computation, new actor, external message,
upload, fact edit, root-strategy edit, model/account/Goal/2D change
or automatic successor was performed. File comparisons and SHA-256
are provenance checks, not mathematical verification.



===== SELF_AUDIT.md — COMPLETE =====

# Self-audit of the complete fixed-knobs proposition

execution_backend: PHAROS. stage11r2b round37.
Status: AUTHOR_SELF_AUDIT. This is not an independent review or verdict.

## Exact task and proof dependency audit

The object is the actual map with u=u_h at every f, separately for
each small h. It does not say that u_h is independent of h.
The support, ambient Φ_f and E are the same admissible R35 choices;
an editorial pass made this explicit and retained the same auxiliary
C_a, rather than selecting a new chart during the proof.
The original K, η, complex field and complete FF4 are retained.

Only native accepted edd0edcc980e8fcc, be009316fe50f7a8,
9c6765dbbdd8695f, edce6d1507222d53 and the eligible0344 specialization
supply mathematical premises. R36 and the applicability card are
awareness. R35's old AUTHOR headers remain unchanged in the snapshots;
native identity establishes their predecessor status.

The whole R35 proof was read, including the retuned branch. The
new P does not invoke its retuned S5 for a different map. Sections
1–3 display and justify the independent inputs on s=0; §§4–8
supply the different physical reconstruction and derivatives.

## Carrying mathematical transitions

| Obligation | Where paid | Audit finding |
|---|---|---|
| Complete three-mode/cavity/tube/exterior complement | P1.1, 2.5–2.6 | W_h is the full zero-moment space; no cutoff |
| Baseline localized t | P1.2–1.4 | Actual same-root TV plus separated full fixed kernel |
| Second localized t | P2.6–2.8 | Exact lift resolvent before two-sided Schur pairing |
| Nonlinear normalized derivatives | P2.11, 3.4 | Bounded holomorphic coefficient maps on independent balls |
| Full physical aperture variation | P2.10 and following | Physical area fixed; all traces and h^(3/2) retained |
| Original complex observer | P3.1–3.2 | Original 2η margin pays same O_η on fixed C_a |
| All original load | P3.3–3.4, 4.3 | Fixed L_p, b=4πF_lift(-d), not free data |
| Full Gram positivity | P4.4–4.6 | Real parameter energy and all cross terms |
| Varying real Schur inverse | P4.7 | z*A(f)z real; no constancy or vanishing derivatives |
| Moment-source cancellation | P4.1–4.10 | Every source retained and cancels in exact total field |
| Large cavity amplitudes | P4.8–4.10 | α=t^-1c remains; actual receiver compensates |
| Three inverse and product derivatives | P5.1–5.7 | Explicit permutations, coefficient recurrence, norm recursion |
| Complete geometric Hessian | P6.1–6.7 | J_ab, inverse derivatives and B_ab all present |
| Gram/load/receiver/background Hessian | P6.3–6.10 and 5.5 | Full finite-h source correlations retained |
| First actual shape derivative | P7.1 | Outgoing E_D[-qa] for fixed original plane |
| Normal-graph mixed Hessian | P7.2–7.3 | Exact affine boundary trace, curvature sign checked |
| Arbitrary nonzero base | P7.4 | Original graph velocity transported with tangential part |
| Whole-ball same-Y cubic remainder | P8.1 | Integral remainder of actual C³ map |
| Uniform h choices and geometry | P2.1–2.2, P8 | Constants before individual h; connected shell and δ/2 |

## Detailed failure tests

1. Let A(f) vary in any real symmetric direction. The imaginary
Hermitian quadratic form of M=A-ikGhat is still -k z*Ghat z,
so the inverse proof does not use A'=0. At derivative level
M_[a]=A_[a]-ikGhat_[a], and all higher A terms remain in P5.
The explicit first exposed derivative in P6.8 reinforces this.
No claim of actual nonzero A derivative is needed.

2. Holding only the ambient controls fixed does not freeze the
receiver, b, Ghat or v. Their derivatives are solved by P6.3–6.5,
and the physical second coefficient retains every term in P5.5.
No argument infers small normalized feedback from a small raw
knob variation; the knobs have exactly zero variation here.

3. The weak Neumann radius is applied only to the complete
complement. A full arbitrary forcing inverse would still see
the resonant t^-2 scale. The proof has no such stronger claim.

4. Cauchy estimates are applied before a physical normalized
inverse and only to bounded holomorphic coefficient maps.
Real Gram energy is never asserted for complex shapes.
The real inverse derivative uses the exact resolvent identity.

5. The full old cavity lift divided by t is not H¹-bounded.
Only its baseline exterior observation and the paid complete
difference divided by t are used. This is checked explicitly
in P3, not hidden inside an operator symbol.

6. The full aperture trace difference is small in TV, but the
housing kernel moves. The proof avoids using the old kernel
for the new exterior; the fixed C_a trace operator pays the
entire receiver. This is why receiver derivatives are bounded,
not falsely O(h^(3/2)).

7. For the original normal graph, differentiating the exact
scalar zero trace gives
Q_ab+a∂νW_b+b∂νW_a+ab∂ννU=0.
The zero trace and Helmholtz equation give ∂ννU=-H_Γq.
Thus the plus sign of H_Γqab in Q_ab is consistent. No moving
normal derivative or gradient-square term belongs to this
scalar graph acceleration convention. At f₀≠0, P7.4 keeps
the actual nonnormal vector velocities and full Hessian.

8. Smooth fixed-h elliptic estimates identify derivatives
but are not used for the uniform E→Y norms. The latter require
only the coefficient norm, the complement estimates and the
fixed separated observer. Therefore no hidden C⁶ input or
h-dependent regularity index has been introduced.

9. The exact original incident field stays in the complementary
total field. It has derivative zero near the sphere; the
original physical source is not removed from a field equation.
Only differences are measured in outgoing Y.

10. The construction fixes a finite design before h. No source,
phase, route, Gram or chart constant is claimed uniform over
designs. No downstream target or residual is assumed payable.

## Status and remaining boundary

All listed obligations have an internal argument; this author
audit identified no precise unpaid input to the stated restricted
forward proposition. This assessment is not a fact or verifier
acceptance. The complete S/P is the reviewable result.

The result establishes no actual target inverse or price, no
signed operator/moment feasibility, no high-frequency uniform
theorem, no two-body descent or strong next-target estimate,
no residual/r_fix comparison, no convergent geometry, and no
second zero wall or original pair. It does not decide R36's
separate positive-tensor H(K)=0 question.

No gate, helper or computation was used. The complete native
awareness publication/readback and timestamped natural report
finish this assignment; no automatic successor is authorized.



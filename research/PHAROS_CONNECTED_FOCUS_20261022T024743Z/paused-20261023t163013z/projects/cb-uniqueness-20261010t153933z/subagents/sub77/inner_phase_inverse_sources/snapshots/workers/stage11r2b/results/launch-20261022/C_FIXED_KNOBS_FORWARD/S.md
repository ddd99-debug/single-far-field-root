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

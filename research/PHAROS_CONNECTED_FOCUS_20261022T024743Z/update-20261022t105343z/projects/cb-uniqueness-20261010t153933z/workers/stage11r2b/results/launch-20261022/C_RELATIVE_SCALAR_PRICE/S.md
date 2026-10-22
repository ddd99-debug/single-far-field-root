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

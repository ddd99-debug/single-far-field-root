# Actual residual, complete real adjoints, and the unpaid backscatter test

execution_backend: PHAROS. Worker closureadjoint, round 1.
Status: AUTHOR_RESEARCH / UNVERIFIED. No native fact submission is authorized
in this expansion probe. This is one integrated reduction and scope audit,
not an accepted range theorem for ordinary or retuned controls.

## Objects and norms

Fix k>0 and d in S² before geometry, and keep p(x)=exp(ik d·x) with
coefficient one. Let D and B be strictly nested actual legal CB materials:
nonempty bounded path-connected open sets, complete compact connected smooth
embedded one-sided boundaries, and connected own exteriors. Write
Γ=∂D, Σ=∂B, Ω=B\closure(D), and assume Ω is connected. Normals ν and N point
from the corresponding material into fluid. Every surface integral uses
physical area. All of Ω, including every cavity, tube and other hidden fluid
part, is retained. Freeze a finite positive-h member of the accepted
affc6ad13adab66d family, or any pair with these properties inside |x|<44/k.
The outer B in that accepted family is fixed. No h→0 material is used.

For E=D,B let U_E=p+s_E be the actual sound-soft total field and
q_E=∂ν_E U_E on its complete wall. Let E_E^± be its complete outgoing and
incoming exterior Dirichlet solvers; E_E^-g=conjugate(E_E^+ conjugate(g)).
For outgoing w use FF4, w(rθ)=e^(ikr)F_w(θ)/(4πr)+O(r^-2). Put

    A={50/k<|x|<52/k}, A+={46/k<|x|<54/k},
    Obs(w)=(w|A,F_w),
    X=H²(A;C)⊕H²(S²;C),
    ||Obs(w)||_X²=Σ_|α|≤2 ||∂^αw||²_L²(A)
                         +Σ_j=0² ||∇^j F_w||²_L²(S²).

Cartesian multiindices occur once. No rotational averaging or angular
truncation is made. X is regarded as real when taking real duals. X_B denotes
the closed subspace closure_X{Obs(E_B^+g):g∈C∞(Σ;C)}. The actual outputs
below lie in X_B. We make no assertion that arbitrary pairs in X are physical.
Replacing A by A+ defines Y+. The complex inner product is linear in its
first argument; its real part is the real Hilbert pairing.

Set R=Obs(U_B-U_D), e=||R||_X, T=U_D|Σ, Q=∂N U_D|Σ and
γ=k/(16π²). Thus R=Obs(-E_B^+T). Denote the FF4 map of E_B^+ by F_B^P
(the scattered far field of U_B is denoted F_B without superscript).

For a fixed integer s≥4 the ordinary control norm is the Hilbert direct sum
of the physical H^s norms of real functions on Γ and Σ, with squared norms
the sums of integrated squared covariant derivatives through order s.
Smooth controls are used for actual geometry. Their exact first derivative is

    L0(f_D,f_B)=Obs[E_D^+(q_D f_D)-E_B^+(q_B f_B)].       (1)

This is the derivative of U_B-U_D on the fixed observation set. In particular
the second factor is q_B, not Q. The actual incident load is unchanged.

## Complete adjoint and the source-sensitive residual pairing

For λ∈X'_R write λ_C(x)=λ(x)-iλ(ix). Let
K_E(y)=Obs(P_E,y), where P_E,y is the physical-area complete outgoing
Poisson kernel. Define

    a_E(y)=conjugate(λ_C(K_E(y))),   η=a_B.

These are smooth on the entire walls. The proof reconstructs the complete
PDE adjoint from both the Cartesian H² volume data and the full H² angular
data; the latter introduces a mathematical adjoint Herglotz field, never an
extra physical illumination. Let v_D,v_B be those two adjoints with the same
observation source and the same mathematical incident field, zero on their
respective complete walls, and conormals a_D,a_B. Define

    v=v_D on Ω,       v=v_D-v_B on G_B,       z=conjugate(v).

Then v is incoming, satisfies (Δ+k²)v=-η δ_Σ on G_D and v|Γ=0, and has
continuous value and same-normal derivative jump -η at Σ. Equivalently
z(x)=∫_Σ G_D^+(x,y) conjugate(η(y)) dS_y. Put t=v|Σ.

The full ordinary real adjoint and its exact target pairing are

    λ(L0(f_D,f_B))
      =∫_Γ f_D Re(q_D conjugate(a_D))
                      -∫_Σ f_B Re(q_B conjugate(η)),              (2)
    λ(R)=-Re F_z(-d)
        =-Re ∫_Σ T conjugate(η)
        =-Re ∫_Σ q_B conjugate(t),                               (3)
    γ||F_z||²_L²(S²)=Im ∫_Σ η conjugate(t).                       (4)

No quotient at any zero is part of (2). Its kernel is exactly the simultaneous
pointwise vanishing of its two real wall densities. On a nonzero-q patch
only, it may be written a_D=i b_D q_D or η=i b_B q_B with real functions b_D
and b_B. Neither function is proved constant. If a global smooth b_B happens
to exist, (4) becomes γ||F_z||²=Re∫ b_B q_B conjugate(t), whereas (3)
contains the unweighted real pairing. The distinction is essential.

Every nonradiating adjoint (F_z=0) pairs to zero with the ORIGINAL R.
Equivalently, if its shell restriction is any element of the entire complex
Dirichlet eigenspace ker(Δ+k²)∩H¹_0(Ω), its outer conormal is automatically
orthogonal to T by Green's identity. No resonant mode is deleted. This does
not assert that all adjoints are nonradiating.

## Exactly the optical scalar and its exterior quadratic projection

Let Λ_B^± be the complete DtN maps and put

    J_B=(Λ_B^+-Λ_B^-)/(2i),
    λ_D=i(Q-Λ_B^-T)=i q_B-2J_BT,
    ℓ_D(Obs(w))=Im F_w(d)-2γ Re ∫_S² F_w conjugate(F_D).

This defines a continuous real functional on X (zero on the independent
near-field component). For outgoing w on G_B it equals
Re∫_Σ w conjugate(λ_D). The complete original optical law gives

    ℓ_D(R)=Π,       ℓ_B(R)=-Π,       Π=γ||F_R||²,                 (5)
    ℓ_D(L0(f_D,f_B))
      =-2γ Re∫ F_(E_B^+(q_B f_B)) conjugate(F_R).                (6)

Thus ℓ_D is forced for the INNER shape range, but need not annihilate the
complete actual two-wall range off root. Its actual outer sensitivity is

    b_opt=Re(q_B conjugate(λ_D))=-2Re(q_B conjugate(J_BT)).        (7)

It is not the moving-observation sensitivity involving Q in native A36.

Take χ=i q_B, Z0=Obs(E_B^+χ), m_B=||q_B||²_L²(Σ)>0 and

    C_d=2γ||F_(E_B^+χ)||_L²,
    C_proj=2γ||Z0||_X/m_B,
    e0=min{m_B/(2C_d),1/(8C_proj)}.

All these constants depend only on the fixed B,k,d and the declared observer;
they are independent of the inner design and h. If 0≤e≤e0, define

    d_D=ℓ_D(Z0),  α=Π/d_D,  R_proj=R-αZ0.

Then

    d_D≥m_B/2,  0≤α≤2γe²/m_B,
    ℓ_D(R_proj)=0,
    ||R_proj-R||_X≤C_proj e²,
    (7/8)e≤||R_proj||_X≤(9/8)e.                                (8)

The corresponding Y+ error is ≤[2γ||E_B^+χ||_Y+/m_B]e². This uses the
full radiative factorization J_B=γ(F_B^P)^*F_B^P, never an inward trace
estimate from X. Projection changes an analysis target; no wall moves and
Z0 is not declared an available physical control. Its entire error remains
in a later net residual comparison.

For every λ, the exact projected source test is

    λ(R_proj)=-Re F_z(-d)-α Re∫_Σ χ conjugate(η).                (9)

In particular nonradiating ordinary adjoints can acquire a projected pairing,
but its absolute value is at most C_proj e²||λ||. Automatically compatible
shell modes for R must not be silently assumed compatible with R_proj.

## What the accepted unretuned phase map does settle

Choose an actual transverse zero of q_D on the accepted seed, and a compact
annulus A1 inside its punctured q-chart as in native 91c17995419db195. Let
𝓡 consist of smooth real functions supported in A1 with physical-area mean
zero. Adjoin the precise native unretuned effective slot

    L+(f_D,f_B,r)=L0(f_D,f_B)+(i/4)Obs E_D^+(r/conjugate(q_D)).   (10)

The control norm adds the H^s closure of 𝓡; it does not declare nonsmooth
profiles geometrically realizable. For any λ annihilating L+, native A36
and the surface-source construction imply

    η=c λ_D,  a_D=i c q_D in Ω's Cauchy data,  c b_opt=0,       (11)

with one real constant c. Consequently

    λ(R_proj)=0,
    |λ(R)|≤C_proj e²||λ||,
    dist_X(R,closure Ran L+)≤C_proj e².                        (12)

This is a uniform relative compatibility error C_proj e for the actual
source family, not an affordable control-norm bound. More precisely,

    closure_X Ran L+ = X_B                  if b_opt is not identically zero,
    closure_X Ran L+ = X_B∩ker ℓ_D          if b_opt is identically zero.   (13)

In the second case with e>0, the exact distance is
Π/||ℓ_D|X_B||>0. No non-optical continuous dual can separate R_proj from this
UNRETUNED AUGMENTED closure. The projection and its compatibility were already
present at AUTHOR scope in N49 (GM58fc4786df2762dd); they are credited as
reuse. Here the actual q_B sensitivity, full master-X adjoint, and source
test keep their scopes explicit.

Equation (10) is not equation (1). Native N37 realizes its phase slot by
normalized nonlinear increments at one fixed body/profile, along a special
sequence with diverging normalized geometry cost. It does not insert the
phase slot into the ordinary derivative range or into a retuned phase map.

## Decision: the exact unpaid ordinary/retuned source lemma

For (1), the missing statement is a bound, on the actual finite-positive-h
source family, for ALL master-X duals satisfying the two complete wall
equations in (2):

    |Re F_z(-d)+α Re∫_Σ χ conjugate(η)|
                  ≤ ε_h e ||λ||_X',                           (14)

with an explicitly controlled relative error ε_h (zero for exact projected
compatibility, or O(e) for a quadratic defect). A nonzero value on the left
is an actual separating witness, but none has been constructed here. We have
not proved (14) for ordinary controls. It suffices to study radiating
adjoints for the ORIGINAL R; nonradiating ones contribute at most the paid
O(e²) projection error. Requiring F_z=0 for every annihilator would be a
strictly stronger, unnecessary assertion.

For the native LOCAL retuned ordinary map of edd0edcc980e8fcc, P§7 below
retains all six real tuning columns explicitly. Its annihilator equation
has the actual retuning term. The native theorem covers an exposed support,
not a complete-wall retuned class; no full-wall retuned extension or signed
retuned phase response is asserted here. The backscatter test (9) remains
valid for any annihilator of any correctly specified smaller physical map,
but the affirmative augmented conclusion (12) does not transfer to it.

This is output (c) for the requested ordinary/retuned operator, together
with a precise, already-known-in-substance positive scope for the unretuned
augmented operator. No physical non-optical witness, affordable inverse,
full H instance, first reuse, or exact original pair is claimed.

# closureadjoint round 1 — complete actual adjoint/source screen

execution_backend: PHAROS.
AUTHOR_RESEARCH / UNVERIFIED. No native verification submitted.

<!-- BEGIN S.md -->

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

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof and failed implication audit

AUTHOR_RESEARCH / UNVERIFIED. This is one integrated argument. Only native
facts are mathematical predecessors; N36/N49/N50 and diagnostics are leads.

## 1. Fixed complete inverse, shape derivative and the actual norm

Native 9c6765dbbdd8695f, Part I §§0–2, constructs the complete exterior
inverse on a fixed enclosing sphere, with every outgoing spherical mode and
the fixed incident load ∂r p-Λ_out p. Its material pullback has coefficients
A_f=det(DΦ_f)DΦ_f^-1DΦ_f^-T and J_f=det(DΦ_f). Differentiating this whole
weak problem and subtracting the material transport gives the Eulerian
shape field -E_E^+(q_E f_E). This includes all actual fluid; no cavity lift
or complementary background is separated off and discarded. Taking the
difference of the two fields gives (1), with its displayed signs.

Smooth velocities on both entire compact walls have disjoint ambient
extensions because their separation is positive. Small actual maps are
ambient diffeomorphisms. No geometry is changed in the present proof.
At one frozen positive h, all forward bounds and complete inverses are
finite. Nothing here estimates them uniformly as h decreases.

The separated Poisson kernels and their wall, observation and full angular
derivatives are smooth on the relevant compact products. Hence
O_E:g↦Obs(E_E^+g) maps H^(1/2)(∂E) continuously to X and to Y+.
The same property gives smooth wall kernels for X' functionals. Its proof
is the fixed complete Green representation: all observation derivatives
are taken on sets of positive distance from the wall; angular derivatives
differentiate the full exponential far-field kernel. There is no inverse
continuation estimate. In particular R=O_B(-T) is an actual element of X_B.

## 2. Reconstruct every master-X adjoint, including the far-field term

Let λ be an arbitrary continuous real functional on the full product X.
Its complexification λ_C is complex-linear. Real Riesz representation gives
a pair ξ=(ξ_A,ξ_F)∈X with

 λ_C(w,F)=Σ_|α|≤2 ∫_A ∂^αw conjugate(h_α)
                         +Σ_j=0² ∫_S² ∇^jF:conjugate(g_j),      (P1)
 h_α=∂^αξ_A,  g_j=∇^jξ_F,  ||ξ||_X=||λ||_X'.

The angular contractions use the induced metric. Define the compactly
supported distribution

 f_λ=Σ_|α|≤2 (-1)^|α| ∂^α(1_A h_α)

on R³, and the angular distribution g_λ=Σ_j=0²(∇^j)^*g_j, where the
adjoint in this definition is the formal distributional adjoint on S².
The zero extension in f_λ retains every boundary distribution of A.
It does not assume that ξ_A or its derivatives vanish at either sphere.

For x near either physical wall define

 H_vol(x)=Σ_|α|≤2 ∫_A ∂_y^α Φ^-(x-y)h_α(y)dy,
 H_ang(x)=〈g_λ(θ),exp(ikθ·x)〉,
 H_λ=H_vol+H_ang,    Φ^-(x)=exp(-ik|x|)/(4π|x|).          (P2)

Distributional pairing in (P2) is bilinear. Both terms are smooth near all
physical walls. H_vol extends as an incoming distributional potential with
(Δ+k²)H_vol=-f_λ. H_ang is an entire Helmholtz field. It is an adjoint test
field, not a change to the original coefficient-one physical incident wave.
There is no need to assert global H¹ regularity across the rough dual source
on A. All derivatives and traces used below are separated from that source.

Define on the actual own exterior

    v_E=H_λ-E_E^-(H_λ|∂E),   a_E=∂ν_E v_E.             (P3)

Thus v_E has zero complete wall trace, common source -f_λ, and common
entire incident term H_ang; v_E-H_ang is incoming. These qualifications
matter: a far-field dual is not merely an incoming volume-source field.

For the volume term, incoming Green symmetry and differentiation of its
separated kernel give

 ∂ν_E v_E^vol(y)=Σ_α∫_A conjugate(∂_x^α P_E,y(x))h_α(x)dx.

For the angular term use the exact kernel identity from native 9c6765,
Part I §2/(2.6)–(2.8): the FF4 kernel of P_E,y at θ is
q_E(y;-θ), the conormal for the mathematical plane exp(-ikθ·x).
Therefore v_E^ang is the distributional angular superposition of
conjugate(U_E(x;-θ)), with density g_λ, and its normal derivative is the
conjugate of the angular part of λ_C(K_E(y)). Combining gives

    a_E=conjugate(λ_C(K_E)),
    λ_C(O_Eg)=∫_∂E g conjugate(a_E).                    (P4)

The mathematical kernel family in this verification supplies no additional
physical measurements. Equations (P1)–(P4) retain every H² Cartesian and
angular term. They hold first for smooth dual representatives; smoothing
in the separated kernels gives the stated formula for every ξ∈X.

Taking the real part of (P4) with g=q_D f_D and -q_B f_B gives (2).
The two wall densities are smooth. Testing against all real smooth
functions on each complete wall proves that their vanishing is exactly
the ordinary annihilator criterion. The Sobolev dual norm is the H^s-dual
norm of these functions, not their L² norm. At a normal zero the product
equation remains the definition; no unsupported quotient is substituted.

## 3. The incoming difference and the original-source identity

Both physical materials lie strictly inside the observation annulus. On
the complete Ω there are no observation sources. Across Σ, v_D is smooth
and v_B has zero value. Define v piecewise as in the statement. Its value
is continuous, and

    ∂N v_out-∂N v_in
       =(∂N v_D-∂N v_B)-∂N v_D=-a_B=-η.

On G_B the two common volume sources and the common entire incident field
cancel. Thus v is incoming outside B, even though v_D and v_B individually
contain H_ang. It vanishes on Γ. The complete incoming Dirichlet inverse
from native A36 identifies it with the Dirichlet-corrected incoming layer
of η on Σ. After conjugating,

    z(x)=∫_Σ G_D^+(x,y)conjugate(η(y))dS_y.             (P5)

Its FF4 kernel at -d is exactly U_D(y;d). The far-field expansion of the
full Dirichlet Green function in native 9c6765, Part I §2, therefore gives

    F_z(-d)=∫_Σ T conjugate(η).                         (P6)

Independently, (P4) applied to R=O_B(-T) gives
λ(R)=-Re∫T conjugate(η), proving the first equality in (3) with its sign.

For a second check use Green's bilinear identity for U_D and conjugate(v)
on ALL of Ω. Both traces vanish on Γ. The inner-side normal at Σ is
∂N v_in=Λ_B^-t+η. Hence

 ∫_Σ {T[Λ_B^+conjugate(t)+conjugate(η)]-conjugate(t)Q}=0.

Transpose symmetry of Λ_B^+ moves it from conjugate(t) to T, while the
actual same-plane exterior identity is Q=q_B+Λ_B^+T. Thus

    ∫_Σ T conjugate(η)=∫_Σ q_B conjugate(t).             (P7)

This also equals the mixed-reciprocity formula for the outgoing field
E_B^+(conjugate(t)) at -d. Both checks use precisely the original p.

The imaginary part of the outgoing energy identity for z, whose source is
-conjugate(η)δ_Σ, gives

    γ||F_z||²=Im∫_Σ η z|Σ=Im∫_Σ η conjugate(t).         (P8)

For example, distributionally
∫(|∇z|²-k²|z|²)=outer_flux+∫conjugate(z)conjugate(η);
the latter term has imaginary part -Im∫ηz. The FF4 outer imaginary flux is
γ||F_z||², proving the sign in (P8).

If F_z=0, Rellich gives z=0 on G_B, hence t=0. The restriction e_sh=v|Ω
has zero trace on every component of ∂Ω and lies in the ENTIRE complex
Dirichlet eigenspace at k². Its outer conormal is η. Green with U_D gives
∫T conjugate(η)=0, with no simplicity or nonresonance assumption. This is
automatic actual-target compatibility of those modes, not their removal.

If η=i b_B q_B globally with real smooth b_B, substitution into (P8) gives
γ||F_z||²=Re∫b_B q_B conjugate(t). The target (P7) lacks b_B. There is no
positivity or cancellation rule changing this weighted expression to its
unweighted counterpart. If the quotient is not globally smooth, even that
rewriting is unavailable; equations (P7)–(P8) themselves remain valid.

## 4. Optical functional on the actual fixed exterior space

Native 3079f11ab880c409, proof §§7–8, supplies full reciprocity and the
identities Λ_B^-=(Λ_B^+)^* and Q=q_B+Λ_B^+T. Its trace functional is

    Re∫w conjugate[i(Q-Λ_B^-T)]
      =Im∫{w conjugate(Q)-conjugate(T)∂Nw}.             (P9)

The full Green Wronskian is conserved to any enclosing sphere. Native
edce6d1507222d53, proof §2/(2.1), evaluates the original-plane term and
the full scattered cross term there, giving

    ℓ_D(Obs(w))=Im F_w(d)-2γ Re∫F_w conjugate(F_D).       (P10)

Evaluation at d is continuous on H²(S²); all other terms are bounded L²
pairings. Thus (P10) defines a continuous functional on master X itself,
not an unbounded inward trace. For example
||ℓ_D||≤C_ev+2γ||F_D||_L², where C_ev is the point-evaluation norm for the
specified H² norm. On an e≤e0 seed family, ||F_D||≤||F_B||+e0, so this
continuity constant is uniform as well.

The complete original optical law is Im F_E(d)=γ||F_E||². Subtract its
D and B versions and put F_R=F_B-F_D to obtain (5). Differentiating the
same original single-body law shows that ℓ_E annihilates its actual real
shape outputs. Alternatively their complete wall pairing is an integral
of the real quantity |q_E|² f_E. Finally

    (ℓ_D-ℓ_B)(Obs(w))=2γ Re∫F_w conjugate(F_R).

Applied to the actual outer output -E_B^+(q_B f_B), this proves (6).
Directly inserting λ_D=i q_B-2J_BT proves (7), including the sign.
Neither Q nor an observation-wall velocity has been used in the actual
outer shape derivative.

## 5. Quadratic projection and its complete charged error

The same native flux form polarizes to

    J_B=γ(F_B^P)^*F_B^P                                  (P11)

as a sesquilinear H^(1/2)–H^(-1/2) pairing. This step uses all complex
test vectors; restricting polarization to real vectors would not suffice.
The full far-field kernel also makes (F_B^P)^*:L²(S²)→C^j(Σ) bounded for
each fixed j. This is a smoothing map, never an inverse estimate.

Since q_B cannot vanish identically (zero Cauchy data would contradict the
fixed coefficient-one plane at infinity), m_B>0. Exterior uniqueness also
shows F_(E_B^+χ) and Z0 nonzero. The constants in S are finite and positive.
As F_B^P T=-F_R,

 |d_D-m_B|=2|Re∫χ conjugate(J_BT)|
             ≤2γ||F_B^Pχ||_L²||F_R||_L²≤C_d e.          (P12)

This proves d_D≥m_B/2 for the stated e0 without a bound on ||T|| at Σ.
Combining Π≤γe² and α=Π/d_D proves every estimate in (8), including the
Y+ error by multiplication with the fixed Y+ norm of E_B^+χ. The physical
price of this ANALYTICAL projection is zero geometric movement and the
explicit retained error αZ0; it is not a realized corrective actuator.

This scalar threshold can be met by the actual accepted family, not just
by free outgoing fields. In affc6ad13adab66d, (S5) fixes its nonzero source
field L_src from B,C and the prechosen θ_*; (S9) gives along its whole
finite physical path e_τ≤(33/32)(2π/n)²||L_src||_X. Choose an allowed even
n large enough that this explicit upper bound is ≤e0, and then the SAME
strictly positive h_* required by that native statement. This qualifies
only the scalar projection and its uniform error bound. It does not
compare an ordinary inverse price with the design's geometric reserves.

For a general dual, (P4) gives λ(Z0)=Re∫χ conjugate(η). Subtracting α
times this identity from (3) gives (9). In particular, an originally
nonradiating mode has projected pairing -αλ(Z0), bounded by C_proj e²||λ||.
The projection need not preserve an independently imposed retuning or
resonance compatibility. It preserves exactly the stated optical scalar.

## 6. Complete actual augmented closure, with the phase cost retained

Let P_DB g=(E_D^+g)|Σ. The bounded exterior forward maps factor as
O_D=O_B P_DB. Pull any λ∈X' back to Σ via O_B. Its dual density is η=a_B
by (P4), and its inner conormal is a_D by the construction in §3.

The extra r slot has real pairing

    (1/4)∫_A1 r Im(a_D/q_D).                            (P13)

The quotient is supported where q_D never vanishes. All its zeros elsewhere
remain in (2). If λ annihilates L+, the ordinary inner tests imply
Re(a_D/q_D)=0 there. The mean-zero r tests imply that Im(a_D/q_D) is one
constant c on a nonempty open subset inside A1. To check the constant
claim, subtract (∫φ)ψ from any real compact test φ, with fixed ∫ψ=1.
This is exactly the balanced-test mechanism of native A36; the factor 1/4
does not change its annihilator.

Both v and i c U_D have zero value and identical normal trace on that open
patch. Cauchy-zero extension through it and unique continuation in the
ENTIRE connected Ω give v=i c U_D on Ω. This continuation does not fill
material or omit hidden cavities. The incoming exterior value is i c T;
its jump determines η=c i(Q-Λ_B^-T)=cλ_D. Conversely this η gives precisely
that shell field. The complete ordinary outer test is now c b_opt=0.
This proves (11) and its converse for pulled-back master-X duals.

If b_opt is nonzero somewhere, η=0. Such a λ vanishes on X_B by (P4) and
density. Hence closure Ran L+=X_B. If b_opt=0 everywhere, the restrictions
to X_B of all annihilators are exactly the real multiples of ℓ_D|X_B.
For the reverse inclusion ℓ_D itself is continuous on X and annihilates
L+, as just checked. Real Hilbert separation proves (13). This argument
does not require density of O_B in the unrelated full product X.

Since d_D≥m_B/2 and λ(Z0)=c d_D,

    |c|≤2||Z0||_X||λ||/m_B,
    |λ(R)|=|c|Π≤C_proj e²||λ||,
    λ(R_proj)=c(Π-αd_D)=0.                             (P14)

Equations (12) follow. In the hyperplane case, R lies in X_B, and the usual
orthogonal projection within that closed Hilbert subspace gives the exact
distance Π/||ℓ_D|X_B||. The functional is nonzero because it evaluates to
d_D>0 on Z0.

This proof has not enlarged the ordinary derivative. Native
91c17995419db195 produces, for each fixed smooth r and either sign, one
real corrugated graph with t_N=sqrt(Nm_N), ε_N=m_N=t_N²/N and

 ||ρ_N||_C^j≤C_(j,r)(t_N N^j+t_N²N^(j+3)),
 ||(U_DN-U_D)/ε_N ∓(i/4)E_D^+(r/conjugate(q_D))||
                      ≤C_r/N+t_N+C_r t_N N^6,           (P15)

in its fixed-body holomorphic collar/full complex FF4 norm. For fixed
B the forward comparison of §1 transfers this to master X with a finite
fixed-state factor. Its normalized geometry cost obeys
||ρ_N||_L²/ε_N≥c_r N/t_N→∞. Both signs are separately physical, but the
sequence has no prescribed useful amplitude or affordable same-design
bound. The ordinary profiles needed to approximate R_proj have no norm
bound from (P14). We therefore neither realize a complete update nor
claim the three slots in (10) can be composed for free.

## 7. The native six-control retuning term cannot be erased

Here we use edd0edcc980e8fcc ONLY at its native localized exposed-support
scope. Freeze a seed in that theorem, let P miss all mouths, routes,
rounding and six tuning supports, and let f be a real profile on P. Let
τ_j be the actual normal velocity on Γ induced by the jth physical tuning
coordinate at this base. Let C(f,u)=Re Z(f,u)-t_h²A_m, with all six real
symmetric entries and the FULL actual three-mode Schur matrix. Use an
orthonormal real coordinate basis for those entries. Put

    M_u=D_u C(0,u_h),  C_f=D_f C(0,u_h),
    dot u=-M_u^-1 C_f[f],
    ρ_f=f+Σ_j τ_j dot u_j.                              (P16)

The native proof §§5 and 8 proves invertibility at this base and this
actual branch; it is not inferred from a limiting matrix. With B fixed,
the retuned residual derivative is O_D(q_Dρ_f). Define

    g_D=Re(q_D conjugate(a_D)),
    b_j=∫_Γ τ_j g_D dS,  μ=M_u^-T b.

Its exact real dual is

    λ(DR_ret[f])=∫_P f g_D-μ·C_f[f].                   (P17)

The native exposed formula is
(D_f Z[f])_ij=∫_P f κ_iκ_j dS, κ_i=∂ν w_i on P for the COMPLETE
moment-normalized lifts. Thus C_f[f]=∫_P f c(y)dS with the real six-vector
c(y)=coordinates(Re[κ_iκ_j]). The retuned annihilator condition is

    g_D=μ·c on P,       μ=M_u^-T(∫τ_j g_D)_j.           (P18)

If independent ordinary outer motion is adjoined without entering C,
its additional equation is Re(q_B conjugate(η))=0 on all Σ. The full
matrix transpose and every tuning support occur in (P18). No statement
that μ or the common contribution vanishes has been derived.

All derivative correlations are already part of the native physical map:
Z=Re Z-ikG, G=F_lift^*F_lift, b_load=4πF_lift(-d),
dot G=dot F_lift^*F_lift+F_lift^*dot F_lift, and
dot α_cav=Z^-1(dot b_load-dot Z α_cav). The derivative of the physical
field also contains the complementary background and receiver derivative.
Equations (P16)–(P18) are merely the boundary-expression chain rule for
that full map, not a new free-coordinate control model.

At a fixed base its explicit linear geometry bound is

 ||ρ_f||_H^s≤||f||_H^s+
   (Σ_j||τ_j||²_H^s)^(1/2)||M_u^-1|| ||C_f[f]||_R6.     (P19)

Native local estimates bound dot u by C_m t_h²||f||_C², but this does not
permit omission of its observed columns: the actual resonant response
contains inverse leakage factors. The theorem's h-uniform estimates have
the specified exposed support; they do not supply an arbitrary complete-
wall retuned map. We have not extended its domain or replaced native N37
by an unproved signed retuned phase response. Equation (9), being true
for every λ, is still the source test for an adjoint of (P17).

For clarity, if a separately proved complete physical tangent space is
given by ker C0 for a finite-dimensional real constraint derivative C0,
its annihilators obey L0*λ=C0*μ. This is just factorization of a functional
through the finite-dimensional quotient: λL0 vanishes on ker C0 iff it
descends to range C0, followed by an ordinary finite-dimensional extension.
It is not an assertion that such a full-wall physical constraint map has
been supplied here, nor that its adjoint densities are those in (P18).

## 8. Two direct attempts and the concrete missing implication

First attempt: force all ordinary annihilators by the optical identity.
Equation (2) gives only local functions b_D,b_B. A36's constant step uses
the independent mean-zero phase tests (P13). Ordinary wall tests do not
include them. The conclusion η=cλ_D is therefore unavailable for L0.
The old N36 observation-wall variable is also Q rather than q_B, so its
off-root scalar cannot repair this step. This is a logical scope failure,
not a counterexample to the desired family-specific conclusion.

Second attempt: use positivity of the complete adjoint radiation and
Green's identity to kill the target pairing. Equations (P7)–(P8) give a
weighted real pairing when a global b_B exists. The desired source test
is unweighted. Both the variable multiplier and the actual full radiation
remain. Zero backscatter in ONE real component is sufficient for original
target compatibility; zero full far field would be stronger. No proof of
either is obtained from positivity, full Gram positivity, or finite source
rank. After projection the exact extra term is the second term of (9).

Counterexample screen: a nonradiating shell mode cannot be a separating
witness for R, because (P6) already makes its pairing zero. An arbitrary
locally selected real b_B is not an actual adjoint: it must be the pullback
of a continuous master-X dual and solve the simultaneous inner wall
condition through the full actual Green kernel. No such radiating actual
seed-family witness was constructed. The accepted finite-endpoint floor
in affc is only a witness for that restricted finite family, not for L0.
No abstract smoothing-operator example is used as a physical obstruction.

The exact unpaid task is (14), or a single actual λ violating its desired
accuracy. For retuned controls replace (2) by their proved physical
adjoint, such as (P18) at the native local scope. The missing quantitative
price after approximate compatibility would further require a bound for
duals with SMALL, rather than zero, L*λ; our argument supplies no such
control-norm estimate. All nonlinear and first-reuse costs remain separate.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# Decision and return scope

execution_backend: PHAROS. closureadjoint, round 1.
AUTHOR_RESEARCH / UNVERIFIED. No fact_submit, computation, new actor, external
publication, or Goal mutation was performed. PARALLEL12_COMMON reserves the
native gate to the main agent and requests one bounded first-round screen.

The assignment's ordinary/retuned question remains unproved. This return is
decision (c): the exact unpaid ACTUAL adjoint/source lemma, with a positive
scope audit for the separately enlarged unretuned operator.

The complete master-X adjoint uses both H² observation components. Its two
own-wall fields share the full distributional annulus source and the full
mathematical angular incident term. Their incoming difference, completed
through the entire inner fluid, has source -ηδ_Σ. For its outgoing conjugate
z the exact original-source identity is

    λ(R)=-Re F_z(-d).

The ordinary annihilator equations are Re(q_D conjugate(a_D))=0 and
Re(q_B conjugate(η))=0 on the COMPLETE physical walls. They allow variable
phase factors. The remaining desired estimate, after the precise O(e²)
projection in S, is

    |Re F_z(-d)+α Re∫_Σ i q_B conjugate(η)|
                          ≤ε_h e ||λ||_X'.

No explicit uniform ε_h was obtained for all ordinary annihilators, and no
actual radiating annihilator with nonzero target pairing was constructed.
This is a full source-PDE question on the actual finite-h body, rather than
an abstract inverse or an arbitrary-complex-target request.

Nonradiating adjoints cannot separate the ORIGINAL residual: Green's
identity gives exact compatibility with every relevant shell eigenmode.
The artificial optical projection can introduce an O(e²) pairing on such
modes; it must be counted, not declared zero. Thus a search for an ordinary
obstruction of order e can concentrate on radiating adjoints. Zero entire
adjoint far field is stronger than the needed one-real-backscatter condition.

For the distinct operator with the precise native unretuned N37 phase slot,
all pulled-back annihilators are cλ_D, with c b_opt=0 and
b_opt=Re(q_B conjugate(λ_D)). A36 gives the constant phase through its
mean-zero phase tests. The exact closure on the physical outgoing subspace
X_B is either X_B or X_B∩kerℓ_D. Consequently the projected target is
compatible and dist_X(R,closure Ran L+)≤C_proj e², where
C_proj=2[k/(16π²)]||Obs E_B^+(i q_B)||_X/||q_B||²_L²(Σ).
This constant is uniform in the inner design and positive h with B fixed.
This is a compatibility estimate; no control norm, affordable geometry,
nonlinear combined step, or first reuse follows.

The positive projection/augmented compatibility mechanism was already in
N49 AUTHOR GM58fc4786df2762dd. It is credited as reuse. This packet's useful
distinction is the actual two-own-wall/master-X adjoint, exact backscatter
test, automatic original-target resonance compatibility, and the explicit
ordinary-versus-effective-versus-retuned scope. No worldwide novelty claim
is made.

Native N37 realizes only fixed-profile normalized phase increments, with
diverging normalized geometry cost. Native R35's localized retuned ordinary
map has dual g_D-C_f^*M_u^-T b, with b_j=∫τ_jg_D. All six actual tuning
supports and the original load/full Gram/background remain. Its native
domain does not cover arbitrary complete-wall retuned controls, and no
signed retuned phase map is supplied. The affirmative L+ result cannot be
exported across this difference.

Route worth continuing: uncertain for the unrestricted ordinary or retuned
compatibility claim; yes for a tightly specified test of the displayed
ACTUAL radiating backscatter condition. Do not repeat generic Runge,
unweighted smoothing countertests, weak closure, or N49's projection as a
new result. If continuation is assigned, work directly with the true
finite-h adjoint and its correlated source, or construct one actual witness.
An estimate for near-annihilators, with paid control norms, would still be
needed after exact-annihilator compatibility.

No H instance or original equal-FF4 pair was obtained. The original Goal's
status was not changed.

<!-- END RESULT.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "round": 1,
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "selection_order": [
    "Fix k>0 and d, then the coefficient-one incident plane.",
    "Fix the actual accepted outer torus B and master observation annuli and full H2 FF4 norm.",
    "Freeze one legal finite design and strictly positive h actual inner body from the accepted family, retaining all physical fluid and source modes.",
    "For effective phase comparisons only, select a protected compact annulus inside an actual transverse q_D chart.",
    "Define the B-only constants m_B, C_d, C_proj and e0 before using the actual residual size.",
    "Require e<=e0 only for the quadratic projection; the adjoint/source identities hold without this smallness requirement."
  ],
  "parameters": {
    "gamma": "k/(16*pi^2)",
    "m_B": "integral_Sigma |q_B|^2 > 0",
    "chi": "i*q_B; analytical datum, not an ordinary real shape control",
    "Z0": "Obs(E_B^+(chi))",
    "C_d": "2*gamma*||F_(E_B^+chi)||_L2",
    "C_proj": "2*gamma*||Z0||_X/m_B",
    "e0": "min(m_B/(2*C_d),1/(8*C_proj))",
    "d_D": "ell_D(Z0), bounded below by m_B/2 when e<=e0",
    "alpha": "gamma*||F_R||_L2^2/d_D, between 0 and 2*gamma*e^2/m_B"
  },
  "uniformity": {
    "projection": "Constants depend only on B,k,d and fixed observation; uniform in inner design and finite positive h while B is fixed.",
    "adjoint_kernels": "Smooth separated kernels at each actual fixed state; no h-uniform bound claimed.",
    "effective_phase": "Native N37 constants depend on the fixed body, profile, annuli and observer.",
    "retuning": "Only native R35 localized exposed-support scope; no full-wall or moving-B retuned extension."
  },
  "charged_costs": {
    "projection_X": "||R_proj-R||_X <= C_proj*e^2",
    "projection_Yplus": "<=2*gamma*||E_B^+chi||_Yplus*e^2/m_B",
    "projection_geometry": "Zero: this is only a change of analytical target, with its full residual error retained.",
    "ordinary_forward": "Fixed-state bounded derivative, no favorable inverse norm.",
    "phase_geometry": "Native ||rho_N||_Cj <= C_(j,r)(t_N*N^j+t_N^2*N^(j+3)); normalized L2 cost >= c_r*N/t_N tends to infinity.",
    "retuned_tangent_geometry": "||rho_f||_Hs <= ||f||_Hs + sqrt(sum_j||tau_j||_Hs^2)*||M_u^-1||*||C_f[f]||_R6"
  },
  "unpaid": [
    "Actual family-specific backscatter bound (S14) for all ordinary annihilators.",
    "Corresponding bound for a correctly specified complete retuned physical map.",
    "Control-norm price for near-annihilators, not merely exact-annihilator compatibility.",
    "Affordable nonlinear composition, all geometry/domain costs and first identical-input reuse."
  ],
  "external_refs": [],
  "fact_submit_calls": 0,
  "mathematical_computations": 0
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Exact scope and source reading

This is a reading record, not a correctness verdict.

The current TASK.md was read first. The task-referenced PARALLEL12_COMMON.md
was found at the exact shared activation path and read in full. PROBLEM.md,
the current OPERATOR opening, all 483 lines of expert_guidance/GUIDANCE.md,
the pinned PHAROS_LONG_TERM_TASK.md and MATHEMATICAL_DIAGNOSTICS.md were read.
No other worker's private memory or global-memory files were scanned.
No preexisting local memory was present in this worker directory.

Native sources actually retrieved:

| fact_id | Reading and use |
|---|---|
| 3079f11ab880c409 | Entire statement and proof. Complete incoming surface-source adjoint; balanced-phase constant locking; weak trace closure; optical signs, whole DtN and flux. The Q-times-observer-motion part is not the actual outer derivative. |
| 91c17995419db195 | Entire statement. Fixed-body actual two-sign normalized phase increments, actual physical-area zero mean, compact annular support, full response error and diverging normalized geometry cost. No retuned or prescribed-amplitude extension. |
| affc6ad13adab66d | Entire statement. Exact legal finite-positive-h seed/path, master X, all physical source data, accepted two finite net decreases and restricted finite-endpoint floor. No frozen-tangent control-price deduction. |
| be009316fe50f7a8 | Entire statement. Original same-body finite source family, fixed outer torus and all connected fluid, original load and three resonant modes. No favorable uniform inverse/geometry price. |
| edce6d1507222d53 | Proof §2 read completely, including original-plane Green work, source representation, FF4 constants and full hidden-fluid scope; full native object retrieved. |
| 9c6765dbbdd8695f | Part I proof §§0–2 read completely: complete fixed inverse, whole physical shape derivative, Green symmetry and FF4 Poisson kernel. Entire native object retrieved; no claim to have read its unrelated appended literature/review corpus. |
| edd0edcc980e8fcc | Entire statement; proof §§5–6 and §8 read completely. Only its native localized ordinary retuned branch, actual six-root derivative and full source/Gram/background identities are used. |
| ccec61f8b1a236b2 | Entire statement read for historical comparison. Its nested exact-matching assumptions are not imposed on the current off-root seed; none of its root-only consequences is imported as an off-root theorem. |

AUTHOR leads consulted:

- GM8e924074114250d0 (N36): full derivative/retuning, phase-range and flux
  sections read. Its observation-wall derivative uses Q, not q_B. Its old
  unweighted inverse obstruction is not repeated as an actual target result.
- GM58fc4786df2762dd (N49): statement, proof §§1–3 and §8 read in full;
  part of §4 was also read. The O(e²) exterior projection and unretuned
  augmented compatibility are credited as prior author work and reconstructed
  inside this packet. Its full finite-source limit and price proof are not
  adopted or claimed personally read in full.
- GM2059531761328220 (N50): claim and section headings retrieved. Its
  quantitative proof was NOT read or used as a premise.
- GM9378a1466e24b672 is the main's current route plan. GM7a3d7adef4f94471
  preserves the distinction between accepted finite secants and unpaid frozen
  ordinary tangent price. The relevant shared obstacle and verification
  summaries were recalled through indexed tools.

External retrieval was narrowly directed at whether real single-plane shape
derivative range has only the optical continuous cokernel. The Matlas query
returned unrelated fractional Schrödinger control, elastic/impedance results,
and a perturbative boundary measurement formula with extra nonresonance
hypotheses. A targeted web fallback gave no useful carrying theorem. No
external theorem was adopted, no new body of machinery was opened, and no
paper snippet was used as proof. This is not a claim that the literature
contains no such result. All carrying analytic mechanisms above are from
the exact native facts, with the new source reduction written inline.

Skills applied: query-memory, obtain-immediate-conclusions, direct-proving,
construct-counterexamples, and the targeted search-math-results procedure.
The required task-specific no-gate rule overrides the general promotion
procedure for this bounded author probe. No claim in this packet is a new
fact-graph predecessor.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Internal sign and scope checks

AUTHOR internal audit, not independent verification.

1. Normal and jump: the fluid inner normal at Γ is -ν. At Σ the incoming
   difference has out-minus-in jump -η. Therefore the outgoing conjugate
   source is -conjugate(η)δ_Σ. The FF4 Green coefficient at -d is the
   ORIGINAL U_D(·;d), with no 4π multiplier. This gives
   F_z(-d)=∫T conjugate(η), and R|Σ=-T gives the minus in λ(R).
2. Optical B test: η=i q_B corresponds to ℓ_B. The shell identity gives
   Im∫T conjugate(q_B)=Π, so -Re∫T conjugate(iq_B)=-Π,
   agreeing with ℓ_B(R). This test does not assume ℓ_B annihilates the
   ordinary inner shape outputs.
3. Optical D test: η=λ_D corresponds to shell v=iU_D and outer
   z=-iE_B^+(conjugate(T)). The same identity gives Re F_z(-d)=-Π,
   agreeing with ℓ_D(R)=Π. Ordinary outer sensitivity is b_opt, with
   ℓ_D(-E_B^+(q_Bf_B))=-∫f_B b_opt. It is not A36's Q sensitivity.
4. Radiation sign: for outgoing z with source -conjugate(η)δ_Σ, the
   imaginary energy equation is 0=γ||F_z||²-Im∫ηz. The positive term is
   therefore exactly the one in (4).
5. Fixed master norm: all Cartesian multiindices occur once. H²(S²)
   controls point evaluation. The adjoint angular Riesz source includes
   every covariant derivative and all angular modes. No rotation average,
   mode cutoff or shrinking observer is used.
6. Rough duals: the annulus zero extension is differentiated as a
   distribution, so its boundary terms remain. No H¹ regularity across
   that dual source is assumed. The physical-wall kernels are separated,
   which is sufficient for all wall traces and smooth normal derivatives.
7. Resonances and zeros: no shell inverse, real-frequency single-layer
   inverse, simple-mode hypothesis or global division by q is used. The
   full zero-product equations remain at every conormal zero. Nonradiating
   eigenmodes are tested against the actual T, not deleted.
8. Closure and cost: phase tests are needed to force a constant. The
   positive augmented conclusion is on X_B inside master X; no arbitrary
   nonphysical product target is claimed. Neither closure nor native N37's
   normalized sequence prices a finite update.
9. Projection and extra constraints: χ=i q_B is an analytical datum, not
   a real velocity. Removing the optical scalar can disturb other ordinary
   compatibility conditions by O(e²). Retuning is an actual different map,
   with its six columns and full Gram/load derivatives retained.
10. Native scope: current source identities are AUTHOR only; there was
    no fact_submit authorization. The statements of accepted inputs may
    retain historical AUTHOR headers, but their native fact IDs govern
    their accepted status. N49's author projection is reconstructed and
    credited, never treated as a predecessor.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "worker": "closureadjoint",
  "round": 1,
  "execution_backend": "PHAROS",
  "assignment": "EXPAND12_ACTUAL_TARGET_ADJOINT",
  "result_type": "c_exact_unpaid_actual_adjoint_source_lemma",
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "mathematical_change": "Full master-X two-own-wall adjoint and residual/backscatter identity derived inline; nonradiating original-target compatibility isolated; unretuned augmented quadratic compatibility precisely separated from ordinary and retuned claims.",
  "ordinary_compatibility": "unproved",
  "nonoptical_actual_witness": "not constructed",
  "unretuned_augmented_compatibility": "author derivation from native inputs, known in substance from N49, not a new accepted fact",
  "retuned_full_wall_compatibility": "unproved; native localized six-column term retained",
  "native_fact_created": false,
  "goal_changed": false,
  "route_worth_continuing": "uncertain",
  "recommended_next_step": "If reassigned, test the displayed one-real-backscatter identity on actual finite-h radiating adjoints; otherwise move resource to paid actual-source price rather than repeat optical projection or weak closure.",
  "automatic_successor": false
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
    A36["3079: complete balanced phase range"] --> AUG["AUTHOR: actual q_B augmented closure in X_B"]
    N37["91c1: fixed-body physical phase sequence"] --> COST["Only normalized nonlinear phase slot; cost retained"]
    COST --> AUG
    INV["9c67: whole inverse, shape derivative, Green kernel"] --> ADJ["AUTHOR: complete master-X two-wall adjoint"]
    SRC["edce: original source and FF4 Green work"] --> ADJ
    ADJ --> BACK["AUTHOR: lambda(R) = -Re F_z(-d)"]
    A36 --> PROJ["AUTHOR: B-uniform O(e^2) projection, credited N49 reuse"]
    SRC --> PROJ
    BACK --> GAP["OPEN: ordinary radiating-adjoint source bound"]
    PROJ --> GAP
    R35["edd0: native localized actual retuning"] --> RT["AUTHOR: six-column adjoint term retained"]
    RT --> GAP
    SEED["affc / be009: actual finite positive-h family"] --> GAP
    AUG --> NOH["No affordable norm bound, nonlinear update, or H"]
    GAP --> NOH

<!-- END DEPENDENCY_GRAPH.mmd -->


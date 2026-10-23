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

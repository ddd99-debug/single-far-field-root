# R4 initial cold audit — T033 / CB-7H-01, final_candidate002

## Object, independence, and outcome

This is R4's initial independent NONAUTHOR audit of the immutable
\`results/c018_topology/T033/final_candidate002/\` packet. The declared object is
STATEMENT.md S1–S3/F1–F2 **together with** STATEMENT_SUPPLEMENT_001.md.
I read both statements, all six complete PROOF files, all three complete DEP
originals, DEPENDENCIES, READ_ORDER_AND_SCOPE, CLAIM_DIFFERENCE, and both binding
files. READ_SCOPE.json records exact ranges and hashes. No required text was
left behind a truncated tool output.

The initial hash comparison passed for all 15 manifest entries, including byte
counts. FROZEN_BINDING.json itself has SHA256
705ef3fbc64c318f96fdef410c15a29f19d5525d09ede44dce20eb5a90b73cee;
CHECKSUMS.sha256 has SHA256
6aeebf502d41ae8d5b8877bb0974fd8cf84efd19c3952dc6c794bcc5ddeb5a56.
The final initial-report binding independently records the input hashes again.
A hash result establishes the object, not its correctness.

I found **no unsupported carrying implication in the declared S/F chain**.
The reconstructed arguments below withstand the attacks recorded here. This
is a scoped mathematical audit assessment, not proof-service acceptance,
formal verification, a terminal CB/SC conclusion, or a world-priority finding.
No mathematical counterexample to the declared object was found. In
particular, I do not substitute arbitrary Herglotz densities, a stronger
radiation norm, bounded support, or connected added material into its
hypotheses.

First unsupported line within the declared object: **NONE**.

No R1/R2/R3 report, early Q report, M adjudication, or ROOT mathematical opinion
outside this exact packet was read. Copied author labels, source-navigation
declarations, references to earlier ROOT filenames, and self-assessments
inside the packet are exposure, recorded in EXPOSURE.json; none is a premise.
CLAIM_DIFFERENCE was tested as a scope proposal.

Requested role: gpt-6-astra / ultra, fork_context=false, no descendants.
Backend identity: UNKNOWN. I made no model probe or fallback. I created no
other context and own no outstanding asynchronous request. The inherited
thread's other participants, runtime, and counters are not mine to certify.

Fresh service: NOT_SUBMITTED. Formalization: NOT_FORMALIZED.

## Per-clause exact hypothesis audit

| Clause | Hypotheses actually used | Conclusion actually checked | Excluded promotion |
|---|---|---|---|
| S1 | Real k>0; R>0; actual sound-soft ball at the coordinate origin; coefficient-one incident exp(ik d·x); material-to-fluid normal; q is the complete physical total normal trace; t=d·n; physical area R² dω. | The complete signed moment of (1/2−t²) Im(q(t)q(−t)) is strictly negative at every positive radius. | No pointwise sign, q-nonvanishing assumption, radius exception, or angular truncation. |
| S2 | Two fixed bounded smooth one-sided sound-soft materials, each with connected own exterior; the same original k,d,p; actual residual density g=conj(F1−F2); an independent receiving ball of arbitrary positive radius; a is the whole zero-wall normal response to H_g=∫g(θ)exp(−ikθ·x)dθ; Re(q a)=0 on the whole sphere. | g=0 and thus F1=F2; the translated/rotated version with the exact phases also holds. | No equality-implies-same-obstacle theorem; no assertion for every arbitrary L² density; no evaluation inside the opponent's solid. |
| S3 | An actual distinct pair in the stated CB class; one member is a ball; actual nonzero residual F1−F2; real smooth whole-wall normal control of that member. | Arbitrarily small positive finite deformation parameters strictly reduce the full squared L² residual while preserving the explicit smooth-ball/own-exterior geometry and distinctness. | No positive uniform efficiency, inverse estimate, indefinite iteration, or theorem at zero residual. |
| F1 | Any two fixed smooth bounded sound-soft backgrounds with connected own exteriors; fixed original k,d,p; σ,A>0 fixed as R_rem→∞; cells of side h contained in a transverse disk of radius A√R_rem; identical added positive balls of radius σh²; h chosen after fixing each R_rem. | Exact all-wall finite-obstacle far-field differences converge in the whole L²(S²) norm to α(F1−F2), α=(1+iγexp(iφ))/(1+iγ), γ=2πσ/k, φ=kA²/2. | Not a finite exact root; not connected material; not a bounded-support or uniform-reach family; no arbitrary physical charges. |
| F2 | The same solved-source family, with a strengthened diagonal choice of the same positive h(R_rem). | Individual squared far-field norms/area tend to Cσ; local own-exterior fields and own-side old normal traces tend to α times the old ones in every fixed finite smooth norm. | Not uniform on growing sets, through a solid, or in a fixed global geometry class; not convergence of individual far fields in L². |
| Source supplement | The same finite realizations and h choice; their actual new-wall material-outward q; kb small (already kb≤1/4 in the construction); complete layer densities, not assigned sources. | Phase-normalized total new-wall charge/area→4πσ/(1+iγ); new-wall total variation/area has liminf≥4πσ/√(1+γ²). | Not a lower bound on a minimal representation of a paired residual; no upper source-mass claim or endpoint exclusion. |

“CB” and “SC” remain the packet's project-class names. No external project
charter was opened or silently incorporated. The geometry proved for the S3
moved member is explicitly a sufficiently small smooth radial graph of a ball,
obtained by an ambient diffeomorphism; F's complete material is generally
disconnected. No interpretation of those acronyms is used to extend this audit
to a terminal project theorem.

## Physical and forward foundation reconstructed from the copied originals

Let Φ(x,y)=exp(ik|x−y|)/(4π|x−y|), so (Δ+k²)Φ=−δ.
The physical field in an own exterior is U=p+s, and only s is outgoing.
Its far-field convention is s(rθ)=exp(ikr)F(θ)/(4πr)+O(r⁻²).

For a fixed smooth material choose a surrounding sphere Σ. The complete
outgoing DtN has every spherical multiplier k h_l'(ka)/h_l(ka). The radial
Wronskian j_l y_l'−j_l' y_l=1/(ka)² excludes a real-axis denominator zero.
Its imaginary part is strictly positive. The displayed finite outgoing
formula in DEP_C090_C091, lines 267–289, gives
k h_l'/h_l=−(l+1)/a+O(l⁻¹): factor out
−i(2l−1)!!z^(−l−1)exp(iz), compare the remaining finite series with exp(−iz),
and control its derivative on a slightly larger complex disk. Thus the
Helmholtz form is a compact perturbation of the coercive Laplace-reference
form on the truncated exterior.

A homogeneous solution has zero outer trace because the imaginary flux is a
sum of strictly positive multipliers times squared coefficients. The outgoing
extension is zero, and connected-exterior unique continuation makes the
solution zero everywhere in its true fluid. Fredholm index zero gives the
bounded full inverse. This avoids dividing by any obstacle interior
eigenvalue. The total field has outer forcing
(∂r−Λ_out)p, not zero. Arbitrary outgoing wall data use zero incident forcing.

The compactly supported graph maps in the same dependency are identity near
Σ. Their pulled metric and mass are
J(DT)⁻¹(DT)⁻ᵀ and J; both are retained. Their small operator perturbation gives
a uniform forward inverse in a sufficiently small fixed smooth neighborhood.
Differentiating this actual form along finite smooth parameter slices, and
using the own-side boundary estimates proved there, justifies the ordinary
shape derivative and local traces used by S3 and F2. The graph-normal and
surface-area factors are retained at moved basepoints. S3 uses the initial
ball's current normal, where the normal conversion factor is one.

I also read the complete second-trace and critical-norm argument, rather than
treating its title as a premise. It writes V=wν+τ and affine acceleration zero,
and obtains
z=2wΛ(wq)+q[H w²+2τ·∇_Γw−II(τ,τ)].
After the bilinear reciprocal representation, the transport derivative is
integrated on every closed wall, with the area density inside the pulled
divergence. C¹ multiplication on H^(1/2) and the full DtN
H^(1/2)→H^(−1/2) then pay the bound. The carrying uses here only need the
less demanding finite-parameter differentiability and fixed forward
regularity, not a real shape-control inverse. The C091 high-azimuthal
near-diagonal sequence is inspected prior/scope evidence, not a premise of S1
or S2.

For the full sphere densities use
||v||_X²=Σ|v_lm|²/(2l+1), ||f||_Y²=Σ(2l+1)|f_lm|².
The Laplace layer S0 has eigenvalue 1/(2l+1) and is an isometry X→Y with
[S0v,v]=||v||_X². For a kernel with bounded value and separate first
derivatives in its two variables, Schur gives L²→H¹ and, by adjoint duality,
H⁻¹→L². Hilbert-scale interpolation gives H⁻¹/²→H¹/². Comparing the displayed
weights costs at most the factor stated in DEP_FULL_SPHERE_SPACES_AND_FORWARD,
lines 55–69. Mixed derivatives and finite harmonic cutoffs are not needed.

For the reflected kernel R_j=G_j−Φ, prescribe −Φ(·,z) on the WHOLE old wall.
This load and every fixed finite source derivative are O(1/|z|) in the needed
fixed trace norms. The full old inverse controls its Cauchy data on Σ.
Representation at a distant y supplies another factor 1/|y|. Thus
∂_y^α∂_z^β R_j(y,z)=O(1/(|y||z|)) for each fixed finite derivative order.
This is a two-own-solver bound, not a bound by ||F1−F2|| or a continuation
through either material.

Finally, bilinear Green reciprocity gives
F_j(ω;α)=F_j(−α;−ω) and
G_j(·,z)^∞(θ)=U_j(z;−θ).
The outgoing/outgoing Wronskian cancels; every old wall remains. For outgoing
wall datum f the corresponding far field is
∫f ∂νU_j(·;−θ)dS. These are mathematical testing families. Neither p's
coefficient nor the physical incident direction is changed.

## S1: full moment, tails, and every radius interval

Write z=kR, w_l=2l+1, L_l=l(l+1),
Δ_l=(2l−1)(2l+3), d_l=w_l/Δ_l, and
Q_l=−ik/(z²h_l). Directly differentiate the complete zero-wall radial solution:
q(t)=Σ w_l i^l Q_l P_l(t).
Its Wronskian gives
T_l'=−2j_l y_l/(z²|h_l|⁴) and
Im(Q_l²)=−(k²/z²)T_l', where T_l=j_l²/|h_l|².

The finite Hankel expression implies P=z²|h_l|² is an even polynomial in 1/z
with constant term one. From u''+(1−L_l/z²)u=0 obtain
P'''+4(1−L_l/z²)P'+4L_l P/z³=0.
Its coefficients satisfy
a_(m+1)=(2m+1)(L_l−m(m+1))a_m/[2(m+1)],
hence
P=Σ_(m=0)^l [(l+m)!/(l−m)!] binom(2m,m)/(4^m z^(2m)).
All coefficients through l are positive; the first correction is L_l/(2z²)
and the last is [(2l−1)!!]²/z^(2l). This pays both lower Hankel bounds,
including l=0.

On every compact positive z interval the regular series gives
|j_l(z)|≤C z^l/(2l+1)!!. Consequently the ENTIRE tails obey

- |Q_l|≤k z^(l−1)/(2l−1)!!;
- T_l≤C² z^(4l+2)/[((2l+1)!!)^2((2l−1)!!)^2];
- |T_l'|≤2C z^(4l+1)/[(2l+1)!!((2l−1)!!)^3].

Polynomial degree weights, differentiated sums, and boundary terms in
summation by parts are therefore summable locally uniformly in z. For
physical t, |P_l(t)|≤1 pays the angular products as well.

Define W=Σd_lT_l and V=Σw_lT_l/Δ_l²; V≥0. Legendre orthogonality and
tP_l=((l+1)P_(l+1)+lP_(l−1))/w_l give the exact wall average
−(1/2)Σd_lQ_l²+
Σ[2(l+1)(l+2)/(2l+3)]Q_lQ_(l+2).
The diagonal identity is
w_l/2−(l+1)²/(2l+3)−l²/(2l−1)=−d_l/2, including l=0.

The adjacent radial Wronskian gives
Im(Q_lQ_(l+1))=−(k²/z²)(T_l−T_(l+1));
the three-term recurrence gives
Q_lQ_(l+2)=z(Q_lQ_(l+1)+Q_(l+1)Q_(l+2))/(2l+3).
Putting b_l=(l+1)(l+2)/(2l+3)² and c_l=b_l+b_(l−1), with the negative
endpoints zero, gives
c_l−c_(l−1)=2w_l/Δ_l².
The l=0 and l=1 endpoint values are 2/9 and 6/25 respectively.
The terminal term c_NT_(N+1) tends to zero by the factorial bound. Thus

I(R):=∫_(∂B_R)(1/2−t²)Im(q(t)q(−t))dS
      =2π[W'(z)−8zV(z)].

No sign of T_l−T_(l+1) is assumed.

For l≥1,
|T_l'|≤1/(1+L_l/(2z²))≤z/√(2L_l).
The rational majorant
d_l/√L_l≤(8/3)/(w_l²−4)−(2/3)/(w_l²−1)
sums to 13/18. Replacing its first value 9/20 by the exact
3/(5√2) yields
Σ_(l≥1)d_l|T_l'|
≤z[3/10+49/(180√2)]<(89/180)z,
using 1/√2<5/7. Thus W'≤−sin(2z)/3+(89/180)z.
This is an all-degree estimate.

The radius coverage was recomputed as follows.

| Interval | Entire-tail and positive-sum comparison | Strict sign |
|---|---|---|
| 0<z≤1 | The l=1 derivative term is ≤(2/5)z⁵/(1+z²)^(3/2)≤z/(5√2)<z/7. For l≥2 the first majorant is 2/405 and successive ratio ≤1/875, so the whole remainder is <z/100. Concavity and the alternating sine series give sin(2z)≥z sin2≥(286/315)z>(9/10)z. | W'<−3z/10+z/7+z/100=−103z/700<0; V≥0. |
| 1≤z≤π/2 | sin(2z)≥0; sin z≥5/6; V≥T0/9. | 8zV≥50z/81>(89/180)z. |
| π/2≤z≤2 | T0>81/100, T1>81/500, so V>342/3125>1/10. | W'−8zV<1/3−(11/36)z<−1/8, using z>3/2. |
| 2≤z≤9/4 | T0≥1/2. δ=z−arctan z increases; δ(2)>5/3−π/4>π/4 and δ(z)<9/4<3π/4. Therefore T1=sin²δ≥1/2 and V≥26/225>1/10. | The same strict bound 1/3−(11/36)z is negative. |
| 9/4≤z≤3 | δ(9/4)>97/52−π/4>π/3, using π<22/7<291/91. Also arctan3>π/3 and π>3 give δ(3)<2π/3. Thus T1≥3/4 and V≥9/100. | W'−8zV≤1/3−(203/900)z≤−209/1200. |
| z≥3 | T0+T1≥1−1/√(1+z²), the smaller eigenvalue of the exact two-by-two quadratic form on (sin z,cos z). Since 3/25>1/9 and 1/√10<19/60, 8zV>(82/135)z. | W'−8zV<1/3−(61/540)z≤−1/180. |

For the fifth row arctan3>π/3 follows from 3>√3. The fourth row uses only
3<π<22/7<10/3 and arctan x<x. The two retained positive terms
V≥T0/9+3T1/25 are a lower bound for the full sum, paired with the full
derivative-tail bound, not a two-mode model. Endpoints overlap and every z>0
is covered. The surface factor is exactly 2π because R²k²/z²=1.

The algebra source/output saved beside this report check the general
polynomial identities and the rational/radical comparisons with exact
BigInt rational arithmetic. There are 37 logged entries: 36 substantive
algebra/comparison checks and one final displayed-coefficient identity.
The last entry is not an independent derivation of the F2 coefficient;
that derivation is below. No radius sample or numerical scattering was run.
The analytic infinite-tail justification is the argument above, not the log.

## S2: actual source class and the most dangerous lemma

In each OWN exterior, whole-wall Green representation gives
s_j=−∫_Γj Φ q_j and
F_j(θ)=−∫_Γj q_j(y)exp(−ikθ·y)dS.
The interior identity used to remove the incident-plane terms involves only
the known entire plane, never an unknown field through material. Let both
compact walls lie in |y|≤L, put K=kL, and M=Σ_j∫|q_j|<∞.
These are pair-specific finite constants.

In a complex harmonic basis with Y_(l,−m)=conj(Y_lm), the plane addition
formula and regular Bessel series give
||g_l||_(ell²_m)
≤4π M exp(K²/6) √((2l+1)/(4π)) K^l/(2l+1)!!.
The source signs are +1 and −1 before taking the conjugate residual.
This retains every m, all actual surface measures, and both entire old walls.

For the receiver ball,
a_lm=4π(−i)^l Q_l g_lm.
The nonzero Q_l and the factorial bound above yield
||a_l||_(ell²_m)≤C√(l+1)(zK/4)^l/(l!)².
For each fixed integer m, μ=|m|, factor only the meridian factor:
a's m-th Fourier coefficient is
(1−t²)^(μ/2) A_m(t), where
A_m=Σ_(l≥μ)κ_(lμ)a_lm P_l^(μ)(t),
κ_(lμ)=√((2l+1)(l−μ)!/[4π(l+μ)!]).
The derivative here is the ordinary μ-th derivative. Cauchy's polynomial
bound and Σx^l/(l!)²≤exp(2√x) prove
log⁺M_(A_m)(r)≤C_m√(1+r)+C_m log(2+r).
No uniform m cutoff is needed: if a≠0 at least one of these entire functions
is nonzero.

On −1<t<1, taking every Fourier coefficient of the physical identity gives
qA_m+q* A_(−m)*=0, where f*(t)=conj(f(conj t)).
After entire continuation, the combinations
(A_m+A_(−m))/2 and (A_m−A_(−m))/(2i) satisfy
qb+q*b*=0. For m=0 use A0. Thus a nonzero response would give a nonzero
entire b of the stated order ≤1/2. This reduction neither divides by q
nor crosses a meridian pole.

I checked the two growth facts rather than assuming an indicator for q/q*.
The Frobenius recurrence of y_l has
c_n=c_(n−1)/[2n(2l+1−2n)], c0=1.
For n,l≥1 the absolute denominator is at least 2l, so at fixed z the
remaining series is a geometric O_z(1/l) error when l>z²/2. Consequently
−y_l=(2l−1)!!z^(−l−1)(1+O_z(1/l)),
and Re Q_l≥c_z k z^(l−1)/(2l−1)!! for all sufficiently large l.
The upper factorial bound shows q has order at most one.

Rodrigues gives P_l(iτ)=i^l R_l(τ), with R_l having nonnegative coefficients
and leading coefficient (2l−1)!!/l!. Therefore
Re q*(iτ)≥c(k/z)Σ_(l≥l0)(2l+1)(zτ)^l/l!−P(τ),
where P is a finite polynomial from the low modes. The right side is at
least c'(1+τ)exp(zτ) for large τ. Thus q has order exactly one.

Set q_−(t)=q(−t), e=q*−q_−. Its exact coefficients are
(2l+1)(−i)^l 2ik j_l(z)/(z²|h_l(z)|²).
The same radial bounds give
|coefficient_l|≤C(l+1)^(3/2)(z³/8)^l/(l!)³.
Hence log⁺M_e(r)≤Cr^(1/3)+C log(2+r), using
Σx^l/(l!)³≤exp(3x^(1/3)).
Star/reflection also give e*=−e_−.

The most dangerous carrying lemma is the common-zero-safe quotient step
(PROOF_S_SOURCE_CHAIN, lines 88–100). Here is its full reconstruction.

Suppose f,g obey log⁺M(r)=O(r^ρ+log r), g not identically zero, and h=f/g is
entire. Remove their finite origin-zero factors. Jensen on a circle with no
boundary zero gives mean(log|g|)≥log|g(0)|, so
mean(log⁻|g|)≤mean(log⁺|g|)+C.
Pointwise away from the finitely many boundary exceptions,
log⁺|h|≤log⁺|f|+log⁻|g|; its circle mean is O(r^ρ+log r).
For an outer radius s between 2r and 3r avoiding zeros, the Poisson majorant
of the subharmonic log⁺|h| has kernel at most (s+r)/(s−r)≤3 on |t|≤r.
Thus log⁺M_h(r)=O(r^ρ+log r). Restored origin powers add only O(log r).
Common zeros do not create a missing denominator lower bound: entirety of h
has already removed those singularities.

Reflect qb+q*b*=0 and use q*=q_−+e. Exact elimination gives

q[bb_−−b*b_−*]=−e b*b_−+e_− b*b_−*.

If the bracket were a nonzero entire function, numerator and denominator
would both have order ≤1/2, and their quotient is the already entire q.
The lemma would make q have order ≤1/2, contradicting its exponential lower
bound. The bracket is therefore identically zero. Multiplying the original
and reflected equations now gives
(qq_−−q*q_−*)bb_−=0.
Since b is nonzero, bb_− is not the zero entire function, so the integral
domain property gives qq_−=q*q_−*. S1 excludes precisely that identity:
on real t it would make the complete signed imaginary moment zero.

This eliminates every possible nonzero b, then every A_m, then a, then g via
the nonvanishing Q_l. Shared zeros of q and q*, or of b and its reflection,
were never discarded. I did not insert an additional minimum-modulus theorem
or a pointwise product-order assertion.

For a center x0, y=x−x0, q_c=exp(ikd·x0)q0. The testing density in these
coordinates is
g0(θ)=exp(ikd·x0)exp(−ikθ·x0)g(θ).
Linearity gives Re(q_c N_cg)=Re(q0 N0g0).
Equivalently, the transformed unit-plane obstacle residual has the conjugate
phase exp(ik(d−θ)·x0), so it remains an actual compact-wall Fourier source.
A common rotation transforms d, source positions, and sphere directions.
There is no hidden rescaling of the physical incident coefficient.

## S3: finite descent, and the strongest failed range inference

For r=F1−F2≠0 at a ball member let
G=Re(q N_D1 conj(r)). S2 says G is not identically zero.
The actual outgoing derivative has whole-wall datum −h q. Complete reciprocal
representation gives
dot F1(θ)=−∫h q ∂νU_D1(x;−θ)dS,
J'[h]=−2∫hG dS for J=||r||².
Thus the REAL smooth choice h=G gives J'[h]=−2||G||²<0.

Finite smooth dependence follows from the full fixed-domain inverse already
reconstructed. Hence J(ε)=J(0)−2ε||G||²+o(ε), strictly less than J(0) for
all sufficiently small positive ε. The sphere's graph remains a positive
smooth radial graph and is obtained by a compactly supported ambient
diffeomorphism. A small interior witness in the initial symmetric difference
can be protected by its positive wall clearance, preserving distinctness.
No field is evaluated in the fixed member's solid.

The tempting stronger inference fails: injectivity of this actual-source
adjoint does not give a bounded real inverse or a positive uniform ratio
||G||/||r||. The complete included C091 proof constructs actual nonzero
near-diagonal sphere/graph residuals with arbitrarily inefficient complete
gradients, while paying nonlinear leakage by amplitudes depending on their
exact small derivative. Its pure azimuthal property is for the linear
derivative, not the nonlinear residual. S3 expressly avoids the false
uniform-efficiency conclusion and normally leaves the ball receiver class
after its first step.

## F1: independent planar inverse and solved source

Use R for R_rem in this section and L=A√R. On the disk Ω_L transverse to d
let x_z=−Rd+z and define
H_j a=4πσ∫_Ω G_j(x_z,x_z')a(z')dz',
A_j^s=I+H_j, f_j=U_j(x_z),
Q_j^s a=4πσ∫_Ω U_j(x_z;−θ)a(z)dz.
The old-wall bounds give |f_j−exp(−ikR)|≤C/R and
|R_j(x_z,x_z')|≤C/R², with fixed source-family derivative constants.
The sheet is an auxiliary source equation, not a new physical wall.

The free kernel is σexp(ik|z−z'|)/|z−z'|. It is bounded on each finite disk.
For k+iε, transverse Fourier transformation of the 3D fundamental solution
and its normal derivative jump gives
Φhat(q,t)=i exp(iκ|t|)/(2κ),
κ=√((k+iε)²−|q|²), Reκ,Imκ>0.
At t=0, Re(i/κ)=Imκ/|κ|²>0. Extend a disk density by zero and apply Plancherel.
On the finite disk exp(−ε|z−z'|)→1 in operator norm by an integrable Schur
bound, so Re<H0a,a>≥0. This checks the outgoing sign. At grazing the
limiting multiplier is singular; it has not been made uniformly bounded.

The complete reflected perturbation has norm
≤4πσ C_D |Ω_L|/R²=O(1/R).
For large R the real form of A_j^s is ≥||a||²/2.
The same bound holds for its Hilbert adjoint. Lower boundedness gives an
injective operator with closed range, and the adjoint kernel is zero, so the
range is all L². Thus ||(A_j^s)⁻¹||≤2, without any resonance or spectral
simplicity assumption.

The solved density has ||a_j||≤CL. For
h_R=f1−f2−(H1−H2)a2,
||h_R||≤C(L/R+L³/R²)=CL/R and
||a1−a2||≤2||h_R||. The reflected-kernel difference remains in this equation.

Let γ=2πσ/k, c=iγ, T=1/(1+c). For z=Lu, |u|<1, the exact radial integral
about z is
H0 1(Lu)=c+σJ_L(u)/(ik),
J_L(u)=∫_0^(2π)exp(ikL ell_u(φ))dφ,
ell_u(φ)=−u·e_φ+√(1−|u|²+(u·e_φ)²).

This produces a serious failed attack: at u=0, |J_L(0)|=2π, so a uniform
pointwise constant-profile claim would be wrong. The written proof does not
make it. For every fixed 0<|u|<1, ell'_u is nonzero on each open semicircle:
its derivative with respect to cosφ is
−r+r²cosφ/√(1−r²+r²cos²φ)<0.
Remove small neighborhoods of the two endpoints, integrate by parts on the
remaining intervals, and then shrink the removed lengths. Thus J_L(u)→0
almost everywhere. The bound |J_L|≤2π gives
E_L:=||J_L||_(L²(unit disk))→0 by dominated convergence.

The actual trial exp(−ikR)T has equation residual
≤(σ|T|/k)L E_L+CL/R. The last term includes BOTH old reflection and old
scattered source. The proved inverse yields
||a_j−exp(−ikR)T||≤CL(E_L+R⁻¹).
No prescribed charge, pointwise density limit, or rate for E_L is required.

## F1: complete angular output versus large individual radiation

For the mathematical sheet layer w=4πσ∫G_j a, its derivative jump is
−4πσa. Adding the Green identities on both sides, with zero trace on every
old wall, gives
c_rad||Q_j^s a||²=4πσ Im<H_j a,a>
                       =4πσ Im<A_j^s a,a>,
c_rad=k/(16π²).
The pairing is linear in the first slot. Smooth compactly supported sheet
densities approximate the L² densities at this fixed disk; layer and
far-field maps are bounded there, so the identity extends. No edge source is
inserted. The sign also follows from the distributional equation
(Δ+k²)w=−4πσa δ_plane.

Apply this identity only to the solved difference with
A_1^s(a1−a2)=h_R:
||Q_1^s(a1−a2)||≤√(4πσ/c_rad)√(||h_R||||a1−a2||)≤CL/R.
This does not bound Q_j^s on arbitrary sources uniformly in disk size.
Therefore the grazing sector and the later divergent individual radiation
do not invalidate the estimate.

For the actual auxiliary family set
B(ω,θ)=F1(ω;−θ)−F2(ω;−θ). Reciprocity gives B(−d,θ)=F(θ).
At r_z=√(R²+|z|²), ω_z=x_z/r_z, the whole outgoing family has
U1(x_z;−θ)−U2(x_z;−θ)
=exp(ikr_z)B(ω_z,θ)/(4πr_z)+e_R,
||e_R(z,·)||₂≤C_ret/R²,
||B(ω_z,·)−F||₂≤C_ang |z|/R.
Here C_ang and C_ret are the actual two-background bounds, not multiples of
||F||. Since ||a2||₁≤CL²,
(Q1^s−Q2^s)a2=t_R F+e_ang,
t_R=σ∫exp(ikr_z)a2(z)/r_z dz,
||e_ang||₂≤Cσ(C_ang L³/R²+C_ret L²/R²).

The phase is exp(ik(r_z−R)), not one. Put z=√R ζ and use the uniform expansion
r_z−R=|ζ|²/2+O(R⁻¹). The normalized density error costs O(E_L+R⁻¹).
Thus
t_R→σT∫_(|ζ|<A)exp(ik|ζ|²/2)dζ
    =iγ(1−exp(iφ))/(1+iγ), φ=kA²/2.
The full sheet residual is
F−Q1^s a1+Q2^s a2
=(1−t_R)F−Q1^s(a1−a2)−e_ang,
with bound
C1||F||(E_L+R⁻¹)+C2(R⁻¹/²+R⁻¹) from αF.
This is an absolute, all-angle estimate, including when F=0.

The exact polar integral gives
α=(1+iγexp(iφ))/(1+iγ).
For σ=k/(2π), A²=π/k, γ=1 and φ=π/2, so α=0.
No arbitrary complex control was selected.

## F1: finite positive-sphere/cell realization, without a mode reduction

Fix R first. Select all square cells C_i of side h contained in Ω_L.
Their omitted strip has area O(Lh+h²). Put b=σh²,
x_i=−Rd+z_i, y_i(ξ)=x_i+bξ, and B=Nb=σ|Ω_h|.
For small h, b<h/4 and kb≤1/4. All balls are disjoint, positive, and in the
common remote fluid. Every old wall remains unchanged. Removing finitely
many separated balls preserves connected own fluid: any obstructed path can
be detoured in disjoint collars.

The exact physical ansatz is
U_j,new=U_j−Σ_i b∫G_j(·,y_i(η))τ_j,i(η)dS_η.
With v_i=√b τ_i and g_i=√b U_j(y_i(·)), the whole sphere equation is A_jv=g.
It includes the complete S_(kb) diagonal, the complete reflected diagonal,
and all off-diagonal kernels bG_j. Surface Jacobian b² and physical layer
density τ/b are retained.

Compare A_j to diag(S0) plus the free planar cell matrix acting only on its
constant coefficients. In e=1/√(4π) the point matrix is
4πbΦ(z_i−z_l) off diagonal, zero on the diagonal.
The cell matrix INCLUDING its self cell is
M_cell,il=(4πσ/h²)∫_Ci∫_Cl Φ(z−z')dz'dz.
It is exactly compression of H0 to the orthonormal functions 1_Ci/h, so its
real quadratic form is nonnegative. Nonconstant sphere modes still have
S0; they have not been removed from the equation or its residual.

Let V_h=1+log(1+L/h)+kL. At fixed R the complete error is bounded by
ε_h=C[kb+σhV_h+σbV_h]→0:

1. The self-kernel difference (exp(ikb|ξ−η|)−1)/(4π|ξ−η|) has bounded value
   and separate first derivatives of order O(kb).
2. At center distance s≥h, replacing the full cross kernel by its center
   value costs Cb²(k/s+1/s²), including separate sphere derivatives.
   Annular row and column sums give C(b²/h²)V_h=CσbV_h.
3. For distant cells, average-to-center error is Cbh(k/s+1/s²), summing to
   CσhV_h. The finitely many neighboring cells and the self cell are bounded
   directly after scaling unit squares, at cost Cσh. No differentiation
   across a touching-cell singularity is assumed.
4. The full trace-space interpolation proved above turns these kernel bounds
   into X→Y bounds; block Schur gives the sequence norm.

The actual old reflected operator has norm ≤C_D B/R²=O(1/R), including its
diagonal and derivatives. Therefore
Re[A_jv,v]≥(1−ε_h−C_D B/R²)||v||_(ell²X)².
Choose R large and then h small to make each subtraction at most 1/4.
Via diag(S0) this is a Hilbert-space lower bound. The adjoint argument again
proves the full inverse norm ≤2. This is the transverse planar argument;
the copied axial Toeplitz inverse is not imported.

The exact solved layers vanish on EVERY new wall by their equation, on
EVERY old wall by G_j, and have outgoing correction. Own-exterior uniqueness
therefore identifies them with actual original-plane finite-obstacle
solutions. No isolated-ball charge approximation has been imposed.

For completeness, let P_h be cell averaging in L²(Ω_L), extended by zero
across the omitted strip. Continuous-function approximation and L² density
give P_h→I strongly. The Galerkin solution of
P_h A_j^s a_j^h=P_hf_j satisfies
||a_j^h−P_h a_j||≤2||A_j^s||||a_j−P_h a_j||→0.
Lift its piecewise constant values by
vhat_j,i(ξ)=√b a_j,i^h.
Its norm is exactly ||vhat_j||²=4πσ||a_j^h||².

The full sphere equation residual is bounded by
ρ_j(R,h)
=[ε_h+C_R(h+b)B]||vhat_j||+C_R(h+b)√B→0.
The smooth old kernel and source at this fixed disk pay the C_R terms.
Hence ||v_j−vhat_j||≤2ρ_j.

For ANY complete sphere density, the derivative jump of its positive layer
is −v_i/b^(3/2). Adding exterior and ball-interior Green identities, with all
old-wall traces zero, yields
c_rad||Q_jv||²=Im[A_jv,v].
This uses the mathematical layer inside future balls, not an extension of
the physical total field. For e=v_j−vhat_j, A_je is the negative residual, so
||Q_je||≤√(2/c_rad)ρ_j.
Thus full density error controls complete angular radiation even though an
unrestricted radiation operator norm need not stay bounded as R increases.

Finally, at fixed R the smooth auxiliary direction family gives sphere-to-cell
far-field error O_R(h+b) times Σb|a_i^h|; the latter is bounded by
σ√|Ω_L| ||a_j^h||. Galerkin convergence supplies the remaining Q_j^s error.
Consequently each individual finite-obstacle field has far-field error
ε_real(R,h)→0 relative to its sheet output, at fixed R.

Choose one positive h(R) after each R so that separation, coercivity,
h≤R⁻¹, and ε_real≤R⁻¹ all hold. The proof asserts existence of such a
choice, not a uniform-in-R discretization rate or a numerical geometry
certificate. Combining it with the independent sheet and angular errors
establishes precisely F1.

## F2: cost, local fields, and one joint diagonal

The solved-sheet bounds give
f_j=exp(−ikR)+O_(L²)(√area_R/R),
a_j=exp(−ikR)T+o_(L²)(√area_R).
With the pairing linear in the first slot,
<f_j,a_j>/area_R→conj(T), whose imaginary part is
γ/(1+γ²)>0. The complete flux identity gives

||Q_j^s a_j||²/area_R
→4πσγ/[c_rad(1+γ²)]=Cσ.

The fixed old far field contributes a cross term O(√area_R), negligible
after area division. The finite-realization absolute error ≤R⁻¹ is also
negligible there. At γ=1, σ=k/(2π), Cσ=16π².
Since area_R=π²R/k, the individual squared norm is asymptotic to
16π⁴R/k. I recomputed this product independently of the author's erratum
label. The correction to an older π³ display does not create a gap in these
frozen bytes.

For a fixed compact K of the true old exterior, expand the SOURCE variable
of the full Green kernel, including the old boundary correction:
G_j(x,x_z)=exp(ikr_z)U_j(x;−ω_z)/(4πr_z)+O_(C^m(K))(R⁻²).
This follows by expanding Φ and its entire trace on the old wall, then
applying the same fixed inverse and own-side regularity. Differentiating
the fixed smooth incident data gives
U_j(x;−ω_z)=U_j(x;d)+O_(C^m(K))(|z|/R).
Together with ||a_j||₁≤CL², this gives
U_j^s=(1−t_j,R)U_j+O_(C^m(K))(L³/R²+L²/R²),
where t_j,R→1−α by the same solved-source Fresnel calculation.
Own-side smooth old-wall collars obey the analogous estimate, so old
physical normal traces converge too.

At fixed R the complete layer evaluation from the separated finite disk to
K is bounded ell²X→C^m(K): dual trace norms of the smooth kernel are
uniformly bounded on the unit spheres, and sequence Cauchy–Schwarz costs
√(Nb), finite at this R. The density residual, the cell error, and Galerkin
error therefore all tend to zero. No field value inside an old or new solid
is used.

The written diagonal argument can be made explicit without adding an
estimate: take an exhaustion K_n bounded in a fixed ball of radius growing
with n, and include finitely many own-side old-wall derivative norms up to
order n. Select n(R)→∞ slowly enough that K_(n(R)) is contained well inside
the remote disk's distance from the old material (for example choose the
exhaustion inside B_n and n(R)≤√R for large R). Then at each R there are only
finitely many separated norms to pay. Choose the SAME positive h(R) to make
all those errors, the far-field error, and the charge error below R⁻¹.
Each fixed K,m is eventually included. This is an unpacking of the stated
fixed-K-then-diagonal order, not a uniform assertion on K_(n(R)) in the
large-R sheet estimates.

At α=0 local fields can tend to zero while individual radiation grows:
each finite object still has coefficient-one incidence, but the added
material escapes. Passing to a local limit and imposing its incident
condition at infinity would exchange two different limits and would be
invalid.

## Source supplement: actual jump, rather than an assigned charge

The finite layer expression is mathematically defined throughout the OLD
exterior, including the future balls. It solves Helmholtz inside each such
ball and has zero boundary trace. Since kb≤1/4<π and the first Dirichlet
eigenvalue of a 3D radius-b ball is π²/b², this auxiliary interior solution is
zero. This standard eigenvalue fact can also be seen from the positive
radial ground state sin(πr/b)/r; separation gives no smaller nonradial
eigenvalue. The raw-normal proof is not relying on an exterior interior-pole
exclusion for the old background.

The exterior-minus-interior normal derivative jump of the SUBTRACTED layer
is +τ_i/b. The remaining terms are smooth across this wall. Thus the actual
material-outward exterior derivative is q_new=τ_i/b.
The sign, b² area, and v_i=√b τ_i give
Σ_i∫_(sphere_i)q_new dS=Σ_i√b∫_(S²)v_i dω.
Exterior smoothness identifies this distributional equality with the actual
smooth normal trace; the integral of its absolute value is legitimate.

Duality with the constant harmonics, whose squared norm over the family is
4πNb, gives
|Σ∫q_new−4πσ∫_Ωh a^h|
≤2√(4πNb)ρ(R,h).
This extracts only the total charge from the full H⁻¹/² error. It does NOT
claim an L¹ bound on the density from that norm.
At fixed R this error tends to zero, and Galerkin convergence pays the
remaining integral error. The joint diagonal above pays it simultaneously.

Finally ||a−exp(−ikR)T||₂=o(√area_R), so after multiplying by exp(ikR) and
dividing by area_R the actual new-wall total charge tends to 4πσT.
Triangle inequality gives the claimed liminf of total variation at least
4πσ|T|. For γ=1, A²=π/k, the individual source-mass coefficient in unnormalized
units is √2π²R. Common new walls can have cancelling DIFFERENCE sources;
the supplement expressly does not lower-bound a minimal paired source.

## Attack record and classification

| Hostile attack | Reconstruction and disposition |
|---|---|
| Reverse the outgoing sign or drop the physical area factor in S1. | The Q_l Wronskian, Im(Q_l²), adjacent Wronskian, and R²k²/z² cancellation give exactly 2π(W'−8zV). No sign/normal error found. |
| Find a radius or high-degree tail escaping the claimed sign. | All six overlapping intervals and the entire derivative tails were recomputed. No numerical radius sampling was used. No uncovered positive radius or unbounded tail remains. |
| Use shared zeros to defeat the S2 quotient step. | Jensen controls the mean reciprocal logarithm and Poisson controls the entire quotient. All shared zeros are retained. This is the most dangerous lemma reconstructed above; the attack fails. |
| Use a nonaxisymmetric actual compact source. | The addition-theorem vector estimate retains all m, and each real Fourier combination gives the same entire b contradiction. No axisymmetric-source assumption is present. |
| Use arbitrary density b=i q* as a formal phase-locked receiver trace. | Such a proposed trace has order one, not the order ≤1/2 forced by the actual compact-wall source. It is not an admissible counterexample to S2. I do not infer any universal arbitrary-L²-density theorem from this failure. |
| Turn qualitative finite descent into a useful iterative inverse. | This would be an unsupported stronger claim, but is explicitly not declared. Included C091 explains why no uniform efficiency is inherited. |
| Refute the constant sheet trial at the disk center. | The residual indeed does not vanish there. The proof uses almost-everywhere convergence plus bounded domination for normalized L², which is sufficient for its source integral. No carrying gap. |
| Lose a planar or finite-sphere resonance. | Real accretivity of the actual free planar kernel, small old return, and full X/Y perturbation yield both inverses. No symmetry, simple eigenvalue, or retained finite spectral block is assumed. |
| Apply a uniform radiation norm where grazing makes it false. | The proof uses the exact flux identity on the solved difference and on the realized residual. Large individual radiation is separately computed and is compatible with the difference estimate. |
| Replace the finite solved fields with assigned monopoles. | Constants are only Galerkin trials. The full sphere residual is controlled in ell²H⁻¹/², then its complete far field by flux; every actual wall is solved. |
| Infer physical source mass directly from an H⁻¹/² norm. | The proof first identifies the actual jump by the zero auxiliary interior solution, uses duality only for total charge, and uses triangle inequality only after that. |
| Swap limits to obtain a finite equal-data CB pair. | Support escapes, radii shrink, and the complete added material is disconnected with identical common exposed walls. No such limit is claimed or licensed. |

Mathematical error in a carrying line: none found.
Incomplete carrying proof: none found in this reconstruction.
Scope/miswording: the copied setup's historical “first unpaid arrow” and
AUTHOR-only status prose describe its earlier stage; the later complete
proof pays that arrow. They are not present-tense gaps or acceptance
premises. The generic project acronym CB is not a new definition in this
packet; the explicit geometric content certified here is recorded above.
The packet's operational sentence in the supplement about no review yet
requested is historical author metadata, not a mathematical hypothesis.

Reviewer-authored carrying repair: **NONE**. The explicit diagonal indexing,
Jensen/Poisson details, and exact arithmetic here reconstruct arguments
already written in the packet; they do not substitute a new carrying lemma.
This audit is not self-acceptance of a reviewer-created replacement theorem.

## Separate grades: correctness, prior-relative novelty, gain, terminal role

**Correctness.** The declared S1–S3/F1–F2 plus actual-source supplement survive
this full-chain hostile reconstruction. Assessment is limited to these
frozen bytes and explicit norms/quantifiers. S4 and the alternate
complex-order contour work are wholly outside it.

**Inspected-prior novelty.** Only the copied C090/C091 and axial/full-array
dependencies were inspected for prior comparison. S1's all-radius signed
moment and S2's actual-source entire-order exclusion are not supplied by
those inspected earlier arguments. S3 is the ordinary finite-descent
consequence, with broader receiver nonstationarity than C091's particular
near-diagonal sequence but no quantitative efficiency gain. F1's transverse
positive operator, disk-source limit, Fresnel multiplier, and finite cell
realization are different derivations from the copied axial inverse and its
unresolved scalar return. F2/supplement compute costs of this same specified
family. I did not inspect phase037, an entire local corpus, or public
literature; therefore its historical shielding comparison is not a new
independently established priority fact here. No world-first or whole-corpus
novelty grade is justified.

**Actual state/range gain.** S2 eliminates a stationary residual in the
actual compact-wall source class at any spherical receiver; S3 provides an
actual, small, real finite deformation with strict full-norm descent. F
produces exact finite original-plane many-component obstacles and their
full-norm residual asymptotic, with explicitly separated sheet, angular, and
realization errors, and pays individual radiation/local/source costs.
It supplies an existence choice of h, not numerical coordinates with a
certified error bound, protected non-diagonal controllability, or a uniform
finite correction budget.

**Terminal CB/SC contribution.** No terminal target is resolved. The new
balls are genuine positive finite components in common accessible remote
fluid; old walls and both old response kernels are retained. Their exposed
walls are common to both problems. Diameter grows at least R−C_old−b,
b=σh²→0, reach is at most b, and component count diverges. Added area/volume
can be small without controlling these defects. Connecting material would
change its actual new-wall response and is not estimated here. S3 does not
provide a reusable receiver theorem after leaving the sphere.

Exactly one first open arrow beyond this scoped object:
**obtain a complete actual residual correction in the original connected
material class while preserving protected distinctness and paying its
cumulative new-wall and geometric costs.**
This is not represented as a falsity or as a gap inside the deliberately
scoped S/F claims.

## Reproduction, errors, and closeout

1. Recompute SHA256 and byte size of every frozen entry and compare both
   manifests. INPUT_HASH_CHECK_001.json is the first check; INITIAL_BINDING
   records the later input equality and report hash.
2. Read the exact ranges in READ_SCOPE.json. In particular read the complete
   dependency copies, not only their claimed verdicts or selected sections.
3. Rebuild the analytic steps above, then evaluate runExactChecks() from
   EXACT_CHECK_SOURCE_001.js in an ECMAScript 2020 runtime and compare its
   JSON to EXACT_CHECK_OUTPUT_001.json. That script has no dependencies and
   no scattering computation.
4. Keep the source supplement and the fixed-R-before-h diagonal order in
   scope. Do not transfer this review to changed bytes, S4, alternative
   contour proofs, or connected additions.

One interpreter availability command, python --version, failed because the
WindowsApps python.exe could not be started. The exact returned diagnostic is
retained separately. No retry, installation, interpreter-path search, or
configuration change followed; exact rational checks ran in the existing
functions.exec JavaScript runtime. This tool failure is not evidence about
the mathematics. No memory/search/fresh-service retry, Goal/Git/GitHub,
account/configuration/database/permissions/service operation, model probe,
floating scattering, scan, optimization, or Lean action was performed.

All writes belong to this R4 directory and are append-only. No author,
old-review, peer, input, or canonical-control file was changed. No descendant
exists, and this reviewer has no pending owned request. The review returns
normally to the sole scheduler; it does not authorize publication or a future
batch.

Terminal verdict: **CHECKPOINT**.


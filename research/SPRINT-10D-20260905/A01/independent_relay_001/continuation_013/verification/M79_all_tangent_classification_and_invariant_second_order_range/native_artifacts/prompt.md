Run_id: 20260909T102101Z_580127d1fc57. Statement: # Complete physical tangent freedom and invariant second-order range

problem_id=relay001/continuation_013_central_range.
RH_MODE=RETHLAS_ONLY; history visibility is the current input, its explicitly
staged references, complete selective retained dependencies, and fresh work.
Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
This is a complete scoped author candidate for controller-owned verification.
The original fixed-plane alternatives A and B remain unresolved.

## Objects and hypotheses

Set k=1,d=e_z temporarily. Let a,b be the unique roots of sin r-r cos r in
(4493/1000,4494/1000) and (7725/1000,7726/1000), respectively. Let
Psi(theta)=theta_x+i theta_y, t=theta_z, M=1-t^2, U0=j1(r)Psi,
kappa_R=j1'(R), h_l=j_l+i y_l. All real and complex spherical functions use
the conventions in CORE_PROOF Section 1 and the reproduced retained proof.

A common homogeneous physical tangent is a smooth outgoing Helmholtz field
H on r>=a with H(R)=-kappa_R Psi h_R for real smooth h_a,h_b on S2.
There is NO angular ansatz on these fields or speeds. A first tangent for
the literal incident path (1-epsilon)U0+epsilon exp(ix_z) is a common smooth
total first derivative W, equal to that incident derivative plus one common
outgoing correction, with W(R)=-kappa_R Psi f_R for real smooth f_R.

The particular tangent Wp and f_R are the actual infinite c006 construction
reproduced in PROOF.md, with W=Wp-U0. Define its full K_R,L_R,P_R as in
CORE_PROOF (1), and

    d_R=(2/kappa_R)Im(K_R P_R+M conj(K_R)L_R),
    d_R=sum_{l>=1}d_{R,l} P_l',
    Delta_l=d_{b,l}-[y_l(b)/y_l(a)]d_{a,l},
    chi_l=a^(l+1)b^l/[(2l-1)!!(2l+1)!!].

The last definition of Delta is needed only for sufficiently large l, where
y_l(a) is nonzero. Rapid decrease means that l^N times the absolute value
is bounded for every nonnegative integer N. No unknown asymptotic or sign
pattern of the actual sequence is a hypothesis of the statements below.

Formal second-order solvability means there exist one smooth outgoing Z on
r>=a and real smooth radial accelerations g_a,g_b satisfying the twice
differentiated zero-trace equations for

    r_R=R+epsilon f_R+epsilon^2 g_R/2,
    U=U0+epsilon W+epsilon^2 Z/2.

It is a boundary jet condition, not a claim of a nonlinear equal-data path.

## Scoped conclusions

1. The entire real space of common homogeneous physical tangents is
   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every actual
   first total derivative for the prescribed linear incident interpolation is
   W_beta=(Wp-U0)+i beta h1 Psi. Define its shifted representative by
   Wp_beta:=W_beta+U0=Wp+i beta h1 Psi. The real boundary speeds are
   f_beta,R=f_R+beta y1(R)/kappa_R. This covers all azimuths and both poles.

2. The surviving line integrates into an exact global auxiliary family.
   For every real eta let c=-eta/(eta+i) and let R_n>0 be the unique root
   R_n-arctan R_n=n*pi-arctan eta, n=1,2. The two balls have identical
   physical scattered field c h1 Psi for the SAME incident U0. Their gap
   is >pi for every eta. At zero the derivatives agree with the homogeneous
   and quadratic formulas. This family does not change the incident to a
   plane wave.

3. For every beta, the full formal smooth second-order problem is solvable
   if and only if it is solvable at beta=0, and if and only if the ACTUAL
   sequence Delta_l/chi_l is rapidly decreasing. The equivalence covers
   the complete quadratic correction, central degree 1 and all paired
   side sectors, including polar regularity.

4. With Lambda_l=h_l'/h_l=alpha_l+i beta_l, beta_l=1/(R^2|h_l|^2),
   C_R=alpha_0 M-M alpha_2, and the COMPLETE incident residual G_R,

       (kappa_R/2)d_R
       =[K_R C_R(K_R#)-K_R# C_R(K_R)]/(2i)
        +Re[K_R beta_0(MK_R#)+M K_R# beta_2 K_R]+Im(K_R G_R).

   The diagonal of C_R cancels exactly; its strictly degree-lowering
   entries and the Gaunt rules are given in CORE_PROOF (20)-(21). Every
   term and both radii are retained. The normalized central equivalence
   is proved by exact elimination and fixed-radius factorial estimates.

5. Every smooth second-order realization, for EVERY real beta with no
   magnitude restriction, has normalized angular L2 inner acceleration
   >10^319. The bound uses the complete retained mode-200 certificate and
   exact projection invariance, not a uniform bound on beta-growing loads.
   Scaling to the original k divides physical radii and accelerations by k.
   There is no acceleration bound in the original obstacle class.

6. The auxiliary entire loads d_a=0,d_b=sum_{l>=8}chi_l P_l' have forced
   z_l=c_l h_l(a) tending to 1, while sum Im(c_l) zeta^l is entire and
   Q_l=-(2l+3)(2l+5)Delta_{l+2}/Delta_l tends to 0. Therefore entireness
   of that generating function is not sufficient for a smooth trace, and
   |Q_l|>=1 is not necessary for nonsmoothness. These are counterexamples
   to converses only, not claims about the actual quadratic load.

## Dependencies and evidence boundary

PROOF.md contains the complete retained M78 statement/proof (including the
controlling first-order and full-load source and certificates), the complete
new helper proof, the new source and complete 8253-row bound certificate,
fresh replay evidence, and the new lead derivation with the combined theorem
last. The all-p result combines 252 finite Acb blocks with an explicit
uniform bound for all p>=126 and all remaining angular indices. The finite
family alone is not its proof. Exact arithmetic tests of polynomial identities
are regression evidence beside the written all-degree proofs.

The submitted M78 request is pending in the current input. Its outcome is
not presumed. No native verifier was invoked in this pass; current user
instructions reserve complete fresh verification for the controller/root.
No verified original blueprint is produced.

## Exact first open arrow and original endpoint

The ACTUAL complete invariant central residual Delta_l/chi_l
-> either rapid decrease or a proved infinite-subsequence failure.

The full stored 2..700 scan cannot settle this. Its Q560<0 disproves an
even positive-sign cone. The odd finite window and fitted exponent15 are
not infinite asymptotics. No sign or lower bound on a single summand of the
commutator replaces control of the whole two-radius residual.

A failure of smooth second-order range here would exclude all C2 paths
through this base with this prescribed incident interpolation. It would
not prove unrestricted uniqueness A. A solvable jet would still need
nonlinear persistence and continuation to epsilon=1 to approach B. The
global auxiliary family keeps incident U0; it is not a fixed-plane pair.
The final section of blueprint.md reproduces the complete exact original
statement, with its original admissibility and quantifiers unchanged.
. Proof:
# Complete physical tangent-space and second-order range proof

problem_id=relay001/continuation_013_central_range; RH_MODE=RETHLAS_ONLY.
Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
Read the entire current STATEMENT.md together with this complete proof.
No native verifier was invoked and no pending M78 verdict is a premise.
Original alternatives A/B remain open. This is a scoped author candidate.

All used retained mathematical support is reproduced in full with normalized
line endings. Historical support-stage open-arrow descriptions are superseded
by the final current combined theorem and original-goal boundary. A reference
to an older run is not an acceptance claim. The new all-p inverse certificate
below contains a strict bound for EVERY one of its 8253 finite inverse rows;
the full Arb balls are also retained separately and hash-bound.



---

# Support A: complete retained normalized M78 statement

# Full second-order complex-dipole calculation: normalized scoped claim

problem_id=relay001/continuation_013_second_order.
RH_MODE=RETHLAS_ONLY. Author candidate; controller/root owns fresh independent
verification. Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
No original fixed-plane endpoint theorem is asserted.

## Hypotheses and exact normalization

In dimensionless coordinates k=1,d=e_z let a and b be the unique roots of
sin r-r cos r in (4493/1000,4494/1000) and (7725/1000,7726/1000). Let
Psi(theta)=theta_x+i theta_y, t=theta_z, s2=1-t^2,
U0=j1(r)Psi, kappa_R=j1'(R), and h_l=j_l+i y_l. P_l is the Legendre
polynomial with P_l(1)=1.

Fix exactly the infinite first-order coefficients constructed by the complete
retained c006 proof, reproduced in PROOF.md. More explicitly, set
tau_l=h_l(b)/h_l(a), delta_l=tau_l-conj(tau_l),
e_j=tau_j-conj(tau_{j-2}), d_j*=j(j-1)/(2(2j+1)),
R_j=(-i)^j[j_j(b)-conj(tau_j)j_j(a)]/2, and
q_j=(R_{j-2}-R_j)/e_j. Let S be the unique bounded sequence on j>=2 satisfying

    [1+d_j*delta_j/e_j+d_{j-2}*delta_{j-2}/e_j]S_j
      -d_{j-2}*delta_{j-2}S_{j-2}/e_j
      -(1+d_j*)delta_j S_{j+2}/e_j=q_j,

where terms with S0,S1 are absent. Let Y0=Y1=0, Yj=Sj-Sj+2, and

    (B0Y)_j=-j(j-1)Y_j+2(2j+1)sum_{l>j,same parity}Y_l,
    X_l=conj((B0Y)_l)-(2l+1)i^l j_l(a),
    V=sum X_l h_l(r)/h_l(a)P_l
               +Psi^2 sum_{l>=2}Y_l h_l(r)/h_l(a)P_l''.

Existence, uniqueness, supergeometric decay, the exact finite certificate
and the infinite inverse norm <2000 are explicit proved dependencies, all
included with source and fresh arithmetic replay. Define Wp=plane+V and

    K_R=sum_{l>=2}h_l(R)Y_l P_l''/h_l(a),
    L_R=sum_{l>=2}h_l'(R)Y_l P_l''/h_l(a),
    P_R=sum_{l>=0}[(2l+1)i^l j_l'(R)+X_l h_l'(R)/h_l(a)]P_l,
    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R.

The functions K_R,L_R,P_R are entire in t; f_R is real analytic and real.
All bars in complex t mean Schwarz reflection. On the real interval they
are ordinary conjugates. The functions P_R and polynomials P_l are distinct
symbols. The incident path is precisely
v_epsilon=(1-epsilon)U0+epsilon exp(i x_z), so W=Wp-U0.

Use r_R=R+epsilon f_R+epsilon^2 g_R/2+o(epsilon^2) and
U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2). The unknown g_R are real
smooth functions on S2; Z is a common outgoing Helmholtz solution smooth on
r>=a. This is a second-order boundary-jet problem, with no assumption or
conclusion that a nonlinear equal-data path exists.

## Complete claimed conclusions

1. The entire second-order boundary equation is

       Z=F_R-kappa_R Psi gamma_R, gamma_R=g_R-2f_R-2f_R^2/R,
       F_R=(2/kappa_R)[conj(Psi)conj(K_R)P_R
                  +Psi(K_R P_R+s2 conj(K_R)L_R)+Psi^3 K_R L_R].

   It is sufficient to retain Z=conj(Psi)A_R+Psi B_R+Psi^3 C_R. Smooth real
   gamma exists exactly when

       Im B_R=d_R=(2/kappa_R)Im(K_R P_R+s2 conj(K_R)L_R),
       A_R-s2 conj(C_R)=D_R=(2/kappa_R)conj(K_R)[P_R-s2 conj(L_R)].

   The explicit real reconstruction is given in CORE_PROOF.md (4), without
   dividing by Psi at the poles. For the additive incident path the shift
   lacks -2f_R; thus the two paths have accelerations differing by 2f_R.

2. For I_R=int s2(K_R P_R+s2 conj(K_R)L_R)dt, exact annular flux conservation
   gives a^2 Im I_a=b^2 Im I_b. This is the entire l=1,m=1 compatibility.
   It fixes Re c1=-3Phi/(4pi), where Phi=2pi R^2 Im I_R, for the outgoing
   central coefficient c1 h1(r)Psi. Im c1 is free. No vanishing flux premise
   or finite-mode cancellation is used.

3. For arbitrary entire side data D_a,D_b the coupled side equations have
   a common outgoing solution with entire coefficient functions A_R,C_R.
   The exact angular matrix comes from
   s2 P_l'''=-(l-1)(l-2)P_l'+4 sum_{j<l,same parity}(2j+1)P_j'.
   Its tail-coordinate tridiagonal operator is the one above with
   d_j* replaced by (j-1)(j-2)/(4(2j+1)), j>=3. A NEW certified pair of
   64-dimensional blocks and the complete analytic tail prove its inverse
   norm is <2000. Every side mode and both polar divisibility conditions
   are satisfied. This does not reuse the first-order finite inverse as
   the inverse of a different operator.

4. Put

       d_{R,l}=(2l+1)/(2l(l+1)) int s2 d_R P_l' dt,
       T_l=y_l(a)j_l(b)-y_l(b)j_l(a), l>=2,
       c_l=[d_{a,l}j_l(b)-d_{b,l}j_l(a)]/T_l
             +i[y_l(a)d_{b,l}-y_l(b)d_{a,l}]/T_l,
       z_l=c_l h_l(a).

   All T_l are nonzero. The only annular resonant degree is l=1, proved by
   exact low-degree interval checks and a radial energy inequality for all
   l>=8. Full smooth second-order solvability for the fixed tangent is
   equivalent to sup_{l>=2} l^M |z_l|<infinity for EVERY integer M>=0.
   Neither this condition nor its negation is claimed for the actual load.

5. For the ACTUAL INFINITE load, |z_200|>10^320 and |c_200|>10^18. Every
   second-order solution consequently has
   ||g_a||_{L2(S2,domega/(4pi))}>10^319. These are proved by a 4096-bit Acb
   finite calculation combined with the explicit residual estimate for the
   whole infinite first-order inverse, weighted coefficient-tail bounds,
   errors for BOTH quadratic products and the physical incident residual,
   and the exact two-radius projection. All source, interval outputs and
   actual fresh replay stdout/stderr are retained. A single enormous finite
   coefficient is NOT a nonexistence proof.

6. For general auxiliary central data the preceding smooth range is proper
   and not closed among entire flux-compatible loads. The explicit entire
   pair d_a=0, d_b=sum_{l>=8}j_l(b)P_l', with side data zero, satisfies the
   low compatibility but forces Im c_l->1 and hence a nonsmooth trace.
   Every finite polynomial truncation of the same pair is smoothly
   realizable. Arbitrarily large finite central coefficients are likewise
   realizable for suitable polynomial data. These examples do not assert
   that such data equal the actual quadratic product.

## Dependency and endpoint boundary

PROOF.md contains the complete retained analytic first-order construction,
topology and resonance support, relevant exact executable source and
certificate data, then the complete new proof in CORE_PROOF.md. The old
radial V1 is superseded by staged V2 for comparison, not used as a premise.
No c011 collar, visible-contact M61, M77 torus realization, pending native
verifier or root hemisphere result is a premise.

The first open arrow is to determine rapid decrease or a proved infinite
subsequence violating it for this actual central sequence. Nonlinear
persistence and continuation to epsilon=1 remain later necessary work.
Under y=k Q^T x with Qe_z=d, physical radii/velocities/accelerations divide
by k, and far fields transform by F(hat_x)=F0(Q^T hat_x)/k. The fixed plane
has coefficient one only at epsilon=1. Neither unrestricted uniqueness nor
an exact distinct equal-data plane-wave pair is established.



---

# Support B: complete retained M78 proof, source and computation

# Complete second-order author proof and support

problem_id=relay001/continuation_013_second_order; RH_MODE=RETHLAS_ONLY.
Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
Controller/root owns fresh verification. No native verifier was run here.
Read the ENTIRE STATEMENT.md with this entire support and proof.
The final combined scoped theorem is at the end; original A/B remains open.
Retained support is reproduced verbatim with normalized line endings;
support-stage open-arrow descriptions are superseded by the final new scope.


---

# Support A: complete retained first-order construction

# A genuinely complex spherical base admits the full plane-wave first-order direction

Complete author candidate, including a finite Arb certificate and an analytic
infinite-tail proof. No native verifier was called by this author.
This is a statement about first derivatives, not an exact nonlinear equal-data
family and not a counterexample to single-plane inverse-obstacle uniqueness.

## 1. Exact statement

First set k=1 and d=e_z. Let a and b be the unique roots of
sin r−r cos r in, respectively,

    4493/1000 < a < 4494/1000,
    7725/1000 < b < 7726/1000.                 (1.1)

The root isolation and uniqueness are included in the certificate below.
They are positive simple zeros of j_1. Write

    Ψ(θ)=θ_x+iθ_y,  U_0(x)=j_1(r)Ψ(θ).

This is the entire Herglotz incident field with density
(ω_x+iω_y)/(4πi) on S². Its scattered field for either ball B_a or B_b
is exactly zero, since U_0 vanishes on both complete spheres.
Set κ_R=j_1'(R), R=a,b; these are nonzero real numbers.

**Theorem C.** There exist real analytic, real-valued normal velocities
f_a,f_b on S² such that, for the actual obstacles

    D_ε={rθ:0≤r<a+εf_a(θ)},
    H_ε={rθ:0≤r<b+εf_b(θ)}

and the common incident field

    v_ε=(1−ε)U_0+ε exp(ix_z),                 (1.2)

the two physical scattered far fields have equal derivatives at ε=0.
In particular their difference is o(ε) in the usual smooth far-field
topology. For sufficiently small real ε the obstacles are smooth,
bounded, strictly nested and have connected exteriors.

The velocities are valid at both polar zeros of Ψ, with no division
singularity; in fact f_a=f_b=0 at those poles. All angular degrees in the
incident plane and outgoing correction are included.

For any prescribed k>0 and d∈S², rotation and x↦kx give the same theorem
with radii a/k,b/k and physical velocities f_a/k,f_b/k. The coefficient
of the plane at the target endpoint ε=1 is one. **No continuation to
ε=1, and no exact far-field equality for ε≠0, is proved.**

## 2. The exact first-order physical boundary problem

For real normal speed f_R, the Eulerian derivative of the physical total
field obeys the complete Dirichlet equation

    W(Rθ)=−κ_R f_R(θ)Ψ(θ).                   (2.1)

For the incident path (1.2) it must have the form

    W=exp(ix_z)+V−U_0,

where V is outgoing and homogeneous Helmholtz outside B_a. If a common
V satisfies (2.1) on both spheres, uniqueness of the exterior Dirichlet
problem identifies V with both physical scattered-field derivatives.
Their full far-field derivatives therefore agree.

This characterization is the sound-soft domain derivative: differentiating
U_ε((R+εf_R)θ)=0 gives (2.1). The physical differentiability and outgoing
property follow from the fixed-domain variational proof of Kirsch,
Theorem 2.1, with the linear incident perturbation added. Smooth
Herglotz incident data are obtained by integration of the same formula.
The paper treats real C² deformations in dimension three; the analytic
velocities constructed here satisfy that requirement.
[Primary full text, pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Since U_0=0 on both spheres, we first construct

    W_p=exp(ix_z)+V

with the boundary values in (2.1). Then W=W_p−U_0 has exactly those same
boundary values and the correct incident derivative for (1.2).

## 3. A complete smooth azimuthal ansatz

Put t=θ_z=cos θ and let φ be azimuth away from the poles. Define

    Q_l(t)=(1−t²)P_l''(t), l≥2.

Then Q_l(t)e^(2iφ) is the smooth spherical harmonic of degree l and
azimuthal order two, in an unnormalized convention. We seek

    V(r,θ)=Σ_(l≥0) X_l [h_l(r)/h_l(a)] P_l(t)
           +e^(2iφ) Σ_(l≥2) Y_l [h_l(r)/h_l(a)] Q_l(t),       (3.1)

where h_l=j_l+i y_l is outgoing. Convergence with every derivative will
be proved, not assumed. No other azimuthal sectors are required.

For a function W_p=W_0(t)+e^(2iφ)W_2(t), the identity

    W_0(t)=conjugate(W_2(t))                 (3.2)

at a sphere is sufficient for the real-phase boundary condition. We
will also establish the required polar vanishing, rather than infer
smoothness from (3.2) alone.

Let B be the infinite triangular coefficient matrix in the identity

    Q_l=−l(l−1)P_l
          +2Σ_(0≤j<l, j≡l mod 2)(2j+1)P_j.                (3.3)

Thus

    (BY)_j=−j(j−1)Y_j
              +2(2j+1)Σ_(l>j, l≡j mod 2)Y_l,             (3.4)

with Y_0=Y_1=0. Identity (3.3) follows from the Legendre differential
equation and the telescoping derivative identity
P_l'=Σ_(j<l, l−j odd)(2j+1)P_j. The latter follows by telescoping
P'_(j+1)−P'_(j−1)=(2j+1)P_j; inserting
tP_j=((j+1)P_(j+1)+jP_(j−1))/(2j+1) proves (3.3), including its
top coefficient. Hence this angular multiplication identity is valid
at all degrees, not merely at the tested truncations.

Use

    p_l(R)=(2l+1)i^l j_l(R),
    d_l(R)=conjugate(p_l(R))=(2l+1)(−i)^l j_l(R),
    τ_l=h_l(b)/h_l(a).

The incident plane has coefficients p_l(R). At r=a, (3.2) is achieved
exactly by

    X_l=conjugate((BY)_l)−p_l(a).            (3.5)

The same condition at r=b is then equivalent to the infinite system

    [B diag(τ)−diag(conjugate(τ)) B]Y
          =d(b)−diag(conjugate(τ))d(a).     (3.6)

These are complex equations for Y; the real shape velocities will be
recovered from the resulting full boundary traces.

## 4. Exact reduction to a tridiagonal infinite operator

Set

    δ_j=τ_j−conjugate(τ_j),
    d_j^*=j(j−1)/(2(2j+1)),
    R_j=[d_j(b)−conjugate(τ_j)d_j(a)]/[2(2j+1)].

The symbol d_j^* is a real scalar and is distinct from the incident
coefficient d_j(R).

Introduce tail sums and their inverse relation

    S_j=Σ_(l≥j, l≡j mod 2)Y_l,  j≥2,
    Y_j=S_j−S_(j+2).                         (4.1)

For j≥2 put

    e_j=τ_j−conjugate(τ_(j−2)),
    q_j=(R_(j−2)−R_j)/e_j.                  (4.2)

Every e_j is nonzero, by the finite certificate for j≤129 and the
analytic estimate below for j≥128.

Define H on the sequences indexed by j≥2, with two parity blocks, by

    (HS)_j =
      [1+d_j^*δ_j/e_j+d_(j−2)^*δ_(j−2)/e_j]S_j
      −[d_(j−2)^*δ_(j−2)/e_j]S_(j−2)
      −[(1+d_j^*)δ_j/e_j]S_(j+2).           (4.3)

The term with S_0 or S_1 is absent because d_0^*=d_1^*=0. We solve

    HS=q.                                   (4.4)

Here is an algebraic verification of the reduction. Divide row j of
(3.6) by 2(2j+1), and denote its residual by

    L_j=Σ_(l>j, l≡j mod 2)(τ_l−conjugate(τ_j))Y_l
             −d_j^*δ_jY_j−R_j.

Substituting (4.1) directly gives

    L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j).   (4.5)

Thus (4.4), together with L_j→0, implies every row of (3.6), including
rows zero and one. The decay proving this limit is supplied below.
No low-degree boundary equations are discarded.

## 5. Uniform all-order Hankel estimates

For real z>0 let D_l=(2l−1)!! and E_l=(2l+1)!!. We use

    D_l z^(−l−1) ≤ |h_l(z)|
          ≤ D_l z^(−l−1) exp(z²/(l+1)).     (5.1)

For completeness, the exact positive-coefficient identity is

    |h_l(z)|²=Σ_(m=0)^l
      [(2m)!(l+m)!/(2^(2m)(m!)²(l−m)!)] z^(−2m−2).         (5.2)

It is the elementary spherical-function identity in NIST DLMF
10.49.17–18. The m=l summand is D_l²z^(−2l−2).
After dividing by that leading summand and writing p=l−m, successive
positive terms have ratio

    2(l−p+1)z² /
      [p(2l−2p+1)(2l−p+1)] ≤ 2z²/[p(l+1)].

Their sum lies between 1 and exp(2z²/(l+1)), proving (5.1).
[Exact primary identity](https://dlmf.nist.gov/10.49.E18).

We also use

    |j_l(z)|≤z^l/E_l  for real z>0.          (5.3)

Indeed the integral

    j_l(z)=z^l/(2^(l+1)l!) ∫_(-1)^1 exp(izs)(1−s²)^l ds

is obtained by expanding the exponential and evaluating the elementary
beta integrals. The absolute value of the exponential is one, and the
integral of the weight gives (5.3). This argument also establishes that
the bound holds at every order.

Put q=a/b, so 0<q<3/5, and

    H_l^*=8^(2l+1)/(D_l E_l).                (5.4)

This H_l^* is a scalar bound, not the operator H. Since 4<a<5 and
7<b<8, (5.1) gives, for j≥128,

    |τ_j|/|τ_(j−2)|
      ≤q² exp(64/(j+1)+25/(j−1)) <3/4.

The last inequality follows at j=128 and improves thereafter; the
certificate verifies its strict numerical constant with Arb. Also
exp(−25/127)>4/5. It follows that

    |e_j|≥|τ_(j−2)|−|τ_j| > q^(j−1)/5.      (5.5)

For l≥126, using h=j+iy and real j,y,

    |δ_l|=2|Im(h_l(b)/h_l(a))|
      ≤2[ |j_l(b)|/|h_l(a)|
                + |j_l(a)||h_l(b)|/|h_l(a)|² ]
      ≤2q^(l+1)H_l^* [1+q^(2l+1)exp(64/(l+1))]
      ≤8q^(l+1)H_l^*.                       (5.6)

The last constant is deliberately loose; exp(64/127)<2.
Combining (5.5)–(5.6), for j≥128,

    |δ_j/e_j| <15H_j^*,
    |δ_(j−2)/e_j| <40H_(j−2)^*.             (5.7)

Since 0≤d_j^*≤j/4, the sum of the absolute values in row j of H−I
is at most

    15(1+j/2)H_j^*+20(j−2)H_(j−2)^*
      ≤30j H_(j−2)^*.                       (5.8)

Finally

    H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)].       (5.9)

Thus jH_(j−2)^* decreases for j≥130. These are bounds for the entire
infinite tail, with no truncated-spectrum inference.

## 6. Finite certified blocks and the infinite inverse

Let F consist of the even indices 2,4,...,128 and odd indices
3,5,...,129. Let H_F be the two corresponding 64 by 64 principal
blocks of (4.3). Define H_0 to act as H_F on F and as the identity
on all remaining indices.

The accompanying program certify_complex_dipole.py uses 768-bit
Arb/Acb ball arithmetic. It does the following finite checks:

1. It brackets the unique a,b in (1.1), proving opposite endpoint signs
   and a fixed nonzero derivative sign for sin r−r cos r. It refines
   each bracket by 320 exact rational bisections. The resulting root
   intervals have width below 10^−99.
2. On those entire intervals it computes h_l by its exact two-term
   initial formulas and the three-term recurrence. It verifies e_j≠0
   for j=2,...,129.
3. It constructs both matrices H_F and obtains verified ball enclosures
   for their inverses. Every row sum of absolute inverse entries is
   strictly below 1000. Thus ||H_0^−1||_(∞→∞)<1000.
4. It verifies the elementary exponential constants used above and the
   exact rational inequality

       30·130·H_128^* < 10^−200.             (6.1)

The actual run completed with status PASS. Its root intervals, all
128 inverse row-sum enclosures and the stated bounds are saved in
complex_dipole_certificate.json. This certified finite computation,
together with Sections 5–7, is a premise of this computer-assisted
proof. The exploratory NumPy calculations are not premises.

By (5.8), all tail rows j≥130 of H−H_0 have row sum at most the
left side of (6.1). The only additional entries are the omitted
finite-to-tail upper entries in rows 128 and 129. By (5.7) their
magnitudes are at most 15(1+j/4)H_j^*, also below (6.1).
Therefore

    ||H−H_0||_(∞→∞)<10^−200,
    ||H_0^−1(H−H_0)||<10^−197<1/2.          (6.2)

The ordinary convergent Neumann series on ℓ∞ proves that the full
infinite H is invertible, with ||H^−1||<2000.
The certificate proves a finite inverse; (6.2) is the explicit bridge
from it to the infinite problem.

## 7. The solution and all angular derivatives converge

The forcing q in (4.2) is bounded and decreases faster than every
geometric sequence. To see this, cancel the factor 2j+1 to write

    R_j=(−i)^j[j_j(b)−conjugate(τ_j)j_j(a)]/2.

Bounds (5.1), (5.3), q=a/b>1/2 and (5.5) show for large j, with an
absolute constant C independent of j,

    |q_j| ≤ C 16^j/(2j−3)!!.                (7.1)

The finitely many remaining q_j are finite because e_j≠0.
The ratio of successive factorial factors proves the stated
supergeometric decrease.

Let S=H^−1q∈ℓ∞. From each tail row of HS=q,

    |S_j|≤|q_j|+30jH_(j−2)^* ||S||∞.        (7.2)

Both terms on the right decrease faster than every geometric sequence.
Thus S, and consequently Y_j=S_j−S_(j+2), have that same property.
Their parity sums telescope absolutely to S_j. Formula (3.4) also
defines supergeometrically decreasing BY, because multiplying by a
polynomial in j and summing a rapidly decreasing tail preserve this
property. The incident coefficients p_l(a) have the same decay by
(5.3); hence X from (3.5) does too.

The Legendre polynomials and each fixed derivative grow at most
geometrically with l on every compact subset of the complex t-plane,
as follows directly from their finite coefficient formula. Thus

    K_a(t)=Σ_(l≥2)Y_l P_l''(t),
    K_b(t)=Σ_(l≥2)τ_lY_l P_l''(t)            (7.3)

are entire functions of t. Here |τ_l| is at most geometrically
decreasing for large l by (5.1), so the second series has the same
property.

For r in any compact subset of [a,∞), the ratios h_l(r)/h_l(a) and
each fixed radial derivative are bounded by a geometric factor
times a fixed power of l. Formula (5.1) gives the ratio bound;
the derivative identity h_l'=h_(l−1)−(l+1)h_l/r and induction give
the derivatives. Hence (3.1) converges with all spatial derivatives
up to r=a and solves Helmholtz term by term.

It is outgoing: equivalently, take its smooth inner-sphere Dirichlet
data and the unique outgoing spherical Poisson solution. Its modal
coefficients are exactly X_l/h_l(a) and Y_l/h_l(a), which proves
equality with (3.1), outgoing radiation and a smooth full far field.
No attempt is made to pass an infinite sum through a nonuniform
large-radius asymptotic without this exterior uniqueness argument.

Finally each original residual L_j tends to zero by the established
decay, while (4.5) makes it constant along each parity. Thus L_j=0
for every j≥0, and all of (3.6) holds.

## 8. Real analytic velocities, including the poles

At the sphere R_i, put T_l=1 for i=a and T_l=τ_l for i=b. The
m=2 angular part is

    W_2(t)=(1−t²)K_i(t),  K_i=Σ T_lY_lP_l''.

The exact infinite system gives W_0=conjugate(W_2). Therefore the
whole trace, now written without singular azimuthal coordinates, is

    W_p(R_iθ)
      =(θ_x²+θ_y²)conjugate(K_i(θ_z))
            +(θ_x+iθ_y)² K_i(θ_z)
      =2Ψ(θ) Re(Ψ(θ)K_i(θ_z)).              (8.1)

Define on the entire sphere

    f_i(θ)=−2 Re(Ψ(θ)K_i(θ_z))/κ_i.          (8.2)

These functions are real-valued and real analytic. At either pole,
θ_x=θ_y=0, so f_i=0. Equation (8.1), not only a phase equation
away from the poles, proves exactly

    W_p(R_iθ)=−κ_iΨ(θ)f_i(θ)

at every boundary point, with every required smooth extension.
The m=0 trace vanishes to order at least two at the poles because it
contains θ_x²+θ_y². Thus no pole compatibility has been suppressed
by dividing by the vanishing base normal derivative.

## 9. Return to the physical shape derivative

The real analytic f_a,f_b define legitimate real radial shape paths
for sufficiently small |ε|. Their suprema are finite, so positivity
and the fixed gap b−a guarantee smooth strictly nested star-shaped
obstacles and connected exteriors.

For the interpolation (1.2), take

    W=exp(ix_z)+V−j_1(r)Ψ.

The last term vanishes on both base spheres. By (8.1)–(8.2), W
satisfies the complete shape boundary condition (2.1) for both.
Its incident part is exactly the derivative of (1.2), and V is a
single genuine outgoing Helmholtz field. The derivative
characterization in Section 2 and exterior uniqueness prove Theorem C.

For use in higher-order calculations, the exact normalization is:

    X_l=conjugate((BY)_l)−(2l+1)i^l j_l(a),
    V as in (3.1),
    W=exp(ix_z)+V−U_0,
    f_i as in (8.2).

For the additive path U_0+εexp(ix_z), the first derivative is instead
W_p. Its radial derivative differs by κ_iΨ from that of W at each
sphere. These two incidence paths must not be silently identified
in a second-order expansion.

## 10. What the construction does and does not establish

The complete complex phase Ψ enables a real smooth boundary response
that is absent at constant-phase real-angular bases. The radial
full-spectrum no-go result does not extend to all Herglotz bases.

This construction is an **exact first-order solvability result** for
the prescribed plane-minus-base incidence derivative. It includes a
certified infinite angular solution and the full polar boundary
conditions. It is stronger than feasibility of finitely many modes
or of phase constraints alone.

It does not construct any nonzero-ε pair with exactly equal full
far fields. At second and later orders the common field must satisfy
new constraints, and a differentiable or convergent nonlinear
continuation to the single-plane endpoint has not been proved.
The unrestricted original inverse-obstacle Goal remains unresolved.

## 11. Reproduction and source boundary

The finite certificate uses the already installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
with python-flint Arb/Acb. Run certify_complex_dipole.py and compare
its full JSON output artifact and recorded checksums. No NumPy
value, approximate root or floating residual is imported into the
certificate or analytic tail argument.

The positive Hankel-square identity was checked directly in NIST
DLMF 10.49.17–18. The recurrence and initial spherical functions
agree with DLMF 10.49 and 10.51. Kirsch's Theorem 2.1 and its
fixed-domain proof were read from the primary paper linked in
Section 2. Only these stated tools are borrowed; the infinite
coupled system, tail inverse and polar reconstruction are derived
above.

The exploratory program complex_dipole_probe.py and its original
floating output remain separate historical research evidence.
Their truncated residuals and stable coefficients are not an
existence proof. No package was installed and no native verification
or publication was performed by this author.


---

# Support B: complete retained first-order topology argument

# Smooth far-field topology from the physical shape derivative

Separate clarification appended before the first fresh submission.
The two frozen author manuscripts and their hashes remain unchanged.
This supplies the explicit topology bridge used by Theorem C's o(ε)
conclusion. It is not a repair following a native rejection.

Let Γ be either smooth base sphere and let its real C² deformation be
extended to an ambient C² vector field A that vanishes outside a fixed
ball. Choose a fixed sphere Σ enclosing that support and both all
sufficiently small perturbed obstacles. Choose the truncation sphere
in the fixed-domain variational proof still farther out, so a whole
collar of Σ is fixed by the deformation.

For the fixed base incident field, Kirsch's proof gives convergence
of the pulled-back total-field difference quotient in H¹ on the
fixed truncated exterior region. On the collar of Σ the pullback
is the identity, so the ordinary total-field quotient converges
in H¹ there to the Eulerian derivative. The extension is zero there,
so the material and Eulerian derivatives coincide there as well.
For the linear incident path v_ε=v_0+εw in this packet, linearity
adds the fixed-domain scattering response to w. The same
fixed-domain invertibility argument gives continuity of that response
under the shape perturbation. Thus the scattered-field remainder

    E_ε = (u_ε^s−u_0^s)/ε − V

converges to zero in H¹ on this fixed collar, where V is the
outgoing scattered-field derivative. These statements also follow
directly by letting the right-hand side of Kirsch's fixed-domain
variational equation vary linearly with the incident field. No
normal derivative of a moving-boundary remainder is inferred
from H¹ convergence on a moving boundary.

Trace continuity on the fixed smooth sphere gives

    φ_ε := E_ε|_Σ → 0 in H^(1/2)(Σ).

For every nonzero small ε, E_ε is a genuine outgoing Helmholtz
solution exterior to Σ. The outgoing exterior Dirichlet-to-Neumann
operator T_Σ at the fixed positive wavenumber is bounded

    T_Σ : H^(1/2)(Σ) → H^(−1/2)(Σ).

Consequently its Neumann trace is T_Σφ_ε and also tends to zero.
There is no interior-eigenvalue exception: this is the unique
outgoing exterior Dirichlet problem. On a sphere its boundedness
can alternatively be read from the exact Hankel multipliers.

In the normalization E(x)=e^(ik|x|)E∞(x/|x|)/|x|+O(|x|^−2),
the fixed-sphere Green formula reads

    E_ε∞(xhat) = (1/(4π)) ∫_Σ
       [φ_ε(y) ∂_(ν_y)e^(−ik xhat·y)
               − (T_Σφ_ε)(y)e^(−ik xhat·y)] dS_y.       (1)

The second term is interpreted by Sobolev duality. The first can
likewise be interpreted by duality or ordinary integration.
For every nonnegative integer m, all observation-direction
derivatives of the two kernels through order m are smooth in y,
with their relevant Sobolev norms bounded uniformly for
xhat∈S². Differentiating (1), using finitely many sphere charts,
and applying the dual norm bounds therefore gives

    ||E_ε∞||_(C^m(S²))
       ≤ C_(m,Σ,k) (||φ_ε||_(H^(1/2))
                         +||T_Σφ_ε||_(H^(−1/2)))
       ≤ C'_(m,Σ,k)||φ_ε||_(H^(1/2)) → 0.              (2)

Thus the physical far-field difference quotient converges to
V∞ in every C^m norm. The constants may depend on m; uniformity
over all m at once is neither asserted nor needed for the usual
C∞ topology.

Apply this argument separately to the two real shape paths in
Theorem C. Their outgoing derivatives are the same field V.
Their base scattered fields are both zero. Subtracting the two
relations (2) proves

    ||u_(D_ε)∞ − u_(H_ε)∞||_(C^m(S²)) = o(|ε|)
        for every fixed m≥0.

This is exactly the stated smooth-topology first-order equality.
It gives no equality at nonzero ε and no nonlinear continuation.

The primary proof used here is Kirsch (1993), Theorem 2.1,
printed pp. 83–87: fixed-domain H¹ convergence appears at the
end of p. 86 and start of p. 87, with the material/Eulerian
identification and far-field representation at pp. 85–87.
[Direct primary PDF](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
The C^m estimate (2) is the explicit deduction from that proof
and the smooth fixed-sphere far-field kernel, rather than a
verbatim claim about the topology in Kirsch's theorem statement.


---

# Support C: complete fresh bounded resonance derivation

# Exact second-order dipole resonance compatibility

Supporting author proof. RH_MODE=RETHLAS_ONLY. Requested inherited model:
gpt-6-astra / ultra; effective backend UNVERIFIED. No verifier requested.
New namespace: `relay001/continuation_013_second_order`.

## 1. Statement, exact input, and dependency boundary

Work first in the dimensionless coordinates k=1, d=e_z used in the complete
staged c006 construction. Let a and b be its first two positive zeros of
j_1, isolated in (4.493,4.494) and (7.725,7.726). Put

    t=θ_z,  σ²=1-t²,  Ψ=θ_x+iθ_y,  κ_R=j_1'(R), R=a,b.

All appearances of σ² below mean the polynomial 1-t²; no square-root
coordinate is used at a pole. The unperturbed incident and total field is
U_0=j_1(r)Ψ, with zero scattered field for either ball. The actual incident
path is

    v_ε=(1-ε)U_0+ε p,  p(x)=exp(ix_z).

Take the exact infinite first-order solution in the complete staged
`COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`, with the finite certificate and
the written infinite-tail proof. The functions X_l,Y_l are its actual
infinite coefficients, not a truncation. Write

    W_p=p+V,        W=W_p-U_0,
    W_p(Rθ)=σ² conjugate(K_R(t))+Ψ²K_R(t),
    ∂r W_p(Rθ)=P_R(t)+Ψ²L_R(t),
    f_R=-(ΨK_R+conjugate(Ψ)conjugate(K_R))/κ_R.           (1.1)

The first-order proof establishes convergence with all derivatives at both
spheres and that K_R,L_R,P_R are entire functions of t. In particular all
integrals, products, projections and boundary differentiations below are
well-defined for the complete fields. The derivative P_R includes the
plane-wave residual G_R in the staged higher-order note; it is not replaced
by a scattered-field DtN term alone.

Use the path convention

    r_R(ε,θ)=R+ε f_R(θ)+(ε²/2)g_R(θ)+o(ε²),
    U_ε=U_0+ε W+(ε²/2)Z+o(ε²),                         (1.2)

where f_R,g_R are real. For a twice differentiable physical equal-data path,
Z must be one common outgoing Helmholtz field, because the incident path
has second derivative zero. The second-order boundary equation below is a
necessary Taylor identity for such a path. Its stated projection solutions
are exact solutions of the corresponding projected boundary problem; they
do not assert that the full twice differentiable path exists.

The conclusions proved here are:

1. The full second-order load for (1.2) reduces, by a real acceleration
   change, to the quadratic additive load, with all factors of two fixed.
2. Its l=1,m=1 two-radius obstruction is identically zero by an exact
   annular flux identity for the complete first-order field.
3. A common outgoing dipole and real analytic accelerations can match the
   entire l=1 projection of the full quadratic load on both spheres.
4. The complete three-azimuthal-sector polar divisibility condition is
   given explicitly. Matching the low projection alone does not satisfy it.
5. The fixed low outgoing coefficient has a convergent expression in the
   first-order scattering coefficients and their far field.

The complete staged first-order statement, all eleven proof sections, code,
certificate data, topology addendum, source audits, RADIAL V2, and higher-order
note were read. The old note's sentence about a historical flux argument is
not a premise: the flux proof and its normalization appear below. No earlier
namespace, certificate, source byte or manifest was modified or executed.

## 2. Actual interpolation boundary equation

### Statement

For convention (1.2), at each R=a,b the complete second-order boundary condition is

    Z(Rθ)+2f_R∂rW(Rθ)+f_R² j_1''(R)Ψ+κ_R g_RΨ=0.       (2.1)

Define the real adjusted acceleration

    γ_R=g_R-2f_R-2f_R²/R.                               (2.2)

Then (2.1) is exactly equivalent to

    Z(Rθ)=-2f_R∂rW_p(Rθ)-κ_Rγ_RΨ.                     (2.3)

### Proof

Expand the zero trace U_ε(r_R(ε,θ)θ) to order ε² at fixed θ. The base trace
is zero and its linear coefficient is W(Rθ)+κ_R f_RΨ=0. The coefficient
of ε² is

    (1/2)Z+f_R∂rW+(1/2)g_Rκ_RΨ
                 +(1/2)f_R²j_1''(R)Ψ.

Multiplying by two proves (2.1). The radial ODE

    j_1''+(2/r)j_1'+(1-2/r²)j_1=0

gives j_1''(R)=-2κ_R/R at a zero. Also ∂rW=∂rW_p-κ_RΨ. Substituting both
identities in (2.1) gives (2.2)–(2.3). No derivative of a moving normal is
missing: (1.2) is a radial graph at fixed θ and has been differentiated as
that graph. A velocity-flow convention can encode a different acceleration;
it must first be converted to (1.2).

Every f_R is real analytic and real. Thus the transformation between real
g_R and real γ_R is bijective on smooth or real analytic functions. In
particular the interpolation subtraction of U_0 is not dropped: its entire
second-order effect is the explicit -2f_R in (2.2). For the additive incident
path U_0+εp, the corresponding adjusted acceleration is g_R-2f_R²/R.
Second-order solvability of the two paths is consequently equivalent by
g_interpolation=g_additive+2f_R, within this order alone.

## 3. Full quadratic decomposition

Suppress R temporarily and define the complete forcing F=-2f∂rW_p. Direct
multiplication of (1.1) gives

    F=(2/κ){conjugate(Ψ)conjugate(K)P
          +Ψ[KP+σ²conjugate(K)L]+Ψ³KL}.                 (3.1)

Thus the only forced azimuthal orders are -1,1,3. Formula (3.1) is an identity
in the Cartesian angular coordinates θ_x,θ_y,t, so all factors and poles
are included. The two terms in the central bracket are both required.

For later use put

    I_R=∫_{-1}^1 σ²[K_RP_R+σ²conjugate(K_R)L_R]dt,
    J_R=∫_{-1}^1 σ² conjugate(K_R)P_R dt,
    H_R=3I_R/(2κ_R),       D_R=3J_R/(2κ_R).              (3.2)

No asymptotic of Y_l or an individual term replaces these exact integrals.

## 4. Projection normalization and resonant radial values

The functions Ψ and conjugate(Ψ) are orthogonal l=1 harmonics with

    ∫S²|Ψ|²dω=2π∫_{-1}^1(1-t²)dt=8π/3.              (4.1)

For a smooth A(t), the l=1,m=1 coefficient of ΨA(t), in the Ψ convention,
is (3/4)∫σ²A(t)dt. The analogous formula holds for conjugate(Ψ)A(t).
Distinct azimuths are orthogonal by integration in φ. Consequently H_R
and D_R in (3.2) are exactly the m=1 and m=-1 dipole coefficients of F_R.
Its m=0 dipole coefficient is zero. Also

    projection_l=1[σ² conjugate(Ψ)]=(4/5)conjugate(Ψ),   (4.2)

since ∫(1-t²)²dt=16/15 and (3/4)(16/15)=4/5.

The spherical Wronskian is

    j_1 y_1'-j_1' y_1=1/r².

At either root this implies

    h_1(R)=i y_1(R),
    κ_R y_1(R)=-1/R².                                  (4.3)

These identities also show κ_R and y_1(R) are nonzero. They can be verified
without imported special-function conventions from
j_1(r)=sin(r)/r²-cos(r)/r and y_1(r)=-cos(r)/r²-sin(r)/r.

## 5. The complete central resonance cancels

### Necessary and sufficient central condition

Let the l=1,m=1 coefficient of Z be c h_1(r), with c independent of R;
this is exactly the outgoing radial solution in that harmonic. The m=1
dipole coefficient of γ_RΨ is real: only the real azimuth-zero part of
γ_R contributes, with the real weight σ². Hence (2.3) gives

    Im[c h_1(R)]=Im H_R=3 Im I_R/(2κ_R).                (5.1)

Using (4.3), its left side is y_1(R) Re c. A common c can satisfy both
equations if and only if

    a² Im I_a=b² Im I_b.                               (5.2)

Once (5.2) holds the real parts can be matched by independent real
azimuth-zero acceleration moments on the two spheres. Thus this is the
complete central dipole compatibility condition, not only a necessary
condition obtained by discarding one real equation.

### Exact all-mode proof of (5.2)

For any smooth complex solution Q of (Δ+1)Q=0,

    div Im(conjugate(Q)∇Q)=0.

Apply the divergence theorem to Q=W_p on the fixed annulus a<r<b.
It has no sources in this annulus, and its smoothness up to both spheres
was established by the full first-order construction. With normals radial
outward on the outer sphere and radial inward on the inner sphere,

    Φ:=b²∫S² Im(conjugate(W_p(bθ))∂rW_p(bθ))dω
       =a²∫S² Im(conjugate(W_p(aθ))∂rW_p(aθ))dω.       (5.3)

At a sphere the azimuth-zero part of the product inside this integral is

    σ²K_RP_R+σ⁴conjugate(K_R)L_R.

The other two azimuths integrate to zero, exactly. Therefore

    Φ=2πR² Im I_R,   R=a,b,                            (5.4)

which proves (5.2) for the complete infinite field. This includes P_R's
plane residual and both terms in I_R; no truncation or separate term sign
appears. If either term were removed, (5.4) would in general no longer
be the conserved current of W_p.

The same flux is obtained from W=W_p-U_0. On either sphere W=W_p and
∂rW=∂rW_p-κ_RΨ. By the first-order boundary condition W_p=-κ_R f_RΨ,
conjugate(W_p)κ_RΨ=-κ_R²f_R|Ψ|² is real pointwise. Thus the subtraction
does not alter the flux at either sphere. This supplies an independent
check that the actual interpolation has been used correctly.

### General Green-identity interpretation

One can see the same cancellation before choosing angular coordinates.
Pair a candidate second-order Helmholtz equation with conjugate(U_0) on
the annulus. Since U_0 has zero trace on both boundaries, its compatibility
contains the difference of R²κ_R∫Z conjugate(Ψ)dω. Insert (2.1).
The terms involving real g_R and f_R²j_1''(R) give real multiples of
|Ψ|² and disappear from its imaginary part. The remaining term is the
difference of -2R²κ_R Im∫ f_R conjugate(Ψ)∂rW. Because
conjugate(W)=-κ_R f_R conjugate(Ψ) on both boundaries, this is exactly
twice the conserved W-flux difference. This proves the cancellation
directly from the entire quadratic load, including its acceleration terms.

## 6. Exact solution of the whole dipole projection

Set M=Φ/(2π)=a²Im I_a=b²Im I_b, a real number, and choose

    c=-(3/2)M,       Z_low(r,θ)=c h_1(r)Ψ.              (6.1)

This is a genuine common outgoing Helmholtz field, smooth on r≥a.
For each R define real a_R and complex b_R by

    a_R=Re H_R/κ_R,
    b_R=5 conjugate(D_R)/(4κ_R),
    γ_R^low=a_R+Ψ² b_R+conjugate(Ψ)²conjugate(b_R),
    g_R^low=γ_R^low+2f_R+2f_R²/R.                      (6.2)

These are globally real analytic real-valued accelerations. They involve
no division by Ψ. Their l=1 contribution after multiplication by Ψ is,
by (4.2),

    projection_l=1[γ_R^lowΨ]
        =a_RΨ+(4/5)conjugate(b_R)conjugate(Ψ).         (6.3)

The m=1 coefficient of F_R-κ_Rγ_R^lowΨ is

    H_R-κ_Ra_R=i Im H_R=i y_1(R)c,

by (4.3)–(5.4). The m=-1 coefficient is
D_R-(4κ_R/5)conjugate(b_R)=0. The m=0 coefficient vanishes on both
sides. These are precisely the dipole coefficients of Z_low. Thus

    projection_l=1[Z_low+2f_R∂rW_p+κ_Rγ_R^lowΨ]=0     (6.4)

on both spheres, for the entire actual load.

This is an exact projected solution, not a finite approximation to a full
solution. Its acceleration also creates higher angular components, including
l=3. The residual in those components is not claimed to vanish, and
Z_low by itself need not satisfy the full polar matching below. No conclusion
about all low annular resonances outside l=1 is asserted here.

## 7. Necessary and sufficient polar-safe three-sector equation

Consider a smooth candidate Z restricted to the three forced azimuths, with

    Z(Rθ)=conjugate(Ψ)A_R(t)+ΨB_R(t)+Ψ³C_R(t),          (7.1)

where A_R,B_R,C_R are smooth functions of t on [-1,1] (entire functions
suffice). This is the natural smooth angular form of modes -1,1,3. Put

    E_- = A_R-(2/κ_R)conjugate(K_R)P_R,
    E_0 = B_R-(2/κ_R)(K_RP_R+σ²conjugate(K_R)L_R),
    E_+ = C_R-(2/κ_R)K_RL_R.                            (7.2)

There exists a smooth real γ_R satisfying the complete boundary equation
(2.3) if and only if, for all t∈[-1,1],

    E_0(t) is real,
    E_-(t)=(1-t²)conjugate(E_+(t)).                    (7.3)

Under these conditions one can take

    γ_R=-κ_R^-1[E_0+conjugate(Ψ)²conjugate(E_+)+Ψ²E_+]. (7.4)

### Proof

On the punctured sphere the residual divided by Ψ is

    [Z-F_R]/Ψ=e^(-2iφ)E_-+E_0+(1-t²)e^(2iφ)E_+.

It is real for every φ precisely when its zero Fourier coefficient is
real and its coefficients at ±2 are conjugates. Those are exactly (7.3).
They turn this expression into the globally smooth Cartesian polynomial
combination on the right side of (7.4), multiplied by -κ_R. This proves
sufficiency at the poles as well as elsewhere. Conversely any smooth real
γ_R satisfying (2.3) gives those Fourier identities on -1<t<1. Continuity
extends them to both endpoints, proving necessity. The resulting acceleration
g_R=γ_R+2f_R+2f_R²/R is smooth and real by Section 2.

Equivalently, the coupled side-sector equation is

    A_R-(1-t²)conjugate(C_R)
       =(2/κ_R)conjugate(K_R)[P_R-(1-t²)conjugate(L_R)]. (7.5)

In particular A_R(±1)=(2/κ_R)conjugate(K_R(±1))P_R(±1).
These endpoint identities are stronger than merely observing that all
terms in (2.3) vanish at Ψ=0. A residual proportional to conjugate(Ψ)
can vanish at the pole while still failing to be Ψ times a smooth real
function. Conditions (7.3) explicitly exclude that mistake.

The low construction (6.1)–(6.2) establishes (6.4), not (7.3). Its real
accelerations are smooth at the poles, but this fact alone does not make
the full unprojected boundary residual smoothly divisible. No polar
condition has been discharged merely by projection.

## 8. Exact first-order far-field expression for the low coefficient

For the complete coefficients from the staged first-order construction put

    u_l=X_l/h_l(a),      v_l=Y_l/h_l(a),
    p_l=(2l+1)i^l.

The radial m=0 coefficient of W_p is p_l j_l(r)+u_l h_l(r); the m=2
coefficient is v_l h_l(r) in the angular basis Q_l(t)e^(2iφ), where
Q_l=(1-t²)P_l'' and l≥2. Their angular squared norms are

    N_l^0=4π/(2l+1),
    N_l^2=4π(l+2)!/[(2l+1)(l-2)!].                      (8.1)

Orthogonality of the usual associated Legendre functions gives these
normalizations; equivalently integrate their Rodrigues formulas by parts
twice. All sums below converge absolutely by the actual supergeometric
coefficient bounds and the factorial lower bound on |h_l(a)| in c006.

For arbitrary constants p,u and real radial j_l,y_l, the Wronskian gives

    r² Im{conjugate(pj_l+u h_l)(p j_l'+u h_l')}
          =|u|²+Re(conjugate(p)u).                      (8.2)

Indeed the j_l-square term is real, the h_l-square term has flux |u|²,
and the cross term is Im[conjugate(p)u·r²(j_l h_l'-j_l'h_l)]
=Im[i conjugate(p)u]=Re(conjugate(p)u). Consequently

    Φ=Σ_l≥0 N_l^0[|u_l|²+Re(conjugate(p_l)u_l)]
       +Σ_l≥2 N_l^2 |v_l|².                            (8.3)

This is an exact expression for the complete flux, not a finite-mode
certificate. It makes the low coefficient c=-3Φ/(4π) computable from
the full first-order outgoing data without subtracting near-zero annular
determinants.

In the outgoing normalization V=e^(ir)V∞/r+O(r^-2), the far-field modal
factor is (-i)^(l+1). Thus the two positive-square sums in (8.3) equal
||V∞||L²(S²)². At e_z the m=2 harmonics vanish and P_l(1)=1, so

    V∞(e_z)=Σ_l≥0 (-i)^(l+1)u_l.

The cross sum in (8.3) is 4π Re Σ_l (-i)^l u_l
=-4π Im V∞(e_z). Hence

    Φ=||V∞||²-4π Im V∞(e_z),
    c=3 Im V∞(e_z)-(3/(4π))||V∞||².                    (8.4)

The real number Φ is not asserted to vanish: W_p is a first-order common
field with nonzero shape boundary data, not itself a sound-soft total
field at the base spheres. Imposing an optical-theorem zero flux for W_p
would add a false premise. Only its equality at the two radii was used.

## 9. Sources, adversarial checks, and mathematical scope

The full staged c006 infinite solution is an explicitly retained dependency,
with its exact arithmetic certificate combined with the complete tail proof.
The first-order matrix inverse is not borrowed as an inverse for the present
second-order operator. RADIAL V2 was read for contrast: its constant-phase
assumption fails for this complex dipole, and its first-order no-go does not
apply here. The topology addendum supplies first-order smooth far-field
convergence only. The comparison's c011 collar is empty for these strictly
nested base obstacles; no hidden-component or visible-contact conclusion
is imported.

Primary-source reading: Kirsch, *The domain derivative and two applications
in inverse scattering theory*, Inverse Problems 9 (1993), 81–96,
`paper_id=Kirsch1993_IP9_81`, `theorem_id=Theorem 2.1`, no arXiv id.
The complete applied statement is: for a real C² boundary deformation of
a C² sound-soft obstacle at fixed k and fixed incident plane, the far-field
directional derivative is the far field of the outgoing Helmholtz solution
whose boundary trace is minus the normal speed times the base total-field
normal derivative. Its fixed-domain proof on printed pp.83–87 was reread
from the freshly downloaded primary PDF. Its use for the retained varying
incident first derivative is the explicit linearity extension in c006.
It supplies no second-order solvability theorem here, and its separate
vector-field injectivity wording is not imported.

The fresh primary preprint Bao–Ma–Lai–Li, *Shape Taylor expansion for wave
scattering problems*, `paper_id=BaoMaLaiLi2025`, `arXiv_id=2501.03719`,
Theorem 3.3 and acoustic Section 5.1, was downloaded and read with the
Dirichlet proof and definitions. It is source context for repeated shape
boundary differentiation. Its flow/mixed-parameter conventions are not
substituted for the literal graph (1.2). No existence, convergence, or
factor-of-two claim from that paper is a premise: Section 2 is the direct
one-parameter Taylor calculation. The low flux theorem is proved from
Green's identity and the elementary Wronskian, independently of both papers.

The native theorem search returned unrelated quad-curl, convected-wave and
Aharonov–Bohm statements; none was imported. Public retrieval supplied the
primary PDFs under this new resonance write root. No installation occurred.

`exact_algebra_checks.py` performs only exact Fraction arithmetic checks:
the complete load factorization for nontrivial Gaussian rational inputs,
the interpolation acceleration terms, the 3/4 and 4/5 projection factors,
the explicit paired low coefficients, and the radial flux identity for
arbitrary rational Wronskian data. These tests can catch normalization errors.
They are not a substitute for the all-mode analytic proof or a computation
of the actual infinite first-order solution.

Adversarial consequences: an individual nonzero low quadratic summand is
not an obstruction, since the complete two-radius combination is identically
zero. Conversely, the exact low solution cannot be called a second-order
pair: the remaining equations (7.3) and a common outgoing realization are
not satisfied merely by its construction. Pointwise zero values at the
dipole poles cannot replace smooth real divisibility.

## 10. Return to the fixed target and first unresolved implication

Under y=kx after rotating the z-axis to the prescribed d, use radii R/k,
velocities f_R/k and accelerations g_R/k. Dimensionless fields composed
with y solve the physical Helmholtz equation at k. The outgoing
normalization multiplies far fields by 1/k. The interpolation still has
coefficient-one prescribed plane only at ε=1; at ε=0 its incident field
is the complex dipole Herglotz field. This is solely an auxiliary local
jet analysis.

The first open arrow in this supporting calculation is:

    the exact low dipole cancellation and smooth real acceleration moments
      => a common outgoing Z and real smooth g_a,g_b satisfying every
         second-order boundary equation, including (7.3) at both poles.

Even that full second-order result would leave nonlinear persistence and
continuation to ε=1 unproved. Neither original alternative A nor B follows.
This helper submits complete supporting reasoning for root review; it makes
no fresh verifier, Goal, publication, or original-completion claim.


---

# Support D1: exact retained finite-certificate source

```python
"""Rigorous finite-block certificate used with the written analytic tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"complex_dipole_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq(j*(j-1),2*(2*j+1)) for j in range(132)]
blocks=[]
for start,last in ((2,128),(3,129)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))
```


---

# Support D2: actual new complete first-order replay output

```json
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}
```


---

# Support E1: new side-operator finite certificate source

```python
"""Finite Acb certificate for the full quadratic side-sector operator.
The accompanying written tail argument supplies the infinite inverse.
"""
from pathlib import Path
import json, argparse
from math import prod
from flint import arb, acb, acb_mat, fmpq, ctx
ctx.prec=768
out=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--output',default='SIDE_OPERATOR.json')
args=parser.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Simple output name required')
dest=out/args.output
if dest.exists(): raise FileExistsError('Preserve previous certificate')
old=json.loads(Path('data/relay001/continuation_013_second_order.refs/c006/complex_dipole_certificate.json').read_text())
def root(key):
    l=fmpq(old[key]['left']); r=fmpq(old[key]['right'])
    return arb(arb((l+r)/2),arb((r-l)/2))
a,b=root('root_a'),root('root_b')
def hankel(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n): h.append((2*l+1)*h[-1]/z-h[-2])
    return h
ha,hb=hankel(a,133),hankel(b,133)
tau=[hb[l]/ha[l] for l in range(134)]
delta=[x-x.conjugate() for x in tau]
d=[fmpq(0)]+[fmpq((j-1)*(j-2),4*(2*j+1)) for j in range(1,134)]
blocks=[]
for first,last in [(3,129),(4,130)]:
    inds=list(range(first,last+1,2)); n=len(inds); mat=acb_mat(n,n)
    for row,j in enumerate(inds):
        e=tau[j]-tau[j-2].conjugate()
        assert not e.contains(0)
        mat[row,row]=1+(arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/e
        if row: mat[row,row-1]=-arb(d[j-2])*delta[j-2]/e
        if row+1<n: mat[row,row+1]=-(1+arb(d[j]))*delta[j]/e
    inv=mat.inv(); sums=[]
    for row in range(n):
        s=sum((abs(inv[row,col]) for col in range(n)),arb(0))
        assert s<1000
        sums.append(str(s))
    blocks.append({'first':first,'last':last,'dimension':n,'inverse_row_sum_enclosures':sums})
def H(l):
    D=prod(range(1,2*l,2)); return fmpq(8**(2*l+1),D*D*(2*l+1))
# d_j <= j/4 gives the same all-tail row majorant as c006.
# First omitted row is 131; largest omitted finite coupling is row129.
tail=30*131*H(129)
assert tail<fmpq(1,10**200)
assert 15*(1+fmpq(129,4))*H(129)<tail
assert 15*(1+fmpq(130,4))*H(130)<tail
assert 1000*tail<fmpq(1,2)
result={'claim_scope':'Finite side-sector blocks and exact tail constants; combine with complete analytic proof',
        'arithmetic':'768-bit Arb/Acb with exact root boxes','blocks':blocks,
        'finite_inverse_bound':1000,'full_infinite_inverse_bound':2000,
        'tail_norm_bound':'30*131*H_129 < 10^-200','assertions_passed':True,
        'not_claimed':'Central m=1 sequence smoothness, full second order or nonlinear continuation'}
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'assertions_passed':True,'finite_inverse_bound':1000,'full_inverse_bound_after_tail_proof':2000,'output':str(dest)},indent=2))
```


---

# Support E2: complete new side inverse row enclosures

```json
{
  "claim_scope": "Finite side-sector blocks and exact tail constants; combine with complete analytic proof",
  "arithmetic": "768-bit Arb/Acb with exact root boxes",
  "blocks": [
    {
      "first": 3,
      "last": 129,
      "dimension": 64,
      "inverse_row_sum_enclosures": [
        "[4.76012137354204753544523541941629296717811669491053499269366899568061035865977344545734404031583 +/- 1.58e-96]",
        "[2.275614965119648047346215241207197875314824288050212613153982528997928941302826686885908110948029 +/- 5.42e-97]",
        "[1.531172813662909603360118171527083351781108664388226012357686208394628530786995261410801959680861 +/- 6.33e-97]",
        "[1.334083497218135657044176323541123898892356220868561013060080657628419907247005376866655065686631 +/- 4.50e-97]",
        "[1.176679018237768966002285412363982940416393964808159973811924910248755041115054664503306382622433 +/- 7.94e-97]",
        "[1.011365327436712138736681080233868609714144741806508129653184839777331619068774156175491820395107 +/- 5.41e-97]",
        "[1.000190190694399492467658259058200438482196410245359730223344637941922366224502702229357738343675 +/- 5.10e-97]",
        "[1.000001617575070406104770213418305166360221704714132043410354215215427586868744597339082215047831 +/- 8.61e-97]",
        "[1.00000000734946544238123590881029216777803680750619969484043464176945163704787268306801942882731 +/- 4.07e-96]",
        "[1.00000000001951686135336364647755454034085811957297296035065964358892480690583809956586860492652 +/- 5.53e-96]",
        "[1.00000000000003249533950737311686757338337305252798377156428631791897083240572122516609733998705 +/- 5.12e-96]",
        "[1.00000000000000003576542050302773727523887663639985415301210940214203706571610795831833593015973 +/- 5.71e-96]",
        "[1.00000000000000000002712415399536063793324273609192550865628732626471324697217743553328547612918 +/- 3.12e-96]",
        "[1.00000000000000000000001465784640393882529764332620180596287191785362160396267430407009802202096 +/- 5.37e-96]",
        "[1.00000000000000000000000000580313674691771207497633314050157368248561692163654026638507458529168 +/- 5.39e-96]",
        "[1.00000000000000000000000000000172304362432093855359643831088946842576802896108049456045351006595 +/- 6.97e-96]",
        "[1.00000000000000000000000000000000039143845808845904536780463264141753687393157906234166213030099 +/- 7.24e-96]",
        "[1.00000000000000000000000000000000000006922977911752879531023041825124219660973155459081270770645 +/- 9.64e-96]",
        "[1.0000000000000000000000000000000000000000096777208273335778188725198923671864623997811327871604 +/- 5.09e-95]",
        "[1.0000000000000000000000000000000000000000000010837312424931974579575237371304412734623661824566 +/- 4.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000983819930494785712256092104407902720818465555 +/- 5.46e-95]",
        "[1.0000000000000000000000000000000000000000000000000000073180244382369124164853558482541658107168 +/- 1.33e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000004503370846890599006218965673905667197 +/- 4.04e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000231279273112780897586203264588425 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000009991757278223347571545850167 +/- 2.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000365771348746178342677920 +/- 2.26e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000011421908988562434446 +/- 2.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000306126026304200 +/- 1.98e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000007082139389 +/- 6.27e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000142175 +/- 4.37e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003 +/- 6.44e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.23e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.33e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.42e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.52e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.81e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.39e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.49e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.69e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.78e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.88e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.98e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.18e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.68e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.78e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.88e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.29e-95]"
      ]
    },
    {
      "first": 4,
      "last": 130,
      "dimension": 64,
      "inverse_row_sum_enclosures": [
        "[3.081852130300063833924970906015364129642992522150018930990958221573849163558821849360721085996114 +/- 7.66e-97]",
        "[1.813168936293967685852074714248913448791397653646935779947115374503210477759241549284311924931491 +/- 7.34e-97]",
        "[1.379410193741815760787095839315961518002172566649374977307437783853009443624209345579859419250992 +/- 6.93e-97]",
        "[1.294683222968759365660353687533871321372704312202905299685992175853202264124955361857544429589801 +/- 5.77e-97]",
        "[1.058022029802877241438197829737957036723699026945593809496800621535628197937912386974775625360520 +/- 4.20e-97]",
        "[1.001608402001637957329069166584212307885042124702272204091059327175012458639912799711775252615383 +/- 8.34e-97]",
        "[1.000019072272968734511664486062625802721567361023618500049517555940274583078112958663073525469236 +/- 7.76e-97]",
        "[1.00000011722321080500524482193671962408806720324449713758262494098607692460588645267451111694890 +/- 1.46e-96]",
        "[1.00000000040305585249804858878140832871495538379440071035496836045435187359012875995175265952204 +/- 1.53e-96]",
        "[1.00000000000084116870321025685937409430022658790690604067494086883149540433185438340434650036824 +/- 1.89e-96]",
        "[1.00000000000000113211950959281628675284591856222600170425071777625789859890349578519876746910778 +/- 5.96e-96]",
        "[1.00000000000000000102955583265398272542734669959002631453496005290679070272050708767722126560120 +/- 6.61e-96]",
        "[1.00000000000000000000065660842313208868724004342535419114250476993303870002773296138161307562618 +/- 8.01e-96]",
        "[1.00000000000000000000000030274906430836431177932243152798899700445742144245962600531666845928979 +/- 6.26e-96]",
        "[1.00000000000000000000000000010352035081454251051992643948628632634054596915386571219836629910944 +/- 8.60e-96]",
        "[1.00000000000000000000000000000002682367574418471548439011083855548686444219055078823721982991992 +/- 6.10e-96]",
        "[1.0000000000000000000000000000000000053658537949412954498527971453512782132308027391058044110721 +/- 9.90e-96]",
        "[1.0000000000000000000000000000000000000008422125298713488274505796623738353999713906759545605651 +/- 9.67e-96]",
        "[1.00000000000000000000000000000000000000000010520866874778427226809743603417941526644586536531718 +/- 8.64e-96]",
        "[1.0000000000000000000000000000000000000000000000105928156714598728787032731225260292237091671067 +/- 1.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000008693566623575991720584653360551739409467900 +/- 2.12e-95]",
        "[1.00000000000000000000000000000000000000000000000000000005875058945856615959170280183896171857840 +/- 9.29e-96]",
        "[1.0000000000000000000000000000000000000000000000000000000000032993793593051715264074366355474378 +/- 3.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000001552645475383368691534529139933 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000061692323798601831884512102 +/- 4.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000002084164911658835391653 +/- 3.42e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000060249935217980862 +/- 3.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000001499244211358 +/- 3.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000032289214 +/- 2.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000605 +/- 1.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.98e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.09e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.85e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.44e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.54e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.64e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.83e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.93e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.03e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.13e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.23e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.33e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.83e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.93e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.04e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.33e-95]"
      ]
    }
  ],
  "finite_inverse_bound": 1000,
  "full_infinite_inverse_bound": 2000,
  "tail_norm_bound": "30*131*H_129 < 10^-200",
  "assertions_passed": true,
  "not_claimed": "Central m=1 sequence smoothness, full second order or nonlinear continuation"
}
```


---

# Support F1: finite full-polynomial load source

```python
"""Full polynomial quadratic loads for truncation diagnostics, NOT an infinite proof.
Arb/Acb interval arithmetic protects finite calculations. Missing infinite
tails are not certified by this exploratory script. Writes only this namespace.
"""
from pathlib import Path
import argparse, json, math, time
from flint import arb, acb, acb_mat, acb_poly, fmpq, ctx

parser=argparse.ArgumentParser()
parser.add_argument('--degree',type=int,default=64)
parser.add_argument('--bits',type=int,default=1536)
parser.add_argument('--max-mode',type=int,default=80)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
ctx.prec=args.bits
N=args.degree
base=Path('data/relay001/continuation_013_second_order.refs/c006')
cert=json.loads((base/'complex_dipole_certificate.json').read_text())

def interval(l,r):
    return arb(arb((l+r)/2),arb((r-l)/2))
def root(key):
    l=fmpq(cert[key]['left']); r=fmpq(cert[key]['right'])
    gl=arb(l).sin()-arb(l)*arb(l).cos()
    sl=1 if gl>0 else -1
    for _ in range(args.bits//2):
        m=(l+r)/2; x=arb(m); g=x.sin()-x*x.cos()
        sm=1 if g>0 else -1 if g<0 else 0
        if not sm: break
        if sl==sm: l=m
        else: r=m
    return interval(l,r)
a,b=root('root_a'),root('root_b')

def radial(z):
    # Stable Bessel J; Y upward recurrence remains stable at positive fixed z.
    jy=[(arb.pi()/(2*z)).sqrt()*acb(z).bessel_j(arb(2*l+1)/2).real for l in range(N+2)]
    yy=[-z.cos()/z,-z.cos()/z**2-z.sin()/z]
    for l in range(1,N+1): yy.append((2*l+1)*yy[-1]/z-yy[-2])
    hh=[acb(jy[l],yy[l]) for l in range(N+2)]
    hd=[-hh[1]]+[hh[l-1]-(l+1)*hh[l]/z for l in range(1,N+2)]
    jd=[-jy[1]]+[jy[l-1]-(l+1)*jy[l]/z for l in range(1,N+2)]
    return jy,yy,hh,hd,jd
ja,ya,ha,hda,jda=radial(a)
jb,yb,hb,hdb,jdb=radial(b)
tau=[hb[l]/ha[l] for l in range(N+2)]
delta=[z-z.conjugate() for z in tau]
d=[fmpq(l*(l-1),2*(2*l+1)) for l in range(N+2)]
ii=acb(0,1)
R=[(-ii)**l*(jb[l]-tau[l].conjugate()*ja[l])/2 for l in range(N+2)]
S=[acb(0) for _ in range(N+4)]
for start in (2,3):
    inds=list(range(start,N+1,2)); n=len(inds)
    H=acb_mat(n,n); force=acb_mat(n,1)
    for i,j in enumerate(inds):
        e=tau[j]-tau[j-2].conjugate()
        H[i,i]=1+(arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/e
        if i: H[i,i-1]=-arb(d[j-2])*delta[j-2]/e
        if i+1<n: H[i,i+1]=-(1+arb(d[j]))*delta[j]/e
        force[i,0]=(R[j-2]-R[j])/e
    sol=H.solve(force)
    for i,j in enumerate(inds): S[j]=sol[i,0]
Y=[acb(0),acb(0)]+[S[j]-S[j+2] for j in range(2,N+1)]
BY=[-j*(j-1)*Y[j]+2*(2*j+1)*sum(Y[j+2:N+1:2],acb(0)) for j in range(N+1)]
X=[BY[l].conjugate()-(2*l+1)*ii**l*ja[l] for l in range(N+1)]

x=acb_poly([0,1]); ss=acb_poly([1,0,-1]); zero=acb_poly([])
P=[acb_poly([1]),x]
for l in range(1,2*N+3): P.append(((2*l+1)*x*P[l]-l*P[l-1])*(acb(1)/(l+1)))
def conj(poly): return acb_poly([z.conjugate() for z in poly.coeffs()])
def imag(poly): return acb_poly([acb(z.imag) for z in poly.coeffs()])
def sum_poly(terms):
    z=acb_poly([])
    for t in terms: z+=t
    return z
def to_derivative_legendre(poly):
    rem=acb_poly(poly); deg=rem.degree(); cs=[acb(0)]*(deg+2)
    for l in range(deg+1,0,-1):
        basis=P[l].derivative(); c=rem[l-1]/basis[l-1]
        cs[l]=c
        rem-=c*basis
        # remove mathematically canceled leading coefficient exactly
        rem=acb_poly(rem.coeffs()[:l-1])
    return cs

loads=[]
for z,jv,hv,hd,jd in [(a,ja,ha,hda,jda),(b,jb,hb,hdb,jdb)]:
    T=[hv[l]/ha[l] for l in range(N+1)]
    K=sum_poly(T[l]*Y[l]*P[l].derivative().derivative() for l in range(2,N+1))
    L=sum_poly(hd[l]/ha[l]*Y[l]*P[l].derivative().derivative() for l in range(2,N+1))
    PR=sum_poly(((2*l+1)*ii**l*jd[l]+X[l]*hd[l]/ha[l])*P[l] for l in range(N+1))
    term1=K*PR; term2=ss*conj(K)*L
    central=imag((term1+term2)*(2/acb(jd[1])))
    cs=to_derivative_legendre(central)
    loads.append((cs,to_derivative_legendre(imag(term1*(2/acb(jd[1])))),to_derivative_legendre(imag(term2*(2/acb(jd[1]))))))

def brief(v):
    return str(v)
def logabs(v):
    try:
        return float(abs(v).log()/arb(10).log())
    except (ValueError,OverflowError): return None
rows=[]
for l in range(1,min(N,args.max_mode+1)):
    da,db=loads[0][0][l].real,loads[1][0][l].real
    if l==1:
        rows.append({'l':l,'resonant_defect':str(db- yb[l]/ya[l]*da),'d_a':str(da),'d_b':str(db)})
        continue
    # Im(c*h_l(R)) = d_R. c=u+i*v, so y_R*u+j_R*v=d_R.
    determinant=ya[l]*jb[l]-yb[l]*ja[l]
    ur=(da*jb[l]-db*ja[l])/determinant
    vi=(ya[l]*db-yb[l]*da)/determinant
    c=acb(ur,vi)
    rows.append({'l':l,'d_a':brief(da),'d_b':brief(db),
                 'full_defect_d_b_minus_y_ratio_d_a':brief(db-yb[l]/ya[l]*da),
                 'forced_inner_trace_abs_log10':logabs(c*ha[l]),
                 'forced_far_coefficient_abs_log10':logabs(c),
                 'term1_a':brief(loads[0][1][l]),'term2_a':brief(loads[0][2][l]),
                 'term1_b':brief(loads[1][1][l]),'term2_b':brief(loads[1][2][l])})
result={'scope':'Finite truncated first-order solution and complete polynomial quadratic loads, no infinite-tail certification',
        'N':N,'bits':ctx.prec,'a':str(a),'b':str(b),'rows':rows}
args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'N':N,'bits':ctx.prec,'rows':[{k:v for k,v in row.items() if k in ('l','resonant_defect','forced_inner_trace_abs_log10','forced_far_coefficient_abs_log10')} for row in rows if row['l'] in [1,2,3,4,5,10,15,20,30,40,50,60,70,79,80,100,120,140,160,180,200]]},indent=2))
```


---

# Support F2: final entire-load certificate source

```python
"""Certify one coefficient of the ENTIRE quadratic load, including omitted tails.
This supplies a quantitative necessary jet bound, NOT an all-degree no-go.
Uses the retained full first-order inverse proof and its replayed certificate.
"""
from pathlib import Path
import argparse, sys, runpy, json, hashlib, time
from math import prod
from flint import arb, acb, fmpq, ctx

parser=argparse.ArgumentParser()
parser.add_argument('--prefix',default='FULL_LOAD')
args=parser.parse_args()
if Path(args.prefix).name!=args.prefix: raise ValueError('Simple prefix required')
out=Path(__file__).resolve().parent
finite=out/(args.prefix+'.finite.json'); target=out/(args.prefix+'.json')
if finite.exists() or target.exists(): raise FileExistsError('Choose a fresh prefix')
started=time.time()
probe=out/'probe_second_order.py'
sys.argv=[str(probe),'--degree','448','--bits','4096','--max-mode','200','--output',str(finite)]
ns=runpy.run_path(str(probe),run_name='__main__')
N=ns['N']; a=ns['a']; b=ns['b']; S=ns['S']; Y=ns['Y']; X=ns['X']
assert N==448 and a/b>arb(1)/2
# Test every enclosure separately. Python max on ball comparisons is not
# itself a certified supremum operation when interval order is undecided.
assert all(abs(v)<10**6 for v in S)

def D(l): return prod(range(1,2*l,2))
def E(l): return D(l)*(2*l+1)
def A(j): return fmpq(16**j,D(j-1))
def H(l): return fmpq(8**(2*l+1),D(l)*E(l))
def epsrow(j): return 30*j*H(j-2)
J=N+1
# For every j>=J: |q_j|<=A(j), ||(H-I)_j||<=epsrow(j).
eta=2000*(A(J)+epsrow(J)*10**6)
assert eta<1
B=10**6+1
# Uniform weighted ratios <1/2 for A and epsrow, p=0,...,5.
for p in range(6):
    assert fmpq((J+1)**p,J**p)*fmpq(16,2*J-1)<fmpq(1,2)
    assert fmpq((J+1)**(p+1),J**(p+1))*fmpq(64,(2*J-3)*(2*J-1))<fmpq(1,2)
def M(p):
    return 2*eta*sum(j**p for j in range(2,N+1))+4*J**p*(A(J)+epsrow(J)*B)
eK=arb(M(4)); eL=arb(3*M(5))
# Full physical plane derivative tail and omitted -p(a) outgoing correction.
incident_tail=fmpq(24*J**2*8**J,D(J))
assert fmpq((J+1)**2,J**2)*fmpq(8,2*J+1)<fmpq(1,2)
eP=arb(20*M(3)+incident_tail)

errors=[]; bounds=[]
for rad,jv,hv,hd,jd in [(a,ns['ja'],ns['ha'],ns['hda'],ns['jda']),
                         (b,ns['jb'],ns['hb'],ns['hdb'],ns['jdb'])]:
    KN=sum((l**4*abs(Y[l]) for l in range(2,N+1)),arb(0))
    LN=sum((3*l**5*abs(Y[l]) for l in range(2,N+1)),arb(0))
    PN=sum((abs((2*l+1)*acb(0,1)**l*jd[l]+X[l]*hd[l]/ns['ha'][l]) for l in range(N+1)),arb(0))
    ec=2/abs(jd[1])*(eK*(PN+LN)+KN*(eP+eL)+eK*(eP+eL))
    errors.append(ec)
    Kbound=KN+eK; Lbound=LN+eL; Pbound=PN+eP
    fbound=2*Kbound/abs(jd[1])
    Fbound=4*Kbound*(Pbound+Lbound)/abs(jd[1])
    shiftbound=2*fbound+2*fbound*fbound/rad
    assert Fbound<10**100 and shiftbound<10**100
    bounds.append({'K':str(Kbound),'L':str(Lbound),'P':str(Pbound),
                   'full_quadratic_F_sup':str(Fbound),'interpolation_g_shift_sup':str(shiftbound),
                   'central_load_sup_error':str(ec)})

l=200
data=[]
for i in range(2):
    trunc=ns['loads'][i][0][l].real
    radius=(2*l+1)*errors[i]/2
    data.append(trunc+arb(0,radius))
da,db=data
ja,jb,ya,yb=ns['ja'],ns['jb'],ns['ya'],ns['yb']
det=ya[l]*jb[l]-yb[l]*ja[l]
assert not det.contains(0)
ur=(da*jb[l]-db*ja[l])/det
vi=(ya[l]*db-yb[l]*da)/det
c=acb(ur,vi)
inner=c*ns['ha'][l]
assert abs(inner)>arb(10)**320
assert abs(c)>arb(10)**18
assert abs(ns['jda'][1])<1
# Every candidate has ||Z(a·)||_normalized_L2 >= |inner| sqrt(l(l+1)/(2l+1)).
# Z=F-kappa*Psi*(g-2f-2f²/a); all remainders have norm bounded by their sup.
assert abs(inner)-10**100>arb(10)**319+10**100

# The only low resonance is l=1. l>=8 is excluded by l(l+1)>b².
nonres=[]
for m in [0,2,3,4,5,6,7]:
    val=ja[m]*yb[m]-jb[m]*ya[m]
    assert not val.contains(0)
    nonres.append({'l':m,'D_l':str(val)})
assert 8*9>b*b

result={
 'claim_scope':'One coefficient of the actual infinite quadratic central load, with full first-order tail error; conditional lower bounds on any common second derivative and real inner acceleration.',
 'NOT_CLAIMED':['No second-order solution exists','All high coefficients have a proved lower bound','Exact nonlinear equal-data pair','Original plane endpoint'],
 'first_order_dependency':'Complete staged c006 infinite inverse proof, fresh finite certificate replay; no native verifier presumed',
 'N':N,'precision_bits':ctx.prec,'mode':l,'first_order_solution_uniform_error_bound':str(arb(eta)),
 'weighted_Y_error_M3':str(arb(M(3))),'weighted_Y_error_M4':str(eK),'weighted_Y_error_M5':str(arb(M(5))),
 'bounds_at_a_b':bounds,'entire_load_d_a':str(da),'entire_load_d_b':str(db),
 'D_200':str(-det),'forced_outgoing_coefficient':str(c),'forced_inner_trace_coefficient':str(inner),
 'strict_lower_bounds':{'abs_forced_inner_coefficient':'10^320','abs_forced_outgoing_coefficient':'10^18','normalized_L2_inner_radial_acceleration_g':'10^319'},
 'nonresonant_low_degrees':nonres,'only_resonant_degree':1,
 'assertions_passed':True,'arithmetic':'Arb/Acb balls and exact fmpq; analytic estimates cover every omitted index',
 'probe_source_sha256':hashlib.sha256(probe.read_bytes()).hexdigest(),
 'elapsed_seconds':time.time()-started}
target.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'certificate':str(target),'assertions_passed':True,'mode':l,
                  'strict_lower_bounds':result['strict_lower_bounds'],
                  'tail_error_log10':float(arb(eta).log()/arb(10).log()),
                  'elapsed_seconds':result['elapsed_seconds']},indent=2))
```


---

# Support F3: entire-load coefficient and tail certificate data

```json
{
  "claim_scope": "One coefficient of the actual infinite quadratic central load, with full first-order tail error; conditional lower bounds on any common second derivative and real inner acceleration.",
  "NOT_CLAIMED": [
    "No second-order solution exists",
    "All high coefficients have a proved lower bound",
    "Exact nonlinear equal-data pair",
    "Original plane endpoint"
  ],
  "first_order_dependency": "Complete staged c006 infinite inverse proof, fresh finite certificate replay; no native verifier presumed",
  "N": 448,
  "precision_bits": 4096,
  "mode": 200,
  "first_order_solution_uniform_error_bound": "[5.3748601205808287888827338761925762036840193664235773173173736608181967658640431663443115137966962915019550550549732039607771360450528547599438960598091008058388170107882374915783600468312177357120211132055731273690074008433603904024291939813172559490148932060627558798251163150184825724781479116812068367668131853650950455356750839660247340887382111256728461609778127869999238561459086489944930768286625797197189065298190558381986219046630797448330633049300495870822994521190922843899425950573866425922284884072054931577425702337497875181098355138966724796760359034516022567123823949914792206474525339432958422638330354508221082854542890863223358547003535188781649262456094584558877393638786959574638652179475288372172974463081789856484879262261464415272723867605928414073005157734172950493915078805127507140538006363365493976994395263988270592269935936493445697722501696383818434727622751592474134612822829016644168254066508135683337222704409767763026852006218392587144923875344478568494297765704648972443840304083025930927164591539485331335328086342225720148246152138738201420720960894817267726436326231717918660999085990009796956092287743564902422444335480139671720125058463786100544543388705383540306330238512116963129185794948e-585 +/- 3.77e-1817]",
  "weighted_Y_error_M3": "[1.0874010972413471209522299400512273373594974445553161366791675420397204412573893102961079502184951710256199631896657824848989069028946059695045902420614433838121065700646854462829534455291283563093041371689695628833438257277874129900801793488619329094716055080995260093384611055898099353728526594957551712831946420972104236211898139966230960204918457589027121699288575219445410680939002788875616529039701111003042558553732452427382031821463720023585808286838787430914153052598089647549661713799966639866018213088484387015247434540512202746131712589962308357045754627613675583319858911973070280555080520869165964243219842223637934169469876849683902677985553606237112323277669970742111560728734733299004693521700829596010622823176894285475123097418022510552379170371085051359129182532555252897002911339586670316877923894907052335662780765098432233456162383314245056954784806960228511568861179137109083298946653701951793199834902620428927737534741691930542380919825743020444813317341118489105586024596642067709462918892754903389587622975967346209417885488054313857690030825902602539066736896010117785097779259072936734867292329061252525415997682951146492287423932070741597541798374810345901942458407232980788480350581003343426459341453e-574 +/- 1.80e-1806]",
  "weighted_Y_error_M4": "[3.9015974488584536528977425163772965231088936668784274995315183045989793118456400480489098799508721695287747941320157023489139368229755947371467337538169317396622733942609992898034689525726039803668253000336518850442280157569642453197730754592953016611555875063186282752356657768207536037696251873430617838876863366952584017789069152713945037617349460708656152376216170672998966278621820025375638584731003496796109920626076489161696930987236668556355251474957970743727909163620463581109816728992963814510852483717176121427434637762690217958790166069493609880439282410273971535674223653647045697959365997495475573211140408633569329247543987635306179594107433991474944557075114484077084649131336141319187728664892789571585664777179445320051535616731930519348390778440979865496658059351606673847180341869652910725631076269666733481645213557045951851695485712072157476212248448283609076749677676469116797276541187721688553198085621357292336105433995639999781966000929197211009819576733165131285658221892213763035022699635274644658947953770229033840251514492004018642848892976096145531694074574138500508031293131362098865107966518377669095689357651906316230756527353925629161368288845558492637545436060481774929307411279283816010990282790e-572 +/- 4.35e-1804]",
  "weighted_Y_error_M5": "[1.4582223136588199393028790823683283187486986425103319138703913612329624529379039469923090613791736494787661972686693952020316674952099925869471880881209862634419761534146779678690903598378021146473637186744357991852946844500576342897060711294659746521438631405851525642961069715538773500283033757981259005764870477088137329843956177294883646157480292386369859705420410775747021823280915413974063648348140784951072361286202420164631269232086840082770467921147223275667835992347018596682920952862844757864377963568404738483543336149519767534663998984932863143499216656064814443705553984791357671692504413567557901190464793557774846131312965608921628629687473170208121773821860090215981677747894114488074598543903051813500852340697369792379092458786632601027793453634248690832142671965109381688416908850600825165092786574369821931336403220797011378504161158042044126621758283222271884478660412083318971765407504853583785697152402138252675434653301138743056886642346093612090424776201551781147948526757585534728466683571730210664973002672216923487107203003682051304785310416211845999296574996738330916310416100105337099189761534497101835462195720385339397107143196569370980877168802968986187141167197411390524798521848103581226899212341e-569 +/- 3.29e-1801]",
  "bounds_at_a_b": [
    {
      "K": "[213430.5670908207902308717363399975272510912726076672453086239054787824895706505096625723400976199277311096184697657261377674199354709888649023763370213371474943975263640656603729507792176048260142961291618932556827267294538113628735589701855015149599627267393196877633189647282754093572425454883738575762259973846598151002821377501177509492328377891802054262556268826288462883504218554241737032770620861387610566651316426848935404101283865037678376299602473202494471882370447085328826459214726551731487779873932490021268105968400708471281971755768931452911720457340704338308349136945041098585247969861165917188856554368663601192849784659618340321350406874228637215647255816699628819603688199655871415552624089952 +/- 6.16e-707]",
      "L": "[8411362.759759769827446460444437212655953488916121620322005665355542828159050988048539337796716300263789024414077419716304057775462206541040811845433893189573055604416615333066548969349921365062901215337077415215191619783585990120127513437030172830293953564222279180009024566233842820065316001521652816367050777249546761384646272352811685719427595405961582901850529243897244343239063343150704249260556136746640330649829349237351036732589525070386731784819830932367331946892428844343931429975669585492037224747617293858175396508987571143012674892035871884861835595169033967768269173194318378738235169589004104306964379020338418452315206477698755541822415977527501256490944497391746393948377429648761390782470276681 +/- 8.29e-706]",
      "P": "[3983.13085913638346354541261553883795304536077390994079240160685880780175570966863011837473043949291648106075120466155476010965545667200160567369350972067050233470181044350022181014508040065116495364962215128623862378801254771397722605807713656367880006968070841955636934616297429181927281870650722197300135942901963654285573544443731829677031780588844897607532470054797632636300580651776306842106125796877584958100005528627079468818995792500358518155740608774194819681485861110059839653314247246280033970086693720682784944233530458132382038410060237123202845078468411917235812565739214214051511751466528386536278695682387884748156143995618065792816935426060320361314103615291847153600408439074416692555798650876 +/- 4.05e-708]",
      "full_quadratic_F_sup": "[33072081159622.60775292706304137431783273729326726500687954022289779031246897241617435825887861171999617702054172863636744947393597086800833968249296317308964152839914250682064971038640828408570718369021280231852020844982910303793057965818403656046339881032012877718039953926291324837277411704785789762369525689069253458450683092418526168104088948663077459850754112063795699142807714007176442826256053129161119575248154947942089494057842431600249399764343556639770109288076646720482843924103968126428249956586570415488310393796219198128275048462463700443316240896543409873486319337509475595448776995123526617800994946092099934582180729003329559177529534865216669706752477898401138047232632247979089110492918398383 +/- 6.61e-699]",
      "interpolation_g_shift_sup": "[1718597240204.071460873004242961373931032731689837954236623517773593800212060346904858374101860306739077560604587309059786382305757221227479198751361357446670059444913844541754997223563880827088232945177923324471889593500472043423104288316550779640158631498743582660701536057633541352033322703379979988781534695362211873629022157425689801490773400049091508612142722668400795263879113844984225498783320967406933315104381985294732603910663105785959285585004241730846255063272935748232806396931950294259433454603139871467390770143432698034160017615400141207739194897309014725239711940098229707932060052244702153733979515801371555305947628637270130845321747875287332654890049646315767173616110474909289494521509043634 +/- 2.81e-700]",
      "central_load_sup_error": "[8.89887411069636666133342570669168658401618543756990894003685952633867473576742948316992678489400201012361717785799803637254539460587361234728296778054476996438851648503622270679153240332853018969193529819463509477507330081008242531588666021586801341358071301091542927435608493585366382322004994527692712347539685129880085435996706513463320419261675531488481442085647129449286129841119939054538165063948067246669902428539582435996008020342964778452922930824346101286861082999264595404741534013258253104458772990074146202255670752819028569793923692340314859337967093629870414712350510394516168102873664950128839007754558400548024256113792256144103201290466405983431448068822712855730217138392057303597617771165397e-563 +/- 5.07e-1274]"
    },
    {
      "K": "[213430.5670908207902308717363399975272510912726076672453086239054787824895706505096625723400976199277311096184697657261377674199354709888649023763370213371474943975263640656603729507792176048260142961291618932556827267294538113628735589701855015149599627267393196877633189647282754093572425454883738575762259973846598151002821377501177509492328377891802054262556268826288462883504218554241737032770620861387610566651316426848935404101283865037678376299602473202494471882370447085328826459214726551731487779873932490021268105968400708471281971755768931452911720457340704338308349136945041098585247969861165917188856554368663601192849784659618340321350406874228637215647255816699628819603688199655871415552624089952 +/- 6.16e-707]",
      "L": "[8411362.759759769827446460444437212655953488916121620322005665355542828159050988048539337796716300263789024414077419716304057775462206541040811845433893189573055604416615333066548969349921365062901215337077415215191619783585990120127513437030172830293953564222279180009024566233842820065316001521652816367050777249546761384646272352811685719427595405961582901850529243897244343239063343150704249260556136746640330649829349237351036732589525070386731784819830932367331946892428844343931429975669585492037224747617293858175396508987571143012674892035871884861835595169033967768269173194318378738235169589004104306964379020338418452315206477698755541822415977527501256490944497391746393948377429648761390782470276681 +/- 8.29e-706]",
      "P": "[12.5247598756187274024902159178859997277100812209884015390041160659318951013001364735296975625359268355006605621676545903941154539936294689941199572952935844155555354320907281628413472144580148875662683720925872697663180569394158881948452478950665028170100108450132370469260375123144141115932856760798801275348551405081117305187365881140272490876081360976774790580448892800661081035304166230294993456460522823642940416841100541089549729027986663094638144934039601587926175983676680722731172207217436936038813507444772665583980798021639241849072299488152547870296052113093796658645089168470085548653357550435651080968311853466388967941582120420062731862549221578867619191706391771635155539416164272576239746736135 +/- 9.00e-710]",
      "full_quadratic_F_sup": "[55937708764893.4228724736535266943261979884229413381959954194621126213915881770238241933944038387877902715459200350169120489053392306635966241058433217935199270106482203952651057433044223858148966582654321607536055318349952538646944704666405498814943599615608255089035485069279713724547274315460428562955093362711933784133401375631769540515307437149532306743182541287012197249867242012223567849346093349413175453868369192357765546201352975056984048537467512398569333003007595475541520772220126893631512222873787794046043948840671166996640674556298580246760359873834122364531951914441277407168965418415720951377646610315258485315112401862076975171295508612020651370134539211295931458681417981434876822744303805844 +/- 2.41e-698]",
      "interpolation_g_shift_sup": "[2862422218511.586485052539087561577839746392589852137192462982783601199581441899637843585190289667974312216983210046962476975206874529754221999245273843308588617095679573085382165469449603462241835597157494977974417483170936602402885795098985870450219818664494351274693710604782436612772128119482249277527877644822725936425142059102262019131196562413194520325803804018461626038688404595388335571638059966010486629723748281287824052266411905679156659071848567403779749103218914008329514718393107238433748818770895273943126321788106593456210208032631771505858469170025643984795466367686328821754719744935133375277399625613187912474482909361243522069694721790858043024492481240601102326177477732001007141234031439446 +/- 5.04e-700]",
      "central_load_sup_error": "[1.505830924863336307659254486222341923097627302160879397687025144471526648335102239723446667389911659127273769328021480584418420338778102482076321825838226788373965801441453818918733907718788686998148093129732624566814421991444951053095621138807025431780672691437313998365340122657644012281528997107655814650912862205937948098634085139991314943063396415565026821181553737544283830909938054088860796364590902707830052319940542167270558537072525101442323294833874861957363469585008694782300371092560993376449561964781456642181458394943016044647127881882447177502626966921091637879677888581771796720333456429961217516790263773099566669870677097919705217223348464379385136334370401158533207568527328996369631269611395e-562 +/- 5.19e-1274]"
    }
  ],
  "entire_load_d_a": "[-1.109222431860437704307379478508781909418461442515472869465089161731393922039726050964924159908152014084985828176807610647449226148354522930358153572824542224965526600671639628146029809997174631028732303306723923141070776849234351377403647699618855880445096413606428000674459355470108862024836142216612953677195028730824836936684187320980750893005913750611221607008018e-193 +/- 6.16e-560]",
  "entire_load_d_b": "[5.407696694060686615506767461223480648515770796906654670437371275335619091486869970454410164354687499877690461655490535979463045847099117159622246881072019772515968247138673266255168768256329554691669606712816388183072221499621626318422727558199811027814845925318193731698371633955026061892515195507167538157425316371502e-241 +/- 4.91e-560]",
  "D_200": "[61721443188956545429325011242781458338169848.1536108873745630410822584320547119888474039084522189941863937304283673630387298545054863611573002110248708712356418208662671874731000879697170287114431309142923355645043789230916034443774571060294186888802775665066682435521977651985669785687291551801305402758263277110015006760313312780843868138134217967594428238938927994060641479836070593213432935036371827195647431427855220817757415260380299480076562862481662387193746520525038472258619888342149933025833995513107421390552554345557130993584108395788005891605734290740676053411711667885017232740458196225307189488652216624442727771795587392499942958205498769138857419930372384174193472422355866846198167262469864216341 +/- 8.19e-671]",
  "forced_outgoing_coefficient": "[3.14976518553242763682912769575964311842467110877484464696731978308079336591740459119617539911807445300688240480857299709401183534719041263357819190746494089535082260293656627883378250686247659423814948465418887112081237256660483152893281048480650969817746173946948086608210356016994367039915261497626778784825560932000977727537594706636768268451317690464698523630699e-496 +/- 2.93e-862] + [6397911876806741207.187250738540093392061364487116698302856685838148256204606017448395777099989554214199231921268654620285486568349940345555206710846634785272204393072005701696549560749578291933567975107859086339891210642008793313023364104433088832054724431657596786128881024221129559669177352451520824037741637909939915 +/- 3.10e-301]j",
  "forced_inner_trace_coefficient": "[2.2530909298944272657899084877159151169836726893028396795609026057748862665004847331764039571509653786066937050846918303896621902621268295849081915968838250955195760187795769958409329286428021211028307299576219233704816226398559596103733052457247985055772260888743702183283443018725656845524576261543325560422760371037242e+321 +/- 76.7] + [-1.109222431860437704307379478508781909418461442515472869465089161731393922039726050964924159908152014084985828176807610647449226148354522930358153572824542224965526600671639628146029809997174631028732303306723923141070776849234351377403647699618855880445096413606428000674459355470108862024836142216612953677195028730824836936684187320980750893005913750611221607008018e-193 +/- 6.16e-560]j",
  "strict_lower_bounds": {
    "abs_forced_inner_coefficient": "10^320",
    "abs_forced_outgoing_coefficient": "10^18",
    "normalized_L2_inner_radial_acceleration_g": "10^319"
  },
  "nonresonant_low_degrees": [
    {
      "l": 0,
      "D_l": "[-0.0025963756797527323974060951471694068144679361241098868449921503819284763859590017062897979816942548024370128270061047386584407086007387934343850290329842182939683586848976226012245523825984689125092980255241353945038651017632855566811429995703065537707726777068110493308032971041716699572878891643681650044066914360048174755816873594396690908558182839482410249802846585270769499697176393124441699123733138451896337008536658384242810264798949000473094156211805886961399500826176596560841875857796971162643855919446951362030433180552235120606451862683786177885546079634928908092222780088259100395183406747777697832411804935983567481185427999024498658796150890723215125580951619487341831855888609339963615004256562024 +/- 6.68e-716]"
    },
    {
      "l": 2,
      "D_l": "[0.005933432962725349873528371556745747521696504643423312982749713246948633484027243591245384386065770162531920266178205326110120068457170586757716845254396141894367775323144117059826885965365197614883050035289683549994354935294299165922387481884565996671973745594918219375820515543861152759814331913138496150999605578051337307746637266096053583368168587618007049948099635943680760800605066061677678679060153615310177270286556053408040914973842216189489805117067997960316266219920836258929772692241375235588615729743489492482926922397825156063136356742797814854757803223898390217967638721917608648641504824451664091747746604124017938820906457727004749540899799584774525244717982516838942139375908162242455273217575736 +/- 1.09e-715]"
    },
    {
      "l": 3,
      "D_l": "[0.0168811391585285762240493165801895901374643093694068424486946523437182371216116149765638482180784211397872124131829006356841954603694638870366320522163610372507564739550629938942237130201294598834736876654449183912947053849121137049235033225455053574368379770133529440283958601661433808501815632149084278983411890703795504260224656670556234594116381683616258360124206256809855440333173247311963865693063058174272073567886256944666313324882277346487094303217994864895880149980064462776920500433667726160366151246133750152526167627955291930086687776907162826065337712202957112777078626216086249090013318240576269556548241445763733765978117539129174154453317241771909281006083171843620704255064370863353288785958017118 +/- 8.27e-716]"
    },
    {
      "l": 4,
      "D_l": "[0.0359003272878792363430853165771347676434890852732687460411487731424441499056432714540842161343569892636974911226263636975697956122568804301587307416931081555622470024047438371106543456197449290008950915459840944791211025847845142612591384995265504779549385172381085454359645901919223663573526315077173507199527852308269606104012971437817221107224896091486173691209512778426317868390306047934181932158528711205793415499859486405664050329166877703082596993646701461592299323157181207208596411993249450407528390616381805779870980373686564009482896869199094319109167252111685770867886570381337740804936189872699793351590930741509454699580721429610215785153134414183835938180444054487537150146702108219374279464493767347 +/- 5.43e-716]"
    },
    {
      "l": 5,
      "D_l": "[0.0682365778756984448257935220410895235501293179886048072409526609295068059848745111257531338302188296982837647222481057216003353753765959393580175994761015107357762814364887805394833896972088934866442882418060743183694203252189032444742401579767464564043696459291880587102491017324451528355746231155345966866071984069010370256498935126854390849036085715242000858983846981729899326075757555512847191321683705715377864574443199413955699270170195132988081715981615307395600894883370636780235581222922041709362859448181539493180053612361124365864007543058383870186731265181816234038096730043156515201094050451577676144834165940150821759187103932657284911361163112144053946188753722878493726946399777744673890019131376948 +/- 3.89e-716]"
    },
    {
      "l": 6,
      "D_l": "[0.1227113626184447028647794561740350851728827306172452832370154597901303868961930165555490707907358647311072705561951454563647188309439624198479899722019775589807849385993129446881674293853505803286880110595987038923636105128839891918730729956143679652860015119083500547295231893914102682639131228608264025915743327570859939277098264792313983477468838754649766742050978097328813371078686947064346879535100878483699839227866314952346626045808712711660882538762126141690710457902799073991973446804656491977932134697448432417311945272483536371025627564595714496342222495931323898266261010428921909312824024491467627217882593725861295232692880280080182431440763376711000504386213146933459380353494634508024720313702347487 +/- 7.35e-716]"
    },
    {
      "l": 7,
      "D_l": "[0.2140571664173890056597851181776409563637377179807929120624482649372030395370176686981461660741986344084894786053890254644199463871309407639816027082944841490172766687128110853241978084078930657465535210229222781002481663752990085387558606606162836074703357599996682005022348691512233198740322919856535841386190193193294709972579152537226307742806110799805615641864393684805416043888682321648373889670416654657009367396424796366640460302117648107519298628814804840699666714586664510815974031728236110964968197700496130556188008039348502149977188795614775234624044412033168113050010399868864174669558791130388993407098957969981066941912093872458325189036400239841353404092456538478161172824767877177485517706116146389 +/- 6.91e-716]"
    }
  ],
  "only_resonant_degree": 1,
  "assertions_passed": true,
  "arithmetic": "Arb/Acb balls and exact fmpq; analytic estimates cover every omitted index",
  "probe_source_sha256": "07656334e05e99d4d767ebe2fcd0bb50c450b7ceacfa3623d42bb03e27bc35d5",
  "elapsed_seconds": 4.585522174835205
}
```


---

# Support F4: actual final arithmetic replay and source binding

```json
{
  "started_utc": "2026-09-09T08:53:55.494272+00:00",
  "command": [
    "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
    "-B",
    "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_second_order\\certify_second_order_load.py",
    "--prefix",
    "FULL_LOAD_FINAL_REPLAY"
  ],
  "exit_code": 0,
  "all_original_and_strengthened_certificate_math_fields_equal": true,
  "strengthened_check": "all(abs(v)<10**6 for v in S), entry by entry; avoids treating Python max as an interval supremum",
  "retained_prior_source": "retained_versions/certify_second_order_load_v1.py",
  "final_source_sha256": "e1b45d075a15501509f7ce28b9f99c1b085dd417c715c48d32a646b6950a1f85",
  "passed": true,
  "native_verifier_invoked": false
}
```


---

# New complete proof: all-mode reduction, entire-load bounds and opposing evidence

# Complete quadratic realization calculation

RH_MODE=RETHLAS_ONLY. History visibility: current input, explicitly staged
c006/c011/M61 comparison, selective retained c013 state, and this namespace's
fresh work. Requested model gpt-6-astra / ultra; effective backend UNVERIFIED.
This is an author proof packet for controller/root verification. No native
verifier is invoked here and no pending verifier result is a premise.

## 1. Exact objects and retained dependency

Set k=1 and d=e_z for this auxiliary calculation. Let a and b be the roots
of sin r-r cos r in (4.493,4.494) and (7.725,7.726), respectively. Use the
complete, unique bounded-tail solution of c006, not any finite solution:

    U0=j1(r) Psi,   Psi=theta_x+i theta_y,  t=theta_z, s2=1-t^2,
    kappa_R=j1'(R), R=a,b,
    Wp=exp(i x_z)+V,  W=Wp-U0,
    V=sum X_l h_l(r)/h_l(a) P_l(t)
       +Psi^2 sum_{l>=2} Y_l h_l(r)/h_l(a) P_l''(t).

Here j_l,y_l are real spherical Bessel functions at positive real arguments,
h_l=j_l+i y_l is outgoing, and P_l is the Legendre polynomial with P_l(1)=1.
The exact normalization of the infinite X,Y and its operator H is reproduced
in the complete support preceding this proof in PROOF.md. In particular

    (B0Y)_j=-j(j-1)Y_j+2(2j+1)sum_{l>j, l=j mod2}Y_l,
    X_l=conj((B0Y)_l)-(2l+1)i^l j_l(a),
    [B0 diag(tau)-diag(conj(tau))B0]Y
       =((2l+1)(-i)^l[j_l(b)-conj(tau_l)j_l(a)])_l,
    tau_l=h_l(b)/h_l(a), Y0=Y1=0.

The retained proof, its complete finite certificate source and data, and its
analytic infinite-tail argument establish supergeometric decay of X,Y. Our
fresh replay checks the same finite certificate. A certificate alone is not
being promoted into the infinite inverse assertion.

Define the following entire functions of t:

    K_R=sum_{l>=2} [h_l(R)/h_l(a)]Y_l P_l'',
    L_R=sum_{l>=2} [h_l'(R)/h_l(a)]Y_l P_l'',
    P_R=sum_{l>=0} [(2l+1)i^l j_l'(R)+X_l h_l'(R)/h_l(a)]P_l.

The symbol P_R denotes this function; P_l denotes a polynomial. Bars on
functions of real t mean complex conjugation. When an entire extension is
used, the bar means Schwarz reflection Q#(z)=conj(Q(conj z)). Thus products
with bars and imaginary parts below have well-defined entire extensions.

The exact first-order solution gives, on both complete spheres,

    Wp=s2 conj(K_R)+Psi^2 K_R,
    partial_r Wp=P_R+Psi^2 L_R,
    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R.             (1)

The f_R are real analytic, real-valued, and zero at both poles. In P_R we
retain the incident derivative. Equivalently it is the outgoing azimuth-zero
DtN applied to s2 conj(K_R), plus the exact residual

    G_R=sum [-i(2l+1)i^l/(R^2 h_l(R))]P_l.

This last equality follows from j_l h_l'-j_l' h_l=i/R^2. No term of this
residual may be discarded in the quadratic calculation.

## 2. Full second-order boundary equation and smooth polar reduction

### Statement

Use literal radial graphs and Eulerian field derivatives:

    r_R(epsilon,theta)=R+epsilon f_R+epsilon^2 g_R/2+o(epsilon^2),
    U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2),
    v_epsilon=(1-epsilon)U0+epsilon exp(i x_z).

The full second-order boundary problem for common outgoing Z and real smooth
g_a,g_b is equivalent to

    Z=F_R-kappa_R Psi gamma_R,
    gamma_R=g_R-2f_R-2f_R^2/R,
    F_R=(2/kappa_R){conj(Psi)conj(K_R)P_R
              +Psi[K_R P_R+s2 conj(K_R)L_R]+Psi^3 K_R L_R}. (2)

For three-sector traces Z=conj(Psi)A_R+Psi B_R+Psi^3 C_R, it is equivalent to

    Im B_R=d_R:=(2/kappa_R)Im[K_R P_R+s2 conj(K_R)L_R],
    A_R-s2 conj(C_R)=D_R
        :=(2/kappa_R)conj(K_R)[P_R-s2 conj(L_R)].          (3)

All of these are complete smooth equations, including the poles.

### Proof

Twice differentiating the composed zero trace gives

    Z+2f_R partial_r W+f_R^2 j1''(R)Psi+kappa_R g_R Psi=0.

The radial ODE at j1(R)=0 gives j1''(R)=-2kappa_R/R, and
partial_r W=partial_r Wp-kappa_R Psi. Substitution yields (2). Direct
multiplication of (1) gives the three displayed sectors. For the additive
incident path U0+epsilon plane, the adjusted acceleration would instead be
g_R-2f_R^2/R. Thus g_interpolation=g_additive+2f_R at this order; the
interpolation subtraction has not been ignored.

Put

    E_-=A_R-(2/kappa_R)conj(K_R)P_R,
    E_0=B_R-(2/kappa_R)[K_R P_R+s2 conj(K_R)L_R],
    E_+=C_R-(2/kappa_R)K_R L_R.

On -1<t<1 the residual (Z-F_R)/Psi is
e^(-2i phi)E_-+E_0+s2 e^(2i phi)E_+. It is real for every phi exactly when
E_0 is real and E_-=s2 conj(E_+). These are (3). They give the globally
smooth real reconstruction

    gamma_R=-(E_0+Psi^2 E_++conj(Psi)^2 conj(E_+))/kappa_R. (4)

There is no division by Psi in (4). Necessity extends to endpoints by
continuity. In particular the side equation requires
A_R(+-1)=(2/kappa_R)conj(K_R(+-1))P_R(+-1), not just zero trace values at a
pole. This prevents a merely vanishing residual from being mistaken for a
smooth real multiple of Psi.

There is no loss in keeping just these three sectors. Rotation about e_z
commutes with the outgoing Helmholtz problem. Project any putative solution
onto azimuths -1,1,3 and its real gamma onto 0,-2,2; equation (2) is preserved.
The real projection is still real and smooth. A smooth weight-m function
on a sphere has the form Psi^m times a smooth function of t for m>=0, or
conj(Psi)^(-m) times one for m<0. At a pole this follows from the smooth
rotation-equivariant Taylor expansion in theta_x,theta_y and the smooth
radial-variable form of its remainder; away from the poles it is ordinary
Fourier decomposition. In particular the needed coefficient functions lie
in C-infinity[-1,1]. Additional homogeneous sectors cannot change (3).

## 3. Exact central resonance compatibility

### Statement

The l=1 part of the first equation in (3) is always compatible at the two
radii for the complete c006 first-order field.

### Proof

In the Psi P_l' convention, put

    I_R=int_{-1}^1 s2 [K_R P_R+s2 conj(K_R)L_R] dt.

The coefficient of Psi at l=1 in F_R is 3I_R/(2kappa_R), since
int s2 dt=4/3. The imaginary current Im(conj(Wp) grad Wp) has zero divergence
in a<r<b: use (Delta+1)Wp=0. Integrating its radial flux, and then integrating
the azimuth, proves

    Phi=R^2 int_{S2} Im(conj(Wp)partial_r Wp)domega
        =2pi R^2 Im I_R, R=a,b.                         (5)

The two terms of I_R are exactly the zero azimuth part of the full product.
This cancellation is therefore an all-mode identity, including G_R. It is
not a numerical small residual. The subtraction Wp-U0 gives the same flux
at these spheres, since conj(Wp) kappa_R Psi is real by (1).

At a j1 root, the Wronskian gives kappa_R y1(R)=-1/R^2 and h1(R)=i y1(R).
Writing Z's central dipole as c1 h1(r)Psi, equation (3) says

    y1(R) Re c1=3 Im I_R/(2kappa_R).

Both equations hold with Re c1=-3Phi/(4pi), by (5). Im c1 is free and may
be set to zero; the corresponding real part of B_R is absorbed by gamma.
This solves the central resonance. The complete supporting resonance proof
also derives Phi=||V_infinity||_L2^2-4pi Im V_infinity(e_z), and verifies the
dipole projections and interpolation factors by exact rational algebra.
No optical-theorem assertion Phi=0 is used.

## 4. Exact realization of all coupled side modes

### Statement

For any two entire functions D_a,D_b, the side equation in (3) has a common
outgoing solution in azimuths -1 and 3, with entire angular coefficient
functions at a and b. In the tail coordinates below its inverse has norm
less than 2000 on l-infinity. This applies to the actual entire D_R in (3).

### Angular identity and operator

For every l>=3 one has the exact polynomial identity

    s2 P_l'''=-(l-1)(l-2)P_l'
                   +4 sum_{1<=j<l, j=l mod2}(2j+1)P_j'.  (6)

To prove it, differentiate the B0 polynomial identity in Section 1's
retained proof and combine it with the differentiated Legendre ODE
s2 P_l'''=4tP_l''-[l(l+1)-2]P_l'. Subtraction first yields
tP_l''=(l-1)P_l'+sum_{j<l,same parity}(2j+1)P_j'; substitution gives (6).
The j=0 differentiated polynomial is zero. This proves every degree;
EXACT_SIDE_ALGEBRA.json additionally checks degrees 3 through 150 exactly.

Let B1 be the matrix in (6). Expand the side outgoing field using inner
trace coefficients x_l for conj(Psi)P_l', l>=1, and y_l for Psi^3 P_l''',
l>=3. Thus A_a=sum x_l P_l', C_a=sum y_l P_l''', and the corresponding
outer coefficients are tau_l x_l and tau_l y_l. This y is a new side
unknown, distinct from the retained first-order Y.

Write D_R=sum D_{R,j}P_j'. These coefficients decrease supergeometrically.
Here is one elementary justification of that fact. An entire function's
Taylor polynomial of degree n approximates it on [-1,1] with error at most
C_r r^(-n) for every fixed r>1, by the Cauchy estimate on a larger circle.
Orthogonality to polynomials of degree below j-1 bounds its P_j' coefficient
by a polynomial in j times that error, with weight s2. Since r is arbitrary,
the coefficients decrease supergeometrically. Conversely this decay yields
locally uniform entire convergence of the polynomial series.

At a the side equation is x=D_a+B1 conj(y). Eliminating x at b and
conjugating yields

    [B1 diag(tau)-diag(conj(tau))B1]y
           =diag(conj(tau))conj(D_a)-conj(D_b)=:t_j.      (7)

Set R_j^side=t_j/[4(2j+1)] for j>=1, and

    d_j^side=(j-1)(j-2)/[4(2j+1)], d_1^side=d_2^side=0,
    delta_j=tau_j-conj(tau_j), e_j=tau_j-conj(tau_{j-2}),
    S_j=sum_{l>=j,same parity} y_l, y_j=S_j-S_{j+2}, j>=3.

Define Hside by

    (Hside S)_j=[1+d_j^side delta_j/e_j
                     +d_{j-2}^side delta_{j-2}/e_j]S_j
      -d_{j-2}^side delta_{j-2}S_{j-2}/e_j
      -(1+d_j^side)delta_j S_{j+2}/e_j,
    q_j^side=(R_{j-2}^side-R_j^side)/e_j.                (8)

Absent S1,S2 terms have zero coefficients. If L_j is row j's residual of
(7) divided by 4(2j+1), then direct subtraction gives

    L_{j-2}-L_j=e_j(Hside S)_j-(R_{j-2}^side-R_j^side).  (9)

Indeed L_j=sum_{l>j}(tau_l-conj(tau_j))y_l
-d_j^side delta_j y_j-R_j^side. The tail-sum substitution proves (9) by
telescoping. Exact arbitrary rational tests also check the subtraction;
conjugate tau was even allowed to be independent in those normalization
checks. We will obtain L_j->0, so the two low rows j=1,2 are recovered.

### Finite inverse and the whole tail

Put D_l^odd=(2l-1)!!, E_l^odd=(2l+1)!! and
H_l^*=8^(2l+1)/(D_l^odd E_l^odd). The retained all-index Hankel proof gives,
for j>=128 and q=a/b in (1/2,3/5),

    |e_j|>q^(j-1)/5,
    |delta_j/e_j|<15 H_j^*,
    |delta_{j-2}/e_j|<40 H_{j-2}^*.

Since 0<=d_j^side<=j/4, precisely the same row estimate gives

    ||(Hside-I)_j||_row <=30j H_{j-2}^*.                (10)

This reuse is of the elementary radial inequalities, not of the first-order
finite inverse. A new finite computation was necessary and was performed.
The new blocks have odd indices 3,...,129 and even indices 4,...,130, 64
indices each. certify_side_operator.py uses the exact retained root boxes
with 768-bit Arb/Acb arithmetic; it proves e_j excludes zero in those rows
and all 128 row sums of the enclosed inverse matrices are less than 1000.
Every row enclosure is retained in SIDE_OPERATOR.json and the identical
SIDE_OPERATOR_REPLAY.json.

Let H0 equal those two finite blocks and the identity on omitted indices.
The first omitted row is 131. The exact ratio
H_{l+1}^*/H_l^*=64/[(2l+1)(2l+3)] shows all omitted row norms in (10) are
bounded by 30*131 H_129^*. The two finite-to-tail entries at rows 129 and
130 are bounded by 15(1+j/4)H_j^*, also smaller than that number. The
certificate verifies in rational arithmetic

    30*131 H_129^*<10^(-200),
    ||H0^-1||<1000, ||H0^-1(Hside-H0)||<1/2.

The convergent Neumann series on l-infinity therefore gives the full
inverse with norm less than 2000. It also proves every needed e_j nonzero,
using the finite checks and the all-tail lower bound.

The forcing qside is supergeometric: D coefficients are supergeometric,
tau has at most geometric growth, and 1/e_j has at most geometric growth.
The unique bounded solution S then satisfies, for j>=128,

    |S_j|<=|q_j^side|+30j H_{j-2}^* ||S||_infinity.

It too is supergeometric, as are y and x=D_a+B1 conj(y). Hence all angular
and radial derivatives converge, L_j tends to zero, and (9) recovers every
row of (7). The smooth inner traces have a unique outgoing spherical
Poisson solution with exactly these modal coefficients; this proves the
outgoing property without an unjustified interchange at r=infinity.
Its A_R,C_R are entire. Equation (3), including its endpoint identities,
now holds. This establishes every coupled side mode and pole condition.

## 5. The only remaining equation: a precise central range criterion

### Statement

Define the real coefficients of the actual d_R in (3) by

    d_{R,l}=(2l+1)/[2l(l+1)] int_{-1}^1 s2 d_R(t)P_l'(t)dt,
    d_R=sum_{l>=1} d_{R,l} P_l'.                        (11)

For each l>=2 put T_l=y_l(a)j_l(b)-y_l(b)j_l(a) and define

    u_l=[d_{a,l}j_l(b)-d_{b,l}j_l(a)]/T_l,
    v_l=[y_l(a)d_{b,l}-y_l(b)d_{a,l}]/T_l,
    c_l=u_l+i v_l, z_l=c_l h_l(a).                     (12)

Every T_l is nonzero for l>=2. The complete second-order boundary problem
(2) has a common smooth outgoing Z and real smooth g_a,g_b if and only if

    for every integer M>=0, sup_{l>=2} l^M |z_l|<infinity. (13)

Condition (13) is not proved for the actual load, nor is its negation.

### Proof of radial nonresonance

The finite Acb certificate FULL_LOAD_FINAL.json encloses the nonzero annular
determinants j_l(a)y_l(b)-j_l(b)y_l(a) for l=0,2,3,4,5,6,7. It uses exact
root boxes refined by sign-certified bisection. For l>=8, a zero determinant
would give a nonzero radial Helmholtz solution w with w(a)=w(b)=0. Integration
of its ODE yields

    int_a^b [r^2 |w'|^2+l(l+1)|w|^2]dr
          =int_a^b r^2 |w|^2 dr <=b^2 int_a^b |w|^2 dr.

But l(l+1)>=72>b^2, a strict inequality checked already by b<7.726. This
is impossible. Thus the only resonant angular degree is l=1; its three
azimuths do not create an additional determinant zero. The side system
has handled the m=-1 member, and m=0 is absent from the forcing.

### Proof of the criterion

Write Z's central component as Psi sum c_l h_l(r)P_l'. Then (3) is exactly

    y_l(R) Re c_l+j_l(R) Im c_l=d_{R,l}, R=a,b.

At l>=2 its unique solution is (12); at l=1 Section 3 supplies the
compatible value with free Im c1. No other azimuth changes these equations.

Use normalized surface measure domega/(4pi). The squared norm of
Psi P_l' is l(l+1)/(2l+1). Orthogonality follows either from associated
Legendre orthogonality or directly from the Legendre ODE integrated once
by parts. A smooth spherical trace has rapidly decreasing coefficients
in this basis: repeatedly integrate against the self-adjoint spherical
Laplacian, with eigenvalue l(l+1), and use Cauchy-Schwarz and the displayed
polynomial norm. This proves necessity of (13).

Conversely (13) gives a C-infinity central trace, since every fixed
derivative of Psi P_l' is polynomially bounded in l on S2. Its outgoing
spherical Poisson solution has precisely the c_l in (12). The radial
ratios and every fixed radial derivative are bounded by a fixed power of
l on compact radial intervals [a,R0]. This follows from the positive
Hankel-square identity below and h_l'=h_{l-1}-(l+1)h_l/r. Thus it is smooth
up to a and its trace at b obeys the second equation. Add the side solution
of Section 4 and reconstruct g from (4) and gamma=g-2f-2f^2/R. The central
function E0 is real and smooth, the other coefficient functions are entire,
and the pole condition is exact. This proves sufficiency for the complete
boundary problem. It does not assert a nonlinear path from a formal jet.

## 6. A coefficient certificate for the ENTIRE quadratic load

### Statement

For the actual infinite c006 first-order tangent fixed in Section 1, the
coefficient defined by (11)-(12) at l=200 satisfies

    |c_200 h_200(a)|>10^320,       |c_200|>10^18.         (14)

Consequently any solution of the full second-order problem must satisfy

    ||g_a||_{L2(S2,domega/(4pi))}>10^319.               (15)

These are conditional necessary bounds on the actual quadratic realization.
They neither negate (13) nor imply that a smooth g cannot exist.

### 6.1 Finite computation and exact infinite solution error

The executable source is certify_second_order_load.py, which invokes
probe_second_order.py at N=448 and 4096-bit Arb/Acb precision. Let SN be the
exact principal finite H solve on j=2,...,N, extended by zero. Its entries
are enclosed in balls by the finite solver; it verifies ||SN||<10^6. The
finite solve is not claimed to equal the infinite solution S.

For the following estimates write D_l=(2l-1)!!, E_l=(2l+1)!! and

    J=N+1=449, A_j=16^j/D_{j-1},
    H_l^*=8^(2l+1)/(D_l E_l), epsilon_j=30j H_{j-2}^*.

For all j>=J, the exact first-order forcing obeys |q_j|<=A_j. To see this,
|tau_l|<=1 by the positive Hankel-square formula (each power of r decreases
as r increases), and |j_l(r)|<=r^l/E_l. Hence
|R_l|<=3*8^l/(2E_l), a deliberately loose bound. The retained inequality
|e_j|>q^(j-1)/5, q>1/2, gives

    |q_j| <= (15/256)[1+64/((2j-1)(2j+1))] A_j < A_j.

All rows <=N of H SN-q vanish exactly. An omitted row's residual is at
most A_j+epsilon_j*10^6. Both sequences decrease beyond J, so the complete
first-order inverse bound <2000 gives

    ||S-SN|| <= eta:=2000(A_J+epsilon_J*10^6)<1,
    ||S||<=B:=10^6+1,
    |S_j|<=A_j+epsilon_j B for every j>=J.              (16)

The last line uses a tail row of the exact equation HS=q. This is an
explicit bound for every omitted index, independent of floating agreement.

For p=0,...,5, the exact ratios

    A_{j+1}/A_j=16/(2j-1),
    epsilon_{j+1}/epsilon_j=((j+1)/j)*64/[(2j-3)(2j-1)]

show the weighted ratios ((j+1)/j)^p times these are below 1/2 for j>=J.
The program checks them at J in rational arithmetic; the factors decrease
thereafter. With Yj=Sj-Sj+2 and YNj=SNj-SNj+2, it follows that

    sum_{j>=2} j^p |Yj-YNj| <= M_p,
    M_p=2eta sum_{j=2}^N j^p
            +4 J^p(A_J+epsilon_J B).                  (17)

Indeed the finite differences are at most 2eta, while the tail difference
sum is at most twice the tail sum for S; the geometric bound supplies the
second factor two. This accounts also for the last two finite indices.

### 6.2 Uniform errors of K,L,P

The exact positive identity for real r>0 is

    |h_l(r)|^2=sum_{m=0}^l
      [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] r^(-2m-2).    (18)

Its leading term is D_l^2 r^(-2l-2). Comparing coefficients at degrees l
and l-1 proves |h_{l-1}(r)|<=|h_l(r)|: for 0<=m<=l-1 their coefficient
ratio is (l+m)/(l-m)>=1, and the lth coefficient is additional positive.
Together with the derivative recurrence and R=a,b>1 this gives

    |h_l(R)/h_l(a)|<=1,
    |h_l'(R)/h_l(R)|<=l+2.                            (19)

Equation (18) is NIST DLMF, paper_id=NIST_DLMF_Ch10,
theorem_id=10.49.18 with 10.49.17 defining its coefficient, arXiv_id=none.
It is applied only to integer l>=0 and real positive r, with h=j+i y;
the right side is then j_l^2+y_l^2. Its finite polynomial identity is also
obtained by multiplying the terminating outgoing spherical Hankel formula
by its conjugate. The complete retained support derives its quantitative
tail bounds rather than using asymptotic equality as an inequality.
Primary source: https://dlmf.nist.gov/10.49.E18 .

On [-1,1], |P_l|<=1: in the elementary Laplace integral for
P_l(cos theta), the integrand (cos theta+i sin theta cos phi)^l has modulus
at most one. Expanding its binomial integral verifies the Legendre formula.
The telescoping derivative identity P_l'=sum_{j<l,l-j odd}(2j+1)P_j gives
|P_l'|<=l(l+1)/2. Applying that identity again bounds |P_l''| by l^4 for
l>=2. No estimate of an uncomputed derivative tail is assumed. Thus (17)-(19)
give errors

    ||K_R-KRN||_sup<=eK:=M4,
    ||L_R-LRN||_sup<=eL:=3M5.                          (20)

For P_R the B0 correction error has bound
sum_l(l+2)|(B0(Y-YN))_l|<=20 sum_j j^3 |Yj-YNj|.
One can check each column directly: its diagonal contributes
(j+2)j(j-1)<=2j^3, and its at most j lower entries have total weighted
absolute value at most 4j^3; the constant 20 is more than sufficient.

There is also an omitted incident derivative and its omitted -p_l(a)
outgoing correction, since P_R includes both. The recurrence for j_l'
and the integral bound |j_l(R)|<=R^l/E_l bound their lth combined magnitude
by 12 l^2 8^l/D_l for l>=J. Explicitly
|j_l'|<=|j_{l-1}|+(l+1)|j_l|/R<=2*8^l/D_l;
multiplying by 2l+1 is at most 6l*8^l/D_l. The outgoing correction is at
most (l+2)a^l/D_l<=3l*8^l/D_l. Their sum is below the stated majorant.
Its successive weighted ratio is below 1/2 beyond J, checked rationally.
Consequently

    ||P_R-PRN||_sup<=eP:=20M3+24 J^2 8^J/D_J.          (21)

This is where silently replacing P_R by an outgoing DtN term would fail.

### 6.3 Complete product and projection error

The finite computation forms the entire polynomial expression

    dRN=(2/kappa_R)Im[KRN PRN+s2 conj(KRN)LRN],

with both terms, in Acb polynomial arithmetic. It converts this full
polynomial into the derivative-Legendre basis by triangular elimination;
the exactly canceled leading coefficient is removed at each step. The
balls enclose the exact coefficients of that finite polynomial, so this
operation is not an approximate least-squares projection.

Certified finite majorants are

    KN=sum_{l=2}^N l^4 |YN_l|,
    LN=3 sum_{l=2}^N l^5 |YN_l|,
    PN_R=sum_{l=0}^N |(2l+1)i^l j_l'(R)+XN_l h_l'(R)/h_l(a)|.

The first two deliberately bound either radius by the same sum. Expanding
the two differences of products, using (20)-(21) and |s2|<=1, proves

    ||d_R-dRN||_sup<=ec_R,
    ec_R=(2/|kappa_R|)[eK(PN_R+LN)+KN(eP+eL)+eK(eP+eL)]. (22)

From (11), |P_l'|<=l(l+1)/2 and the trivial integration bound by 2,

    |d_{R,l}-dRN_l| <= (2l+1)ec_R/2.                  (23)

This very loose error is added as an Arb radius to the complete finite
coefficient at l=200. The exact two-by-two system (12), including both
radius loads, is then inverted in ball arithmetic. Both determinant and
solution are recorded, rather than inferring a sign from one product term.

### 6.4 Actual certified output and norm implication

FULL_LOAD_FINAL.json and its fresh replay record eta about 5.375*10^(-585),
ec_a about 8.899*10^(-563), and ec_b about 1.506*10^(-562). The complete
coefficient balls have d_a,200 about -1.1092*10^(-193) and d_b,200 about
5.4077*10^(-241), with the tail and arithmetic error radii included. The
forced inner coefficient has real part about 2.25309*10^321; the outgoing
coefficient has imaginary part about 6.39791*10^18. These decimal summaries
are explanatory only; the assertions (14) use the entire balls, without
rounding to floating-point values. The certificate exits zero only after
both strict bounds and every other stated inequality succeed.

The same complete estimates show ||F_a||_sup<10^100 and
||2f_a+2f_a^2/a||_sup<10^100, and certify |kappa_a|<1. Orthogonality implies

    ||Z(a dot)||_normalized_L2
       >=|z_200| sqrt(200*201/401)>=|z_200|>10^320.

Equation (2), |Psi|<=1, and gamma=g-(2f+2f^2/a) then imply

    ||g_a|| >= (||Z||-||F_a||)/|kappa_a|
                        -||2f_a+2f_a^2/a|| >10^319.

Thus (15) follows for every full solution, including any additional
homogeneous sectors: orthogonality prevents them from reducing the required
central coefficient. A finite huge norm is still compatible with smoothness.

## 7. Exact opposing mechanisms and the first unsupported line

### Entire compatible loads can fail central smooth realization

Consider auxiliary data in (3), not claimed to arise from the physical
quadratic product: set the side loads zero and let

    d_a=0, d_b=sum_{l>=8} j_l(b)P_l'.                   (24)

These are real on [-1,1] and entire, by the factorial bound for j_l and the
polynomial bounds on every complex compact set. The l=1 flux condition is
zero on both sides. Formula (12) nevertheless yields

    v_l=1/[1-y_l(b)j_l(a)/(y_l(a)j_l(b))] ->1.

For fixed positive r, j_l(r)=r^l/E_l(1+O(1/l)) and
y_l(r)=-D_l r^(-l-1)(1+O(1/l)). These follow from the integral series and
(18): the normalized j integral is 1+O(r^2/l); (18) gives the magnitude
of y after subtracting j^2. Its negative sign follows by continuity from
small r, since for sufficiently large l the j bound is smaller than the
leading |h| bound uniformly on 0<r<=b, so y cannot vanish there. The ratio
in brackets is q^(2l+1)(1+O(1/l))->0. Hence |c_l h_l(a)| grows at least
factorially for all sufficiently large l. This disproves sufficiency of
entireness plus the low flux condition for arbitrary central loads.

### Finite huge coefficients can still be realized

Conversely, for arbitrary finite central data satisfying the l=1 condition,
(12) and the chosen resonant c1 give a finite outgoing harmonic sum. Choose
the side data zero, and take real gamma from the real part of B via (4).
These are smooth solutions for those data, however large any chosen trace
coefficient is. In particular a degree-200 coefficient exceeding 10^320
is no obstruction by itself. Polynomial truncations of (24) are all
realizable and converge with every derivative, even locally uniformly as
entire functions, to the nonrealizable data (24). The central range in
entire compatible loads is therefore proper and not closed, although its
finite polynomial data are dense. This is an exact mechanism of loss of
regularity, not a proof that the actual physical load lies outside the range.

### Actual high-degree evidence and what it does not prove

The retained finite probes N=64,96,224,448 evaluate the complete quadratic
polynomials before projection. They show stable forced inner log10
magnitudes about 14.85 at l=20, 41.40 at 40, 102.56 at 80, 206.81 at 140,
and 321.35 at 200. Outgoing coefficients in the N=448 probe remain large
through l=400. These probes are diagnostic truncations; only (14)-(15)
have the all-tail certificate proved above.

The first-order asymptotic Y_l~C(-i)^l(b^2/a)^l/(2l-3)!! cannot simply
be squared: central forcing contains products with conjugate phases and
their sums, and then a two-radius subtraction. Even leading exponential
indicators may cancel. The exact l=1 cancellation is opposing evidence
against inferring an obstruction from a nonzero individual term. No
all-l lower bound for the complete central sequence was obtained here.

The first unresolved arrow for this calculation is precisely:

    the exact infinite coefficients (11)-(12) of the actual complete load
      => either rapid decrease (13), or a proved infinite subsequence
         that violates (13).

A proof of either side would settle this fixed tangent's second-order
realization question. The present certificate rules out bounded-acceleration
ansatze below (15), but the original problem has no such bound. Adding one
would change the question and is not done here.

## 8. Primary sources and imported statements

The complete retained first-order proof in PROOF.md is an explicit author
dependency with its computations and tail argument, not an unnamed black
box or a historical verifier label. Its first-order physical interpretation
uses Kirsch, *The domain derivative and two applications in inverse
scattering theory*, Inverse Problems 9 (1993), 81-96,
paper_id=Kirsch1993_IP9_81, theorem_id=Theorem 2.1, arXiv_id=none. The applied
statement is: for a real C2 deformation of a C2 sound-soft obstacle at fixed
k and fixed incident plane, the far-field directional derivative is the
far field of the unique outgoing Helmholtz solution with boundary trace
minus normal velocity times the base total-field normal derivative. The
retained proof explicitly extends this by linearity to the varying smooth
incident field. The complete fixed-domain proof on printed pp.83-87 was
read by the bounded helper from its fresh primary PDF, retained here at
resonance/KIR93.pdf and .txt. Tangential vector-field injectivity is not
imported. This first-order result does not establish second-order solvability.

Primary URL: https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf .
For Sections 2-7 one can simply take the explicit analytic Wp and f from
Section 1; the conditional second-order boundary calculation is a direct
Taylor and Helmholtz computation and needs no imported C2 shape-existence
theorem. Bao-Ma-Lai-Li, arXiv:2501.03719, Dirichlet Theorem 3.3 and acoustic
Section 5.1, were read by the helper as context, not used as existence,
convergence, or convention-changing premises. Hagemann-Hettlich's 2020
electromagnetic second-shape-derivative preprint was inspected for method
comparison; its Maxwell/conductor assumptions do not instantiate this
scalar problem and no theorem from it is imported. Native theorem searches
returned unrelated operators; absence of a retrieved theorem is no evidence
of falsity. All mathematical conclusions above are derived here or in the
fully retained c006 support.

## 9. Combined scoped theorem and original-goal coverage

### Statement

For the exact infinite c006 complex-dipole first-order direction and the
actual interpolation path fixed in Section 1, the full quadratic boundary
equation is (2). Its central dipole compatibility cancels by conserved flux.
Its coupled side sectors admit the complete smooth polar-safe outgoing
solution of Section 4. Its full smooth second-order realization is equivalent
to the single precise rapid-decrease criterion (13), with all nonresonant
coefficients given by (11)-(12). The actual complete load obeys the certified
necessary bounds (14)-(15). Entireness, low flux compatibility, and finite
mode realization alone are insufficient to decide (13), as the exact
opposing constructions show.

### Proof

Sections 1-8 establish every component, with the complete retained support,
new analytic tail bounds, and exact-arithmetic execution artifacts specified
there. No inference from a finite spectrum to (13) has been made.

### Scope and physical transformation

Given the fixed original k,d, choose an orthogonal rotation Q with Qe_z=d
and set y=k Q^T x. Compose all dimensionless fields with y. The physical
plane at epsilon=1 is exactly exp(i k x dot d), with coefficient one.
The physical radii, radial velocities and accelerations are a/k,b/k,
f_R/k,g_R/k; outgoing far fields in the e^(ikr)/r normalization are the
dimensionless far fields evaluated at Q^T hat_x and divided by k. Thus
equality, if ever established, is preserved. The bound on physical radial
acceleration is correspondingly greater than 10^319/k in angular L2.

The base balls are distinct admissible nested obstacles for the auxiliary
incident U0. They have bounded smooth boundaries and connected exteriors.
Any actual smooth radial graph path with finite derivatives remains
admissible and strictly nested for sufficiently small epsilon; this fact
does not guarantee that the needed path exists. There is no physical
single-plane equal-data pair here. Even a solution of (13) supplies only
a second-order boundary jet, requiring subsequent nonlinear persistence
and continuation to epsilon=1 with admissibility. A failure of (13) would
exclude only this fixed tangent, not unrestricted uniqueness alternative A.
Neither alternative A nor B of the exact original problem is proved.



---

# Support C: complete bounded-helper smooth-kernel and quadratic proof

# All smooth homogeneous tangents and their quadratic invariance

RH_MODE=RETHLAS_ONLY. Author-side supporting derivation, with inherited requested
gpt-6-astra / ultra and effective backend UNVERIFIED. No native verifier was
called. All older result namespaces are frozen. Only the current helper
directory and current append-only native memory are written.

## Scope and dependencies

This paper concerns the auxiliary complex-dipole base and the literal incident
interpolation specified below. It does not prove fixed-plane uniqueness or
produce a fixed-plane equal-data pair. Its two numerical/analytic operator
dependencies are explicit and owned by the root:

* **KERNEL-INVERSE:** For every integer p>=0 the operator H_p in (8) below is
  injective on bounded sequences on its two parity classes. Its denominators
  e_j are nonzero. The current root source is
  `../certify_homogeneous_family.py`; its output is
  `../HOMOGENEOUS_FAMILY.json`. The complete infinite-tail argument must
  accompany these finite records; the JSON alone is not this premise.
* **RADIAL-NONRESONANCE:**
  j_l(a)y_l(b)-j_l(b)y_l(a) is nonzero for l=2,...,7. The same root certificate
  supplies these interval assertions. The elementary argument below covers
  every l>=8.

For the stronger full quadratic solvability equivalence we also use the
quantitative part of the root operator argument, **REGULAR-RANGE**: for p=0,
H_0 has a bounded inverse on l-infinity, |e_j| has a positive geometric lower
bound, and the absolute row sum of H_0-I is bounded by
30j Hstar_(j-2), where
Hstar_l=8^(2l+1)/[(2l-1)!!(2l+1)!!], for all sufficiently large j.
These hypotheses are stated rather than independently recomputed here.
The root reports full inverse bounds <2000 for p<=125 and <2 for p>=126.
Those numerical constants are unnecessary for the kernel-exhaustion proof.

The complete current input, the complete staged radial exploration, the
complete audit mathematical report and next-input note, and the complete
staged M78 CORE_PROOF.md were read. The root's fresh finite certificate
source was read, but this helper did not rerun its certificate or any full
load computation. Thus the statements below are complete analytic
implications of identified author dependencies, not an independent final audit.

## 1. Setup and meaning of the kernel

Use k=1, d=e_z, t=theta_z, Psi=theta_x+i theta_y and M=1-t^2=|Psi|^2.
Let a in (4.493,4.494) and b in (7.725,7.726) be the first two positive
zeros of j_1; set kappa_R=j_1'(R), R=a,b. These are real nonzero numbers.
The spherical Hankel convention is h_l=j_l+i y_l. In particular

    h_1(R)=i y_1(R),  kappa_R y_1(R)=-1/R^2.             (1)

The second identity follows from j_1 y_1'-j_1' y_1=1/R^2.

Consider a complex Helmholtz field H, smooth on r>=a, outgoing at infinity,
and satisfying the two complete trace equations

    H(R,theta)=-kappa_R Psi(theta) h_R(theta),
    h_a,h_b real and C-infinity on S^2.                 (2)

Here h_R denotes a real boundary speed; h_l without subscript R denotes a
spherical Hankel function. No restriction on the azimuthal content of H or
the speeds is imposed. Both real and imaginary parts of H are included;
the kernel is a real vector space, not a complex vector space.

The conclusion proved in Sections 2-5 is

    H(r,theta)=i beta h_1(r) Psi(theta),
    h_R(theta)=beta y_1(R)/kappa_R,  beta in R.          (3)

All equalities are global in the indicated exterior. A field defined only
on the annulus without the outgoing condition is a different problem.

## 2. Smooth angular coefficients and polar divisibility

### Lemma

For a fixed integer m, let F_m be the mth rotation projection of any smooth
function F on S^2. Put q=|m| and

    T_l,m = Psi^q P_l^(q)(t)       if m>=0,
    T_l,m = conj(Psi)^q P_l^(q)(t) if m<0,   l>=q.

Ordinary polynomial derivatives are intended; no associated-Legendre phase
convention is implicit. Then F_m=sum z_l T_l,m, where z_l decreases faster
than every inverse power of l. Consequently
sum z_l P_l^(q) belongs to C-infinity[-1,1], and the displayed factorization
holds at both poles. For each fixed m, sum |z_l| and every polynomially
weighted coefficient sum are finite.

### Proof

Rotation projection is integration of F over rotations about e_z against
exp(-im alpha); it preserves smoothness and commutes with the spherical
Laplacian. Direct substitution of the Legendre ODE gives
Delta_S T_l,m=-l(l+1)T_l,m. With normalized surface measure dOmega/(4pi),

    ||T_l,m||^2=(l+q)!/[(2l+1)(l-q)!].                 (4)

The underlying one-variable norm identity is
int_(−1)^1 M^q(P_l^(q))^2 dt=2(l+q)!/[(2l+1)(l-q)!].
It follows by q integrations by parts: the boundary terms vanish because
of M^q, and
d^q[M^q P_l^(q)]/dt^q=(-1)^q(l+q)!/(l-q)! P_l.
This last polynomial identity follows by differentiating the Legendre ODE,
or by Rodrigues' formula. The same integration proves orthogonality for
different l. Completeness at fixed m follows because the polynomials
P_l^(q), l>=q, have every successive degree and span all polynomials;
polynomials are dense in the positive weighted L2 space with weight M^q.
Equivalently these are precisely the spherical harmonics in that azimuth.

For l>=max(q,1), integration by parts N times on the closed sphere gives

    |z_l| <= [l(l+1)]^(-N)
             ||Delta_S^N F_m|| / ||T_l,m||.

For fixed q, the reciprocal norm in (4) grows at most polynomially in l.
This proves rapid decrease, with constants allowed to depend on m and N.
There is no assertion of a uniform bound as |m| tends to infinity.

Every fixed polynomial derivative of P_l is bounded on [-1,1] by a fixed
power of l. One elementary proof starts with |P_l|<=1 and repeatedly uses
P_l'=sum_(j<l,l-j odd)(2j+1)P_j. Hence the derivative series
sum z_l P_l^(q+s) converges uniformly for each s>=0. Its sum is C-infinity
on the closed interval. Multiplication by Psi^q or its conjugate gives a
globally smooth spherical function and agrees with F_m in L2, hence
everywhere. This also proves the asserted factorization at the poles,
without division there. The q=0,l=0 coefficient is a harmless finite term.

### Consequence for outgoing fields

Apply the lemma to H(a). Projection of the Helmholtz equation onto each
T_l,m gives the radial spherical Bessel ODE. Its outgoing solution is a
multiple of h_l. Since j_l and y_l cannot vanish simultaneously, h_l(a)
is nonzero, and the coefficient at radius R is

    tau_l(R) z_l,  tau_l(R)=h_l(R)/h_l(a).

This follows mode by mode and does not interchange a series with a limit
at infinity. In particular write tau_l=tau_l(b). The elementary positive
Hankel-square formula gives |tau_l|<=1 for b>a. Only this bound, or any
fixed polynomial bound, is needed for the residual limit below.

## 3. Exhaustion by the pairs (-p,p+2)

Away from the poles, equation (2) is equivalent to the reality of H/Psi,
since kappa_R is real. Multiplication by Psi shifts every azimuth by one.
Complex conjugation negates an azimuth. Thus the resulting involution on
the azimuths of H is

    m -> 2-m.

Its unique fixed point is m=1. Every other orbit is exactly
{-p,p+2} for one p>=0: take the lesser member m<=0 and p=-m.
This includes (0,2), (-1,3), and every arbitrarily high azimuth.

Fix p. By Section 2 write its two traces as

    H_(-p)(R)=conj(Psi)^p A_R(t),
    H_(p+2)(R)=Psi^(p+2) C_R(t),
    A_R,C_R in C-infinity[-1,1].

Fourier uniqueness in phi applied at -1<t<1 gives exactly

    A_R=M conj(C_R).                                   (5)

Indeed the two coefficients of H/Psi are
(sin(theta))^(p-1) A_R and
(sin(theta))^(p+1) C_R. Equality to their conjugates yields (5).
Continuity extends (5) to the endpoints, including the case p=0, where
the first displayed factor before cancellation is singular. Formula (5)
is the nonsingular statement. It implies

    H_(-p)+H_(p+2)
      =Psi[conj(Psi)^(p+1) conj(C_R)+Psi^(p+1) C_R],

so this pair has the required smooth real quotient even at the poles.
The central mode has the form H_1(R)=Psi B_R(t) and satisfies
B_R real on the entire closed interval.

No smooth trace or speed can contain an additional contribution supported
only at the two poles: it vanishes on a dense open set and hence everywhere.
It is unnecessary to prove a uniform-in-p inverse estimate or to reconstruct
an arbitrary infinite collection of pairs. Each projection of the given
smooth field is treated separately and then Fourier uniqueness is used.

## 4. Exact fixed-p reduction to the root's operator

### Angular identity

For l>=p+2,

    M P_l^(p+2)=-(l-p)(l-p-1)P_l^(p)
       +2(p+1)sum_(p<=j<l,j=l mod2)(2j+1)P_j^(p).      (6)

For a direct all-degree proof, differentiate p times the identity
tP_l'=lP_l+sum_(j<l,j=l mod2)(2j+1)P_j. This gives
tP_l^(p+1)=(l-p)P_l^(p)+sum_(j<l,j=l mod2)(2j+1)P_j^(p).
Differentiate the Legendre ODE p times to obtain
M P_l^(p+2)=2(p+1)tP_l^(p+1)-[l(l+1)-p(p+1)]P_l^(p).
Substitution yields (6), including its diagonal coefficient. Terms j<p
vanish identically. The initial identity follows by the telescoping
Legendre derivative identity and the three-term multiplication recurrence.

Let B_p be the real matrix in (6). Expand the inner traces as

    A_a=sum_(l>=p) x_l P_l^(p),
    C_a=sum_(l>=p+2) y_l P_l^(p+2).

The two coefficient sequences are rapidly decreasing by Section 2. Set
y_p=y_(p+1)=0. The traces at b have coefficients tau_l x_l and tau_l y_l.
Equation (5) at a gives x=B_p conj(y); at b it gives
diag(tau)x=B_p diag(conj(tau))conj(y). Conjugating after elimination gives

    [B_p diag(tau)-diag(conj(tau))B_p]y=0.             (7)

All column sums here converge absolutely, including polynomial weights.

Put, for j>=p,

    d_j=(j-p)(j-p-1)/[2(p+1)(2j+1)],
    delta_j=tau_j-conj(tau_j),
    e_j=tau_j-conj(tau_(j-2)),  j>=p+2,
    S_j=sum_(l>=j,l=j mod2)y_l, j>=p+2.

In particular d_p=d_(p+1)=0. Rapid decrease implies S is bounded and
indeed rapidly decreasing. The operator is

    (H_p S)_j=[1+(d_j delta_j+d_(j-2)delta_(j-2))/e_j]S_j
       -d_(j-2)delta_(j-2)S_(j-2)/e_j
       -(1+d_j)delta_j S_(j+2)/e_j, j>=p+2.            (8)

At j=p+2 or p+3 the lower-index coefficient is zero, so no omitted S_p or
S_(p+1) boundary condition is being invented.

For completeness, divide row j of (7) by 2(p+1)(2j+1) and call it L_j:

    L_j=sum_(l>j,l=j mod2)(tau_l-conj(tau_j))y_l
                 -d_j delta_j y_j, j>=p.

Substituting y_j=S_j-S_(j+2), direct subtraction gives

    L_(j-2)-L_j=e_j(H_p S)_j.                          (9)

The coefficient of S_j is e_j+d_j delta_j+d_(j-2)delta_(j-2);
the other two coefficients are those in (8). Thus every solution of the
original trace system gives a bounded solution H_p S=0. KERNEL-INVERSE
implies S=0, hence y=0 and x=0. There is no loss of the two low rows.
Conversely, for rapidly decreasing y, L_j tends to zero along both
parities because tau is bounded. If only the difference equations were
known, they would force the two constant residuals to be zero and recover
rows p and p+1. In the kernel proof they were already part of (7).

Every paired azimuth therefore vanishes. This conclusion uses injectivity
on the exact bounded sequence space supplied by smoothness; it does not
extend a finite matrix computation to an unproved function class.

## 5. The entire m=1 sector

The only remaining trace is

    H(R)=Psi sum_(l>=1)c_l h_l(R)P_l'(t).

Its quotient is real if and only if, writing c_l=u_l+i v_l with real u_l,v_l,

    y_l(R)u_l+j_l(R)v_l=0,  R=a,b.                    (10)

There is no l=0 member: P_0'=0 and |m|<=l. For l=2,...,7 the stated
RADIAL-NONRESONANCE determinant makes (10) invertible, so c_l=0.
For l>=8 a zero determinant would produce a nonzero radial solution w
vanishing at a and b. Multiplying its ODE by conjugate(w), integrating,
and using its zero boundary values gives

    int_a^b [r^2|w'|^2+l(l+1)|w|^2]dr
      =int_a^b r^2|w|^2dr <= b^2 int_a^b |w|^2dr.

But l(l+1)>=72>b^2, since b<7.726. This is impossible. This proves
nonresonance for every remaining central degree, not just finitely many.

At l=1 both j_1(R) vanish and y_1(R) is nonzero by (1). Equations (10)
reduce to u_1=0, with v_1=beta an arbitrary real number. Thus
H=i beta h_1 Psi. Substitution in (2) gives the constant speed in (3)
off the poles, and continuity fixes its value at the poles as well.
This proves the claimed complete classification.

An instructive failed counterexample is H=j_1(r)Psi: it is nonzero and
has zero trace on both spheres, but it is not outgoing. It cannot be added
as a homogeneous scattered derivative for the fixed incident path.
The l=1,m=-1 and l=1,m=0 radial resonances are not additional freedoms:
their azimuths belong respectively to (-1,3) and (0,2), already killed by
the full paired trace equations. Resonance of a radial ODE alone does not
remove the real shape constraint.

## 6. The radial freedom has an exact auxiliary integration

### Lemma

For real eta sufficiently near zero put

    c(eta)=-eta/(eta+i),
    U_eta=[j_1(r)+c(eta)h_1(r)]Psi
         =i/(eta+i)[j_1(r)-eta y_1(r)]Psi.              (11)

Let R_a(eta),R_b(eta) be the real roots near a,b of
j_1(R)-eta y_1(R)=0. These are smooth (in fact analytic) real roots since
kappa_R is nonzero. They remain positive, distinct and ordered for small
eta. The two balls of these radii have exactly the common scattered field
c(eta)h_1 Psi for the same fixed incident U_0=j_1 Psi.

### Proof and second derivative check

The algebraic identity in (11) is exact. The total field vanishes on both
complete spheres, solves Helmholtz in both exteriors, and has the indicated
outgoing scattered part. Thus it is the physical sound-soft total field
for each ball for this incident U_0. Exterior uniqueness can also be seen
directly by spherical expansion and the nonvanishing of h_l on real radii.

Differentiation at eta=0 gives

    c'(0)=i, c''(0)=-2,
    R'_R(0)=y_1(R)/kappa_R,
    R''_R(0)=2y_1(R)^2/[kappa_R^2 R]
                +2y_1(R)y_1'(R)/kappa_R^2.            (12)

For the radius formula, twice differentiate j_1(R(eta))-eta y_1(R(eta))=0
and use j_1''(R)=-2kappa_R/R. Replacing eta by beta epsilon produces
precisely the homogeneous first derivative in (3), and its scattered
second derivative is -2 beta^2 h_1 Psi. This is an exact integrable kernel
direction for an auxiliary equal-data family, not merely a formal jet.

The incident field in (11) is U_0 for every eta. It is not a plane wave.
There is no claim that combining (11) with another first derivative
integrates the mixed direction, nor any endpoint continuation to the plane.

## 7. Actual interpolation and invariance of the high central load

Take the exact retained first-order solution W_p=p+V with
p=exp(i x_z), U_0=j_1 Psi, and literal incident interpolation
v_epsilon=(1-epsilon)U_0+epsilon p. Then the first total derivative is
W=W_p-U_0. At R=a,b the selected tangent has

    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R,
    partial_r W_p=P_R+Psi^2 L_R,                       (13)

where K_R,L_R,P_R are the complete entire functions of the retained proof.
In particular P_R includes the incident derivative and its residual G_R;
none of these terms is discarded here.

If W_tilde is any other smooth common first derivative for the same literal
incident path and f_tilde its real speeds, their difference has zero
incident derivative and is outgoing. It therefore satisfies (2). Sections
2-5 imply that for one beta in R,

    W_(p,beta)=W_p+i beta h_1 Psi,
    f_(beta,R)=f_R+s_R, s_R=beta y_1(R)/kappa_R.        (14)

This is now an exhaustive statement about all smooth homogeneous tangent
freedoms at this base, not just a restricted azimuthal ansatz.

Use literal radial graphs and Eulerian derivatives

    r_R(epsilon)=R+epsilon f_(beta,R)+epsilon^2 g_(beta,R)/2,
    U_epsilon=U_0+epsilon(W_(p,beta)-U_0)+epsilon^2 Z_beta/2.

At second order the exact trace equation is

    Z_beta=F_beta-kappa_R Psi gamma_beta,
    F_beta=-2f_(beta,R) partial_r W_(p,beta),
    gamma_beta=g_(beta,R)-2f_(beta,R)-2f_(beta,R)^2/R.   (15)

The subtraction -2f is essential for this interpolation. It follows by
twice differentiating the composed trace and using j_1''=-2kappa_R/R.
For every real smooth f, the map g -> gamma in (15) is an affine bijection
on real smooth functions, including at the poles.

Put v_R=i beta h_1'(R). The full difference from beta=0 is

    F_beta-F_0=J_(0,R)+Psi^2 J_(2,R)+Psi J_(1,R),
    J_(0,R)=-2s_R P_R+(2v_R/kappa_R)M conj(K_R),
    J_(2,R)=-2s_R L_R+(2v_R/kappa_R)K_R,
    J_(1,R)=-2s_R v_R.                                (16)

Every term has been retained. The first two functions have azimuths 0,2;
the third is a constant multiple of Psi, hence degree 1 and azimuth 1.
Consequently the azimuth-1 spherical coefficients of F_beta-F_0 vanish
for every l>=2, exactly. In particular the complete high central data
d_(R,l), their two-radius differences Delta_l, and the forced outgoing
inner coefficients z_l are independent of beta for every l>=2. This is an
exact angular identity about the full quadratic load, not a truncation or
an asymptotic estimate.

## 8. The stronger full quadratic solvability equivalence

### A paired entire-load fact

Under REGULAR-RANGE, for any two entire functions E_a,E_b there is a common
smooth outgoing field Z_side=A+Psi^2 C satisfying

    A_R-M conj(C_R)=E_R, R=a,b,                       (17)

with A_R,C_R entire in t. Here is the complete regularity implication,
separate from the root's inverse certificate. Let E_(R,j) be its P_j
coefficients; entireness makes them decrease faster than every geometric
sequence. Indeed approximate by a Taylor polynomial on [-1,1] with
arbitrarily prescribed geometric rate, and use Legendre orthogonality to
bound coefficient j by a polynomial factor times the approximation error.

The inner equations are x=E_a+B_0 conj(y) and, after elimination,

    [B_0 diag(tau)-diag(conj(tau))B_0]y
      =diag(conj(tau))conj(E_a)-conj(E_b)=T.

Divide row j by 2(2j+1), put R_j=T_j/[2(2j+1)], and use the same subtraction
as (9). The tail system is H_0 S=q with q_j=(R_(j-2)-R_j)/e_j.
The boundedness of tau and geometric upper bound for 1/|e_j| preserve the
supergeometric decrease of q. The bounded inverse supplies a bounded S.
In every sufficiently high row,

    |S_j| <= |q_j|+30j Hstar_(j-2)||S||_infinity.

Since Hstar also decreases faster than every geometric sequence, S does
too. Hence y_j=S_j-S_(j+2) and x=E_a+B_0 conj(y) do as well. The original
row residuals tend to zero on both parities; (9) recovers every row,
including j=0,1. The resulting polynomial series are entire in t, and
their outgoing spherical Poisson solutions are smooth up to the inner
sphere. Thus (17) follows with its full endpoint divisibility. This proof
uses the whole tail estimate, not bounded invertibility alone as an
unsupported smoothing theorem.

Here the outgoing reconstruction can be justified directly. The positive
Hankel-square formula implies |h_l(R)/h_l(a)|<=1 for R>=a and
|h_(l-1)(R)|<=|h_l(R)|. The recurrence
h_l'=h_(l-1)-(l+1)h_l/R therefore bounds every fixed radial derivative
of h_l(R)/h_l(a) by a fixed polynomial in l on a compact radial interval;
iteration uses only the same recurrence and R>=a>0. Angular derivatives
have the same polynomial property. Rapid inner coefficients give smooth
convergence up to a. To justify outgoing behavior separately, use the
terminating formula

    r exp(-ir)h_l(r)=(-i)^(l+1)
       sum_(s=0)^l i^s (l+s)!/[s!(l-s)!(2r)^s].

For fixed r0>a the absolute sum is at most
exp(2r0)(2l-1)!! r0^(-l): relative to the s=l term, the s=l-q term is
at most (2r0)^q/q!. Since |h_l(a)|>=(2l-1)!!a^(-l-1), the normalized
outgoing series and its Sommerfeld derivative are dominated for r>=r0
by a constant times a polynomial in l times (a/r0)^l times the inner
coefficient. Dominated convergence proves the radiation condition and
the far-field expansion. Thus no unproved interchange at infinity is
hidden in the word reconstruction.

### Proposition

For every real beta, a smooth outgoing Z and real smooth g_a,g_b solve the
full second-order equation (15) for the selected beta=0 tangent if and
only if such a solution exists for the beta tangent. This concerns formal
second-order boundary jets for the fixed literal incident interpolation.

### Proof

For (16) take the entire paired load

    E_R=J_(0,R)-M conj(J_(2,R)).

The preceding fact gives a common outgoing Z_side=A+Psi^2 C with (17).
Set Eplus_R=C_R-J_(2,R). Then
A_R-J_(0,R)=M conj(Eplus_R), so

    Z_side-[J_(0,R)+Psi^2 J_(2,R)]
      =Psi[conj(Psi)conj(Eplus_R)+Psi Eplus_R].

It is a smooth real multiple of Psi, globally. It can therefore be
absorbed into a real smooth correction of gamma in (15).

For the central term note that
v_R=-beta y_1'(R)+i beta kappa_R and s_R is real. Thus

    Im J_(1,R)=-2 beta^2 y_1(R).

The common outgoing field Z_c=-2 beta^2 h_1 Psi has exactly this imaginary
coefficient at both radii. Moreover its residual coefficient is real:

    [-2 beta^2 h_1(R)]-J_(1,R)
      =-2 beta^2 y_1(R)y_1'(R)/kappa_R.

This too is absorbed by a real constant correction of gamma. In particular
the required change in the real coefficient c_1 of h_1 Psi is
-2 beta^2; it agrees with the independently integrable family (11).

Explicitly the gamma correction is

    delta_gamma_R= -[conj(Psi)conj(Eplus_R)+Psi Eplus_R]/kappa_R
                     +2 beta^2 y_1(R)y_1'(R)/kappa_R^2.

Then Delta Z=Z_side+Z_c satisfies
Delta Z=(F_beta-F_0)-kappa_R Psi delta_gamma_R at both spheres.
Adding this pair to any beta=0 solution gives a beta solution. Subtracting
it gives the converse. Finally convert gamma to g by the bijection (15).
There is no division by Psi and no failure of smoothness at either pole.

## 9. Excluded freedoms and exact limits

Tangential velocities of a boundary parametrization contribute no first
shape trace at a zero surface: the tangential derivative of the zero trace
of U_0 is zero. They are coordinate changes. For a sufficiently small
smooth perturbation of either sphere, the surface can be written as a
radial graph by transversality of the rays; changing the parametrization
changes the representation of its acceleration but is already covered by
allowing arbitrary real smooth g in (15). Tangential coordinates do not
provide additional outgoing homogeneous fields.

The difference of two derivatives for the stated incident path is outgoing
because their incident derivatives are the same p-U_0. Adding an entire
Helmholtz wave, rotating the dipole incident density, changing its amplitude,
or allowing a second incident derivative changes the problem. A nonlinear
reparametrization of epsilon also changes the literal interpolation at
second order unless its second derivative vanishes; it is not an omitted
freedom in (15). A translation of both obstacles with the incident field
held fixed must satisfy (2) and is covered by the classification; translating
the incident U_0 simultaneously is a different incident path.

The helper's analytic classification has no remaining unproved implication
once KERNEL-INVERSE and RADIAL-NONRESONANCE are supplied. The full quadratic
equivalence also requires REGULAR-RANGE, explicitly isolated above. This
helper is not the root's fresh verification of those dependencies.

For the original research lane, the first open arrow remains exactly the
actual complete high central sequence -> either rapid decrease of z_l or
a proved infinite subsequence violating that condition. The present result
makes that criterion invariant under every smooth first-order homogeneous
freedom at this auxiliary base. It does not decide the criterion. The
exact auxiliary family (11) also does not contain the prescribed plane
wave, and a formal second-order jet alone would not supply a nonlinear
continuation to epsilon=1. Neither original alternative is proved here.

## 10. Sources, computation, and reproducibility

The derivations of the Fourier pairing, coefficient estimates, angular
identity, recurrence subtraction, quadratic difference, and exact radial
family are included above. The native theorem search returned generic
spherical-harmonic definitions (including arXiv:0907.2099, Definition A.1)
and unrelated results; none is imported as a theorem. Primary DLMF pages
https://dlmf.nist.gov/14.30 and https://dlmf.nist.gov/14.17 were consulted
for normalization only. The relevant context is integer l>=|m| on S^2,
with Ferrers associated Legendre functions; our explicit derivative basis
removes the optional (-1)^m convention. Formula (4) is derived here.
No unread paper proof is an existence or regularity premise.

The root's Hankel conventions and quantitative tail argument are the
identified retained/current operator dependencies. The elementary identity
used for |tau_l|<=1 is, for integer l>=0 and real r>0,

    |h_l(r)|^2=sum_(s=0)^l
      [(2s)!(l+s)!/(2^(2s)(s!)^2(l-s)!)]r^(-2s-2).

Its terms are positive and decrease with r. It follows by multiplying the
terminating Hankel polynomial by its conjugate; it is also DLMF 10.49.18,
paper_id=NIST_DLMF_Ch10, theorem_id=10.49.18, arXiv_id=none, primary URL
https://dlmf.nist.gov/10.49.E18. The complete retained proof read for this
task states this formula in precisely this real-integer setting.

`check_algebra.py` uses only Python standard-library exact rational
arithmetic. It checks finite instances of (6), (9), (11)-(12), and (16),
including low rows and all indicated polar factors. These are regression
tests of the formulas, not substitutes for the all-degree arguments or
for the root's inverse and infinite-range proofs. Execute with the allowed
installed interpreter, -B, and a new simple output filename in this helper
directory; the script refuses to overwrite an existing result. Its raw
stdout and exact JSON are retained here. No old script is executed.



---

# New computational support: certify_homogeneous_family.py

```python
"""Finite certificates for EVERY remaining low azimuthal tangent pair.
Analytic all-p/all-j tail bounds are in the accompanying proof.
No native proof verifier is called. Outputs always stay in this namespace.
"""
from pathlib import Path
import argparse,json,hashlib,time
from math import prod
from flint import arb,acb,acb_mat,fmpq,ctx
parser=argparse.ArgumentParser(); parser.add_argument('--output',default='HOMOGENEOUS_FAMILY.json'); args=parser.parse_args()
out=Path(__file__).resolve().parent
if Path(args.output).name!=args.output: raise ValueError('Simple output name required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
source=Path('data/relay001/continuation_013_central_range.refs/c006/complex_dipole_certificate.json')
old=json.loads(source.read_text()); ctx.prec=768; started=time.time()
def root(key):
    lo=fmpq(old[key]['left']); hi=fmpq(old[key]['right'])
    return arb(arb((lo+hi)/2),arb((hi-lo)/2))
a,b=root('root_a'),root('root_b')
def hankel(z,n):
    s,c=z.sin(),z.cos()
    hh=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n): hh.append((2*l+1)*hh[-1]/z-hh[-2])
    return hh
ha,hb=hankel(a,132),hankel(b,132)
tau=[hb[j]/ha[j] for j in range(133)]
delta=[v-v.conjugate() for v in tau]
e=[None,None]+[tau[j]-tau[j-2].conjugate() for j in range(2,133)]
assert all(not e[j].contains(0) for j in range(2,130))
records=[]; rows=0; blockcount=0
for p in range(126):
    def d(j): return fmpq((j-p)*(j-p-1),2*(p+1)*(2*j+1))
    blocks=[]
    for first in [p+2,p+3]:
        inds=list(range(first,130,2)); n=len(inds)
        H=acb_mat(n,n)
        for row,j in enumerate(inds):
            H[row,row]=1+(arb(d(j))*delta[j]+arb(d(j-2))*delta[j-2])/e[j]
            if row: H[row,row-1]=-arb(d(j-2))*delta[j-2]/e[j]
            if row+1<n: H[row,row+1]=-(1+arb(d(j)))*delta[j]/e[j]
        inv=H.inv(); bounds=[]
        for row in range(n):
            bound=sum((abs(inv[row,col]) for col in range(n)),arb(0))
            assert bound<1000, (p,first,row,str(bound))
            bounds.append(bound.str(32))
        blocks.append({'first':first,'last':inds[-1],'dimension':n,'all_inverse_row_sum_bounds':bounds})
        rows+=n; blockcount+=1
    records.append({'p':p,'azimuth_pair':[-p,p+2],'blocks':blocks})
def Hstar(l):
    D=prod(range(1,2*l,2)); return fmpq(8**(2*l+1),D*D*(2*l+1))
finite_tail=30*130*Hstar(128)
all_high_p=30*128*Hstar(126)
assert finite_tail<fmpq(1,10**200)
assert all_high_p<fmpq(1,10**190)
assert 15*(1+fmpq(128,4))*Hstar(128)<finite_tail
assert 15*(1+fmpq(129,4))*Hstar(129)<finite_tail
assert 1000*finite_tail<fmpq(1,2)
# Radial nonresonance checks for the unpaired m=1 sector.
nonres=[]
for l in [0,2,3,4,5,6,7]:
    D=ha[l].real*hb[l].imag-hb[l].real*ha[l].imag
    assert not D.contains(0)
    nonres.append({'l':l,'annular_determinant':D.str(32)})
assert 72>b*b
result={'scope':'Entire homogeneous smooth physical tangent classification support: finite family plus exact all-tail constants, not fixed-plane uniqueness.',
        'arithmetic':'768-bit Arb/Acb; exact root intervals; exact rational tail checks',
        'root_certificate_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'finite_p_range':[0,125],'finite_blocks':blockcount,'finite_inverse_rows':rows,
        'uniform_finite_inverse_norm_bound':1000,
        'finite_p_full_inverse_bound_after_written_tail_proof':2000,
        'all_p_ge_126_full_inverse_bound_after_written_tail_proof':2,
        'finite_to_infinite_tail_bound':'30*130*Hstar(128)<10^-200',
        'all_high_p_tail_bound':'30*128*Hstar(126)<10^-190',
        'records':records,'unpaired_sector_nonresonant_low_degrees':nonres,
        'assertions_passed':True,'elapsed_seconds':time.time()-started}
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['records','unpaired_sector_nonresonant_low_degrees']},indent=2))
```



---

# New computational support: COMPACT_INVERSE_CERTIFICATE.json

```json
{"description":"Each integer is a strict upper bound for one FULL retained inverse-row ball; no inverse row omitted.","full_certificate_sha256":"b2891ae86fc1b452017421e72bc1f0f7dfbc1be30d32afc7fcc12cac35067f37","inverse_rows":8253,"blocks":252,"finite_p_range":[0,125],"uniform_strict_upper_bound":1000,"records":[{"p":0,"blocks":[{"first":2,"last":128,"strict_integer_upper_bounds":[8,3,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":3,"last":129,"strict_integer_upper_bounds":[4,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":1,"blocks":[{"first":3,"last":129,"strict_integer_upper_bounds":[5,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":4,"last":128,"strict_integer_upper_bounds":[4,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":2,"blocks":[{"first":4,"last":128,"strict_integer_upper_bounds":[4,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":5,"last":129,"strict_integer_upper_bounds":[3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":3,"blocks":[{"first":5,"last":129,"strict_integer_upper_bounds":[3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":6,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":4,"blocks":[{"first":6,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":7,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":5,"blocks":[{"first":7,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":8,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":6,"blocks":[{"first":8,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":9,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":7,"blocks":[{"first":9,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":10,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":8,"blocks":[{"first":10,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":11,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":9,"blocks":[{"first":11,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":12,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":10,"blocks":[{"first":12,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":13,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":11,"blocks":[{"first":13,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":14,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":12,"blocks":[{"first":14,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":15,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":13,"blocks":[{"first":15,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":16,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":14,"blocks":[{"first":16,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":17,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":15,"blocks":[{"first":17,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":18,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":16,"blocks":[{"first":18,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":19,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":17,"blocks":[{"first":19,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":20,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":18,"blocks":[{"first":20,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":21,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":19,"blocks":[{"first":21,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":22,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":20,"blocks":[{"first":22,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":23,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":21,"blocks":[{"first":23,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":24,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":22,"blocks":[{"first":24,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":25,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":23,"blocks":[{"first":25,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":26,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":24,"blocks":[{"first":26,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":27,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":25,"blocks":[{"first":27,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":28,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":26,"blocks":[{"first":28,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":29,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":27,"blocks":[{"first":29,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":30,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":28,"blocks":[{"first":30,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":31,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":29,"blocks":[{"first":31,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":32,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":30,"blocks":[{"first":32,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":33,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":31,"blocks":[{"first":33,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":34,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":32,"blocks":[{"first":34,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":35,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":33,"blocks":[{"first":35,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":36,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":34,"blocks":[{"first":36,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":37,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":35,"blocks":[{"first":37,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":38,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":36,"blocks":[{"first":38,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":39,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":37,"blocks":[{"first":39,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":40,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":38,"blocks":[{"first":40,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":41,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":39,"blocks":[{"first":41,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":42,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":40,"blocks":[{"first":42,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":43,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":41,"blocks":[{"first":43,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":44,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":42,"blocks":[{"first":44,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":45,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":43,"blocks":[{"first":45,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":46,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":44,"blocks":[{"first":46,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":47,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":45,"blocks":[{"first":47,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":48,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":46,"blocks":[{"first":48,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":49,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":47,"blocks":[{"first":49,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":50,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":48,"blocks":[{"first":50,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":51,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":49,"blocks":[{"first":51,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":52,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":50,"blocks":[{"first":52,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":53,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":51,"blocks":[{"first":53,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":54,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":52,"blocks":[{"first":54,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":55,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":53,"blocks":[{"first":55,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":56,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":54,"blocks":[{"first":56,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":57,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":55,"blocks":[{"first":57,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":58,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":56,"blocks":[{"first":58,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":59,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":57,"blocks":[{"first":59,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":60,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":58,"blocks":[{"first":60,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":61,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":59,"blocks":[{"first":61,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":62,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":60,"blocks":[{"first":62,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":63,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":61,"blocks":[{"first":63,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":64,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":62,"blocks":[{"first":64,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":65,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":63,"blocks":[{"first":65,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":66,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":64,"blocks":[{"first":66,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":67,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":65,"blocks":[{"first":67,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":68,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":66,"blocks":[{"first":68,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":69,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":67,"blocks":[{"first":69,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":70,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":68,"blocks":[{"first":70,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":71,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":69,"blocks":[{"first":71,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":72,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":70,"blocks":[{"first":72,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":73,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":71,"blocks":[{"first":73,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":74,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":72,"blocks":[{"first":74,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":75,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":73,"blocks":[{"first":75,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":76,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":74,"blocks":[{"first":76,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":77,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":75,"blocks":[{"first":77,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":78,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":76,"blocks":[{"first":78,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":79,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":77,"blocks":[{"first":79,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":80,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":78,"blocks":[{"first":80,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":81,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":79,"blocks":[{"first":81,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":82,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":80,"blocks":[{"first":82,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":83,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":81,"blocks":[{"first":83,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":84,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":82,"blocks":[{"first":84,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":85,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":83,"blocks":[{"first":85,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":86,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":84,"blocks":[{"first":86,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":87,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":85,"blocks":[{"first":87,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":88,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":86,"blocks":[{"first":88,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":89,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":87,"blocks":[{"first":89,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":90,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":88,"blocks":[{"first":90,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":91,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":89,"blocks":[{"first":91,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":92,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":90,"blocks":[{"first":92,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":93,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":91,"blocks":[{"first":93,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":94,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":92,"blocks":[{"first":94,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":95,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":93,"blocks":[{"first":95,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":96,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":94,"blocks":[{"first":96,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":97,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":95,"blocks":[{"first":97,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":98,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":96,"blocks":[{"first":98,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":99,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":97,"blocks":[{"first":99,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":100,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":98,"blocks":[{"first":100,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":101,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":99,"blocks":[{"first":101,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":102,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":100,"blocks":[{"first":102,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":103,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":101,"blocks":[{"first":103,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":104,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":102,"blocks":[{"first":104,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":105,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":103,"blocks":[{"first":105,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2,2]},{"first":106,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":104,"blocks":[{"first":106,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2]},{"first":107,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2]}]},{"p":105,"blocks":[{"first":107,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2,2]},{"first":108,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2]}]},{"p":106,"blocks":[{"first":108,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2]},{"first":109,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2]}]},{"p":107,"blocks":[{"first":109,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2,2]},{"first":110,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2]}]},{"p":108,"blocks":[{"first":110,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2]},{"first":111,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2]}]},{"p":109,"blocks":[{"first":111,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2,2]},{"first":112,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2]}]},{"p":110,"blocks":[{"first":112,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2]},{"first":113,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2]}]},{"p":111,"blocks":[{"first":113,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2,2]},{"first":114,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2]}]},{"p":112,"blocks":[{"first":114,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2]},{"first":115,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2]}]},{"p":113,"blocks":[{"first":115,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2,2]},{"first":116,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2]}]},{"p":114,"blocks":[{"first":116,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2,2]},{"first":117,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2]}]},{"p":115,"blocks":[{"first":117,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2,2]},{"first":118,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2]}]},{"p":116,"blocks":[{"first":118,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2,2]},{"first":119,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2]}]},{"p":117,"blocks":[{"first":119,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2,2]},{"first":120,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2]}]},{"p":118,"blocks":[{"first":120,"last":128,"strict_integer_upper_bounds":[2,2,2,2,2]},{"first":121,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2]}]},{"p":119,"blocks":[{"first":121,"last":129,"strict_integer_upper_bounds":[2,2,2,2,2]},{"first":122,"last":128,"strict_integer_upper_bounds":[2,2,2,2]}]},{"p":120,"blocks":[{"first":122,"last":128,"strict_integer_upper_bounds":[2,2,2,2]},{"first":123,"last":129,"strict_integer_upper_bounds":[2,2,2,2]}]},{"p":121,"blocks":[{"first":123,"last":129,"strict_integer_upper_bounds":[2,2,2,2]},{"first":124,"last":128,"strict_integer_upper_bounds":[2,2,2]}]},{"p":122,"blocks":[{"first":124,"last":128,"strict_integer_upper_bounds":[2,2,2]},{"first":125,"last":129,"strict_integer_upper_bounds":[2,2,2]}]},{"p":123,"blocks":[{"first":125,"last":129,"strict_integer_upper_bounds":[2,2,2]},{"first":126,"last":128,"strict_integer_upper_bounds":[2,2]}]},{"p":124,"blocks":[{"first":126,"last":128,"strict_integer_upper_bounds":[2,2]},{"first":127,"last":129,"strict_integer_upper_bounds":[2,2]}]},{"p":125,"blocks":[{"first":127,"last":129,"strict_integer_upper_bounds":[2,2]},{"first":128,"last":128,"strict_integer_upper_bounds":[2]}]}],"passed":true}
```



---

# New computational support: replay_and_summarize.py

```python
"""Fresh local exact arithmetic replay and lossless-for-the-bound compression."""
from pathlib import Path
import subprocess,sys,json,hashlib,datetime
from flint import arb,ctx
ctx.prec=256
root=Path.cwd().resolve(); out=Path(__file__).resolve().parent
logs=root/'logs/relay001/continuation_013_central_range'; logs.mkdir(parents=True,exist_ok=True)
dest=out/'REPLAY_REPORT.json'
if dest.exists(): raise FileExistsError(dest)
runs=[]
for stem,argv in [
 ('family',[out/'certify_homogeneous_family.py','--output','HOMOGENEOUS_FAMILY_REPLAY.json']),
 ('algebra_audit',[out/'check_algebra_and_audit.py','--output','ALGEBRA_AND_AUDIT_REPLAY.json']),
 ('first_order_roots',[root/'data/relay001/continuation_013_central_range.refs/c006/certify_complex_dipole.py','--output',out/'FIRST_ORDER_REPLAY.json'])]:
    command=[sys.executable,'-B']+[str(v) for v in argv]
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    cp=subprocess.run(command,capture_output=True,cwd=root)
    for suffix,content in [('stdout',cp.stdout),('stderr',cp.stderr)]:
        target=logs/(stem+'.'+suffix+'.txt')
        if target.exists(): raise FileExistsError(target)
        target.write_bytes(content)
    runs.append({'command':command,'started_utc':started,'exit_code':cp.returncode,'log_stem':stem})
    assert cp.returncode==0
def read(p): return json.loads(p.read_text(encoding='utf-8'))
a=read(out/'HOMOGENEOUS_FAMILY.json'); b=read(out/'HOMOGENEOUS_FAMILY_REPLAY.json')
a.pop('elapsed_seconds'); b.pop('elapsed_seconds'); assert a==b
assert read(out/'ALGEBRA_AND_AUDIT.json')==read(out/'ALGEBRA_AND_AUDIT_REPLAY.json')
oldcert=root/'data/relay001/continuation_013_central_range.refs/c006/complex_dipole_certificate.json'
assert read(out/'FIRST_ORDER_REPLAY.json')==read(oldcert)
summary=[]; count=0
for rec in b['records']:
    blocks=[]
    for block in rec['blocks']:
        uppers=[next(n for n in range(1,1001) if arb(row)<n) for row in block['all_inverse_row_sum_bounds']]
        count+=len(uppers)
        blocks.append({'first':block['first'],'last':block['last'],'strict_integer_upper_bounds':uppers})
    summary.append({'p':rec['p'],'blocks':blocks})
assert count==8253
compact={'description':'Each integer is a strict upper bound for one FULL retained inverse-row ball; no inverse row omitted.',
         'full_certificate_sha256':hashlib.sha256((out/'HOMOGENEOUS_FAMILY_REPLAY.json').read_bytes()).hexdigest(),
         'inverse_rows':count,'blocks':252,'finite_p_range':[0,125],
         'uniform_strict_upper_bound':1000,'records':summary,'passed':True}
(out/'COMPACT_INVERSE_CERTIFICATE.json').write_text(json.dumps(compact,separators=(',',':'))+'\n')
result={'runs':runs,'all_math_fields_equal':True,'all_inverse_rows_read_and_bounded':count,
        'first_order_replay_full_json_equal':True,'native_verifier_invoked':False,'passed':True}
dest.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'runs':len(runs),'all_exit_zero':True,'all_math_fields_equal':True,'all_inverse_rows':count,
                  'compact_bytes':(out/'COMPACT_INVERSE_CERTIFICATE.json').stat().st_size,'native_verifier_invoked':False},indent=2))
```



---

# New computational support: REPLAY_REPORT.json

```json
{
  "runs": [
    {
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_central_range\\certify_homogeneous_family.py",
        "--output",
        "HOMOGENEOUS_FAMILY_REPLAY.json"
      ],
      "started_utc": "2026-09-09T09:35:34.309847+00:00",
      "exit_code": 0,
      "log_stem": "family"
    },
    {
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_central_range\\check_algebra_and_audit.py",
        "--output",
        "ALGEBRA_AND_AUDIT_REPLAY.json"
      ],
      "started_utc": "2026-09-09T09:35:35.692322+00:00",
      "exit_code": 0,
      "log_stem": "algebra_audit"
    },
    {
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\data\\relay001\\continuation_013_central_range.refs\\c006\\certify_complex_dipole.py",
        "--output",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_central_range\\FIRST_ORDER_REPLAY.json"
      ],
      "started_utc": "2026-09-09T09:35:35.928585+00:00",
      "exit_code": 0,
      "log_stem": "first_order_roots"
    }
  ],
  "all_math_fields_equal": true,
  "all_inverse_rows_read_and_bounded": 8253,
  "first_order_replay_full_json_equal": true,
  "native_verifier_invoked": false,
  "passed": true
}
```



---

# New computational support: FIRST_ORDER_REPLAY.json

```json
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}
```



---

# New computational support: check_algebra_and_audit.py

```python
"""Exact polynomial checks and read-only inspection of the entire staged scan.
No new central coefficient scan, old source execution, or native verifier.
"""
from pathlib import Path
from hashlib import sha256
import json,argparse
from flint import fmpq,fmpq_poly,arb,ctx
ctx.prec=256
root=Path.cwd().resolve(); out=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(); parser.add_argument('--output',default='ALGEBRA_AND_AUDIT.json'); args=parser.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Simple output name required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
refs=root/'data/relay001/continuation_013_central_range.refs'
x=fmpq_poly([0,1]); M=fmpq_poly([1,0,-1]); zero=fmpq_poly([])
P=[fmpq_poly([1]),x]
for l in range(1,64): P.append(((2*l+1)*x*P[l]-l*P[l-1])*fmpq(1,l+1))
def der(q,p):
    for _ in range(p): q=q.derivative()
    return q
angular=0
for p in range(16):
    for l in range(p+2,65):
        lhs=M*der(P[l],p+2)
        rhs=-(l-p)*(l-p-1)*der(P[l],p)
        for j in range(p,l):
            if (l-j)%2==0: rhs+=2*(p+1)*(2*j+1)*der(P[j],p)
        assert lhs==rhs
        angular+=1
# Complex polynomials as exact pairs of rational polynomials.
def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def scale(a,q): return (a[0]*q,a[1]*q)
def total(a):
    ans=(zero,zero)
    for v in a: ans=plus(ans,v)
    return ans
comm=0
for n in [3,4,7,12,20]:
    kval=[(fmpq((l+1)*(-1)**l,l+3),fmpq(l-2,2*l+3)) for l in range(n+1)]
    aa=[fmpq(l*l+3,2*l+1) for l in range(n+1)]
    bb=[fmpq(2*l+1,l*l+2) for l in range(n+1)]
    K=total((der(P[l],2)*kval[l][0],der(P[l],2)*kval[l][1]) for l in range(2,n+1))
    def Bcoeff(k):
        return [(-j*(j-1)*k[j][0]+2*(2*j+1)*sum((k[l][0] for l in range(j+2,n+1,2)),fmpq(0)),
                 -j*(j-1)*k[j][1]+2*(2*j+1)*sum((k[l][1] for l in range(j+2,n+1,2)),fmpq(0))) for j in range(n+1)]
    # Zero the nonexistent l=0,1 input coefficients.
    kval[0]=kval[1]=(fmpq(0),fmpq(0))
    B=Bcoeff(kval); Bbar=[(v[0],-v[1]) for v in B]
    lam=[(fmpq_poly([aa[l]]),fmpq_poly([bb[l]])) for l in range(n+1)]
    lam0bar=total(mul(lam[l],(P[l]*Bbar[l][0],P[l]*Bbar[l][1])) for l in range(n+1))
    L=total(mul(lam[l],(der(P[l],2)*kval[l][0],der(P[l],2)*kval[l][1])) for l in range(2,n+1))
    G=total((P[l]*fmpq(l+1,l+2),P[l]*fmpq(2-l,l+3)) for l in range(n+1))
    PR=plus(lam0bar,G)
    raw=plus(mul(K,PR),scale(mul(conj(K),L),M))[1]
    def Cop(k):
        return total((P[j]*2*(2*j+1)*sum(((aa[j]-aa[l])*k[l][0] for l in range(j+2,n+1,2)),fmpq(0)),
                      P[j]*2*(2*j+1)*sum(((aa[j]-aa[l])*k[l][1] for l in range(j+2,n+1,2)),fmpq(0))) for j in range(n+1))
    Cbar=Cop([(v[0],-v[1]) for v in kval])
    beta0bar=total((P[l]*bb[l]*Bbar[l][0],P[l]*bb[l]*Bbar[l][1]) for l in range(n+1))
    beta2=total((der(P[l],2)*bb[l]*kval[l][0],der(P[l],2)*bb[l]*kval[l][1]) for l in range(2,n+1))
    rhs=mul(K,Cbar)[1]+plus(mul(K,beta0bar),scale(mul(conj(K),beta2),M))[0]+mul(K,G)[1]
    assert raw==rhs
    comm+=1
# Reconstruct every staged audit checksum, without following historical paths.
audit=refs/'audit'; hashes=[]
for line in (audit/'CHECKSUMS.sha256').read_text().splitlines():
    if not line.strip() or line.startswith('#'): continue
    digest,rel=line.split(None,1); p=(audit/rel.strip().lstrip('*')).resolve()
    if not p.is_relative_to(audit): raise ValueError('Unsafe staged manifest path')
    actual=sha256(p.read_bytes()).hexdigest()
    assert actual==digest
    hashes.append({'path':rel.strip(),'sha256':actual})
scanfile=audit/'RESCALED_DEFECT_SCAN.json'
data=json.loads(scanfile.read_text()); rows={r['l']:r for r in data['rows']}
assert sorted(rows)==list(range(2,701))
for r in rows.values():
    for name in ['d_a','d_b','defect','regular_coefficient_v','inner_z_log10abs','defect_log10abs','inner_z_real','inner_z_imag']:
        assert arb(r[name]).is_finite()
    assert not arb(r['defect']).contains(0)
ratios=[]
for r in data['ratios']:
    l=r['l']; q=-(2*l+3)*(2*l+5)*arb(rows[l+2]['defect'])/arb(rows[l]['defect'])
    assert (q-arb(r['Q_signed_factorial_ratio'])).contains(0)
    if l%2: assert q>50 and q<100
    ratios.append({'l':l,'Q':q.str(24),'negative':q<0,'absolute_gt_one':abs(q)>1})
assert [r['l'] for r in ratios if r['negative']]==[560]
assert arb(data['tail_error_eta'])<arb('2e-1709')
assert all(arb(v)<arb('8e-1685') for v in data['central_sup_errors'])
result={'exact_general_angular_checks':angular,'exact_full_commutator_checks':comm,
        'audit_manifest_entries_checked':len(hashes),'audit_manifest_entries':hashes,
        'all_staged_scan_rows_read_and_parsed':len(rows),'all_two_step_ratios_reconstructed':len(ratios),
        'negative_Q':[r for r in ratios if r['negative']],
        'all_odd_saved_window_Q_between_50_and_100':True,
        'all_saved_window_abs_Q_gt_one':all(r['absolute_gt_one'] for r in ratios),
        'scan_sha256':sha256(scanfile.read_bytes()).hexdigest(),
        'scope':'Independent algebra and full stored-window inspection; relies on stated analytic bounds for the scan, does not prove an infinite tail.',
        'no_old_script_executed':True,'no_new_central_scan':True,'passed':True}
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='audit_manifest_entries'},indent=2))
```



---

# New computational support: ALGEBRA_AND_AUDIT_REPLAY.json

```json
{
  "exact_general_angular_checks": 888,
  "exact_full_commutator_checks": 5,
  "audit_manifest_entries_checked": 22,
  "audit_manifest_entries": [
    {
      "path": "ANALYTIC_REPORT.md",
      "sha256": "c3b3a1628b5a77b3448b85f22f98c30344248ae4a9a108563c5e23fc57c0537b"
    },
    {
      "path": "analyze_scan.py",
      "sha256": "2a7da37dba9240ce95d15fd2ada87332fb46707368cc05ebb6ad629c296a54cc"
    },
    {
      "path": "C006_MANIFEST.json",
      "sha256": "29bdb31a197c84df2d5e5f7faad72291419698e13fcd50b78cdfb5ab1ceddd6f"
    },
    {
      "path": "DERIVED_FINITE_ENGINE.py",
      "sha256": "f9d89d6dc7305787292b56ab807d5d0686ded6a931be90445e7d01a9b79e5997"
    },
    {
      "path": "NEXT_NATIVE_INPUT.md",
      "sha256": "f067710164607ee36790c70fa4b080f8919af7330395c5c65b013ce57254c1c3"
    },
    {
      "path": "READ_MANIFEST.json",
      "sha256": "f7ab4579c1af5c647405aa5b1d6df8ff3d68d0b38828cb8c03b7f9a973762834"
    },
    {
      "path": "RESCALED_DEFECT_SCAN.json",
      "sha256": "3bc1ff99cbcaf44fde993639bc154171868151967802c5b26c62fa89ea66d55b"
    },
    {
      "path": "SCAN_ANALYSIS.json",
      "sha256": "be94bbbfa776591dc0404949225cb06da7978bb5f3c3cc40e26e88eb8efa0f7d"
    },
    {
      "path": "scan_rescaled_defect.py",
      "sha256": "dd95c448a57a571513813bcb621b0bf08a08112fe5ddd013002243d71b8469cc"
    },
    {
      "path": "SCOPE.json",
      "sha256": "ecc93f2309ad3924e1d2b5f8c1e47ff43c77d9c5978c5b1dbf6304fd1e5d0b5e"
    },
    {
      "path": "seal_packet.py",
      "sha256": "ebae2a61d76efbfe416e5cc9112556f96737b0fab1ae2f253346905d4f09cec3"
    },
    {
      "path": "SEAL_QA.json",
      "sha256": "e2ac52bc13115e92feee7ae655d3ea758ba25d9930ee9bc32e95a2d279a441cf"
    },
    {
      "path": "snapshot/c006/complex_dipole_certificate.json",
      "sha256": "ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436"
    },
    {
      "path": "snapshot/c006/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md",
      "sha256": "7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11"
    },
    {
      "path": "snapshot/c006/HIGHER_ORDER_ASYMPTOTIC_NOTE.md",
      "sha256": "ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3"
    },
    {
      "path": "snapshot/certify_second_order_load.py",
      "sha256": "e1b45d075a15501509f7ce28b9f99c1b085dd417c715c48d32a646b6950a1f85"
    },
    {
      "path": "snapshot/CORE_PROOF.md",
      "sha256": "d2c0db00a1b074fefa178d0e3a435b466a852a4bda418829b24504546188cc54"
    },
    {
      "path": "snapshot/FULL_LOAD_001.json",
      "sha256": "51998eddcda3ba503770c22189d1f37d9bced961d159c5024046e74b6bc334dd"
    },
    {
      "path": "snapshot/probe_second_order.py",
      "sha256": "07656334e05e99d4d767ebe2fcd0bb50c450b7ceacfa3623d42bb03e27bc35d5"
    },
    {
      "path": "snapshot/resonance/PROOF.md",
      "sha256": "8afdf5b8329fbb12ed98fa3a9ee00fb6c050cc7e7c9ed097d3c484b517d65998"
    },
    {
      "path": "snapshot/SOURCES.md",
      "sha256": "1c521af6a330eb9baff485021ae802a88604b361ac7d24b220eb290291bb5f43"
    },
    {
      "path": "snapshot/STATEMENT.md",
      "sha256": "c41ea51076f1ea6470ec06004bb1b3f92e2a29ff11ca18dfc7c9af94e3b5f0df"
    }
  ],
  "all_staged_scan_rows_read_and_parsed": 699,
  "all_two_step_ratios_reconstructed": 599,
  "negative_Q": [
    {
      "l": 560,
      "Q": "[-284.64486512352748104109 +/- 5.98e-21]",
      "negative": true,
      "absolute_gt_one": true
    }
  ],
  "all_odd_saved_window_Q_between_50_and_100": true,
  "all_saved_window_abs_Q_gt_one": true,
  "scan_sha256": "3bc1ff99cbcaf44fde993639bc154171868151967802c5b26c62fa89ea66d55b",
  "scope": "Independent algebra and full stored-window inspection; relies on stated analytic bounds for the scan, does not prove an infinite tail.",
  "no_old_script_executed": true,
  "no_new_central_scan": true,
  "passed": true
}
```



---

# New computational support: kernel_helper/check_algebra.py

```python
"""Exact bounded regression checks; no inverse, verifier, or old output writes."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import argparse
import json


@dataclass(frozen=True)
class Q:
    re: F = F(0)
    im: F = F(0)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q) else Q(F(x))

    def __add__(self, other):
        z = Q.of(other)
        return Q(self.re + z.re, self.im + z.im)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-Q.of(other))

    def __rsub__(self, other):
        return Q.of(other) - self

    def __mul__(self, other):
        z = Q.of(other)
        return Q(self.re*z.re - self.im*z.im,
                 self.re*z.im + self.im*z.re)

    __rmul__ = __mul__

    def conjugate(self):
        return Q(self.re, -self.im)

    def __truediv__(self, other):
        z = Q.of(other)
        den = z.re*z.re + z.im*z.im
        if not den:
            raise ZeroDivisionError
        top = self*z.conjugate()
        return Q(top.re/den, top.im/den)

    def __rtruediv__(self, other):
        return Q.of(other)/self


I = Q(F(0), F(1))


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[j] if j < len(a) else F(0)) +
                 (b[j] if j < len(b) else F(0))
                 for j in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c*x for x in a])


def times_t(a):
    return [F(0)] + list(a)


def deriv(a, n):
    a = list(a)
    for _ in range(n):
        a = trim([j*a[j] for j in range(1, len(a))] or [F(0)])
    return a


def legendre(n):
    ps = [[F(1)], [F(0), F(1)]]
    for l in range(1, n):
        ps.append(scale(add(scale(times_t(ps[-1]), 2*l+1),
                            scale(ps[-2], -l)), F(1, l+1)))
    return ps[:n+1]


def check_angular():
    ps = legendre(45)
    count = 0
    for p in range(17):
        for l in range(p+2, 46):
            high = deriv(ps[l], p+2)
            lhs = add(high, scale(times_t(times_t(high)), -1))
            rhs = scale(deriv(ps[l], p), -(l-p)*(l-p-1))
            for j in range(p, l):
                if (j-l) % 2 == 0:
                    rhs = add(rhs, scale(deriv(ps[j], p),
                                         2*(p+1)*(2*j+1)))
            assert trim(lhs) == trim(rhs), (p, l)
            count += 1
    return count


def check_recurrence():
    count = 0
    # bar(tau) is deliberately an independent rational complex sequence.
    # The subtraction is algebraic and cannot rely on conjugation coincidences.
    N = 48
    tau = [Q(F(2*j+1, j+2), F(j*j+1, 2*j+3)) for j in range(N+1)]
    bt = [Q(F(j+3, 2*j+1), F(-j-2, j+5)) for j in range(N+1)]
    y = [Q(F((-1)**j, j+2), F(2*j+1, j+3)) for j in range(N+1)]
    for p in range(17):
        def yy(j):
            return y[j] if p+2 <= j <= N else Q()

        def S(j):
            return sum((yy(l) for l in range(j, N+1, 2)), Q())

        def d(j):
            return F((j-p)*(j-p-1), 2*(p+1)*(2*j+1))

        def L(j):
            return sum(((tau[l]-bt[j])*yy(l)
                        for l in range(j+2, N+1, 2)), Q()) - \
                d(j)*(tau[j]-bt[j])*yy(j)

        for j in range(p+2, N-1):
            e = tau[j]-bt[j-2]
            delta = tau[j]-bt[j]
            prev = tau[j-2]-bt[j-2]
            rhs = (e+d(j)*delta+d(j-2)*prev)*S(j) - \
                d(j-2)*prev*S(j-2) - (1+d(j))*delta*S(j+2)
            assert L(j-2)-L(j) == rhs, (p, j)
            count += 1
    return count


def check_quadratic():
    count = 0
    for n in range(1, 101):
        # Rational x,y stand for theta_x,theta_y. M=Psi*conj(Psi)
        # is the only algebraic sphere relation needed by the identity.
        psi = Q(F(n, n+3), F(2, n+5))
        M = (psi*psi.conjugate()).re
        kap, y1, yp, beta = F(n+1, n+2), F(-n-2, n+4), F(n+5, n+6), F(n-7, 11)
        K = Q(F(n+1, 5), F(n-3, 7))
        P = Q(F(n-2, 3), F(n+4, 9))
        LL = Q(F(n+5, 8), F(2*n-1, 13))
        f = -(psi*K+psi.conjugate()*K.conjugate())/kap
        assert f.im == 0
        s = beta*y1/kap
        v = I*beta*Q(kap, yp)
        baseQ = P+psi*psi*LL
        raw = -2*(f+s)*(baseQ+v*psi) + 2*f*baseQ
        J0 = -2*s*P+2*v*M*K.conjugate()/kap
        J2 = -2*s*LL+2*v*K/kap
        J1 = -2*s*v
        assert raw == J0+psi*psi*J2+psi*J1
        assert J1.im == -2*beta*beta*y1
        center = -2*beta*beta*I*y1
        residual = center-J1
        assert residual.im == 0
        assert residual.re == -2*beta*beta*y1*yp/kap
        count += 5
    return count


def check_radial_family():
    count = 0
    for n in range(-50, 51):
        eta = F(n, 17)
        j, y = F(n+2, 5), F(3*n+1, 7)
        c = -eta/(eta+I)
        lhs = j+c*(j+I*y)
        rhs = I*(j-eta*y)/(eta+I)
        assert lhs == rhs
        count += 1
    # Differentiation formulas for c at zero.
    cp = -I/(I*I)
    cpp = 2*I/(I*I*I)
    assert cp == I
    assert cpp == Q(F(-2))
    count += 2
    for n in range(1, 101):
        R, kap = F(n+8, 3), F(n+1, n+2)
        y, yp = F(-n-2, n+4), F(n+5, n+6)
        vel = y/kap
        acc = 2*y*y/(kap*kap*R)+2*y*yp/(kap*kap)
        jpp = -2*kap/R
        assert kap*vel-y == 0
        assert kap*acc+jpp*vel*vel-2*yp*vel == 0
        # Constant-incident radial second boundary coefficient.
        Z = -2*I*y
        Wprime = I*Q(kap, yp)
        assert Z+2*vel*Wprime+vel*vel*jpp+kap*acc == Q()
        count += 3
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='EXACT_ALGEBRA.json')
    args = parser.parse_args()
    if Path(args.output).name != args.output:
        raise ValueError('Output must be a simple filename in this directory')
    dest = Path(__file__).resolve().parent/args.output
    if dest.exists():
        raise FileExistsError(dest)
    checks = {'angular_identity': check_angular(),
              'parity_residual_subtraction': check_recurrence(),
              'complete_quadratic_difference': check_quadratic(),
              'exact_auxiliary_radial_family': check_radial_family()}
    result = {'arithmetic': 'Python Fraction and exact Gaussian rationals',
              'checks': checks, 'total_assertions': sum(checks.values()),
              'passed': True,
              'scope': 'Finite algebra regression only; no inverse, asymptotic, or original endpoint certificate.'}
    text = json.dumps(result, indent=2)+'\n'
    dest.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()
```



---

# New computational support: kernel_helper/EXACT_ALGEBRA_V2.json

```json
{
  "arithmetic": "Python Fraction and exact Gaussian rationals",
  "checks": {
    "angular_identity": 612,
    "parity_residual_subtraction": 629,
    "complete_quadratic_difference": 500,
    "exact_auxiliary_radial_family": 403
  },
  "total_assertions": 2144,
  "passed": true,
  "scope": "Finite algebra regression only; no inverse, asymptotic, or original endpoint certificate."
}
```



---

# New computational support: check_global_family.py

```python
"""Auxiliary nonlinear family: certified phase roots, not plane-wave data."""
from pathlib import Path
from flint import arb, acb, fmpq, ctx
import argparse, json
ctx.prec=384
out=Path(__file__).resolve().parent
p=argparse.ArgumentParser(); p.add_argument('--output',default='GLOBAL_FAMILY.json'); args=p.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Simple fresh filename required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
records=[]
for eta_int in [-3,-1,0,1,3]:
    eta=arb(eta_int); radii=[]; root_records=[]
    for n in [1,2]:
        def phase(r): return r-r.atan()-n*arb.pi()+eta.atan()
        lo,hi=fmpq(1),fmpq(12)
        assert phase(arb(lo))<0 and phase(arb(hi))>0
        for _ in range(240):
            mid=(lo+hi)/2; value=phase(arb(mid))
            if value<0: lo=mid
            elif value>0: hi=mid
            else: raise ArithmeticError('Insufficient precision for strict bracket')
        flo,fhi=phase(arb(lo)),phase(arb(hi))
        assert flo<0 and fhi>0
        R=arb(arb((lo+hi)/2),arb((hi-lo)/2))
        assert R>0 and R*R/(1+R*R)>0
        j=R.sin()/R**2-R.cos()/R
        y=-R.cos()/R**2-R.sin()/R
        assert (j-eta*y).contains(0)
        c=-acb(eta)/(acb(eta)+acb(0,1))
        assert (acb(j)+c*acb(j,y)).contains(0)
        radii.append(R)
        root_records.append({'n':n,'left':str(lo),'right':str(hi),
            'left_phase':flo.str(35),'right_phase':fhi.str(35),
            'radius':R.str(65),'boundary_load':(j-eta*y).str(35)})
    assert radii[1]-radii[0]>arb.pi()
    records.append({'eta':eta_int,'roots':root_records,'gap':(radii[1]-radii[0]).str(55)})
report={'arithmetic':'384-bit Arb/Acb, 240 exact-rational bisections per root',
    'root_count':10,'records':records,'passed':True,
    'scope':'Ten rigorous auxiliary root brackets. The all-real-eta proof is the exact monotone phase identity in CORE_PROOF Section 5. The incident is fixed U0, not a plane wave.',
    'native_verifier_invoked':False}
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
```



---

# New computational support: GLOBAL_FAMILY.json

```json
{
  "arithmetic": "384-bit Arb/Acb, 240 exact-rational bisections per root",
  "root_count": 10,
  "records": [
    {
      "eta": -3,
      "roots": [
        {
          "n": 1,
          "left": "159856112484595183440418524846449191213007373605135395072804668373322093/27606985387162255149739023449108101809804435888681546220650096895197184",
          "right": "10230791199014091740186785590172748237632471910728665284659498775892613963/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-4.5451704882370440969062162735439304e-72 +/- 3.93e-108]",
          "right_phase": "[1.5003030358264511084847253839265298e-72 +/- 4.72e-107]",
          "radius": "[5.7904226137972729007756554431467075363616001526853512483716010717 +/- 3.56e-65]",
          "boundary_load": "[+/- 3.07e-72]"
        },
        {
          "n": 2,
          "left": "15887976295571453911393620961469442015198584208996621681678786785789856069/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "right": "992998518473215869462101310091840125949911513062288855104924174111866005/110427941548649020598956093796432407239217743554726184882600387580788736",
          "left_phase": "[-3.1993573683655574518451868741787652e-72 +/- 5.00e-107]",
          "right_phase": "[2.9503689646797809394089746458968514e-72 +/- 7.79e-109]",
          "radius": "[8.9922759090438216086055701668377551483530540712390695851295694565 +/- 1.22e-65]",
          "boundary_load": "[+/- 1.35e-72]"
        }
      ],
      "gap": "[3.201853295246548707829914723691047611991453918553718337 +/- 2.43e-55]"
    },
    {
      "eta": -1,
      "roots": [
        {
          "n": 1,
          "left": "1173120557084798194625417372503418809220512697255689011329575486654221115/220855883097298041197912187592864814478435487109452369765200775161577472",
          "right": "9384964456678385557003338980027350473764101578045512090636603893233768931/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-4.8670677465855701583471528988987083e-72 +/- 3.99e-107]",
          "right_phase": "[1.1456034455062527901016918221971592e-72 +/- 3.66e-107]",
          "radius": "[5.3117016428671724780213772942709756917428313442566674361075618037 +/- 2.86e-65]",
          "boundary_load": "[+/- 1.70e-72]"
        },
        {
          "n": 2,
          "left": "15058092782382823138161109765281797143891077549404320702596871097478823111/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "right": "7529046391191411569080554882640898571945538774702160351298435548739411561/883423532389192164791648750371459257913741948437809479060803100646309888",
          "left_phase": "[-5.1932665399415222947462524328190876e-72 +/- 3.17e-107]",
          "right_phase": "[9.4796288681590325664630925794317106e-73 +/- 1.26e-108]",
          "radius": "[8.5225784860284781258197218894315449175517555516794925485558200845 +/- 4.14e-65]",
          "boundary_load": "[+/- 1.01e-72]"
        }
      ],
      "gap": "[3.210876843161305647798344595160569225808924207422825112 +/- 4.49e-55]"
    },
    {
      "eta": 0,
      "roots": [
        {
          "n": 1,
          "left": "3969583655777030562784052940077373643100795942249374408150678584350728743/883423532389192164791648750371459257913741948437809479060803100646309888",
          "right": "7939167311554061125568105880154747286201591884498748816301357168701457497/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-6.1858081544622545157503345876392927e-73 +/- 4.96e-108]",
          "right_phase": "[5.3134012261520925780822030583712852e-72 +/- 4.15e-107]",
          "radius": "[4.4934094579090641753078809272803220822155838722900408028958239619 +/- 2.70e-65]",
          "boundary_load": "[+/- 1.36e-72]"
        },
        {
          "n": 2,
          "left": "13649338532767209625906718162555826878156872750271912123418288596855187023/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "right": "6824669266383604812953359081277913439078436375135956061709144298427593517/883423532389192164791648750371459257913741948437809479060803100646309888",
          "left_phase": "[-1.2966102613174467444031915914215854e-72 +/- 2.66e-107]",
          "right_phase": "[4.8265680995862905071156750995125395e-72 +/- 3.70e-107]",
          "radius": "[7.7252518369377071641950689330629866263781593046107911866493282167 +/- 2.97e-65]",
          "boundary_load": "[+/- 6.61e-73]"
        }
      ],
      "gap": "[3.231842379028642988887188005782664544162575432320750384 +/- 2.47e-55]"
    },
    {
      "eta": 1,
      "roots": [
        {
          "n": 1,
          "left": "1616796289105571646625949295055363456602400760555847645100828018161260511/441711766194596082395824375185729628956870974218904739530401550323154944",
          "right": "6467185156422286586503797180221453826409603042223390580403312072645042055/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-4.5095416115488703745083069413211378e-72 +/- 2.27e-107]",
          "right_phase": "[1.2838251439924909250590204314629701e-72 +/- 4.10e-107]",
          "radius": "[3.6602970824944974953817609880528429098144001550725644066344125068 +/- 2.67e-65]",
          "boundary_load": "[+/- 2.64e-72]"
        },
        {
          "n": 2,
          "left": "6117861726329974151592436088700538674858935327607041718132099109730416031/883423532389192164791648750371459257913741948437809479060803100646309888",
          "right": "12235723452659948303184872177401077349717870655214083436264198219460832073/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-2.9999626121978779857406422531432274e-72 +/- 1.91e-107]",
          "right_phase": "[3.0986511262551618124917552623307233e-72 +/- 2.53e-107]",
          "radius": "[6.9251740552851275750905130561585122556501043842501556070433893427 +/- 1.09e-65]",
          "boundary_load": "[+/- 8.59e-73]"
        }
      ],
      "gap": "[3.264876972790630079708752068105669345835704229177591200 +/- 4.09e-55]"
    },
    {
      "eta": 3,
      "roots": [
        {
          "n": 1,
          "left": "174285312151367311483542484399801888131300580984633843546640535646275585/55213970774324510299478046898216203619608871777363092441300193790394368",
          "right": "5577129988843753967473359500793660420201618591508282993492497140680818731/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-3.1818713359347702873765366437246095e-73 +/- 3.55e-108]",
          "right_phase": "[5.3397419049054490001451658507440845e-72 +/- 5.00e-107]",
          "radius": "[3.1565437099918399094506951284021492005842383111577366283915858969 +/- 1.15e-65]",
          "boundary_load": "[+/- 6.87e-72]"
        },
        {
          "n": 2,
          "left": "2849548272628399211591541706244599597028345359365798538616834640120362347/441711766194596082395824375185729628956870974218904739530401550323154944",
          "right": "11398193090513596846366166824978398388113381437463194154467338560481449399/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-2.3589083463147001610119486232952148e-72 +/- 2.05e-107]",
          "right_phase": "[3.7207853563651793535960546765128701e-72 +/- 3.31e-107]",
          "radius": "[6.4511486691369479019593411326376305944962881380910665502615775914 +/- 5.04e-66]",
          "boundary_load": "[+/- 2.17e-72]"
        }
      ],
      "gap": "[3.294604959145107992508646004235481393912049826933329922 +/- 1.31e-55]"
    }
  ],
  "passed": true,
  "scope": "Ten rigorous auxiliary root brackets. The all-real-eta proof is the exact monotone phase identity in CORE_PROOF Section 5. The incident is fixed U0, not a plane wave.",
  "native_verifier_invoked": false
}
```



---

# New lead derivation and final combined scoped theorem

# Complete tangent-space test of the central obstruction

RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; effective backend
UNVERIFIED. This is a new author derivation for controller/root verification.
No result of pending M78 or any other verifier is a premise.

## 1. Objects and exact problem at this base

Work in dimensionless k=1,d=e_z coordinates. Let a,b be the roots of
sin r-r cos r in (4.493,4.494) and (7.725,7.726). Put

    Psi=theta_x+i theta_y, t=theta_z, M=1-t^2=|Psi|^2,
    U0=j1(r)Psi, kappa_R=j1'(R), R=a,b,
    h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a),
    delta_l=tau_l-conj(tau_l), e_j=tau_j-conj(tau_{j-2}).

The spherical Bessel functions are real on positive real radii. The roots
are simple and kappa_R y1(R)=-1/R^2. In particular h1(R)=i y1(R).
The complete retained c006 construction fixes the actual infinite particular
first derivative Wp=exp(i x_z)+V, where

    V=sum X_l h_l(r)P_l(t)/h_l(a)
           +Psi^2 sum_{l>=2}Y_l h_l(r)P_l''(t)/h_l(a).

Its exact X,Y and bounded-tail normalization, finite certificate and complete
infinite-tail proof are reproduced in the retained support in PROOF.md. They
are actual mathematical dependencies, not accepted because a verifier is
pending. We have rerun the root-isolation/first-order finite certificate into
this new namespace and compared its full output. Its proof supplies
supergeometric decay, meaning decay faster than every geometric sequence.

Use the full entire functions K_R,L_R,P_R and real speeds

    K_R=sum h_l(R)Y_l P_l''/h_l(a),
    L_R=sum h_l'(R)Y_l P_l''/h_l(a),
    P_R=sum [(2l+1)i^l j_l'(R)+X_l h_l'(R)/h_l(a)]P_l,
    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R.           (1)

P_l means a Legendre polynomial; P_R means the complete radial derivative
function, including the plane term. Bars of entire functions mean Schwarz
reflection Q#(z)=conj(Q(conj z)); on the real interval they are conjugates.

The incident interpolation is literally v_epsilon=(1-epsilon)U0+epsilon plane.
Thus the first total derivative is W=Wp-U0. A homogeneous physical tangent
is any smooth outgoing Helmholtz field H on r>=a with

    H(R,theta)=-kappa_R Psi(theta) h_R(theta),
    h_a,h_b real and C-infinity on S2.                 (2)

No angular ansatz is imposed on H or h_R. Here h_R is a speed, whereas h_l
is a Hankel function. The space in (2) is a real vector space. We will prove
that it has exactly one real dimension and then solve the complete quadratic
correction caused by that freedom. This is more than uniqueness within the
c006 two-sector coefficient ansatz.

## 2. Every noncentral azimuth belongs to a controlled pair

For any fixed azimuth m, smooth spherical data have the expansion in

    T_l,m=Psi^q P_l^(q)(t), m>=0,
    T_l,m=conj(Psi)^q P_l^(q)(t), m<0, q=|m|, l>=q.

Ordinary polynomial derivatives are used, with no hidden associated-Legendre
phase. Their squared norms in normalized surface measure dOmega/(4pi) are
(l+q)!/[(2l+1)(l-q)!]. Integration of the Legendre ODE q times by parts
proves this norm and orthogonality. Repeated integration against the spherical
Laplacian, with eigenvalue -l(l+1), proves that the coefficients of a smooth
trace decrease faster than every inverse power of l, for each fixed m.
Every fixed derivative of P_l is polynomially bounded in l, by the telescoping
derivative identity. Hence the coefficient functions after factoring Psi^q
or its conjugate are smooth on [-1,1], including both poles. The complete
argument, norm and completeness proof are in kernel_helper/PROOF.md Section 2,
reproduced in full as support. No bound uniform in m is required here.

Reality of H/Psi away from the poles pairs azimuths m and 2-m. The unique
unpaired azimuth is m=1; every other pair is (-p,p+2) for an integer p>=0.
Write one pair at a radius as

    H_pair=conj(Psi)^p A_R(t)+Psi^(p+2) C_R(t).

The exact smooth real-phase condition is

    A_R=M conj(C_R).                                   (3)

It follows by Fourier coefficient comparison on -1<t<1 and extends by
continuity. Conversely (3) writes H_pair as Psi times
conj(Psi)^(p+1)conj(C_R)+Psi^(p+1)C_R, a globally smooth real function.
This proves the pole condition rather than dividing by Psi there. A smooth
field or speed supported only at the two poles is zero by continuity.

The general polynomial identity is, for every p>=0 and l>=p+2,

    M P_l^(p+2)=-(l-p)(l-p-1)P_l^(p)
           +2(p+1)sum_{p<=j<l, j=l mod2}(2j+1)P_j^(p). (4)

To prove it, differentiate p times the identity
tP_l'=lP_l+sum_{j<l,same parity}(2j+1)P_j, obtained from the Legendre
three-term and telescoping derivative recurrences. It gives
tP_l^(p+1)=(l-p)P_l^(p)+sum(2j+1)P_j^(p). Differentiating the Legendre
ODE p times gives
M P_l^(p+2)=2(p+1)tP_l^(p+1)-[l(l+1)-p(p+1)]P_l^(p).
Substitute the former into the latter. Terms j<p vanish. This proves all
indices, not merely the 888 exact polynomial instances tested in this pass.

Let B_p be the real matrix in (4), and write inner coefficients x_l for A
in P_l^(p) and y_l for C in P_l^(p+2), putting y_p=y_{p+1}=0. These are new
unknowns, distinct from the particular tangent's X,Y. The outgoing radial
ODE makes the outer coefficients tau_l x_l and tau_l y_l. Eliminating x
between the two instances of (3), and conjugating, yields

    [B_p diag(tau)-diag(conj(tau))B_p]y=0.             (5)

Smoothness supplies absolutely summable, rapidly decreasing y_l for each
fixed p. Set S_j=sum_{l>=j,same parity}y_l, j>=p+2, and

    d_j^(p)=(j-p)(j-p-1)/[2(p+1)(2j+1)], j>=p,
    (H_p S)_j=[1+(d_j^(p)delta_j+d_{j-2}^(p)delta_{j-2})/e_j]S_j
       -d_{j-2}^(p)delta_{j-2}S_{j-2}/e_j
       -(1+d_j^(p))delta_j S_{j+2}/e_j.               (6)

The first lower-index terms vanish since d_p^(p)=d_{p+1}^(p)=0. If row j of
(5), divided by 2(p+1)(2j+1), is L_j, direct subtraction gives

    L_{j-2}-L_j=e_j(H_p S)_j,
    L_j=sum_{l>j,same parity}(tau_l-conj(tau_j))y_l
                     -d_j^(p)delta_j y_j.             (7)

This is an exact identity, including j=p+2,p+3. Thus every smooth physical
homogeneous tangent gives a bounded solution H_p S=0. No uniform-in-p
regularity assumption has been inserted. The next section proves the
needed injectivity for EVERY p, not just the earlier p=0,1 cases.

## 3. The new complete all-p inverse certificate and all-index tail

### Quantitative radial support

For integer l>=0 and real r>0 the exact identity is

    |h_l(r)|^2=sum_{s=0}^l
      [(2s)!(l+s)!/(2^(2s)(s!)^2(l-s)!)]r^(-2s-2).    (8)

All coefficients are positive. Comparing with its highest-power term and
bounding the remaining positive terms gives, with D_l=(2l-1)!!,
E_l=(2l+1)!!,

    D_l r^(-l-1)<=|h_l(r)|<=D_l r^(-l-1) exp(r^2/(l+1)).

Also |j_l(r)|<=r^l/E_l, from the elementary integral of
exp(irs)(1-s^2)^l. Define q=a/b in (1/2,3/5) and
Hstar_l=8^(2l+1)/(D_l E_l). The complete retained proof's all-index estimates,
reproduced in PROOF.md, give for j>=128

    |e_j|>q^(j-1)/5,
    |delta_j/e_j|<15 Hstar_j,
    |delta_{j-2}/e_j|<40 Hstar_{j-2},
    Hstar_{l+1}/Hstar_l=64/[(2l+1)(2l+3)].            (9)

For clarity, their bridge uses |tau_j|/|tau_{j-2}|<3/4 from the two Hankel
bounds, and |delta_l|<=8q^(l+1)Hstar_l. The elementary exponential constants
are included in the retained certificate, freshly rerun here. Formula (8)
also proves |tau_l|<=1. No complex-r positivity is assumed.

Source of (8): NIST DLMF, paper_id=NIST_DLMF_Ch10,
theorem_id=10.49.18 with coefficient definition 10.49.17, arXiv_id=none,
https://dlmf.nist.gov/10.49.E18 . It applies to integer spherical order and
real positive radius, with h=j+i y. Multiplication of the terminating
spherical Hankel polynomial by its conjugate also proves the finite identity.
The radial derivative recurrence h_l'=h_{l-1}-(l+1)h_l/r agrees with
https://dlmf.nist.gov/10.51.E2 and is used only in this convention.

### Uniform row bound

For j>=p+2, 0<=d_j^(p)<=j/4: its numerator is at most j(j-1), its denominator
at least 2(2j+1). The same bound applies to d_{j-2} when its index occurs;
the two low values are zero. Equation (9) therefore gives

    ||(H_p-I)_j||_row
      <=15(1+j/2)Hstar_j+20(j-2)Hstar_{j-2}
      <=30j Hstar_{j-2}, j>=max(128,p+2).             (10)

This bound is uniform in p. The ratio in (9) shows jHstar_{j-2} decreases
for j>=128; directly, its next ratio is
((j+1)/j)*64/[(2j-3)(2j-1)]<1.

### All finite exceptions and all remaining azimuths

For p=0,...,125 let F_p={p+2,...,129}, with its two parity blocks, and let
H_p^0 equal those principal blocks on F_p and the identity on omitted indices.
The NEW source certify_homogeneous_family.py evaluates every one of these
252 blocks at the complete exact a,b root boxes, in 768-bit Arb/Acb. It
checks all e_j!=0 for 2<=j<=129 and computes enclosed inverses. Every one
of the 8253 inverse-row absolute sums is strictly less than 1000. The full
balls are in HOMOGENEOUS_FAMILY.json and the equal mathematical replay.

COMPACT_INVERSE_CERTIFICATE.json contains a strict integer upper bound for
each of those SAME 8253 rows, with p and row ordering. It is not a sampled
subset or an estimated maximum. The replay script parses every full row
ball and proves it is strictly below its recorded integer. All row data
and the complete executable computation are retained and hash-bound.

Every omitted row j>=130 in H_p-H_p^0 is bounded by 30*130 Hstar_128 using
(10). The only possible finite-to-tail entries, rows 128 and 129, have
magnitude at most 15(1+j/4)Hstar_j, also below that same number. Exact rational
checks give

    ||H_p-H_p^0||<30*130 Hstar_128<10^-200,
    ||(H_p^0)^-1||<1000,
    ||(H_p^0)^-1(H_p-H_p^0)||<1/2.

The Neumann series on l-infinity gives ||H_p^-1||<2000 for EVERY p<=125.
For EVERY p>=126, the first index is at least 128, so the entire operator
already obeys

    ||H_p-I||<=30*128 Hstar_126<10^-190<1/2.

The last strict bound is checked with exact rational factorials. Thus
||H_p^-1||<2 for all p>=126, without any further finite-p scan. This is the
explicit infinite-azimuth and infinite-degree bridge. A finite family of
matrices alone would not prove it.

Consequently (6) has no nonzero bounded homogeneous solution for any p.
Equation (7) and the actual smooth coefficient bounds prove y=0 and x=0
in (5). Every paired physical azimuth vanishes. This discharges, with
computation AND proof, the KERNEL-INVERSE dependency in the complete helper
proof. Its RADIAL-NONRESONANCE dependency is discharged next.

## 4. Complete kernel classification and the affine tangent line

The remaining m=1 field is Psi sum_{l>=1} c_l h_l(r)P_l'. Reality of its
quotient at a and b is exactly

    y_l(R) Re c_l+j_l(R) Im c_l=0, R=a,b.              (11)

The same fresh family certificate encloses nonzero determinants
j_l(a)y_l(b)-j_l(b)y_l(a) for l=2,...,7 (and l=0 as a harmless extra check).
For l>=8, a zero determinant would give a nonzero radial solution w vanishing
at both endpoints. Its ODE and integration by parts imply

    int_a^b [r^2|w'|^2+l(l+1)|w|^2]dr
      =int_a^b r^2|w|^2dr<=b^2 int_a^b |w|^2dr.

But l(l+1)>=72>b^2. Thus all c_l in (11) vanish except c1=i beta with beta
real. There is no l=0 member in azimuth 1. Substitution and continuity at
the poles prove the full classification

    H=i beta h1(r)Psi,
    h_R=beta y1(R)/kappa_R, beta in R.                 (12)

The two other azimuths of the radial l=1 resonance were already paired and
eliminated; they are not additional real shape freedoms. A nonzero annular
zero-trace field j1 Psi would escape this conclusion if outgoing radiation
were removed, which is why the outgoing hypothesis is essential.

The difference of any two common first derivatives for the same literal
incident interpolation is outgoing and obeys (2). Therefore ALL smooth
physical first-order tangents at these two base balls have

    Wp_beta=Wp+i beta h1 Psi,
    f_beta,R=f_R+s_R, s_R=beta y1(R)/kappa_R.          (13)

This is exhaustive, not a selected ansatz. Tangential reparametrizations of
the boundary change no first normal shape trace. Nearby smooth surfaces can
be written as radial graphs about these spheres; arbitrary real second
radial acceleration is allowed below. Changing the incident field, adding
an entire nonoutgoing wave, or translating the incident together with the
obstacles is not an omitted freedom for this fixed interpolation.

## 5. The surviving freedom is exactly integrable in an auxiliary family

For every real eta set

    c(eta)=-eta/(eta+i),
    U_eta=[j1(r)+c(eta)h1(r)]Psi
          =i/(eta+i)[j1(r)-eta y1(r)]Psi.              (14)

Define F(R)=R-arctan R for R>0, and define R_a(eta),R_b(eta) by

    F(R_a(eta))=pi-arctan eta,
    F(R_b(eta))=2pi-arctan eta.                        (14a)

F maps (0,infinity) bijectively onto (0,infinity), with
F'(R)=R^2/(1+R^2)>0. Both right sides in (14a) are positive for EVERY real
eta, so these radii exist uniquely and are real analytic for all finite eta.
To check the root equation exactly, the numerator of R^2(j1-eta y1) is

    (1+eta R)sin R+(eta-R)cos R
      =sqrt(1+R^2)sqrt(1+eta^2)sin(F(R)+arctan eta).

Thus both complete spherical traces in (14) vanish exactly, and at eta=0
the radii are the specified a,b. The real analytic implicit-function theorem
applies at every finite eta because F'(R)>0. In its
elementary scalar form, this theorem states that a real analytic F(R,eta)
with a zero and nonzero radial derivative has a unique local real analytic
root. Apply it to F(R)-n pi+arctan eta at each point of (14a).

The radii are positive and strictly ordered for every real eta. Indeed
pi=F(R_b)-F(R_a)<R_b-R_a because 0<F'<1, so their gap is uniformly greater
than pi. Each R_n lies between (n-1/2)pi and (n+1)pi. Their balls are distinct
bounded analytic obstacles with connected exteriors for the whole real
parameter line. The
field (14) vanishes on both whole spheres, solves Helmholtz in both exteriors,
and its common scattered part c(eta)h1 Psi is outgoing. Exterior uniqueness
therefore identifies it as the physical solution for BOTH balls and the
SAME fixed Herglotz incident U0. Its singularity at zero lies inside both
obstacles. The algebra and boundary conditions are exact.

The new check_global_family.py also constructs ten strict exact-rational
root brackets in 384-bit Arb, for eta=-3,-1,0,1,3 and n=1,2. Every bracket
has opposite strict phase signs, encloses the zero boundary load and has
certified gap greater than pi. GLOBAL_FAMILY.json and raw stdout retain
all endpoints. These are direct tests of the nonlinear physical mechanism;
the monotonicity and phase identity above prove the statement for every eta.

Differentiating gives

    c'(0)=i, c''(0)=-2,
    R'_R(0)=y1(R)/kappa_R,
    R''_R(0)=2y1(R)^2/(kappa_R^2 R)
                       +2y1(R)y1'(R)/kappa_R^2.       (15)

The last equation follows from two differentiations of the root equation
and j1''(R)=-2kappa_R/R. With eta=beta epsilon, the first derivative is (12)
and the scattered second derivative is -2beta^2 h1 Psi. Thus the surviving
kernel direction is an exact auxiliary deformation, not an artifact of a
linearized equation. It does not move the incident U0 toward a plane wave.

## 6. Exact full quadratic invariance under EVERY tangent freedom

Use literal radial graph and Eulerian conventions

    r_R(epsilon)=R+epsilon f_beta,R+epsilon^2 g_beta,R/2+o(epsilon^2),
    U_epsilon=U0+epsilon(Wp_beta-U0)+epsilon^2 Z_beta/2+o(epsilon^2).

Twice differentiating the composed zero trace gives

    Z_beta=F_beta,R-kappa_R Psi gamma_beta,R,
    F_beta,R=-2f_beta,R partial_r Wp_beta,
    gamma_beta,R=g_beta,R-2f_beta,R-2f_beta,R^2/R.       (16)

All factors of two and the -2f interpolation term follow from
partial_r(Wp_beta-U0)=partial_r Wp_beta-kappa_R Psi and the radial ODE.
For every real smooth f the passage between real smooth g and gamma is a
bijection. It adds no restriction at a pole.

Put v_R=i beta h1'(R)=-beta y1'(R)+i beta kappa_R. Direct expansion of (16)
using the COMPLETE P_R,L_R,K_R from (1) gives

    F_beta-F_0=J0_R+Psi^2 J2_R+Psi J1_R,
    J0_R=-2s_R P_R+(2v_R/kappa_R)M conj(K_R),
    J2_R=-2s_R L_R+(2v_R/kappa_R)K_R,
    J1_R=-2s_R v_R.                                   (17)

The first two coefficients are entire. J1 is constant in t, so its azimuth-1
contribution has only degree l=1. Every central coefficient of F_beta at
l>=2 is consequently unchanged, exactly. No incident residual G, quadratic
product or radius has been discarded.

There is a stronger conclusion than high-mode invariance. For any entire
data E_a,E_b the equation A_R-M conj(C_R)=E_R in outgoing azimuths 0,2 can
be solved completely. To see this, eliminate its inner coefficients as in
(5). Its RHS is diag(conj(tau))conj(E_a)-conj(E_b). The Legendre coefficients
are supergeometric: approximation by Taylor polynomials on [-1,1] with any
geometric rate, followed by orthogonality, proves this with a polynomial
coefficient prefactor. Divide row j by 2(2j+1), and the residual subtraction
(7) gives H_0 S=q with supergeometric q, since 1/e_j has only geometric
growth. The bounded inverse in Section 3 gives a bounded S. Each high row
then gives |S_j|<=|q_j|+30j Hstar_{j-2}||S||, so S,x,y are supergeometric.
The original row residual tends to zero and (7) recovers every low row.
The resulting smooth inner traces have unique outgoing spherical Poisson
solutions; all radial and angular derivatives converge. A,C are entire,
and the relation is global, including both poles. Bounded invertibility
alone was not presumed to give this regularity; the row estimate supplied it.

Apply this to E_R=J0_R-M conj(J2_R). With Z_side=A+Psi^2 C and
Eplus_R=C_R-J2_R, one has

    Z_side-(J0_R+Psi^2 J2_R)
       =Psi[conj(Psi)conj(Eplus_R)+Psi Eplus_R].

This is a smooth real multiple of Psi. For the remaining dipole term,
Im J1_R=-2beta^2 y1(R), and the common outgoing correction
Z_c=-2beta^2 h1 Psi has exactly that imaginary trace coefficient. The
remaining quotient is the real constant -2beta^2 y1(R)y1'(R)/kappa_R.
Thus, setting

    delta_gamma_R=-[conj(Psi)conj(Eplus_R)+Psi Eplus_R]/kappa_R
                        +2beta^2 y1(R)y1'(R)/kappa_R^2,
    Delta Z=Z_side+Z_c,

gives Delta Z=(F_beta-F_0)-kappa_R Psi delta_gamma_R on both spheres.
Adding or subtracting this explicit correction proves

    full smooth second-order solvability for beta
       if and only if full smooth second-order solvability for beta=0. (18)

Conversion to the actual acceleration adds
2s_R+(4s_R f_R+2s_R^2)/R to delta_gamma. Every term is real and smooth.
This completes the full quadratic correction, not just its central projection.
The dipole coefficient change -2beta^2 also agrees with the independent exact
family (14)-(15). These calculations were independently checked by the one
bounded helper, whose complete derivation and 2144 rational checks are retained.
Its first report undercounted 100 assertions; both reports are retained, and
EXACT_ALGEBRA_V2.json records the corrected count. No algebra test failed.
Agreement is supporting evidence; the equations above are the proof.

## 7. Independent check of the commutator and residual scale

The new audit provides mathematical input rather than a verifier verdict.
Here are the direct identities needed to connect it to the invariant problem.
Write lambda_l(R)=h_l'(R)/h_l(R)=alpha_l+i beta_l, where this beta_l is a
radial multiplier and is DISTINCT from the free scalar beta above. The
Wronskian implies beta_l=1/(R^2|h_l(R)|^2)>0. Let alpha_0,beta_0 act on P_l,
and alpha_2,beta_2 on P_l'', with those real symbols. Define

    C_R=alpha_0 M-M alpha_2,
    G_R=sum [-i(2l+1)i^l/(R^2 h_l(R))]P_l,
    P_R=(alpha_0+i beta_0)(M K_R#)+G_R,
    L_R=(alpha_2+i beta_2)K_R.

For the base tangent the complete central load is
d_R=(2/kappa_R)Im[K_R P_R+M K_R# L_R]. Subtracting its reflected alpha
product and retaining every remaining term yields, exactly,

    (kappa_R/2)d_R
      =[K_R C_R(K_R#)-K_R# C_R(K_R)]/(2i)
       +Re[K_R beta_0(M K_R#)+M K_R# beta_2 K_R]
       +Im(K_R G_R).                                  (19)

No approximation is involved. For k_l=h_l(R)Y_l/h_l(a), equation (4) at
p=0 gives

    C_R K_R=2 sum_j(2j+1)
                sum_{l>j,same parity}(alpha_j-alpha_l)k_l P_j. (20)

The diagonal cancels, while j=0,1 remain. The rational projection integral

    Gcal_{n;mj}=(2n+1)/(2n(n+1)) int_{-1}^1 M P_n' P_m'' P_j dt

vanishes unless n<=m+j-1 and n+m+j is odd, by degree, weighted orthogonality
and parity. Thus the alpha term's coefficient is

    (4/kappa_R) sum_{m,l>=2} sum_{j<l,same parity}
       (2j+1)(alpha_j-alpha_l)Im(k_m conj(k_l))Gcal_{n;mj}. (21)

All sums converge absolutely with the required polynomial weights. The
exact finite polynomial tests in ALGEBRA_AND_AUDIT.json independently check
(19) with arbitrary rational real symbols alpha,beta and complex coefficients;
the analytic derivation (19)-(21), not those finite tests, proves all degrees.
Neither diagonal cancellation nor positivity of beta_l is a sign theorem
for the projected whole load. Low beta modes multiplied by high K modes,
the incident G term, and the two-radius subtraction must all be retained.

Expand d_R=sum_{l>=1} d_{R,l}P_l' with
d_{R,l}=(2l+1)/(2l(l+1)) int M d_R P_l' dt. For l>=2 the forced central
outgoing coefficient c_l=u_l+i v_l satisfies

    y_l(R)u_l+j_l(R)v_l=d_{R,l}, R=a,b.

For sufficiently large l, y_l(a)!=0. Put

    r_l=y_l(b)/y_l(a), Delta_l=d_{b,l}-r_l d_{a,l},
    B_l=j_l(b)-r_l j_l(a),
    chi_l=a^(l+1)b^l/(D_l E_l).

Elimination gives

    v_l=Delta_l/B_l,
    z_l:=c_l h_l(a)
      =[j_l(a)/y_l(a)]d_{a,l}
          -[|h_l(a)|^2/(y_l(a)B_l)]Delta_l+i d_{a,l}.  (22)

The fixed-radius bounds and integral series give
j_l(R)=R^l/E_l[1+O(1/l)], y_l(R)=-D_l R^(-l-1)[1+O(1/l)]. The sign of y_l
follows by continuity from small r, since its magnitude stays nonzero on
0<r<=b for large l. Consequently

    chi_l |h_l(a)|^2/(y_l(a)B_l) -> -1.

The other terms in (22) are rapidly decreasing. Multiplication by a sequence
bounded above and away from zero eventually preserves rapid decrease.
Thus, with all quantifiers intact,

    z_l is rapidly decreasing iff Delta_l/chi_l is rapidly decreasing. (23)

The complete M78 proof shows this is equivalent to full second-order
solvability for the beta=0 tangent: the central dipole is compatible by exact
flux and every paired side sector is solvable. Sections 3 and 6 independently
supply the needed paired inverse and its extension. Combining with (18),
(23) is now the criterion for EVERY smooth first-order physical tangent at
this base and this literal incident path.

Define Q_l=-(2l+3)(2l+5)Delta_{l+2}/Delta_l at nonzero terms. Direct factorial
cancellation gives

    |(Delta/chi)_{l+2}|/|(Delta/chi)_l|
         =|Q_l|(2l+1)(2l+3)/(a^2 b^2).               (24)

Therefore the audit's proposed bound |Q_l|>=1 on ONE complete infinite parity
tail, starting nonzero, would exclude rapid decrease. We did not prove that
bound. The stored scan was inspected in its entirety, and all 599 ratios
were recomputed from its outward-rounded complete-load intervals. Q560<0
is confirmed, disproving the proposed even positive-sign cone. All 22 staged
audit hashes match. This inspection neither extends the scan beyond 700 nor
converts its finite odd pattern or post-hoc l^15 fit into an asymptotic theorem.

## 8. Opposing exact test of the proposed analytic stopping criteria

The ordinary generating function sum v_l zeta^l being entire is necessary
for a smooth trace, because |h_l(a)|>=D_l a^(-l-1). It is not sufficient,
and failure of |Q_l|>=1 does not prove smoothness. An explicit simultaneous
countertest is available within general auxiliary central loads.

Set d_a=0 and d_b=sum_{l>=8}chi_l P_l', with side data zero. These functions
are real on [-1,1] and entire, by the two-factorial coefficient bound. The
central dipole compatibility is zero. Here Delta_l=chi_l, so (22) and its
asymptotic show z_l->1 along every sufficiently large degree. The trace is
not smooth. Nevertheless

    v_l=chi_l/B_l=a^(l+1)/D_l[1+O(1/l)],

so sum v_l zeta^l is entire. Also

    Q_l=-a^2 b^2/[(2l+1)(2l+3)] ->0.

This example violates neither of the audit's correctly stated sufficient
implications; it refutes the tempting converses. It is NOT asserted to be
the actual physical quadratic load. It shows why a failed inequality search
or an entire generating function would still leave the exact criterion (23).

Conversely finite polynomial data satisfying the low compatibility always
give finite outgoing harmonic sums, however huge any selected coefficient.
This retained opposing mechanism remains valid after the tangent classification.
The large mode-200 certificate cannot by itself negate smoothness.

## 9. A quantitative consequence valid for all first tangents

The complete retained M78 tail calculation and actual FULL_LOAD_FINAL.json
certify, for the ACTUAL particular load,

    |z_200|>10^320, |c_200|>10^18,
    ||F_0,a||_sup<10^100,
    ||2f_a+2f_a^2/a||_sup<10^100, |kappa_a|<1.         (25)

The controlling source checks every finite solution interval separately;
its degree-448 computation is combined with the complete infinite inverse
and weighted-tail error proof. That ENTIRE proof/support, code and actual
certificate are reproduced in PROOF.md. A pending M78 verdict is not used
to justify (25), nor are the finite probes used in its place.

These bounds imply a new uniform statement with NO bound on the free beta.
Let rho_l(F) denote the coefficient of Psi P_l' in the azimuth-1 trace of F.
For l>=2, equation (17) gives rho_l(F_beta)=rho_l(F_0). Moreover

    rho_l[Psi(2f_beta+2f_beta^2/a)]
      =rho_l[Psi(2f+2f^2/a)].                          (26)

Indeed f has only azimuths -1,+1 and s is constant. The difference of the
shift is 2s+4sf/a+2s^2/a; after multiplication by Psi the constant terms
have only central degree 1 and the sf term has azimuths 0,2. Projecting
(16) therefore gives, for l=200 and EVERY beta,

    kappa_a rho_l(Psi g_beta,a)
       =rho_l(F_0,a)-z_l
                    +kappa_a rho_l[Psi(2f_a+2f_a^2/a)]. (27)

The norm of Psi P_l' is sqrt(l(l+1)/(2l+1))>=1. Cauchy-Schwarz bounds each
of the two remainder coefficients in (27) by 10^100 using (25). Orthogonality
and |Psi|<=1 give

    ||g_beta,a||_normalized_L2
      >=||Psi g_beta,a||_normalized_L2
      >=|rho_200(Psi g_beta,a)|>10^319.                (28)

There is no unjustified uniform bound on F_beta or on the full beta-dependent
shift: those may grow quadratically with beta. Instead their potentially
large added terms vanish in the exact projection (26). This proves the
acceleration lower bound for ANY smooth common first tangent, even if beta
is arbitrarily large. The original class imposes no acceleration bound,
so (28) is not a nonexistence theorem.

## 10. Combined scoped theorem and exact original boundary

### Statement

At the fixed complex-dipole base and the two stated j1-zero spheres, all
smooth homogeneous common outgoing shape tangents form exactly the real
line (12). Every first tangent for the stated incident interpolation is
the affine line (13). The homogeneous line integrates exactly into the
global auxiliary Herglotz equal-data family (14), with separation greater than
pi for every real parameter. For the interpolation, full smooth
second-order boundary solvability is independent of that line parameter,
and is equivalent to rapid decrease of the actual invariant sequence
Delta_l/chi_l. The quantitative necessary bound (28) holds for every such
realization. The commutator and residual-scale identities are exact; the
proposed infinite-tail lower bound and actual generating-function singularity
remain unproved. The auxiliary example in Section 8 demonstrates why their
converses would be invalid.

### Proof

Sections 1-9 give the full argument, including all azimuths, all omitted
angular degrees, low resonances, outgoing uniqueness and pole regularity.
The finite exceptional operator family is certified by complete Arb/Acb
source/data and the all-p/all-index Neumann bounds, not by finite extrapolation.

### Scope limitations and first unproved line

The first open arrow is precisely:

    the ACTUAL complete invariant central residual Delta_l/chi_l
       -> either rapid decrease, or a proved infinite-subsequence failure.

There is no nonradial homogeneous tangent at this base that can repair that
sequence. If an all-tail obstruction is eventually proved, it will exclude
every C2 equal-data interpolation path through THIS base pair with the fixed
incident derivative p-U0; it will not prove unrestricted obstacle uniqueness.
If rapid decrease is proved instead, the resulting second-order boundary jet
will still require nonlinear persistence and continuation to epsilon=1.

The exact family (14) keeps incident U0 throughout and supplies no plane-wave
pair. For the original k,d take an orthogonal rotation Q with Qe_z=d and
y=kQ^T x. Radii, normal velocities and accelerations divide by k; the outgoing
far field becomes F0(Q^T hat_x)/k. At epsilon=1 the interpolation plane has
exactly coefficient one. This transformation preserves equality if established,
but creates none here. The physical version of (28) is greater than
10^319/k in angular normalized L2. No connectivity, symmetry, nesting, size
or spectral restriction has been imposed on the original target; the spheres
are an explicitly auxiliary base for this scoped theorem. Neither original
alternative A nor B is resolved.


# Complete accompanying file: STATEMENT.md

```text
# Complete physical tangent freedom and invariant second-order range

problem_id=relay001/continuation_013_central_range.
RH_MODE=RETHLAS_ONLY; history visibility is the current input, its explicitly
staged references, complete selective retained dependencies, and fresh work.
Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
This is a complete scoped author candidate for controller-owned verification.
The original fixed-plane alternatives A and B remain unresolved.

## Objects and hypotheses

Set k=1,d=e_z temporarily. Let a,b be the unique roots of sin r-r cos r in
(4493/1000,4494/1000) and (7725/1000,7726/1000), respectively. Let
Psi(theta)=theta_x+i theta_y, t=theta_z, M=1-t^2, U0=j1(r)Psi,
kappa_R=j1'(R), h_l=j_l+i y_l. All real and complex spherical functions use
the conventions in CORE_PROOF Section 1 and the reproduced retained proof.

A common homogeneous physical tangent is a smooth outgoing Helmholtz field
H on r>=a with H(R)=-kappa_R Psi h_R for real smooth h_a,h_b on S2.
There is NO angular ansatz on these fields or speeds. A first tangent for
the literal incident path (1-epsilon)U0+epsilon exp(ix_z) is a common smooth
total first derivative W, equal to that incident derivative plus one common
outgoing correction, with W(R)=-kappa_R Psi f_R for real smooth f_R.

The particular tangent Wp and f_R are the actual infinite c006 construction
reproduced in PROOF.md, with W=Wp-U0. Define its full K_R,L_R,P_R as in
CORE_PROOF (1), and

    d_R=(2/kappa_R)Im(K_R P_R+M conj(K_R)L_R),
    d_R=sum_{l>=1}d_{R,l} P_l',
    Delta_l=d_{b,l}-[y_l(b)/y_l(a)]d_{a,l},
    chi_l=a^(l+1)b^l/[(2l-1)!!(2l+1)!!].

The last definition of Delta is needed only for sufficiently large l, where
y_l(a) is nonzero. Rapid decrease means that l^N times the absolute value
is bounded for every nonnegative integer N. No unknown asymptotic or sign
pattern of the actual sequence is a hypothesis of the statements below.

Formal second-order solvability means there exist one smooth outgoing Z on
r>=a and real smooth radial accelerations g_a,g_b satisfying the twice
differentiated zero-trace equations for

    r_R=R+epsilon f_R+epsilon^2 g_R/2,
    U=U0+epsilon W+epsilon^2 Z/2.

It is a boundary jet condition, not a claim of a nonlinear equal-data path.

## Scoped conclusions

1. The entire real space of common homogeneous physical tangents is
   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every smooth
   first tangent is Wp_beta=Wp+i beta h1 Psi and
   f_beta,R=f_R+beta y1(R)/kappa_R. This covers all azimuths and both poles.

2. The surviving line integrates into an exact global auxiliary family.
   For every real eta let c=-eta/(eta+i) and let R_n>0 be the unique root
   R_n-arctan R_n=n*pi-arctan eta, n=1,2. The two balls have identical
   physical scattered field c h1 Psi for the SAME incident U0. Their gap
   is >pi for every eta. At zero the derivatives agree with the homogeneous
   and quadratic formulas. This family does not change the incident to a
   plane wave.

3. For every beta, the full formal smooth second-order problem is solvable
   if and only if it is solvable at beta=0, and if and only if the ACTUAL
   sequence Delta_l/chi_l is rapidly decreasing. The equivalence covers
   the complete quadratic correction, central degree 1 and all paired
   side sectors, including polar regularity.

4. With Lambda_l=h_l'/h_l=alpha_l+i beta_l, beta_l=1/(R^2|h_l|^2),
   C_R=alpha_0 M-M alpha_2, and the COMPLETE incident residual G_R,

       (kappa_R/2)d_R
       =[K_R C_R(K_R#)-K_R# C_R(K_R)]/(2i)
        +Re[K_R beta_0(MK_R#)+M K_R# beta_2 K_R]+Im(K_R G_R).

   The diagonal of C_R cancels exactly; its strictly degree-lowering
   entries and the Gaunt rules are given in CORE_PROOF (20)-(21). Every
   term and both radii are retained. The normalized central equivalence
   is proved by exact elimination and fixed-radius factorial estimates.

5. Every smooth second-order realization, for EVERY real beta with no
   magnitude restriction, has normalized angular L2 inner acceleration
   >10^319. The bound uses the complete retained mode-200 certificate and
   exact projection invariance, not a uniform bound on beta-growing loads.
   Scaling to the original k divides physical radii and accelerations by k.
   There is no acceleration bound in the original obstacle class.

6. The auxiliary entire loads d_a=0,d_b=sum_{l>=8}chi_l P_l' have forced
   z_l=c_l h_l(a) tending to 1, while sum Im(c_l) zeta^l is entire and
   Q_l=-(2l+3)(2l+5)Delta_{l+2}/Delta_l tends to 0. Therefore entireness
   of that generating function is not sufficient for a smooth trace, and
   |Q_l|>=1 is not necessary for nonsmoothness. These are counterexamples
   to converses only, not claims about the actual quadratic load.

## Dependencies and evidence boundary

PROOF.md contains the complete retained M78 statement/proof (including the
controlling first-order and full-load source and certificates), the complete
new helper proof, the new source and complete 8253-row bound certificate,
fresh replay evidence, and the new lead derivation with the combined theorem
last. The all-p result combines 252 finite Acb blocks with an explicit
uniform bound for all p>=126 and all remaining angular indices. The finite
family alone is not its proof. Exact arithmetic tests of polynomial identities
are regression evidence beside the written all-degree proofs.

The submitted M78 request is pending in the current input. Its outcome is
not presumed. No native verifier was invoked in this pass; current user
instructions reserve complete fresh verification for the controller/root.
No verified original blueprint is produced.

## Exact first open arrow and original endpoint

The ACTUAL complete invariant central residual Delta_l/chi_l
-> either rapid decrease or a proved infinite-subsequence failure.

The full stored 2..700 scan cannot settle this. Its Q560<0 disproves an
even positive-sign cone. The odd finite window and fitted exponent15 are
not infinite asymptotics. No sign or lower bound on a single summand of the
commutator replaces control of the whole two-radius residual.

A failure of smooth second-order range here would exclude all C2 paths
through this base with this prescribed incident interpolation. It would
not prove unrestricted uniqueness A. A solvable jet would still need
nonlinear persistence and continuation to epsilon=1 to approach B. The
global auxiliary family keeps incident U0; it is not a fixed-plane pair.
The final section of blueprint.md reproduces the complete exact original
statement, with its original admissibility and quantifiers unchanged.

```


# Complete accompanying file: DERIVATIVE_NOTATION_CLARIFICATION.md

```text
# Explicit controller amendment: actual derivative versus shifted field

Status: preflight correction to the exact M79 statement, before its first
fresh submission. This is not a verifier finding, a silent repair of frozen
author text, or acceptance of the other assertions. The verifier must check
the complete normalized statement, the complete unchanged original proof,
and this explicit amendment together, including whether the original
derivation actually supports the corrected interpretation.

The unchanged original statement has SHA256
`d9c9c77fd751681b104efd222153c696dbc3db00757e20b4a697d5f275df9a95`.
The unchanged complete author proof has SHA256
`0b8d9ab0d12713a46851c03c15f761c480cc333b82074449e88a69ac403b274d`.
Its Objects section correctly defines the actual first total derivative W
to have incident part p-U0, and writes W=Wp-U0. Conclusion 1 nevertheless
calls the shifted field Wp_beta a first tangent. CORE sections 1 and 4 use
the same shorthand. Taken literally with the Objects definition, those
phrases conflict. The separate NORMALIZED_STATEMENT replaces precisely the
Conclusion 1 paragraph; its diff and raw-source binding are preserved.

Throughout the affine classification the consistent definitions are

    v_epsilon=(1-epsilon)U0+epsilon p,
    W_beta=(Wp-U0)+i beta h1 Psi,
    Wp_beta:=W_beta+U0=Wp+i beta h1 Psi,
    f_beta,R=f_R+beta y1(R)/kappa_R.

Here W_beta is the actual total first derivative, with incident derivative
p-U0, whereas Wp_beta has the incident-plus-outgoing form p+outgoing. The
whole prescribed linear incident path is fixed, so v''=0. Specifying only
v' while allowing other second incident derivatives would be a different
problem and is not covered by the normalized theorem.

The affine consequence of the homogeneous classification is elementary
and is supplied explicitly. If W and Wp-U0 are two admissible actual first
derivatives, their difference H is outgoing, and on each radius it equals
-kappa_R Psi times the real difference of their boundary speeds. If the
complete homogeneous theorem in the author proof holds, H=i beta h1 Psi
for one real beta. Since j1(R)=0, i beta h1(R)=-beta y1(R), giving the stated
speed difference. Conversely addition of any such H preserves the incident
derivative, Helmholtz equation, radiation condition and both real-speed
boundary identities. This explanation invokes the full homogeneous
classification as a claim to be checked, not as an unverified premise to
be accepted without reading its complete all-azimuth proof.

The distinction matters in the exterior and in the radial derivative:
U0(R)=0 but partial_r U0(R)=kappa_R Psi. The second expansion must be

    U_epsilon=U0+epsilon (Wp_beta-U0)+epsilon^2 Z_beta/2,
    r_R=R+epsilon f_beta,R+epsilon^2 g_beta,R/2.

Because v''=0, Z_beta is outgoing. Twice differentiating the zero trace gives

    Z_beta(R)+2 f_beta,R partial_r(Wp_beta-U0)(R)
      +g_beta,R kappa_R Psi+f_beta,R^2 j1''(R)Psi=0.

The radial ODE at j1(R)=0 gives j1''(R)=-2 kappa_R/R. Consequently, with

    F_beta=-2 f_beta,R partial_r Wp_beta(R),
    gamma_beta,R=g_beta,R-2 f_beta,R-2 f_beta,R^2/R,

the equation is exactly Z_beta(R)=F_beta-kappa_R Psi gamma_beta,R. These are
the interpolation adjustments retained in CORE section 6 and the complete
M78 proof. No claim based on replacing the actual derivative by Wp_beta
without the -U0 term is submitted for acceptance. The fresh verifier must
check every subsequent F, gamma, side-sector and projected lower-bound
identity under these definitions; this amendment does not assume their
correctness.

All other quantifiers and mathematical claims in the source statement are
preserved. In particular the result is at the specified two-sphere auxiliary
base with its specified linear incident interpolation. The global eta
family uses fixed auxiliary U0; the two balls have matching data at each eta,
but their common coefficient may vary with eta. No original fixed-plane
counterexample, unrestricted uniqueness theorem, actual normalized-residual
asymptotic, nonlinear continuation, or epsilon=1 endpoint is asserted.

The original statement's paragraph about the M78 request being pending is
historical author-input context; the controller has separately completed
M78 verification. Its status does not replace checking the complete M78
argument reproduced inside this new complete proof.

```


# Complete accompanying file: STATEMENT_NORMALIZATION.diff

```text
--- author/STATEMENT.md
+++ controller/NORMALIZED_STATEMENT.md
@@ -48,8 +48,10 @@
 ## Scoped conclusions
 
 1. The entire real space of common homogeneous physical tangents is
-   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every smooth
-   first tangent is Wp_beta=Wp+i beta h1 Psi and
+   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every actual
+   first total derivative for the prescribed linear incident interpolation is
+   W_beta=(Wp-U0)+i beta h1 Psi. Define its shifted representative by
+   Wp_beta:=W_beta+U0=Wp+i beta h1 Psi. The real boundary speeds are
    f_beta,R=f_R+beta y1(R)/kappa_R. This covers all azimuths and both poles.
 
 2. The surviving line integrates into an exact global auxiliary family.

```


# Complete accompanying file: NORMALIZATION_BINDING.json

```text
{
  "source_relative": ".runtime/generation/results/relay001/continuation_013_central_range/STATEMENT.md",
  "source_sha256": "d9c9c77fd751681b104efd222153c696dbc3db00757e20b4a697d5f275df9a95",
  "source_bytes": 6629,
  "normalized_sha256": "580127d1fc574e755092f03f07b98b80b7defe86fa3d8ff822f9bbd7b42d1093",
  "normalized_bytes": 6797,
  "replacement_count": 1,
  "all_other_original_bytes_preserved": true,
  "original_statement_and_complete_proof_modified": false,
  "status": "Explicit controller amendment before first M79 fresh submission; not a verifier verdict or mathematical acceptance."
}

```


# Complete accompanying file: SOURCES.md

```text
# Sources, complete reading and exact use

The complete authoritative input is
data/relay001/continuation_013_central_range.md. Native AGENTS.md and local
skills were read inside the workspace. Only the new namespace was initialized;
the preliminary judgment was saved at 2026-09-09T09:24:49Z before the new
staged audit comparison. Immediate-conclusions, direct-proving,
construct-counterexamples and search-math-results supported this pass.
No global skill or file outside the workspace was read.

## Complete retained mathematical dependencies

The staged m78/PROOF.md was read in full, not inferred from its statement or
pending verifier status. Its 153216 bytes supply the complete retained
first-order construction, radial estimates, resonance/side analysis and
full quadratic load calculation with source and certificates. Its
STATEMENT.md, CORE_PROOF.md, SOURCES.md and full-load support identify the
precise assumptions. That entire proof and statement are reproduced in the
new PROOF.md. The selected c006 complete construction, radial estimates,
asymptotic note, corrected radial V2 obstruction and controlling certificate
source were read where needed. The old radial V1 is retained but superseded.

The c006 exact root and finite first-order certificate was actually rerun
into FIRST_ORDER_REPLAY.json with the full JSON compared. The old mode-200
calculation was not rerun as a fresh verifier or represented as one. Its
complete analytic omitted-tail proof and actual FULL_LOAD_FINAL.json are
retained dependencies of the quantitative acceleration conclusion.

The new audit/ANALYTIC_REPORT.md, NEXT_NATIVE_INPUT.md, entire
scan_rescaled_defect.py, DERIVED_FINITE_ENGINE.py and analyze_scan.py were
read, together with their precise hypotheses and SCAN_ANALYSIS.json.
The entire 699-row numerical object was parsed and every one of its 599
ratios was independently recomputed. All 22 staged audit hashes were checked.
This is complete stored-window inspection, not a rerun of its finite solve
or fresh independent acceptance of every analytic scan dependency.
The complete commutator and normalized residual identities were derived
independently in CORE_PROOF Section 7; the current source tests exact
polynomial cases. Historical absolute paths in DERIVED_FINITE_ENGINE.py
were not followed, and that historical script was not executed.

Both controller/RADIAL_HOMOGENEOUS_TANGENT_EXPLORATION.md and
CENTRAL_ASYMPTOTIC_SEARCH_NOTE.md were read completely. The controller's
radial freedom calculation was treated as new unverified input. This pass
checks it, classifies all other angular sectors, constructs its exact global
auxiliary continuation and proves full quadratic invariance. The controller
did not supply the new exhaustive all-p result.

The one bounded helper's complete PROOF.md was read and incorporated. It
proves the smooth coefficient/pole completeness and quadratic algebra under
explicit root inverse/nonresonance dependencies, now discharged by the new
lead computation and analytic tails. Its final corrected test count is
2144. Both versions and the frozen helper manifest remain unchanged.
This supporting author role is not an independent native proof verifier.

## Public primary grounding and limitations

NIST Digital Library of Mathematical Functions, paper_id=NIST_DLMF_Ch10,
theorem_id=10.49.17-18, arXiv_id=none:
https://dlmf.nist.gov/10.49.E18 . The positive square identity is stated
fully in CORE_PROOF (8), for integer spherical order l>=0 and real r>0,
with h=j+i y. These definitions match the physical real radii. The
terminating polynomial also supplies a direct finite derivation. The
derivative recurrence uses https://dlmf.nist.gov/10.51.E2 in the same
convention. Both primary pages were opened in this pass. Positivity is
not extended to arbitrary complex radius.

The native search_arxiv_theorems query on common Herglotz shape tangents
and nonlinear two-sphere realization returned 1905.08242 Problem 2.1,
2109.15013 Definition 2.4 and 2004.04392 Corollary 4.5. Their retrieved
contexts concern different phaseless/near-field, Maxwell, polyhedral or
nonresonant hypotheses; none was imported. No full paper/proof reading
of these nondependencies is claimed. Absence of a matching hit is not a
mathematical obstruction.

Bao, Ma, Lai, Li, Shape Taylor expansion for wave scattering problems,
paper_id=BaoMaLaiLi2025, arXiv_id=2501.03719:
https://arxiv.org/abs/2501.03719 was revisited as background. No new
external second-order theorem is imported. The literal radial Taylor
calculation is performed directly, and the retained M78 source audit
documents the earlier complete applicable convention/proof comparison.

Kirsch's first shape derivative theorem is used only within the retained
first-order interpretation: paper_id=Kirsch1993_IP9_81,
theorem_id=Theorem 2.1, arXiv_id=none,
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf .
The complete instantiated statement, proof-reading scope and linear
incident extension are reproduced in the retained support. No additional
second-order existence, nonlinear persistence, or arbitrary-vector
injectivity is attributed to that theorem.

The controller's inaccessible MDPI Abel-Fourier page remains a documented
access limitation. No theorem or sign/asymptotic bound was imported from
its snippet. All substantive new mathematical conclusions here come from
the written identities, explicit auxiliary examples and actual certified
operator computation.

## Evidence ownership

No native proof verifier, Archon or Lean build ran in this pass. Root/controller
owns the complete fresh review. The pending M78 request is not a premise.
No statement of effective backend identity is made beyond UNVERIFIED.
Requested model/effort is gpt-6-astra / ultra for both author roles.
The original target, frozen prior namespaces and project control were not
modified. The preservation audit hashes all three old manifests read-only.

```


# Complete accompanying file: FAILURES.md

```text
# Opposing evidence and first unsupported implication

The research choice was made after saving the preliminary judgment and
reading the complete new staged audit and controller corrections. Three
distinct mechanisms were considered: control the complete quadratic
commutator/residual on an infinite parity tail; prove a singularity of the
actual ordinary generating function; classify and exploit all physical
homogeneous tangent freedom. The third was selected and completed at this
base, with the first two criteria also tested adversarially.

1. The proposed positive even sign cone is false at Q560<0 in the saved
   full-load interval data. We parsed every stored row and reconstructed
   every saved ratio. This contradicts the sign cone, not the weaker
   absolute-value sufficient condition.

2. A large finite central coefficient, a finite run of increasing ratios,
   and a post-hoc l^15 envelope do not give an infinite nonsmoothness
   theorem. Finite harmonic sums can have arbitrarily huge coefficients
   and still be smooth. No new window extension was substituted for proof.

3. Entire ordinary generating function -> smooth trace is false for the
   auxiliary exact loads Delta_l=chi_l: v_l has an entire OGF, but z_l->1.
   The same example has Q_l->0, so |Q_l|>=1 is not a necessary obstruction.
   The actual physical quadratic load has not been identified with it.

4. Varying beta cannot repair the actual normalized sequence. The full
   physical kernel, not just an angular ansatz, is the radial line. Its
   complete quadratic addition is realizable and does not change full
   second-order solvability. This removes a freedom loophole but supplies
   no all-tail estimate for the invariant sequence.

5. The exact global eta family has a genuine common outgoing field and
   two complete physical zero walls. It keeps the Herglotz incident U0.
   Therefore its global continuation never supplies the coefficient-one
   plane wave required by alternative B.

6. The alpha commutator diagonal cancels. Its off-diagonal terms, the
   imaginary DtN expression including low-high products, the incident G,
   and both radii remain. Bounding or squaring a first-order asymptotic
   alone does not control the actual residual after these cancellations.

7. Public theorem searches returned nonmatching phaseless, Maxwell,
   polyhedral or nonresonant results. No missing theorem or access failure
   was treated as evidence of impossibility.

The first unsupported implication is exactly the actual invariant
Delta_l/chi_l -> rapid decrease or a proved infinite-subsequence failure.
The new proof reaches a complete reduction over all tangents at this
base; it does not assert either outcome of that implication. No native
verification success or original-endpoint theorem has been fabricated.

One reporting correction is preserved: the helper's first exact-algebra
report said 2044 but omitted 100 counted assertions. The corrected V2
report says 2144; original code/report bytes remain, and no assertion failed.

```


# Complete accompanying file: COMPARISON.md

```text
# Targeted comparison and exact mathematical delta

| Retained or new staged input | Status after this pass |
|---|---|
| c006 supplies a particular two-sector first tangent | Kept with its complete proof. A new all-p operator and smooth Fourier argument classify the entire physical homogeneous tangent space. |
| Controller exhibits i beta h1 Psi but does not prove exhaustion | Checked and strengthened to an exhaustive real one-dimensional kernel, with all poles and angular sectors included. |
| Controller computes no high central change under beta | Strengthened to full smooth second-order solvability equivalence, including an explicit realizable side and central-dipole correction. |
| Radial freedom is infinitesimal | Integrated exactly for fixed U0 into a global real-parameter equal-data family with a proved gap greater than pi. This remains auxiliary. |
| M78 gives a large finite acceleration bound for its particular tangent | Extended to every real beta by exact projection, even when beta is unbounded. The old complete-load certificate is a mathematical dependency, not a pending-verdict assumption. |
| New audit gives a commutator and normalized Delta/chi criterion | Independently rederived, with all terms/radii and Gaunt parity. The criterion now applies to every tangent at this base. |
| New audit gives finite Q560<0 and an odd l15 fit | Every stored coefficient/ratio inspected; the even sign failure retained. No finite-to-infinite promotion. |
| Proposed absolute-Q tail condition and generating-function singularity | Still sufficient but unproved for the actual sequence. New exact auxiliary examples disprove tempting converses. |

The earlier physical fixed-plane mechanisms and frozen passes are not
rewritten or relabeled as current proofs. No new claim of full comparison
or verification of unrelated older routes is made. The allowed complete
retained proofs needed by this particular mechanism were read and are
reproduced; names and summaries alone were not treated as evidence.

The original endpoint is unchanged. An auxiliary exact common zero-wall
family is not a coefficient-one plane-wave example. A future no-go for
every tangent at this base remains local to the prescribed incident path.

Verification delta: none. No fresh native verifier was invoked by this
author, and no anticipated M78 result was adopted. The controller may
verify the complete normalized STATEMENT.md and PROOF.md as a new scoped
candidate after this freeze.

```


# Complete accompanying file: REPRODUCE.md

```text
# Reproducibility and exact computation boundaries

Use the existing installed interpreter only:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

All runs use -B, the existing python-flint 0.7.1 and standard library. No
installation or replacement runtime is required or authorized. Working
directory is the isolated generation workspace. Do not follow historical
absolute paths in staged audit sources or write old namespaces.

## Actual new calculations

- certify_homogeneous_family.py: 768-bit Arb/Acb from exact c006 root
  intervals; all p=0..125, both parity blocks, every inverse row; exact
  rational all-tail constants and low radial determinants. Output
  HOMOGENEOUS_FAMILY.json; fresh replay HOMOGENEOUS_FAMILY_REPLAY.json.
  The uniform infinite-p/degree proof is CORE_PROOF Sections 2-4.
- check_algebra_and_audit.py: 888 exact fmpq polynomial identities, five
  exact full commutator tests, all 22 audit hashes, all 699 finite scan
  entries and 599 recalculated ratios. Output ALGEBRA_AND_AUDIT.json and
  equal fresh replay. No historical finite engine was executed.
- replay_and_summarize.py: captured three actual commands and their raw
  stdout/stderr; reran both sources above and the staged c006 root/finite
  certificate with output directed ONLY to this new namespace. Compared
  all mathematical fields and all root certificate JSON. It parses EVERY
  inverse-row ball and supplies a strict integer bound for every row in
  COMPACT_INVERSE_CERTIFICATE.json. No row is sampled away.
- kernel_helper/check_algebra.py: 2144 exact Fraction/Gaussian-rational
  assertions. V2 corrects an initial reporting undercount by 100; both
  code/report versions and raw stdout are retained and helper-frozen.
- check_global_family.py: 384-bit Arb/Acb with 240 exact-rational bisections
  per radius, eta=-3,-1,0,1,3 and n=1,2. Every endpoint sign is strict;
  the root brackets enclose both exact zero boundary traces and give gap
  >pi. GLOBAL_FAMILY.json and logs/global_family stdout/stderr retain the
  real run. The all-real-eta proof is analytical in CORE_PROOF Section 5.

The mathematical computation logs are under
logs/relay001/continuation_013_central_range. REPLAY_REPORT.json records
the actual three replay commands, timestamps, exit codes and comparisons.
No native proof verifier was invoked by these scripts.

## Re-execution after freeze

The current and three preceding research namespaces are frozen. Do not
rerun a writing script against them. For a controller-authorized replay,
copy the entire self-contained workspace packet into a fresh verification
workspace, preserving relative input paths, or redirect a reviewed copy
of the sources to a new approved namespace. No package install is needed.
Each individual new source accepts --output with a fresh simple filename
and refuses an existing destination. The c006 script accepts an explicit
new output path. Root owns that fresh execution and any complete native
proof verification.

The one-shot replay_and_summarize.py and build_packet.py deliberately
refuse repeated output destinations. They record the actual current run
and assembly; they are not post-freeze overwrite commands.

## Read-only preservation and complete assembly

build_packet.py includes the complete retained normalized statement and
153216-byte proof, complete helper proof, controlling new source, every
finite inverse-row bound, replay data, and the complete new lead proof.
ASSEMBLY.json records every source length/hash and checks the exact full
original problem text in the final blueprint section.

preserve_and_freeze.py --preserve-only checks all entries of all THREE old
manifests plus the helper and 22-file audit freezes, with expected old
manifest SHA values fixed in source. It writes only the new preservation
report. Its one-shot default then freezes the new allowed roots, the
current input, AGENTS, applied local skills and old manifest bytes.
The manifest excludes itself and live native.log/run_status.json, so it
is noncyclic and does not attempt to freeze a running logger.

The following command is safe after freeze and performs ONLY read-only
checks, including every old manifest entry again:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_central_range/preserve_and_freeze.py --check
```

Finite enclosures, exact symbolic regressions and manifest checks have
distinct scopes. None is a native verification of the original problem.
The actual central infinite-tail question and original A/B remain open.

```


# Complete accompanying file: STATE_DELTA.json

```text
{
  "problem_id": "relay001/continuation_013_central_range",
  "terminal_verdict": "CHECKPOINT",
  "RH_MODE": "RETHLAS_ONLY",
  "history_visibility": "Current input, explicit staged references and complete selected retained dependencies only",
  "requested_model": "gpt-6-astra",
  "requested_reasoning_effort": "ultra",
  "effective_backend": "UNVERIFIED",
  "original_A_proved": false,
  "original_B_constructed": false,
  "candidate_scope": "Entire physical tangent kernel and invariant formal second-order range at the specified complex-dipole two-sphere base",
  "new_candidate_results": [
    "All paired azimuths excluded using the complete general-p inverse; only i beta h1 Psi remains",
    "Exact global auxiliary U0 equal-data family and gap greater than pi for every real eta",
    "Full formal second-order solvability invariant under every smooth first-order homogeneous freedom",
    "Actual Delta/chi rapid-decrease criterion now applies to all first tangents at this base",
    "Mode-200 acceleration bound extended uniformly to all real beta by exact projection",
    "Exact auxiliary opposing example: entire OGF and Q tending to zero coexist with nonsmooth trace"
  ],
  "fresh_computations": {
    "finite_angular_blocks": 252,
    "inverse_rows": 8253,
    "all_high_p_tail_proved": true,
    "lead_exact_angular_tests": 888,
    "lead_exact_commutator_tests": 5,
    "helper_corrected_exact_tests": 2144,
    "global_auxiliary_root_brackets": 10,
    "stored_scan_rows_parsed": 699,
    "stored_ratios_recomputed": 599,
    "new_central_scan": false
  },
  "first_open_arrow": "ACTUAL complete invariant Delta_l/chi_l -> rapid decrease or a proved infinite-subsequence failure",
  "speculative_actual_hypotheses": [
    "Absolute-Q lower bound on one complete infinite parity tail",
    "Finite-radius singularity of actual ordinary v-generating function",
    "Nonzero eventual odd l15 envelope"
  ],
  "false_hypothesis": "Even fixed positive-sign cone contradicted at Q560",
  "verification": {
    "native_verifier_invoked": false,
    "owner": "external root/controller",
    "M78_pending_at_input": "fb7af38ccb3f2567856d25e633e88b87c68b0d14f421c68d0f325da4a4e8aa86",
    "anticipated_verdict_used": false,
    "blueprint_verified_created": false
  },
  "scope_limits": [
    "Fixed auxiliary base and prescribed incident interpolation",
    "Formal second-order range is not nonlinear persistence",
    "Global radial family keeps incident U0 rather than the fixed target plane",
    "Any future no-go here does not prove unrestricted original uniqueness"
  ],
  "bounded_helpers_used": 1,
  "recursive_team": false,
  "old_namespaces_read_only": true,
  "control_git_goal_publication_changes": false,
  "runtime_install_or_upgrade": false,
  "done_when_status": "Original endpoint not met; complete new scoped candidate and opposing evidence retained for controller review"
}

```


# Complete accompanying file: REPRODUCE.md

```text
# Reproduction boundary

Run from the current isolated generation workspace using only the already
installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_central_range/kernel_helper/check_algebra.py --output EXACT_ALGEBRA_REPLAY.json
```

Use a new simple filename for every run. The script writes only inside its
own helper directory and refuses to overwrite an existing output. It uses
only the Python standard library and does not import or execute any old
script. No installation or download is required. The original run used
the default output `EXACT_ALGEBRA.json`. Its original script is retained as
`check_algebra_v1.py`; that report counted 2,044 checks but omitted 100
successful reality assertions from its reporting counter. The corrected
run `EXACT_ALGEBRA_V2.json` reports all 2,144 successful assertions. No
algebra test failed in either run.

The exact finite checks cover p=0,...,16 and l through 45 for the angular
identity; 629 instances of the general parity residual subtraction with
conjugate radial variables deliberately independent; 500 identities in
the full quadratic load correction; and 403 identities in the exact
auxiliary radial family. Proofs for all indices are in `PROOF.md`.

These tests intentionally do not repeat the root's H_p inverse certificates,
full load computations, or native proof verification. The exact conditions
which those root-owned artifacts must establish are stated at the start
of `PROOF.md`. Only the helper artifact directory is sealed here.

```


# Complete accompanying file: STATE_DELTA.json

```text
{
  "problem_id": "relay001/continuation_013_central_range",
  "role": "kernel_helper",
  "RH_MODE": "RETHLAS_ONLY",
  "requested_model": "gpt-6-astra",
  "requested_reasoning_effort": "ultra",
  "effective_backend": "UNVERIFIED",
  "terminal_verdict": "CHECKPOINT",
  "claim_scope": "Supporting analytic classification of all smooth outgoing homogeneous tangents and formal quadratic beta invariance at the auxiliary dipole base",
  "proved_implications": [
    "For every fixed azimuth, smooth trace implies rapid unnormalized derivative-Legendre coefficients and bounded parity tails",
    "Reality pairs exactly (-p,p+2) for all p>=0 with only m=1 unpaired, including complete polar divisibility",
    "All-p root kernel injectivity plus radial nonresonance implies exactly H=i beta h1 Psi with beta real",
    "The radial homogeneous freedom integrates exactly for the fixed auxiliary incident U0",
    "For the literal interpolation, all high central quadratic coefficients are beta-independent",
    "With p0 entire-range reconstruction, full formal second-order solvability is beta-invariant"
  ],
  "root_owned_dependencies": [
    "Complete finite-plus-infinite H_p bounded injectivity for every p>=0",
    "Certified radial determinants l=2,...,7; helper independently gives all l>=8 energy exclusion",
    "H_0 quantitative tail estimates giving preservation of supergeometric forcing regularity",
    "The actual complete retained first-order tangent and its entire angular functions"
  ],
  "first_open_arrow": "The actual complete high central sequence implies either rapid decrease of forced inner coefficients or a proved infinite subsequence violating it",
  "original_fixed_plane_endpoint_solved": false,
  "native_verifier_called": false,
  "root_inverse_certificate_rerun": false,
  "exact_algebra_assertions": 2144,
  "exact_algebra_result": "EXACT_ALGEBRA_V2.json",
  "retained_first_run_reporting_correction": "The first JSON count omitted 100 successful reality assertions; its bytes and original script are retained",
  "prior_namespaces_modified": false,
  "write_root": "results/relay001/continuation_013_central_range/kernel_helper",
  "memory_namespace": "relay001/continuation_013_central_range",
  "scope_limitation": "No convergence of a formal jet, mixed nonlinear path, or continuation to the coefficient-one plane at epsilon=1 is established"
}

```


# Complete accompanying file: check_algebra_v1.py

```python
"""Exact bounded regression checks; no inverse, verifier, or old output writes."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import argparse
import json


@dataclass(frozen=True)
class Q:
    re: F = F(0)
    im: F = F(0)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q) else Q(F(x))

    def __add__(self, other):
        z = Q.of(other)
        return Q(self.re + z.re, self.im + z.im)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-Q.of(other))

    def __rsub__(self, other):
        return Q.of(other) - self

    def __mul__(self, other):
        z = Q.of(other)
        return Q(self.re*z.re - self.im*z.im,
                 self.re*z.im + self.im*z.re)

    __rmul__ = __mul__

    def conjugate(self):
        return Q(self.re, -self.im)

    def __truediv__(self, other):
        z = Q.of(other)
        den = z.re*z.re + z.im*z.im
        if not den:
            raise ZeroDivisionError
        top = self*z.conjugate()
        return Q(top.re/den, top.im/den)

    def __rtruediv__(self, other):
        return Q.of(other)/self


I = Q(F(0), F(1))


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[j] if j < len(a) else F(0)) +
                 (b[j] if j < len(b) else F(0))
                 for j in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c*x for x in a])


def times_t(a):
    return [F(0)] + list(a)


def deriv(a, n):
    a = list(a)
    for _ in range(n):
        a = trim([j*a[j] for j in range(1, len(a))] or [F(0)])
    return a


def legendre(n):
    ps = [[F(1)], [F(0), F(1)]]
    for l in range(1, n):
        ps.append(scale(add(scale(times_t(ps[-1]), 2*l+1),
                            scale(ps[-2], -l)), F(1, l+1)))
    return ps[:n+1]


def check_angular():
    ps = legendre(45)
    count = 0
    for p in range(17):
        for l in range(p+2, 46):
            high = deriv(ps[l], p+2)
            lhs = add(high, scale(times_t(times_t(high)), -1))
            rhs = scale(deriv(ps[l], p), -(l-p)*(l-p-1))
            for j in range(p, l):
                if (j-l) % 2 == 0:
                    rhs = add(rhs, scale(deriv(ps[j], p),
                                         2*(p+1)*(2*j+1)))
            assert trim(lhs) == trim(rhs), (p, l)
            count += 1
    return count


def check_recurrence():
    count = 0
    # bar(tau) is deliberately an independent rational complex sequence.
    # The subtraction is algebraic and cannot rely on conjugation coincidences.
    N = 48
    tau = [Q(F(2*j+1, j+2), F(j*j+1, 2*j+3)) for j in range(N+1)]
    bt = [Q(F(j+3, 2*j+1), F(-j-2, j+5)) for j in range(N+1)]
    y = [Q(F((-1)**j, j+2), F(2*j+1, j+3)) for j in range(N+1)]
    for p in range(17):
        def yy(j):
            return y[j] if p+2 <= j <= N else Q()

        def S(j):
            return sum((yy(l) for l in range(j, N+1, 2)), Q())

        def d(j):
            return F((j-p)*(j-p-1), 2*(p+1)*(2*j+1))

        def L(j):
            return sum(((tau[l]-bt[j])*yy(l)
                        for l in range(j+2, N+1, 2)), Q()) - \
                d(j)*(tau[j]-bt[j])*yy(j)

        for j in range(p+2, N-1):
            e = tau[j]-bt[j-2]
            delta = tau[j]-bt[j]
            prev = tau[j-2]-bt[j-2]
            rhs = (e+d(j)*delta+d(j-2)*prev)*S(j) - \
                d(j-2)*prev*S(j-2) - (1+d(j))*delta*S(j+2)
            assert L(j-2)-L(j) == rhs, (p, j)
            count += 1
    return count


def check_quadratic():
    count = 0
    for n in range(1, 101):
        # Rational x,y stand for theta_x,theta_y. M=Psi*conj(Psi)
        # is the only algebraic sphere relation needed by the identity.
        psi = Q(F(n, n+3), F(2, n+5))
        M = (psi*psi.conjugate()).re
        kap, y1, yp, beta = F(n+1, n+2), F(-n-2, n+4), F(n+5, n+6), F(n-7, 11)
        K = Q(F(n+1, 5), F(n-3, 7))
        P = Q(F(n-2, 3), F(n+4, 9))
        LL = Q(F(n+5, 8), F(2*n-1, 13))
        f = -(psi*K+psi.conjugate()*K.conjugate())/kap
        assert f.im == 0
        s = beta*y1/kap
        v = I*beta*Q(kap, yp)
        baseQ = P+psi*psi*LL
        raw = -2*(f+s)*(baseQ+v*psi) + 2*f*baseQ
        J0 = -2*s*P+2*v*M*K.conjugate()/kap
        J2 = -2*s*LL+2*v*K/kap
        J1 = -2*s*v
        assert raw == J0+psi*psi*J2+psi*J1
        assert J1.im == -2*beta*beta*y1
        center = -2*beta*beta*I*y1
        residual = center-J1
        assert residual.im == 0
        assert residual.re == -2*beta*beta*y1*yp/kap
        count += 4
    return count


def check_radial_family():
    count = 0
    for n in range(-50, 51):
        eta = F(n, 17)
        j, y = F(n+2, 5), F(3*n+1, 7)
        c = -eta/(eta+I)
        lhs = j+c*(j+I*y)
        rhs = I*(j-eta*y)/(eta+I)
        assert lhs == rhs
        count += 1
    # Differentiation formulas for c at zero.
    cp = -I/(I*I)
    cpp = 2*I/(I*I*I)
    assert cp == I
    assert cpp == Q(F(-2))
    count += 2
    for n in range(1, 101):
        R, kap = F(n+8, 3), F(n+1, n+2)
        y, yp = F(-n-2, n+4), F(n+5, n+6)
        vel = y/kap
        acc = 2*y*y/(kap*kap*R)+2*y*yp/(kap*kap)
        jpp = -2*kap/R
        assert kap*vel-y == 0
        assert kap*acc+jpp*vel*vel-2*yp*vel == 0
        # Constant-incident radial second boundary coefficient.
        Z = -2*I*y
        Wprime = I*Q(kap, yp)
        assert Z+2*vel*Wprime+vel*vel*jpp+kap*acc == Q()
        count += 3
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='EXACT_ALGEBRA.json')
    args = parser.parse_args()
    if Path(args.output).name != args.output:
        raise ValueError('Output must be a simple filename in this directory')
    dest = Path(__file__).resolve().parent/args.output
    if dest.exists():
        raise FileExistsError(dest)
    checks = {'angular_identity': check_angular(),
              'parity_residual_subtraction': check_recurrence(),
              'complete_quadratic_difference': check_quadratic(),
              'exact_auxiliary_radial_family': check_radial_family()}
    result = {'arithmetic': 'Python Fraction and exact Gaussian rationals',
              'checks': checks, 'total_assertions': sum(checks.values()),
              'passed': True,
              'scope': 'Finite algebra regression only; no inverse, asymptotic, or original endpoint certificate.'}
    text = json.dumps(result, indent=2)+'\n'
    dest.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()

```


# Complete accompanying file: EXACT_ALGEBRA.json

```text
{
  "arithmetic": "Python Fraction and exact Gaussian rationals",
  "checks": {
    "angular_identity": 612,
    "parity_residual_subtraction": 629,
    "complete_quadratic_difference": 400,
    "exact_auxiliary_radial_family": 403
  },
  "total_assertions": 2044,
  "passed": true,
  "scope": "Finite algebra regression only; no inverse, asymptotic, or original endpoint certificate."
}

```


# Complete accompanying file: EXACT_ALGEBRA.stdout.txt

```text
{
  "arithmetic": "Python Fraction and exact Gaussian rationals",
  "checks": {
    "angular_identity": 612,
    "parity_residual_subtraction": 629,
    "complete_quadratic_difference": 400,
    "exact_auxiliary_radial_family": 403
  },
  "total_assertions": 2044,
  "passed": true,
  "scope": "Finite algebra regression only; no inverse, asymptotic, or original endpoint certificate."
}

```


# Complete accompanying file: EXACT_ALGEBRA_V2.stdout.txt

```text
{
  "arithmetic": "Python Fraction and exact Gaussian rationals",
  "checks": {
    "angular_identity": 612,
    "parity_residual_subtraction": 629,
    "complete_quadratic_difference": 500,
    "exact_auxiliary_radial_family": 403
  },
  "total_assertions": 2144,
  "passed": true,
  "scope": "Finite algebra regression only; no inverse, asymptotic, or original endpoint certificate."
}

```


# Complete accompanying file: SOURCES.md

```text
# Sources, reading coverage and evidence ownership

Authoritative input: data/relay001/continuation_013_second_order.md, read in
full. Native AGENTS.md governs within this workspace; the current input's
new namespace, terminal freeze and root-owned-verifier boundaries supersede
the historical procedure quoted in its original problem. No material outside
the workspace was inspected. The allowed installed interpreter and its existing
python-flint capability were executed without installation or runtime change.

The lead initialized only memory/relay001/continuation_013_second_order and
saved the preliminary second-order judgment before new staged old-proof
reading. Native immediate-conclusions, search-math-results and counterexample
skills were used; local identify-key-failures instructions were also read for
failure synthesis. All are inside .agents/skills. No global skill was read.

## Retained mathematical support, completely read

Under this problem's .refs/c006: COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md (all
eleven sections), certify_complex_dipole.py, complex_dipole_certificate.json
(all 128 inverse-row enclosures), replay_certificate.py, CERTIFICATE_REPLAY.json
and stdout/stderr, FAR_FIELD_TOPOLOGY_ADDENDUM.md,
HIGHER_ORDER_ASYMPTOTIC_NOTE.md, RADIAL_FIRST_ORDER_OBSTRUCTION_V2.md,
RADIAL_V1_TO_V2.md, REPRODUCE.md, SOURCE_AUDIT.md,
SOURCE_ACCESS_SUPPLEMENT.md and old STATEMENT.md. Its radial V1 pointer is
superseded by the explicit V2 correction. V1 bytes remain retained, not used.

The staged comparison/RESULT.md and NEXT_NATIVE_BRIEF.md were read in full.
SOURCE_MANIFEST.json is provenance metadata only. No summary label substitutes
for the c006 proof. No c011/M61 theorem is imported: their discussed collar
and contact scopes are inapplicable to the strictly nested pair. Thus this
pass does not claim a new complete independent verification of those proofs.

The first-order support is reproduced in PROOF.md, together with the new
bounded helper's COMPLETE resonance proof and the executable certificate
sources and mathematical output. The helper's earlier remaining-arrow text
is a support-stage description; the final combined scope is CORE_PROOF.md.
All primary references and support artifacts are hash-bound by the manifest.

## Fresh primary literature and exact use

1. NIST Digital Library of Mathematical Functions, Chapter 10,
   paper_id=NIST_DLMF_Ch10, theorem_id=10.49.17-18, arXiv_id=none.
   https://dlmf.nist.gov/10.49.E18 . The exact positive spherical Hankel-square
   identity is written in full with r>0, integer l>=0 in CORE_PROOF.md (18).
   It yields the monotonicity and tail inequalities used here. The terminating
   spherical functions and recurrences agree with Sections 10.49 and 10.51.
   The web primary page was opened during this pass; the staged proof supplies
   its complete instantiated derivation. No general complex-r positivity is
   asserted.
2. Kirsch, *The domain derivative and two applications in inverse scattering
   theory*, Inverse Problems 9 (1993), 81-96,
   paper_id=Kirsch1993_IP9_81, theorem_id=Theorem 2.1, arXiv_id=none.
   https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf .
   The bounded helper freshly downloaded and extracted the primary paper
   into resonance/KIR93.pdf and .txt and read the complete theorem and proof,
   printed pp.83-87. The exact applied normal-velocity statement is recorded
   in CORE_PROOF.md Section 8. Use: first-order physical interpretation only,
   with the explicit linear incident extension and topology deduction in
   retained c006 support. No arbitrary-vector injectivity or second-order
   realization is imported.
3. Bao, Ma, Lai, Li, *Shape Taylor expansion for wave scattering problems*,
   paper_id=BaoMaLaiLi2025, arXiv_id=2501.03719,
   https://arxiv.org/abs/2501.03719 . The helper downloaded/extracted and read
   definitions, the complete Dirichlet Theorem 3.3 proof and acoustic Section
   5.1. Files: resonance/2501.03719.pdf and .txt. Use: method/convention
   comparison only. Literal radial Taylor differentiation is done directly;
   no external second-order existence or convergence statement is used.
4. Hagemann-Hettlich, 2020 electromagnetic second-shape-derivative preprint,
   https://www.waves.kit.edu/downloads/CRC1173_Preprint_2020-11.pdf .
   Downloaded/extracted into .refs/public/Hagemann_Hettlich_2020.pdf and .txt.
   Lead read title, abstract, introduction and model definitions, and located
   the main theorem. Its Maxwell/perfect-conductor setting does not match
   scalar sound-soft scattering. It was not used as a theorem; no claim of
   reading its complete proof is made.

Native search_arxiv_theorems was called on the nontrivial second-order
compatibility and central-range questions. Returned unrelated operator
theorems were not imported. The helper retained a real native response in
resonance/NATIVE_SEARCH_RESPONSE.json. The later lead query on Legendre product
asymptotics and quadratic scattering returned 2307.10608 Proposition 2.1,
2206.01374 Theorem 1.1, and 1510.02160 Proposition 2.5; all have different
operators/hypotheses and are nondependencies. Retrieval ended in direct
analysis, explicit opposing examples and computation, not a missing-source
claim of impossibility.

## Actual new evidence, not external mathematical authority

- CORE_PROOF.md: complete new analytic calculation and infinite-tail bridge.
- certify_side_operator.py / SIDE_OPERATOR.json: NEW finite inverse enclosures;
  combined with the written tail proof only, they imply the all-mode inverse.
- certify_second_order_load.py / FULL_LOAD_FINAL.json: actual full-load
  necessary coefficient and acceleration bounds, with analytic omitted tails.
- REPLAY_REPORT.json and FINAL_ARITHMETIC_REVIEW.json: actual local arithmetic
  executions and comparisons. These are not native proof verifications.
- exact_side_algebra.py and the bounded helper's exact Fraction tests: finite
  normalization/adversarial checks supporting, not replacing, the all-index
  derivations.
- quadratic_probe_N*.json: finite diagnostics, expressly not full-load
  certificates. FULL_LOAD_FINAL.finite.json is an intermediate finite object;
  the separate full-load certificate supplies its missing infinite error.

No effective backend identity was observed beyond the requested Astra/ultra
configuration. No native verifier, Archon or Lean build was run. Root/controller
owns complete fresh verification; M77's pending status at input was not used.

```


# Complete accompanying file: FAILURES.md

```text
# Actual failed implications and opposing evidence

1. A nonzero summand of the quadratic load was a plausible resonance
   obstruction. The complete l=1 combination instead cancels exactly by
   annular flux, including both products and the plane derivative residual.
   The nonzero-summand inference is false.
2. The first-order tail scale b^2/a suggests high-mode growth. Products of
   conjugate phases and the two-radius subtraction can cancel it. No
   nonzero full quadratic asymptotic was proved. The saved finite tables
   are diagnostics, with an additional all-tail certificate only at l=200.
3. A huge required coefficient cannot refute C-infinity regularity. A finite
   outgoing harmonic realizes arbitrarily huge finite traces for suitable
   polynomial loads. The actual bound >10^319 excludes only an acceleration
   ansatz capped below that number, a restriction absent from the original.
4. Analytic loads and exact flux compatibility do not supply a smooth
   central inverse. The explicit entire data d_a=0,
   d_b=sum_{l>=8}j_l(b)P_l' force Im c_l->1. Every finite polynomial truncation
   is realizable; their limit is not. This is a proved auxiliary range
   counterexample, not the actual physical quadratic load.
5. A low dipole projected solution by itself leaves higher azimuths and
   polar divisibility open. This pass resolves those side equations by a
   separate complete inverse calculation, rather than promoting that low
   projection to full second-order solvability.
6. Initial exploratory polynomial code raised TypeError for polynomial/scalar
   division. Multiplication by the reciprocal corrected the operation; no
   certificate was generated by the failed attempt. Later source, complete
   successful outputs and fresh replay logs are retained. Runtime-owned
   native.log contains the original transient error and is excluded from the
   immutable manifest. It is not rewritten as a successful first execution.
7. Native theorem searches returned irrelevant polyharmonic, thermoelastic
   and other operator results. They were not imported. Missing retrieval
   is not evidence of impossibility. The electromagnetic second-derivative
   paper has incompatible Maxwell/conductor hypotheses and was used only
   to compare methods.

The final arithmetic self-review also strengthened a finite norm guard:
the first source used Python max on Arb magnitudes, whose ordering can be
undecided for overlapping balls. The final source checks EVERY magnitude
against 10^6 separately. That complete entrywise check passed; all mathematical
certificate fields agree with the original run. The prior source is retained
in retained_versions/certify_second_order_load_v1.py, and the new real replay
is FINAL_ARITHMETIC_REVIEW.json. The final proof relies on the strengthened
source and FULL_LOAD_FINAL.json, not on an assumed interval-supremum property.

Common obstruction: solving finitely many boundary moments or the compatible
low resonance gives no control of the unbounded central outgoing realization
operator. The actual entire product must be analyzed at all high degrees.
There is exactly one current first open arrow: decide rapid decrease of its
forced central trace coefficients, or prove an infinite-subsequence failure.

Possible next mechanisms, not proved hypotheses: derive a uniform asymptotic
with cancellation included; or find an exact analytic representation that
controls the full central range. Neither a generic analytic implicit-function
theorem nor a torus nodal example presently supplies that missing estimate.

```


# Complete accompanying file: REPRODUCE.md

```text
# Reproduction and freeze boundary

Use only the existing authorized interpreter:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

The calculations use installed python-flint Arb/Acb, Python standard-library
exact integers, and fmpq rationals. No installation is needed or authorized.
Use -B so executing a staged source cannot create old bytecode. Run from the
current generation workspace root. No command here invokes a native verifier.

## Read-only checks on the terminal packet

    python.exe -B results/relay001/continuation_013_second_order/freeze_artifacts.py --check
    python.exe -B results/relay001/continuation_013_second_order/check_preservation.py --check-only

Substitute the full allowed interpreter above. The second command reconstructs
both earlier manifests and the helper's frozen support. It never rewrites
their files, manifests or memory.

## Exact already-executed computations

The actual command arrays, exit codes and fresh stdout/stderr paths are in
REPLAY_REPORT.json and FINAL_ARITHMETIC_REVIEW.json. The latter uses the final
entrywise interval norm guard. All mathematical certificate fields match
the earlier runs. The preserved prior source is documented in FAILURES.md.

The first-order certificate replay executed the staged c006 source with
--output directed into this NEW namespace. Its full output JSON matches the
new first replay exactly; the full c006 tail proof, not that equality alone,
establishes the infinite first-order solution.

The side calculation executed certify_side_operator.py with
--output SIDE_OPERATOR_REPLAY.json. The 128 inverse-row enclosures match
SIDE_OPERATOR.json exactly. CORE_PROOF.md Section 4 proves the all-tail
Neumann-series bridge. exact_side_algebra.py checked the angular identity for
degrees 3 through 150 and 20 residual-difference identities over exact rationals.

The full-load calculation executed certify_second_order_load.py with distinct
prefixes FULL_LOAD_001, FULL_LOAD_REPLAY, FULL_LOAD_FINAL and
FULL_LOAD_FINAL_REPLAY. Each uses degree 448 and precision 4096 bits, retains
the finite full polynomial calculation, and adds the complete analytic tail
bound before inverting the degree-200 two-radius equation. FINAL is the
controlling version, with every finite solution interval checked separately.
The final raw stdout/stderr and exit zero are retained. Low determinants
0,2,...,7 and the l>=8 energy threshold are checked in this same certificate.

The original probes used (N,bits,max-mode)=(64,1536,80), (96,2048,100),
(224,4096,200), and (448,4096,400). Their output files record their exact
arguments. They form BOTH quadratic products and the incident radial term;
they do not include infinite tails until wrapped by the full-load certificate.

## Future independent recomputation

This namespace is terminal and frozen. Do not run writing scripts into it.
After a new namespace is authorized, copy the mathematical sources and staged
input dependencies there, preserve source hashes, redirect every output to
that new root, and run the final certificate source. The scripts intentionally
refuse reusing existing certificate names. A computational rerun is author-side
evidence; root should separately verify the ENTIRE normalized statement and
proof/support, not one extracted local lemma.

## Assembly and manifest

build_packet.py assembled PROOF.md from the complete retained first-order and
topology support, complete new resonance support, executable arithmetic sources
and their actual certificates, followed by CORE_PROOF.md. It appended the
verbatim original input portion to blueprint.md as its final target statement.
PACKET_ASSEMBLY.json binds the source hashes and confirms the exact original
statement copy. It does not claim that the original theorem was proved.

CHECKSUMS.sha256 hashes all new results, memory, reference files and owned
reproduction logs, plus the current authoritative input and native AGENTS.
It excludes itself and runtime-owned live native.log and run_status.json.
It includes earlier manifest files as read-only dependencies but never
rewrites them. FREEZE_METADATA.json contains no digest of CHECKSUMS, so the
manifest has no self-reference or hash cycle. No new memory append follows
the terminal freeze.

```


# Complete accompanying file: SOURCE_AUDIT.md

```text
# Primary source scope

Checked during continuation006 on 2026-09-08 UTC.
Only URLs, exact locators and our own source-scope notes are stored here;
no downloaded publisher PDF or full extracted paper is included.

## Kirsch: the physical shape derivative

Andreas Kirsch, The domain derivative and two applications in inverse
scattering theory, Inverse Problems 9 (1993), 81–96.
[Primary paper PDF](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Theorem 2.1 is on printed page 83; its fixed-domain variational proof
continues through pages 83–87. Section 2 was read from the full primary
PDF, including the three-dimensional setting and the complete Dirichlet
shape term. The applied result is differentiability under real C²
boundary perturbations: the derivative is outgoing and its boundary
trace is the negative normal speed times the base normal derivative.
The paper's far-field conclusion is also used.

The incident-field variation and the Herglotz base in this packet are
handled by linearity and integration of that fixed-incident formula.
This extension is explained in both manuscripts; it is not presented
as a separately quoted theorem from Kirsch. It supplies no nonlinear
implicit-function theorem for equal-data obstacle pairs.

The first primary PDF retrieval succeeded. Two later confirmation opens
returned a web-tool Internal Error; those failures do not add source
evidence, and no claim is made that they independently reread the PDF.

## NIST DLMF: exact spherical identities

[Section 10.49](https://dlmf.nist.gov/10.49), specifically equations
10.49.3 and 10.49.5, gives the j_0,j_1,y_0,y_1 initial formulas.
Equation 10.49.6 fixes the outgoing h_l convention.

[Equations 10.49.17–18](https://dlmf.nist.gov/10.49.E18) give the exact
finite positive-coefficient expansion for j_l(z)²+y_l(z)².
For positive real z this equals |h_l(z)|². The formulas, including
their factorial coefficients and summation limits, were read directly.
The manuscript derives its uniform upper and lower Hankel bounds from
these exact identities; the exponential inequalities are our estimates.

[Equations 10.51.1–2](https://dlmf.nist.gov/10.51) supply the three-term
recurrence and the derivative recurrence, for the spherical j,y,h
families. These were directly checked again before freezing.
The certificate uses their exact initial values and recurrence in
interval arithmetic.

The general large-radius convention is also consistent with
[Section 10.52](https://dlmf.nist.gov/10.52). The proof obtains outgoing
convergence through the spherical exterior Dirichlet solution, not by
an unproved interchange of an infinite angular sum and a pointwise
large-radius asymptotic.

No source asserts the new infinite coupled inverse, the polar
reconstruction, or a nonlinear plane-wave continuation. Those claims
have exactly the proofs and limits written in this packet.

```


# Complete accompanying file: SOURCE_ACCESS_SUPPLEMENT.md

```text
# Successful direct access to the Kirsch primary source

Supplement recorded on 2026-09-08 UTC. The frozen manuscripts,
SOURCE_AUDIT.md and their original checksums are preserved.

The previously cited ETH URL redirects to:
[Kirsch's complete primary paper](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
Opening that final URL directly also succeeds with the web tool.

An actual urllib.request retrieval, using the existing bundled Python,
returned HTTP 200 and a 596291-byte PDF with 17 pages. Its SHA256 is

    626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34

The completed UTF-8 extraction at 2026-09-08T18:43:22.953073+00:00
has process exit code zero. All printed pages 82–88 were then read
from that extraction; page hashes and exact zero-based PDF indices
are in SOURCE_ACCESS_UTF8_20260908.json. The PDF and extracted
full text were kept in memory and were not saved to the public
research directory. No local full-PDF copy is asserted.

The original access attempt had already retrieved and hashed the
same PDF successfully, but printing its later page text under
Windows GBK raised UnicodeEncodeError and the process exited one.
Its access metadata remains in SOURCE_ACCESS_20260908.json.
The separate UTF-8 run preserves this distinction; it does not
rewrite the earlier metadata as a successful complete printout.
The final check_kirsch_access.py accepts a fresh output filename
and must be run with Python -X utf8 on this host.

Printed page 83, PDF index 3, was additionally rendered directly
from the in-memory PDF with the already installed pypdfium2
library and visually inspected. Formula (2.5) explicitly has the
homogeneous exterior Helmholtz equation, boundary trace
u′=−(A·ν)∂νu_0, and outgoing radiation condition. The statement
assumes a C² boundary and a real C² deformation field. The proof
explicitly treats dimension three. No screenshot file or full
publisher page has been added to this public packet.

A first attempt at this memory rendering found that fitz was
not installed and exited one. No installation was attempted;
the existing pypdfium2 renderer succeeded. This rendering
failure has no bearing on the source formula or certificate.

Printed pp. 84–87 give the fixed-sphere exterior DtN variational
formulation, compact perturbation and invertibility, the
identity deformation outside its support, H¹ convergence of
the material difference quotient, and the Eulerian correction.
Printed p. 87 establishes the complete Dirichlet trace and
outgoing field. Printed p. 88 adds convergence on compact
exterior sets. FAR_FIELD_TOPOLOGY_ADDENDUM.md supplies the
explicit smooth far-field norm deduction needed here.

The fixed-incident theorem is used through its actual linear
variational proof for the smooth Herglotz base and the linear
incident perturbation. It does not state or prove a nonlinear
equal-data continuation. No extra assumptions from Kirsch's
later inverse-map discussion or Lemma 2.2 are used.

```


# Complete accompanying file: ANALYTIC_REPORT.md

```text
# Exact high-degree compatibility and one full-tail scan

Status: **CHECKPOINT — new analytic input and local Arb evidence, not fresh native verification.**

The actual central two-radius load has not been proved to lie outside the smooth second-order range. This pass supplies an exact commutator decomposition, an explicit double-factorial cancellation scale, a sufficient all-tail inequality which would settle nonrealizability for this fixed tangent, and one new finite window of rigorous full-load enclosures. The window also disproves a tempting fixed-sign continuation of the even coefficients.

Here “all degrees” means all angular indices, not all orders of the deformation parameter. We did not derive third or later shape derivatives. Even failure of this particular second-order problem would exclude only the specified c006 tangent and incident interpolation. It would not prove unrestricted fixed-plane obstacle uniqueness.

## 1. Input and actual coverage

The seven files in READ_MANIFEST.json were captured as actual bytes before analysis: the two requested Python scripts, FULL_LOAD_001.json, resonance/PROOF.md, CORE_PROOF.md, STATEMENT.md, and SOURCES.md. The three staged c006 dependencies in C006_MANIFEST.json were then captured separately. This is not an atomic freeze of the source tree and does not cover subsequent author changes.

Read in full: both requested scripts, resonance/PROOF.md, CORE_PROOF.md, STATEMENT.md, SOURCES.md, the bound c006 eleven-section construction and higher-order asymptotic note. The c006 proof and certificate bytes agree with the preceding independent comparison: proof SHA `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`; certificate SHA `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`. FULL_LOAD_001.json was inspected for its complete claim schema, quantitative enclosures, error bounds and exclusions. The old l=200 certificate was not rerun as a separate task.

This is a focused study of the central high-degree necessary equation. It does not independently recertify the new side-operator finite inverse, every source paper, or the complete M78 submission. The central equations below follow directly from the displayed boundary equation; none needs a pending verifier outcome. The full c006 inverse norm <2000 and its all-index radial estimates remain explicit mathematical/computational dependencies of the new scan.

No author file, earlier audit, control file, or source manifest was modified. No additional model/API, B, native verifier, Git/GitHub, installation or publication operation was invoked. All new writes are within this private audit directory.

## 2. Exact residual and its cancellation scale

Keep k=1, the exact a,b, and the actual infinite first-order solution from the input. The real central loads are

\[
d_R(t)=\frac2{\kappa_R}\operatorname{Im}\{K_RP_R+(1-t^2)K_R^\#L_R\},
\qquad d_R=\sum_{l\ge1}d_{R,l}P_l'.
\]

The symbol # denotes Schwarz reflection, reducing to conjugation on the real interval. At every nonresonant degree the outgoing coefficient c_l=u_l+i v_l must satisfy

\[
y_l(R)u_l+j_l(R)v_l=d_{R,l},\qquad R=a,b.
\tag{2.1}
\]

For all sufficiently large l, y_l(a) is nonzero. Define

\[
r_l=\frac{y_l(b)}{y_l(a)},\quad
\Delta_l=d_{b,l}-r_ld_{a,l},\quad
B_l=j_l(b)-r_lj_l(a).
\tag{2.2}
\]

Then, exactly,

\[
v_l=\Delta_l/B_l,\qquad
u_l=(d_{a,l}-j_l(a)v_l)/y_l(a),
\]

\[
z_l:=c_lh_l(a)
=\frac{j_l(a)}{y_l(a)}d_{a,l}
-\frac{|h_l(a)|^2}{y_l(a)B_l}\Delta_l+i d_{a,l}.
\tag{2.3}
\]

Thus the decisive quantity is the **whole two-radius residual**, not either load or a single quadratic summand.

Let D_l=(2l-1)!!, E_l=(2l+1)!! and

\[
\chi_l=\frac{a^{l+1}b^l}{D_lE_l},\qquad e_l=\Delta_l/\chi_l.
\tag{2.4}
\]

The fixed-radius asymptotics justified in the retained c006 note give

\[
j_l(R)=R^l/E_l\,[1+O(l^{-1})],\quad
y_l(R)=-D_lR^{-l-1}[1+O(l^{-1})].
\]

Consequently r_l=(a/b)^{l+1}[1+O(l^{-1})], B_l=b^l/E_l[1+O(l^{-1})], because the relative subtraction in B_l is O((a/b)^{2l+1}). In particular

\[
\chi_l\frac{|h_l(a)|^2}{y_l(a)B_l}\longrightarrow-1.
\tag{2.5}
\]

The sequences d_{a,l},d_{b,l} are rapidly decreasing (indeed entire-angular coefficients), while j_l(a)/y_l(a) is bounded and tends to zero. Equations (2.3)-(2.5) therefore prove the equivalence

\[
z_l\text{ rapidly decreasing}
\quad\Longleftrightarrow\quad
\Delta_l/\chi_l\text{ rapidly decreasing}.
\tag{2.6}
\]

Here rapid decrease means bounded l^M times the absolute value for every fixed nonnegative integer M. Multiplication by the coefficient in (2.5), bounded above and away from zero eventually, preserves exactly this property; finitely many degrees do not matter.

This exposes the required cancellation explicitly: the residual must be on a **two-double-factorial denominator** scale, with arbitrary additional negative powers. Mere entireness of d_a,d_b, or a one-double-factorial bound for Delta, is insufficient. Formula (2.6) is a new normalization of the input's central criterion, not a proof that the actual load passes or fails it.

## 3. A sufficient all-tail inequality that can actually be targeted

At indices where Delta_l is nonzero put

\[
Q_l=-(2l+3)(2l+5)\frac{\Delta_{l+2}}{\Delta_l}.
\tag{3.1}
\]

The double-factorials give the following exact relation, with no large-l approximation:

\[
\frac{|e_{l+2}|}{|e_l|}
=|Q_l|\frac{(2l+1)(2l+3)}{a^2b^2}.
\tag{3.2}
\]

Indeed chi_(l+2)/chi_l equals a^2b^2 divided by (2l+1)(2l+3)^2(2l+5). This proves (3.2) by direct cancellation.

**Conditional all-tail obstruction.** Suppose Delta_L is nonzero at one sufficiently large index, and for every later index of that parity,

\[
|\Delta_{l+2}|\ \ge\ \frac{|\Delta_l|}{(2l+3)(2l+5)}.
\tag{3.3}
\]

Then the central trace cannot be smooth. To prove this, (3.3) preserves nonzero coefficients and implies |Q_l|>=1. Since a<5,b<8, the multiplier in (3.2) is greater than l^2/400. It is eventually greater than 2, so |e_l| grows at least geometrically on that infinite parity sequence. It is not rapidly decreasing, and (2.6) excludes a smooth central trace. No sign assumption and no precise asymptotic constant are needed.

In particular, the finite scan establishes a nonzero base at L=699. A proof of (3.3) for every odd l>=699 would now be a sufficient genuinely infinite completion. The scan does **not** prove that inequality beyond its checked window. This is a concrete new proof target, not an assertion that the target is true.

A second analytic diagnostic is available. If z is rapidly decreasing, the exact lower Hankel bound gives

\[
|v_l|\le |c_l|\le C_Ml^{-M}a^{l+1}/D_l.
\tag{3.4}
\]

Hence the ordinary generating series V(zeta)=sum_(l>=2) v_l zeta^l must be entire: the majorant has successive ratio asymptotic to a|zeta|/(2l). A proved finite-radius singularity, or a positive value of limsup |v_l|^(1/l), would therefore also exclude smoothness. Conversely, entireness of this generating series alone is not claimed sufficient for (3.4). This supplies another precise analytic condition on the complete load, without an unjustified inference from the finite numbers below.

## 4. Exact commutator decomposition of the complete central load

This section is **new analytic input in this pass**, suggested by root and independently derived here. It has not received a fresh native verifier assessment.

Fix R and write M for multiplication by 1-t^2. Let Lambda_0 act diagonally on P_l, and Lambda_2 act diagonally on P_l'', with the common radial symbol

\[
\lambda_l(R)=h_l'(R)/h_l(R)=\alpha_l(R)+i\beta_l(R).
\]

Both alpha and beta are real multipliers. The Wronskian gives

\[
\beta_l(R)=\frac{1}{R^2|h_l(R)|^2}>0.
\tag{4.1}
\]

Denote the corresponding real diagonal operators by alpha_0,alpha_2,beta_0,beta_2. The exact first-order identities, including the plane residual, are

\[
P=\Lambda_0(MK^\#)+G,\qquad L=\Lambda_2K,
\quad
G=\sum_{l\ge0}\frac{-i(2l+1)i^l}{R^2h_l(R)}P_l.
\tag{4.2}
\]

Define the real operator

\[
C_R=\alpha_0M-M\alpha_2.
\tag{4.3}
\]

Then the complete exact identity is

\[
\begin{split}
\frac{\kappa_R}{2}d_R
={}&\frac{K C_R(K^\#)-K^\# C_R(K)}{2i}\\
&+\operatorname{Re}\{K\beta_0(MK^\#)+M K^\#\beta_2K\}
+\operatorname{Im}(KG).
\end{split}
\tag{4.4}
\]

**Proof.** Substitute (4.2) in Im(KP+MK#L). Its alpha part is Im[K alpha_0(MK#)+M K# alpha_2K]. Its Schwarz conjugate is K# alpha_0(MK)+M K alpha_2K#, since the alpha operators have real coefficients. Subtracting gives K(alpha_0M-Malpha_2)K#-K#(alpha_0M-Malpha_2)K. Division by 2i is the first line of (4.4). The remaining radial terms are i times K beta_0(MK#)+M K# beta_2K; Im(iH)=Re H. The remaining incident term is Im(KG). This proves every sign and factor. All series are convergent with derivatives, so these operations are valid for the full input functions, not merely polynomials.

### Exact strictly degree-lowering matrix

Put k_l=h_l(R)Y_l/h_l(a), so K=sum_(l>=2) k_l P_l''. The retained all-degree identity is

\[
MP_l''=-l(l-1)P_l+2\sum_{0\le j<l,\ j\equiv l\ (2)}(2j+1)P_j.
\]

Applying (4.3) term by term gives

\[
C_RK
=2\sum_{j\ge0}(2j+1)
\left[\sum_{\substack{l>j\\l\equiv j\ (2)}}
(\alpha_j-\alpha_l)k_l\right]P_j.
\tag{4.5}
\]

The diagonal term cancels **exactly**. The only matrix entries are j<l, of the same parity; j=0,1 are retained. In matrix language this is strictly triangular with respect to increasing degree, mapping each input degree only to lower output degrees. Calling it “lower triangular” without declaring the row/column ordering could be ambiguous; equation (4.5) is the authoritative convention.

For a fully explicit projection, define the rational polynomial integral

\[
\mathcal G_{n;mj}=\frac{2n+1}{2n(n+1)}
\int_{-1}^1(1-t^2)P_n'(t)P_m''(t)P_j(t)\,dt.
\]

The alpha contribution to d_(R,n) is exactly

\[
\frac4{\kappa_R}
\sum_{m,l\ge2}\ \sum_{\substack{0\le j<l\\j\equiv l\ (2)}}
(2j+1)(\alpha_j-\alpha_l)
\operatorname{Im}(k_m\overline{k_l})\mathcal G_{n;mj}.
\tag{4.6}
\]

All sums converge absolutely on the real interval, by the first-order factorial bounds and polynomial derivative estimates. Orthogonality and parity imply G_(n;mj)=0 unless n<=m+j-1 and n+m+j is odd. Thus a contributing term also has n+m+l odd. These exact rules can be used before any asymptotic estimate.

### What the decomposition does not authorize

The alpha diagonal cancellation does not eliminate the commutator, nor prove its complete high-degree projection nonzero. Positivity of beta_l is not a sign theorem for a higher Legendre coefficient of the quadratic beta expression. Its rapidly decaying symbol also does not by itself make that entire product negligible: a fixed low beta mode can multiply a high K mode and contribute at high total degree. The plane residual G must remain present. Finally, the a and b projections must still be combined into Delta_l. Any claimed leading term needs errors after **all three terms of (4.4)** and the two-radius subtraction, not an estimate of one favorable summand.

## 5. The one new full-tail computation

Command: run `scan_rescaled_defect.py` with the existing Rethlas Python. It performed one finite solve at N=1024 and precision 12288 bits, then enclosed the true infinite-load coefficients for every 2<=l<=700. Runtime was about 80.12 seconds. No additional solve was used to produce the postprocessing file.

The source-controlled engine is the captured author polynomial probe up to its output section, with its data directory changed to the independent snapshot and its dense parity solves replaced by interval Thomas elimination for the identical tridiagonal matrices. Every pivot excludes zero, and every finite row residual contains zero. These facts certify the finite interval solve; they do not alone establish the infinite load.

For the latter, the code reevaluates the all-index bounds from CORE_PROOF 6.1-6.3 at J=1025. It checks the finite solution sup<10^6, all six weighted-ratio bounds, and uses the retained inverse norm<2000. It obtains

\[
\|S-S^N\|_\infty<2\cdot10^{-1709},
\]

with full central sup errors less than 5e-1685 at a and 8e-1685 at b. The projection radius (2l+1)ec_R/2 is added before calculating Delta, c and z. Both quadratic products and the omitted physical incident derivative/correction are included. The actual saved finite intervals are rounded outward for readable display; inequality flags are evaluated before that display conversion.

The one solve and its entire calculation are reproducible from `scan_rescaled_defect.py`, `DERIVED_FINITE_ENGINE.py`, the ten captured input files and the existing python-flint installation. `analyze_scan.py` only reads the saved intervals.

### Results that distinguish possible continuations

- All 699 defects, 2<=l<=700, exclude zero. This is a finite window, not an infinite subsequence.
- All 599 computed two-step trace ratios, l=100,...,698, are greater than 1.
- For every odd l=101,...,697, 50<Q_l<100.
- A fixed positive-phase cone for all even indices is already false: Q_558=9.64780372554..., Q_560=-284.6448651235..., and Q_562=139.7298134649.... The sign change is contained in the **full infinite-load** enclosures, not just the truncated polynomial. It does not contradict the weaker absolute-value condition (3.3).
- For all 300 odd indices l=101,...,699, the post hoc normalized quantity (-1)^((l+1)/2) v_l/l^15 lies strictly between 2e-16 and 4e-16. This finite envelope is evidence worth explaining analytically, but exponent 15 was selected after inspecting the data. No nonzero limiting constant, eventual envelope, rational generating function, or pole has been proved.

Selected values (rounded summaries; full interval records are retained):

| l | log10 magnitude of z_l | Q_l | (-1)^((l+1)/2) v_l/l^15, odd only |
|---:|---:|---:|---:|
| 101 | 137.0930835 | 83.32986367 | 2.76767224e-16 |
| 201 | 323.4498667 | 68.80842941 | 2.53905346e-16 |
| 301 | 530.5366887 | 65.94493146 | 2.20032479e-16 |
| 401 | 751.6523146 | 64.38889872 | 2.30632774e-16 |
| 501 | 983.2935193 | 63.39045909 | 2.40464484e-16 |
| 601 | 1223.3804513 | 62.71400987 | 2.41182770e-16 |
| 699 | 1465.5242886 | outside scan | 2.33899911e-16 |

The scan reproduces the previous l=200 value as an overlap check, but that is not its research conclusion. The new information is the residual scale, its parity behavior, the actual failed even sign cone, and the candidate odd normalization. Huge finite coefficients remain consistent with smoothness.

## 6. Precise unfinished work and next usable input

There is currently no proof of (3.3), a nonzero actual all-l asymptotic, or a finite-radius singularity of the actual v-generating function. The input's first-order Y_l asymptotic alone does not supply one: products with reflected phases, strict triangular commutator terms, low beta modes, G, and the outer-minus-inner subtraction can all matter. The verified l=1 flux cancellation remains a warning that removing one component can reverse the conclusion.

The next author can work directly from (4.4)-(4.6) to bound the **complete** residual difference needed in (3.3), or derive an actual generating-function/asymptotic statement that violates (3.4). It is sufficient to close one infinite parity tail; a fixed sign on both parities is not required and the naive even version has already failed at l=560. Merely extending a finite table or fitting l^15 would leave the mathematical gap unchanged.

If a full-tail inequality is proved, its consequence is nonexistence of a smooth second-order outgoing central trace for this one c006 tangent, hence no C2 equal-data path having exactly this first derivative and prescribed incident interpolation. It is not a proof about all tangents, all auxiliary bases, or the original coefficient-one plane endpoint.

## 7. Files and preservation

- `READ_MANIFEST.json`, `C006_MANIFEST.json`: actual captured source bytes, time and SHA.
- `snapshot/`: private unchanged source copies.
- `scan_rescaled_defect.py`, `DERIVED_FINITE_ENGINE.py`: the one new mathematical computation.
- `RESCALED_DEFECT_SCAN.json`: full-load intervals and ratio flags, finite window only.
- `analyze_scan.py`, `SCAN_ANALYSIS.json`: deterministic postprocessing, including the contrary even-mode evidence.
- `NEXT_NATIVE_INPUT.md`: concise handoff preserving all quantifiers and source ownership.
- `CHECKSUMS.sha256`: sealed file hashes, excluding itself.

This report contains new derivations and a new calculation. It must not be represented as old c006 content, an author source update, or a fresh native verifier verdict.

```


# Complete accompanying file: NEXT_NATIVE_INPUT.md

```text
# 可交给同一原生作者的下一步精确输入

本包是新解析输入与一次本地 Arb 计算，尚未 fresh native verifier。没有证明当前 tangent 的二阶不可解，更没有原始 fixed-plane 结论。完整公式、证明及源依赖见 ANALYTIC_REPORT.md。

1. 对真实完整载荷定义 Delta_l=d_(b,l)−[y_l(b)/y_l(a)]d_(a,l)。设 chi_l=a^(l+1)b^l/[(2l−1)!!(2l+1)!!]。已逐式证明：中心迹 z_l 快速下降等价于 Delta_l/chi_l 快速下降。需要的是两个双阶乘尺度的相消，不能仅证明 d_a,d_b 为整函数。

2. 新的精确充分条件：如果某一奇偶尾的非零基项满足，对于每个后续同奇偶 l，

       |Delta_(l+2)| >= |Delta_l|/[(2l+3)(2l+5)],

   则 |Delta/chi| 的两步比至少 (2l+1)(2l+3)/(a²b²)，最终发散，因此没有光滑中心二阶迹。只须处理一条无限尾，无须先得精确渐近常数。本包未证明该全尾不等式。

3. 根据信息建议并独立核对的全载荷交换子分解：M=1−t²，lambda_l=h'_l/h_l=alpha_l+i beta_l，beta_l=1/(R²|h_l|²)。定义 C_R=alpha_0 M−M alpha_2，则

       (kappa_R/2)d_R
       =[K C_R(K#)−K# C_R(K)]/(2i)
        +Re[K beta_0(MK#)+M K# beta_2K]+Im(KG).

   对 k_l=T_lY_l，其精确矩阵是

       C_R K=2 sum_j (2j+1)
                   sum_(l>j,l≡j mod2)(alpha_j−alpha_l)k_l P_j.

   对角项严格消去，j=0,1 仍保留。行列排序不同会改变“上/下三角”的名称，以此公式为准。报告还给出完全显式的有理 Gaunt 积分投影及奇偶/次数选择规则。beta 的高频平滑性不能独自排除低 beta 模式乘高 K 模式；G 和两半径差都必须留下。

4. 一次新扫描 N=1024、12288 bits，80 秒，真实无限 S 的统一误差<2e−1709，两个完整中心载荷 sup 误差<8e−1685。699 个模式2…700的 Delta 均排除零；不是仅截断证据。

5. 真正可用的相消信息：Q_l=−(2l+3)(2l+5)Delta_(l+2)/Delta_l。在所有奇数101…697中，50<Q_l<100；但是偶数 Q_558=9.6478…、Q_560=−284.6449…、Q_562=139.7298…。所以固定正相位的全偶数归纳猜想已被本次完整载荷反驳，不能强行沿用。绝对值版条件仍未被这些点反驳，也仍未获全尾证明。

6. 后验探索：所有奇数101…699都有

       2e−16 < (-1)^((l+1)/2) Im(c_l)/l^15 < 4e−16.

   可尝试解释该结构，但15是看数据后选出的归一化。没有证明极限非零或未来仍满足此区间。另一必要条件是普通生成函数 sum Im(c_l) z^l 必须为整函数；证成实际有限半径奇性也足以排除光滑二阶迹。

请针对完整载荷证明或反驳上述无限尾条件/生成函数条件。继续增大有限模式上限、忽略beta/G、用单项非零代替完整残差，均不能闭合该箭头。即使成功，也仅排除当前固定tangent的C2辅助等数据族；不能扩张为原问题唯一性。

```


# Complete accompanying file: SCAN_ANALYSIS.json

```text
{
  "source_sha256": "3bc1ff99cbcaf44fde993639bc154171868151967802c5b26c62fa89ea66d55b",
  "scope": "Postprocessing the retained interval enclosures, finite window only.",
  "all_modes_2_through_700_defect_excludes_zero": true,
  "all_ratios_available": true,
  "negative_Q_rows": [
    {
      "l": 560,
      "available": true,
      "Q_signed_factorial_ratio": "[-284.644865123527481041084 +/- 2.85e-23]",
      "Q_gt_1": false,
      "Q_gt_10": false,
      "Q_gt_100": false,
      "z_two_step_growth": "[297342.181673309021022376 +/- 6.79e-20]",
      "z_two_step_growth_gt_1": true
    }
  ],
  "Q_not_above_one_rows": [
    {
      "l": 560,
      "available": true,
      "Q_signed_factorial_ratio": "[-284.644865123527481041084 +/- 2.85e-23]",
      "Q_gt_1": false,
      "Q_gt_10": false,
      "Q_gt_100": false,
      "z_two_step_growth": "[297342.181673309021022376 +/- 6.79e-20]",
      "z_two_step_growth_gt_1": true
    }
  ],
  "z_growth_not_above_one_rows": [],
  "even_absolute_Q_all_gt_1": true,
  "even_absolute_Q_all_gt_10": false,
  "even_absolute_Q_all_gt_30": false,
  "even_absolute_Q_all_gt_50": false,
  "even_absolute_Q_all_lt_100": false,
  "odd_absolute_Q_all_gt_1": true,
  "odd_absolute_Q_all_gt_10": true,
  "odd_absolute_Q_all_gt_30": true,
  "odd_absolute_Q_all_gt_50": true,
  "odd_absolute_Q_all_lt_100": true,
  "normalized_regular_odd_candidates": [
    {
      "l": 101,
      "signed_v_over_l15": "[2.76767224062136241e-16 +/- 4.67e-34]"
    },
    {
      "l": 151,
      "signed_v_over_l15": "[3.12737536641003636e-16 +/- 2.06e-34]"
    },
    {
      "l": 201,
      "signed_v_over_l15": "[2.53905346261051187e-16 +/- 4.50e-34]"
    },
    {
      "l": 251,
      "signed_v_over_l15": "[2.25764788593761286e-16 +/- 4.68e-34]"
    },
    {
      "l": 301,
      "signed_v_over_l15": "[2.20032479495702410e-16 +/- 2.75e-34]"
    },
    {
      "l": 351,
      "signed_v_over_l15": "[2.24023652920291121e-16 +/- 1.89e-34]"
    },
    {
      "l": 401,
      "signed_v_over_l15": "[2.30632774188000884e-16 +/- 2.11e-34]"
    },
    {
      "l": 451,
      "signed_v_over_l15": "[2.36555603141371530e-16 +/- 4.83e-34]"
    },
    {
      "l": 501,
      "signed_v_over_l15": "[2.40464483977359405e-16 +/- 2.27e-35]"
    },
    {
      "l": 551,
      "signed_v_over_l15": "[2.41984837200757614e-16 +/- 1.41e-34]"
    },
    {
      "l": 601,
      "signed_v_over_l15": "[2.41182769848548073e-16 +/- 3.02e-35]"
    },
    {
      "l": 651,
      "signed_v_over_l15": "[2.38311328664237495e-16 +/- 3.68e-34]"
    },
    {
      "l": 699,
      "signed_v_over_l15": "[2.33899910549376155e-16 +/- 2.74e-34]"
    }
  ],
  "odd_101_699_normalization_finite_enclosure_2e_16_to_4e_16": true,
  "near_even_sign_change": [
    {
      "l": 552,
      "available": true,
      "Q_signed_factorial_ratio": "[47.9164099476395221919155 +/- 9.04e-24]",
      "Q_gt_1": true,
      "Q_gt_10": true,
      "Q_gt_100": false,
      "z_two_step_growth": "[48636.2827031504389463745 +/- 2.89e-20]",
      "z_two_step_growth_gt_1": true
    },
    {
      "l": 554,
      "available": true,
      "Q_signed_factorial_ratio": "[43.1716230181485328923604 +/- 1.51e-23]",
      "Q_gt_1": true,
      "Q_gt_10": true,
      "Q_gt_100": false,
      "z_two_step_growth": "[44137.7906530385281409725 +/- 6.29e-21]",
      "z_two_step_growth_gt_1": true
    },
    {
      "l": 556,
      "available": true,
      "Q_signed_factorial_ratio": "[34.0886739999922289313239 +/- 3.69e-23]",
      "Q_gt_1": true,
      "Q_gt_10": true,
      "Q_gt_100": false,
      "z_two_step_growth": "[35103.2357435387138074051 +/- 2.50e-20]",
      "z_two_step_growth_gt_1": true
    },
    {
      "l": 558,
      "available": true,
      "Q_signed_factorial_ratio": "[9.64780372554260212595589 +/- 4.76e-24]",
      "Q_gt_1": true,
      "Q_gt_10": false,
      "Q_gt_100": false,
      "z_two_step_growth": "[10006.4292098709701132660 +/- 1.86e-20]",
      "z_two_step_growth_gt_1": true
    },
    {
      "l": 560,
      "available": true,
      "Q_signed_factorial_ratio": "[-284.644865123527481041084 +/- 2.85e-23]",
      "Q_gt_1": false,
      "Q_gt_10": false,
      "Q_gt_100": false,
      "z_two_step_growth": "[297342.181673309021022376 +/- 6.79e-20]",
      "z_two_step_growth_gt_1": true
    },
    {
      "l": 562,
      "available": true,
      "Q_signed_factorial_ratio": "[139.729813464878812365008 +/- 4.33e-22]",
      "Q_gt_1": true,
      "Q_gt_10": true,
      "Q_gt_100": true,
      "z_two_step_growth": "[147005.542003718497531493 +/- 1.57e-19]",
      "z_two_step_growth_gt_1": true
    },
    {
      "l": 564,
      "available": true,
      "Q_signed_factorial_ratio": "[97.4769069783743941838914 +/- 7.7e-25]",
      "Q_gt_1": true,
      "Q_gt_10": true,
      "Q_gt_100": false,
      "z_two_step_growth": "[103282.528528201711783712 +/- 3.29e-19]",
      "z_two_step_growth_gt_1": true
    },
    {
      "l": 566,
      "available": true,
      "Q_signed_factorial_ratio": "[85.1923320764046082815921 +/- 4.30e-23]",
      "Q_gt_1": true,
      "Q_gt_10": true,
      "Q_gt_100": false,
      "z_two_step_growth": "[90906.5620086936405430446 +/- 5.67e-21]",
      "z_two_step_growth_gt_1": true
    }
  ]
}

```


# Complete accompanying file: SCOPE.json

```text
{
  "terminal_verdict": "CHECKPOINT",
  "new_analytic_input": true,
  "fresh_native_verifier": false,
  "local_numerical_solves": 1,
  "all_degrees_asymptotic_or_nonexistence_proved": false,
  "new_results": [
    "Exact two-double-factorial normalization of the central range condition",
    "Exact full-load commutator decomposition and degree-lowering matrix, with projection selection rules",
    "A sufficient all-tail absolute-ratio inequality with a complete conditional proof",
    "A necessary entire generating-series condition for the regular coefficient sequence",
    "One full-tail-enclosed finite scan through degree 700",
    "A true negative Q at l=560, refuting the naive even fixed-positive-sign continuation"
  ],
  "unproved": [
    "The sufficient tail inequality for the actual infinite sequence beyond the scanned window",
    "A nonzero all-degree asymptotic for the complete two-radius load",
    "An actual finite-radius singularity of the regular-coefficient generating function",
    "Second-order nonexistence for this tangent",
    "Any third or later perturbation-order compatibility",
    "Either original fixed-plane alternative"
  ],
  "restrictions_observed": {
    "author_or_control_files_modified": false,
    "prior_audit_modified": false,
    "additional_model_or_paid_API_calls": false,
    "B_started": false,
    "native_submitted": false,
    "git_or_github_used": false,
    "packages_installed": false
  }
}

```


# Complete accompanying file: scan_rescaled_defect.py

```python
"""One bounded full-tail scan of the *two-radius* defect, not an asymptotic theorem.

The finite polynomial engine is the SHA-bound author probe up to its output
section, with only its input path and dense solver replaced. The replacement
is a pivot-certified Thomas solve of precisely the same tridiagonal system.
No author output path is executed. Infinite-load errors use the all-index
estimates of CORE_PROOF Sections 6.1-6.3, re-evaluated at the larger N.
"""
from pathlib import Path
from hashlib import sha256
from math import prod
import json, sys, time
from flint import arb, acb, fmpq, ctx

sys.stdout.reconfigure(encoding="utf-8")
root = Path(__file__).resolve().parent
target = root / "RESCALED_DEFECT_SCAN.json"
if target.exists():
    raise FileExistsError("The bounded scan already exists; retain its actual result.")
N = 1024
bits = 12288
last = 700
started = time.time()
source = (root / "snapshot/probe_second_order.py").read_text(encoding="utf-8")
engine = source.split("def brief(v):", 1)[0]
engine = engine.replace("base=Path('data/relay001/continuation_013_second_order.refs/c006')", "base=Path(" + repr(str(root / "snapshot/c006")) + ")")
lo = engine.index("for start in (2,3):")
hi = engine.index("Y=[acb(0),acb(0)]", lo)
band = '''for start in (2,3):
    inds=list(range(start,N+1,2)); n=len(inds)
    lower=[]; diag=[]; upper=[]; force=[]
    for i,j in enumerate(inds):
        e=tau[j]-tau[j-2].conjugate()
        assert not e.contains(0)
        lower.append(-arb(d[j-2])*delta[j-2]/e if i else acb(0))
        diag.append(1+(arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/e)
        upper.append(-(1+arb(d[j]))*delta[j]/e if i+1<n else acb(0))
        force.append((R[j-2]-R[j])/e)
    dd=diag.copy(); ff=force.copy()
    for i in range(1,n):
        assert not dd[i-1].contains(0)
        multiplier=lower[i]/dd[i-1]
        dd[i]-=multiplier*upper[i-1]
        ff[i]-=multiplier*ff[i-1]
    answer=[acb(0)]*n
    for i in range(n-1,-1,-1):
        assert not dd[i].contains(0)
        answer[i]=(ff[i]-(upper[i]*answer[i+1] if i+1<n else 0))/dd[i]
    for i,j in enumerate(inds):
        residual=diag[i]*answer[i]-force[i]
        if i: residual+=lower[i]*answer[i-1]
        if i+1<n: residual+=upper[i]*answer[i+1]
        assert residual.contains(0)
        S[j]=answer[i]
'''
engine = engine[:lo] + band + engine[hi:]
(root / "DERIVED_FINITE_ENGINE.py").write_text(engine, encoding="utf-8")
sys.argv = [str(root / "DERIVED_FINITE_ENGINE.py"), "--degree", str(N), "--bits", str(bits), "--max-mode", str(last), "--output", str(root / "UNUSED_OUTPUT.json")]
ns = {"__name__": "__main__"}
print(json.dumps({"stage": "start", "N": N, "bits": bits, "last_mode": last}), flush=True)
exec(compile(engine, str(root / "DERIVED_FINITE_ENGINE.py"), "exec"), ns)
print(json.dumps({"stage": "finite_engine_complete", "elapsed_seconds": time.time()-started}), flush=True)
a, b, S, Y, X = (ns[k] for k in ("a", "b", "S", "Y", "X"))
assert all(abs(v) < 10**6 for v in S)
assert a/b > arb(1)/2
def D(l): return prod(range(1, 2*l, 2))
def E(l): return D(l)*(2*l+1)
def A(j): return fmpq(16**j, D(j-1))
def H(l): return fmpq(8**(2*l+1), D(l)*E(l))
def erow(j): return 30*j*H(j-2)
J=N+1
eta=2000*(A(J)+erow(J)*10**6)
assert eta < 1
B=10**6+1
for p in range(6):
    assert fmpq((J+1)**p,J**p)*fmpq(16,2*J-1)<fmpq(1,2)
    assert fmpq((J+1)**(p+1),J**(p+1))*fmpq(64,(2*J-3)*(2*J-1))<fmpq(1,2)
def M(p):
    return 2*eta*sum(j**p for j in range(2,N+1))+4*J**p*(A(J)+erow(J)*B)
eK=arb(M(4)); eL=arb(3*M(5))
incident=fmpq(24*J**2*8**J,D(J))
assert fmpq((J+1)**2,J**2)*fmpq(8,2*J+1)<fmpq(1,2)
eP=arb(20*M(3)+incident)
errors=[]
for rad,jv,hv,hd,jd in [(a,ns['ja'],ns['ha'],ns['hda'],ns['jda']), (b,ns['jb'],ns['hb'],ns['hdb'],ns['jdb'])]:
    KN=sum((l**4*abs(Y[l]) for l in range(2,N+1)),arb(0))
    LN=sum((3*l**5*abs(Y[l]) for l in range(2,N+1)),arb(0))
    PN=sum((abs((2*l+1)*acb(0,1)**l*jd[l]+X[l]*hd[l]/ns['ha'][l]) for l in range(N+1)),arb(0))
    errors.append(2/abs(jd[1])*(eK*(PN+LN)+KN*(eP+eL)+eK*(eP+eL)))

def brief(v): return v.str(24)
def log10abs(v):
    return brief(abs(v).log()/arb(10).log()) if not v.contains(0) else None
ja,jb,ya,yb,ha=(ns[k] for k in ('ja','jb','ya','yb','ha'))
coeff={}
rows=[]
for l in range(2,last+1):
    da=ns['loads'][0][0][l].real+arb(0,(2*l+1)*errors[0]/2)
    db=ns['loads'][1][0][l].real+arb(0,(2*l+1)*errors[1]/2)
    yr=yb[l]/ya[l]
    defect=db-yr*da
    den=jb[l]-yr*ja[l]
    assert not den.contains(0)
    vi=defect/den
    ur=(da-ja[l]*vi)/ya[l]
    z=acb(ur,vi)*ha[l]
    coeff[l]=(defect,vi,z,da,db)
    rows.append({"l":l,"d_a":brief(da),"d_b":brief(db),"defect":brief(defect),
                 "regular_coefficient_v":brief(vi),"inner_z_log10abs":log10abs(z),
                 "defect_log10abs":log10abs(defect),
                 "inner_z_real":brief(z.real),"inner_z_imag":brief(z.imag),
                 "defect_excludes_zero":not defect.contains(0)})

ratios=[]
for l in range(100,last-1):
    dl=coeff[l][0]; dn=coeff[l+2][0]
    if dl.contains(0):
        ratios.append({"l":l,"available":False})
        continue
    q=-(2*l+3)*(2*l+5)*dn/dl
    zr=abs(coeff[l+2][2])/abs(coeff[l][2])
    ratios.append({"l":l,"available":True,"Q_signed_factorial_ratio":brief(q),
                   "Q_gt_1":q>1,"Q_gt_10":q>10,"Q_gt_100":q>100,
                   "z_two_step_growth":brief(zr),"z_two_step_growth_gt_1":zr>1})
output={"scope":"One finite-index window of full infinite-load enclosures and rescaled two-radius residuals; no claim for l>700 and no no-go theorem.",
        "N":N,"precision_bits":bits,"last_mode":last,
        "author_probe_source_sha256":sha256(source.encode('utf-8')).hexdigest(),
        "derived_finite_engine_sha256":sha256(engine.encode('utf-8')).hexdigest(),
        "finite_solver":"Pivot-certified interval Thomas elimination for each original parity tridiagonal block; residual enclosures checked.",
        "tail_error_eta":brief(arb(eta)),"central_sup_errors":[brief(e) for e in errors],
        "defect_definition":"Delta_l=d_b,l-[y_l(b)/y_l(a)]d_a,l",
        "Q_definition":"Q_l=-(2l+3)(2l+5) Delta_(l+2)/Delta_l",
        "rows":rows,"ratios":ratios,"elapsed_seconds":time.time()-started,
        "assertions_passed":True,"all_degree_asymptotic_proved":False}
target.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
chosen=[r for r in rows if r['l'] in (100,101,200,201,300,301,400,401,500,501,600,601,698,699,700)]
print(json.dumps({"stage":"complete","path":str(target),"eta":output['tail_error_eta'],"errors":output['central_sup_errors'],"chosen_rows":chosen,"chosen_ratios":[r for r in ratios if r['l'] in (100,101,200,201,300,301,400,401,500,501,600,601,698)],"elapsed_seconds":output['elapsed_seconds']},indent=2),flush=True)

```


# Complete accompanying file: DERIVED_FINITE_ENGINE.py

```python
"""Full polynomial quadratic loads for truncation diagnostics, NOT an infinite proof.
Arb/Acb interval arithmetic protects finite calculations. Missing infinite
tails are not certified by this exploratory script. Writes only this namespace.
"""
from pathlib import Path
import argparse, json, math, time
from flint import arb, acb, acb_mat, acb_poly, fmpq, ctx

parser=argparse.ArgumentParser()
parser.add_argument('--degree',type=int,default=64)
parser.add_argument('--bits',type=int,default=1536)
parser.add_argument('--max-mode',type=int,default=80)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
ctx.prec=args.bits
N=args.degree
base=Path('G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c013_second_order_asymptotic_audit\\snapshot\\c006')
cert=json.loads((base/'complex_dipole_certificate.json').read_text())

def interval(l,r):
    return arb(arb((l+r)/2),arb((r-l)/2))
def root(key):
    l=fmpq(cert[key]['left']); r=fmpq(cert[key]['right'])
    gl=arb(l).sin()-arb(l)*arb(l).cos()
    sl=1 if gl>0 else -1
    for _ in range(args.bits//2):
        m=(l+r)/2; x=arb(m); g=x.sin()-x*x.cos()
        sm=1 if g>0 else -1 if g<0 else 0
        if not sm: break
        if sl==sm: l=m
        else: r=m
    return interval(l,r)
a,b=root('root_a'),root('root_b')

def radial(z):
    # Stable Bessel J; Y upward recurrence remains stable at positive fixed z.
    jy=[(arb.pi()/(2*z)).sqrt()*acb(z).bessel_j(arb(2*l+1)/2).real for l in range(N+2)]
    yy=[-z.cos()/z,-z.cos()/z**2-z.sin()/z]
    for l in range(1,N+1): yy.append((2*l+1)*yy[-1]/z-yy[-2])
    hh=[acb(jy[l],yy[l]) for l in range(N+2)]
    hd=[-hh[1]]+[hh[l-1]-(l+1)*hh[l]/z for l in range(1,N+2)]
    jd=[-jy[1]]+[jy[l-1]-(l+1)*jy[l]/z for l in range(1,N+2)]
    return jy,yy,hh,hd,jd
ja,ya,ha,hda,jda=radial(a)
jb,yb,hb,hdb,jdb=radial(b)
tau=[hb[l]/ha[l] for l in range(N+2)]
delta=[z-z.conjugate() for z in tau]
d=[fmpq(l*(l-1),2*(2*l+1)) for l in range(N+2)]
ii=acb(0,1)
R=[(-ii)**l*(jb[l]-tau[l].conjugate()*ja[l])/2 for l in range(N+2)]
S=[acb(0) for _ in range(N+4)]
for start in (2,3):
    inds=list(range(start,N+1,2)); n=len(inds)
    lower=[]; diag=[]; upper=[]; force=[]
    for i,j in enumerate(inds):
        e=tau[j]-tau[j-2].conjugate()
        assert not e.contains(0)
        lower.append(-arb(d[j-2])*delta[j-2]/e if i else acb(0))
        diag.append(1+(arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/e)
        upper.append(-(1+arb(d[j]))*delta[j]/e if i+1<n else acb(0))
        force.append((R[j-2]-R[j])/e)
    dd=diag.copy(); ff=force.copy()
    for i in range(1,n):
        assert not dd[i-1].contains(0)
        multiplier=lower[i]/dd[i-1]
        dd[i]-=multiplier*upper[i-1]
        ff[i]-=multiplier*ff[i-1]
    answer=[acb(0)]*n
    for i in range(n-1,-1,-1):
        assert not dd[i].contains(0)
        answer[i]=(ff[i]-(upper[i]*answer[i+1] if i+1<n else 0))/dd[i]
    for i,j in enumerate(inds):
        residual=diag[i]*answer[i]-force[i]
        if i: residual+=lower[i]*answer[i-1]
        if i+1<n: residual+=upper[i]*answer[i+1]
        assert residual.contains(0)
        S[j]=answer[i]
Y=[acb(0),acb(0)]+[S[j]-S[j+2] for j in range(2,N+1)]
BY=[-j*(j-1)*Y[j]+2*(2*j+1)*sum(Y[j+2:N+1:2],acb(0)) for j in range(N+1)]
X=[BY[l].conjugate()-(2*l+1)*ii**l*ja[l] for l in range(N+1)]

x=acb_poly([0,1]); ss=acb_poly([1,0,-1]); zero=acb_poly([])
P=[acb_poly([1]),x]
for l in range(1,2*N+3): P.append(((2*l+1)*x*P[l]-l*P[l-1])*(acb(1)/(l+1)))
def conj(poly): return acb_poly([z.conjugate() for z in poly.coeffs()])
def imag(poly): return acb_poly([acb(z.imag) for z in poly.coeffs()])
def sum_poly(terms):
    z=acb_poly([])
    for t in terms: z+=t
    return z
def to_derivative_legendre(poly):
    rem=acb_poly(poly); deg=rem.degree(); cs=[acb(0)]*(deg+2)
    for l in range(deg+1,0,-1):
        basis=P[l].derivative(); c=rem[l-1]/basis[l-1]
        cs[l]=c
        rem-=c*basis
        # remove mathematically canceled leading coefficient exactly
        rem=acb_poly(rem.coeffs()[:l-1])
    return cs

loads=[]
for z,jv,hv,hd,jd in [(a,ja,ha,hda,jda),(b,jb,hb,hdb,jdb)]:
    T=[hv[l]/ha[l] for l in range(N+1)]
    K=sum_poly(T[l]*Y[l]*P[l].derivative().derivative() for l in range(2,N+1))
    L=sum_poly(hd[l]/ha[l]*Y[l]*P[l].derivative().derivative() for l in range(2,N+1))
    PR=sum_poly(((2*l+1)*ii**l*jd[l]+X[l]*hd[l]/ha[l])*P[l] for l in range(N+1))
    term1=K*PR; term2=ss*conj(K)*L
    central=imag((term1+term2)*(2/acb(jd[1])))
    cs=to_derivative_legendre(central)
    loads.append((cs,to_derivative_legendre(imag(term1*(2/acb(jd[1])))),to_derivative_legendre(imag(term2*(2/acb(jd[1]))))))


```


# Complete accompanying file: analyze_scan.py

```python
"""Read and summarize the one retained scan; does not rerun its solver."""
from pathlib import Path
from hashlib import sha256
import json, sys
from flint import arb, ctx
sys.stdout.reconfigure(encoding="utf-8")
ctx.prec=256
root=Path(__file__).resolve().parent
source=root/'RESCALED_DEFECT_SCAN.json'
data=json.loads(source.read_text(encoding='utf-8'))
rows={r['l']:r for r in data['rows']}
ratios=data['ratios']
def br(x): return x.str(18)
summary={
 'source_sha256':sha256(source.read_bytes()).hexdigest(),
 'scope':'Postprocessing the retained interval enclosures, finite window only.',
 'all_modes_2_through_700_defect_excludes_zero':all(r['defect_excludes_zero'] for r in data['rows']),
 'all_ratios_available':all(r['available'] for r in ratios),
 'negative_Q_rows':[r for r in ratios if r['available'] and arb(r['Q_signed_factorial_ratio'])<0],
 'Q_not_above_one_rows':[r for r in ratios if not r.get('Q_gt_1',False)],
 'z_growth_not_above_one_rows':[r for r in ratios if not r.get('z_two_step_growth_gt_1',False)],
}
for parity,name in [(0,'even'),(1,'odd')]:
 rr=[r for r in ratios if r['l']%2==parity]
 qs=[abs(arb(r['Q_signed_factorial_ratio'])) for r in rr if r['available']]
 summary[name+'_absolute_Q_all_gt_1']=all(q>1 for q in qs)
 summary[name+'_absolute_Q_all_gt_10']=all(q>10 for q in qs)
 summary[name+'_absolute_Q_all_gt_30']=all(q>30 for q in qs)
 summary[name+'_absolute_Q_all_gt_50']=all(q>50 for q in qs)
 summary[name+'_absolute_Q_all_lt_100']=all(q<100 for q in qs)
summary['normalized_regular_odd_candidates']=[]
for l in [101,151,201,251,301,351,401,451,501,551,601,651,699]:
 v=arb(rows[l]['regular_coefficient_v'])
 normalized=(-1)**((l+1)//2)*v/arb(l)**15
 summary['normalized_regular_odd_candidates'].append({'l':l,'signed_v_over_l15':br(normalized)})
oddnorm=[(-1)**((l+1)//2)*arb(r['regular_coefficient_v'])/arb(l)**15 for l,r in rows.items() if 101<=l<=699 and l%2]
summary['odd_101_699_normalization_finite_enclosure_2e_16_to_4e_16']=all(arb('2e-16')<v and v<arb('4e-16') for v in oddnorm)
summary['near_even_sign_change']=[r for r in ratios if r['l']%2==0 and r['available'] and not (arb(r['Q_signed_factorial_ratio'])>50 and arb(r['Q_signed_factorial_ratio'])<80)]
(root/'SCAN_ANALYSIS.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))

```


# Complete accompanying file: family.stdout.txt

```text
{
  "scope": "Entire homogeneous smooth physical tangent classification support: finite family plus exact all-tail constants, not fixed-plane uniqueness.",
  "arithmetic": "768-bit Arb/Acb; exact root intervals; exact rational tail checks",
  "root_certificate_sha256": "ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436",
  "finite_p_range": [
    0,
    125
  ],
  "finite_blocks": 252,
  "finite_inverse_rows": 8253,
  "uniform_finite_inverse_norm_bound": 1000,
  "finite_p_full_inverse_bound_after_written_tail_proof": 2000,
  "all_p_ge_126_full_inverse_bound_after_written_tail_proof": 2,
  "finite_to_infinite_tail_bound": "30*130*Hstar(128)<10^-200",
  "all_high_p_tail_bound": "30*128*Hstar(126)<10^-190",
  "assertions_passed": true,
  "elapsed_seconds": 1.2846152782440186
}

```


# Complete accompanying file: family.stderr.txt

```text

```


# Complete accompanying file: algebra_audit.stdout.txt

```text
{
  "exact_general_angular_checks": 888,
  "exact_full_commutator_checks": 5,
  "audit_manifest_entries_checked": 22,
  "all_staged_scan_rows_read_and_parsed": 699,
  "all_two_step_ratios_reconstructed": 599,
  "negative_Q": [
    {
      "l": 560,
      "Q": "[-284.64486512352748104109 +/- 5.98e-21]",
      "negative": true,
      "absolute_gt_one": true
    }
  ],
  "all_odd_saved_window_Q_between_50_and_100": true,
  "all_saved_window_abs_Q_gt_one": true,
  "scan_sha256": "3bc1ff99cbcaf44fde993639bc154171868151967802c5b26c62fa89ea66d55b",
  "scope": "Independent algebra and full stored-window inspection; relies on stated analytic bounds for the scan, does not prove an infinite tail.",
  "no_old_script_executed": true,
  "no_new_central_scan": true,
  "passed": true
}

```


# Complete accompanying file: algebra_audit.stderr.txt

```text

```


# Complete accompanying file: first_order_roots.stdout.txt

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: first_order_roots.stderr.txt

```text

```


# Complete accompanying file: global_family.stdout.txt

```text
{
  "arithmetic": "384-bit Arb/Acb, 240 exact-rational bisections per root",
  "root_count": 10,
  "records": [
    {
      "eta": -3,
      "roots": [
        {
          "n": 1,
          "left": "159856112484595183440418524846449191213007373605135395072804668373322093/27606985387162255149739023449108101809804435888681546220650096895197184",
          "right": "10230791199014091740186785590172748237632471910728665284659498775892613963/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-4.5451704882370440969062162735439304e-72 +/- 3.93e-108]",
          "right_phase": "[1.5003030358264511084847253839265298e-72 +/- 4.72e-107]",
          "radius": "[5.7904226137972729007756554431467075363616001526853512483716010717 +/- 3.56e-65]",
          "boundary_load": "[+/- 3.07e-72]"
        },
        {
          "n": 2,
          "left": "15887976295571453911393620961469442015198584208996621681678786785789856069/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "right": "992998518473215869462101310091840125949911513062288855104924174111866005/110427941548649020598956093796432407239217743554726184882600387580788736",
          "left_phase": "[-3.1993573683655574518451868741787652e-72 +/- 5.00e-107]",
          "right_phase": "[2.9503689646797809394089746458968514e-72 +/- 7.79e-109]",
          "radius": "[8.9922759090438216086055701668377551483530540712390695851295694565 +/- 1.22e-65]",
          "boundary_load": "[+/- 1.35e-72]"
        }
      ],
      "gap": "[3.201853295246548707829914723691047611991453918553718337 +/- 2.43e-55]"
    },
    {
      "eta": -1,
      "roots": [
        {
          "n": 1,
          "left": "1173120557084798194625417372503418809220512697255689011329575486654221115/220855883097298041197912187592864814478435487109452369765200775161577472",
          "right": "9384964456678385557003338980027350473764101578045512090636603893233768931/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-4.8670677465855701583471528988987083e-72 +/- 3.99e-107]",
          "right_phase": "[1.1456034455062527901016918221971592e-72 +/- 3.66e-107]",
          "radius": "[5.3117016428671724780213772942709756917428313442566674361075618037 +/- 2.86e-65]",
          "boundary_load": "[+/- 1.70e-72]"
        },
        {
          "n": 2,
          "left": "15058092782382823138161109765281797143891077549404320702596871097478823111/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "right": "7529046391191411569080554882640898571945538774702160351298435548739411561/883423532389192164791648750371459257913741948437809479060803100646309888",
          "left_phase": "[-5.1932665399415222947462524328190876e-72 +/- 3.17e-107]",
          "right_phase": "[9.4796288681590325664630925794317106e-73 +/- 1.26e-108]",
          "radius": "[8.5225784860284781258197218894315449175517555516794925485558200845 +/- 4.14e-65]",
          "boundary_load": "[+/- 1.01e-72]"
        }
      ],
      "gap": "[3.210876843161305647798344595160569225808924207422825112 +/- 4.49e-55]"
    },
    {
      "eta": 0,
      "roots": [
        {
          "n": 1,
          "left": "3969583655777030562784052940077373643100795942249374408150678584350728743/883423532389192164791648750371459257913741948437809479060803100646309888",
          "right": "7939167311554061125568105880154747286201591884498748816301357168701457497/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-6.1858081544622545157503345876392927e-73 +/- 4.96e-108]",
          "right_phase": "[5.3134012261520925780822030583712852e-72 +/- 4.15e-107]",
          "radius": "[4.4934094579090641753078809272803220822155838722900408028958239619 +/- 2.70e-65]",
          "boundary_load": "[+/- 1.36e-72]"
        },
        {
          "n": 2,
          "left": "13649338532767209625906718162555826878156872750271912123418288596855187023/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "right": "6824669266383604812953359081277913439078436375135956061709144298427593517/883423532389192164791648750371459257913741948437809479060803100646309888",
          "left_phase": "[-1.2966102613174467444031915914215854e-72 +/- 2.66e-107]",
          "right_phase": "[4.8265680995862905071156750995125395e-72 +/- 3.70e-107]",
          "radius": "[7.7252518369377071641950689330629866263781593046107911866493282167 +/- 2.97e-65]",
          "boundary_load": "[+/- 6.61e-73]"
        }
      ],
      "gap": "[3.231842379028642988887188005782664544162575432320750384 +/- 2.47e-55]"
    },
    {
      "eta": 1,
      "roots": [
        {
          "n": 1,
          "left": "1616796289105571646625949295055363456602400760555847645100828018161260511/441711766194596082395824375185729628956870974218904739530401550323154944",
          "right": "6467185156422286586503797180221453826409603042223390580403312072645042055/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-4.5095416115488703745083069413211378e-72 +/- 2.27e-107]",
          "right_phase": "[1.2838251439924909250590204314629701e-72 +/- 4.10e-107]",
          "radius": "[3.6602970824944974953817609880528429098144001550725644066344125068 +/- 2.67e-65]",
          "boundary_load": "[+/- 2.64e-72]"
        },
        {
          "n": 2,
          "left": "6117861726329974151592436088700538674858935327607041718132099109730416031/883423532389192164791648750371459257913741948437809479060803100646309888",
          "right": "12235723452659948303184872177401077349717870655214083436264198219460832073/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-2.9999626121978779857406422531432274e-72 +/- 1.91e-107]",
          "right_phase": "[3.0986511262551618124917552623307233e-72 +/- 2.53e-107]",
          "radius": "[6.9251740552851275750905130561585122556501043842501556070433893427 +/- 1.09e-65]",
          "boundary_load": "[+/- 8.59e-73]"
        }
      ],
      "gap": "[3.264876972790630079708752068105669345835704229177591200 +/- 4.09e-55]"
    },
    {
      "eta": 3,
      "roots": [
        {
          "n": 1,
          "left": "174285312151367311483542484399801888131300580984633843546640535646275585/55213970774324510299478046898216203619608871777363092441300193790394368",
          "right": "5577129988843753967473359500793660420201618591508282993492497140680818731/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-3.1818713359347702873765366437246095e-73 +/- 3.55e-108]",
          "right_phase": "[5.3397419049054490001451658507440845e-72 +/- 5.00e-107]",
          "radius": "[3.1565437099918399094506951284021492005842383111577366283915858969 +/- 1.15e-65]",
          "boundary_load": "[+/- 6.87e-72]"
        },
        {
          "n": 2,
          "left": "2849548272628399211591541706244599597028345359365798538616834640120362347/441711766194596082395824375185729628956870974218904739530401550323154944",
          "right": "11398193090513596846366166824978398388113381437463194154467338560481449399/1766847064778384329583297500742918515827483896875618958121606201292619776",
          "left_phase": "[-2.3589083463147001610119486232952148e-72 +/- 2.05e-107]",
          "right_phase": "[3.7207853563651793535960546765128701e-72 +/- 3.31e-107]",
          "radius": "[6.4511486691369479019593411326376305944962881380910665502615775914 +/- 5.04e-66]",
          "boundary_load": "[+/- 2.17e-72]"
        }
      ],
      "gap": "[3.294604959145107992508646004235481393912049826933329922 +/- 1.31e-55]"
    }
  ],
  "passed": true,
  "scope": "Ten rigorous auxiliary root brackets. The all-real-eta proof is the exact monotone phase identity in CORE_PROOF Section 5. The incident is fixed U0, not a plane wave.",
  "native_verifier_invoked": false
}

```


# Complete accompanying file: global_family.stderr.txt

```text

```


# Fresh complete verification boundary

The acceptance target is the ENTIRE six-item NORMALIZED_STATEMENT.md, SHA256 580127d1fc574e755092f03f07b98b80b7defe86fa3d8ff822f9bbd7b42d1093, together with the ENTIRE unchanged final author PROOF, SHA256 0b8d9ab0d12713a46851c03c15f761c480cc333b82074449e88a69ac403b274d, and the COMPLETE explicit DERIVATIVE_NOTATION_CLARIFICATION.md. The original author STATEMENT is appended solely as preserved history, not as a literal acceptance target; its one-paragraph correction is disclosed by the complete diff and NORMALIZATION_BINDING. No frozen author byte has been changed. Check the whole normalized theorem, not merely this repair. Read all retained M78 statement/proof sources, complete new helper proof, complete finite-family source and every one of its 8253 certified inverse-row bounds, all ten new CORE_PROOF sections and the complete accompanying files. Read or independently reconstruct the full relevant proofs of every load-bearing dependency. An old verifier outcome, author/helper agreement, finite diagnostic or reported exit code is not a proof premise.

The original STATEMENT item 1 and CORE (13) call Wp_beta a first tangent despite the opening definition of the actual W. This conflict is explicitly corrected for the submitted theorem: W_beta=(Wp-U0)+i beta h1 Psi is the ACTUAL total first derivative, and Wp_beta:=W_beta+U0=Wp+i beta h1 Psi is its shifted representative. Check the complete one-location raw-byte amendment and the accompanying affine-classification and second-trace derivation. Determine whether the unchanged full original proof actually supports this corrected statement; report any remaining mismatch rather than silently repairing it. The whole linear incident path (1-epsilon)U0+epsilon exp(i x_z) is prescribed, so v''=0 and Z is outgoing. Fixing only v' and permitting another second incident derivative is a different problem. Check the subtraction throughout, including the -2f term in gamma=g-2f-2f^2/R, the complete radial derivative and every mixed quadratic term. Distinguish the arbitrary real scalar beta from the positive radial multiplier beta_l.

Audit the exhaustive homogeneous physical tangent classification, with no angular ansatz: fixed-azimuth smooth spherical coefficients and their derivative-Legendre norm/completeness, rapid coefficient decay and global polar factorization; all azimuth pairs (-p,p+2), m=1 as the unique unpaired sector, the exact all-degree angular identity and parity-tail subtraction, both recovered low rows, and the precise bounded sequence space. Check every e_j denominator, all 252 finite parity blocks for p=0,...,125 and all 8253 inverse-row bounds, the omitted finite-to-tail couplings, exact factorial constants and Neumann estimates, and the UNIFORM all-p>=126/all-index bridge. A finite matrix family is not a proof for the remaining azimuths or angular degrees. Check all low radial nonresonances and the l>=8 energy exclusion, outgoing radiation and the role of the two other l=1 azimuths. Verify that no smooth pole-supported field or additional incident/tangential/reparametrization freedom was hidden.

Check the exact global auxiliary family for EVERY real eta, not just ten numerical brackets: c=-eta/(eta+i), the phase identity and the unique positive roots R_n-arctan R_n=n*pi-arctan eta, strict ordering and gap>pi, global real analyticity, complete zero traces on both spheres, the common outgoing scattered field and physical exterior uniqueness, and both derivatives at zero. Its incident is the fixed Herglotz field U0; it does not produce a plane-wave pair.

Verify the full quadratic beta-invariance in BOTH directions. Retain all of J0,J2,J1, the complete incident residual G, both radii, all polar factors and the central degree-1 correction -2 beta^2 h1 Psi. Bounded invertibility alone does not prove preservation of entire forcing: check the explicit supergeometric tail estimate, recovery of every low row and the complete outgoing reconstruction including radial/angular derivatives, Sommerfeld condition and far-field limit. Check the real smooth acceleration correction and affine bijection with gamma. It is the COMPLETE formal boundary-jet problem, not only its high central projection, that is claimed invariant.

Verify the full central load commutator identity, radial symbol convention and Wronskian sign, exact diagonal cancellation and all strictly degree-lowering terms, the Gaunt normalization and selection rules, BOTH imaginary-DtN products including low-high terms, the incident residual, and two-radius subtraction. Check the exact elimination formula for z_l, eventual nonvanishing/sign of y_l(a), fixed-radius factorial asymptotics, the limit of the normalization factor, and both directions of rapid-decrease equivalence for the ACTUAL complete residual Delta_l/chi_l. A pointwise sign of one summand or a finite scan cannot settle this sequence.

Completely recheck the retained M78 bridge from its actual infinite first-order solution to the mode-200 bound, including finite inverse residual and analytic weighted tails, both full quadratic products, polynomial projection, determinant conditioning and the final entrywise Acb magnitude guard. The final source, not its retained pre-strengthening v1, controls that claim. Then check the new EXACT projection identities giving the normalized L2 acceleration >10^319 for EVERY real beta with no magnitude bound. Do not substitute a uniform bound on the full beta-growing load or acceleration shift. Check normalization, Cauchy-Schwarz and scaling by 1/k.

Audit the exact auxiliary Delta_l=chi_l countertest: entire data and generating function, z_l tending to 1, Q_l tending to zero, low compatibility and failure of smooth trace. These are counterexamples to proposed converses only; they are not the actual quadratic load. Inspect the supplied finite-scan contrary claim Q560<0, its full authored analysis/source/bindings and the complete current audit report. The author's inspection of 699 rows/599 ratios is reported historical activity; it is not a claim that this verifier directly read all 699 numerical rows. The full stored scan is preserved in the export, outside this direct request. Record any newly read or reconstructed evidence precisely. No saved window, odd fitted exponent, or arbitrarily huge finite coefficient establishes an infinite obstruction. Preserve the helper's original 2044-count code/report and corrected 2144-count code/report; assess the exact change and all current assertions, without treating a reporting correction as an algebra failure.

The scoped endpoint is exhaustive physical first-tangent classification, the global fixed-U0 auxiliary family, full beta-invariant second-order range criterion and uniform necessary acceleration bound. The ACTUAL Delta_l/chi_l rapid-decrease assertion and its negation remain UNRESOLVED. No smooth jet for that actual load, nonlinear persistence, continuation to epsilon=1, unrestricted fixed-incidence uniqueness, or exact coefficient-one fixed-plane counterexample is claimed. Check general k,d scaling and preserve the exact original admissible class and quantifiers.

Primary-source hypotheses and uses must be checked from complete relevant proofs, not search snippets. Retained Kirsch is only the identified first-order interpretation; the electromagnetic or contextual papers are not nonlinear existence premises. Check the stated DLMF real-positive-radius, integer-order conventions and full finite Hankel identity/recurrence derivations. The public packet excludes complete third-party PDFs/fulltext and raw search-result blocks; private full-source hashes and authored source-use records bind their scope.

The direct request includes the COMPLETE 8253-row strict-integer certificate, its controlling matrix/certificate source and exact root data, not either redundant 568 kB full-family JSON. Independently recompute EVERY actual inverse row with sufficient rigorous interval precision and compare EACH row against its corresponding recorded strict integer, preserving p/parity/index ordering. Comparing hashes, checking only the maximum, or trusting the author's compression/replay report is insufficient. The two complete full-family Arb JSON files are preserved in the public export, but this request does not claim the verifier directly read them. The stored 699-row scan is also exported in full; its source/hash and complete authored inspection/report are supplied as finite opposing evidence rather than as a load-bearing infinite-tail theorem.

Any independent certificate replay must reconstruct the required generation-style data/relay001/continuation_013_central_range.refs/c006 and audit layouts in a NEW verifier-private workspace. Sources write beside themselves or into cwd; never replay into frozen author, helper, old dependency, or public directories. The assembled mathematical sections normalize line endings and computational trailing whitespace as the author's assembler specifies; source-to-export copies remain byte-exact. Use existing installed tools only. Requested Astra/ultra for all authorized roles; effective backend remains UNVERIFIED absent actual attestation. No downgrade, B, installation/upgrade, purchase/redemption/extra paid API, Goal, Git, publication, merge or Lean claim. Root owns the single fresh request. This mechanical preparation is not native verification.



Use AGENTS.md to verify the above proof for the statement.
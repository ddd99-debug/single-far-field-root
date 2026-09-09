Run_id: 20260909T091155Z_c41ea51076f1. Statement: # Full second-order complex-dipole calculation: normalized scoped claim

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
. Proof:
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


# Complete accompanying file: COMPARISON.md

```text
# Targeted retained-proof comparison and new delta

The complete current input was read and only its new memory namespace was
initialized. The lead preliminary judgment was saved at
2026-09-09T08:17:27.539416+00:00 before the new retained-proof reading. It
explicitly proposed the full second-order Taylor load with real accelerations
and did not presume a no-go. Earlier native memory and both frozen passes
were not initialized or edited again.

Read completely: c006's eleven-section complex first-order construction,
exact finite certificate source and all inverse row data, replay source and
data, topology addendum, higher-order note, radial V2 and V1-to-V2 explanation,
source audit and access supplement, reproduction instructions; the complete
staged comparison RESULT and NEXT_NATIVE_BRIEF. A long first read of the
construction was split and the remainder was reread to avoid truncation.
The obsolete radial V1 reference in old STATEMENT is superseded by V2. The
source manifest is metadata, not mathematical authority or an imported proof.

The first-order proof is substantively used: it fixes the exact infinite
X,Y, their normalization and supergeometric regularity, plus a full H inverse
bound used in the new quadratic tail error. The old finite matrix certificate
alone is insufficient; the retained all-index estimates are included. Fresh
replays of that certificate write only new destinations.

The higher-order note was correct about the full load, the interpolation
distinction and possible cancellation. Its first-order tail asymptotic did
not evaluate the second-order central sequence. This pass computes the full
quadratic products, proves low flux compatibility independently, solves the
different side operator with a NEW certificate, and certifies a coefficient
of the entire load with omitted-tail control. The remaining high-mode regularity
question is stated as an exact necessary-and-sufficient criterion.

The radial V2 obstruction assumes constant-phase real angular behavior;
the complex Psi base does not have that property. It cannot exclude this
tangent. The c011 hidden-component collar is pair dependent and empty for
strictly nested obstacles; the base pair has no visible contact to which
M61 applies. Neither result is imported as a restriction or theorem here.
Kirsch's normal-velocity formula is the relevant first-order fact; arbitrary
ambient vector-field injectivity would fail for tangential deformations and
is not used. No full fresh c011/M61 proof is claimed to have been independently
verified in this pass; their comparison scopes are enough because no such
theorem is a premise.

Both earlier c013 passes stay terminal and frozen. M77's complete earlier
packet was pending at input; this author neither polled nor duplicated that
verification. Its auxiliary torus eigenfunctions, root's hemisphere work and
their possible future verdicts contribute no physical realization premise.

The new result remains exploratory at the nonlinear-jet level. It has not
changed the obstacle class, fixed incidence, incident amplitude, full complex
data, or original alternatives. The new acceleration lower bound is an
opposing test of this tangent, not an added hypothesis on the target.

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


# Complete accompanying file: SOURCES.md

```text
# Read and source coverage

Full new input: `data/relay001/continuation_013_second_order.md`.
Native memory initialized in `relay001/continuation_013_second_order` before
reasoning. The already-read native immediate-conclusions, search-math-results,
and counterexample skills govern this continuation; no outside-workspace
skill file was accessed.

Complete staged first-order mathematics read:

- c006/STATEMENT.md, with its obsolete V1 filename not followed as authority.
- c006/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, all eleven sections.
- c006/certify_complex_dipole.py and complete complex_dipole_certificate.json,
  including both 64-row inverse enclosures and root/tail metadata.
- c006/HIGHER_ORDER_ASYMPTOTIC_NOTE.md.
- c006/FAR_FIELD_TOPOLOGY_ADDENDUM.md.
- c006/SOURCE_AUDIT.md and SOURCE_ACCESS_SUPPLEMENT.md.
- c006/RADIAL_FIRST_ORDER_OBSTRUCTION_V2.md and REPRODUCE.md.
- comparison/NEXT_NATIVE_BRIEF.md and relevant complete comparison sections
  on c006, flux-source limitation, c011 and M61 scope, and primary-source scope.

No certificate was treated as an infinite proof by itself. The dependency is
the first-order proof plus certificate plus all-tail argument. No earlier
script or module was imported or executed. No bytecode was generated in an
earlier folder. Staged labels and pending root verifications are not premises.

Fresh primary literature downloaded into this folder:

1. Kirsch, *The domain derivative and two applications in inverse scattering
   theory*, Inverse Problems 9 (1993), 81–96.
   URL: https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf
   Files: KIR93.pdf and KIR93.txt, extracted with installed Poppler.
   Read: complete Theorem 2.1 and proof, printed pp.83–87, with fixed-domain
   variational definitions. Applied scope is first-order physical shape
   derivative only. Its general vector-field injectivity wording is not used.
2. Bao, Ma, Lai, Li, *Shape Taylor expansion for wave scattering problems*,
   arXiv:2501.03719, https://arxiv.org/abs/2501.03719
   Files: 2501.03719.pdf and 2501.03719.txt, extracted with installed Poppler.
   Read: definitions/velocity conventions, the complete Dirichlet Theorem 3.3
   proof through its general-normal extension, and acoustic Section 5.1.
   Use: contextual comparison of repeated boundary differentiation. The literal
   one-parameter graph Taylor calculation is proved independently here; no
   mixed-parameter derivative convention, existence or convergence theorem from
   this source is needed by the helper result.

Native theorem searches were actually made for second-order Helmholtz
compatibility and flux. Returned quad-curl, convected-wave Green formulas and
Aharonov–Bohm eigenvalue identities do not instantiate this problem and were
not imported. Web fallback located the two primary works above. No secondary
summary was used as proof evidence. `NATIVE_SEARCH_RESPONSE.json` preserves
the actual returned native search content.

Comparison with the retained note: its full quadratic bracket and interpolation
warning are reused and checked directly. Its unproved historical reference to
an m=1 flux condition is replaced here by the complete exact proof, projection
constants and acceleration construction. Its high-order tail asymptotic does
not imply a second-order obstruction, and was not used to infer one.

No new dependency on another simultaneous lane was introduced. No fresh
verification, formal proof, installation, publication, or original-goal claim
was made by this helper.

```


# Complete accompanying file: exact_algebra_checks.py

```python
"""Exact checks of second-order normalization; no frozen code imports."""
from fractions import Fraction as F
from pathlib import Path
import json

class Q:
    def __init__(self,r=0,i=0): self.r,self.i=F(r),F(i)
    def __add__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        return Q(self.r+o.r,self.i+o.i)
    __radd__=__add__
    def __neg__(self): return Q(-self.r,-self.i)
    def __sub__(self,o): return self+-o if isinstance(o,Q) else self+Q(-o)
    def __rsub__(self,o): return Q(o)+-self
    def __mul__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        return Q(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        den=o.r**2+o.i**2
        z=self*o.conj()
        return Q(z.r/den,z.i/den)
    def __pow__(self,n):
        z=Q(1)
        for _ in range(n): z=z*self
        return z
    def conj(self): return Q(self.r,-self.i)
    def norm2(self): return self.r**2+self.i**2
    def __eq__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        return self.r==o.r and self.i==o.i

checks=0
samples=[]
# Rational circle and polar points; Ψ has modulus σ.
for psi in (Q(F(12,25),F(16,25)),Q(F(-3,5),F(4,5)),Q(0)):
    sig2=psi.norm2()
    for n in range(1,13):
        kap=F((-1)**n*(n+1),n+2)
        radius=F(n+3,2)
        kval=Q(F(n,3),F(2-n,5))
        pval=Q(F(2*n+1,7),F(n+4,9))
        lval=Q(F(1-n,4),F(3*n,8))
        speed=-(psi*kval+psi.conj()*kval.conj())/kap
        assert speed.i==0
        checks+=1
        derivative=pval+psi**2*lval
        full=-2*speed*derivative
        factored=(2/kap)*(psi.conj()*kval.conj()*pval
                  +psi*(kval*pval+sig2*kval.conj()*lval)
                  +psi**3*kval*lval)
        assert full==factored
        checks+=1
        accel=F(n-2,7)
        gamma=Q(accel)-2*speed-2*speed**2/radius
        direct=-2*speed*(derivative-kap*psi)
        direct=direct+(2*kap/radius)*speed**2*psi-kap*accel*psi
        adjusted=full-kap*gamma*psi
        assert direct==adjusted
        checks+=1

# Projection moments evaluated by exact polynomial integration.
moment2=F(2)-F(2,3)
moment4=F(2)-2*F(2,3)+F(2,5)
assert moment2==F(4,3)
assert moment4==F(16,15)
assert F(3,4)*moment4==F(4,5)
checks+=3

# Both dipole projections match once R² Im I_R is conserved.
moment=F(13,7)
c=-F(3,2)*moment
for radius,kap,re_i,dload in (
    (F(9,2),F(-2,9),F(5,3),Q(F(3,2),F(-2,7))),
    (F(31,4),F(4,31),F(-7,5),Q(F(-5,4),F(11,9)))):
    ival=Q(re_i,moment/radius**2)
    hload=(F(3,2)/kap)*ival
    yval=-1/(radius**2*kap)
    acoef=hload.r/kap
    bcoef=(F(5,4)/kap)*dload.conj()
    assert hload-kap*acoef==Q(0,c*yval)
    assert dload-(F(4,5)*kap)*bcoef.conj()==0
    checks+=2

# Exact arbitrary-radial-data Wronskian test, not a Bessel approximation.
for n in range(1,30):
    radius=F(n+1,3)
    jval,yval,jprime=F(n+2,5),F(3*n-1,7),F(2*n+3,11)
    yprime=(1/radius**2+jprime*yval)/jval
    hval,hprime=Q(jval,yval),Q(jprime,yprime)
    pcoef=Q(F(n-3,2),F(n+2,3))
    ucoef=Q(F(2-n,5),F(n+7,13))
    wave=pcoef*jval+ucoef*hval
    d_wave=pcoef*jprime+ucoef*hprime
    flux=radius**2*(wave.conj()*d_wave).i
    expected=ucoef.norm2()+(pcoef.conj()*ucoef).r
    assert flux==expected
    checks+=1

out={"arithmetic":"fractions.Fraction; exact Gaussian rational pair arithmetic",
     "assertions_passed":checks,
     "scope":"Finite exact algebra/normalization identities. Not an infinite-system numerical certificate or full second-order realization.",
     "projection_constants":{"central":"3/4","side_dipole":"4/5"},
     "quadratic_path":"R+epsilon*f+epsilon^2*g/2; U0+epsilon*(Wp-U0)+epsilon^2*Z/2",
     "tested":"full load; interpolation adjustment; low paired projections; radial flux"}
dest=Path(__file__).resolve().parent/"EXACT_ALGEBRA_OUTPUT.json"
dest.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out,indent=2))

```


# Complete accompanying file: EXACT_ALGEBRA_OUTPUT.json

```text
{
  "arithmetic": "fractions.Fraction; exact Gaussian rational pair arithmetic",
  "assertions_passed": 144,
  "scope": "Finite exact algebra/normalization identities. Not an infinite-system numerical certificate or full second-order realization.",
  "projection_constants": {
    "central": "3/4",
    "side_dipole": "4/5"
  },
  "quadratic_path": "R+epsilon*f+epsilon^2*g/2; U0+epsilon*(Wp-U0)+epsilon^2*Z/2",
  "tested": "full load; interpolation adjustment; low paired projections; radial flux"
}

```


# Complete accompanying file: exact_side_algebra.py

```python
"""Exact rational side angular identity and tridiagonal reduction checks.
The all-degree proofs are in CORE_PROOF.md; finite tests are adversarial checks.
"""
from flint import fmpq, fmpq_poly
from pathlib import Path
import json
x=fmpq_poly([0,1]); ss=fmpq_poly([1,0,-1])
P=[fmpq_poly([1]),x]
for l in range(1,150):
    P.append(((2*l+1)*x*P[l]-l*P[l-1])*fmpq(1,l+1))
for l in range(3,151):
    lhs=ss*P[l].derivative().derivative().derivative()
    rhs=-(l-1)*(l-2)*P[l].derivative()
    for j in range(1,l,2) if l%2 else range(2,l,2):
        rhs+=4*(2*j+1)*P[j].derivative()
    assert lhs==rhs
# Test the residual-difference formula over exact rational arbitrary data.
# Since the formula is polynomial-linear in tau,bar_tau,S,R, independent
# rational tau and bar_tau make this a stronger algebraic normalization check.
S={j:fmpq(2*j+1,j*j+3) for j in range(3,23)}
ta={j:fmpq(j+1,j+3) for j in range(1,25)}
tb={j:fmpq(j-2,2*j+5) for j in range(1,25)}
rr={j:fmpq(j-4,3*j+7) for j in range(1,25)}
def s(j): return S.get(j,fmpq(0))
def d(j): return fmpq((j-1)*(j-2),4*(2*j+1))
def Y(j): return s(j)-s(j+2)
def residual(j):
    return sum(((ta[l]-tb[j])*Y(l) for l in range(j+2,23,2)),fmpq(0))-d(j)*(ta[j]-tb[j])*Y(j)-rr[j]
for j in range(3,23):
    e=ta[j]-tb[j-2]
    dd=ta[j]-tb[j]; prev=ta[j-2]-tb[j-2]
    hs=(e+d(j)*dd+d(j-2)*prev)*s(j)-d(j-2)*prev*s(j-2)-(1+d(j))*dd*s(j+2)
    assert residual(j-2)-residual(j)==hs-(rr[j-2]-rr[j])
result={'angular_identity_degrees':[3,150],'angular_checks':148,'residual_difference_checks':20,
        'arithmetic':'exact rational fmpq polynomial and scalar arithmetic','passed':True,
        'scope':'Finite normalization checks; all-index induction and infinite estimates are written separately.'}
dest=Path(__file__).resolve().parent/'EXACT_SIDE_ALGEBRA.json'
if dest.exists(): raise FileExistsError(dest)
dest.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))

```


# Complete accompanying file: EXACT_SIDE_ALGEBRA.json

```text
{
  "angular_identity_degrees": [
    3,
    150
  ],
  "angular_checks": 148,
  "residual_difference_checks": 20,
  "arithmetic": "exact rational fmpq polynomial and scalar arithmetic",
  "passed": true,
  "scope": "Finite normalization checks; all-index induction and infinite estimates are written separately."
}

```


# Complete accompanying file: REPLAY_REPORT.json

```text
{
  "runs": [
    {
      "name": "first_order_replay",
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\data\\relay001\\continuation_013_second_order.refs\\c006\\certify_complex_dipole.py",
        "--output",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_second_order\\fresh_first_order_certificate_replay.json"
      ],
      "started_utc": "2026-09-09T08:42:46.465258+00:00",
      "exit_code": 0,
      "stdout": "logs\\relay001\\continuation_013_second_order\\first_order_replay.stdout.txt",
      "stderr": "logs\\relay001\\continuation_013_second_order\\first_order_replay.stderr.txt"
    },
    {
      "name": "side_operator_replay",
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_second_order\\certify_side_operator.py",
        "--output",
        "SIDE_OPERATOR_REPLAY.json"
      ],
      "started_utc": "2026-09-09T08:42:46.585044+00:00",
      "exit_code": 0,
      "stdout": "logs\\relay001\\continuation_013_second_order\\side_operator_replay.stdout.txt",
      "stderr": "logs\\relay001\\continuation_013_second_order\\side_operator_replay.stderr.txt"
    },
    {
      "name": "full_load_replay",
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_second_order\\certify_second_order_load.py",
        "--prefix",
        "FULL_LOAD_REPLAY"
      ],
      "started_utc": "2026-09-09T08:42:46.709953+00:00",
      "exit_code": 0,
      "stdout": "logs\\relay001\\continuation_013_second_order\\full_load_replay.stdout.txt",
      "stderr": "logs\\relay001\\continuation_013_second_order\\full_load_replay.stderr.txt"
    }
  ],
  "comparisons": {
    "first_order_full_json_equal": true,
    "side_operator_full_json_equal": true,
    "full_load_all_math_fields_equal": true,
    "full_load_finite_json_equal": true
  },
  "passed": true,
  "native_verifier_invoked": false
}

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


# Complete accompanying file: certify_second_order_load_v1.py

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
assert max(abs(v) for v in S)<10**6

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


# Complete accompanying file: first_order_replay.stdout.txt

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


# Complete accompanying file: first_order_replay.stderr.txt

```text

```


# Complete accompanying file: side_operator_replay.stdout.txt

```text
{
  "assertions_passed": true,
  "finite_inverse_bound": 1000,
  "full_inverse_bound_after_tail_proof": 2000,
  "output": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_second_order\\SIDE_OPERATOR_REPLAY.json"
}

```


# Complete accompanying file: side_operator_replay.stderr.txt

```text

```


# Complete accompanying file: full_load_final_replay.stdout.txt

```text
{
  "N": 448,
  "bits": 4096,
  "rows": [
    {
      "l": 1,
      "resonant_defect": "[+/- 7.86e-678]"
    },
    {
      "l": 2,
      "forced_inner_trace_abs_log10": 3.515917845739701,
      "forced_far_coefficient_abs_log10": 4.134278456599459
    },
    {
      "l": 3,
      "forced_inner_trace_abs_log10": 2.9170150278077687,
      "forced_far_coefficient_abs_log10": 3.4911822967459645
    },
    {
      "l": 4,
      "forced_inner_trace_abs_log10": 1.7643143729158384,
      "forced_far_coefficient_abs_log10": 2.2574291932627797
    },
    {
      "l": 5,
      "forced_inner_trace_abs_log10": 1.912689882880781,
      "forced_far_coefficient_abs_log10": 2.256546044998588
    },
    {
      "l": 10,
      "forced_inner_trace_abs_log10": 3.588838127918084,
      "forced_far_coefficient_abs_log10": 1.7123317467718298
    },
    {
      "l": 15,
      "forced_inner_trace_abs_log10": 8.636878104053013,
      "forced_far_coefficient_abs_log10": 3.1331726360540273
    },
    {
      "l": 20,
      "forced_inner_trace_abs_log10": 14.85432249113598,
      "forced_far_coefficient_abs_log10": 4.9402758596969365
    },
    {
      "l": 30,
      "forced_inner_trace_abs_log10": 27.033453082974482,
      "forced_far_coefficient_abs_log10": 6.7231578754227375
    },
    {
      "l": 40,
      "forced_inner_trace_abs_log10": 41.40225663814514,
      "forced_far_coefficient_abs_log10": 9.200398842340293
    },
    {
      "l": 50,
      "forced_inner_trace_abs_log10": 55.90590253823874,
      "forced_far_coefficient_abs_log10": 10.707516123189043
    },
    {
      "l": 60,
      "forced_inner_trace_abs_log10": 70.95420860562623,
      "forced_far_coefficient_abs_log10": 11.881054911195047
    },
    {
      "l": 70,
      "forced_inner_trace_abs_log10": 86.52048075573956,
      "forced_far_coefficient_abs_log10": 12.843212239596419
    },
    {
      "l": 79,
      "forced_inner_trace_abs_log10": 99.23435670728756,
      "forced_far_coefficient_abs_log10": 11.877567109599605
    },
    {
      "l": 80,
      "forced_inner_trace_abs_log10": 102.56038342203748,
      "forced_far_coefficient_abs_log10": 13.655124398187487
    },
    {
      "l": 100,
      "forced_inner_trace_abs_log10": 135.90369167245066,
      "forced_far_coefficient_abs_log10": 14.967944115455387
    },
    {
      "l": 120,
      "forced_inner_trace_abs_log10": 170.7191915717355,
      "forced_far_coefficient_abs_log10": 16.002163721291193
    },
    {
      "l": 140,
      "forced_inner_trace_abs_log10": 206.80796755839611,
      "forced_far_coefficient_abs_log10": 16.854183591910086
    },
    {
      "l": 160,
      "forced_inner_trace_abs_log10": 244.0183905063221,
      "forced_far_coefficient_abs_log10": 17.58209893799846
    },
    {
      "l": 180,
      "forced_inner_trace_abs_log10": 282.23193314960156,
      "forced_far_coefficient_abs_log10": 18.224116731847122
    },
    {
      "l": 200,
      "forced_inner_trace_abs_log10": 321.3527787192669,
      "forced_far_coefficient_abs_log10": 18.80603825392875
    }
  ]
}
{
  "certificate": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_013_second_order\\FULL_LOAD_FINAL_REPLAY.json",
  "assertions_passed": true,
  "mode": 200,
  "strict_lower_bounds": {
    "abs_forced_inner_coefficient": "10^320",
    "abs_forced_outgoing_coefficient": "10^18",
    "normalized_L2_inner_radial_acceleration_g": "10^319"
  },
  "tail_error_log10": -584.2696328336729,
  "elapsed_seconds": 4.645156145095825
}

```


# Complete accompanying file: full_load_final_replay.stderr.txt

```text

```


# Complete accompanying file: probe_scalar_division_TypeError.log.txt

```text
Traceback (most recent call last):
  File "G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation\results\relay001\continuation_013_second_order\probe_second_order.py", line 68, in <module>
    for l in range(1,2*N+3): P.append(((2*l+1)*x*P[l]-l*P[l-1])/(l+1))
                                      ~~~~~~~~~~~~~~~~~~~~~~~~~^^~~~~
TypeError: unsupported operand type(s) for /: 'flint.types.acb_poly.acb_poly' and 'int'

```


# Fresh complete verification boundary

Verify the ENTIRE six-item normalized STATEMENT and ENTIRE assembled PROOF: all 12 complete supporting sources including all eleven sections of retained c006, the topology addendum, complete fresh resonance derivation, both exact inverse certificate sources and every certified row, final full-load source and interval certificate, and all nine sections of the new CORE_PROOF. Reproduce or completely read relevant primary proofs for every load-bearing foundation; titles, retrieved snippets, historic verifier verdicts, author/helper agreement, finite diagnostics and reported exit codes are not proof premises. Respect that old radial V1 is preserved history, explicitly superseded by V2, and not used as a premise.

Check in detail: exact root uniqueness and rational boxes; normalization and unique bounded all-mode first-order inverse, row-difference recovery and all-tail constants; entire angular extensions with Schwarz reflection and outgoing spherical Poisson construction; BOTH second-order products and the physical incident radial residual, factors of two for the interpolation (1-epsilon)U0+epsilon plane and the 2f acceleration shift; real azimuth projection and globally smooth polar divisibility without division by Psi; conserved all-mode annular flux, sign and normalization of the dipole condition, the free Im c1 and the distinction between optical flux and a zero flux assumption; the all-degree side angular identity and NEW side tridiagonal inverse with separately certified 64+64 finite blocks and complete analytic tail, omitted couplings and recovery of low rows; exact central two-radius determinant signs, finite low nonresonance and all l>=8 radial energy argument; necessity AND sufficiency of rapid decrease for smooth inner trace and outgoing solution including all angular/radial derivative estimates and reconstruction of real smooth acceleration.

Audit the complete quantitative bridge from the ACTUAL infinite first-order solution to mode 200: principal finite solve versus infinite residual, full inverse bound, eta and every weighted omitted-tail estimate M_p, positive real-radius Hankel-square formula, all K/L/P bounds including the plane derivative and omitted outgoing correction, BOTH quadratic product error bounds, derivative-Legendre triangular elimination with exact removal of canceled leading coefficient, interval coefficient projection at both radii, determinant and solution enclosures, and the asserted strict |z_200|>10^320, |c_200|>10^18 and normalized L2 acceleration >10^319. In particular independently inspect the final entrywise Acb magnitude guard: v1 used Python max on interval magnitudes and is retained; the controlling final source checks EVERY entry against 10^6. Finite output agreement alone does not certify the analytic tail or a global obstruction. The full finite intermediate tables and earlier probes are exported but are diagnostics, not replacements for this final complete interval-and-tail proof.

Verify the exact auxiliary entire flux-compatible nonrealizable central load, its asymptotic/sign estimates, every finite truncation's smooth realization and topology of convergence, and the distinct construction of arbitrarily huge but finite realizable coefficients. Neither example is asserted to be the actual quadratic load. Determine correctness only at the stated complete scope: the actual central rapid-decrease criterion AND its negation remain UNRESOLVED; no smooth second-order jet is established for that actual load. A formal jet would still require nonlinear persistence and continuation to epsilon=1. General fixed k,d scaling, far-field normalization and coefficient-one endpoint must be checked. No claim of unrestricted uniqueness or exact fixed-plane equal-data obstacle pair, nor dependence on c011/M61/M77/root hemisphere results, is allowed.

Use complete relevant primary-source proofs only at their exact imported hypotheses: Kirsch 1993 Theorem 2.1 is first-order interpretation with the stated extension to varying smooth incidence; Bao-Ma-Lai-Li and electromagnetic Hagemann-Hettlich are contextual only, not nonlinear existence theorems. Preserve failed checks and source-scope records. The final source and complete certificate are embedded; any independent execution must reconstruct needed sources/root certificate into a NEW verifier-private replay workspace with the expected data/relay001/continuation_013_second_order.refs/c006 layout and direct outputs there, never into frozen author/public directories. Existing installed tools only. Native requested Astra/ultra for every role, effective backend UNVERIFIED absent actual attestation; no model downgrade, installs/upgrades/purchases/redemptions/extra paid API/B/Goal/Git/publication/merge/Lean claim. Root owns this one fresh request. Noncyclic manifests must exclude runtime-owned live logs. This export/preparation audit itself is not native verification.


Use AGENTS.md to verify the above proof for the statement.
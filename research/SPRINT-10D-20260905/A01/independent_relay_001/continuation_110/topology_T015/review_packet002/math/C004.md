# Actual seed quadratic pairing: centering, flux cancellation, and the remaining signed value

AUTHOR_RESEARCH / C110 T015 author C. Continued by explicit user instruction; previous closeout scope is retained. This is an actual-source structural test, not a new state or a claimed sign certificate. Requested gpt-6-astra / ultra, backend UNKNOWN; native memory unavailable with authorized append-only results recording.

## Statement, hypotheses and dependencies

Fix an ACTUAL compatible seed (u_*,chi_*), C(u_*)e_chi*=0, without assuming its existence at a simple root or assuming rank C=1. The complete seed high inverse supplies the real inner speed h and the real outer speed k. Work first in the original uncentered SECTION representative with affine incident q_0+t(p-q_0), u,chi fixed. All normals point from the material into its fluid, all wall traces and outgoing fields are complete. Use a_0=gamma(1+zeta P_3), b_0=alpha+beta zeta P_3 for PHASE-NORMALIZED seed normals; the physical normals are exp(i chi)a_0, exp(i chi)b_0.

Dependencies read fully for this continuation: embedded C095 infinite_inverse.tex in C105 PROOF; C105 main proof of the original analytic section, translation and d; C105 CORE_NORMALIZATION_AND_RANK and ROOT_ANALYTIC_BRANCH_SCOPE_TEST_004; C103/T008 lead ACTUAL_SECOND_VARIATION_001; C103/T008 author B CORE_RANK_AND_CROSSING (a clipped section7 was separately read completely), ACTUAL_POSITIVE_PHASE_TEST; C105/T010 author A EXACT_SEED_INTERFACE_005. C103 already gives the complete second variation, source-center correction and uncomputed signed fold numerator; C105 already gives actual analyticity and c_sec=t d. These are reused, not new formulas promoted as a theorem. No numerical predecessor or whole-inverse derivative computation is replayed.

## 1. Uncentered representative and sign of d_t

The exact transformation from centered coordinates is

    Ahat=A+z e_3, Bhat=B+z e_3,
    Uhat(y)=exp(i z) U(y-z e_3).

Because exp(i z)p(y-z e_3)=p(y), it takes the true centered incident and shifted diagnostic profiles to (1-t)q_0+t p+sum c_j Q_j, with the SAME scalar coefficients c_j. Thus c_sec and d=c_sec/t are unchanged. It is legitimate to compute their t derivatives in the uncentered representative of that SAME section. One cannot delete the Z_0 terms from the centered representative individually.

At this compatible seed c_sec=c_t=0. In the uncentered section the physical incident has second derivative zero; the only additional diagnostic second incidence is sum c_tt,j Q_j. The genuine first field is

    W=p-q_0+P_A[-(p-q_0)|A-exp(i chi)a_0 h].

The full second wall equation is

    -E(exp(i chi)a_0 j_A)+exp(i chi)b_0 j_B
             +R_B-E R_A+sum c_tt,j M Q_j=0,
    R_i=2h_i partial_nu_i W-H_i exp(i chi)a_i h_i^2,
    H_A=2/a, H_B=2/b, h_A=h, h_B=k.

The seed scalar projection is Gamma(V)=gamma^-1 Im[b_0-sharp exp(-i chi)V], and the complete boundary core is C_boundary(V)=-lambda(Gamma(V)), with lambda from record003. The exact old profiles have scalar loads P_1,P_2, hence K_Q=-I in THIS convention. Projection of the full equation therefore gives

    k_seed+K_Q c_tt=0,  c_tt=2d_t,
    k_seed-2d_t=0,  so 2d_t=k_seed.

This checks the user's sign. The centered expression M(-2Z_0 Dq+Z_0^2 D^2q)+R_B-E R_A has the same projected value only after the simultaneous true shape/field coordinate transformation. The z''Dq column has zero low core but remains in the full field and barycenter. None of this adds a legal Q control.

## 2. Actual amplitude cancellation before the unknown pairing

Define the physical plane response on these moving-wall tangent traces by

    W_p=p+P_A[-p|A-exp(i chi)a_0 h].

Then W=W_p-U_0 exactly. On the two seed walls U_0=0, so W_p has the SAME traces -exp(i chi)a_i h_i. Replacing W by W_p in R_i changes R_i by +2exp(i chi)a_i h_i. The first matching equation gives

    -E(exp(i chi)a_0 h)+exp(i chi)b_0 k+M p=0.

Consequently

    (R_B(W)-E R_A(W))-(R_B(W_p)-E R_A(W_p))=2M p.

Since C_boundary(M p)=C(u_*)e_chi*=0, the seed quadratic core is UNCHANGED by this replacement. This is a source-specific cancellation at the actual compatible tangent, not deletion of an auxiliary source from the nonlinear problem. It removes the amplitude -q_0 term from the remaining quadratic pairing; it proves no sign for that pairing.

## 3. Explicit whole radial response in the remaining load

Let V=exp(-i chi)W_p. Its exact traces are V(a)=-a_0h and V(b)=-b_0k. Define the actual diagonal normal operators

    T_A,l=H_l'(a)/H_l(a), T_B,l=H_l'(b)/H_l(a),
    s_A,l=exp(-i chi)(2l+1)i^l[-i/(a^2 H_l(a))],
    s_B,l=exp(-i chi)(2l+1)i^l[j_l'(b)-T_B,l j_l(a)].

The first s_A identity is the exact radial Wronskian, not an asymptotic. Whole outgoing uniqueness gives

    V_r(a)=s_A-T_A(a_0h), V_r(b)=s_B-T_B(a_0h).

Thus the complete PHASE-NORMALIZED remaining quadratic trace is

    Rtilde=2k[s_B-T_B(a_0h)]-(2/b)b_0 k^2
         -E{2h[s_A-T_A(a_0h)]-(2/a)a_0 h^2}.

Here h is the complete B^-1 solve for gamma^-1 Im[b_0-sharp exp(-i chi)f], and

    k=-[exp(-i chi)f-E(a_0h)]/b_0

is real by ACTUAL compatibility. Every term is now determined by the actual seed inverse, actual unit plane and exact radial propagation. In particular no independently chosen outer normal datum appears.

For a real left vector n, let lambda_n=n_1 lambda_1+n_2 lambda_2. The exact requested projected derivative is

    2 n.d_t = -gamma^-1 Im lambda_n(b_0-sharp Rtilde).       (S)

Formula (S) includes all high-to-low and backward feedback. The following test identifies what the physical Green energy does to this very load.

## 4. Concrete signed Green test: the energy part cancels exactly

First test the unweighted angular mean, which is the actual seed constant equation. Bilinear self-adjointness of E in the Legendre area pairing and the resonances give

    E(b_0-sharp)=alpha E_0+beta conjugate(zeta)E_3 P_3
               =(a^2/b^2)a_0-sharp.

The curvature terms in the mean of b_0-sharp Rtilde therefore have zero imaginary part: they are real multiples of |b_0|^2 k^2 and |a_0|^2 h^2. The remaining terms are exactly

    Im integral_(S^2) b_0-sharp Rtilde dOmega
      =-(2/b^2) Im[ integral_(r=b) conjugate(V) V_r dS
                    -integral_(r=a) conjugate(V) V_r dS ]
      =0.                                                   (G0)

The last equality is Green's identity for the SAME actual Helmholtz field V in the shell. Both Cauchy datasets are supplied by its complete outgoing response. Thus the physical squared-flux calculation provides an exact ZERO constant component of the actual quadratic forcing, not a positive number that could prove n.d_t != 0. This is a concrete cancellation on the specified physical tangent, valid at every compatible seed. It agrees with, and does not exceed, the old weighted-constant mechanism.

For completeness there is an exact signed decomposition for the nonconstant adjoint tests, not just the mean. For a real angular polynomial psi set

    delta_psi=E(psi b_0-sharp)-psi E(b_0-sharp),
    j(V)=Im(conjugate(V) grad V),
    R_A^p=2h V_r(a)-(2/a)a_0h^2.

Extend psi radially constantly through the shell. The same calculation, with the weighted divergence identity for j(V), gives

    Im integral_(S^2) psi b_0-sharp Rtilde dOmega
      = -(2/b^2) integral_(a<r<b) grad psi . j(V) dx
        -Im integral_(S^2) delta_psi R_A^p dOmega.            (Gpsi)

Proof: transfer E to psi b_0-sharp in the inner term; separate psi E(b_0-sharp) from delta_psi. The curvature pieces of the former are real, and its two derivative pieces are minus the weighted outward flux of j(V). Since div j(V)=0, that boundary flux equals integral grad psi . j(V). This proves both signs in Gpsi. For psi=1 both terms vanish, giving G0.

To apply Gpsi to the ACTUAL lambda_n, use its finite Legendre dual partial sums with the normalization of record003, and take the coefficient-pairing limit. The old compatible velocities are entire in the angular variable with factorial coefficient bounds; V and all the displayed quadratic traces are entire in angle uniformly on the compact shell. The dual coefficients grow at most exponentially times a polynomial. Both limits are therefore absolutely defined; for the volume term integrate the angular derivative onto the uniformly analytic current before passing to the limit. This does not assert that the dual series itself is a pointwise function. If psi represents the [-1,1] rather than S^2 pairing, divide BOTH right-hand integrals by 2pi.

The exact value in (S) is therefore the sum of an angular-current pairing and a transfer-commutator pairing with the actual low adjoint. These are what remain after the only direct positive-flux candidate cancels. The outgoing DtN has Im T_A,l=1/(a^2|H_l(a)|^2)>0, but that positivity concerns conjugate boundary trace paired with its OWN normal derivative. Gpsi has the nonconstant actual adjoint weight and the additional delta_psi term; replacing it by that positive quadratic form would drop physical terms. No sign, nor simultaneous vanishing, follows from that replacement. We have not evaluated the signed sum for n in the left kernel of C J e.

## 5. Phase structure of this actual quadratic load

For fixed u the two full high solutions are real-linear in e=(cos chi,sin chi). The normalized plane response V is also real-linear in e. Therefore the remaining projected load after section2 is a homogeneous quadratic vector in e, on compatible directions. At the two opposite compatible phases e and -e, h,k,V reverse sign and Rtilde, k_seed and d_t are unchanged. This is an exact actual-source parity test, not a sign or nonvanishing proof. It rules out interpreting the quadratic numerator as another linear column of C. Its possible cancellation cannot be inferred from the nonzero whole high shape norm established in old C103.

## 6. What a nonzero ACTUAL pairing would settle locally

Suppose the still-unproved rank-one condition of record003 holds at a sign-changing determinant root of finite odd order k. Eliminate chi using the actual nonzero column C J e, obtaining the actual scalar g(t,u). Let n be its perpendicular unit row as in record003. If the ACTUAL value in (S) is nonzero, then

    g_t(0,u_*)=n.d_t != 0.

The implicit function theorem now solves t=tau(u) analytically, with tau(u)=c(u-u_*)^k+O((u-u_*)^(k+1)), c != 0. Hence tau'(u) is nonzero for sufficiently small nonzero u-u_*. The positive-t part has D_(u,chi)d nonsingular. Its parameter variation is of order t^(1/k); for k>1 it is genuinely non-Lipschitz, and the formerly potentially persistent lambda degeneracy is broken. This proves no simple seed root and creates no range outside the old SECTION.

If the first projected t coefficient vanishes, finding a later nonzero coefficient of g(t,u_*) alone is insufficient to exclude a repeated analytic factor along the positive zero arc. One must examine the mixed u,t jet of THIS actual scalar reduction (or its reduced Weierstrass factor/discriminant). Thus an uncomputed 'lowest nonzero coefficient' cannot automatically replace (S).

## Scope, first unproved line, and reproduction

The concrete Green test succeeded in reducing the actual quadratic forcing to the two signed terms Gpsi and proving exact cancellation G0. It did NOT produce a signed bound for their sum with the actual low adjoint. The source-relative first unproved line in this branch is nonvanishing of (S) at an actual rank-one sign-changing seed root; rank one itself remains separately unproved in record003. There is no physical impossibility conclusion.

Reproduce by the exact seed high solve, the two true wall traces, Wronskian division, and bilinear Green on the physical shell. No finite solve, numerical scan, floating calculation, new interval, installation, model test, or added incident control was used. All sign cancellations are exact author derivations. A new carrying theorem has not been assembled: NOT_SUBMITTED. Terminal verdict: CHECKPOINT. Original unit-plane CB/SC and the prior main open arrow remain unchanged.

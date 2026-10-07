# Independent adversarial audit of the Part 1 analytic chain

RH_MODE: AUDIT_RH. Evidence boundary: only the user-supplied packet and fresh analytic reasoning. This supplement does not rely on the root verifier's provisional conclusions, an earlier PASS, or another lane. It does not claim to have rerun the interval arithmetic; the root's separate computational helper handles that task. All numerical inequalities below are conditional on their independent exact rerun, whereas the implications between them are checked here.

## Sequential checks

### Exact statement and physical boundary equation

The proposed g interval is strictly positive and the mu interval lies in (-1,1), so the two radius-3 balls are disjoint, their union has analytic boundary, and the latitude is a nondegenerate circle. The exterior of two separated closed balls is connected. These are exactly admissible obstacles under the stated original class, which permits disconnected D and boundary.

The basis phi_l=sqrt(2l+1)P_l is orthonormal for dmu/2, not for unnormalized surface measure. The plane-wave expansion e^(i3mu)=sum_l (2l+1)i^l j_l(3)P_l therefore has normalized coefficients sqrt(2l+1)i^l j_l(3). At the upper center it gains exactly e^(iR). Equation (1) has coefficient-one incidence and the correct minus signs. An outgoing source trace has coefficient beta_l in this same normalized basis by construction.

For a source above a target, the Part 3 differential identity gives the normalized coefficient sqrt((2n+1)(2l+1))j_n(3)L_l(partial_R)h_n(R)/h_l(3). This has the right source surface normalization. Reversing the translation gives (-1)^(n+l), with no alteration of either local global-axis convention.

I independently tested the finite Wigner formula at source degree zero, target degree zero, and n=l=1. The first gives sqrt(2n+1)j_n h_n/h_0, the second gives (-1)^l sqrt(2l+1)j_0 h_l/h_l(3), and the third reduces to j_1(h_0-2h_2)/h_1(3)=3j_1 h_1'/h_1(3). All match the all-degree differential formula. The all-degree proof, rather than these tests, is supplied in Parts 1 and 3; external Gaunt identities are checked separately by root.

### Local source reconstruction and outgoing condition

For any fixed compact region at source distance strictly greater than 3, (5) and the finite Hankel polynomial imply exponentially decaying degree bounds for h_l(r)/h_l(3). Radial derivatives add only polynomial factors in l on positive-r compact intervals. Angular derivatives of a fixed order likewise add polynomial factors through standard Legendre derivative bounds. Cauchy-Schwarz against beta in l2 therefore gives locally uniform convergence with every fixed spatial derivative, so the source sum is a smooth Helmholtz solution away from its source sphere.

The large-r outgoing claim can be verified directly, without a potentially unjustified exchange of a far-field limit. Write

    r e^(-ir) h_l(r)/h_l(3) = P_l^out(r),

where P_l^out is the finite polynomial in r^-1 obtained from the given Hankel expression. For r>=r_*>3, reversing its coefficients as in (6) gives

    |P_l^out(r)| <= 3 e^(r_*) (3/r_*)^l,
    |r (P_l^out)'(r)| <= 3 l e^(r_*) (3/r_*)^l.

Both bounds remain summable after multiplication by |beta_l|sqrt(2l+1). Therefore

    (partial_r-i) S beta
      = e^(ir) r^-2 sum_l beta_l sqrt(2l+1)
          [r(P_l^out)' - P_l^out] P_l(mu)
      = O(r^-2)

uniformly in angle. Angular derivative bounds are equally summable, allowing the usual fixed-center translation of the Sommerfeld condition to the common spatial origin. Thus the stated outgoing reconstruction is sound for the full source space, not merely for finite sums.

### Radial modulus and all-source transfer bounds

The positive formula (4) has leading coefficient ((2l-1)!!)^2 x^(-2l-2), giving (5), and every summand decreases with positive x, giving the required radial monotonicity. The reversed-coefficient ratio is exactly the product in the proof and is at most 1/t!, giving (6).

For a transferred normalized source basis vector, its pointwise angular factor is bounded by sqrt(2l+1), and every target point has source distance at least s_*. Integrating with dmu/2 gives (7); no radius-squared factor belongs in this Hilbert-space norm. Summing these squared column bounds legitimately gives a Hilbert-Schmidt upper bound for the whole source space.

The auxiliary sphere of radius b=4.35 lies wholly outside the other radius-3 ball because R_min-b>3. The claimed exact check of B_HS<3 covers degrees 0 through 40 using (4), then all remaining degrees using (6) with exp(s_aux)<3^5. It is not an estimate only on retained source data.

### Infinite output tail

The exciting field is smooth and Helmholtz on a neighborhood of the closed target ball of radius b. Its target Legendre projections solve the regular radial ODE, so each has one regular coefficient alpha_l multiplying j_l(r). For l>N the alternating Bessel series has decreasing terms and positive first-minus-second lower bound at b; the uniform gamma in (8) is a valid lower bound for every such l. Hence

    0 < j_l(3)/j_l(b) <= gamma^-1 (3/b)^l.

Only these high modes are divided by j_l(b). The ratio multiplies the auxiliary target coefficients diagonally, so its l2 operator norm on l>N is at most gamma^-1 rho^(N+1). Combined with ||B||<3 this proves (8) on the entire source coefficient space.

### Infinite input tail and block norm

Applying (7) only to source degrees l>N and using (6), exp(s)<3^6 yields exactly (9), including its factor 3/s. The norm of an off-diagonal operator (u,v) -> (Bv,Cu) on the Hilbert direct sum equals max(||B||,||C||): square the norm and compare each summand, then test vectors with one block zero. No factor 2 or sqrt(2) is missing.

The identity K-P_N K P_N=(I-P_N)K+P_N K(I-P_N) gives (10). Its two terms genuinely handle independent output and input truncation effects.

### Full inverse and full boundary solution

The identity complement of A_N has inverse norm 1, so a finite inverse bound below 16 extends to the full A_N. The bound 16 epsilon_K<1 permits the Banach perturbation lemma and gives (12). This proves invertibility on the full axisymmetric l2 direct sum.

The plane-wave tail's exact squared coefficient ratio is 9/[(2l+1)(2l+3)], decreasing with l. The upper-center phase has modulus one, so the two incident blocks contribute the factor 2 inside the square root in (13). The residual of the exact finite solution beta_N in the full system has zero retained projection; its omitted projection is (I-P_N)K beta_N-(I-P_N)f. Its norm is therefore at most 2 epsilon_out+epsilon_f, yielding (14).

The full beta=f-K beta has rapidly decaying coefficients. In particular, the same auxiliary-sphere argument behind (8), applied degree by degree to K beta, gives a geometric bound on its high output coefficients. The plane-wave coefficients decay faster still. This makes beta's own boundary Legendre series smooth, indeed analytic, and permits the self-field source series and every derivative to converge up to its sphere. This supplies a direct quantitative justification for the proof's analytic-boundary assertion without needing to assume it merely from an l2 trace.

Thus the reconstructed sum has the specified Dirichlet boundary trace, solves Helmholtz in the common exterior, and is outgoing. Standard exterior outgoing Dirichlet uniqueness applies to the two bounded disjoint smooth balls with connected exterior at every real k>0; no interior nonresonance is required for uniqueness of this exterior physical problem. The constructed total field is consequently the genuine physical field. Its explicitly axisymmetric construction, or uniqueness under rotations around e_z, supplies the whole latitude from one mu value.

### Exact normal derivative and pointwise omitted tail

For the exciting coefficient alpha_l, the first boundary equation is beta_0l=-alpha_l j_l(3). Therefore the normal derivative coefficient is

    alpha_l [j_l'(3)-j_l(3)h_l'(3)/h_l(3)]
      = -i alpha_l/[9h_l(3)]
      = i beta_0l/[9j_l(3)h_l(3)].

This checks the self-DN Wronskian sign in (15) exactly. For l>=1, gamma_l=1-9/[2(2l+3)] is positive, including l=1. The alternating series gives j_l(3)>0; the separately certified j_0(3)>1/24 gives sin(3)>1/8. Thus every D_l denominator is nonzero and |D_0|<8. The retained evaluation norm squared is bounded by 64+sum (2l+1)^3/(9gamma_l^2), with no extra source or target normalization.

For the high physical normal trace, the auxiliary exciting trace has norm at most 1+3||beta_1||<10. The incident term has norm exactly 1 because its pointwise modulus is one on the real auxiliary sphere. If c_l=alpha_l j_l(b), then

    |q_l/c_l| <= (2l+1)rho^l/(3gamma), l>N.

Multiplication by |phi_l(mu)|<=sqrt(2l+1), followed by Cauchy-Schwarz against the full c sequence, gives exactly (17). This is a bound for the physical normal trace, including its self-DN high modes. Together with the retained functional bound times delta_beta, it gives (18), uniformly over every real mu and the full parameter box. An l2 boundary residual alone is never substituted for this derivative estimate.

The finite-difference identity used for the weighted geometric sums is the Newton expansion of a polynomial into binomial coefficients, followed by sum_(j>=0) binom(j,k)t^j=t^k/(1-t)^(k+1). It gives the full rational infinite sums for p=1 and p=3, not a finite-tail approximation.

### Continuity needed for Brouwer

I tested whether the proof might have a continuity gap from retaining only one fixed N estimate. It does not. The analytic estimates (8)-(10) are valid for every sufficiently large cutoff, with the same separation box and auxiliary bound, and their right sides tend to zero uniformly. Since each finite transfer matrix is continuous in real R, K(R) is their uniform limit in operator norm. The resolvent identity and the uniform full inverse bound give norm-continuity of A(R)^-1 and hence l2-continuity of beta(R).

Each finite normal-trace sum is then continuous in (R,mu). The estimate (17) also holds for every larger cutoff, with gamma tending to 1 and its geometric tail tending uniformly to zero while the exciting trace bound stays below 10. Thus the physical normal trace is a uniformly convergent sum of continuous functions, proving precisely the joint continuity needed by Brouwer. No physical Jacobian estimate or differentiability in the infinite system is necessary.

### Brouwer implication and geometry/scaling

For a real complex error of modulus below 1e-7, each of its real and imaginary components is below that same number. Thus multiplication by each real C0 row is bounded by 1e-7 times that row's absolute row sum. The finite Jacobian row-sum bound controls the finite map x-C0 F_N(x) by the mean-value integral on the convex parameter rectangle. This gives (19), with the correct coefficient c epsilon and the center term.

If the reproduced exact inequalities show each deviation strictly below epsilon, the continuous map T=x-C0 F maps the nonempty compact convex rectangle to itself. Brouwer supplies a fixed point. The proved nonsingularity of C0 then yields F=0, rather than merely C0F=0. The nonsingularity follows either from the separately checked determinant or from ||I-C0 D F_N||<1 in the finite real dimension.

At the resulting latitude, the smooth Dirichlet trace forces every tangential derivative to vanish; the certified normal derivative is zero as well. This gives a full spatial boundary critical circle. For a rotation O with O e_z=d, compose the normalized field with k O^-1 X. Its incidence is exactly exp(i k X dot d), its PDE scales to the original k, and its normal derivative gains the factor k. The two centers and radii become the displayed divided-by-k geometry. Radiation is preserved by this positive scaling and rotation. The claimed scoped statement transfers without changing incident amplitude.

## Adversarial findings

The principal attempted failure mechanisms were: a missing infinite input tail, an invalid radius measure factor in the auxiliary transfer norm, a missing block-norm factor, division by a possible low-mode zero of j_l(b), an incorrect DN sign, lack of pointwise derivative control from an l2 error, an unsupported outgoing limit, and a discontinuous physical map despite finite bounds. Each is addressed by the exact steps above. No actual analytic error or gap was found in Part 1's chain.

This is conditional on independent reproduction and arithmetic audit of all stated finite inequalities, and on root's external-reference verification. It is not itself a computational certificate. No conclusion establishes a nonzero exact phase ratio at the physical root or a distinct obstacle with identical far-field data.

The first open implication beyond the scoped physical critical-circle theorem is the passage from that circle (and any phase diagnostics) to the existence or exclusion of a second complete physical zero boundary suitable for a distinct admissible obstacle. The supplied proof does not assert this implication.

# Independent PHYSICS review: actual resonant residual

RH_MODE=RETHLAS_ONLY. NONAUTHOR scoped expert audit. Actual exposure: prior independent review of the complete D_V2 and E_V3 dependencies, followed by a new complete reading and reconstruction of the present immutable addendum. No inherited acceptance is substituted for this review. No author files were changed; no descendant, verifier, Git, Goal, service, or model session was launched.

## Bound statement and inputs

The reviewed source is `tasks/R1/ACTUAL_RESONANT_RESIDUAL_PROOF.md`, SHA256 `f0e2566e6adb85ee3f827774a7fc62957a477d0d56c782921f8f09e6e8f81452`. Its exact bytes are copied under `RESONANT_FROZEN_INPUT/`.

The dependencies were rehashed during this review:

- D_V2, `NONLINEAR_RATE_BARRIER_PROOF_V2.md`: `39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff`.
- E_V3, `ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md`: `5a2f93fb9db582d1436a48bbc685299489da6a462c7f681dc4a43919aa9d32b3`.

The new statement concerns the actual complete outgoing residual Delta=F_b-F_a for E_V3's specific real finite graph corrections f_j=epsilon h_j^N, incidence I0+epsilon(p_d-I0), and largest cutoff satisfying (2N-1)!! <= |epsilon|^(-1/4). The two reference spheres have the exact degree-zero and degree-three shell resonances specified in the source. The graph norm is the fixed real C^(m,alpha) norm, m>=5. The asserted estimates are

    ||C_3 Delta|| <= C |epsilon|^2,
    |C_0 Delta| <= C(delta^3+|epsilon| delta^2).

C_0 and C_3 are the fixed continuous real reference functionals, not asserted to be the cokernel of the deformed pair. The constants must be independent of N. No shell-eigenspace exhaustion or R3 rank certificate is needed.

Assessment: no unsupported physical implication was found in this complete scoped statement, given the explicitly bound D_V2 and E_V3 dependencies. This is an independent expert audit, not proof-service verification or an original endpoint result.

## Fixed real functionals and both wall normals

I reconstructed the normalization before using the residual formulas. At a resonant degree n, write H_n(B)=R_n H_n(A) with real nonzero R_n. For a real shell eigenfunction represented as Im(T H_n(kr)), its endpoint derivative is

    phi_n'(r)=T H_n(kr)/(k r^2 |H_n(kr)|^2)

at a zero endpoint, where T H_n(kr) is real. Consequently phi_n'(b)/phi_n'(a)=a^2/(b^2 R_n), as stated. This follows from the Wronskian j_n y_n'-j_n' y_n=1/z^2; it does not require a real outgoing field.

For boundary data b_a,b_b, t_b-t_a=b_b/H_n(B)-b_a/H_n(A). Substitution into the fixed far-field functional gives precisely

    b^2 phi_n'(b) Im(e^(iA) b_b)
      - a^2 phi_n'(a) Im(e^(iA) b_a).

This checks the changed Delta sign, all radius factors, and both complete walls. The obstacle material normals on both balls are +partial_r; the minus sign in the inner shell boundary form is already supplied by the subtraction. It would be incorrect to reverse the inner obstacle normal as well. Real first shape data -q_j f_j have zero imaginary part after the e^(iA) normalization, so these functionals do annihilate the real first shape derivative. Their continuity follows from extracting finitely many full far-field coefficients.

## Actual second derivative and uniform remainder

For a fixed finite smooth h, the exact wall is x+t h(theta) nu(x), a straight path with zero second acceleration. Expanding the actual total trace gives

    0=U0 + t(v^H+h partial_r U0)
        +(t^2/2)(w+2h partial_r v^H+h^2 partial_r^2 U0)+o(t^2).

Thus w has boundary data B=-2h partial_r v^H-h^2 U0''. The first field v^H contains both the shape derivative and the total response to J=p_d-I0. Omitting the latter would remove the necessary mixed epsilon-shape contribution. The proof includes it.

The material formulas in (3.2) are correct for Phi_t=Id+tV. There is no DV times V term in this composition because, for each fixed reference x, Phi_t(x) is affine in t. The trace of the material second derivative is zero; the trace of the physical second derivative is B. For fixed smooth h, differentiated elliptic equations on the fixed smooth domain provide the regularity needed to take these traces; no bound uniform in the large finite direction h is being inferred from that regularity step. The collar is zero near the outer sphere. Hence the physical second field equals the material second derivative there, satisfies the homogeneous Helmholtz equation on exterior compact sets, and is outgoing because the incidence has zero second derivative. Exterior uniqueness identifies it with the actual outgoing solution with data B. This is sufficient to connect the modal boundary calculation to the Taylor coefficient of the full physical far field.

The uniform part is a different argument. D_V2 gives a convergent operator inverse on a fixed ball of the true graph Banach space. The far-field map is G0(f)+epsilon GJ(f), with exact affine incidence dependence. On a smaller fixed graph ball, the coefficient formulas and Neumann series bound D^3 G0 and D^2 GJ independently of direction. Taylor's integral formula therefore gives the stated C(delta^3+eta delta^2) remainder after substitution f=epsilon h^N. The parameter radius of a one-dimensional path may shrink as ||h^N|| grows; it is not used as a uniform radius. Uniformity is taken in f before N is selected. No epsilon^2 term independent of f is missing.

## Retained phase and the complete unmatched tail

For every retained degree, set C=e^(iA) alpha and s=Im C. The actual common outgoing coefficient selected in E_V3 is -i e^(-iA)s. Direct substitution gives, at every radius,

    e^(iA) v^H = Cj-i s(j+i y) = Re(C) j+Im(C) y.

It is real for the whole radial solution and remains real after radial differentiation. This is stronger than real values on two walls and depends on the specific zero-free-parameter correction. Since U0''=-2q_j/r_j at a zero wall, its normalized phase is real as well. Therefore all retained-retained and h^2 U0'' contributions disappear from Im(e^(iA)B_j), even if their sizes grow rapidly with N.

For l'>N the actual incident perturbation coefficient is (2l'+1)i^(l'); its l=0 radial subtraction is irrelevant. Differentiating its full Dirichlet response at the reference wall gives

    k alpha [j'-j H'/H] = -i k alpha/(z_j^2 H).

The sign, factor k, square z_j^2, and undifferentiated H in the denominator all check. The factorial Hankel lower bound yields an absolutely convergent normal tail with any fixed number of angular derivatives. It is legitimate to multiply this entire tail by the finite smooth h and project term by term. The candidate does this; it does not discard the physical unmatched source.

An independent exact hostile check imposes j y'-j' y=1/z^2 with rational values, then evaluates Im(k conjugate(H)H')=k/z^2=3/28. Thus real endpoint values alone demonstrably fail to force real normal derivatives. The candidate relies on the stronger all-r identity above and survives this attack.

## Crossing-cutoff terms and the all-N bound

For the degree-three projection, Legendre orthogonality applied to the polynomial P_l P_3 forces l'<=l+3. With l<=N<l', only six pairs remain; parity removes two. The four nonzero possibilities are exactly

    (N,N+1), (N-2,N+1), (N-1,N+2), (N,N+3).

The Gaunt coefficients are generally nonzero. Independent rational integration of Legendre polynomials verifies this at N=6,7,10,15,20. It also verifies the closed formulas

    integral P_l P_(l+1) P_3
      =3l(l+1)(l+2)/[(2l-1)(2l+1)(2l+3)(2l+5)],
    integral P_l P_(l+3) P_3
      =5(l+1)(l+2)(l+3)/[(2l+1)(2l+3)(2l+5)(2l+7)],

where the integrals run from -1 to 1. Both are positive for the degrees in question. These checks independently confirm that setting the quadratic degree-three term to zero would be unjustified.

The proof's uniform estimate is valid for all N, not just these checks. The coefficient product and the exact Legendre L2 norms leave

    C_j sqrt((2l+1)(2l'+1)) z_j^(l'-l-1) D_l/D_l'.

Here 1<=l'-l<=3; z_j^(l'-l-1) is one of 1,z_j,z_j^2. Also D_l'/D_l>=2l+1, so the remaining factor is at most sqrt((2l'+1)/(2l+1))<=2 for l>=4. The number of pairs is fixed. This proves the uniform degree-three quadratic bound separately on each wall before forming the actual functional difference. It does not rely on a further cancellation between the two obstacles.

For degree zero, every crossing term has l!=l', so orthogonality gives zero separately on both complete walls. The radial quadratic functional is therefore exactly zero. This is an identity for this finite correction, not an assertion that the actual nonlinear radial residual vanishes.

## Conclusion and scope boundary

The actual first residual has no degrees at most N. The physical second derivative has uniformly bounded C_3 projection and zero C_0 projection. Applying the fixed functionals to the full Taylor expansion proves both claimed inequalities. The E_V3 graph upper estimate with tau=1/24 gives delta<=C eta^(17/24), so delta^3=O(eta^(17/8)) and eta delta^2=O(eta^(29/12)); both are o(eta^2). This supplies a fixed constant for the claimed O(eta^2) bound. The notation eta^(9/4-o(1)) is an upper-order estimate, not a lower estimate or a nonzero asymptotic equivalence.

No correction to the bound proof is required by this physical audit. First unsupported extension: using these fixed-reference finite projections to obtain controlled corrections of all remaining actual modes at new nonspherical geometries with an admissible limit. A later R3 seven-projection correction is a separate statement and has not been reviewed here. Full equality, a convergent full iteration, the pure-plane endpoint epsilon=1, and the original unrestricted uniqueness/counterpair problem do not follow. The original problem remains unresolved.

## Reproducibility and source discipline

Run `resonant_exact_checks.py` using the already installed interpreter. It first verifies the immutable source SHA and preserves its bytes. It then performs exact rational polynomial and Gaussian-rational tests, writes `RESONANT_EXACT_OUTPUT.json`, and prints the saved `RESONANT_EXACT_STDOUT.log`. No numerical Bessel package or PDE simulation is used. The finite checks support the analytic audit; they are not promoted to an all-degree computation certificate.

Two native theorem searches were actually executed for higher physical shape derivatives. Their returns did not supply an applicable second/third derivative theorem; the second complete raw response is preserved in `RESONANT_SEARCH_RAW.json`. No returned theorem was imported. Kirsch's first-derivative primary proof had been read in the D_V2 audit; it is not treated here as a higher-derivative theorem. The higher-order bridge is reconstructed directly above from the bound fixed-domain construction.

Terminal verdict: CHECKPOINT.

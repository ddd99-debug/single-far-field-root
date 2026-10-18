# C147: the quartic zero relation excludes one isolated flat finite-pole model

**Status: AUTHOR_RESEARCH.** This is a bounded algebraic/PDE diagnostic, not independent verification and not a new transported physical state. Requested role: Astra/ultra; actual backend identity: UNKNOWN. Original activation T0 = 2026-10-18T17:54:43.887Z; unchanged hardstop = 2026-10-19T03:54:43.887Z. No subroles, source modification, native launch, Goal change, physical source, or new Cauchy loading was used.

**Result.** The exact quartic Q contains no affine complex null line. Consequently, a Helmholtz solution with the genuine Q-zero trace cannot have a nonremovable finite-order pole whose only allowed local polar divisor is one affine characteristic hyperplane meeting Q. This applies conditionally to either original phase at the original G null exit, if such a full local meromorphic model is assumed. That model is NOT known for the actual field. Coupled divisors, curved characteristic singularities, branching and other nonmeromorphic behavior remain outside the conclusion.

## 1. Inputs, identities and the first exact calculation

Keep the original fixed kappa > 0, delta, coefficient-one incident wave, complete U_+ and the starting sharp-defined U_-, all original radii R_g and d1, A0, A1, T, G, 015 and the actual leaf neighborhoods. The calculation does not use, modify or select the actual normal trace g_sigma. It applies separately to sigma = + and sigma = - with the SAME operator

    L_kappa = sum_j partial_{z_j}^2 + kappa^2,
    P(z) = sum_j (z_j^4 + z_j^2) - 1,
    Q = {P = 0}.

First rigorous calculation: suppose an affine line A + lambda v lies in Q for every complex lambda and v is a nonzero null vector. The coefficients of P(A + lambda v), together with v.v = 0, imply

    sum v_j^2 = 0,                 sum v_j^4 = 0,
    sum A_j v_j^3 = 0,            sum A_j^2 v_j^2 = 0.       (1)

The last equality follows from the lambda^2 coefficient
6 sum A_j^2 v_j^2 + sum v_j^2 = 0. No linear coefficient is discarded as an assumption; these necessary coefficients already give a contradiction.

Every v_j is nonzero. Indeed, if v_1 = 0, then X_2 + X_3 = X_2^2 + X_3^2 = 0 with X_j = v_j^2, so 2 X_2^2 = 0 and v = 0; the other cases are identical. Put

    W_j = v_j^4 != 0,       c_j = A_j/v_j.

Then (1) says sum W_j = sum W_j c_j = sum W_j c_j^2 = 0. Set d_1 = c_1 - c_3 and d_2 = c_2 - c_3. Subtracting the constant and linear contributions gives

    W_1 d_1 + W_2 d_2 = 0,
    W_1 d_1^2 + W_2 d_2^2 = 0,
    -(W_1 W_3/W_2) d_1^2 = 0.

All three weights are nonzero, hence d_1 = d_2 = 0 and A = c v. But then

    P(A) = c^4 sum v_j^4 + c^2 sum v_j^2 - 1 = -1,

contradicting A in Q. This checks the zero-coordinate degeneracies and proves:

    Q contains no affine null line.                           (2)

Also Q is smooth everywhere: a critical point of P has each z_j equal to 0 or +/-i/sqrt(2), and consequently P = -1 - n/4 for some n in {0,1,2,3}, never zero. Thus the local Q germ at every point below is a single smooth hypersurface germ.

## 2. Exact conditional pole statement and the required trace hypothesis

Let p belong to Q, and let H = {ell(z) = 0} pass through p, where ell(z) = n.(z-p), n != 0 and n.n = 0. Assume on a sufficiently small full complex neighborhood N of p:

1. U is a genuine single-valued meromorphic function with all its poles contained in H and finite local order: F = ell^m U is holomorphic on N for some integer m >= 0. In particular there are no other divisors through p and no singular coefficient hidden along Q intersect H.
2. L_kappa U = 0 on N minus H.
3. F restricted to the local Q germ is zero.

Condition 3 follows from a full punctured-neighborhood trace U|_(Q minus H) = 0, but that stronger trace need not be supplied independently. It also follows from a NONEMPTY relatively open known zero patch in the same connected local Q germ, provided the meromorphic function in condition 1 matches the actual full field on an ambient open overlap containing that patch. Indeed F is already holomorphic on all of N; its restriction to Q is holomorphic, vanishes on that open patch, and hence vanishes on the connected local Q germ by the identity principle. It is this assumed full meromorphic model that permits the argument. The old Q-component label by itself, with no model on N, does not furnish condition 1 or a new continuation.

Under 1-3 the pole is removable. This statement is for any fixed kappa, without changing its value or prescribing any normal Cauchy coefficient.

### Proof, including the projection step

For m > 0 the product rule and n.n = 0 give the exact identity

    L_kappa(ell^(-m) F)
      = ell^(-m) L_kappa F
        - 2m ell^(-m-1) n.grad F.

Therefore the holomorphic identity

    ell L_kappa F - 2m n.grad F = 0                          (3)

holds on N. Restriction to H shows n.grad F|_H = 0. The vector n is tangent to H and nonzero. Choose affine coordinates (alpha,s) on H with its null flow equal to partial_alpha. On a product neighborhood in H,

    F|_H(alpha,s) = c(s).                                    (4)

This is the leading Laurent transport equation; kappa^2 occurs at the next order, so its arbitrary fixed value has not been suppressed by changing the PDE.

Let p correspond to (alpha,s) = (0,0), and write P_H for the restriction of P to H. By (2), P_H(alpha,0) is not identically zero as a polynomial in alpha. It vanishes at alpha = 0 to a finite positive order. Choose a small circle |alpha| = r, contained in the coordinate neighborhood, on which it has no zero and which encloses only that root. Its minimum absolute value on this circle is positive. For all sufficiently small complex s, uniform continuity of this polynomial on the circle gives

    sup_|alpha|=r |P_H(alpha,s)-P_H(alpha,0)|
       < min_|alpha|=r |P_H(alpha,0)|.

Rouche's theorem now gives at least one root alpha_s inside that circle for EVERY such s. Equivalently, the local Q intersect H has a surjective projection onto a smaller s-disc; this is the required finite Weierstrass/projection step, not an assumption that one root is a single-valued graph. At (alpha_s,s), condition 3 and (4) imply c(s) = 0. Thus F|_H = 0 identically near p, so F is holomorphically divisible by ell. This reduces the pole order by one. Repeating finitely, or choosing m as the least possible order initially, proves removability.

No formal Laurent series was assumed to converge. F was an actual holomorphic numerator from the stated meromorphic hypothesis; all identities are identities of genuine functions. In local smooth Q coordinates one may also write F = P H_m. Equation (3) then says that P_H H_m|_H is constant along each null generator. The tempting nonzero leading coefficient c(s)/P_H is singular at the roots just proved to exist, violating the required holomorphy of H_m. This identifies exactly why inserting a Q-zero factor does not produce a permissible isolated finite pole.

## 3. Application to the actual original G null-exit geometry

This application is conditional on the actual symmetric null exit existing; it does not choose or shrink R_g to make it occur. Use the original support A = (r,alpha,beta), unit real t = (0,t2,t3), perpendicular real unit l, B_* > 0, x_* = r + B_*, and a0 = 2B_*. In the original null coordinates relative to A,

    Y = A + (a+bN) nu/2 + i(a-bN) t/2 + s l,
    L_kappa = 4 partial_a partial_bN + partial_s^2 + kappa^2.

The selected actual 017 curve has a = x(B)-r+B, bN = x(B)-r-B and s = 0. In PROOF section 14, an original negative-null first exit exists exactly when the unchanged radius satisfies J(tau_n) = 0 with tau_n = R_g/sqrt(2). At this point p,

    a = a0,       bN = b_c = -2 tau_n,       s = 0,
    x(B_*+tau_n) = x_* - tau_n > r > 0.

The flat characteristic model tested here is H = {bN = b_c}. It is the candidate hyperplane with the same null conormal as the G sphere at p, not a claim that an actual singular divisor exists or has that shape.

For clarity let D = P_x(p) = 4(x_* - tau_n)^3 + 2(x_* - tau_n) > 0; this is evaluated AT THE EXIT and is not the endpoint P_x appearing as a fixed coefficient in J. Differentiating the selected root and the exact substituted polynomial gives

    D x'(B_*+tau_n) + P_B(p) = 0,
    -D(1+x'(B_*+tau_n)) = tau_n J'(tau_n) > 0.

Because x_cart = r + (a+bN)/2 and B = (a-bN)/2 on s = 0,

    P_a(p)  = (D+P_B(p))/2
             = D + tau_n J'(tau_n)/2 > 0,
    P_bN(p) = (D-P_B(p))/2
             = -tau_n J'(tau_n)/2 < 0.                       (5)

In particular Q is transverse to the null generator partial_a of H at this actual exit. Here the projection step is even an ordinary implicit graph a = psi(bN,s). Directly, if

    U_sigma = sum_(j=-m)^infinity u_j^sigma(a,s) (bN-b_c)^j

is the Laurent expansion of a genuine single-divisor meromorphic model, the coefficient of (bN-b_c)^(-m-1) in the SAME Helmholtz equation is

    -4m partial_a u_-m^sigma = 0.

Thus u_-m^sigma depends only on s. The Q-zero identity at a = psi(b_c,s) gives u_-m^sigma(s) = 0, excluding a nonzero leading pole for each original sigma. Equation (5) is a direct actual-exit check, while section 2 additionally covers tangent projection multiplicities using the exact quartic.

The same-Q label required in section 2 has a concrete source here IF the full local meromorphic extension is assumed: for tau < tau_n sufficiently close to tau_n, section 14 places the selected curve inside the original G. The original relative-open zero patch around such a point lies in the same smooth local Q germ as p. The assumed model agrees with the original U_sigma on the actual ambient G overlap; multiplying by (bN-b_c)^m and applying the identity principle on that local Q germ establishes condition 3. No zero label is assigned to an unrelated root or to the off-Q finite-front cap.

## 4. Coupled-divisor check and the exact unpaid premise

The absence of affine null lines does not by this argument eliminate coupled polar divisors. A precise auxiliary check is

    W(a,bN,s) = exp(i kappa s) (a^(-2) - bN^(-1)).

It satisfies 4 W_abN + W_ss + kappa^2 W = 0 on a*bN != 0, because its mixed derivative is zero and W_ss = -kappa^2 W. On the smooth auxiliary surface bN = a^2 away from a = 0 it is exactly zero. That auxiliary surface has no affine null line in these coordinates: substituting an affine line in bN = a^2 forces its a-direction and then bN-direction to vanish, while a pure nonzero s-direction is not null. Nevertheless W has simultaneous a = 0 and bN = 0 poles. Near their intersection, clearing only bN does not produce a holomorphic numerator, so (3)-(4) cannot be used as above. This is an auxiliary single-function countertest of an overbroad inference, NOT the actual quartic, NOT a construction of the original sharp pair, and NOT a legal physical counterexample.

The original fields are not known meromorphic on a full punctured neighborhood of the failed cap or the original null exit. Thus the first unpaid premise for applying the exclusion as a continuation mechanism is precisely section 2 condition 1, with actual full-germ matching; it cannot be supplied by the old Q-zero trace or by finite Laurent jets. The calculation gives no new ambient domain, finite-front crossing, old-atlas novelty, useful middle Q state, arrival correction estimate or exclusion of the original obstacle pair. It leaves the author's full A0/A1 side and G-cycle work untouched.

## 5. Read log and fixed identities

All paths below use the base `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/`. This followup read only the following local inputs; older helper work is not rerun.

- `continuation_147/activations/20261018T175443Z/native/generation/results/c147/PROOF.md`: section 14, then sections 1-3 and 14 plus heading search. Repeated whole-file SHA-256 before/after these reads: `31e5ec78c1fe17196573f3c6c8fd8d6b4b528887328e7eb212cf4c1b717d0c50`. This is a newer identity than the snapshot consumed by helper 005. Section 14 remains AUTHOR_RESEARCH, not review001 acceptance. Section 15 contents were not consumed.
- `continuation_147/activations/20261018T175443Z/native/generation/data/c147.refs/COORDINATOR_HELPER_FINITE_FRONT_005.md`: targeted Q/status/source search only; SHA-256 `ae46aad0ffc267d1ee0ed463d623d4c35ac7a4c0650530d18c30d028519cd930`.
- `.runtime/c147_bootstrap_20261018T175443Z/inputs/TASK.md`: first 36 lines and targeted fixed-phase/PDE search; SHA-256 `ada00231cc0e2d3d2b3b4e4a1636277d5c57c477ee51cd5f480d5ae55f29071f`.
- `.runtime/c147_bootstrap_20261018T175443Z/inputs/MATH_NOTE.md`: targeted phase/PDE/sharp search; SHA-256 `1d69d577e311ea8efb2d544a1740c578cf0fb70b3cd6d617b3806f989ae22768`.
- `.runtime/c147_bootstrap_20261018T175443Z/inputs/CAUCHY_CYCLE_CANDIDATE.md`: targeted phase/PDE/sharp search; SHA-256 `f80fabcf8f038c49358baF32b87bd2999feF56e901d68844d84c24a87f9a13ad` (hexadecimal case immaterial).
- `continuation_146/activations/20261018T142126Z/inputs/prior/C145_COMPLETE_PROOF.md`: targeted phase/sharp search only; SHA-256 `7f53761d3d6dc53fe6a27a8c97690e1598e8ea6bfbb2e94a2f99601b329df4e9`.

No external literature, source representation, new model request, new test suite or old native validation was used. The proof above is the bounded new derivation. This report is released for the parent to inspect; it claims AUTHOR_RESEARCH only.

# B draft 004: complete finite secant return and its physical step size

Read the actual root steering001 and lead/001_FINITE_THREE_RESPONSE_RETURN.md completely. The latter's raw decomposition, alpha1–alpha3, phase return, and complete cubic identity agree with independent substitution in drafts001–003. Its formulas are not used as acceptance evidence. Root specifically requires that an isolated 1/t0 not be called an obstruction; this draft writes the whole finite quantity explicitly.

Use d0=1-t0, U=u'(t0), C=chi'(t0), A2=lambda''(t0), and draft002's source secant and actual geometry xi_z=xi*+z v_xi. The variable z is still NOT the barycenter. Set Z(z)=M_xi_z J0 and L(z)=M_xi_z J1. Assume only for the following finite formula that this actual segment has the common strong-width C3 forward domain needed for Z''' and L''; no new such domain is asserted.

Define the complete signed remainder

    E(z)=integral_0^1 r integral_0^1 G^-1 K
       [(1-r) Z'''(theta r z)+L''(theta r z)] dtheta dr.

The actual old-inverse source input for cancelling the WHOLE current-wall residual is exactly

    delta lambda_lin(z)=G^-1 K R_pred(z)/t0
       =beta(z) z^2 [V2+(z/t0)E(z)],                       (B4.1)
    V2=A2/2-U/d0 e_u+C/t0 e_chi+(t0 d0 C^2/2)lambda'.

Proof: subtract Z''(0)/2+L'(0) from the full integral in draft002(S4), use the fundamental theorem of calculus once on BOTH derivatives, and retain their sum under the fixed real K. Insert draft003(B3.2). This does not commute K with i, neglect beta, drop a wall, or replace the full residual by K0. This is the source part of a cancelling OLD reduced linear solve, not a completed nonlinear correction.

For z=rho t0 the same exact expression is

    delta lambda_lin=beta rho^2 [t0 C e_chi
       +t0^2(A2/2-U/d0 e_u)
       +(t0^3 d0 C^2/2)lambda'+rho t0^2 E(rho t0)].   (B4.2)

In particular the C/t0 coefficient in draft003 costs t0 C times beta rho^2 at this scale. It DOES NOT by itself diverge or exclude a finite step. This removes no term; it evaluates the whole physical input size. For any independently established bound ||E(z)||<=B_ret over the candidate segment, the directly usable whole-source estimate is

    ||delta lambda_lin|| <= beta rho^2 [t0 |C|
       +t0^2(||A2||/2+|U|/d0)
       +(t0^3 d0 C^2/2)||lambda'||+|rho|t0^2 B_ret]. (B4.3)

All source terms in B4.3 are actual graph derivatives, with their original real source units. At rho bounded, the finite source estimate could be useful. Its usefulness at the UNCHANGED anchor is not proved by taking a hypothetical t0->0 or selecting an earlier anchor. The direction of this calculation is therefore a finite-budget test, not an exclusion.

For an exact target original t=T>t0, put

    q_T=d0 T/(1-T), a=1/d0, b=t0 C,
    z_T=(-t0 a+sqrt(t0^2 a^2+(a^2+b^2)(q_T^2-t0^2)))
                                                 /(a^2+b^2).

This is the nonnegative root of |t0+(a-i b)z|=q_T. To claim added t coverage one must take T>tau_old, hence T>4t0, rather than z>0 alone. No such T is presently certified. The source curve must remain in the actual real u/phase/input compact, with u=u*+U z, and the entire affine meridian/modulus segment must remain legal before E(z) is defined in the K domain.

## Actual bound attempt and the first unpaid input

C111 bounds graph derivatives on compact subsets of the exact old graph, and C105 Parts III.4–7 construct the full old complex inverse/analytic section. These are legitimate sources for U,C,A2, not for the off-section Z''' and L'' over a new predictor segment. C095 an:source does give all-angular outgoing coefficients for actual entire J0,J1, with source size controlled directly by

    M(J1) <= [(1-t0)|U| M(h)
                    +(1/(1-t0)+t0|C|) M(p)]/|zeta*|,
    M(J0) <= [(1-t0)(M(m)+|zeta*|M(h))+t0 M(p)]/|zeta*|,

on the specified complex source ball. These are actual incident bounds and retain the entire plane; they do not bound the changing-geometry inverse. Its source-continuation proof requires uniformly C2-small rotated CURRENT inner embeddings on a larger angular neighborhood and a bounded complex outgoing inverse. Applying it with parameter derivatives additionally requires a common complex parameter tube and paid Cauchy margins. No numeric source/inverse/geometry margin was supplied at the present anchor that verifies this whole tube for z_T with T>tau_old. Neither the source bound nor the secant identity establishes that missing premise.

The FIRST useful unpaid inequality for this route is an independently justified upper bound B_ret for the EXACT E(z) above, on 0<=z<=z_T with T>tau_old, small enough that B4.3 lies inside the actual remaining real-source clearance after the secant's own source motion. The physical full-wall correction also has its separate strong trace, flux, chart and geometry requirements; none is claimed paid by this finite inequality.

The countertest status is INCONCLUSIVE as to an actual large or nonzero return. The attempt has identified its exact whole coefficient and remainder, and shown why neither frozen-source cancellation nor an isolated reciprocal factor decides it. No arbitrary matrix or fabricated state is a counterexample here.

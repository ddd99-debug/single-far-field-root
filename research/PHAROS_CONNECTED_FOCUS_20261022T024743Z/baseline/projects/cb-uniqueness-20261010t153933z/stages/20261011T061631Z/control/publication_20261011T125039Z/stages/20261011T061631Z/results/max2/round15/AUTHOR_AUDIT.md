# Round15 author audit of the new signed operator

Status: UNVERIFIED. The new result is separate from accepted fact
acf7acdfa8c9fb8b. This audit is not an independent reconstruction.
The entire SIGNED_CONJUGACY_WORKING.md was read back, including its
all-order single-wall integral proof and the threefold return.

At the final readback, explicit definitions of n, H_d and the coefficient
norm were added. The proof of C_(p+3)=-a1 p A_p was made explicit:
the clean PDE source and its canonical particular inverse are odd in Y,
so the latter's first-ray value is zero. Absence of pure monomials alone
would not imply a zero ray value. No formula or conclusion changed.
The preceding manuscript bytes are preserved in
SIGNED_CONJUGACY_BEFORE_FINAL_CLARIFICATION.md, SHA256
79e02f78572e6124551ce23b49f1d6566f68a5310e8413eac305b89ec4abd3dc.

## Load-bearing checks

1. The two raw residuals R,C are values of the same inherited state.
   In the finite matrix calculation every quotient is passed to the
   entire earlier residual. Raw and reduced forcing transform along
   with the equations. The origin is never inverted at a zero mode.
2. Phi_+,Phi_- have identity linear part and separate variables, so
   the mixed ideal is preserved. The first wall is flattened exactly;
   the second wall and transformed PDE are kept in their entire analytic
   formulas. Forward and inverse coefficient norms use one fixed radius
   change. This does not specialize to a1=0 or epsilon=0.
3. The inverse coefficients in (12) were checked by formal residue
   substitution, including the factor p/d. Both signs are necessary.
   The plus/minus pure traces are controlled separately and then summed.
4. The clean p column has C_p=0 and C_(p+3)=-a1 p A_p. Consequently
   the transformed resonant state has no gap-three term and has
   M_(p+6,p)=a1^2 p(p+7)/2. In (14) the state AND residual are transformed.
   This supplies [diag(T),M], not diag(T)M alone. The missing m_p T_p A_p
   remains in the old forcing; later A_p is never made homogeneous.
5. The addition to the gap-six row is exactly
   a1^2 kappa^2 b(6p^3+69p^2+189p). Its cubic coefficient cancels the
   known full-row cubic term, while all four nonzero cosine shifts
   remain. This is a mechanism for cancellation of the old positive
   path obstruction; it is not itself a full-column bound.
6. In the first-wall integral estimate, positivity holds in the
   DIFFERENCE coordinates x=xi-upsilon,y=upsilon. The integral matrix
   (20) has explicitly nonnegative coefficients. Replacing the analytic
   potential by M_ell is only a pointwise comparison on the closed
   nested integration triangle, not an invalid coefficientwise constant
   comparison. Evaluation at x=2rho,y=rho controls the full coefficient
   norm after returning to xi,upsilon. This is the critical bridge from
   the real integral comparison to the complex coefficient norm.
7. The constant-potential comparison retains both j! and (p+1)_j:
   antisymmetry kills the square integral at every iterate. The potential
   being estimated is the entire transformed variable coefficient.
   The all-frequency bound costs Sigma_rho in theta and a factor3 in
   transverse radius; the bandwidth version costs only the explicit
   exponential-in-p transverse margin. These are uniform in cutoff.
8. Equation(33) retains the exact second wall and the full signed
   integral source. Equation(34) follows by a three-term left multiplier.
   It is ONLY necessary, because that multiplier may have a nontrivial
   kernel. No implication back from(34) to(33) is used.
9. The return coefficient -6i eta D is nonzero under the existing
   D<0 assumption. The g coefficient cancels from degree five of the
   third return, but remains in the exact map. Thus two-wall conformal
   straightening is obstructed, while a general real analytic coordinate
   change is not excluded. No seed divergence is inferred from this.

## Independent handwritten check of the a1-squared cubic coefficient

This checks the relevant part of the continuing round13 background
formula without new computation. Put a=a1, a2=eta a+D,
D=-kappa^3 zeta b/8, P_j=p+j, U=P1 P2. In the complete ninth residual
B_p(lambda_p), the a^2 contribution in beta1 lambda_p is

    zeta kappa p lambda_p a^2
       [(p^2+9p+22)/(8P4 P5)-P3/(16P1)].

The a^2 contribution in beta0 is

    -D a^2 p(p^2+13p+10)/2.

The apparent a^3 coefficient vanishes exactly:
2P1 P8-3P2 P3+(p-2)(p-1)=0. No other beta coefficient has an a^2 term.
Substitute lambda_p=-kappa^2 b U, combine the two displayed a^2 terms,
and use p^2+9p+22=P4 P5+2. The exact result is

    [a^2]B_p(lambda_p)
      =zeta kappa^3 b p(p+1)/4 [3-P2/(P4 P5)].

Multiplication by -8P7 P8/(kappa zeta P6) gives

    -2kappa^2 b p(p+1)P7 P8/P6 [3-P2/(P4 P5)].

Its leading coefficient is -6kappa^2 b p^3, and its quadratic
coefficient is -58kappa^2 b p^2. The a^2 coefficient from the actual
reconstruction (s_(p+3)-a_(p+3)lambda_p) f_p is exactly

    -12kappa^2 b p(5p^2+30p+37)(5p^2+60p+172)/(P6 P4 P5).

It is O(p^2), with quadratic coefficient -300kappa^2 b. Thus the
whole a^2 scalar has cubic -6 and quadratic -358, agreeing with the
continuing complete-row formula(C7). The coordinate correction adds
6p^3+69p^2+189p and leaves quadratic -289, rather than setting the
whole background to zero. Constants/linear-a terms and all cosine
terms remain in the original full extractor and coefficient table;
no new finite computation was run or required for this check.

## Tests against overclaims

The accepted arbitrary-input counterexample f86e3c9327b099ee is not
an input to the scalar second-wall kernel in(26). Its projected PDE
differs from the exact first-wall construction(19). It does not refute
the first-wall estimate, and no assertion about its old inverse is
revived. Conversely, the existence of formal canonical solutions and
the bounded trace map(29) do not establish the norm of the kernel
parametrization(31). The accepted divergent unrestricted seed arrays
have uncontrolled input norm and also do not refute(31).

The old absolute-path factorial is not a lower bound for the signed
columns; its singled-out cubic term now has an explicit covariant
coordinate cancellation. Higher gaps h>=3 remain uncontrolled. The
simultaneous conformal flattening shortcut is refuted internally by
the nonidentity return. None of these tests proves or disproves actual
canonical seed convergence.

No mathematical computation, helper, new physical seed, arithmetic
instance, root search, donor, mode selection, or counterpair was used.
No claim about general smooth-wall analyticity was added. The new
manuscript remains unverified because this round's single permitted
submission was exclusively the already-frozen whole Goursat v2.

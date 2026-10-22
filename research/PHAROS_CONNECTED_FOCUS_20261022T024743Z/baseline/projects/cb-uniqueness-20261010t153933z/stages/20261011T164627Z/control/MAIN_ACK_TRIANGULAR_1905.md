# Main check of the delayed logarithmic row

Read complete OPS_HEARTBEAT_1851_TRIANGULAR_CHECK.md and X20 new9e at19:04UTC.
UNVERIFIED main check, not a fresh reconstruction or a new task/review.

Let p=q+s, s=3j>0. In the COMPLETE linear Schur system, a change of the
resonant pure coefficient at p first enters row p+3 by -gind_p T_p.
This indexes the UNNORMALIZED residual; N later shifts it back three degrees.
An additional resonant coefficient at p+3 first contributes to row p+6,
not to p+3. Both nonresonant coefficients at p+1,p+2 must be solved through
the same full Schur equations; no smaller-output contribution is silently
deleted by replacing the original wall with its resonant projection.

For h=F z^q exp(q f), f1=f2=0. Replacing f by f+v z^s changes h first by
F q v z^p. Its nonlinear correction from f3 starts at p+3. When s=3,
the quadratic increment q^2 v^2/2 also starts at p+3. That is a new
resonant AXIS coefficient, so its reduced output starts at p+6. This checks
the potentially problematic starting square. The corrections from f4/f5
start later still. They must be retained when their own rows are reached.

Normalize the wall residual by F times its actual leading wall monomial.
At the first still-unsolved row, multiplication by the branch unit and
Log(1+residual/unit) preserve that coefficient, up to the known nonzero
constant. Terms containing a lower residual vanish because those equations
were solved, not because an arbitrary residual is interchangeable with its
log. Hence the current unknown enters affinely with MAIN11's D_s(t).

This validates the proposed triangular step at main AUTHOR level, provided
the complete E/Schur definitions from the accepted facts are maintained.
There is no negative-t pole in this finite coefficient induction. It does
not bound the constants uniformly in s: an accumulating sequence of complex
denominator zeros is one reason not to infer a common analytic neighborhood.
The original full forced residual equations remain required off the zero set.

X20 section9e now controls the paired boundary map for TWO supplied axes in
general a, with one fixed output loss and parameter analyticity. This is a
useful positive forward estimate, not a uniform inverse nor a proof its
canonical formal zero lies in a common input ball. The root Hessian check
and MAIN11 remain advice inside the current continuation. No author receipt
is inferred without its own read record; N22 pending frozen call is unchanged.

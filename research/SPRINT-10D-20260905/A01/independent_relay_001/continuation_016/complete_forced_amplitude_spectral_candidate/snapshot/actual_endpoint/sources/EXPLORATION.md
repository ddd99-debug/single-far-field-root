# An actual-amplitude endpoint calculation to test

EXPLORATION ONLY. This is not an accepted theorem, not an M98 assertion,
and not an input already supplied to the running mellin_borel lead or M99.
It records a concrete possible next implication; all unproved endpoint
passages below remain explicit.

Use the exact definitions in native_mixed_lower's complete AUDIT and HEAD
proofs: alpha=a/b, beta=b^2/a, gamma_r=b^2/r,
C_r=b*a^2/(2*r^3*(1-alpha^2)), A_r=j_1'(r), and the complete actual V,T.
The fixed real comparison U^0,D^0 is zero only at its prescribed spectral
head; it is not a freely chosen entire function.

The proved author comparison coefficient estimate is

    n! [w^n] F_(U^0_r) = 2 C_r gamma_r^(-2) n gamma_r^n (1+O(1/n)).

It suggests, but DOES NOT by itself prove a relative ray asymptotic,

    F_(U^0_r)(w) ~ (2 C_r/gamma_r) w exp(gamma_r*w),
    F_(U^0_r)''(w) ~ 2 C_r gamma_r w exp(gamma_r*w).

At r=b the plane part of D^0 has integer radial leading term
-(2n+1)b^(n-1)/B_n. Inserting that leading term into the angular transform
suggests F_(D^0_b)(w) ~ -2w exp(bw); the full angular error still needs proof.
At r=a this plane part has smaller type a<beta; the comparison commutator
tail is expected to have one fewer power of w than F_(U^0_a).
Every full angular tail and every remainder must be proved before using
these suggestions inside products with actual V,T. A coefficient O(1/n)
does not automatically give the required signed relative estimate.

If the full spectral endpoint formula

    P_t(exp(gamma*w)G(w)) ~ t^2 exp(gamma*t*w)G(t*w)

holds in an appropriate uniform form, the first candidate amplitude for
the positive b endpoint of the complete difference C_b^0-Q C_a^0 is

    H(w) = -2/A_b * F_(V_b)''(-w)
           -2 C_b b/A_b * F_(T_b)(-w)
           +2 C_a beta alpha^3/A_a * F_(T_a)(-alpha*w).

Here 2 C_b b=a^2/(b*(1-alpha^2)) and
2 C_a beta alpha^3=a/(1-alpha^2). The proposed leading expression is
w exp(bw) H(w) plus its reflected endpoint. It is a hypothesis about the
COMPLETE actual source, not an identity already established. Lower powers
of w, full radial Mellin integrals, the opposite exponential, all low
coefficients and every flat radiation term still have to be accounted for.

There is a useful exact algebraic consistency test against the completed
free-head calculation. For delta x_2=i, delta V_2(b)=-Re q_2 and
delta U_2(b)=Im q_2, while delta U_2(a)=0. The exact T formula gives
delta T_2(b)=-4 sigma_2(b) Im q_2 and delta T_2(a)=0.
Since S_2=(3w^2+1)/2, the coefficient of w^2 in delta H is

    12 C_b b sigma_2(b) Im q_2/A_b.

The evenization of w exp(bw) times this quadratic term therefore has
large even factorial coefficient

    [24 C_b sigma_2(b) Im q_2/(A_b b^2)] N^3 b^N (1+O(1/N)),

which agrees exactly with the separately proved head-response constant K.
This checks factors, signs and scaling of the proposed leading amplitude;
it does not prove the leading representation for the actual forced x.

Even a proof that H is a nonzero F3 function would not alone complete the
argument. Errors involving other small-order amplitudes need not be small
relative to H near cancellation. One must prove a full operator identity
or quantitative estimates permitting a common good-radius lower for the
TOTAL expression. The unchanged forcing must be used; epsilon=0 cannot
be replaced by a generic perturbation. The original physical alternatives
would require a further complete bridge even after an auxiliary type-b
theorem. None is claimed here.

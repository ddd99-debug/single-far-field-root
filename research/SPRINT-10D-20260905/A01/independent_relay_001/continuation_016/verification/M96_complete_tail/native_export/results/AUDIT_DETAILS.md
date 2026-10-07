# Analytic audit and root adjudication

This file supplements RESULT.md and the complete structured statement checks in
`memory/20260910T130925Z_e83e41a12cd7/statement_checks.jsonl`. Read that path from
the verification workspace root. The audit follows the supplied mathematical
order; concurrent bounded reviews supplement the root's sequential check.

## Lemma 1 and complete M02 dependency

The Legendre equation yields (4). Projecting the two walls and eliminating the
conjugated c coefficient gives (5). The identity
`j_b-conjugate(q)j_a=(q-conjugate(q))h_a/2` fixes the incident normalization.
Two parity differences give (3), with no terminal cutoff.

The positive Hankel modulus-square polynomial follows from the third-order
equation for `K=|r h_l|^2`. Descending its positive coefficients gives (6).
The finite inverse is below 13 in the coefficient-l1 sup norm; the conservative
10^6 bound is valid. For tail rows n>=130, twice the modulus row bound is at
most `64(n+6)eps_(n-2)<=64*136*eps_128<10^5 eps_128`. This includes lower
entries from degrees 130 and 131 back into the head. The head's omitted upper
entries t128,t129 obey the same bound. Thus both joins are controlled.

The geometric operator series converges with norm ratio below 10^-94. Forcing
is factorial because `|q_j|^-1<=C alpha^(-j-1)`, and the j series is factorial.
The recurrence bounds x by this forcing plus bounded x times a shifted epsilon
sequence. Hence x is factorial, not merely bounded.

For `Y_j=p_j x_j+t_j x_(j+2)+f_j`, (3) gives
`Y_j-Y_(j+2)=x_(j+2)`. All terms tend to zero. Summation recovers the full parity
tail for j=0,1 too. The residual of (5) is parity-constant and has zero limit.
Equation (8) then gives all c coefficients and both complete walls. Factorial
angular convergence includes the poles and proves the rho-squared factors.

For the supplied M02 theorem, `r|h_l(r)|<=a|h_l(a)|` for r>=a. On bounded radial
intervals spatial derivatives introduce only polynomial degree factors.
Globally, `h'_l=l h_l/r-h_(l+1)` and
`|h_(l+1)(a)|/|h_l(a)|<=C(l+1)` provide a summable bound for the Sommerfeld
remainders. Their fixed-degree limit is zero. The height factors
`rho exp(±i phi)` are smooth Cartesian coordinates on the sphere, so the
apparent polar division is removable. The auxiliary incidence remains distinct
from the original coefficient-one plane wave.

## Lemma 2: actual remainder inequalities

For the normalized j series, the tail after the linear term is at most
`w^2 exp(w)/2`, with `w=r^2/[2(2l+3)]`. Replacing that denominator by 4l
adds at most `24/l^2` on r<=8.

In (11), write `u_v=v/(2l-v)`. When s^2<=l,
`U=sum u_v<=s(s-1)/(2l)<=1/2` and
`|U-s(s-1)/(4l)|<=s^3/(2l^2)`. The product's error beyond `1-U` is at most
`U^2 exp(U)/2`. These estimates imply (12) with room in its constant 10.
When s^2>l, use `0<=a_(l,s)<=1`; the displayed polynomial majorant dominates.
For s>l, extend a by zero and apply the same bound. Thus the omitted exponential
terms are included, not discarded.

The exponential moment is exactly
`sum (1+s)^4 r^s/s!=exp(r)(r^4+10r^3+25r^2+15r+1)`.
This verifies (13). A common deliberately loose normalized error constant for
j,h,y on [a,b] is 330000000. For example l>=10^9 puts the normalized leading
terms safely away from zero. The much stronger l>=128 nonvanishing and negative
sign of y follow from `|j/h|<=eps_l<1` on (0,8] and its small-radius sign.

Quotient expansion yields Q and theta. The adjacent Q ratio cancels its 1/l
term to O(l^-2). The a contribution to theta is exponentially smaller than the
positive b-leading term. Uniformity is over all integer degrees, not parity
subsequences. Later thresholds may be enlarged using the explicit factorial
ratios and the finite bound on the solution norm.

## Proposition 3

Divide (16)'s explicit epsilon remainder by
`beta^(l-2)/(2l-3)!!`. Exact factorial ratios show decay faster than every
inverse power, with no diagnostic cutoff. In f, the contribution `Q j(a)` is
relatively `O(alpha^(2l+1))`, adjacent G has ratio O(l^-2), and
`d_l=-(1-c)Q_l[1+O(l^-2)]`. The coefficient of 1/l in `j_l(b)/Q_l` is
`-(2b^2-a^2)/4`, giving (17).

The shift from l to l-2 changes the first correction only by O(l^-2), while
`(-i)^(l-2)=-(-i)^l` gives (14)'s phase. Multiplication by the exact radial
ratio gives C_r, gamma_r and the correction `-(2b^2-r^2)/(4l)` in (15).

## Proposition 4: coefficients and complete angular sum

The identities (24) are exact complex divisions. They imply (25). The real
comparison has the same factorial leading term. Subtraction gives exactly
(26). Every term has a cubic-factorial bound before the dominant-term argument.

Set j=l-2. Then `f0_j/x0_j=O(j^-2)`, `x0_(j+2)/x0_j=O(j^-2)` and
`theta_(j+2)/theta_j=O(j^-4)`. Relative to `p_j x0_j`, the first forcing
difference is O(j^-3), the neighboring x terms are O(j^-6), and the final
term is smaller. The correction to p_j itself is O(j^-2). These facts prove
(20), with phase `i(-i)^l` and exactly the three double factorials in H_l.
The radial extra term from (28) is relatively O(l^-7), proving propagation.

For growth, put `A=b^4/(4r)`. Stirling bounds give the coefficient rate
`(A/2)^l/(l!)^3` up to powers of l. Cauchy's derivative bound and the Legendre
integral bound supply a base `2R+O(1)` for P_l''. Absorb powers of l by
`exp(epsilon l)` and use
`sum T^l/(l!)^3 <= (sum T^(l/3)/l!)^3 = exp(3 T^(1/3))`.
Letting epsilon tend to zero proves the sharp upper bound.

For the lower bound take an integer nearest `(A R)^(1/3)`. The leading
coefficient of P_l'' is `(2l-1)!!/(l-2)!`. Every term in
`(-i)^l P_l''(iR)` is negative real. Beyond one fixed degree, the full relative
complex error is less than 1/2, so all imaginary parts of the tail have the
same sign. One saddle term therefore gives
`log |R_r(iR)| >= 3(A R)^(1/3)+o(R^(1/3))` after subtracting the finite
polynomial head. This proves an actual lower bound for the complete series,
the directional limit, and exact order 1/3 and type `3 A^(1/3)`.

## Propositions 5 and 6

The independent review in `nonlinear_audit/RESULT.md` records the full
commutator, Wronskian sign, differentiated finite-sum majorants, angular
coefficient estimates, ground-state argument and flux normalization. The root
checked these calculations directly. In particular differentiating (11) is
controlled by adding the finite exponential moment factor s/a; no bare O-term
is differentiated.

Low-degree y divisors require a check distinct from determinant nonvanishing.
At a, `y2=-cos(a)(3+2a^2)/a^3>0` and
`y3=-cos(a)(15+9a^2-a^4)/a^4<0` since a>4. Then y4<0 with |y4|>|y3|.
For l>=4, `(2l+1)/a>2` propagates negativity and increasing absolute value.
Thus y_l(a) never vanishes for l>=2. The ground-state form gives the separate
nonzero two-wall determinant. Density from compactly supported smooth test
functions justifies its use on H1_0.

The degree-one flux equals `(4pi/3)r^2 A_r g_(r,1)`. Conservation gives exactly
the stated two-wall compatibility. No high-degree restriction follows from it.

### Root resolution of the scalar-component concern

The reviewer correctly cautioned that the eliminated real scalar need not be
the full complex outgoing coefficient. This concern is resolved, not deleted
from the audit record. Equation (35) defines the scalar locally and the next
sentence states its rapidity condition. Its physical interpretation follows
from the supplied first height without any higher-jet existence assumption.

Write `H=h exp(-i phi)+conjugate(h)exp(i phi)`, with `h=-u/(A rho)`.
In the second Taylor wall condition the m=1 coefficient of `-2H F'` is
`2(uv'+vu')/(A rho)`. The terms from the real second height and `H^2 U0''`
have real m=1 coefficient; the `-U0'` contribution has modes zero and two.
Consequently the necessary imaginary scalar equation is
`Im(C_l h_l(r))=g_(r,l)` at both walls.

For `C_l=xi_l+i eta_l`, it reads
`xi_l y_l(r)+eta_l j_l(r)=g_(r,l)`. Eliminating xi gives (35) with
`s_l=eta_l`. The exact inequality
`|s_l h_l(a)|<=|C_l h_l(a)|` gives the required necessary rapidity.
Conversely,
`xi_l h_l(a)=g_(a,l)h_l(a)/y_l(a)-(s_l h_l(a))j_l(a)/y_l(a)`.
Since g is factorial and the two high-degree radial ratios are bounded,
the two rapidity conditions are equivalent. No new hypothesis or weakened
meaning of QTAIL is needed. Displaying this convention is a useful clarity
repair; it is not retained as an unresolved mathematical gap.

Applying Rodrigues to an entire antiderivative of g/rho gives factorial
P_l' coefficients. Q is geometrically bounded, so Phi has finite exponential
type. From component rapidity, the exact radial denominator estimate gives
(36) for every N. The Legendre base is `2R+O(1)` and
`sum T^l/(l!)^2<=exp(2 sqrt(T))`, giving precisely `sqrt(2ab)` in (34).
Polynomials have zero contribution to this growth quotient and the zero
function is included with log zero interpreted as minus infinity.

## METHOD and references

Both E=B examples annul the quadratic expression identically. The cubic-
factorial series T has order 1/3; its nonzero correction does not prevent that
cancellation. Adding `exp(+id z)` to `exp(-ic z)`, with 0<d<c, changes relative
Taylor coefficients by `(-d/c)^n` but produces growth `exp(dR)` at z=-iR.
Thus the claimed auxiliary counterexamples and their limited scope are valid.
Diagnostic observations were not promoted to exact evidence.

External-reference checking used arXiv theorem search first. Its matching
fixed-radius spherical expansion is Proposition 1 of
[Vinoles, arXiv:1611.00304](https://arxiv.org/pdf/1611.00304); Appendix B has
the same spherical normalization. It supplies background only. The consulted
[DLMF 10.19](https://dlmf.nist.gov/10.19) contains large-order Bessel/Hankel
background. Neither source is imported for the explicit uniform bounds or
nonlinear conclusions: those were reconstructed from the packet's formulas.
Unrelated search results were not used.

## Final audit boundary

All reviewer concerns are retained in their original notes and append-only
memory. Root adjudication resolves the scalar notation concern by the exact
calculation above. The only unresolved final finding is the source/certificate
SHA-256 binding discrepancy. This prevents strict package acceptance despite
the exact agreement of all mathematical certificate values. No statement
about the truth or falsity of actual QTAIL or the original endpoint follows.

# Independent audit of actual Bessel-symbol Mellin closure

Reviewer: final_scope_audit, A-only GPT-6 Astra/ultra, contract
`A_INDEPENDENT_RELAY_V1_20260908`. Exact final source and statement hashes
are recorded separately in `FROZEN_SOURCE_BINDING.json`. No original
source was changed by this reviewer.

## Result and version distinction

The unconditional local-symbol representation and reflected-sector upper
bound are mathematically sound. Every actual shift, reciprocal and
neighboring difference used in the first-radiation formula stays in the
specified algebra with its complete geometric remainder. I found no
missing phase premise in those unconditional conclusions.

There was one real omission in the initial conditional Section 7: the
kernel-ratio bound was assumed only on a particular [delta,1], but the
proof subsequently reduced delta without a bound on the enlarged interval.
The author and this reviewer independently identified the same omission.
The initial complete source is preserved under SHA256
`b8332ad3fdf35baeeb9a96adcce196c39b2fb42464bbf32a73ec22befad148af`.
The version-2 repair places the required remainder gap on the *same*
delta in the hypotheses, and uses that delta throughout. This repairs
the conditional theorem; Sections 2--6 never depended on it.

The later wording/corollary successor retains that repair, explicitly
passes the reflected bound from W_R^0 to the full actual W_R using the
proved E7 remainder, and keeps the ideal Watson theorem conditional.
No remaining repair is required for these final statements. This is a
review result, not a native verifier verdict or completion of the original
fixed-plane obstacle Goal.

## 1. Complete dependencies and source check

I read the entire initial Bessel-symbol proof, the complete revised
conditional section, the full final statement, and the whole companion
`FIRST_ENDPOINT_COEFFICIENTS.md`. I independently checked all the explicit
normalization formulas below. The carrying first-Born proof and statement
were just reviewed in full in `first_born_review/`: they supply the exact
I formula and the proved whole-series error W_R-W_R^0 in E7. Its complete
M33/M35/M37/M40 dependencies, and the complete localized Mellin proof,
were also read during these consecutive independent reviews. No previous
native correct label is a mathematical premise.

For the only additional primary-source check I opened the actual NIST
equations [DLMF 10.53.1](https://dlmf.nist.gov/10.53.E1) and
[10.53.2](https://dlmf.nist.gov/10.53.E2). Both requests returned the
complete Section 10.53 page. Its regular spherical power series gives
the normalized J series after
(2l+2m+1)!!/(2l+1)!!=2^m(l+3/2)_m. Its two-part singular series agrees
with the normalized U series: for m<=l use the descending odd factorials;
for m=l+s use
|(1/2-l)_(l+s)|=(1/2)_l(1/2)_s with the corresponding sign. Thus the
normalization does not discard the second infinite series of y_l.
All local integral and inverse arguments below are supplied directly,
without importing a full Mellin-transform existence theorem.

## 2. The local M algebra retains the complete error

Write an M symbol as

    z_l=c+L_L(rho)_l+O_L(e^-Ll),
    L_L(rho)_l=integral_0^L rho(y)e^-ly dy,

where one fixed real-entire rho works for every finite L. These integrals
are uniformly bounded for all sufficiently large real integer l. Also
they tend to zero, so z_l tends to c. All constants and sufficiently-large
thresholds may depend on L; no uniformity as L tends to infinity is used.

For a fixed shift l+j, rho becomes e^-jy rho and the remainder acquires
the constant e^-Lj. This is valid for negative as well as positive j,
since the finitely many otherwise undefined indices are separately
assigned. No infinite sequence of shifts is invoked.

For multiplication, the new density is c sigma+d rho+rho*sigma. The
product of two truncated transforms differs from the transform of the
convolution only on y+v>L in [0,L]^2. On that set e^-l(y+v)<=e^-lL,
and both densities are bounded on the compact square. Products involving
the original remainders have the same bound because the other symbol
and its truncated transform are uniformly bounded. Hence the whole
product residual is O_L(e^-lL), not just a formal inverse-degree error.

For inversion with c nonzero, the proposed h solves

    h+c^-1 rho*h=-c^-2 rho.

This follows by setting the nonconstant density of the product of z and
c^-1+L_L(h) to zero: c h+c^-1 rho+rho*h=0. The convolution series converges
on every complex disk by the straight-segment |y|^n/n! bound and gives
a fixed entire h. The same estimate proves uniqueness. Truncated
multiplication leaves O_L(e^-lL); dividing this *residual identity* by
the actual z_l is legitimate for all sufficiently large l, since
|z_l|>=|c|/2. This proves the reciprocal's full representation.
It neither divides by a possibly vanishing low-index value nor assumes
any zero exclusion for a complex-degree interpolation.

A rational symbol bounded at infinity has a constant polynomial part.
For each partial fraction (l-lambda)^-m, the full Laplace density is
y^(m-1)e^(lambda y)/(m-1)!. Its tail from L to infinity equals e^-lL
times a finite combination of powers of L and reciprocal powers of
l-lambda, with coefficients depending on lambda and L. It is therefore
O_L(e^-lL) for large l. Conjugate poles give a density real on the real
axis. Thus all the bounded rational factors actually used in the proof
belong to M. A polynomial growing in l would require a different
distributional formulation, but none is silently included here.

## 3. Finite positive geometric factors and endpoint measure

S is only the finite span of r^l M symbols with 0<r<=1. This is enough:
the proof never takes the inverse of a general S element. A product
replaces two radii by their positive product; a fixed shift multiplies
by the harmless constant r^j; an M inverse is covered by Section 2.
Thus no negative support, (-1)^l phase, or infinite geometric-atom
expansion is introduced by the permitted operations.

For fixed delta, an M term becomes a finite signed measure on [delta,1]
under x=e^-y, with atom c at 1 and density rho(-log x)/x. For r>delta,
use the original representation down to delta/r before pushing it
forward by x->rx. The residual is exactly O(r^l(delta/r)^l)=O(delta^l).
For r<=delta, the entire bounded term is already O(delta^l). The finite
sum therefore gives the claimed support [delta,1] and complete bound.
Only finitely many fixed r<1 occur, so near 1 the r=1 summands alone
contribute. Their density is real analytic there, consistent for all
cutoffs. The atom equals the limit of the sequence, equivalently by
dominated convergence for any one fixed finite measure. It is exactly
one for the normalized actual symbols considered below.

The measure is signed, not asserted positive. Its total variation may
grow arbitrarily as delta decreases. All proofs choose delta once before
t or l tends to infinity. Failure of a finite full measure down to zero
therefore does not contradict this construction.

## 4. Every actual Bessel symbol and denominator

For J_l(R), the beta integral for (l+3/2)_m^-1 gives exactly

    J_l(R)=1+integral_0^1 x^(l+1/2)
      sum_{m>=1}(-R^2/4)^m(1-x)^(m-1)/[m!(m-1)!] dx.

The density series is bounded in absolute value by a constant times
x^1/2, so its full integral and all exchanges converge. Its omitted
[0,delta] portion is O(delta^l). After x=e^-y the fixed Laplace density
is the stated entire function. Thus J(R) belongs to M with limit one.

For U_l(R), I checked all three pieces of the localized proof again:
the lost integrals of terms 1<=m<=l are bounded by
2 sqrt(delta) delta^l sum(A/delta)^m/[m!(m-1)!]; the original m>l
series is bounded by A^l/[l!(1/2)_l] times a convergent fixed series;
and the additional integrated m>l density tail is bounded by
delta^-1/2 sum_{m>l}(A/delta)^m/[m!(m-1)!]. Both latter expressions
are O_delta(delta^l) by their factorial ratios. These exhaust the
singular spherical series. The resulting entire density is fixed
for all finite L, so U(R) belongs to M with limit one and U(a)^-1
is an allowed M reciprocal.

Set V_l=U_l(b)/U_l(a). Then V is M with limit one. The adjacent
difference is exactly

    e_l^0=-E xi^(l-1) E_l^*,
    E_l^*=(V_(l-2)-xi^2 V_l)/E,  E=1-xi^2>0.

Both V_(l-2) and V_l tend to one, so E^* tends to one, not zero.
This nonzero atom is the needed justification for its M inverse.
It proves an actual sufficiently-large lower bound as well. The
geometric factor xi^(-l+1) is kept explicitly when normalizing the
remaining formulas; it is not erroneously called a bounded M symbol.

Next B_l^*=J_l(b)-xi^(2l+1)V_l J_l(a) belongs to S. It is not put
in M by simply dropping its geometric second term. Direct substitution
gives

    Delta_l=b^l B_l^*/D_(l+1),
    v_l/[a(ab)^l/(D_l D_(l+1))]=B_l^*/U_l(a),
    s_l^0/[C beta^l/D_(l-1)]
       =[B_(l-2)^*+b^2 B_l^*/((2l-1)(2l+1))]/E_l^*.

These are exact, use only the allowed M reciprocal, and prove v^*,s^*
are S symbols tending to one. In particular none uses a reciprocal
of B^*, nor any unproved inverse closure of S.

## 5. Exact six-term normalization and boundary coefficients

Let s_l^id=C beta^l/D_(l-1), v_l^id=a(ab)^l/(D_l D_(l+1)). Their
two-step ratios are exactly the A_l and B_l of (5.1). The leading
normalization is

    g_(a,l)=-2 d_(l-2) v_(l-2)^id s_(l-2)^id/[-E xi^(l-1)].

I independently divided each of the six actual I terms by this identity.
The resulting coefficients, before multiplying (E_l^*)^-1, are:

| Actual term after normalization | Remaining coefficient |
| --- | --- |
| v_(l-2)^* s_(l-2)^* | 1 |
| v_(l-2)^* s_l^* | (1+2d_(l-2)) A_l/(2d_(l-2)) |
| v_l^* s_l^* | (1+2d_l) B_l A_l/(2d_(l-2)) |
| v_l^* s_(l+2)^* | (1+d_l) B_l A_l A_(l+2)/d_(l-2) |
| v_(l-2)^* J_(l-2)(a) | xi^(2l-4)/(4C d_(l-2)(2l-5)(2l-3)) |
| v_l^* J_l(a) | B_l A_l xi^(2l)r_l/(4C d_(l-2)) |

The last two factors use j_(l-2)^id(a)/s_(l-2)^id and
j_l^id(a)/s_(l-2)^id, respectively. Their factor 1/4 includes both
the half-source and the factor 2 in the leading normalization.
Every rational coefficient is bounded at infinity. The last two also
carry an explicit positive xi^(2l) factor. Only the first coefficient
has a nonzero limiting contribution; all remaining terms are O(l^-2),
O(l^-6), O(l^-8), or exponentially small with polynomial weights.
This proves the whole S membership and limiting atom one for
I_l/g_(a,l), not only its leading asymptotic.

The exact ratio g_(a,l+2)/g_(a,l) has denominator
(2l-5)(2l-3)^2(2l-1)^2(2l+1), and numerator chi_a^6 d_l/d_(l-2).
This checks (5.5), including its O(l^-6) order. The inner w^0 ratio
is i_l^*+R_l i_(l+2)^*. For the outer ratio, note

    g_(b,l)=2 d_(l-2) xi^2 v_(l-2)^id s_(l-2)^id/E.

Hence the additional source has exactly the prefactor
E B_l A_l/(2d_(l-2)xi^2), which is O(l^-7), times
v_l^*[s_l^*+A_(l+2)s_(l+2)^*]. This checks (5.6). Thus h_a and h_b
are also S symbols with limit one. The prescribed low modes affect
only a finite polynomial in the angular fields. No division by d_0,
d_1 or a low Bessel zero is required.

## 6. Uniform reflected kernel and full geometric error

The complete ideal angular kernel was proved in the first-Born text;
I also independently checked its all-index coefficient derivation in
the preceding review. Here its Mellin scaling must be retained exactly:

    K_(R,x)(t)=-3 gamma_R x^2 integral
       H(-i chi_R^3 x[t+u sqrt(t^2-1)]/8) dmu(u).

The x^2 is forced by l=n+2. K_(R,x)(t) is not generally K_(R,1)(xt).
The beta representation of H has compact nonnegative scaling parameters,
and P_7(theta) only introduces a fixed degree-seven polynomial in the
cube-root variable. Thus the global bound (6.3) follows with
h(z)=3 max_{w^3=z} Re w. It is nonnegative, and positive real scaling
multiplies it by the cube root of that scale.

The proposed uniform perturbation inequality is correct: for any root
w of z+eta, product_{v^3=z}(w-v)=eta. At least one of the three
distances is at most |eta|^(1/3), so

    h(z+eta)<=h(z)+3|eta|^(1/3).

This works also at z=0 and needs no continuously chosen root. On
|t|=r>2, the branch sqrt(t^2-1)=t sqrt(1-t^-2) satisfies
t+u sqrt(t^2-1)=(1+u)t+O(r^-1) uniformly in u. The perturbation of
the H argument is O(x/r), controlled by the preceding inequality even
when u is close to -1. For t=r exp(i(-pi/2+phi)), the leading H
argument has angle -pi+phi modulo 2pi. Its maximal cube-root real part
is the amplitude times cos((pi-|phi|)/3). Taking 1+u<=2 gives exactly
(6.5), with constants uniform for x in [0,1] and |phi|<=phi_0<pi/2.

Integrating against the finite signed measure costs only its total
variation, fixed after choosing delta. The geometric coefficient
remainder cannot be treated as an arbitrary exponential-type error;
it retains the ideal triple-factorial coefficient g_l. Its absolute
sum is bounded by the positive kernel at the real argument
chi_R^3 delta(2r+1)/8. In particular it has the bound

    C_delta(1+r)^M
       exp(3(chi_R^3 delta/4)^(1/3)r^(1/3)+o(r^(1/3))).

This includes every lower angular power and arbitrary signs of the
coefficient remainder. The bound is E3 and hence also E2, but its
important additional information is the arbitrarily small order-1/3
growth constant. It was not deduced from an arbitrarily small positive
*exponential type*.

Fixing delta<1/8 makes that error constant strictly below the smallest
sector constant at x=1, because cos((pi-|phi|)/3)>=1/2. The finite-mode
polynomial is also negligible. Absorbing all polynomial prefactors into
an arbitrary eta r^(1/3) proves the stated uniform sector bound. This
is a genuine bound for the exact first-radiation formula with its
positive-support symbol representation, not an inference from
coefficientwise O(1/l) information.

For the full actual field W_R, the complete first-Born theorem gives a
global difference bounded by C exp(A(1+r)^(1/7)). Since 1/7<1/3 and
the sector constant has a strictly positive minimum, this difference
is absorbed in the same bound, uniformly in angle. This justifies the
explicit full-actual-field corollary. It does not prove any lower bound
or asymptotic ratio on the reflected Stokes ray.

## 7. Endpoint densities and exclusion of the arbitrary phase error

For an M symbol, integration by parts in a fixed finite Laplace integral
gives z_l=c+rho(0)/l+O(l^-2); the complete geometric error is smaller.
The r<1 summands of S are exponentially small. Since the Mellin density
is rho(-log x)/x, its value at x=1 is exactly rho(0).

Writing A_a=a^2/4 and A_b=b^2/4, I independently obtained

    U_R: A_R,        J_R: -A_R,
    V: A_b-A_a,     E^*: A_b-A_a,
    B^*: -A_b,      v^*: -A_a-A_b,
    s^*: A_a-2A_b.

These entries are the coefficients of 1/l for limiting constant one.
All nonleading terms of (5.3) have zero first endpoint density, so

    i^*: A_a-4A_b,
    h_a: A_a-4A_b,
    h_b: -3A_b.

This agrees with the companion's complete table. The rational d_(l-2)
is already in the *exact* ideal g; expanding it again would be wrong.
For the companion's normalized outer product, f_b^0/f_b^id equals
V[s_l^*+A_(l+2)s_(l+2)^*] and has first density -A_b.
The exact factor J_b^0/J_b^id=U_b^-2 has first density -2A_b.
Their product consequently has density -3A_b. This is a genuine equality
of first local densities, not equality of the entire symbols or of the
completed angular loads.

The earlier sign-alternating countertest does not contradict this
stronger actual-symbol result. For any S symbol tending to one,
l(z_l-1) has a fixed finite limit by the expansion just proved. The
sequence 1+(-1)^l/l does not have such a limit. It therefore cannot
be assigned the asserted positive-support M/S representation simply
from its O(1/l) bound. More generally the present proof keeps the
entire actual symbol, rather than replacing its error by a free phase.

## 8. Repaired conditional Watson interface

The initial cutoff defect and its repair are recorded above. In the
revised statement assume one and the same delta satisfies both the
kernel-ratio bound on [delta,1] and

    3(chi_R^3 delta/4)^(1/3)<c_0,

where the ideal lower bound is r^-M exp(c_0 r^(1/3)). Now isolate the
atom of mass one at x=1. The analytic density is bounded on a small
fixed interval [1-epsilon,1], so its ratio integral is O(r^-1/3).
Every other part of the finite signed measure is separated from one,
giving an exponentially small ratio by the assumed kernel bound.
The same fixed cutoff's complete geometric error and the finite
polynomial are exponentially small relative to the assumed ideal
lower bound. This proves W_R^0/K_(R,1)=1+O(r^-1/3) uniformly.
The actual E7 error is smaller than that lower bound as well, so the
same statement follows for W_R if included.

This reasoning does not prove the ideal one-root Watson hypotheses.
Nor does it prove derivative asymptotics without a further justified
holomorphic-sector argument. Those remain explicit additional tasks;
the unconditional Mellin and upper-bound results do not require them.

## 9. Boundary of the completed result

The proof supplies real new information about the specified physical
first-order data: exact positive-support local symbols, their endpoint
atoms and densities, and a uniform upper bound for their reflected
phase-changing fields. It does not prove a nonzero completed two-radius
or # contrast, a second-order outgoing-range obstruction, a nonlinear
family, an exact pair of admissible obstacles with the same fixed
plane-wave far field, or full uniqueness.

No additional numerical test or old Arb replay was needed in this
review. The finite exact shifted-kernel tests of the preceding audit
are not being relabeled as a new computation here; the needed whole
kernel identity was checked analytically. The revised complete packet
is ready for a fresh independent native check with its full dependencies,
but this reviewer has not started one and does not assert a result for it.

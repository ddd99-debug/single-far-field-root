# Joint axis normalization with a fixed analytic inverse

Author max2, round18, stage20261011T164627Z.
Status: COMPLETE AUTHOR DERIVATION, UNVERIFIED, NOT SUBMITTED.
The only accepted mathematical inputs are facts 652aba28e912217b and
c3b12ad171482057. All new supporting arguments are internal to this
manuscript and its companion FULL_SYSTEM.md; none is a graph predecessor.

## 1. Fixed model and the assertion being audited

Fix k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, real a,a2,epsilon, and an integer r>=1.
Put D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0, beta=sqrt(b),
g(theta)=epsilon cos(r theta), and

    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_q=-kappa^2 b(q+1)(q+2), T_q=L-lambda_q.

Assume an EXISTING n in {3,6,...} has mu(n) a positive integer and
mu'(x)>=r/3+delta for every x>=n, with delta>0. Let

    A_n={q>=n: q in3N and mu(q) is a positive integer}.

No infinitude of A_n is assumed. For q in A_n and sigma=+1 or -1,
write m=mu(q), F=exp(i sigma m theta), and let V be the corresponding
canonical formal column of c3b12ad171482057 with leading term F H_q,
H_q=(z^q-w^q)/(2i). Let h be its plus axis after the accepted first-wall
substitution Phi_+(z)=z+i a z^4, Phi_-(w)=w-i a w^4.

We prove internally: the exact three-mode formula below; a uniform
first-gap remainder for all these origins; a genuine analytic inverse
for one common joint coordinate map; its two-sided coefficient norm
bounds and grading; the exact first-gap cancellation for both signs.
FULL_SYSTEM.md treats the complete residual, not a truncated recurrence.

## 2. Exact first row, including background and g''

The complete leading-origin specialization of 652aba, Part D0 and
statement(11), is

    T_(q+3) A_(q+3)=Hcal_q F,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    gamma_q=4c_q/(q+1), f_q=lambda_q s_q,
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                   /[8(q+3)(q+1)(q+2)].        (1)

Only for this least nonzero origin are the inherited residuals R,C zero.
They are not set to zero on later amplitude rows.

Because LF=lambda_q F,

    [L,g]F=kappa^2(g''+2i sigma m g')F.

Define, for s in {r,-r},

    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2],
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                              -gamma_q(k^2+lambda_q).

Diagonal Fourier division gives the EXACT formula

    A_(q+3)/F = f_q/[6kappa^2 b(q+3)]
       +(epsilon/2) sum_(s=r,-r) N_(q,s)/Delta_(q,s) exp(is theta).
                                                               (2)

The -s^2 term is g'', and both k^2 and the entire s_q are retained.
There is no unspecified background remainder in (2).

All three denominators are legitimate. Integrating the slope gives
mu(q+3)>=mu(q)+r+3delta. Hence, for s=+/-r,

    Delta_(q,s)
      =kappa^2[mu(q+3)^2-(sigma mu(q)+s)^2]
      >=3kappa^2 delta mu(q+3)
      >=3kappa^2 delta beta(q+4)>0.                         (3)

The zero-shift denominator is exactly 6kappa^2b(q+3)>0. This verifies
both signs including q=n, without deleting any later periodic kernel.

## 3. Uniform leading coefficient and signs

Set

    C0=kappa^3(b-1)/8-20eta zeta a.

The identity eta^2=1 and zeta^2=3/4 gives
15/(eta zeta)=20eta zeta. Direct expansion of the full (1) therefore
gives, for real q tending to infinity,

    mu(q)=beta q+O(1),
    s_q=-C0+O(1/q), f_q=b kappa^2 C0 q^2+O(q),
    N_(q,s)=4kappa(2b-sigma beta s)q^2/(eta zeta)+O(q),
    Delta_(q,s)=2kappa^2(3b-sigma beta s)q+O(1).          (4)

The limit of mu'(x) is beta, so the assumption implies
beta>=r/3+delta and 3beta>r. In particular 9b-r^2>0.

For s=+/-r the coefficient of q exp(is theta) in (2) is

    epsilon(2b-sigma beta s)/[kappa eta zeta(3b-sigma beta s)].

Adding and subtracting the two coefficients yields

    B_sigma=B_R+i sigma B_I,
    B_R=C0/6+
        2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
    B_I=-2epsilon beta r sin(r theta)/[kappa eta zeta(9b-r^2)].
                                                               (5)

Thus, on every fixed Fourier strip t>=0,

    ||A_(q+3)/F-q B_sigma||_t <= C_t                    (6)

for ALL q in A_n, with C_t finite and independent of q and sigma.
Here the norm is applied to the finite three-mode quotient, equivalently
the centered Fourier norm of A_(q+3).

For precision, uniformity does not require a sequence of origins going
to infinity. Substitute x=1/q into each coefficient in (2), subtract
the coefficient qB_sigma from (5), and simplify the removable x=0
singularity using (4). The resulting functions extend continuously to
[0,1/n]. Their square roots have positive arguments; (3) prevents any
other denominator zero. They have finite maxima on this compact interval.
There are only two signs and three modes. Multiplying their maxima by
1 or exp(tr) proves (6). This also states the meaningful uniform bound
when A_n is finite. Asymptotic interpretations apply only along an
unbounded subset if one exists.

An independent sign check is

    (6b+2i sigma beta partial_theta)B_sigma
       =b C0+[4i sigma beta g'+8b g]/(kappa eta zeta).    (7)

On exp(is theta) its left multiplier is 6b-2sigma beta s, the same
sign as (4). The g'' contribution is lower order in (4), but remains
exact in (2) and in the uniform remainder.

If b=r^2/6 and mu(q)=m is an integer, then
12m^2=3+2r^2(q+1)(q+2) is 3 modulo4, since (q+1)(q+2) is even.
The left side is 0 modulo4, a contradiction. Thus an existing origin
and epsilon!=0 exclude the vanishing of the nonconstant coefficient
in B_R. This arithmetic check is only a diagnostic of (5).

## 4. The original amplitude is not initially the straightened axis

At the least origin the accepted complete recurrence gives no pure
coefficient at q+1 or q+2. The particular PDE inverse at q+3 has both
transverse exponents positive. The first wall fixes the harmonic cosine
coefficient at -aq F. Therefore the ORIGINAL plus pure coefficient is

    h^+_q=F/(2i),
    h^+_(q+3)=A_(q+3)/(2i)-aq F/2.

The accepted plus substitution contributes at degree q+3 from degree q

    (F/(2i)) [z^(q+3)](z+i a z^4)^q = aq F/2.

These two terms cancel EXACTLY. Mixed terms stay mixed under the
separate-variable first-wall substitution. Thus its complete plus axis h
satisfies

    h_q=F/(2i), h_(q+1)=h_(q+2)=0,
    h_(q+3)=A_(q+3)/(2i).                               (8)

This calculation applies to sigma=-1 with the same 1/(2i) convention:
complex conjugation of the real polynomial H_q does not replace H_q
by its negative.

## 5. A real analytic joint map and an explicit inverse estimate

Define fixed real trigonometric polynomials, independent of q and sigma,

    u=-B_R,
    v=-B_I/beta=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3, z+u(theta)z^4),
    Tphi h=h composed with phi.                         (9)

For a series h=sum h_(p,ell)z^p exp(iell theta), define

    ||h||_(R,t)=sum_(p>=0,ell in Z)|h_(p,ell)|R^p exp(t|ell|).

This is a Banach algebra. If U=||u||_t' and V=||v||_t', the direct
monomial expansion gives

    ||Tphi h||_(rho,t')<=||h||_(rho+U rho^4,t'+V rho^3).
                                                               (10)

Indeed the image of exp(iell theta)z^p has norm at most
exp(|ell|(t'+Vrho^3))(rho+U rho^4)^p. Absolute summation proves (10).
At any finite cutoff it suffices to extend the input polynomial,
apply (10), and project the output: degree never decreases.

Here is a constructive inverse, not merely a formal inverse assertion.
Choose t>0 and 0<s<=min(t,1), put t'=t-s, and define

    U=||u||_t, V=||v||_t, U1=||u'||_t, V1=||v'||_t,
    K=1+U+V+U1+V1.

Choose rho>0 with

                       rho^3 K <= s/64.               (11)

In the coefficient Banach algebra at (rho,t'), seek

    psi(theta,z)=(theta+A(theta,z), z(1+B(theta,z))),
    A=-z^3 v(theta+A)(1+B)^3,
    B=-z^3 u(theta+A)(1+B)^4.                           (12)

Restrict to A,B with transverse degree at least3, and the closed ball
||A||<=s, ||B||<=1/4, equipped with distance
max(||Delta A||/s,4||Delta B||). A periodic coefficient composed with
theta+A is defined by its Fourier exponential series. On this ball

    ||u(theta+A)||<=U, ||v(theta+A)||<=V,
    ||u(theta+A1)-u(theta+A2)||<=U1||A1-A2||,
    ||v(theta+A1)-v(theta+A2)||<=V1||A1-A2||.

For the differences integrate the derivative along the line segment
between A1 and A2 and expand Fourier exponentials; its norm is bounded
by the displayed derivative norm at the input strip t. No loss is
iterated here.

The two self-map bounds are rho^3 V(5/4)^3 and rho^3 U(5/4)^4.
Condition (11) makes these at most s/32 and 5s/128, respectively,
hence inside the indicated ball. The Lipschitz row bounds in its
weighted distance are

    rho^3[V1(5/4)^3+3V(5/4)^2/(4s)],
    4rho^3[s U1(5/4)^4+U(5/4)^3].                      (13)

Using s<=1, (5/4)^3<2 and (5/4)^4<5/2, these are bounded above by
(2s+75/64)/64 and (10s^2+8s)/64, both strictly below1/2.

Starting at A=B=0, iteration of (12) is Cauchy with geometric error
in this complete algebra, so has a unique fixed point there. This
argument proves the contraction assertion directly. The resulting
series converge absolutely, hence define jointly holomorphic functions
in |z|<rho, |Im theta|<t'; at t'=0 they still define convergent transverse
series with absolutely summable periodic coefficients. A positive output
strip is obtained by choosing s<t. Every coefficient is real on real
theta,z and is 2pi-periodic, because the iteration has those properties.

Equations (12) are exactly phi composed with psi=identity. Their unique
formal solution has A=O(z^3), B=O(z^3). Formal substitution by a map
with identity first jet is invertible degree by degree: at the first
degree where two inverse candidates differ, their difference is
unchanged by composing with phi. This proves psi composed with phi
is also identity. These formal identities are analytic identities on
smaller domains where the compositions converge. Thus psi is a TRUE
near-identity analytic inverse germ, uniform along the compact circle.

The same monomial proof as (10) gives

    ||Tphi^(-1)h||_(rho,t')<=||h||_(5rho/4,t).

Condition (11) also gives rho+||u||_t' rho^4<=5rho/4 and
t'+||v||_t' rho^3<=t. Consequently BOTH maps satisfy

    ||Tphi h||_(rho,t-s)<=||h||_(5rho/4,t),
    ||Tphi^(-1)h||_(rho,t-s)<=||h||_(5rho/4,t).          (14)

All constants and choices depend only on the fixed model and selected
strip margin, never on q, sigma, or a Taylor cutoff. Each inequality
also holds after truncating both sides to the same output/input degree.
They are estimates between smaller domains, not a same-domain bounded
inverse claim.

## 6. Grading, rotation, and all later true kernels

In (9) every added factor costs three degrees and shifts angular
frequency by one of 0,+r,-r. Thus a coefficient from p to p+3j in
Tphi shifts frequency by at most jr. The inverse has the same property.
To prove the latter directly, in (12) expand u(theta+A),v(theta+A) in
powers of A. Inductively an A or B coefficient at degree3j has frequency
in {tr: |t|<=j}; the initial u or v contributes at most r and the
initial z^3 pays that one shift. Products add both budgets. This
proves the assertion at each degree, and then for substitution into
arbitrary exp(iell theta)z^p.

The factors in (9) therefore commute exactly with
R0 h(theta,z)=h(theta,omega z), omega=exp(-2i alpha), since omega^3=1.
The inverse commutes as well. In particular Tphi commutes with all
three degree-character projections Pi_c.

For an existing origin(q,sigma), every input coefficient at degree d
lies in |ell-sigma mu(q)|<=r floor((d-q)/3). Both maps preserve this
entire cone by the preceding grading. At any later admissible p>q,

    mu(p)>mu(q)+r(p-q)/3.

So neither sign +/-mu(p) can be produced by that lower origin in
degree p. The map is identity at the initial degree. Hence the two
kernel parameters at EVERY admissible degree retain exactly their
original values. This also holds for an arbitrary coefficientwise
sum over all origins; only finitely many contribute at a fixed degree.
No assumed infinite origin family, division at an origin, or deletion
of a later zero mode occurs.

For arbitrary data with degree-d band |ell|<=mu(d), d>=n, the same
grading and slope show that both transformed data retain this band.

## 7. Zero input strip is treated by bandwidth, not negative widths

On the band |ell|<=mu(d)<=beta d+c_b, c_b=3beta/2+1/2, one has for
every t>=0

    ||h||_(R exp(-beta t),t)<=exp(c_b t)||h||_(R,0).    (15)

This is the termwise inequality exp(t|ell|)<=exp(c_b t)exp(beta td).
For given R>0, choose any small positive t and 0<s<t, then rho>0
so that (11) and 5rho/4<=R exp(-beta t) hold. Apply (15) followed by
(14). This supplies a positive output strip and radius from a zero-strip
banded norm, with one fixed constant exp(c_b t), independent of the
origin and cutoff. The argument applies to the inverse too, because
the inverse preserves the band. No positive-strip estimate is used
with a negative output strip.

## 8. Exact scope of the first cancellation

In (9), only h_q can contribute a new term to degree q+3. By (8),

    h'_q=F/(2i), h'_(q+1)=h'_(q+2)=0,
    h'_(q+3)/h_q=A_(q+3)/F+q u+i sigma mu(q)v.          (16)

Equations (5),(6) and mu(q)-beta q=O(1) imply

    ||h'_(q+3)/h_q||_t <= C'_t,

uniformly on the existing origins and both signs, since
B_sigma+u+i sigma beta v=0. In detail,

    h'_(q+3)/h_q=
       [A_(q+3)/F-qB_sigma]+i sigma[mu(q)-beta q]v.

The last difference is bounded, for example by c_b from (15).
This completes the audit of appendix A1--A9 at the first-gap scope.
It is not an estimate for a complete later inhomogeneous row or column.

The new result in FULL_SYSTEM.md explains why the same coordinate
change, despite this exact useful cancellation, leaves a specific
all-order raw-row obstruction. The full signed canonical norm remains
unproved. All statements in this file remain author derivations until
an authorized whole native submission is accepted.

# Endpoint transfer for a complete Mellin symbol

STATUS = AUTHOR_MATHEMATICAL_CANDIDATE / NOT_FRESH_VERIFIED.
This is new root mathematics. It is not included in the already running M98
request. The original obstacle alternatives and the actual signed mismatch
remain UNRESOLVED. In particular, the hypothesis below has not been proved
for the complete actual mixed source. No previous verdict is a premise.

## Exact statement

Fix real gamma>0 and 0<p<1/2. Let G be a nonzero entire function such that
log(max(1,M_G(s))) <= C(1+s^p) for all s>=0. Put F(z)=exp(gamma*z)G(z).
Fix theta in (0,1). Suppose the complete sequence a_n, n>=0, satisfies

    a_n = c + integral_theta^1 t^n K(t) dt + e_n,
    |e_n| <= C_e theta^n.                                      (1)

Here c is complex, K belongs to L^1([theta,1]), and K is the restriction of
a holomorphic function on a complex neighborhood of 1. Finite alterations
of a_n are allowed only through the exact e_n in (1), with an enlarged C_e.
No tail or low coefficient is silently discarded. Define the entire
coefficient multiplier

    H(z) = sum_(n>=0) a_n [z^n]F * z^n.                         (2)

Choose a fixed q with p<q<1-p. There is, for every sufficiently large R,
a radius r_R in [R,2R] on which the conclusions below hold as R tends to
infinity. If c!=0, then

    H(r_R)/F(r_R) -> c.                                        (3)

If c=0 and K is not identically zero near 1, let m>=0 and kappa!=0 be its
exact finite order and coefficient there:

    K(t)=kappa*(1-t)^m+O(|1-t|^(m+1)).

Then

    r_R^(m+1) H(r_R)/F(r_R) -> kappa*m!/gamma^(m+1).             (4)

In either case the exponential type, in the convention
tau(J)=limsup_s log(max(1,M_J(s)))/s, is exactly gamma. Moreover both
H(z)+H(-z) and H(z)-H(-z) have type gamma. Thus the even function has
an actual unbounded even coefficient subsequence with

    limsup_(n even) (n! |[z^n](H(z)+H(-z))|)^(1/n) = gamma.      (5)

This statement concerns a complete multiplier of the same F. For a finite
signed combination of representations (1) acting on this same F, it applies
to the sum c and the sum K only if the resulting constant or analytic germ
is nonzero. Individual nonzero terms are not sufficient.

## The good-radius input, with its exact strength

The following author lemma is a dependency; its complete independent proof
is being prepared in c016_good_radii_audit_001 and must accompany any fresh
request accepting this result. It has not been granted by M98.

For a nonzero entire G of the stated growth, 0<p<1, and 0<q<1-p, each
sufficiently large R admits r in [R,2R] for which, uniformly on |z|=r and
|h|<=R^q,

    G(z+h)/G(z) = 1+O(R^(p+q-1) log R),
    min_(|z|=r)|G(z)| >= exp(-C_1 R^p log R).                  (6)

All constants depend on the fixed G,p,q. The circles and neighborhoods in
(6) are zero free. The lemma can be established by genus-zero factorization:
Jensen gives O(R^p) zeros of modulus <=4R; exclude the intervals of radii
within 2R^q of their moduli, and choose a remaining radius at which the sum
of reciprocal radial distances is at most O(R^(p-1)log R), by integration
over [R,2R]. Far zeros have reciprocal sum O(R^(p-1)). This bounds G'/G
throughout the required annulus, and line integration gives the ratio.
The same product gives the stated minimum modulus. This paragraph is only
a precise dependency description, not a replacement for that full proof.

## Exact operator identity and the geometrically small remainder

The sequence a_n is bounded by |c|+||K||_1+C_e. Thus (2) converges locally
uniformly and tau(H)<=gamma. Termwise integration, justified by uniform
absolute convergence of F(tz) for t in the compact interval [theta,1], gives
the exact entire identity

    H(z)=c F(z)+integral_theta^1 K(t)F(tz)dt+E(z),
    E(z)=sum e_n [z^n]F*z^n.                                  (7)

In particular E is retained, not equated to zero. Choose a fixed eta>0
with theta(1+eta)<1 and put sigma=gamma*theta(1+eta)<gamma.
Cauchy's inequality on the circle of radius (1+eta)s gives, for s>0,

    sum |[z^n]F|s^n <= (1+eta)/eta * M_F((1+eta)s).

Since M_F(v)<=exp(gamma*v+C(1+v^p)), (1) implies

    M_E(r)<=C_2 exp(sigma*r+C_3(1+r^p)).                       (8)

At the radii (6), |F(r)|>=exp(gamma*r-C_1 R^p log R). Hence
E(r)/F(r) decays exponentially in r, even after any fixed polynomial
factor in r. All constants here are fixed before R tends to infinity.

## The complete endpoint integral

Write I(r)=integral_theta^1 K(t)F(tr)dt and set u=r(1-t). Exactly,

    I(r)/F(r) = (1/r) integral_0^((1-theta)r)
        exp(-gamma*u) K(1-u/r) G(r-u)/G(r) du.                 (9)

Split this complete integral at R^q; for large R the split lies strictly
inside the integration interval. For 0<=u<=R^q, (6) gives the uniform
relative estimate G(r-u)/G(r)=1+O(epsilon_R), where
epsilon_R=R^(p+q-1)log R tends to zero. If K has the leading germ in (4),
holomorphy implies, uniformly on this whole short interval,

    K(1-u/r)=kappa*(u/r)^m+O((u/r)^(m+1)).

The latter remainder is integrated against exp(-gamma*u), rather than
bounded by its largest endpoint value. Consequently the short integral is

    kappa/r^(m+1) * integral_0^(R^q) exp(-gamma*u)u^m du
      + O(epsilon_R/r^(m+1)+1/r^(m+2)).                       (10)

The integral in (10) tends to m!/gamma^(m+1). Its discarded scalar tail is
bounded by a polynomial in R^q times exp(-gamma*R^q).

The remaining part of the original integral is controlled without a local
ratio assertion. Growth of G and the minimum modulus in (6) give, uniformly
for theta*r<=tr<=r,

    |G(tr)/G(r)| <= exp(C_4 R^p log R).

Returning to t in this part of (9), its absolute value is therefore at most

    ||K||_1 exp(-gamma*R^q+C_4 R^p log R).                    (11)

Because q>p, (11) tends to zero faster than every negative power of r.
Equations (8)--(11) prove (4). The same argument with K merely bounded near
1 shows I(r)/F(r)=O(1/r)+o(1/r), sufficient to prove (3). This also covers
the case in which K is identically zero near 1. There is no lower bound
claim when c=0 and that analytic germ vanishes identically.

## Opposite exponential and actual even subsequence

At the same positive r, the exact formula (7) at -r gives

    |H(-r)| <= C_5 exp(-gamma*theta*r+C_6(1+r^p))
                 +C_2 exp(sigma*r+C_3(1+r^p)).                (12)

The first term bounds cF(-r) and the full integral using t>=theta; the
second is the complete error E(-r). Each exponent in (12) is strictly
smaller than gamma*r. In either nonzero case (3) or (4),

    |H(r)| >= C_7 r^(-m_0) exp(gamma*r-C_1 R^p log R),

with m_0=0 or m+1. Hence H(-r)/H(r)->0. This proves that H and both its
even and odd parts have type at least gamma. The bounded multiplier and
(7) give the opposite upper bound.

For completeness, the coefficient/type equivalence used in (5) requires no
coefficient sign. If |f_n|<=C A^n/n!, the maximum modulus is <=C exp(A r).
Conversely, from M_f(r)<=C exp(A r) and Cauchy's inequality at r=n/A,
n!|f_n| <= C n! exp(n)(A/n)^n; the nth root tends to A by Stirling.
Taking A down to the type proves tau(f)=limsup(n!|f_n|)^(1/n).
The odd coefficients of the even part are exactly zero, so its positive
limsup is realized on an unbounded even subsequence. This is a full-sum
conclusion under (1), not a largest-term argument.

## Counterattacks and the still missing actual-source interface

1. Nonzero summands do not replace the nonzero combined germ hypothesis.
   The two exact symbols a_n=1 and b_n=-1 each have nonzero constants and
   annihilate each other in their sum, for every nonzero G.
2. An integer estimate a_n=1+O(1/n) alone does not supply (1). For example,
   a_n=1+(-1)^n/(n+1) has an extra integral_0^1 F(-tz)dt. It cannot be
   substituted for the positive-interval kernel in (7); its coefficient
   oscillation carries an additional endpoint. This example is a warning
   about representation, not a claimed counterexample to (3) under (1).
3. If c=0 and K vanishes near 1, a smaller endpoint can determine the type.
   Taking K=0 and e_n=theta^n gives H(z)=F(theta*z), of type gamma*theta.
4. The restriction p<1/2 is used to choose p<q<1-p. No claim at the
   borderline is obtained by taking q to an endpoint.
5. The existing exact source C_b-Q C_a includes the complete angular
   conversion, the radial multiplier in its derivative-Legendre basis,
   and several actual radiation blocks. No representation of this whole
   source as (2), or as a finite signed family acting on one common F,
   has been proved here. Applying (3)--(5) to it would be an unproved
   hypothesis. The local Mellin Bessel-symbol work is a potential input
   to that interface, not its completion.

No computational certificate or Lean theorem is asserted for this note.
A future acceptance request must include the complete good-radius proof,
this complete note, and every actual application claimed in that request.

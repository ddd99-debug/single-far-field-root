# Finite local expansion of a bounded parity recurrence

New root author candidate. NOT_FRESH_VERIFIED. This is a finite algebraic
identity and a quantitative approximation lemma. Its proposed use in the
actual signed sum is exploratory and not a conclusion of the lemma.

## 1. Complete abstract statement

Fix an integer center l and an integer N>=1. Suppose complex numbers
x_j are defined for j=l-2N,l-2N+2,...,l+2N, with |x_j|<=B. For every
interior index j=l-2(N-1),...,l+2(N-1), in the same parity, suppose

    x_j=f_j+a_j x_(j-2)+b_j x_(j+2),
    |a_j|+|b_j|<=eta,                                (1)

where B>=0 and eta>=0. For a path sigma=(sigma_1,...,sigma_t) with each
sigma_i in {-1,+1}, put j_0=l, j_h=l+2 sum_(i<=h) sigma_i, and

    weight(sigma)=product_(h=0)^(t-1) c(j_h,sigma_(h+1)),
    c(j,-1)=a_j, c(j,+1)=b_j.

The empty path has weight1 and endpoint l. Define the finite expression

    P_N(l)=sum_(t=0)^(N-1) sum_(sigma in {-1,+1}^t)
                                      weight(sigma) f_(j_t).      (2)

Then the exact identity and its absolute error estimate are

    x_l-P_N(l)=sum_(sigma in {-1,+1}^N) weight(sigma) x_(j_N),
    |x_l-P_N(l)|<=B eta^N.                             (3)

No positivity, smallness of eta, infinite inverse, or value of a boundary
coefficient outside this finite index interval is a premise of (3).

For a parameter version, suppose a(nu+2s), b(nu+2s), f(nu+2s) are
holomorphic on an open set Omega for every integer |s|<=N-1. Replacing
the indices in (2) by nu+2s defines a holomorphic P_N(nu) on Omega.
This statement does not assert an analytic interpolation of x. At those
integer nu where (1) and the endpoint bound hold, the approximation (3)
still compares this finite holomorphic expression to the actual x_nu.

## 2. Proof of the exact identity and uniform bound

For N=1, (3) is exactly (1) at the center. Inductively expand each
endpoint x_(j_t) by (1) at the next depth. The load terms give precisely
the paths of length t in (2); the two neighbor terms extend each path
by -1 or +1 and give the next-depth remainder. All sums are finite, so
there is no exchange of an infinite limit, and all used equations lie
inside the specified interval. This proves the identity for every N.

The total absolute path weight at depth0 is one. Each path at depth t<N
acquires two extensions whose absolute weights sum to at most eta times
the old absolute weight, by (1). Induction therefore bounds the total
absolute depth-N weight by eta^N. Multiplying each by the endpoint bound
B proves the error inequality. This reasoning does not count a separate
factor 2^N: the sum of the two coefficient moduli already includes both
choices. The holomorphy assertion follows from finite sums and products
of the specified shifted holomorphic functions.

## 3. A fully specified small-coefficient interface

For integers j>=128 set

    eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

Suppose fixed complex p_j,t_j satisfy

    |p_j|<=4j eps_j,
    |t_j|<=4(j+6)eps_(j+2),                         j>=128. (PT)

Suppose a bounded sequence x satisfies, for every integer j>=130,

    -p_(j-2)x_(j-2)+(1-t_(j-2)+p_j)x_j+t_j x_(j+2)=F_j. (4)

Write B=sup_(j>=128)|x_j|. Put D_j=1-t_(j-2)+p_j and define

    f_j=F_j/D_j, a_j=p_(j-2)/D_j, b_j=-t_j/D_j.

For each integer l>=260 choose N=floor(l/4) and J=l-2(N-1).
Then P_N(l) is defined by (2), entirely from the coefficients and loads
between l-2(N-1) and l+2(N-1). It obeys the explicit estimate

    |x_l-P_N(l)| <= B [16(J+6)eps_(J-2)]^N.             (5)

There is a finite constant C0 independent of x,F such that the logarithm
of the bracket power is bounded above by

    -(1/4) l^2 log l + C0 l^2.                          (6)

In particular, for every 0<c<1/4, there is C_c depending on c and B
with |x_l-P_floor(l/4)(l)|<=C_c exp(-c l^2 log l).
If B=0 the error is zero and no logarithm of B is taken.

## 4. Proof of the interface and the rate

Termwise factorial comparisons give eps_j<=16*64^j/(j!)^2 and

    eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000,
                                                        j>=128.

A direct starting bound is eps_128<=2^(-512): grouping the factors of
128! in blocks 2^m+1,...,2^(m+1), m=0,...,6, gives
128!>=2^(sum m 2^m)=2^642. Insert this in the displayed majorant.
These elementary estimates imply that polynomial factors of degree one
times these eps sequences decrease on the index ranges used below.

By (PT), |D_j-1|<=(8j+16)eps_j<1/2 for j>=130; for example the initial
bound is 1056 eps_128<1/2 and it decreases thereafter. Thus division by
D_j is legitimate and

    |a_j|+|b_j|
       <=8(j-2)eps_(j-2)+8(j+6)eps_(j+2)
       <=16(j+6)eps_(j-2).                            (7)

The last majorant decreases for j>=130, by the eps ratio. In the expansion
at l all interior path indices are at least J, and every endpoint is at
least l-2N>=130. Consequently (7) supplies eta=16(J+6)eps_(J-2) at
every interior node, and the endpoint values have modulus at most B.
Section2 proves (5).

Here J=l/2+O(1), N=l/4+O(1). The elementary factorial inequality
log(k!)>=k log k-k gives

    log[16(J+6)eps_(J-2)]
       <=-2(J-2)log(J-2)+(log64+2)(J-2)+O(log J)
       =-l log l+O(l).

Multiplication by N proves (6). The constants depend only on the explicit
majorants and the fixed starting threshold, not on unknown asymptotic
behavior of the solution. Absorbing C0 l^2 in the slack (1/4-c)l^2 log l
for large l, and increasing a constant for the finite initial range,
gives the last assertion.

## 5. Counterattacks and the actual research boundary

Exact forcing matters. P_N is built from the exact F and exact p,t; a
real-radial replacement or a forcing with the same factorial upper bound
does not automatically give the same P_N. Equation(3) would then need
the corresponding forcing error at every path depth.

The bounded endpoint hypothesis matters. Small coupling coefficients do
not control a remainder containing arbitrarily large endpoint values.
For example x_j=b_j x_(j+2) admits rapidly increasing solutions when
nonzero b_j tend rapidly to zero. Formula(3) remains an identity for such
solutions, but no uniform B is available.

The analyticity statement keeps N fixed on its open parameter domain.
Choosing N=floor(Re nu/4) does not define a holomorphic function of nu.
In a contour argument one would have to fix a common N for that contour
and verify ALL its shifted coefficient domains and uniform remainders.
The integer estimate(5) by itself supplies neither that verification nor
an analytic interpolation of the entire original sequence.

In the current research the coefficient form(4) is the actual M02
recurrence, but the present theorem treats (PT), boundedness and the exact
equations as explicit hypotheses. The finite expansion may offer a way
to approximate actual integer data on a moving index window without first
constructing an exact holomorphic interpolation of its head dependence.
This is a proposed use, not an established connection to the signed sum.

Still required are the relevant complex domains of ALL shifted p,t,F;
their holomorphic conjugate conventions; the complete angular and radial
operations; and an error estimate AFTER every multiplication and signed
summation. The very small bound(5) must be compared to that actual target
norm. No saddle deformation, nonzero Borel singularity, signed lower
bound, QTAIL assertion or original obstacle alternative follows here.

No numerical test, external asymptotic theorem, prior verifier agreement,
or Lean formalization is used as proof of this candidate.

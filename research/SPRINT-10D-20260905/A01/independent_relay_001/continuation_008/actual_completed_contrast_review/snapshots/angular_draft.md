# Full angular conversion of the actual first-radiation load

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New mathematical work; no frozen source is modified. The local-symbol
statements below are proved here. Their sector consequences explicitly
use the separate complete ideal-Watson and completed-transfer proofs.
No verifier verdict is a premise. This is an auxiliary calculation for
the prescribed M33 first-order solution, not the unrestricted physical
obstacle-uniqueness theorem.

## 1. Definitions and the precise symbol algebra

Write D_l=(2l-1)!!, d_l=l(l-1)/(2(2l+1)), p_l=(-i)^l. A symbol in M
has, for every L>0, the representation

    h_n=c+integral_0^L rho(y)exp(-ny)dy+O_L(exp(-Ln)),            (1.1)

where the same real-entire rho works for every L. S is the finite sum
of r^n M symbols, 0<r<=1. The full Bessel-symbol proof proves the closure
under products, fixed shifts, and inverses of M symbols with nonzero
limit by actual finite-interval convolution and Volterra inversion.
Only those operations, and the normally convergent sums established
below, are used. A rational function bounded at infinity is in M;
1/(n+c) has density exp(-cy). If a proper rational function is O(n^-m),
its density has zero derivatives of orders 0 through m-2 at zero.
This follows either by its exact Laplace integral or partial fractions.

All formulas concern sufficiently large n. Finite exceptional indices
are assigned their prescribed actual values. A finite alteration of
an angular expansion contributes an angular polynomial, retained in
every entire function below. In particular no small-index Bessel zero
is divided out.

For the actual standing coefficients, at each R=a,b put

    f_l=f_l^id H_l,  f_l^id=A z^l/D_(l-1),  H in S, H_l -> 1,
    (A,z)=(C,b^2/a) at a, and (C xi,b) at b.                  (1.2)

Here xi=a/b and C=xi/[2b^2(1-xi^2)]. The full real Bessel-symbol formulas
give (1.2), including its geometric terms. Also

    J_l^0=R^(2l) U_l(R)^(-2)/D_l^2,
    mu_l=-(l+1)/R+M_l,  M_l=(partial_R U_l(R))/U_l(R) in M.   (1.3)

The local density defining U is entire jointly in y and R on compact
positive-R sets; differentiating its displayed convergent series and
the complete beta-tail bounds proves (1.3). Thus the limiting constant
of M is zero. Shifting M by any two fixed indices preserves its first
density value. The difference M_(n+j)-M_(n+k) therefore has density
zero at y=0. We will also use the uniform shifted density e^(-jy)rho(y).

The actual radiation coefficients are

    w_l=g_l h_l,  g_l=gamma d_(l-2) chi^(3(l-2))
                           /[D_(l-3)D_(l-2)D_(l-1)],       (1.4)

where h in S, h_l -> 1. At a, chi^3=b^4/a and
gamma=2bC/(1-xi^2); at b, chi^3=b^3 and gamma_b=xi^3 gamma_a.
The exact first density of h_b is -3b^2/4. The exact first density
of U_l(b)^(-2) H_l at the outer sphere is also -3b^2/4. These two
equalities are proved by the eight-row density calculation in
FIRST_ENDPOINT_COEFFICIENTS.md, rather than inferred from an allowed
O(1/l) perturbation.

## 2. A summation fact with the entire remainder

We will form infinite sums of shifted S symbols multiplied by proper
rational functions. Here are the bounds justifying every such sum used
below, including its exponentially small integer error.

A product of m factors 1/(n+c_j), with real c_j>=-1 and |c_j|<=C(r+1),
has an inverse-Laplace density bounded on |y|<=L by

    exp(C(r+1)L) L^(m-1)/(m-1)!,                           (2.1)

and on y>=0 by exp(y)y^(m-1)/(m-1)!. Indeed each density is exp(-c_j y),
and convolution along the segment from 0 to y has simplex volume
|y|^(m-1)/(m-1)!; along that segment the sum of the absolute lengths is
|y|. This is why the exponent in (2.1) is O(rL), not O(r^2 L).
The bounded rational prefactors below are products of a fixed number
of expressions 1+O(r)/(n+c), with c>=-1. Their atoms and density norms
introduce only a fixed polynomial in r and an exp(C(r+1)L) factor.
Shifting a fixed S symbol by 2r multiplies its density by exp(-2ry)
and its atom by a number at most one for every positive geometric
summand. The bounds on complex disks again cost exp(2rL); on the real
interval they cost no such exponential.

Consequently a series with r-th rational density of degree m>=r,
coefficient at most K^r/r!, and the bounds just stated converges
normally on every complex y disk. The same is true without 1/r!
when m>=2r. Polynomial multiplicities in r do not matter. The sums
are real entire. If all summands are proper of order at least m0,
their summed density has zero derivatives through m0-2.

For completeness, these conclusions also preserve the O(exp(-Ln))
error in (1.1), not just a formal density. Fix L and take n>=N>2.
On the positive line each m-fold rational kernel has integral against
exp(-Ny) at most (N-1)^(-m). Its part y>=L against exp(-ny) is at most

    exp(NL) exp(-nL) (N-1)^(-m).                          (2.2)

The same estimate, with a fixed polynomial in r, holds for the stated
rational prefactors. In multiplying by a shifted S symbol, use its
actual representation on [0,L]. The error is at most
C_L exp(-Ln)exp(-2rL) times the bounded rational coefficient; the
convolution part crossing total length L is bounded by (2.2) times
the bounded density on [0,L]. Finite geometric summands are handled
separately. Choose N large enough that K/(N-1)^2<1 whenever the
1/r! is absent. Summing all these absolute errors gives C_L exp(-Ln).
The compact-disk density sums agree for all L, so this proves the full
local representation. The same argument covers a second index s<=r,
provided the remaining denominator count is at least 2r and the number
and prefactor norms of the s-summands are polynomial times K^r.

## 3. Exact conversion from Legendre to ordinary Taylor coefficients

The finite Legendre formula gives, for n,r>=0,

    [t^n]P_(n+2+2r)'' / [t^n]P_(n+2)''
                 =(-1)^r (n+5/2)_r/r!,
    [t^n]P_(n+2r) / [t^n]P_n
                 =(-1)^r (n+1/2)_r/r!,
    [t^n]P_(n+2)'' / [t^n]P_n=(2n+1)(2n+3).              (3.1)

The phases p_(n+2r)/p_n or i^(n+2r)/i^n supply a second (-1)^r.
Thus the lower angular terms have the nonalternating conversion factors
in (3.1), while any alternating sign in a radial tail below is retained.

For (1.4), write n=l-2. Its exact shifted ideal ratio is

    g_(n+2+2r)/g_(n+2)
       =(chi^6/64)^r (d_(n+2r)/d_n)
         /[(n-1/2)_(2r)(n+1/2)_(2r)(n+3/2)_(2r)].       (3.2)

The ratio of d's is exactly

    (1+2r/n)(1+2r/(n-1))(1-2r/(n+2r+1/2)).              (3.3)

In multiplying (3.2) by (n+5/2)_r/r!, cancel the numerator with
(n+3/2)_(2r). For r>=1 the remaining denominator has 5r linear
factors, namely the first two Pochhammers in (3.2), the factor
n+3/2, and (n+r+5/2)_(r-1). Section 2 applies. Hence the exact ordinary
Taylor symbol for W# differs from h_(n+2) by an S symbol whose density
vanishes to order four at zero. In particular that angular correction
is O(n^-5), with a complete local Mellin representation and full
geometric error, not an arbitrary O(n^-5) sequence.

For the A1 standing series (1.2), the corresponding exact factor is

    (z^2/4)^r (n+5/2)_r/[r!(n+3/2)_(2r)].               (3.4)

After the same cancellation there are r denominator factors. Section 2
applies with its 1/r!, proving that the exact ordinary Taylor symbol
is in S with atom 1. Its principal Taylor function is

    -A z^2 [2(-izt)+3] exp(-izt).                       (3.5)

Equivalently the exact standing function is, for every sufficiently
small fixed delta>0, a finite signed Mellin integral of polynomial
carriers of the form P_q(t)exp(-izqt), delta<=q<=1, plus an entire
error bounded by C_delta(1+|t|)^M exp(z delta |t|). The atom at q=1
in the coefficient symbol has mass 1, and the remaining endpoint
density is analytic. Equation (3.5) therefore gives

    K_R^0(t)=2i A z^3 t exp(-izt)[1+O(1/t)]             (3.6)

uniformly in every closed sector with Re(-izt)>=c|t|. This is the
ordinary complex Laplace endpoint estimate on a finite interval:
the continuous endpoint density contributes a relative O(1/|t|),
and all support separated from 1 has a strict linear exponential gap.
Choose delta below c/z before estimating the full geometric error.
On the opposite sector the same representation gives an upper bound
C_epsilon exp(epsilon |t|) for every epsilon>0. Finite polynomials
are included in these assertions.

The same argument applies to

    (G_R^0)#=sum_l (2l+1)p_l R^(l-1)U_l(R)^(-1)P_l/D_l.

Its principal Taylor function is (1/R-2it)exp(-iRt). The additional
rational factor (2n+4r+1)/(2n+1) in its r-th angular term is bounded
at infinity, and the denominator count is again r. Thus

    (G_R^0)#=-2it exp(-iRt)[1+O(1/t)]                  (3.7)

with the same full finite-Mellin representation and opposite-sector
arbitrarily small linear-type bound.

## 4. The full D commutator, including its double angular tail

The exact identities in the two angular bases are

    (1-t^2)P_l''=-l(l-1)P_l
                          +2 sum_(j<l, same parity)(2j+1)P_j,
    D_mu P_l''=2 sum_(j<l, same parity)(2j+1)(mu_j-mu_l)P_j.  (4.1)

Consider the ordinary t^n coefficient in D_mu W#. Put l=n+2h+2 and
j=n+2s, where h>=0 and 0<=s<=h. Relative to the principal t^n
coefficient of W#, its exact summand is

    (-1)^(h+s) 2(2n+4s+1)(mu_(n+2s)-mu_(n+2h+2))
       /[(2n+1)(2n+3)] * (n+1/2)_s/s!
       * [g_(n+2h+2)/g_(n+2)] h_(n+2h+2).              (4.2)

The h=0 summand is

    [2(mu_n-mu_(n+2))/(2n+3)] h_(n+2)
          =[2/(Rn)+O(n^-2)] h_(n+2).                  (4.3)

This is an actual local-symbol expansion: the linear part of mu gives
mu_n-mu_(n+2)=2/R, and its M difference has density zero at zero.

For h>=1, cancel (n+1/2)_s in (3.2). At least 6h-s>=5h denominator
factors remain. The rational prefactor in (4.2) is O(1/n), apart from
the factor mu_(n+2s)-mu_(n+2h+2), whose constant is
2(h+1-s)/R and whose density obeys the shift bounds of Section 2.
It follows that every such summand is proper of order at least 5h+1.
The additional bounded rational factors (3.3) have polynomial h bounds.
Section 2, summed over s<=h with its factor 1/s!, proves normal
convergence of the entire densities and the whole O(exp(-Ln)) tail.
Thus the exact normalized Taylor coefficient of D_mu W# is an S
symbol with atom zero and first density 2/R. No double angular tail
can change that value.

For D_mu K^0, replace the triple-factorial shift (3.2) in (4.2) by
the A1 shift z^(2h)/[2^(2h)(n+3/2)_(2h)]. Cancellation removes at most
s<=h factors (the numerator starts at n+1/2; its initial factor may
instead be absorbed in the O(1/n) prefactor). Directly cancelling its
remaining s-1 factors leaves at least h+1 factors; after the prefactor
the total proper order is at least h+1 for h>=1. At h=0 (4.3) holds.
Here the double sum needs a little more detail because its denominator
count is smaller than in (4.2). For s>=1, the first numerator factor
n+1/2 cancels the 2n+1 part of the prefactor; the other s-1 factors
cancel in (n+3/2)_(2h). The remaining proper order is 2h-s+1.
For s=0 it is 2h+1, the same formula. Thus on a complex disk the
double sum is bounded, up to polynomial h factors, by

    sum_h K_L^h sum_(s=0)^h L^(2h-s)/(s!(2h-s)!)
         <=sum_h K_L^h (2L)^(2h)/(2h)!,

which converges. For the real-line tail estimate (2.2), the analogous
inner sum is bounded by (N-1)^(-2h-1)exp(N-1); choose N large and sum
the resulting geometric series in h. This proves the entire density
and the complete exp(-Ln) remainder for this double sum as well.
The result is
the ordinary standing symbol of atom zero and first density 2/R.
In particular

    D_mu K^0/K^0=O(1/t)                                 (4.4)

on its forward carrier sector. D_mu K^0 also has a finite polynomial-
carrier Mellin representation and an arbitrarily small-type remainder
as in Section 3. This last representation, not merely (4.4), controls
products with arbitrary E7 errors under output transfer.

## 5. The full Q term and the radiation part of the plane load

The exact real smoothing identity is

    Q_J P_l''=-2l(l-1)J_l P_l
                    +2 sum_(j<l, same parity)(2j+1)(J_j+J_l)P_j. (5.1)

Set zeta^3=zR^2, and put

    q_l^id=-2l(l-1)A zeta^(3l)/(D_(l-1)D_l^2),
    Z_l=U_l(R)^(-2),
    a_(l,r)=z^(2r)/[2^(2r)(l-1/2)_(2r)],
    b_(l,r)=R^(4r)/[2^(4r)(l+1/2)_(2r)^2].             (5.2)

The full P_l coefficient of Q_J(K^0)# is i^l q_l^id k_l, with exactly

    k_l=Z_l H_l -(2l+1)/(l(l-1)) sum_(r>=1)(-1)^r
           a_(l,r)[Z_l H_(l+2r)+b_(l,r)Z_(l+2r)H_(l+2r)]. (5.3)

The first tail in (5.3) has 2r denominator factors and an additional
proper factor O(1/l); the second has 6r factors and that same prefactor.
The convergence proof of Section 2 applies without dropping (-1)^r.
The first tail starts at proper order 3 and the second at order 7.
Therefore k is in S with atom 1 and first density equal to that of
Z H. These are full tails, including the J_l B(f) and B(Jf) pieces.

Convert this complete P_l series to ordinary Taylor coefficients.
The ideal q_(n+2r)^id/q_n^id contains the rational factor
(n+2r)(n+2r-1)/(n(n-1)) and 6r linear denominator factors. The
numerator (n+1/2)_r from (3.1) cancels r of them. Section 2 applies;
the lower-angular correction starts at order 5. Thus it does not
alter the first density of k either.

Write X=i zeta^3 t/4, D=X partial_X, and

    F(X)=sum_(n>=0) X^n/[n!(1/2)_n(3/2)_n].

The exact principal Taylor kernels of W# and Q_J(K^0)# are respectively

    -gamma A4(D)F,       A4(n)=2n^4-7n^2/2+3n/2,
    -2A B4(D)F,          B4(n)=4n^4-4n^3-n^2+n.            (5.4)

For W use X=i chi^3 t/4. These polynomials follow directly from the
finite double-factorial identities; no saddle substitution is used.
At the outer sphere zeta^3=chi_b^3=b^3, and both exact normalized
ordinary symbols have atom 1 and first density -3b^2/4. Angular
corrections in this section and Section 3 have first density zero.

The principal Taylor kernel for W_R^(p,0) is

    -(2D+1)F(iR^3t/4).                                  (5.5)

Its full ordinary Taylor normalization is in S with atom 1: before
angular conversion it is J_l(R)U_l(R)^(-2), and the conversion has the
same five-factor-per-step estimate. Thus at the outer scale it is
smaller than W_b# by O(w^-3) on a one-root sector. At the inner sphere
its cubic scale is only a^3.

## 6. Sector conclusions from the full ideal Watson theorem

This section uses the complete ideal-cubic proof as a dependency. Fix
0<theta_1<theta_2<pi/2, bounded away from both endpoints, and put
t=T exp(i(pi/2+theta)), theta in [theta_1,theta_2]. For each positive
chi set X=i chi^3 t/4 with arg X=-pi+theta and w=X^(1/3).
The ideal theorem gives, uniformly also on a slightly larger closed
sector and for any fixed Mellin scaling x in [delta,1],

    F(X)=(1/(4sqrt(3))) exp(3w)w^-1
                                  [1-5/(36w)+O(w^-2)],
    D^m F=w^m F[1+m(m-3)/(6w)+O(w^-2)]                  (6.1)

for each fixed m. Its proof includes the whole angular integral and
every differentiated error; the lower angular terms cannot be replaced
by a formal complex Poisson estimate.

Here is the local-symbol passage used with (6.1). If a normalized
ordinary Taylor symbol has atom c and density value d at x=1, its
application to any fixed polynomial in D times F has expansion

    c P(D)F+d P(D)F/w+O(P(D)F/w^2),                     (6.2)

provided its leading polynomial coefficient is nonzero. To prove this,
use its exact finite-interval Mellin representation. The endpoint
integral has exponent 3w(x^(1/3)-1), with derivative w at x=1;
Taylor-expand the analytic density and the uniformly controlled
prefactor there. Complex Laplace integration gives its first term
d/w with a uniform O(w^-2) error, since Re w>=c|w|. Support bounded
away from 1 is exponentially smaller. Choose delta sufficiently small
that the absolute full geometric remainder, bounded by an ideal
positive series at delta|X|, is exponentially smaller too. Such a
choice is legitimate because (6.1) is uniform on every fixed compact
scaling interval. This proves (6.2) with all coefficient errors present.
It also applies when c=0, d!=0, by using the lower bound for the
resulting d/w term. Holomorphic Cauchy estimates on the slightly larger
sector give the required logarithmic derivative O(|t|^-2/3).

Sections 3--5 now give, with full uniform errors,

    D_R^0(W_R^0)#/(W_R^0)#=2/(R w_R)+O(w_R^-2),        (6.3)
    Q_b^0(K_b^0)#/(W_b^0)#
           =(4A_b/gamma_b)[1-1/w_b+O(w_b^-2)],         (6.4)
    W_b^(p,0)/(W_b^0)#=O(w_b^-3).                     (6.5)

For (6.4), the matching first density in (5.4) cancels exactly.
The ratio B4(D)F/A4(D)F is 2[1-1/w+O(w^-2)] by (6.1).
This is the first noncancelling correction after the leading plane/Q
cancellation; it is not obtained by replacing an alternating coefficient
error with its size. The inner Q term has scale a b^2, strictly smaller
than chi_a^3=b^4/a. All three transformed cubic functions are entire
of order at most 1/3 and have the one-root sector estimates just used.

The separate completed-transfer proof is needed before (6.3)--(6.5)
can be inserted under V. It is not permissible to factor V on products.
That final assembly is recorded separately, with every dependency and
the retained standing-times-E7 errors explicit.

# New author clarification of two native proof steps

This is an additional author proof for the proposed complete M98 review.
The native blueprint is preserved unchanged. Neither an earlier verdict nor
an author-side cross-check is used as a premise. The numbered native lemmas
below refer to the complete accompanying complex_order blueprint.

## 1. The sign of high-degree spherical y on the whole radius interval

Let n>=128 be an integer and 0<r<=8. Write B_n=(2n-1)!!. Native (13) gives

    |j_n(r)|/|h_n(r)|
      <= r^(2n+1) exp(r^2/[2(2n+3)])/[B_n(2n+1)!!]
      <= (epsilon_n/2) exp(64/[2(2n+3)]) < epsilon_n < 1.

The strict exponential inequality follows since n>=128 and
64/[2(2n+3)]<=32/259<1/2, while exp(1/2)<2. The explicit epsilon
sequence decreases from epsilon_128<=2^(-512). All bounds are uniform in
0<r<=8. Since j_n,y_n are real there and h_n=j_n+i y_n, the inequality
implies y_n(r) is nonzero throughout this connected interval. It does not,
by itself, determine the sign. The finite spherical recurrence, starting
from y_0=-cos(r)/r and y_1=-cos(r)/r^2-sin(r)/r, gives

    y_n(r)=-B_n r^(-n-1)(1+O(r^2)) as r decreases to zero

for each fixed n. In particular its sign near zero is negative. Continuity
and absence of zeros on (0,8] now prove y_n(r)<0 on the entire interval.
This supplies the sign inference in native Lemma 4 without inferring a
sign from a modulus bound. It also justifies the positive real high-degree
ratio Q_n=y_n(b)/y_n(a) used there. No low-degree sign is imported by this
argument; the separate low inner-divisor proof remains supplied in full.

## 2. Radial logarithmic derivatives without differentiating a remainder

Use nu=z+1/2 and the exact normalized B^Y in native Lemma 1. On the cone
x=Re nu>=1024, |Im nu|<=2x, native Theorem 2 proves
15/16<|B^Y(nu,r)|<17/16 for every 0<r<=8. The exact differentiated
Bessel series and the Y connection identity give the spherical recurrence

    y_z'(r)=z y_z(r)/r-y_(z+1)(r).

It is an identity in complex degree, first away from integer cylindrical
orders and then by removability. The Gamma recurrence and the normalized
form give exactly

    y_(z+1)(r)/y_z(r)
       =(2nu/r) B^Y(nu+1,r)/B^Y(nu,r).

The shifted order nu+1 remains in the cone. Thus on every compact radius
interval 0<A<=r<=8,

    |y_z'/y_z| <= |z|/A+(34/(15A))|nu| <= C_A(1+|z|).

This linear bound already suffices for the normal convergence of the
comparison commutator in native (15): on a compact starting-degree set,
replacing z by z+2s gives a bound C(1+s), while the supplied Gamma-shift
bound on U^0(z+2s) decays on the (2s)! scale. The angular coefficient
series is handled by the same factorial majorant. No derivative of a
variable-cutoff expression is needed for that convergence argument.

The more precise estimate displayed in the native proof also follows
without differentiating a radial remainder. Keep N=128 fixed in Theorem 2.
For the terms of S_128 starting at k=2, each falling factor has modulus
at least x/2, so their sum is bounded by

    sum_(k>=2)(2u/x)^k/k! <= 2u^2 exp(2u/x)/x^2,
    u=r^2/4<=16.

The explicit remainder R_128(x) in native (3) satisfies
sup_(x>=1024) x^2 R_128(x)<infinity. This follows directly from its two
positive formulas: the first is O(x^(-128)), and the second is
exp(-2x log x+O(x)); both are continuous on the stated closed ray.
Therefore, uniformly in the cone and r in [A,8],

    B^Y(nu,r)=1+u/(nu-1)+O(x^(-2)).

Apply this formula separately at nu and nu+1. Their difference is
-u/[nu(nu-1)]+O(x^(-2)), hence O(x^(-2)). Dividing by B^Y(nu,r), whose
modulus is bounded below, gives

    B^Y(nu+1,r)/B^Y(nu,r)=1+O(x^(-2)).

Since |nu|<=sqrt(5)x, substitution in the exact derivative recurrence yields

    y_z'(r)/y_z(r)=-(z+1)/r+O(x^(-1)).

All constants are uniform on the same compact positive-radius interval.
For z+2s along any compact starting-degree set this is precisely the
O(1/s) remainder quoted in the native comparison interpolation argument.
The proof uses a fixed finite truncation and its explicit full remainder;
no holomorphy of a moving integer cutoff or unproved derivative remainder
estimate is being substituted.

These clarifications concern high radial factors and the comparison block.
They neither interpolate the actual radiation solution nor establish a
signed lower bound, QTAIL, QTAIL4, or an original obstacle alternative.

# Local Mellin kernels for normalized integer Bessel symbols

Status: AUTHOR_CANDIDATE, pending fresh verification. The Bessel application
uses the explicitly stated growing-truncation Theorem 2 of the frozen native
complex_order blueprint as an author-candidate dependency. The abstract
closure theorem is proved independently below. Neither a verifier verdict
nor the root's endpoint theorem is a premise. No full signed lower bound,
QTAIL/QTAIL4, or physical obstacle conclusion is asserted.

Put nu=n+1/2, u=r^2/4, with integer n tending to positive infinity and
0<r<=8. Let A(nu,r)=Gamma(nu)(r/2)^(-nu)/pi and define the COMPLETE functions

    B^Y_n(r)=-Y_nu(r)/A(nu,r),
    B^+_n(r)=H_nu^(1)(r)/(-i A(nu,r)),
    B^-_n(r)=H_nu^(2)(r)/( i A(nu,r)),
    P_n(r)=Gamma(nu+1)(r/2)^(-nu) J_nu(r).

The positive-argument powers use the real logarithm. Integer cylindrical-order
limits, when used in the dependency, retain the complete Y/H connection
terms. Here the sampled cylindrical orders are half-integers.

For every fixed 0<theta<1, uniformly for 0<r<=8 and for each bullet=Y,+,-,

    B^bullet_n(r)=1+integral_theta^1 t^n K^B_u(t)dt
                       +O_theta(theta^n/n),                    (1)
    P_n(r)=1+integral_theta^1 t^n K^J_u(t)dt
                       +O_theta(theta^n/n),                    (2)

where

    K^B_u(t)=t^(-1/2) sum_(k>=1)
                 u^k (1-t)^(k-1)t^(-k)/[k!(k-1)!],
    K^J_u(t)=t^( 1/2) sum_(k>=1)
                 (-u)^k (1-t)^(k-1)/[k!(k-1)!].

These kernels are holomorphic near every positive real t and at t=1.
Let Phi(z)=sum_(j>=0) z^j/[(j+1)!j!]. Under s=-log t, the corresponding
Laplace kernels are the ENTIRE functions

    k^B_u(s)=u exp(s/2) Phi(u(exp(s)-1)),
    k^J_u(s)=-u exp(-3s/2) Phi(-u(1-exp(-s))).           (3)

Thus (1)--(2) hold with 1+integral_0^T exp(-ns)k(s)ds and remainder
O_T(exp(-Tn)/n), for every fixed T>0. This does NOT assert that the
integral to infinity converges. For u>0, the positive-axis full Laplace
integral of k^B diverges for every fixed real n.

Define a local polynomial/Laplace symbol to be a sequence, considered modulo
arbitrary changes of finitely many entries, for which a polynomial p and a
holomorphic k on |s|<R satisfy, for EVERY fixed 0<T<R,

    a_n=p(n)+integral_0^T exp(-ns)k(s)ds+O_T(exp(-Tn)). (4)

An entire-kernel symbol has one entire k and (4) for every fixed T>0.
The bounded sub-class has constant p=c. The polynomial p and analytic germ
k are uniquely determined by the sequence; the exponentially flat remainder
is not. With the smaller common R when necessary, these classes are closed
under addition, multiplication, termwise complex conjugation, fixed integer shifts, multiplication and
division by a nonzero polynomial in n (in the expanded polynomial class),
and reciprocal of a bounded symbol whose limiting constant c is nonzero.
All finite compositions preserve entire kernels if the original kernels
are entire. Zeros or undefined values at finitely many n may be assigned
arbitrarily; every claim concerns sufficiently large n.

For bounded symbols (c,k),(d,h), multiplication has germ

    (cd, c h+d k+k*h),
    (k*h)(s)=integral_0^s k(v)h(s-v)dv.                (5)

The shift a_(n+j) has polynomial p(n+j) and kernel exp(-js)k(s).
For Q(n)=sum_(j=0)^d q_j n^j, multiplication of a bounded symbol has
polynomial part and kernel

    c Q(n)+sum_(j=1)^d q_j sum_(h=0)^(j-1)
                                     n^(j-1-h) k^(h)(0),
    sum_(j=0)^d q_j k^(j)(s).                         (6)

It stays in the bounded class exactly when the polynomial in (6) is
constant. In particular n*1=n is a counterexample to unqualified bounded
closure. Division by any nonzero polynomial is well defined eventually
and uses the entire inverse-polynomial kernel given by partial fractions.
If c!=0, the reciprocal kernel is the normally convergent resolvent

    h(s)=sum_(m>=1) (-1)^m c^(-m-1) k^{*m}(s),        (7)

with constant 1/c. A nonzero leading constant, or another separately
proved invertibility condition, cannot be dropped.

The class requires all sufficiently short cutoffs, not just one cutoff.
At a single endpoint T0 the multiplication error n exp(-T0 n) need not
be O(exp(-T0 n)); a smaller T, equivalently a larger theta, is needed.

Consequently normalized Bessel Y/H/J symbols and any finite rational,
shift and polynomial operation satisfying the stated eventual-denominator
conditions have these kernels. In particular, for fixed 0<a,b<=8,

    Q_n/(a/b)^(n+1)=B^Y_n(b)/B^Y_n(a),
    q_n^+/(a/b)^(n+1)=B^+_n(b)/B^+_n(a),
    q_n^-/(a/b)^(n+1)=B^-_n(b)/B^-_n(a)

have the same entire Mellin germ and limiting constant one, where
Q_n=y_n(b)/y_n(a), q_n^plus/minus=h_n^plus/minus(b)/h_n^plus/minus(a).
If a!=b and j is a fixed nonzero integer, each complete normalized shifted
difference (q_(n+j)^bullet-q_n^bullet)/(a/b)^(n+1), also for the real Y
quotient, has nonzero constant (a/b)^j-1 and therefore an eventual reciprocal
in the same entire-kernel class. This is a statement on large integer n;
it is not a new complex-order zero-free theorem.
The complete radiation remains in their flat differences. Already
B^+_n-B^-_n=2i E(nu,r) is nonzero for all sufficiently large n at each
fixed r>0, although its Mellin germ is zero. Germ equality is not equality
of actual symbols, and does not provide a signed lower bound.

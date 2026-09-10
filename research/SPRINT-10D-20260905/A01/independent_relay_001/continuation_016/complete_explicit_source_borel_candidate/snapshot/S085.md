# Complete angular-shift sum preserves the strong Mellin class

AUTHOR CANDIDATE. This is an abstract sequence theorem, not a fresh
verification or an actual-source signed lower.

Let c=(c_n)_(n>=1) be complex-valued. Suppose there are one polynomial P,
one entire function K, and, for every fixed T>0, constants C_T and N_T
such that for all integers n>=N_T,

  c_n=P(n)+integral_0^T exp(-nt)K(t)dt+epsilon_n(T),
  |epsilon_n(T)|<=C_T exp(-Tn).                         (S1)

The SAME P and K work for every fixed T. No global Laplace integrability
or growth bound for K on the positive half-axis is assumed. No uniformity
of C_T,N_T as T varies is asserted. Allowing a fixed common lower index
is a special case. Finite sequence changes do not affect the conclusion.

For any fixed tau in C define, for n>=1,

  A_tau[c]_n=sum_(s>=0) tau^(2s)/s! *
       (n+1/2)_s / ((n+1)_(2s))^3 * c_(n+2s).          (S2)

The rising factorial (x)_s is the product over j=0,...,s-1 of x+j,
with (x)_0=1. Then this complete series converges absolutely for each n,
and its output again satisfies (S1), with one polynomial Ptilde and
one entire kernel Ktilde for ALL fixed T>0.

Here is an explicit choice. Put E_j(t)=exp(-jt) and let convolution
of entire kernels mean
(f*g)(z)=z integral_0^1 f(uz)g((1-u)z)du.
On the nonnegative real axis this is ordinary Volterra convolution.
The symbol delta denotes its identity unit. For s>=1 set

  B_s = (convolution_(j=1..s) E_j*E_j)
          * (convolution_(j=s+1..2s) E_j*E_j*E_j),
  Gamma_s = convolution_(j=1..s) (delta - E_j/2),
  R_s = Gamma_s*B_s,        L_s = d/dt + 2s,
  H_s = P(L_s)R_s,          F_s = R_s*(exp(-2s t)K(t)).

Write P(x)=sum_(h=0..m) p_h x^h, taking m=0 if P=0, and define

  Q_s(n)=sum_(h=1..m) p_h sum_(k=0..h-1)
             (n+2s)^(h-1-k) (L_s^k R_s)(0).           (S3)

Then Q_s=0 when 5s>m, and degree Q_s<=m-5s otherwise. The required data are

  Ptilde(n)=P(n)+sum_(1<=s<=floor(m/5)) tau^(2s)Q_s(n)/s!,
  Ktilde(z)=K(z)+sum_(s>=1) tau^(2s)(H_s(z)+F_s(z))/s!. (S4)

The entire-kernel series converges uniformly and absolutely on every
complex compact set. The error representation is proved for each fixed
T by complete all-s summation, not by taking a finite-s limit without a
uniform estimate.

The theorem concerns exactly (S2). It does not establish that the actual
Bessel symbols satisfy the strong hypothesis, that other unlisted source
operators preserve it, that complete signed source germs are nonzero,
or that the original inverse-obstacle problem has been resolved.


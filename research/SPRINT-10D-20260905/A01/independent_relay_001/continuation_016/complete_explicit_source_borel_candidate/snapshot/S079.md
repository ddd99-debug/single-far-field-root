# Proof of strong Mellin closure for the complete angular-shift sum

This proof uses only finite elementary convolutions, power-series normal
convergence, integration by parts and explicitly absolutely convergent
integrals. No external theorem or prior verifier verdict is a premise.

## 1. The rational factor and its complete inverse kernel

Write

  r_s(n)=(n+1/2)_s/((n+1)_(2s))^3,       a_s=tau^(2s)/s!.

For s>=1 the exact algebraic factorization is

  r_s(n)= product_(j=1..s)(1-1/[2(n+j)])
            /[ product_(j=1..s)(n+j)^2
               product_(j=s+1..2s)(n+j)^3 ].          (1)

Indeed multiplying the first s numerator terms (n+j) into their
corresponding ratios leaves (n+1/2)_s, and the denominator before
cancellation has three copies of all 2s factors.

For positive integers j let E_j(t)=exp(-jt), t>=0. It has L1 norm 1/j
and Laplace transform 1/(n+j) for every real n>=0. Interpret
delta-E_j(t)dt/2 as a finite complex (in fact signed real) measure
on [0,infinity). Finite convolution of these measures has total
variation at most the product of their individual total variations.
Let B_s,Gamma_s,R_s be exactly as in (S4)'s preceding definitions.
There are 5s exponential factors in B_s. It is a nonnegative L1
function; Gamma_s*B_s is an L1 density, denoted R_s.

All the finite Laplace integrals are absolutely convergent. Fubini
therefore proves, with NO infinite angular sum yet,

  integral_0^infinity exp(-nt)R_s(t)dt=r_s(n),
       n>=0.                                        (2)

The total variation and L1 bounds are

  ||Gamma_s||_TV
    <=product_(j=1..s)(1+1/(2j))
    <=exp((1/2)sum_(j=1..s)1/j)
    <=exp(1/2)(s+1)^(1/2),

  ||B_s||_1
    =1/(s!)^2 * (s!/(2s)!)^3 = s!/((2s)!)^3.

Consequently, with C0=exp(1/2),

  ||R_s||_1 <= C0 (s+1)^(1/2) s!/((2s)!)^3.           (3)

This norm concerns R_s alone; it makes no claim about global
integrability of K or R_s*K.

Expanding Gamma_s into its 2^s subsets gives a finite linear combination
of convolutions of exponentials. Each is an exponential polynomial
whose rates belong to {1,...,2s}: the convolution of t^a exp(-jt)
and t^b exp(-kt) has this same form, by integrating a polynomial
times exp(-(j-k)t), treating j=k separately. Thus R_s is smooth,
entire, and every derivative decays exponentially times a polynomial
on the positive real axis. In particular every fixed derivative is L1.

## 2. Complex compact estimates and initial jets

For d exponential factors with rates in [1,2s], their convolution
has the simplex representation

  z^(d-1) integral_{v_i>=0,sum v_i=1}
           exp(-z sum_i j_i v_i) dv_1...dv_(d-1).

The simplex has volume 1/(d-1)!. This follows inductively from the
Volterra definition, and proves entire analyticity. For |z|<=S the
absolute value is at most

  exp(2s S) S^(d-1)/(d-1)!.

A subset of k factors from Gamma_s adds k exponential factors to the
5s in B_s and coefficient magnitude 2^-k. For S>=1 it follows that

  sup_(|z|<=S)|R_s(z)|
    <=exp(2s S) sum_(k=0..s) binom(s,k)2^-k
                       S^(5s+k-1)/(5s+k-1)!
    <=exp(2s S) (1+S/2)^s S^(5s-1)/(5s-1)!.
                                                          (4)

The leading Taylor term of B_s is z^(5s-1)/(5s-1)!.
Every nonempty subset from Gamma_s has strictly greater vanishing
order, so

  R_s^(j)(0)=0 for 0<=j<5s-1,
  R_s^(5s-1)(0)=1.                                   (5)

There is no estimate based on a fixed number of angular modes in
(3)--(5); they hold for every integer s>=1.

## 3. Uniform derivative L1 bound

For 0<=k<=5s-1, differentiating the 5s-fold exponential convolution
k times may be done on k different factors. Each differentiated
factor, as a measure on [0,infinity), is delta-jE_j(t)dt, with
total variation at most 2. At least one undifferentiated exponential
factor remains, so the resulting measure is still an L1 density.

For completeness this statement requires no distributional hypothesis:
the elementary identity

  d/dt(E_j*f)(t)=f(t)-j(E_j*f)(t)

holds for continuous f by differentiation under a finite integral.
Apply it inductively to the convolution of 5s factors, commuting
the factors before each differentiation. The vanishing initial jets
of the remaining convolutions ensure there are no additional
boundary terms. Convolution with Gamma_s commutes with these first
k derivatives because the original B_s has all jets below k equal
to zero. This also proves that the density just described is the
classical derivative R_s^(k).

Replacing one E_j changes the product norm estimate by at most 2j,
which is <=4s. Thus (3) strengthens to

  ||R_s^(k)||_1
    <=C0 (s+1)^(1/2) s!/((2s)!)^3 * (4s)^k,
          0<=k<=5s-1.                              (6)

Fix the degree m of P. For all s with m<=5s-1, expand
P(d/dt+2s) and use the binomial theorem in (6). Each degree h term
is bounded by its coefficient times (6s)^h. Hence, with a constant
C_P independent of s,

  ||H_s||_1
    <= C_P (1+s)^(m+1/2) s!/((2s)!)^3.              (7)

For the finitely many remaining s, ||H_s||_1 is finite by the
exponential-polynomial fact in Section 1. Therefore both sums

  U=sum_(s>=1)|a_s| ||R_s||_1,
  V=sum_(s>=1)|a_s| ||H_s||_1                       (8)

are finite for every fixed complex tau. For the infinite tail,
the summands are bounded by a fixed polynomial in s times
|tau|^(2s)/((2s)!)^3. Their consecutive ratios tend to zero.
This gives the needed uniform all-s estimate for the real-axis
tails of the polynomial part.

## 4. True polynomial boundary terms

Integration by parts in (2), using exponential-polynomial decay,
gives for every such kernel f

  (n+2s) integral_0^infinity exp(-nt)f(t)dt
    = integral_0^infinity exp(-nt)(d/dt+2s)f(t)dt
      +f(0).

Iteration for each monomial of P proves the exact identity

  P(n+2s)r_s(n)
    =Q_s(n)+integral_0^infinity exp(-nt)H_s(t)dt,     (9)

where Q_s is (S3). By (5), (L_s^kR_s)(0)=0 whenever
k<5s-1. Thus Q_s vanishes for m<5s, and its degree is at most
m-5s otherwise. All boundary polynomial terms therefore form the
FINITE sum in Ptilde. In particular the polynomial part need not
remain P: discarding these low-s boundary terms would be wrong.

## 5. Normal convergence of the single entire output kernel

For fixed R>=0 set S=R+1. Cauchy's formula on radius-one circles,
combined with (4), gives

  sup_(|z|<=R)|R_s^(k)(z)| <= k! M_s(S),

where M_s(S) is the right side of (4). Therefore

  sup_(|z|<=R)|H_s(z)| <= C_P,m (1+s)^m M_s(S).       (10)

Let K_R=sup_(|z|<=R)|K(z)|, which is finite by entire analyticity.
The entire function G_s(z)=exp(-2sz)K(z) satisfies
|G_s(z)|<=exp(2sR)K_R on this disk. The straight-segment convolution
then gives

  sup_(|z|<=R)|F_s(z)|
       <= R exp(2sR) K_R M_s(S).                   (11)

After multiplication by |a_s|, the bounds (10)--(11) are at most
a fixed polynomial in s times A_R^s/[s!(5s-1)!], for some finite
A_R depending on R,P,K,tau. These series converge. Thus the
complete sum defining Ktilde converges absolutely and uniformly
on every compact set, and is ENTIRE. There is one Ktilde defined
this way, independent of any cutoff T. Termwise integration over
each compact interval [0,T] is legitimate by the same bounds.

This argument does not integrate K over [0,infinity).

## 6. Absolute convergence of the original shifted series

Use (S1) at T=1. Its finite integral is O(1) for positive n, and
its error is bounded. Thus |c_n|<=C(1+n)^m for all sufficiently
large n, enlarging constants over any finite set as needed.

For fixed n>=1, c_(n+2s) is bounded by a constant depending on n
times (1+s)^m. Equation (2) bounds |r_s(n)| by ||R_s||_1.
Combining this with (3) proves absolute convergence of (S2).
This establishes that the output being represented is the
actual complete shifted series, not a formally defined substitute.

## 7. Every fixed cutoff and the complete all-s error

Fix an arbitrary T>0. Choose n sufficiently large that (S1) at
this same T applies simultaneously to every n+2s; n>=N_T suffices.
Put K_s(v)=exp(-2sv)K(v). Then

  c_(n+2s)=P(n+2s)
      +integral_0^T exp(-nv)K_s(v)dv
      +epsilon_(n+2s)(T).                           (12)

The polynomial term is handled exactly by (9). Cutting its H_s
integral at T contributes an error with absolute value at most

  exp(-nT) ||H_s||_1.                               (13)

For the kernel term, multiply the finite integral in (12) by (2).
Both integrals are absolutely convergent: R_s is L1 and K_s is
bounded on [0,T]. The part with u+v<=T is exactly

  integral_0^T exp(-nt)F_s(t)dt.

The complementary part is

  integral_(0<=v<=T, u>=0, u+v>T)
       exp(-n(u+v)) R_s(u)K_s(v) du dv.

Since |exp(-2sv)|<=1 on this positive interval, its modulus is at
most

  exp(-nT) T sup_(0<=v<=T)|K(v)| ||R_s||_1.          (14)

The shifted input error obeys

  |r_s(n)epsilon_(n+2s)(T)|
    <= C_T exp(-nT) exp(-2sT)||R_s||_1.              (15)

All bounds (13)--(15) sum absolutely after multiplication by
|a_s|, by (8). This also justifies every infinite-s interchange
used in passing from (12) to the proposed kernel and polynomial.
The s=0 term is simply (S1). Consequently

  A_tau[c]_n=Ptilde(n)
       +integral_0^T exp(-nt)Ktilde(t)dt
       +epsilontilde_n(T),

and, for example,

  |epsilontilde_n(T)|
    <= exp(-nT) { C_T[1+sum_(s>=1)|a_s|exp(-2sT)||R_s||_1]
                  + V + T sup_[0,T]|K| U }.         (16)

The braces are finite for EACH fixed T>0. They may depend on T;
no uniform large-T assertion is made. The same Ptilde and entire
Ktilde work for every T because their definitions in (S4) do not
use T. There is no hidden polynomial factor in n multiplying the
input epsilon: P(n+2s) was separated exactly before integration
by parts. Thus no stronger T'>T input estimate is needed here.

This proves the strong closure theorem for the complete sum.


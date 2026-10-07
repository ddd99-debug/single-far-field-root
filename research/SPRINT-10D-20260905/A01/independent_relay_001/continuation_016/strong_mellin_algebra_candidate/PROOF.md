# Complete proof of finite strong Mellin algebra

This proof is elementary and self-contained. The preceding angular
closure result and all prior verification verdicts are not premises.

## 1. Entire convolution and finite-cutoff multiplication

For entire F,G, the straight-segment definition
  (F*G)(z)=z integral_0^1 F(uz)G((1-u)z)du
is entire: expand on any larger disk into uniformly convergent Taylor
series and integrate term by term. On positive real z it is the usual
Volterra integral integral_0^z F(u)G(z-u)du. Finite Fubini on compact
simplices proves commutativity and associativity there; the resulting
entire identities hold everywhere, since their Taylor series coincide
(or by the elementary identity theorem).

For a fixed T>0 put M_F(T)=max_(0<=t<=T)|F(t)|. Finite Fubini gives exactly
  L_T[F] L_T[G] = L_T[F*G] + E_T(F,G;n),
where
  E_T = integral_(0<=u,v<=T, u+v>T)
                  exp(-n(u+v)) F(u)G(v)du dv.
Thus for positive integers n,
  |E_T| <= T^2 M_F(T)M_G(T) exp(-Tn).                 (1)
The integral defining E_T is only over a compact square. This argument
does not integrate either kernel to infinity and imposes no exponential
growth hypothesis on either kernel.

Suppose u and v have zero polynomial parts and kernels F and G. At a
fixed T write u_n=L_T[F]+epsilon and v_n=L_T[G]+eta. The quantities
L_T[F],L_T[G] are uniformly bounded for n>=1 by T M_F and T M_G.
The three terms epsilon L_T[G], eta L_T[F], epsilon eta are all
O_T(exp(-Tn)); the last uses exp(-2Tn)<=exp(-Tn).
Together with (1), this proves
  u_n v_n = L_T[F*G](n)+O_T(exp(-Tn)).                (2)
The kernel F*G is one entire function independent of T.

## 2. Multiplication by a fixed polynomial: exact endpoint terms

Fix A(x)=sum_(m=0..d) A_m x^m. Repeated integration by parts on a
finite interval [0,U] gives
  n^m L_U[K]
    = sum_(j=0..m-1) n^(m-1-j) K^(j)(0)
      + L_U[K^(m)]
      - exp(-nU) sum_(j=0..m-1) n^(m-1-j) K^(j)(U).
This is proved from the m=1 identity
  n L_U[K]=K(0)+L_U[K']-exp(-nU)K(U)
by induction. At m=0 both boundary sums are empty. Summing the
monomials gives
  A(n)L_U[K]=B_A[K](n)+L_U[A(D)K](n)
                         -exp(-nU) B_(A,U)[K](n),    (3)
where B_(A,U) is defined as B_A with each jet at 0 replaced by the
jet at U. It is a fixed polynomial in n of degree at most d-1.

To establish the strong estimate at ANY prescribed T>0, use the
input representation at U=T+1. Then
  A(n)a_n=A(n)P(n)+B_A[K](n)+L_U[A(D)K](n)
          -exp(-nU)B_(A,U)[K](n)+A(n)epsilon_n(U).
Both of the last two terms are O_T(exp(-Tn)), since a fixed
polynomial in n times exp(-n) is bounded for n>=1. This elementary
bound follows, for example, by maximizing x^k exp(-x) for x>=0,
for each of its finitely many monomials.

Finally
  |L_U[A(D)K]-L_T[A(D)K]|
    <= (U-T) max_[T,U]|A(D)K| exp(-Tn).              (4)
Consequently the pair is (AP+B_A[K], A(D)K), for all fixed T.
Crucially, this pair does not depend on U or T. The cutoff U was
used only to prove the error bound. All needed derivatives exist
and are bounded on these finite intervals because K is entire.

It would be invalid to multiply only an O(exp(-Tn)) error estimate
at the SAME cutoff by an arbitrary power of n without this repair.
This proof explicitly provides that repair, not a change of the
output class to a weaker exponent.

## 3. Addition and the full product formula

Addition and scalar multiplication follow at any fixed T by adding
the estimates and taking the maximum of the finitely many input
thresholds. Their new polynomial and kernel are the corresponding
linear combinations.

Write a_n=P(n)+u_n and b_n=Q(n)+v_n. Then u,v have zero polynomial
parts, with kernels K,H. The identity
  a_n b_n=P(n)Q(n)+P(n)v_n+Q(n)u_n+u_n v_n
holds for the actual sequences. Section 2 applied to each polynomial
multiple and Section 1 applied to u_n v_n prove the pair
  (PQ+B_P[H]+B_Q[K], P(D)H+Q(D)K+K*H).              (5)
The proof uses only a finite collection of estimates; choose n
above their finitely many thresholds for each fixed T. The output
kernels are entire under finite derivatives, sums and convolution.
Induction proves every finite product and fixed nonnegative
integer power. No infinite product limit is used or asserted.

## 4. Fixed integer shifts

Let j be any fixed integer. For a given T, apply the input formula
with the integer index n+j, choosing n large enough that n+j is in
the input domain and n+j>=N_T. Then exactly
  a_(n+j)=P(n+j)
          +integral_0^T exp(-nt)exp(-jt)K(t)dt
          +epsilon_(n+j)(T).
The error is bounded by
  C_T exp(-Tj) exp(-Tn).
This is a finite constant for every fixed j and T, including negative
j. The kernel exp(-jz)K(z) is entire and independent of T.
Finite changes to the original sequence affect no sufficiently
large shifted index.

## 5. Fixed inverse powers of n

For m>=1 define J_m(t)=t^(m-1)/(m-1)!. Repeated integration by parts
(or induction starting from integral_0^infinity exp(-nt)dt=1/n)
gives, for n>0, its absolutely convergent polynomial-kernel integral
  integral_0^infinity exp(-nt)J_m(t)dt=n^(-m).
For this explicit polynomial kernel ONLY, the upper-tail formula is
  n^(-m)-L_T[J_m](n)
    =exp(-nT) sum_(j=0..m-1) T^j/[j! n^(m-j)].       (6)
It follows by integration by parts on [T,infinity); the exponential
times each fixed polynomial tends to zero at infinity. For n>=1
the right side has modulus at most
  exp(-nT) sum_(j=0..m-1) T^j/j!.
Thus n^(-m) has the strong pair (0,J_m).

Apply the full product formula (5) to a_n and n^(-m). The polynomial
part is B_P[J_m]; the kernel is P(D)J_m+K*J_m.
The only nonzero initial derivative of J_m is J_m^(m-1)(0)=1.
Also D^k J_m=J_(m-k) for 0<=k<m and is zero for k>=m.
It follows term by term that
  B_P[J_m](x)=sum_(k>=m) p_k x^(k-m),
  P(D)J_m=sum_(k<m) p_k J_(m-k).
This proves exactly (C), with its whole fixed-T error already
justified by Section 3. No global integral of K or J_m*K was used.

## 6. An entire Volterra resolvent

Fix a nonzero constant c and an entire K. Put K^{*1}=K and define
successive convolutions using Section 1. For |z|<=R with R>0, let
M_R=max_(|z|<=R)|K(z)|. Repeated convolution has the simplex formula
  K^{*j}(z)
    =z^(j-1) integral_(v_i>=0, sum_(i=1..j)v_i=1)
                     product_(i=1..j) K(z v_i) dv_1...dv_(j-1),
where the j=1 simplex is a point. The (j-1)-simplex has volume
1/(j-1)!, by elementary iterated integration. Therefore
  |K^{*j}(z)|<=M_R^j R^(j-1)/(j-1)!.                (7)
Every K^{*j} is entire. The series
  L(z)=sum_(j>=1) (-1)^j c^(-j-1)K^{*j}(z)          (8)
converges absolutely and uniformly on this disk, since its absolute
sum is bounded by
  (M_R/|c|^2) exp(M_R R/|c|).                       (9)
This holds for EVERY R>0, proving that (8) defines one entire
function, without a small-radius restriction or any hypothesis
about K at infinity.

Uniform convergence on compact segments permits convolution with K
term by term. The first term of cL cancels K/c; each remaining
term of cL cancels the preceding convolution term from K*L.
Thus the exact entire identity is
  cL+K/c+K*L=0.                                    (10)

For completeness this entire resolvent is unique. If an entire V
satisfies cV+K*V=0 and is not identically zero, let h be the first
index with V^(h)(0)!=0. The convolution K*V vanishes to order at
least h+1, whereas cV has nonzero order-h coefficient. This
contradicts the identity. If all derivatives of V vanish, the
Taylor expansion of the entire function gives V=0 already.

## 7. The ACTUAL reciprocal, with every fixed-T error

Now suppose the actual sequence a_n has constant polynomial part
c!=0 and kernel K. At T=1 its integral has modulus at most
M_K(1)/n, and its error tends to zero. Hence a_n tends to c and,
for all sufficiently large n, |a_n|>=|c|/2.

Take ANY fixed T>0 and define
  u_n=L_T[K](n), v_n=L_T[L](n),
  b_n(T)=1/c+v_n.
The input says a_n=c+u_n+epsilon_n(T). Direct multiplication gives
  a_n b_n(T)
    =1+L_T[cL+K/c+K*L](n)
       +E_T(K,L;n)+epsilon_n(T)b_n(T).
By (10) the entire integral is exactly zero. By (1) the first
remaining term is O_T(exp(-Tn)). Moreover
  |b_n(T)|<=1/|c|+T M_L(T)  (n>=1).
So, explicitly, after the input threshold,
  |a_n b_n(T)-1|
    <={T^2 M_K(T)M_L(T)
        +C_T[1/|c|+T M_L(T)]} exp(-Tn).             (11)
Dividing by a_n, which is bounded away from zero independently
of T for all sufficiently large n, proves
  1/a_n=1/c+L_T[L](n)+O_T(exp(-Tn)).                 (12)
The kernel is the SAME entire L in (8) for all T. We did not
construct a hypothetical sequence from a formal symbol: (11)--(12)
apply directly to the given sequence's actual reciprocal.
There is also no assumed globally convergent Laplace transform of L.

All fixed positive integer powers of this reciprocal are strong
by the finite product theorem. They need no separate infinite
series argument.

## 8. Uniqueness, leading jets, and fixed Laurent normalization

First, any strong sequence has polynomial growth: at T=1, its
kernel integral is O(1/n) and its error is exponentially small.
It equals P(n)+O(1/n) for large n. If two pairs represent the same
sequence, their polynomial difference is O(1/n), and therefore is
the zero polynomial.

Here is a precise finite-order expansion for its remaining kernel.
For fixed M>=0 write on [0,1]
  K(t)=sum_(j=0..M) K^(j)(0)t^j/j! + t^(M+1)g_M(t),
with bounded continuous g_M, by its convergent Taylor series.
The integral of the last term is O(n^(-M-2)), using the explicit
polynomial-kernel integral from Section 5. The difference between
each displayed monomial's integral on [0,1] and on [0,infinity)
is O(exp(-n)) by (6). Including the strong input error gives
  a_n=P(n)+sum_(j=0..M) K^(j)(0)n^(-j-1)
                 +O(n^(-M-2))+O(exp(-n)).          (13)
This is a fixed-order statement, not convergence of an infinite
Laurent series.

If a difference of two kernels had first nonzero jet h, (13) with
M=h would give a nonzero leading term n^(-h-1), contradicting a
zero sequence. Thus all difference jets vanish and entire
analyticity makes the kernels identical. This proves uniqueness.

If P!=0 has fixed degree d and leading coefficient a!=0, Sections
3 and 5 show that b_n=n^(-d)a_n has polynomial part exactly a.
For d=0 no division is needed. For d>=1 formula (C) gives this
claim directly. Apply Section 7 to b_n and multiply by n^(-d):
  1/a_n=n^(-d)/b_n.
Both factors are strong, so the reciprocal is strong.

If P=0 and the first nonzero jet is K^(h)(0)=a, with finite h,
formula (B) for n^(h+1)a_n gives polynomial part
  sum_(j=0..h) n^(h-j)K^(j)(0)=a
and entire kernel K^(h+1). Apply Section 7, then multiply by the
fixed polynomial n^(h+1):
  1/a_n=n^(h+1)/[n^(h+1)a_n].
This proves the stated finite Laurent normalization. These
normalized sequences tend to a, and so the original sequences
are eventually nonzero. Every degree and jet order is fixed;
no estimate uniform over their unbounded growth is claimed.

## 9. The precise zero-germ obstruction

A strong sequence with P=0,K=0 satisfies
  |a_n|<=C_T exp(-Tn)
for every fixed T>0. Conversely any such sequence has zero pair.
For example exp(-n^2) obeys this because
  -n^2+Tn <= T^2/4
for all real n.

If a zero-pair sequence is eventually nonzero, choose T=1. Its
reciprocal has modulus at least C_1^(-1)exp(n) for sufficiently
large n (enlarge C_1 to be positive if necessary). This contradicts
the polynomial growth required of any strong sequence. Hence its
reciprocal is not strong.

By entire analyticity, every nonzero K has a first nonzero finite
jet at zero. Thus either Section 8 applies or the pair is zero.
This establishes the exact boundary for eventual reciprocals,
without adding any physical or operator assumptions.

The zero-pair sequences also form an ideal in this finite algebra:
if f is zero-pair and a is strong, then |a_n| is polynomially
bounded. Use f's estimate at T+1 and the polynomial-times-exp(-n)
bound of Section 2 to obtain a_n f_n=O_T(exp(-Tn)) for every T.
Finite changes of any sequence affect none of these conclusions.


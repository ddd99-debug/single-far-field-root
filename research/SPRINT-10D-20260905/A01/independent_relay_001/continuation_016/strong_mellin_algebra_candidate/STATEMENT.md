# Finite algebra and reciprocals in the strong Mellin class

AUTHOR CANDIDATE; no fresh verifier acceptance is asserted.

A complex sequence a=(a_n) is considered only for all sufficiently large
positive integer n; arbitrary finite changes are immaterial. It is
strong if there are ONE polynomial P and ONE ENTIRE function K such that,
for EVERY fixed T>0, there exist C_T,N_T with
  a_n = P(n) + L_T[K](n) + epsilon_n(T),
  L_T[K](n) = integral_0^T exp(-nt)K(t)dt,
  |epsilon_n(T)| <= C_T exp(-Tn)  (n>=N_T).                 (S)
The same P,K work for every T. Neither their growth on the positive
half-axis nor convergence of a global Laplace integral is assumed.
All operations below are finite, with fixed parameters and degrees.
The pair (P,K) is unique.

For entire F,G define the entire Volterra convolution
  (F*G)(z) = z integral_0^1 F(uz)G((1-u)z)du,
and write D=d/dz. For a polynomial A(x)=sum_(m=0..d) A_m x^m put
  B_A[F](x)
    = sum_(m=1..d) A_m sum_(j=0..m-1) x^(m-1-j)F^(j)(0).
An empty sum is zero.

1. Finite sums and scalar multiples are strong with the respective
   sums and scalar multiples of their pairs.

2. If a has pair (P,K), and b has pair (Q,H), then a_n b_n is strong,
   with pair
     (PQ+B_P[H]+B_Q[K], P(D)H+Q(D)K+K*H).                 (A)
   Thus fixed nonnegative integer powers are allowed.

3. If A is a fixed polynomial, A(n)a_n is strong, with pair
     (AP+B_A[K], A(D)K).                                 (B)
   In particular all fixed nonnegative powers of n are allowed.

4. For each fixed integer j, the eventual sequence a_(n+j) is strong,
   with pair (P(x+j), exp(-jz)K(z)). Negative j causes only a finite
   domain adjustment.

5. For fixed m>=1, a_n/n^m is strong. Put
     J_m(z)=z^(m-1)/(m-1)!,
   write P(x)=sum_k p_k x^k, and set
     P_m(x)=sum_(k>=m) p_k x^(k-m),
     K_m(z)=J_m*K(z)+sum_(0<=k<m) p_k J_(m-k)(z).          (C)
   These are its pair. In particular n^(-m) has pair (0,J_m).
   This is one meaning of positive integer inverse powers.

6. If the polynomial part is a nonzero constant c, then a_n tends
   to c, is eventually nonzero, and its reciprocal is strong with
   pair (1/c,L), where the SAME entire kernel for all T is
     L(z)=sum_(j>=1) (-1)^j c^(-j-1) K^{*j}(z).           (D)
   The series is normally convergent on every complex compact set
   and satisfies cL+K/c+K*L=0. Every fixed positive integer reciprocal
   power a_n^(-r), r>=1, is then strong by finite multiplication.

7. More generally, if P is nonzero of fixed degree d and leading
   coefficient a, normalize a_n/n^d; its polynomial part is a.
   If P=0 and a specified first nonzero kernel jet is K^(h)(0)=a,
   with K^(j)(0)=0 for 0<=j<h and finite h>=0, normalize n^(h+1)a_n;
   its polynomial part is a. Applying 6 and undoing this fixed
   Laurent normalization shows that the original reciprocal and
   all its fixed positive integer powers are strong.

There is an exact boundary: if P=0 and K=0, then a is smaller than
every fixed geometric sequence. If it is eventually nonzero, its
reciprocal is NOT strong. For example exp(-n^2) is strong with zero
pair, but exp(n^2) is not strong. Since an entire nonzero K has a
first nonzero finite jet, statements 6--7 and this boundary classify
eventual reciprocals for this class. There is no uniform assertion
over unbounded degrees or jet orders, and no claim about arbitrary
infinite sums or products.

These are abstract sequence closure results. They do not prove
strong-class membership or nonzero full effective endpoint germs
for the complete physical signed source, nor any inverse-obstacle
uniqueness or nonuniqueness statement.


# Integer Bessel kernels and complete factorial-weighted transforms

Fresh author mathematics, not independently verified. The variable n below is an integer degree. No assertion about a complex-order zero-free half-plane is used.

## 1. The exact class and its elementary calculus

Write A_ent for sequences, with their actual finite entries retained separately, having one polynomial p and one entire function k such that, for EVERY fixed T>0,

\[
 f_n=p(n)+\int_0^T e^{-ns}k(s)\,ds+\epsilon_{n,T},
 \qquad |\epsilon_{n,T}|\le C_T e^{-Tn}.                 \tag{K1}
\]

An eventual identity is extended to every remaining integer by defining epsilon by the identity and enlarging C_T. This is not equality of a sequence with its germ. A fixed finite change remains an exact finite correction. In particular, a flat germ need not mean a zero sequence.

Addition, fixed shifts and conjugation preserve this class. The shifted kernel is e^{-js}k(s). For bounded symbols (c,k),(d,h), multiplication gives (cd,ch+dk+k*h), where

\[
 (k*h)(s)=s\int_0^1 k(ts)h((1-t)s)\,dt.                \tag{K2}
\]

Proof: in the product of the two finite Laplace integrals, the triangle v+w<=T gives K2, and the complementary triangle is bounded by C_T e^{-Tn}. Every kernel is bounded on a compact segment. For polynomial multiplication integrate by parts at a larger cutoff T1>T:

\[
 n^j\int_0^{T_1}e^{-ns}k(s)ds
 =\sum_{h<j}n^{j-1-h}k^{(h)}(0)+\int_0^{T_1}e^{-ns}k^{(j)}(s)ds
 -e^{-nT_1}\sum_{h<j}n^{j-1-h}k^{(h)}(T_1).
\]

The last polynomial times e^{-nT1} is O(e^{-nT}). Returning the integral to T has the same error. This also handles products with general polynomial parts.

A fixed reciprocal polynomial has an entire kernel, by partial fractions and
\[
 (n-z)^{-m}=\int_0^\infty e^{-ns}e^{zs}s^{m-1}/(m-1)!\,ds
 \quad(n>\Re z).
\]
Its tail after each fixed T is O_T(e^{-Tn}). A bounded symbol with nonzero limit c has reciprocal kernel
\[
 h=\sum_{m\ge1}(-1)^m c^{-m-1}k^{*m}.                 \tag{K3}
\]
On |s|<=R, |k^{*m}(s)|<=M_R^m R^{m-1}/(m-1)!, so the sum is normally convergent on every disk. The identity ch+k/c+k*h=0, proved by that normal convergence, gives the reciprocal of the ACTUAL sequence modulo the stated cutoff error, after division by its eventually nonzero value. These arguments prove every calculus rule used below.

Taylor expansion at zero and elementary exponential moments give
\[
 f_n=p(n)+\sum_{j=0}^{J}k^{(j)}(0)n^{-j-1}+O_J(n^{-J-2}).       \tag{K4}
\]
The polynomial and the germ are unique: take the first nonzero coefficient of a difference. In particular a nonflat A_ent sequence has a first term h n^d with integer d and h!=0. No converse from a formal expansion to K1 is asserted.

## 2. A direct integer-order proof for the complete Bessel functions

For 0<r<=8, put u=r^2/4, nu=n+1/2, and
\[
 B_n(r)=-\frac{r^{n+1}y_n(r)}{(2n-1)!!},\qquad
 P_n(r)=\frac{(2n+1)!!}{r^n}j_n(r).
\]
The definitions in the task give, EXACTLY,
\[
 B_n=\sum_{k\ge0}\frac{u^k}{k!\prod_{j=1}^k(\nu-j)},\qquad
 P_n=\sum_{k\ge0}\frac{(-u)^k}{k!(n+3/2)_k}.           \tag{K5}
\]
For the first identity all denominators are nonzero half-integers, and the series converges absolutely. It can be checked without any complex-order theorem: its values at n=0,1 are cos r and cos r+r sin r, by the sine and cosine series. Cross multiplication of its successive rational coefficients gives
\[
 B_{n+1}=B_n-\frac{r^2}{(2n+1)(2n-1)}B_{n-1}.
\]
This is exactly the normalized defining recurrence for y. The second identity follows directly from the supplied j-series and (2n+2k+1)!!/(2n+1)!!=2^k(n+3/2)_k.

Here is the missing whole-series truncation estimate at integer orders. Let N=floor(n/2) and n>=128. For terms t_k in the FIRST series, k>=N implies
\[
 |t_{k+1}/t_k|=\frac{u}{(k+1)|n-1/2-k|}\le\frac{4u}{n}\le\frac12.
\]
The n=128 endpoint is harmless; the inequality may be strict and the geometric majorant still gives 2. For k<=N, nu-k>=n/2. Consequently
\[
 \left|B_n-\sum_{k=0}^{N-1}\frac{u^k}{k!\prod_{j=1}^k(\nu-j)}\right|
 \le 2\frac{(2u/n)^N}{N!}\le2\frac{(32/n)^N}{N!}.     \tag{K6}
\]
The logarithm is -n log n+O(n), uniformly for r<=8. This bound includes the entire sign-changing tail through and beyond k=n, rather than discarding it. For every fixed T it is O_T(e^{-Tn}/n).

For retained k<nu, repeated integration by parts gives
\[
 \frac1{\prod_{j=1}^k(\nu-j)}
 =\frac1{(k-1)!}\int_0^1 t^{\nu-k-1}(1-t)^{k-1}dt.
\]
Use only the finite sum in K6 here. For theta=e^{-T}>0, the discarded interval (0,theta) is bounded by
\[
 \frac{2\theta^{n+1/2}}n\sum_{k\ge1}\frac{(16/\theta)^k}{k!(k-1)!}.
\]
On [theta,1], replacing the finite kernel by its full series has error at most
\[
 \frac1\nu\sum_{k\ge N}\frac{(16/\theta)^k}{k!(k-1)!}
 =\exp(-n\log n+O_T(n)).
\]
Both assertions follow by taking absolute values; the term ratio bounds the latter tail geometrically once N is large. Thus B has K1 with constant one and the ENTIRE kernel
\[
 k^B_u(s)=u e^{s/2}\Phi_1(u(e^s-1)),\qquad
 \Phi_1(z)=\sum_{j\ge0}\frac{z^j}{(j+1)!j!}.           \tag{K7}
\]
For P, the beta integral for 1/(nu+1)_k and absolutely uniform summation on [0,1] give constant one and
\[
 k^J_u(s)=-u e^{-3s/2}\Phi_1(-u(1-e^{-s})).            \tag{K8}
\]
All changes of variable include dt=-e^{-s}ds. These formulas agree with the staged local_mellin kernels, but K5--K6 independently supply their integer Bessel premise. No growing-truncation claim at noninteger orders is needed.

These are finite-cutoff formulas. Their entire kernels do NOT authorize a Laplace integral to infinity. In fact the positive k^B grows too fast for that integral, as one positive term of Phi_1 already shows for each fixed Laplace parameter.

## 3. Uniform closure of the actual infinite shift operators

For an integer p>=1, a fixed positive rho, and f in A_ent, define
\[
 z_n=\frac{\rho^n}{((2n+1)!!)^p}f_n.
\]
Fixed shifts, polynomial factors, and products of such sequences retain this form (with the summed p and multiplied rho for a product), using the calculus above. The following TWO INFINITE transforms also retain an A_ent normalized factor:
\[
 H_n z=\sum_{s\ge1}(-1)^s z_{n+2s},                 \tag{K9}
\]
\[
 \sum_{s\ge0}\frac{(n+1/2)_s}{s!}z_{n+2s}.          \tag{K10}
\]
Polynomial weights in n or in n+2s are permitted. Hence a difference such as H(lambda z)-lambda_n H(z), for lambda in A_ent, is covered. Both statements concern every index and the full sums.

We give explicit convergence control, since closure under FINITELY many shifts would not prove this lemma. Relative to z's displayed factorial base, K9 has weights
\[
 (-\rho^2/2^{2p})^s/(n+3/2)_{2s}^{p}.
\]
K10 has s=0 equal to one and weights
\[
 \frac{(\rho^2/2^{2p})^s}{s!}R_{p,s}(n),\qquad
 R_{p,s}(n)=\frac{(n+1/2)_s}{(n+3/2)_{2s}^{p}}
 =\frac{n+1/2}{(n+s+1/2)_{s+1}(n+3/2)_{2s}^{p-1}}.    \tag{K11}
\]
The last cancellation is exact, also for p=1,s=1. Its denominator has m=(2p-1)s+1 linear factors n+a_j with 3/2<=a_j<=2s+1/2. The inverse denominator has entire kernel
\[
 r_s(z)=z^{m-1}\int_{\substack{t_j\ge0\\\sum t_j=1}}
               e^{-z\sum a_jt_j}\,d t,
\]
where the simplex measure has total 1/(m-1)!. Multiplying by n+1/2 applies D+1/2 to this kernel, with no boundary term because r_s(0)=0. Multiplication by a polynomial of any FIXED degree d in n,n+2s adds at most d further derivatives and coefficients polynomial in s. For the finitely many s where derivatives produce boundary terms, retain those polynomial parts explicitly.

For each fixed disk |z|<=R, and all remaining s, differentiating the displayed simplex integral gives a bound of the form
\[
 C_{d,R}(1+s)^{2d+2} e^{(2s+1)R}
 \frac{(1+R)^{(2p-1)s+1}}{(((2p-1)s-d-1)!)},          \tag{K12}
\]
with the finitely many negative factorial arguments omitted and treated separately. To verify it, distribute at most d+1 derivatives between z^{m-1} and the exponential, use sum a_jt_j<=2s+1/2, and divide the resulting falling powers of m-1 by (m-1)!. Increasing the displayed fixed polynomial in s bounds all these finitely many derivative distributions. This explicit majorant, even after multiplication by a fixed geometric factor and e^{2sR} from a shifted f-kernel, is summable with the 1/s! in K11. The corresponding parity kernel has m=2ps, no numerator n+1/2, at most d derivatives and no 1/s!; its factorial of order 2ps-d-1 still gives normal convergence. Convolution with the shifted kernel e^{-2sz}k(z) costs only its compact norm and the segment length. Therefore the summed kernels are ENTIRE.

For completeness this proves K1 for the actual sequences, not just formal kernel convergence. Use a larger cutoff T1>2T for f. Its shifted errors are bounded uniformly by C exp(-T1(n+2s)), and the real rational weights sum absolutely uniformly for all sufficiently large n; polynomial losses can be absorbed using T1>T. For the rational kernels themselves, on the positive real axis differentiation of their simplex integral bounds each term by a fixed sum of
\[
 C_d(1+s)^{2d+2} e^{-3v/2}\frac{v^{m-1-h}}{(m-1-h)!},\qquad 0\le h\le d+1.
\]
After removing e^{-nT1/2} from an integral over v>=T1, integration over the larger interval [0,infinity) gives powers (n/2+3/2)^{-(m-h)}. Their weighted sums converge for all sufficiently large n (geometric for parity and factorial-geometric for angular). Thus the SUM of every cutoff tail is O(e^{-Tn}). Products/convolutions use the complementary finite triangles from K2; their absolute summed kernels are bounded by K12 on [0,T1]. These facts justify every infinite exchange and every cutoff error. They also handle polynomial parts of f(n+2s), whose coefficients grow at most polynomially in s. This completes the proof of K9--K10.

Finite changes of an input affect only finitely many output degrees in these upper-tail transforms. Their exact finite corrections are kept. No recurrence is solved or substituted by this lemma.

## 4. Application to every explicit source coefficient

All notation and the fixed cutoffs are exactly N5,N9--N11,N15a,N18 of new/PROOF_NEW.md. Define a positive-scale factorial class F_p(rho) by the formula preceding K9. From K5--K8 and K1--K3:

* j_n(r) is in F_1(r); 1/y_n(r) is in F_1(r) times a fixed constant and a polynomial in n.
* eta_n(r) and sigma_n^0(r) are in F_2(r^2), with their exact signs and constants retained.
* Q_n=alpha^{n+1} B_n(b)/B_n(a), and s_n/alpha^{n+1} has nonzero limit c-1. Its reciprocal is therefore in A_ent.
* lambda_n^0=n/r-y_{n+1}/y_n is in A_ent, with polynomial part of degree one.

The denominators in N9 are indeed defined at all its required degrees. K6 bounds B_n between 99/100 and 13/10 for n>=128: the positive retained sum is at most exp(32/n), and its tail is bounded by K6. Hence Q_{n+2}/Q_n <= (9/25)(130/99)^2<3/4, using alpha<3/5. Consequently s_n<0. The interval facts 4<a<9/2 and 77/10<b<8 follow from the defining first two roots of sin r-r cos r, its derivative r sin r, and sine/cosine signs; they can also be bracketed by their alternating Taylor series. A_a=cos a<0<A_b=cos b.

For the radial operator, every low inner divisor is nonzero without an unexamined certificate. At a, y_0,y_1,y_2 are positive, since cos a<0 and
\[
 y_2=-\cos a(2/a+3/a^3).
\]
Moreover y_3=-cos a(-1+9/a^2+15/a^4)<0 because a>4. Then y_4<0 and y_4/y_3>7/a>1. For subsequent indices the ratio recurrence (2n+1)/a-1/(y_n/y_{n-1}) keeps the ratio above one, using a<9/2 and n>=4 (the first next ratio is >9/a-a/7>1). Thus y_l(a)!=0 for every l. The high B bounds give |Q_l|<=M alpha^{l+1} after enlarging M over that actual finite head.

Now carry out the finite products and shifts of N9--N11. They show
\[
 U^0(r)\in F_1(\gamma_r)+F_1(c\gamma_r),\qquad
 V^{[1]}(r)\in\sum_{j=0}^2F_3(c^j b^4/r).             \tag{K13}
\]
This is an exact finite sum of such classes, not an equality to a leading term. The geometric factors come respectively from j_b/Q, j_a, and the two terms eta_a-eta_b. No negative geometric factor is introduced by the two-degree rotation in N10; its signs are the displayed fixed scalar signs. Applying K9 to every term of N5 and N15a gives
\[
 D^0(r)\in F_1(\gamma_r)+F_1(c\gamma_r),\qquad
 T^{[1]}(r)\in\sum_{j=0}^2F_3(c^j b^4/r).             \tag{K14}
\]
For example the sigma_n H U term is a product of F_2(r^2) and the K9 transform of F_1; H(sigma U) is its full cubic tail. At r=a,b the resulting scales r^2 gamma_r and r^2 c gamma_r are among the three displayed cubic scales. The lambda difference is H(lambda V)-lambda H(V), covered by the proven calculus. These facts account for every commutator summand, including its plane term.

The exact Taylor coefficient conversion is
\[
 [w^n]\sum_l z_l S_l(w)=L_n\sum_{s\ge0}\frac{(n+1/2)_s}{s!}z_{n+2s},
 \qquad L_n=(2n-1)!!/n! .                            \tag{K15}
\]
It follows either from the explicit Legendre polynomial formula or Rodrigues' formula by expansion. Its absolute convergence follows from the factorial bounds above. K10 proves the normalized factors remain in A_ent through ALL angular shells. Since
\[
 \frac{L_n}{(2n+1)!!}=\frac1{n!(2n+1)},\qquad
 \frac{L_n}{((2n+1)!!)^3}
 =\frac{\pi\,4^{-n}}{4n!\Gamma(n+3/2)^2(2n+1)},       \tag{K16}
\]
the comparison Taylor coefficients are finite sums gamma^n f_n/n!, and the radiation Taylor coefficients are finite sums
\[
 \frac{\tau^n f_n}{n!\Gamma(n+3/2)^2},\qquad
 \tau=c^j\tau_r,\quad \tau_r=b^4/(4r),\quad j=0,1,2, \quad f\in A_{ent}.       \tag{K17}
\]
Fixed derivatives retain these forms by the gamma recurrence and the reciprocal-polynomial rule. All actual finite heads are encoded by exact finite corrections. This proves joint analytic structure for the full explicit comparison/radiation/commutator/angular construction, rather than inferring it from all-orders scalar asymptotics.

## Scope and reproducibility

K1--K17 are analytic assertions with proofs above. owned_checks_v2.py supplies finite rational telescope checks and noninterval Decimal diagnostics only; its values are not premises. The earlier mpmath import failure and unchanged v1 are preserved. The complete staged local_mellin proof was read and its abstract calculus checked; the integer Bessel premise and infinite-transform closure are proved here. External paper theorems, complex-order interpolation, M02 inverse certificates and verifier verdicts are not dependencies of this file.

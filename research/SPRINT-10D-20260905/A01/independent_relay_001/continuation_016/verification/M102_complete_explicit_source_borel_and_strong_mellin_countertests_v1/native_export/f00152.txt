# Complete explicit-source candidate blueprint

Terminal verdict: CHECKPOINT. Delivery: complete auxiliary CANDIDATE for independent root review. No verifier was called; no verified label is asserted.

RH_MODE=RETHLAS_ONLY; one lead; requested gpt-6-astra/ultra; effective backend identity UNVERIFIED. The original-first native-memory and disk gate is recorded in GATE_RECEIPT.json.

# Frozen complete explicit source used in this packet

This restates the definitions from the byte-bound staged new/PROOF_NEW.md, N5,N9--N11,N15a,N18,N21. Its source hash is in SOURCE_BINDINGS.json. No parameter is optimized, fitted or varied in the theorem.

Let a<b be the first two positive roots of j_1, alpha=a/b, c=alpha^2, beta=b^2/a, gamma_r=b^2/r and A_r=j_1'(r), r=a,b. The entire functions j_l and radial y_l are fixed by
\[
 j_l(r)=r^l\sum_{v\ge0}\frac{(-r^2/2)^v}{v!(2l+2v+1)!!},\quad
 y_0=-\cos r/r,\quad y_1=-\cos r/r^2-\sin r/r,\quad
 y_{l+1}=(2l+1)y_l/r-y_{l-1}.
\]
Put S_l(w)=i^{-l}P_l(iw), P_l(1)=1. The actual radial source operator is
\[
 \mathcal Q S_l'=Q_l S_l'\quad(l\ge1),\qquad Q_l=y_l(b)/y_l(a),
\]
with every low Q_l retained. At degrees needed below define
\[
 R_l(r)=y_l(r)/y_l(a),\quad \eta_l(r)=j_l(r)/y_l(r),\quad
 \theta_l=\eta_l(a)-\eta_l(b),\quad \theta_l(r)=\eta_l(a)-\eta_l(r),
\]
\[
 s_l=Q_{l+2}-Q_l,\quad \kappa_l=l(l-1)/(2(2l+1)),\quad
 \lambda_l^0(r)=y_l'(r)/y_l(r),\quad \sigma_l^0(r)=1/(r^2y_l(r)^2).
\]
For j>=128, retain exactly
\[
 N_j=j_j(b)-Q_jj_j(a)+j_{j+2}(b)-Q_{j+2}j_{j+2}(a),
\]
\[
 e_j=Q_{j+2}\theta_{j+2}-Q_j\theta_j,\qquad
 B_j=Q_j\theta_jj_j(a)+Q_{j+2}\theta_{j+2}j_{j+2}(a),
\]
\[
 \phi_j^0=N_j/(2s_j),\quad
 \phi_j^1=B_j/(2s_j)+N_je_j/(2s_j^2),\quad
 P_j=2\kappa_jQ_j\theta_j/s_j,\quad
 J_j=-2(\kappa_{j+2}+1)Q_{j+2}\theta_{j+2}/s_j.
\]
J_j is the fixed recurrence coefficient here, not a Bessel function. Set
\[
 u_l^0=-\phi_{l-2}^0-\phi_l^0\quad(l\ge130),\qquad u_l^0=0\quad(l<130),
\]
\[
 v_l^1=-\phi_{l-2}^1-\phi_l^1-P_{l-2}u_{l-2}^0
 +(J_{l-2}-P_l)u_l^0+J_lu_{l+2}^0\quad(l\ge132),
\]
and v_l^1=0 below132. Define U_l^0(r)=R_l(r)u_l^0 for l>=130, zero below130, and V_l^[1](r)=R_l(r)(v_l^1+theta_l(r)u_l^0) for l>=132, zero below132.

For n>=130 let
\[
 D_n^0(r)=\frac{2n+1}{r^2y_n(r)}+
 2(2n+1)\sum_{s\ge1}(-1)^s(\lambda_{n+2s}^0(r)-\lambda_n^0(r))U_{n+2s}^0(r),
\]
and set D_n^0=0 below130. For n>=132 let
\[
 T_n^{[1]}(r)=-2n(n-1)\sigma_n^0U_n^0-(2n+1)j_n(r)\sigma_n^0
 +2(2n+1)\sum_{s\ge1}(-1)^s
 \left[(\lambda_{n+2s}^0-\lambda_n^0)V_{n+2s}^{[1]}
             +(\sigma_{n+2s}^0+\sigma_n^0)U_{n+2s}^0\right],
\]
and set T_n^[1]=0 below132. Every factor in the last formula is evaluated at the same r. Define the complete entire sums U_r=sum U_l^0(r)S_l, D_r=sum D_l^0(r)S_l, V_r^1=sum V_l^[1](r)S_l, T_r^1=sum T_l^[1](r)S_l. These series and all required derivatives converge normally, as proved in PROOF_KERNELS.md.

With Ev f(w)=f(w)+f(-w), the target is exactly
\[
 C_r^1=\operatorname{Ev}\big[(V_r^1)''(-w)D_r(w)-U_r''(w)T_r^1(-w)\big]/A_r,
 \qquad \boxed{\Psi_1=C_b^1-\mathcal Q C_a^1.}
\]
Derivatives are taken before evaluation; the second derivative at -w has no extra minus sign.

For the residual bookkeeping define ell_r=a^2/(br^2(1-c)),
\[
 P_r(w)=\ell_r\gamma_r^2w e^{\gamma_rw},\quad
 \widehat D_a=0,\quad\widehat D_b=-2we^{bw},\quad D_\alpha f=\alpha^2 f(\alpha w),
\]
\[
 L_r^1=\operatorname{Ev}[(V_r^1)''(-w)\widehat D_r(w)-P_r(w)T_r^1(-w)]/A_r,
\]
\[
 E_r^1=\operatorname{Ev}[(V_r^1)''(-w)(D_r-\widehat D_r)(w)
                    -(U_r''-P_r)(w)T_r^1(-w)]/A_r,
\]
\[
 W_1(z)=\frac{-2(V_b^1)''(z)-a^2T_b^1(z)/(b(1-c))}{A_b}
             +\frac{aT_a^1(\alpha z)}{(1-c)A_a},
\]
\[
 M_1(w)=w e^{bw}W_1(-w)-w e^{-bw}W_1(w),\qquad
 R_1=E_b^1-\mathcal Q E_a^1-(\mathcal Q-D_\alpha)L_a^1.
\]
Then Psi1=M1+R1 is literal subtraction and the identities ell_b b^2=a^2/(b(1-c)), alpha^3 ell_a beta^2=a/(1-c). No estimate or approximation replaces Q by D_alpha.

The retained whole E7 envelope, when an actual error E is present, is n!|[w^n]E|<=C b^n(n+1)^D exp(K n^(1/7)) at EVERY n, with finite constants. The new theorem is universal for every E obeying this bound. It does not introduce an unknown recurrence into Psi1 or assume a verifier status for a particular actual solution.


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


# Exact two-wall telescopes and the rejected differentiation shortcut

Fresh author derivation. These identities are independent checks on the N9--N18 source signs. They are not a surrogate source and are not needed as an extra hypothesis in the Borel candidate.

Use exactly the supplied phi_n=phi_n^0, u_n=u_n^0 and the real P_n,J_n of N9, and put
\[
 A_n=j_n(b)-Q_nj_n(a),\quad
 \psi_n=\phi_n^1+P_nu_n-J_nu_{n+2}\quad(n\ge130).
\]
Then u_l=-phi_{l-2}-phi_l (l>=130) and v_l^1=-psi_{l-2}-psi_l (l>=132). Let
\[
 H_n z=\sum_{s\ge1}(-1)^s z_{n+2s}.
\]
All tails below converge absolutely with factorial decay, so every summation by parts has a vanishing boundary at infinity. For n>=132:
\[
 H_nU^0(a)=\phi_n,\qquad
 H_nU^0(b)=Q_n\phi_n+A_n/2,                           \tag{T1}
\]
\[
 H_nV^{[1]}(a)=\psi_n,\qquad
 H_nV^{[1]}(b)=Q_n\psi_n+Q_n\theta_n
             \left(j_n(a)/2+2\kappa_nu_n-\phi_n\right).             \tag{T2}
\]

Proof of T1. The inner identity telescopes immediately. The exact summation-by-parts formula is
\[
 H_n\{q_l[-f_{l-2}-f_l]\}
 =q_nf_n+\sum_{t\ge0}(-1)^t(q_{n+2t+2}-q_{n+2t})f_{n+2t}.
\]
For q=Q,f=phi, the sum is one half the alternating sum of N_j=A_j+A_{j+2}, which equals A_n. This retains the prescribed plane-wave contribution.

Proof of T2. At a it is again a telescope. At b the same formula for Qv and Qtheta u gives the boundary Q_n psi_n+Q_n theta_n phi_n and the alternating sum of s_j psi_j+e_j phi_j. N9 gives EXACTLY
\[
 s_j\psi_j+e_j\phi_j
 =B_j/2+2e_j\phi_j+2\kappa_jQ_j\theta_ju_j
                       +2(\kappa_{j+2}+1)Q_{j+2}\theta_{j+2}u_{j+2}.
\]
The plus sign of N_j e_j/(2s_j^2) in phi1 is necessary for the factor TWO on e_j phi_j. Summing the last pair gives 2kappa_n Q_n theta_n u_n-2H_n(Qtheta u). Insert H_n(Qtheta u)=Q_n theta_n phi_n+sum_t(-1)^t e_j phi_j: every infinite e phi sum cancels. Finally B_j is the adjacent sum of Q_j theta_j j_j(a), so its alternating sum is Q_n theta_n j_n(a). The stated T2 follows. No theta, neighbor or recurrence term has been left out.

For an operator check let K=(1+w^2)D_w^2. The rotated Legendre identity gives
\[
 [KZ]_n=n(n-1)Z_n-2(2n+1)H_nZ.                     \tag{T3}
\]
Here brackets denote S_n coefficients. In particular, with F_r=K U_r+e^{rw}, G_r=K V_r^1, the high-degree identities are
\[
 [F_b]_n=Q_n[F_a]_n,\qquad
 [G_b]_n=Q_n[G_a]_n-Q_n\theta_n[F_a]_n\quad(n\ge132).             \tag{T4}
\]
The opposite signs of the phase transport of U,V and of F,G are genuine; replacing either by a common positive phase would be incorrect. The identity e^{rw}=sum_n(2n+1)j_n(r)S_n(w) follows by the Legendre Rodrigues formula and integration by parts, or by comparing its complete j-series with the coefficients of e^{rw}.

These are identities with exact finite defects, not a deletion of heads. For example, define Q_0 diagonally on S_n, n>=0, with its actual Q_n. Then F_b-Q_0F_a is the actual polynomial obtained by taking its S_n coefficients for 0<=n<132. Similarly define the all-degree finite expression qtheta_n=y_n(b)j_n(a)/y_n(a)^2-j_n(b)/y_n(a); it agrees with Q_n theta_n in high degrees and involves no division by y_n(b). The difference G_b-Q_0G_a+(qtheta)_0 F_a is its actual polynomial of degree below132. Every coefficient is fixed by N9--N18 and T3. Neither polynomial is assigned freely or set to zero. This auxiliary Q_0 is distinguished from the source's Q acting on S_l'; the Borel proof uses the latter throughout.

The full commutator can also be retained as an operator expression. Let Lambda and Sigma be diagonal lambda_n^0 and sigma_n^0 on S_n for n>=130, zero on the remaining degrees, and let Pi_m project onto degrees >=m. Then N5 and N15a are exactly
\[
 D_r=\Pi_{130}\left([\Lambda,K]U_r+\sum_{n\ge130}\frac{2n+1}{r^2y_n(r)}S_n\right),
\]
\[
 T_r^1=\Pi_{132}\left([\Lambda,K]V_r^1-\{\Sigma,K\}U_r-\Sigma e^{rw}\right).        \tag{T5}
\]
T3 proves both formulas by direct multiplication; the projections reproduce, rather than change, the stipulated zero spectral heads. Thus the complete commutator is still present. There is no unsolved recurrence hidden in T5.

## Failed route and concrete counterattack

It was tempting to differentiate T1 or T2 with respect to the wall radius to obtain T5 without a commutator. This is invalid: T1--T2 are two endpoint identities for coefficients depending on BOTH fixed radii. They are not radial identities on the intervening interval with the coefficients held fixed. Adding (r-a)(r-b)g(r) to any proposed interpolation preserves both endpoint values but changes the derivatives at a and b whenever g does not vanish there. This is a counterexample to the logical inference, not a new allowed radial source.

At the actual inner radius a, summation by parts instead gives the honest identity
\[
 \sum_{s\ge1}(-1)^s(\lambda_{n+2s}^0-\lambda_n^0)U_{n+2s}^0
 =\sum_{t\ge0}(-1)^t(\lambda_{n+2t+2}^0-\lambda_{n+2t}^0)\phi_{n+2t}.
\]
Its right side is still a full nonconstant-weight tail. The Borel candidate handles it through uniform kernel closure, not a fictitious differentiated endpoint equality.

## Exact tests and limits

owned_checks_v2.py and v3 check T1--T2 by 64 exact Fraction identities on fixed finite synthetic arrays obeying the displayed defining algebra. They also test T2 at the actual Bessel coefficients for n=132,133,160 using 180-digit Decimal arithmetic and a finite tail ending at degree676. Those actual tests are numerical diagnostics, not certificates. All stdout/stderr, the mpmath import failure, source versions and adaptations are retained. The infinite proofs of T1--T5 are the algebra above.


# A candidate tangential lower for the complete explicit source

AUTHOR CANDIDATE, pending root's independent verification. Dependencies are the exact N5,N9--N11,N15a,N18,N21 definitions and the complete proofs in PROOF_KERNELS.md. No actual forced recurrence is solved or replaced here. The theorem concerns the complete explicit Psi1 and every retained error satisfying the stated envelope; it is not an inverse-obstacle uniqueness theorem.

## 1. The scalar core, with a proved sectorial estimate

Let
\[
 K(z)=\sum_{n\ge0}\frac{z^n}{\Gamma(n+3/2)^2},\qquad \lambda=\sqrt z
\]
with the square root in the right half-plane on the slit plane. For each closed sector |arg z|<=pi-epsilon,
\[
 K(z)=\frac{e^{2\lambda}}{2\sqrt\pi\lambda^{3/2}}
               (1+O(|\lambda|^{-1})).                 \tag{B1}
\]
Here and below powers of lambda use its logarithm in that half-plane.

We supply the argument. Define I0(t)=sum (t^2/4)^n/(n!)^2. Expanding two exponentials and extracting the constant Fourier coefficient gives
\[
 I_0(t)=\pi^{-1}\int_0^\pi e^{t\cos v}dv.
\]
For |arg t|<=pi/2-epsilon, split this integral at a small fixed h. The remote interval is exponentially smaller than e^t. On [0,h], cos v=1-v^2/2+O(v^4), and
\[
 |e^{t(\cos v-1)}-e^{-tv^2/2}|
 \le C|t|v^4 e^{-c|t|v^2}.
\]
Its integral is O(|t|^{-3/2}); the Gaussian integral is sqrt(pi/(2t)), first on t>0 by squaring the ordinary Gaussian integral and then in Re t>0 by holomorphy. Therefore I0(t)=e^t/(sqrt(2pi t))(1+O(1/|t|)), uniformly in that sector. Also |I0(t)|<=e^{Re t} whenever Re t>=0, directly from the same integral.

The beta integral, proved by the elementary gamma integral or repeated integration by parts and a change of variable, yields the exact identity
\[
 K(z)=\frac1\pi\int_0^1\int_0^1
  \frac{I_0(2\lambda\sqrt{tu})}{\sqrt{(1-t)(1-u)}}\,dtdu.       \tag{B2}
\]
Indeed each coefficient uses Gamma(n+1)/Gamma(n+3/2)=pi^{-1/2} integral_0^1 t^n(1-t)^{-1/2}dt. The integrable positive weights justify absolute termwise integration.

Near t=u=1 put x=1-t,y=1-u. Then 2lambda sqrt(tu)=2lambda-lambda(x+y)+O(lambda(x+y)^2). The same exponential remainder estimate used for I0, now integrated against x^{-1/2}y^{-1/2}, gives relative O(1/|lambda|). The leading two moments each equal sqrt(pi/lambda). The complement of a fixed small endpoint square is exponentially smaller by |I0|<=exp(2 Re(lambda)sqrt(tu)). These estimates are uniform on the fixed sector; they give B1 with constant 1/(2sqrt(pi)). They also prove the elementary global bound C exp(2 Re sqrt(z)) on the slit plane, with harmless polynomial factors after any fixed Euler derivative. Such derivatives can be taken in B2: differentiating its I0 integral introduces only a fixed polynomial in lambda of that degree.

For f in A_ent with polynomial part of degree d>=0 and leading coefficient h!=0, define
\[
 K_f(z)=\sum_{n\ge0}\frac{f_n z^n}{\Gamma(n+3/2)^2}.
\]
For each closed sector as above,
\[
 K_f(z)=\frac{h}{2\sqrt\pi}\lambda^{d-3/2}e^{2\lambda}
                         (1+O(|\lambda|^{-1})).        \tag{B3}
\]
To prove it, apply K1 with a fixed sufficiently large T:
\[
 K_f(z)=p(z\partial_z)K(z)+\int_0^T k(s)K(e^{-s}z)ds+K_{\epsilon,T}(z).
\]
The first term has B3 by differentiating the uniformly analytic expansion B1 on a slightly larger sector. This differentiation is legitimate by Cauchy's estimate for the normalized analytic remainder, on circles proportional to |lambda| inside that larger sector. The integral is O(|lambda|^{-1}) times the size of K(z), by splitting s at a small constant, then using Re lambda(1-e^{-s/2})>=c|lambda|s near zero. The remote part is exponentially smaller. Its local error estimate follows exactly as in B1; no integral to infinity of k is asserted. Finally
\[
 |K_{\epsilon,T}(z)|\le C_T K(e^{-T}|z|).
\]
Choose T so large that e^{-T/2}<min cos(arg(lambda)) on the sector. B1 on the positive axis makes this error exponentially smaller than B3, even with arbitrary finite entries. This is where the actual analytic representation with every fixed cutoff, rather than all formal inverse powers, is essential. With degree at most d, the same proof gives the corresponding upper bound. Finite smaller positive scales c^j z, 0<c<1, contribute exponentially smaller terms in any such closed sector.

## 2. Borel identities and endpoint integral bounds

For an entire F of type at most b write
\[
 \mathcal B F(\zeta)=\sum_{n\ge0}n![w^n]F\,\zeta^{-n-1},\quad |\zeta|>b.
\]
If A(w)=sum tau^n f_n w^n/(n! Gamma(n+3/2)^2), then exact absolute rearrangement initially for |zeta|>g gives
\[
 \mathcal B(e^{gw}A(-w))(\zeta)
 =\frac1{\delta}K_f(-\tau/\delta),\qquad \delta=\zeta-g.       \tag{B4}
\]
The sum over the exponential index uses sum_q (q+m)!g^q/(q! zeta^{q+m+1})=m!/(zeta-g)^{m+1}. Absolute convergence follows by replacing |zeta|-g for its denominator and the factorial-square core for the other index. Also
\[
 \mathcal B(wF)=-\partial_\zeta\mathcal BF,\qquad
 \mathcal B(F^{(k)})=\zeta^k\mathcal BF-
                   \sum_{m<k}m![w^m]F\,\zeta^{k-m-1}.        \tag{B5}
\]
All finite polynomials in B5 are retained.

We need upper bounds for endpoint integrals, not just B4 at one point. Put zeta=b+iy, y>0, delta0=iy, lambda0=sqrt(-tau/delta0), and
\[
 H_d(y)=y^{-1}|\lambda_0|^{d-3/2}e^{2\Re\lambda_0},\qquad
 H_{d,k}(y)=H_d(y)(|\lambda_0|/y)^k\quad(k=0,1).       \tag{B6}
\]
A fixed source block e^{gw}w^k A(-w), with scalar polynomial degree at most d, after scaling so its maximal carrier is b and maximal radiation scale is tau, has Borel upper C H_{d,k}(y) along that path, up to a function bounded near b. Integrating any such block over a bounded analytic or continuous kernel in a carrier parameter which decreases smoothly and nondegenerately from b gains O(y^{3/2}). The statement allows simultaneously decreasing its positive radiation scale by the same dilation. It is uniform on fixed compact ranges of those parameters.

Here is the full quantitative justification of that last assertion. If x>=0 is the carrier loss, the relevant phase is at most
\[
 2\sqrt\tau\,\Re\sqrt{-1/(x+iy)}.
\]
For 0<=x<=y, differentiating
\[
 \Re\sqrt{-1/(x+iy)}
 =\left(\frac{\sqrt{x^2+y^2}-x}{2(x^2+y^2)}\right)^{1/2}
\]
shows that it is at most (2y)^{-1/2}-c x y^{-3/2}, with a fixed c>0. On x>=y it is smaller than its value at zero by c y^{-1/2}. A decreasing radiation numerator only improves these inequalities. On 0<=x<=y the sector in B3 is fixed, for example |arg(-1/(x+iy))|<=3pi/4; all algebraic factors are comparable to B6. Integration of exp(-c x/y^{3/2}) gives C y^{3/2}. On x>=y, use B2 and its derivative bounds, with polynomial factors, to retain the phase bound even when the argument approaches the negative axis; its exponential gap absorbs every polynomial loss. The scalar cutoff errors are bounded separately by C_T K(e^{-T}tau/|x+iy|); choose T large enough that their exponential constant is strictly below the endpoint value. The same applies to finitely many smaller positive radiation scales. Thus the estimate controls the WHOLE parameter interval, including the remote part and all exact scalar errors. Fixed w factors are handled by B5; they cost at most |lambda0|/y. Smooth nonzero endpoint Jacobians preserve the factor y^{3/2}. Contributions with carrier bounded a fixed distance below b are holomorphic and bounded near b, by their strictly smaller type.

The assertions for y<0 follow by conjugation of the real coefficients. We use only y>0 in the final lower.

## 3. The full radial operator on these blocks

This section proves the needed estimate through EVERY radial index. Let P_t S_l'=t^{l+1}S_l', 0<t<1. The exact identity is
\[
 P_t F(w)=t^2F(tw)+t^2(1-t^2)\sum_{j\ge1}
 \frac{(-1)^j}{4^j j!(j-1)!}\int_0^1
 u^{3/2}[(1-u)(1-t^2u)]^{j-1}F^{(2j)}(tuw)du.          \tag{B7}
\]
We record its proof so it is not an imported asymptotic premise. The operator L=(1+w^2)D^2+4wD+2 has L S_l'=l(l+1)S_l' and Lw^N=(N+1)(N+2)w^N+N(N-1)w^{N-2}. Finite triangular interpolation therefore gives the Taylor coefficient across j lower steps as N!/(N-2j)! times the divided difference of t^{l+1} at the nodes (n+2h+1)(n+2h+2), h=0,...,j. Their pairwise difference is 4(h-k)(n+h+k+3/2). The barycentric expression is
\[
 \frac{t^{n+2}}{4^j j!}\sum_{h=0}^j(-1)^{j-h}\binom jh t^{2h}
             \frac{n+2h+3/2}{(n+h+3/2)_{j+1}}.
\]
Split the last ratio into 1/(n+h+5/2)_j+h/(n+h+3/2)_{j+1}; integrate each by its finite beta formula and sum the binomials. The result for j>=1 is
\[
 \frac{(-1)^j t^{n+2}(1-t^2)}{4^j j!(j-1)!}
 \int_0^1 u^{n+3/2}[(1-u)(1-t^2u)]^{j-1}du.
\]
The j=0 term is t^{n+2}. Collecting F^(2j) proves B7 on polynomials. Cauchy's derivative bound on radius 2 gives each absolute summand at most (j/4^j)[(1-u)(1-t^2u)]^{j-1} times the maximum of |F(tuw+h)| for |h|<=2. This summable bound proves B7 for every entire F, normally on compact sets, including its actual finite head.

For the blocks in Section 2, the Borel transform of the entire correction P_t F-t^2F(tw), at an endpoint scaled to b, is
\[
 O(y^{3/2}H_{d,k}(y))+O(1).                          \tag{B8}
\]
This is uniform for t in a fixed compact subinterval of (0,1), with an additional carrier loss if t is below its maximal value. To check the infinite j sum in B8, split u at 1/2. On u>=1/2 use B5 after the scaling tu. The nonpolynomial term is (tu)^{-1}(zeta/(tu))^{2j} BF(zeta/(tu)). Since zeta/(tu) is in a fixed compact set, its prefactor grows only geometrically in j. The finite subtraction in B5 also grows only geometrically times a polynomial in j: for a fixed A>type(F), m!|[w^m]F|<=C A^m. Its sum with 1/(4^j j!(j-1)!) is normally convergent and bounded near b. For the nonpolynomial terms the COMPLETE remaining j majorant is sum C^{2j}/(4^j j!(j-1)!), since the kernel factors are <=1. Section 2 gives the gain y^{3/2} upon integrating the carrier loss b(1-u). Thus no fixed-j estimate is extrapolated to the tail.

On u<=1/2 the potentially singular pieces of B5 must NOT be separated. Choose gamma<A<2gamma, where gamma is F's unscaled maximal carrier. Its coefficients give |F^(2j)(x)|<=C A^{2j}exp(A|x|). The exact Laplace integral for the Borel transform at Re zeta=b then converges with margin b-A t/2>0, uniformly in this half interval when gamma t<=b. It bounds the whole scaled derivative by C A^{2j}. The same factorial j majorant is summable. This proves the bounded remote contribution and justifies passage from the identity first valid at large |zeta| to the exterior path. These checks also cover k=1 and all finite reflected combinations.

The actual Q has normalized symbol Q_l/alpha^{l+1}=B_l(b)/B_l(a) in A_ent, with constant one. At each fixed cutoff its EXACT eigenvalue identity is
\[
 \mathcal QF=P_\alpha F+\int_0^T e^s k_Q(s)P_{\alpha e^{-s}}F\,ds+E_TF.       \tag{B9}
\]
Every actual low Q_l is included in epsilon_l and hence E_T. B7 and its compact majorant justify the integral. For a multiplier bounded by M rho^{l+1}, its complete divided differences satisfy
\[
 |\Delta_{n,j}|\le\frac{M\rho^{n+2}(1+\rho^2)^j}{(4n+10)^j j!}.
\]
This follows directly by the barycentric formula and node separation >=(4n+10)|h-k|. Inserting an arbitrary factorial coefficient rate A>gamma proves that its entire output has type <=rho gamma, after letting A decrease to gamma. Consequently E_TF has type at most alpha e^{-T}gamma<b. Its Borel transform is holomorphic and bounded near b. This uses every j and every low mode.

Combine B8, B9 and the endpoint integration estimate of Section 2. If D_alpha F=alpha^2 F(alpha w), then
\[
 \mathcal B((\mathcal Q-D_\alpha)F)(b+iy)
       =O(y^{3/2}H_{d,k}(y))+O(1).                   \tag{B10}
\]
Also B(QF)=O(H_{d,k})+O(1). For the integral in B9, its dilation term gains y^{3/2}; its correction is bounded by B8 and cannot be larger. Remote parameter intervals have smaller carrier, as proved in Section 2. These formulas retain the full spectral and scalar remainders. They extend to a comparison-kernel integral times a radiation block, by its same normal bounds on a compact product of parameter intervals. Thus they apply to the actual E_a in N21, not just a single artificially chosen common carrier.

## 4. The actual leading coefficients and their cancellation

Let v_{r,n}=[w^n]V_r^1 and t_{r,n}=[w^n]T_r^1. We derive the necessary leading data from the explicit formulas, including the coefficient that remains after cancellation.

K5--K8, or their first two moments, give
\[
 j_n(r)=\frac{r^n}{(2n+1)!!}\left(1-\frac{r^2}{4n}+O(n^{-2})\right),\quad
 y_n(r)=-\frac{(2n-1)!!}{r^{n+1}}\left(1+\frac{r^2}{4n}+O(n^{-2})\right).
\]
The differentiated formula lambda_n^0=-(n+1)/r+r/(2n)+O(n^{-2}) follows from the exact adjacent-degree recurrence, not differentiation of an arbitrary O term. In particular its difference at n+2s is O(s+1), uniformly for every s. The full factorial ratios control all parity tails.

In N10 for v_{n+2} the unique leading term is -P_n u_n^0. Indeed phi_n^0/u_n^0=O(n^{-2}), theta_{n+2}/theta_n=O(n^{-4}), and u_{n+2}/u_n=O(n^{-2}); inserting these into each of its five displayed terms bounds every other term by O(n^{-2}) relative to -P_n u_n. Also Q_{n+2}/Q_n=c(1+O(n^{-2})). Thus, at both actual radii,
\[
 V_{n+2}^{[1]}(r)=\frac{(a/r)^2,2\kappa_n\theta_n U_n^0(r)}{1-c}
                                      (1+O(n^{-2})).   \tag{B11}
\]
The added transport theta_{n+2}(r)u_{n+2} has relative order O(n^{-7}); at a it vanishes identically. This also gives V_{n+2}/V_n=gamma_r^2 b^4/(64n^6)(1+O(1/n)) and positivity in all sufficiently high degrees.

For N15a, its first lambda-tail term is (8n/r+O(1))V_{n+2}; the entire rest has an O(1) bound in this normalization by the six-power ratio and the uniform O(s+1) lambda difference. At a every sigma term is exponentially smaller. At b the diagonal sigma term, divided by V_{n+2}(b), is
\[
 -\frac{2(1-c)(2n+1)^2}{cb}+O(1),
\]
because sigma_n(b)/theta_n=(2n+1)/b(1+O(n^{-2})). The 1/n terms in j_n(b)y_n(b) cancel, which is essential to the bounded O(1) remainder here. The plane term and all other sigma-tail terms have size O(1) in this normalization: for the plane term j_n/U_n=O(n^{-2}); in the tail use U_{n+2}/U_n=O(n^{-2}) and sigma_{n+2}/sigma_n=O(n^{-4}). Hence the two complete ratios are
\[
 \frac{t_{b,n}}{(n+2)(n+1)v_{b,n+2}}
 =-\frac{2(1-c)}{cb}+\frac{2}{cbn}+O(n^{-2}),\qquad
 \frac{t_{a,n}}{(n+2)(n+1)v_{a,n+2}}=\frac{2}{an}+O(n^{-2}).  \tag{B12}
\]
To verify the conversion, all angular shells after s=0 have relative O(n^{-5}), also for T after its polynomial weights. This follows from the exact K15 weights and the n^{-6} two-step ratio, with a summable majorant sum_{s>=1}(C/n^5)^s(1+2s)^D/s!. The exact leading-coefficient ratio L_n/L_{n+2}= (n+1)(n+2)/((2n+1)(2n+3)) converts the TWO retained terms at b into
\[
 -\frac{2(1-c)}{cb}\frac{2n+1}{2n+3}
       +\frac{8n}{b(2n+1)(2n+3)}+O(n^{-2}).
\]
Its 1/n coefficient is 2/(cb). Also alpha^n v_{a,n+2}/v_{b,n+2}=alpha^{-3}(1+O(1/n)), from the exact transport and those same shell bounds.

Let A(w)=(V_b^1)''(w). Its maximal-scale part in K17 has tau=b^3/4 and scalar polynomial degree FIVE, with leading coefficient
\[
 h=\frac{\pi a^4}{b^5(1-c)^2}>0.                     \tag{B13}
\]
Here is a normalization check independent of logarithmic estimates. U_l^0(r) has leading coefficient C_r gamma_r^l/(2l-3)!! with C_r=a^2/(2b^3r(1-c)). Insert it into B11 and theta_{l-2}~b^{2l-3}/((2l-3)!!(2l-5)!!). Relative to (b^4/r)^l/((2l+1)!!)^3 the leading polynomial is 128a^4 l^{10}/(b^{10}r(1-c)^2). Multiplying by L_l leaves, in the gamma core K17, leading coefficient 16pi a^4 l^9/(b^{10}r(1-c)^2). Two derivatives divide the shifted gamma factors by (n+3/2)^2(n+5/2)^2 and multiply by tau_r^2. The resulting coefficient is pi a^4/(b^2 r^3(1-c)^2) times n^5. At r=b this is B13. All other geometric scales are strictly smaller; K13--K17 prove that the maximal normalized sequence has an actual A_ent representation, not just this leading approximation.

Define W1 exactly as N21's model:
\[
 W_1(z)=\frac{-2(V_b^1)''(z)-a^2T_b^1(z)/(b(1-c))}{A_b}
                 +\frac{a T_a^1(\alpha z)}{(1-c)A_a}.
\]
Then B12 proves that its maximal-scale symbol has degree FOUR and leading coefficient h kappa, where
\[
 \kappa=\frac{2}{1-c}\left(-\frac1{A_b}+\frac{\alpha^{-3}}{A_a}\right)<0.       \tag{B14}
\]
The degree-five term cancels exactly. The negative degree-four coefficient includes both radii; discarding the inner term would change it. K4 uniqueness ensures that the scalar polynomial parts have exactly the degrees just deduced. B14 is not being used alone as a lower for Psi1.

## 5. The complete remainder has a smaller algebraic prefactor on this path

The comparison functions have the exact finite-kernel representations established by K13--K16. Their largest-carrier polynomial parts give
\[
 U_r''(w)=\ell_r\gamma_r^2 w e^{\gamma_rw}
                  +d_r e^{\gamma_rw}+\text{full kernel and smaller-type terms},
\]
\[
 D_a(w)=e_a e^{\beta w}+\text{full kernel and smaller-type terms},\quad
 D_b(w)=-2w e^{bw}+e_b e^{bw}+\text{full kernel and smaller-type terms},       \tag{B15}
\]
where ell_r=a^2/(br^2(1-c)); the constants d_r,e_r are fixed, not free. To check the degrees without assuming B15, the leading U spectral coefficient just computed gives n!u_{r,n}=C_r(2n-1)gamma_r^n(1+O(1/n)), and hence the displayed w coefficient after two derivatives. In D, the lambda parity tail is O(U_n/n), so its normalized Taylor degree is at most zero. The plane term at b has n! coefficient -(2n+1)b^{n-1}(1+O(1/n)); at a it has the strictly smaller carrier a=c beta. This gives exactly the w coefficient -2 and the stated maximal polynomial degrees. Each remainder in B15 means its exact K1 integral and exact cutoff remainder, plus the other positive carrier and finite corrections. None is declared zero.

Keep N21 literally:
\[
 R_1=E_b^1-\mathcal Q E_a^1-(\mathcal Q-D_\alpha)L_a^1,\qquad
 \Psi_1=M_1+R_1,
\]
where all definitions are those in the task. Each product in E_b consists of a comparison expression whose largest polynomial part is constant, times A(-w) or T_b(-w), of radiation degree at most five. By Sections 1--2 and B15 its Borel transform at b+iy is O(H_5(y)). The reflected terms have negative carrier and are bounded near b; the same is true of all genuinely smaller comparison carriers and their exact cutoff errors.

After inner dilation, the largest radiation scale is alpha tau_a=tau and the derivative normalization differs only by fixed constants. The same argument and B9--B10 give B(Q E_a)=O(H_5(y)). Every comparison-kernel and radial-kernel integral is retained and bounded by Section 2 on its whole parameter interval. Finally L_a is a fixed w factor times T_a, with degree at most four at the largest scale. Thus B10 bounds its FULL Q-D_alpha contribution by O(y^{3/2}H_{4,1}(y))+O(1)=O(y^{1/2}H_5(y))+O(1). We have proved for the complete actual N21 remainder
\[
 \boxed{\ |\mathcal B R_1(b+iy)|\le C H_5(y)\quad(0<y<y_0).\ }           \tag{B16}
\]
This bound is not inferred from an order-three upper bound alone. It uses the explicit source's analytic kernels proved through all angular/parity operations, and the full spectral B7--B10. In particular R1 has not been put in the E7 class.

## 6. Auxiliary main theorem: signed lower for COMPLETE Psi1

Set tau=b^3/4, delta=iy, lambda=sqrt(-tau/delta) in the right half-plane. Then the candidate theorem is
\[
 \boxed{\ \mathcal B\Psi_1(b+iy)
 =\frac{h\kappa}{2\sqrt\pi}\,\delta^{-2}\lambda^{7/2}e^{2\lambda}
                       (1+O(y^{1/2}))\quad(y\downarrow0).\ }            \tag{B17}
\]

Proof. B3, B4 and B14 give the positive-carrier part of B(e^{bw}W1(-w)) as (h kappa/(2sqrt(pi)))delta^{-1}lambda^{5/2}e^{2lambda}(1+O(1/|lambda|)). Apply -partial_delta for its factor w. The leading derivative is delta^{-2}lambda^{7/2}e^{2lambda}; all other differentiated terms are relatively O(1/|lambda|). Uniform analyticity on a slightly larger fixed sector justifies differentiating the remainder. The reflected part of M1 is bounded near b. Therefore BM1 has exactly the right side of B17. Its magnitude is comparable to H5(y)/y. B16 bounds the COMPLETE remaining R1 by C H5(y), so its relative size is O(y). It cannot cancel this signed complex leading coefficient. This proves B17 for the full N18 function.

In particular
\[
 \log|\mathcal B\Psi_1(b+iy)|=\sqrt{\frac{b^3}{2y}}+O(\log(2/y)).           \tag{B18}
\]
This path lies in |zeta|>b; no continuation across a cut is assumed. Both reflections, every angular and radial degree, all prescribed shifts and all finite heads were included in the identities and error bounds.

Now let E be ANY entire function with the retained whole-error envelope
\[
 n!|[w^n]E|\le C b^n(n+1)^D e^{K n^{1/7}}\quad(n\ge0).                  \tag{B19}
\]
Its complete Borel series satisfies log max(1,|BE(b+iy)|)<=C' y^{-1/3}. Indeed put a0=log(|b+iy|/b), comparable to y^2. The supremum of Kx^{1/7}-a0 x/2 is O(a0^{-1/6}); the remaining sum (n+1)^D e^{-a0 n/2} is O(a0^{-D-1}). This bounds the ENTIRE series, including its finite head. B18 therefore gives |BE/BPsi1|->0 and B(Psi1+E) unbounded at b.

The coefficient bounds in K13--K17, products, and the complete divided-difference bound show type(Psi1)<=b. B19 gives the same for E. If the factorial coefficient limsup of Psi1+E were less than b, its Borel series would converge in a neighborhood of b, contradicting this unboundedness. Hence
\[
 \limsup_{n\to\infty}\bigl(n!|[w^n](\Psi_1+E)|\bigr)^{1/n}=b.
\]
This equals the exponential type by Cauchy's bound at radius n/(b+epsilon) and the reverse exponential-series estimate. Psi1 and the actual retained error are even, so their nonzero limsup is realized along even degrees. Thus the lower survives the WHOLE E7 envelope, not only a selected term of that error. The assertion is universal for B19; it does not use an unexamined existence or inverse certificate for the underlying actual recurrence.

## 7. Adverse tests and exact scope

The staged all-orders example is excluded by K1, not by its author label: its alternating flat moment has a generating function singular at -1, whereas every positive-interval K1 representation plus exponential error is holomorphic there. Its nonalternating flat moment also cannot have an analytic zero germ with every fixed cutoff error, since its explicit exp(-3sqrt(n)) lower violates such an error. Thus it cannot replace the actual normalized symbols proved in PROOF_KERNELS.md. Similarly no arbitrary R=-M assignment satisfies B15 and K13--K17 with the actual scales and polynomial degrees.

The exact telescopes in PROOF_TELESCOPES.md are independent sign tests. Their two-wall nature does not permit radial differentiation of endpoint identities; this tempting alternative was rejected and preserved. The present proof instead controls the actual differentiated N15a coefficients.

The new claim is an author candidate for the EXPLICIT source and all errors satisfying B19. Root must independently check the integer Y tail, uniform shift-kernel cutoff estimates, the complete radial Borel bound, and the surviving coefficient. No verifier was called. Applying the universal error statement to a specific unreduced actual solution also requires that solution and its N2 error identity; the old M02 inverse certificate is not newly certified by this proof. Even the positive-type conclusion only obstructs the designated auxiliary compatibility construction. It does not settle either unchanged original physical alternative.


# theorem original-target

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.


## proof status

The unchanged original alternatives A and B are unresolved. The preceding candidate is an auxiliary signed-source theorem only. It does not supply a whole-class uniqueness proof or a complete exactly admissible physical pair. The sole first open original arrow is the passage from this designated compatibility obstruction to either original physical alternative; no such implication is asserted. The later task-specific no-verifier instruction overrides the original protocol's internal-verifier request for this run.

# R014 C004 — actual full-range attack, same 2/6 trial

Continuing C identity; TERMINAL_DUAL_TRACK; RH_MODE=RETHLAS_ONLY.
Original deadline 2026-10-20T21:03:52Z. Stage start clock:
2026-10-20T17:04:55Z. No earlier output file is modified.

## Matched operator and intended test

Coordinator010's \(A\) equals C003's \(\mathcal L\), with identical
normalized angular \(L^2\) norm, \(P_n=3^{-|n|}\), actual \(q_2,q_6\),
actual \(T=U_2|_{r=6}\), and full real conjugacy:

\[
 \mathcal Lh=P^{-1}\Im(\overline{q_6}E(q_2h)),\qquad
 f=P^{-1}\Im(\overline{q_6}T).
\]

Its complexification is exactly coordinator010 (3). The coefficientwise
conjugates and shifts agree with C003 (3.9). No division by \(q_6\) is
introduced. The full two symbols and their compact remainder must both
be retained.

The supplied winding/nonvanishing calculation is an author certificate
under nonauthor reconstruction, not accepted terminal evidence.
Even accepting its Fredholm conclusion gives no numerical bound for
the inverse on the complement of the kernel.

The proposed quantitative target is

\[
 \|h\|_2\le2\|\mathcal Lh\|_2
\]

on the real even sector, or on its orthogonal complement to the kernel.
Together with C003's actual-RHS bounds this would exclude this particular
\(f\), by choosing a minimum-norm solution if necessary.

The concrete first construction is a finite Laurent reciprocal \(B\)
of the full positive-frequency symbol, used as a high-row left
parametrix, joined to a finite physical-operator block. Its product
errors, the Hankel sign-crossing terms, the variable \(m_n\), and both
infinite tails will be evaluated rather than dropped.

Subsequent calculations and the exact first unpaid inequality follow
below. No nonlinear or general-geometry conclusion is pre-assigned.

## 1. Result, hypotheses, and authority

**Author computer-assisted theorem at the one fixed seed.** In normalized
coordinates \(k=1,d=e_1\), with the coefficient-one incident field
\(p=e^{ix_1}\), let \(U_2,U_6\) be the actual sound-soft disk fields.
Use normalized angular measure \(d\theta/(2\pi)\). The complete real
operator above satisfies

\[
 \boxed{\quad \|h\|_2\le 1.86\|\mathcal Lh\|_2
       <2\|\mathcal Lh\|_2
       \quad(0\ne h\in L^2_{\rm even}(\mathbb S^1;\mathbb R)).\quad} \tag{4.1}
\]

The non-strict first inequality also holds at zero. In particular the
even-sector kernel is zero. This is a bound on the complete operator,
including its compact remainder, not its limiting symbol alone.

The exact computation below, together with the explicit analytic
lemmas, proves (4.1) on the author side. Combining it with the frozen
C003 bounds proves

\[
 f\notin {\rm ran}(\mathcal L|_{L^2_{\rm even}}),\qquad
 \boxed{\ \inf_{h\in L^2(\mathbb S^1;\mathbb R)}
              \|f-\mathcal Lh\|_2\ge 336/17>19.76.\ }             \tag{4.2}
\]

In fact each individual residual is strictly greater than \(336/17\);
the infimum statement is written non-strictly. Thus no unrestricted real
\(L^2\) pair \(h,g\) solves the full two-actual-field Newton equation at
this seed, and in particular no real smooth pair does. This excludes
arbitrarily large controls in this **linear** equation, extending the
scoped C003 cost result without changing any C003 byte.

The computation is not nonauthor acceptance, a service certificate,
a Lean proof, or a solution to the original nonlinear problem.
The coordinator's winding certificate and its pending R reconstruction
are not assumed accepted. Our quantitative proof does not require its
numerical winding result: the finite Laurent trial is checked directly.
The operator/symbol identification in coordinator010 guided the choice
of factorization and is matched explicitly below.

**One decision: DROP this exact \(2/6\) seed as an executable full
Newton correction.** This does not exclude a nonlinear path using a
different current geometry, a different equation, or a different seed.
No such replacement is invented in this stage.

## 2. Actual fields, spaces, and full equation

Let \(H_n=H_n^{(1)}\). The data are exactly

\[
 U_R(r,\theta)=\sum_{n\in\mathbb Z}i^n
 \left[J_n(r)-J_n(R)\frac{H_n(r)}{H_n(R)}\right]e^{in\theta},
 \qquad q_{R,n}=-\frac{2i\,i^n}{\pi R H_n(R)},
\]
\[
 e_n=\frac{H_n(6)}{H_n(2)},\qquad
 m_n=3^{|n|}e_n,\qquad
 T_n=i^n[J_n(6)-e_nJ_n(2)].
                                                               \tag{4.3}
\]

The original physical radii are \(2/k,6/k\); rotation/scaling introduces
no incident field other than the original fixed unit plane.
The full real correction equation is

\[
                 E(q_2h)-q_6g=T.                              \tag{4.4}
\]

The shape derivative of the actual inner field has boundary value
\(-hq_2\) and outgoing exterior field
\(-\sum_n(hq_2)_nH_n(r)/H_n(2)e^{in\theta}\). The outer actual shape
derivative has boundary value \(-gq_6\). Thus (4.4) is the full
far-field Newton equation after the injective outgoing trace conversion.
It uses \(q_+=b-\Lambda T\), which equals \(q_6\) here, rather than
the off-root moving-trace coefficient \(b\).

Multiplying (4.4) by \(\overline{q_6}\), taking the imaginary part of
the **function**, and applying \(P^{-1}\), gives the necessary equation
\(\mathcal Lh=f\). No division by \(q_6\) occurs. At every zero of
\(q_6\), (4.4) still requires \(E(q_2h)=T\); no point, jet, or smooth
divisibility requirement is discarded.

The even source identities are
\(q_{R,-n}=q_{R,n}\), \(m_{-n}=m_n\), and \(T_{-n}=T_n\).
Together with the real-control conjugacy these give the real matrix

\[
 L_{nj}=\sum_{\ell\in\mathbb Z}
     3^{|n|-|\ell|}
       \Im\{\overline{q_{6,n-\ell}}m_\ell q_{2,\ell-j}\}.
                                                               \tag{4.5}
\]

Here and below \(\Im\) on a complex matrix coefficient means its ordinary
scalar imaginary part. Formula (4.5), derived from the function-level
projection, is valid for real controls; it does not replace pointwise
conjugation by coefficientwise conjugation on arbitrary complex controls.
It defines a real matrix commuting with reflection.

For \(W_s(q)=\sum_n s^{|n|}|q_n|\), the row and column sums of its absolute
majorant are bounded by
\[
        12W_3(q_6)W_1(q_2).
                                                               \tag{4.6}
\]
This proves boundedness on the whole real \(L^2\) space and justifies
the apparently unbounded desmoothing in its stated domain. All formulas
extend from trigonometric polynomials by this bound and density.

Reflection decomposes the real space into even and odd sectors. The
actual \(f\) is even. If a general real \(h\) solved the equation, its
even part would solve it. The odd sector cannot repair an even residual.
In the orthonormal even basis \(1,\sqrt2\cos\theta,\sqrt2\cos2\theta,\ldots\),
the matrix entries are
\[
 \ell_{00}=L_{00},\quad
 \ell_{n0}=\sqrt2 L_{n0},\quad
 \ell_{0j}=\sqrt2 L_{0j},\quad
 \ell_{nj}=L_{nj}+L_{n,-j}\ (n,j>0).                            \tag{4.7}
\]
Both signs are included, including the finite block near zero.

The complexification of this real operator is
\[
 \frac1{2i}P^{-1}
       (M_{\overline{q_6}}E M_{q_2}
        -M_{q_6}\overline E M_{\overline{q_2}}),
                                                               \tag{4.8}
\]
exactly coordinator010's \(A\), with the same \(P\), angular norm,
transfer, and original RHS. Its positive-frequency limiting symbol has
real Laurent coefficients
\[
 a_k=\Im\sum_{u+v=k}3^u\overline{q_{6,u}}q_{2,v}.                 \tag{4.9}
\]
This agrees with C003 (3.9) and coordinator010's \(a_+\).
The negative-frequency symbol is its conjugate counterpart on the
circle. Our finite block and even-sector folding retain the negative
frequencies and the compact correction; no symbol-only inverse is used.

## 3. First failed comparison and the replacement

A direct diagonal comparison before removing the large source multiplier
is quantitatively useless. The discovery calculation first inserted the
rough constants \(12,15833,4.174\) and the heuristic leading coefficient
\(8/n\), obtaining at a cutoff 64

\[
          12(15833)(4.174)\frac8{64}=99130.413>1.                \tag{4.10}
\]

That \(8/n\) insertion was not a proved bound on \(m_n-1\), and this
heuristic number carries no theorem. It is preserved in
`parametrix_discovery_004.json`.

A rigorous version fails just as decisively. Formula (4.18), together
with \(m_n\to1\), gives \(|m_n-1|<24/(n-1)\). The limit follows at once
from (4.13)--(4.14). The unfactored transfer-remainder block with internal
orders \(|\ell|\ge64\) therefore has the sufficient norm upper bound
\[
 W_3(q_6)W_1(q_2)\frac{24}{63}
 <\frac{1586086608}{63000}=25175.9779\ldots .
\]
This rigorous upper estimate is far above the unit threshold of a
direct small-error comparison. It is a failed sufficient comparison,
not a lower bound on the actual error or a refutation of coercivity.
Its exact rational calculation is retained in `coarse_comparison_004.json`.
Increasing a radius or altering a source would not repair this estimate
on the specified operator.

The replacement first removes the full source symbol and only then
commutes the slowly varying transfer. It exploits a discrete
\(O(n^{-2})\) difference estimate, rather than estimating \(m_n-1\)
before cancelling the source factors.

Set \(F_u=3^u\overline{q_{6,u}}\) for \(|u|\le60\), zero otherwise,
and \(Q_v=q_{2,v}\) for \(|v|\le40\), zero otherwise. Define the
finite real Laurent sequence
\[
             A_k=\Im(F*Q)_k,\qquad |k|\le100.                   \tag{4.11}
\]
The rational Laurent sequence \(B_s\), \(|s|\le160\), has the exact
integer numerators and denominator \(10^{16}\) in the `b` and
`bDenominator` fields of `parametrix_discovery_004.json`. This is its
definition; the FFT used to choose it carries no inequality.
Let
\[
                        C=B*F.                               \tag{4.12}
\]

The exact interval check obtains the following strict upper bounds,
where \(\|\cdot\|_W\) is the sum of complex moduli:

| Quantity | Certified upper bound |
|---|---:|
| \(\|B\|_W\) | \(0.328304<0.33\) |
| \(\|C\|_W\) | \(22.330509<22.34\) |
| \(\|Q\|_W\) | \(3.423062<4.174\) |
| \(\sum_v |v||Q_v|\) | \(5.900278<5.91\) |
| \(\|B*A-\delta_0\|_W\) | \(3.513\,10^{-9}<4\,10^{-9}\) |

All sums here are finite exact interval computations. The omitted source
coefficients are paid separately, not assumed absent in the physical
operator. In particular these estimates do not borrow the coordinator's
binary64 contour-arithmetic model.

## 4. Analytic bounds for every omitted mode

This section supplies the analytic part of the certificate, including
the new discrete transfer estimate. The complete Bessel series and their
arithmetic implementation are also described in section 8.

Write \(x=z/2\), \(u=x^2\), and
\[
 H_n^\sim(z)=\frac{\pi x^n}{(n-1)!}H_n(z),\qquad
 S_n(u)=\sum_{j=0}^{n-1}\frac{(n-j-1)!}{(n-1)!}\frac{u^j}{j!}.
\]
For \(z=2,6\) and \(n\ge20\), the positive finite sum obeys
\[
 1\le S_n(u)\le \frac1{1-9/(n-1)}\le 19/10,\qquad
 S_n(9)\ge S_n(1).                                             \tag{4.13}
\]
Indeed its successive term ratio is \(u/[(j+1)(n-j-1)]\le9/(n-1)\)
where a next term exists. From the full \(J/Y\) series,
\[
 H_n^\sim(z)=-iS_n(u)+\epsilon_{z,n},\qquad
 |\Re\epsilon_{z,n}|,\ |\Im\epsilon_{z,n}|
 \le \varepsilon_n:=2(n+8)\frac{9^n}{n!(n-1)!}.                 \tag{4.14}
\]

For detail, the absolute regular series sum after extracting
\(x^{2n}/[n!(n-1)!]\) is at most \(e^{u/(n+1)}<2\).
The harmonic weights satisfy
\(H_j+H_{n+j}+2|\gamma|\le n+2j+2\); their weighted sum is at most
\((n+2+2u/(n+1))e^{u/(n+1)}\).
The logarithmic factor contributes at most \(4e^{u/(n+1)}\).
Together they are below \(2(n+8)\). The real normalized \(J\) part
is bounded by \(\pi e^{u/(n+1)}D_n<8D_n\), which is smaller still.
Thus (4.14) follows directly, including both components.

The sequence \(\varepsilon_n\) decreases for \(n\ge20\), since its
successive ratio is
\(9(n+9)/[(n+8)n(n+1)]<1\). The exact rational
\[
 \varepsilon=\varepsilon_{20}
   =\frac{56\,9^{20}}{20!\,19!}
   <2.301\,10^{-15}                                             \tag{4.15}
\]
is checked by the program. Thus \(|H_n^\sim(2)|>1-\varepsilon\),
and \(|H_n^\sim(z)|<2\).

The ratio \(m_n=H_n^\sim(6)/H_n^\sim(2)\) has
\[
 |m_n|<2,\quad
 \left|m_n-\frac{S_n(9)}{S_n(1)}\right|
 \le \frac{6\varepsilon}{1-\varepsilon}<10^{-12}
 \quad(n\ge20).                                                 \tag{4.16}
\]
To prove the second inequality subtract the two ratios: each
\(|\epsilon_{z,n}|\le2\varepsilon\), the real ratio of finite sums
lies in \([1,1.9]\), and the denominator has modulus at least
\(1-\varepsilon\). The numerator is at most
\(2\varepsilon(1+1.9)<6\varepsilon\).
Consequently, writing \(m_n=r_n+i s_n\),
\[
                r_n>0.99,\qquad |s_n|<10^{-12}\quad(n\ge20).
                                                               \tag{4.17}
\]
The exact check for \(0\le n<20\) gives \(|m_n|<12\); hence that
bound holds for every positive and negative integer.

The normalized Hankel recurrence is
\[
 H_{n+1}^\sim(z)=H_n^\sim(z)
       -\frac{z^2}{4n(n-1)}H_{n-1}^\sim(z).
\]
Subtract the two consecutive ratios at \(2,6\). For \(n\ge21\),
\[
 |m_{n+1}-m_n|
 \le \frac{|m_n|\,|H_{n-1}^\sim(2)|
               +9|H_{n-1}^\sim(6)|}
              {|H_{n+1}^\sim(2)|\,n(n-1)}
 <\frac{24}{n(n-1)}.                                           \tag{4.18}
\]
The numerator before its denominator bound is less than \(2\cdot2+9\cdot2=22\);
the program also checks \(22/(1-\varepsilon)<24\).
Thus, for \(\ell,j\ge128\),
\[
 |r_\ell-r_j|
       \le \frac{24|\ell-j|}{128\cdot127}.                      \tag{4.19}
\]
This telescoping estimate retains the full variable \(m_n\);
replacing it by its limit 1 is not part of the argument.

The same full series give
\[
 |q_{z,n}|\le \frac4z\frac{(z/2)^n}{(n-1)!}\quad(n\ge20).
                                                               \tag{4.20}
\]
For \(wz/2<c+1\), the two-sided tail after degree \(c\ge19\) satisfies
\[
 \tau(z,w,c):=
 \sum_{|n|>c}w^{|n|}|q_{z,n}|
 \le\frac8z\frac{(wz/2)^{c+1}}{c!}
                \frac1{1-wz/[2(c+1)]}.                         \tag{4.21}
\]
This is the geometric majorant of the positive factorial series,
including both signs. Finite interval sums plus this tail verify
\[
 W_1(q_2)<4.174,\quad W_3(q_6)<15833,\quad
 \tau_F:=\tau(6,3,60)<3.041\,10^{-24},\quad
 \tau_Q:=\tau(2,1,40)<5.026\,10^{-48}.                           \tag{4.22}
\]

Let \(\mathcal L_b\) denote (4.5) with only
\(|n-\ell|\le60\), \(|\ell-j|\le40\) retained. The exact \(m_\ell\)
is **not** truncated or replaced. Schur's inequality on the full
two-sided matrix, followed by restriction to the even sector, gives
\[
 \|\mathcal L-\mathcal L_b\|
 \le12\{\tau_F W_1(q_2)+W_3(q_6)\tau_Q\}
 =:\epsilon_b<1.523\,10^{-22}<10^{-20}.                          \tag{4.23}
\]
This single estimate pays all omitted source coefficients, all output
indices, and their cross products. It does not use a finite output
cutoff for the full operator.

## 5. High rows: exact factorization and commutator cost

We construct a left approximate inverse \(S\). For output rows
\(n\ge400\), in the orthonormal cosine sequence convention, set
\[
                 (S_{\rm hi}y)_n
          =\frac1{r_n}\sum_{s=-160}^{160} B_s y_{n-s}.            \tag{4.24}
\]
Every index \(n-s\) is at least 240. There is therefore no zero-mode
or negative-mode normalization ambiguity in (4.24).
Zero extension and the elementary convolution bound give
\[
                  \|S_{\rm hi}\|\le\|B\|_W/0.99.               \tag{4.25}
\]

We evaluate its error using two-sided Fourier coefficients of the input
\(h\). For positive rows \(t\), the source-truncated matrix is exactly
\[
 (\mathcal L_bh)_t
   =\Im\sum_\ell 3^{\ell-|\ell|}F_{t-\ell}m_\ell(Q*h)_\ell.
\]
For real even \(h\), the Fourier coefficients of \(h\) are real, so this
scalar imaginary-part notation is legitimate. Applying the real
coefficients \(B_s\) to rows \(t=n-s\ge240\) gives the exact identity
\[
 (B\mathcal L_b h)_n
  =\Im\sum_\ell3^{\ell-|\ell|}C_{n-\ell}m_\ell(Q*h)_\ell
       \qquad(n\ge400).                                       \tag{4.26}
\]

Now \({\rm supp}(C)\subset[-220,220]\) and
\({\rm supp}(Q)\subset[-40,40]\). Every nonzero term in (4.26) has
\(\ell\ge180\), and every input index \(j\) in it has \(j\ge140\).
Thus \(3^{\ell-|\ell|}=1\) **exactly**, and (4.17)--(4.19) apply
to all indices in this high-row calculation. There is no discarded
negative-\(\ell\) remainder: all such effects are already in the finite
block or in the paid source error (4.23).

Let \(R\) temporarily denote the diagonal multiplier by \(r_j\).
Commuting it through \(Q\), and using real \(B\), yields
\[
 B\mathcal L_bh
 = (B*A)Rh+\Im\{C[R,Q]h\}+\Re\{C\,{\rm diag}(s_\ell)\,Qh\}
 \quad\hbox{in rows }n\ge400.                                  \tag{4.27}
\]
Here \(Q,C\) mean their finite convolution operators; the displayed
identity is coefficientwise. Since \(\Im(C*Q)=B*A\), the first term
has precisely the source factor already checked in section 3.

The commutator matrix has the factor
\((r_\ell-r_j)Q_{\ell-j}\). Formula (4.19), convolution bounds, and
restriction to the allowed indices give
\[
 \|1_{\{n\ge400\}} C[R,Q]h\|_{\ell^2}
 \le \frac{24\|C\|_W}{128\cdot127}
            \left(\sum_v|v||Q_v|\right)\|h\|_{\ell^2}.
                                                               \tag{4.28}
\]
The same result follows directly from the row/column Schur sums, so
no commutation estimate for an unbounded diagonal is assumed.
The real diagonal has global norm below 12, and the imaginary term
uses only \(\ell\ge180\), where \(|s_\ell|<10^{-12}\).

When comparing the high positive Fourier errors with the even cosine
norm, a conservative factor \(\sqrt2\) is included. The input full
two-sided Fourier norm is the physical \(L^2\) norm; the positive
output error is multiplied by \(\sqrt2\) to produce the cosine norm.
Thus
\[
 \|S_{\rm hi}\mathcal L_b-1_{\{n\ge400\}}\|
 \le e_{\rm hi}:=\frac{\sqrt2}{0.99}
 \left[
   12\|B*A-\delta_0\|_W+
   \frac{24\|C\|_W\sum_v|v||Q_v|}{128\cdot127}
   +10^{-12}\|C\|_W\|Q\|_W
 \right]
 <0.277875<0.28.                                               \tag{4.29}
\]
The middle term before the factor \(\sqrt2/0.99\) is less than
0.194522. This is the actual replacement for the failed comparison
(4.10), not a small-radius outgoing-phase assumption.

## 6. Low rows: finite block with a paid Schur tail

In this section use \(\mathsf R\) for a finite real matrix, to distinguish
it from the temporary diagonal \(R\) in (4.27).
The exact rational matrix \(\mathsf R\) has 400 rows, indexed \(0,\ldots,399\),
and 581 columns, indexed \(0,\ldots,580\). Its integer numerators and
denominator \(10^{14}\) are the `inverse` and `denominator` fields of
`finite_block_004.json`. Define
\[
                  S_{\rm lo}=\mathsf R\,\Pi_{\le580}.            \tag{4.30}
\]

A finite Householder QR computation on rows \(0,\ldots,580\) and
columns \(0,\ldots,480\) supplied trial entries for \(\mathsf R\).
Its reported inverse norm is **not** used as an infinite-operator bound.
The exact rational entries are subsequently treated as arbitrary given
numbers and their multiplication error is checked from scratch.

The folded matrix of \(\mathcal L_b\) has bandwidth 100. Indeed a
nonzero \(L_{nj}\) requires \(|n-j|\le100\), while a nonzero
\(L_{n,-j}\) with \(n,j\ge0\) requires \(n+j\le100\).
Consequently \(S_{\rm lo}\mathcal L_b\) depends only on input columns
\(0,\ldots,680\). **All** input columns beyond 480 through 680 are
included in the check. They are not declared solved by the finite QR.
Input columns above 680 are identically zero in this product.

The integer-interval program evaluates the complete band of the
581 by 681 matrix in (4.7), with the exact \(m_\ell\), \(F\), and \(Q\).
It retains the \(\ell<0\) factor \(3^{2\ell}\), both \(j\) and \(-j\),
and the \(\sqrt2\) factors. It rounds each interval midpoint toward
zero to denominator \(10^{10}\), obtaining a rational matrix
\(\mathsf D\), and records a common entry error radius \(\rho\).
There are 111731 potentially nonzero entries, so
\[
       \|\Pi_{\le580}\mathcal L_b-\mathsf D\|_F
                   \le\sqrt{111731}\rho.                      \tag{4.31}
\]

All entries of \(\mathsf R\mathsf D-\Pi_{<400}\) are summed with exact
BigInt integer products, over all columns \(0,\ldots,680\).
The integer sums of squares and their denominators are exported in
`range_certificate_004.json`. They give
\[
 \begin{split}
 \|\mathsf R\|_F&<1.301454<1.31,\\
 \|\mathsf R\mathsf D-\Pi_{<400}\|_F&<0.001343868,\\
 \sqrt{111731}\rho&<3.343\,10^{-8},\\
 \|S_{\rm lo}\mathcal L_b-\Pi_{<400}\|
 &\le\|\mathsf R\mathsf D-\Pi_{<400}\|_F
      +\|\mathsf R\|_F\sqrt{111731}\rho\\
 &<0.001343912<0.002=:e_{\rm lo}^{\,\rm coarse}.
 \end{split}                                                   \tag{4.32}
\]

The discovery run reports an almost identical cross-column error
0.0013438679 for columns 481--680. This small but nonzero quantity is
explicitly paid. It is exactly the type of finite-section tail that
the two C003 QR inverse norms had left unpaid.

The finite portion is therefore exhaustive for \(S_{\rm lo}\mathcal L_b\).
The remaining full physical operator error is (4.23), not a claim that
the original operator has finite bandwidth.

## 7. Assembly, injectivity, and the actual RHS

Combine (4.24) and (4.30) into a bounded operator \(S\) whose output
rows are low \(0,\ldots,399\) and high \(400,\ldots\). Their outputs are
orthogonal. Their inputs may overlap; the safe norm bound is
\[
 \|S\|\le
 \sigma:=\sqrt{\|\mathsf R\|_F^2+(\|B\|_W/0.99)^2}
 <1.343039<1.36.                                               \tag{4.33}
\]
Likewise orthogonality of output rows gives
\[
 \|S\mathcal L-I\|
 \le \eta:=
 \sqrt{e_{\rm lo}^2+e_{\rm hi}^2}+\sigma\epsilon_b
 <0.277878<0.28.                                               \tag{4.34}
\]
The final exact interval run obtains
\[
                  \frac{\sigma}{1-\eta}
                  <1.859850<1.86<2.                          \tag{4.35}
\]

For every real even \(h\),
\((1-\eta)\|h\|\le\|S\mathcal Lh\|\le\sigma\|\mathcal Lh\|\).
This proves (4.1) directly. Equivalently,
\((S\mathcal L)^{-1}S\) is a bounded left inverse, with the first inverse
given by the convergent norm-geometric series. No right inverse,
surjectivity, Fredholm alternative, or kernel removal is presumed.
The estimate proves the kernel is zero and the range is closed.

Now use the actual C003 rational even vector \(w\), whose complete proof
and integer certificate are frozen:
\[
 \|w\|_2<1,\qquad |\langle w,f\rangle|>71,\qquad
 \|\mathcal L^*w\|_2<1/32,\qquad \|f\|_2<800.                   \tag{4.36}
\]
Those are actual original-plane estimates with both tails paid.
They are an explicit carrying author dependency, not agreement with
an unreconstructed external claim. The 003 proof is reread here and its
source/receipt are bound in the new reading ledger.

If \(\mathcal Lh=f\), the even part \(h_e\) satisfies the same equation.
By (4.1), \(\|h_e\|<1600\). By (4.36),
\[
            71<|\langle\mathcal L^*w,h_e\rangle|
                    <\|h_e\|/32,
\]
so \(\|h_e\|>2272\), a contradiction.

For a quantified range gap, put \(e=\|f-\mathcal Lh_e\|\).
Then
\[
 \|h_e\|\le2\|\mathcal Lh_e\|<1600+2e,\qquad
 71<e+\|h_e\|/32<50+\frac{17}{16}e,
\]
whence \(e>336/17\). Orthogonal parity decomposition makes the full
residual for any real \(h\) at least that of its even part.
This proves (4.2). The gap is in the stated desmoothed phase norm;
it is not silently converted into an unweighted trace or far-field norm.

### 7.1 An exact adjoint cokernel object, with paid infinite correction

The same certificate also supplies a concrete exact adjoint correction;
one need not stop at a small nonzero adjoint image. All operators in this
paragraph act on the real even Hilbert space. Define
\[
 G=(S\mathcal L)^{-1}S,\qquad
 v=w-G^*\mathcal L^*w
   =w-S^*\sum_{j=0}^{\infty}(I-\mathcal L^*S^*)^j\mathcal L^*w.
                                                               \tag{4.39}
\]
The inverse and the series are justified by (4.34), with geometric ratio
less than \(0.278\). This defines every coefficient of \(v\) from the
given exact \(w,S,\mathcal L\), rather than declaring a finite residual
vector to be an exact cokernel vector.

Since \(G\mathcal L=I\),
\[
 \mathcal L^*v=\mathcal L^*w-(G\mathcal L)^*\mathcal L^*w=0.
\]
The complete correction has norm
\[
 \|v-w\|_2\le\|G\|\|\mathcal L^*w\|_2
             <1.86/32=93/1600.
                                                               \tag{4.40}
\]
If the sum in (4.39) is stopped at \(j=J\), its omitted tail is bounded
by
\[
       \frac{\|S\|\eta^{J+1}}{1-\eta}\|\mathcal L^*w\|
         <\frac{1.86}{32}(0.278)^{J+1}.                         \tag{4.41}
\]
Thus this is an executable convergent exact-adjoint construction with
an explicit all-order error, not an existence assertion inferred merely
from index or winding.

Finite evaluation of this series also has a tail rule. The adjoint
\(S^*\) sends a vector supported through degree \(M\) to one supported
through \(\max(580,M+160)\): its low part is the transpose of the finite
matrix, and its high part is finite convolution after diagonal division.
For any finite even vector \(c\) supported through \(M'\), the C003
weighted row/column estimate gives
\[
 \|1_{\{|n|>M'+D\}}\mathcal L^*c\|_2
 \le12W_6(q_6)W_2(q_2)2^{-D}\|c\|_2
 <1.8\,10^{11}2^{-D}\|c\|_2.
\]
Thus every finite-stage application in (4.39) can be enclosed by the
same integer source arithmetic and this tail rule. Choose \(D\) for
the desired application error; accumulated iteration errors are bounded
by the norm ratio \(0.278\), and (4.41) pays the final series tail.
No finite computed vector is claimed to equal the infinite \(v\).

C003 gives \(\langle w,f\rangle<-71\). Equations (4.36) and (4.40) yield
\[
 \langle v,f\rangle
 \le \langle w,f\rangle+\|v-w\|\|f\|
 <-71+\frac{1.86}{32}\,800=-24.5,\qquad
 \|v\|<1693/1600.                                               \tag{4.42}
\]
In particular \(v\ne0\), and its actual pairing has a paid sign and
strict margin. Cauchy--Schwarz against this exact \(v\) strengthens (4.2):
\[
 \boxed{\quad
 \inf_{h\ {\rm real}}\|f-\mathcal Lh\|_2
       \ge \frac{39200}{1693}>23.15 .
 \quad}                                                        \tag{4.43}
\]
The same parity argument handles arbitrary real \(h\).
This is a byproduct of the same fixed-seed left inverse, not a second
physical mechanism or a new source family. It inherits exactly the
same author-proof and nonauthor-review boundary.

## 8. Arithmetic, exact inputs, and reproduction

The carrying run uses only Node's built-in BigInt arithmetic and file
reading. No unavailable numerical package was retried or installed.
`interval_core_004.cjs` is a new copy of the elementary-constant,
full-series and normalized-recurrence portion of the frozen C003
interval code, with the finite maximum order increased to 800 and with
its C003 output-producing main program removed. Importing it writes no
003 file. Its finite maximum is only for evaluating the finite block;
the all-order proof is section 4.

For completeness the series used at integer \(n\ge0\) are
\[
 J_n(z)=\sum_{j\ge0}\frac{(-1)^j x^{n+2j}}{j!(n+j)!},
\]
\[
 Y_n(z)=\frac{2\log x}{\pi}J_n(z)
 -\frac1\pi\sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}x^{2j-n}
 -\frac1\pi\sum_{j\ge0}
       \frac{(-1)^j(H_j+H_{n+j}-2\gamma)x^{n+2j}}{j!(n+j)!}.
                                                               \tag{4.37}
\]
The finite negative-power sum is empty at zero. These are the full
standard series already sourced and derived in C003, not asymptotic
replacements. The recurrence in section 4 follows from
\(H_{n+1}(z)=2nH_n(z)/z-H_{n-1}(z)\) by direct normalization.

The fixed-point interval scale is \(10^{80}\). Signed floor/ceiling
integer division gives outward multiplication/division; division
through zero throws. Integer square root supplies outward norm bounds.
All numbers used as upper bounds are computed this way. Reported
intervals for expressions containing a positive error bound enclose
that **bound expression**, not the unknown exact norm from below.
In particular point intervals for sums of upper endpoints are still
only upper bounds for the underlying quantity.

The elementary constants and series truncations are enclosed as follows:

* \(\pi=16\arctan(1/5)-4\arctan(1/239)\), 160 terms and the alternating
  next-term bound. The tangent identity and angle ranges fix the branch.
* \(\log((q+1)/(q-1))=2\sum_{j\ge0}[(2j+1)q^{2j+1}]^{-1}\),
  160 terms with its positive geometric tail, at \(q=3,2\).
* Euler's constant is enclosed by
  \(H_{1024}-10\log2-1/2048+\sum_{j=1}^6 B_{2j}/(2j\,1024^{2j})\),
  with error \(691/(32760\,1024^{12})\).
  Euler--Maclaurin applied to \(1/x\) on \([1024,M]\), followed by
  \(M\to\infty\), bounds its periodic Bernoulli remainder by
  \(\sup|B_{12}(x)|/(12\,1024^{12})\).
  The absolutely convergent Fourier series of the even Bernoulli
  polynomial gives \(\sup|B_{12}(x)|\le|B_{12}|=691/2730\):
  repeated integration by parts gives the Fourier coefficients, whose
  absolute sum is attained at zero. This proves the stated bound.
* Terms 0--100 of \(J_n,Y_0,Y_1\) are retained. For the first omitted
  \(J_n\) term the remaining ratios are bounded by
  \(u/[102(n+102)]\); its geometric tail is included. For the harmonic
  series, the factor is bounded by a linear function of the index,
  so the code includes both the geometric series and its first moment.
  The real normalized part is computed from \(J_n\); higher imaginary
  parts use the exact normalized recurrence. Every retained \(m_\ell\)
  is therefore an interval for the actual outgoing Hankel ratio.

The 400 by 581 rational matrix and the degree-160 rational Laurent
sequence are complete fixed inputs, not existential objects. They were
chosen by floating discovery, then checked with exact arithmetic;
the correctness of the QR or FFT is unnecessary for the certificate.

Reproduce the carrying new check with:

```text
node results/R014_C/range_certificate_004.cjs
```

It reads only the two 004 coefficient JSON files and the 004 interval
module, writes `range_certificate_004.json`, and fails its exit status
if any predicate fails. The complete final raw return is
`range_certificate_final_run_004.log`. To preserve this frozen stage
during an audit, run copies in a separate authorized audit directory.
Do not rerun an output-producing C003 main program in this author
directory merely to inspect its old result.

The discovery sources and returns are also retained:
`parametrix_discovery_004.cjs/.json`,
`finite_block_004.cjs/.json`, and `finite_block_run_004.log`.
`operator_004.cjs` is a new larger-order floating diagnostic module,
not a carrying arithmetic oracle. No radius or shape sweep was performed.

## 9. Scope, first unpaid line, and next decision

The first unpaid line from C003, its equation (3.22), is now discharged
by the author proof and executable certificate above. No unproved
estimate remains inside this stated linear coercivity/range argument,
subject to the explicit C003 author dependency (4.36).
The complete chain still awaits fresh nonauthor reconstruction.
The coordinator's ongoing review is not pre-recorded as acceptance.

The precise first **unsupported next implication** toward an original
nonlinear claim would be
\[
 \text{the full Newton equation is unsolvable at this nonroot disk pair}
 \ \Longrightarrow\
 \text{no nonlinear original-plane counterpair is reachable}.
                                                               \tag{4.38}
\]
No proof or assertion of (4.38) is made. Even a local nonlinear exclusion
would need an appropriately controlled nonlinear residual estimate and
the right topology; the phase norm in (4.2) cannot be applied to an
arbitrary nonlinear remainder by an unbounded \(P^{-1}\).

All annular modes remain in the Hankel transfer. No annular determinant
or resonance kernel is divided out. Both disk fields, and their Euler
derivatives, are physical outgoing fields for the original plane.
There is no additional incoming wave, adjustable endpoint density,
hidden-fluid field, hole, disconnected torus, or relocated singular
source. The base disks are complete separated smooth Jordan materials,
but they still have unequal actual fields and are not a same-data pair.

No nonlinear update is taken. Thus no new common full far field, complete
two-wall zero field, smooth limiting pair, positive material difference,
or new endpoint source-placement certificate is obtained. On a later
nonconstant graph the tangential \(tT_s\) and the exact conversion
\(a_--a_+=-r-\mathcal B(g\Lambda T+tT_s)\) remain necessary.
The scalar optical compatibility supplies no substitute for these costs.

**Single keep/drop decision: DROP the exact \(2/6\) full Newton launch.**
Retain this author certificate as the evidence for that decision; no
general N2/X2/X0/M, nonlinear no-go, U, B, or N is claimed.
Overall verdict remains **CHECKPOINT**, research grade **D**.
This finite C004 completion does not end R014 or reset its clock.

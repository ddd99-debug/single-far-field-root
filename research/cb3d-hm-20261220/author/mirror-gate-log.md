# A logarithmic scale for the full affine observation budget

HM author strengthening. Use gate.md, gate-power.md, gate-tail.md §1, gate-transfer.md, and the all-radii law of mirror-ball-law.md. For the physical reduction this proof references the numbered estimates of mirror-gate-price.md §§4–8 and gives the changes in all their costs. Sections 2–3 of that file, which used polynomially many Legendre rows, are unnecessary here.

## 1. The price

For every fixed allowed outer radius $b$ and fixed global budget (G2), there is a constant $C_*>0$ such that for all sufficiently small $a$
$$
     \min\big(\mathcal R_\eta(U+V_h),\mathcal F(U+V_h)\big)
       \ \ge\ \exp\!\left[-\exp\left((\log(1/a))^{C_*}\right)\right].
                                                               \tag{Z1}
$$
This applies to the full real velocity and any phase as in gate.md. The conclusion for a fixed negative-order bound on $h$ alone follows by the same product estimate as in that file. The exponent $C_*$ is allowed to depend on the fixed data and budget. This is stronger than (G4) and (K1). No claim of optimality is made.

The key is that in the belt test the polynomial multiplying either incident exponential has degree bounded independently of the growing order $J$. We exploit this fact to obtain an inverse cost of $\exp(C J\log(J+2))$ for the angular comparison.

## 2. A quantitative angular lemma

Use $Q,Q^\sharp,q_l$ from (B2) in mirror-ball-law.md, at any fixed $b>0$. Let
$$
     f(t)=A_1(t)Q(t)+A_2(t)Q^\sharp(t)
                +A_3(t)e^{ibt}+A_4(t)e^{-ibt}+A_5(t).
$$
The degrees of all five polynomials are at most $N$, and those of $A_3,A_4$ are at most a **fixed** integer $K\ge0$. Then
$$
   \max_{1\le j\le4}\|A_j\|_{\rm coeff}
      \le \exp(C_{b,K}N\log(N+2))\,\|f\|_{L^\infty[-1,1]},
                 \qquad N\ge\max(2,K).                          \tag{Z2}
$$
The coefficient norm is the maximum monomial coefficient modulus. We give a proof working with Legendre rows of indices between $L$ and $2L$, with $L=\lceil H N\rceil$ for a sufficiently large **fixed** $H$. The steps are uniform in all large $N$. Constants in the proof may depend on $b,K$.

### 2.1. Exact shift and formal columns

Write $h_l=h_l^{(1)}(b)$ and $j_l=j_l(b)$, and put
$$
  a(l)=\frac{2l+1}{b},\qquad r_l=\frac{h_{l-1}}{h_l},\qquad
            y_l=\frac{j_{l+1}}{j_l}.
$$
In this section $a(l)$ denotes the order recurrence coefficient only. For large $l$, both ratios are $O(1/l)$. The first estimate is (B5). For the second, the regular radial expansion gives
$$
       j_l=\frac{b^l}{(2l+1)!!}
        \sum_{n=0}^\infty
          \frac{(-b^2/2)^n}{n!\prod_{j=1}^n(2l+2j+1)}
        =\frac{b^l}{(2l+1)!!}(1+O(1/l)).
$$
By the order recurrences and the radial Wronskian,
$$
 r_l=\frac1{a(l-1)-r_{l-1}},\qquad
 y_l=\frac1{a(l+1)-y_{l+1}},\qquad
               \frac{j_l}{q_l}
                 =\frac1{a(l)-y_l-r_l}.                         \tag{Z3}
$$
For the last identity use $j_lh_l'-j_l'h_l=i/b^2$ and $q_l=-i/(b^2 h_l)$.

Write $X(l),Y(l)$ for the complete formal expansions at infinity of $r_l,y_l$. They are obtained by iterating the first and second rules from zero, with errors gaining two powers per step as in (B6). Both series have real coefficients. In particular conjugation of $r_l$ has the same formal expansion. We use the transcendence of $X$ and the nonproportional shift forms (B8) proved in mirror-ball-law.md §§2–3.

Let $[g]_l$ denote a Legendre coefficient, and $w_l=[Q]_l=(2l+1)i^l q_l$. Multiplication by $t$ sends a row to the sum of its preceding row times $l/(2l-1)$ and its next row times $(l+1)/(2l+3)$. After division of each row by $w_l$ and multiplication of this operation by $ib/L$, the resulting formal operation in $z=l/L$ is
$$
 \begin{aligned}
  \mathcal A F(z)&=\alpha(z)F(z-1/L)+\beta(z)F(z+1/L),\\
 \alpha(z)&=\frac{b}{L}\frac{l}{2l+1}\big(a(l-1)-X(l-1)\big),\\
 \beta(z)&=-\frac{b}{L}\frac{l+1}{2l+1}X(l+1).
 \end{aligned}                                                   \tag{Z4}
$$
Indeed $q_{l-1}/q_l=h_l/h_{l-1}=a(l-1)-r_{l-1}$ and $q_{l+1}/q_l=r_{l+1}$. Thus $\alpha=z+O(1)$ and $\beta=O(z^{-1})$ at infinity. Define formal Laurent series
$$
 \begin{aligned}
  T_0&=1,\qquad S_0=\frac{2L/b}{a(l)-Y(l)-X(l)},\\
  T_d&=\mathcal A^d T_0,\qquad S_d=\mathcal A^d S_0 .
 \end{aligned}
$$
Their top terms are $z^d$ and $z^{d-1}$. They are the respective expansions of
$$
  (ib/L)^d [t^d Q]_l/w_l,\qquad
      (2L/b)(ib/L)^d [t^d e^{ibt}]_l/w_l .
$$
For the conjugate columns use the same formal series, replacing $i$ in the normalizations by $-i$ and using denominator $\bar w_l$. Upon returning to $w_l$ the extra factor is $(-1)^l\bar q_l/q_l$. The latter ratio after the sign is one to all orders by (B5). We give the required uniform estimates for these operations next.

### 2.2. Uniform approximation on the long block

We use $[F]_{\ge -N}$ for the finite Laurent terms of exponent at least $-N$. Given any fixed $B>0$, we can choose $H$ large enough so that for $L\le l\le 2L$ all the normalized columns in §2.1 with $0\le d\le N$ differ from $[T_d]_{\ge-N}$ or $[S_d]_{\ge-N}$ at $z=l/L$ by at most $e^{-BN}$. The same holds for the conjugate columns, including replacement of $\bar q_l/q_l$ by one. Only the parity sign is retained.

Here are the bounds proving this statement. Fix $0<\rho<1/8$, to be made sufficiently small. Replace $X,Y$ in (Z4) and in $S_0$ by $4N$ iterations of (Z3) from zero. The iterates are rational functions of their starting argument. For $|z|\ge\rho$, every argument needed in their evaluation, including the at most $N+1$ outer shifts in (Z4), has modulus at least $L|z|/2$ if $H$ is large compared with $1/\rho$. Induction from zero bounds either iterate by $C/(L|z|)$ and gives denominators of size at least $cL|z|$. This proves holomorphy there. On integer rows $L\le l\le2L$ and their needed shifts, the true ratios differ from the iterates by at most $(C/L)^{8N}$ for large $N$. Indeed at the terminal argument the true ratio is $O(1/L)$, and each step back to the starting argument gains a factor $C/L^2$. The same estimates apply to the conjugates. Also $|\bar q_l/q_l-1|\le\exp(-c L\log L)$ there by (B5) and the factorial estimate used in its proof. On these rows each of the two weights of (Z4) is bounded by a constant. Expanding the at most $2^N$ paths and telescoping differences therefore costs only $C^N$ in passing from the actual normalized columns to the finite-iterate columns.

The rational-iterate Laurent coefficients agree exactly with the required formal terms through exponent $-N$. The ratio error formally starts at exponent at most $-8N-1$, and shifts preserve that upper exponent. To check the full product, in any path with at most $N$ weights a discrepancy in one of them leaves at most $N-1$ other factors of top degree one. An initial-ratio discrepancy can likewise rise by at most $N$ powers.

On $|z|=\rho$ the approximate columns are bounded by $(C_0\rho)^d$ for $T_d$ and $C_0\rho^{-1}(C_0\rho)^d$ for $S_d$. Indeed at all shifted arguments the two weights have sum of moduli at most $C_0\rho$, and the initial plane ratio costs at most $C_0/\rho$. Here $C_0$ is independent of $\rho$ and large $H$. Use the Laurent coefficient formula there to bound the discarded tail for $1\le z\le2$ by $C_0\rho^N/(1-\rho)$ when $C_0\rho<1$. Choose $\rho$ sufficiently small depending on $B$ and then $H$ sufficiently large. Together with the integer estimates this proves the uniform assertion.

We also need bounds on the retained coefficients independent of the large choice of $H$. The same estimates on $|z|=1$ give every coefficient of $T_d,S_d$ down to exponent $-N$ a bound $C_1^{d+1}$. On $|z|=1/2$ the two individual weights are bounded by $C_1$, hence their coefficients at $z^{-j}$ down to $j=N$ are bounded by $C_1\,2^{-j}$. These statements use the finite iterates where the indicated coefficients agree exactly. In particular they require no convergence of the infinite formal ratio $X$.

### 2.3. Inverting the polynomial part

Let $\Pi_+$ retain the nonnegative Laurent powers, $P_d=\Pi_+ T_d$, and $\mathcal A_+F=\Pi_+\mathcal AF$ on polynomials. The $P_d$ are monic of degree $d$. For $d<N$,
$$
       P_{d+1}=\mathcal A_+P_d+\tau_d P_0,\qquad
       \tau_d=[z^{-1}]T_d,\qquad |\tau_d|\le C_1^{d+1}.           \tag{Z5}
$$
In fact only the leading $z$ in $\alpha$ can move a negative term into the polynomial part, and translation preserves the coefficient of $z^{-1}$ of a strictly negative series. Moreover
$$
             E_m=\mathcal A_+ z^m-z^{m+1}
$$
has degree at most $m$ and coefficient-sum norm bounded by a constant independent of $m<N$. This follows from the summable coefficient bounds for the weights in §2.2 and the norm $(1+1/L)^m\le e$ of the translated monomial.

For a polynomial $P=\sum c_d P_d$ use the norm $\sum D^d |c_d|$ with a fixed $D>C_1+1$. Equation (Z5) shows that $\mathcal A_+$ costs a bounded factor on degrees below $N$ in this norm. The norm of $z^m$ is at most $C_2^m$ for $m\le N$, by induction using
$$
                       z^{m+1}=\mathcal A_+z^m-E_m.
$$
Indeed the norm of the last term is bounded by its monomial coefficient-sum norm times the largest preceding bound. Consequently the inverse triangular coefficient map from ordinary polynomials to the $P_d$ basis costs at most $\exp(C_3 N)$ in coefficient-sum norms. The constants here are independent of the eventual large choice of $H$. Controlling this triangular inverse is needed even when all entries have individual exponential bounds.

### 2.4. The fixed remaining rows

At $L=1$ the finite family of formal series
$$
           T_d\ (0\le d<K),\qquad S_d\ (0\le d\le K)              \tag{Z6}
$$
is linearly independent over the constants. Here $L=1$ is a formal rescaling only. Indeed a formal relation says that the actual Legendre coefficients of $A(t)Q(t)+B(t)e^{ibt}$ divided by $w_l$ are $O_M(l^{-M})$ for all $M$. This follows by the ordinary fixed-order asymptotic expansions in §2.1. For the plane term a rational difference operator using three shifts suffices to annihilate its rows after factoring $i^l$, because the shifted rows are rational combinations of $j_l,j_{l-1}$. Take a nontrivial rational dependence of their two-component coefficient vectors. When applied to the full relation, the error divided by $q_l$ remains smaller than every power, since each fixed shift ratio grows only polynomially. The resulting pressure terms divided by $q_l$ have Laurent expansion
$$
                    \sum_r \frac{F_r(l)}{H_r(l,X(l))}
$$
with rational $F_r$ and the shift forms (B8). All these $F_r$ must vanish, by transcendence and distinct denominators. If $A\ne0$, its highest shift remains nonzero after applying the highest shift of the difference operator, exactly as in (B10). This is impossible. With $A=0$, distinct leading exponents $d-1$ separate the plane columns. This also handles $K=0$.

There is consequently a fixed finite set of Laurent rows in $[-m_0,K-1]$ giving a left inverse on (Z6), since the finite number of columns is independent in the infinite coefficient matrix. At general $L$ the series $T_d$ is $L^{-d} T_{d,1}(Lz)$ and $S_d=L^{1-d}S_{d,1}(Lz)$, where subscript $1$ denotes the $L=1$ series. Thus these same rows give an inverse at cost at most $C L^{C_K}$ by diagonal rescaling. The constants can depend on $b,K$. This step is where the fixed degree of the plane multipliers enters.

### 2.5. From integer rows to (Z2)

For the two positive-phase columns let
$$
 u_d=[t^d]A_1\,(L/(ib))^d,\qquad
 v_d=[t^d]A_3\,\frac{b}{2L}(L/(ib))^d .
$$
For the conjugate pair use $\tilde u_d,\tilde v_d$ defined with $A_2,A_4$ and $-i$ instead. Let $\mathcal M$ be the sum of moduli of these normalized coefficients. Write
$$
       R=\sum_{d\le N} u_d T_d+\sum_{d\le K} v_d S_d,\qquad
       \widetilde R=\sum_{d\le N} \tilde u_d T_d+
                           \sum_{d\le K} \tilde v_d S_d .
$$
For $l$ between $L$ and $2L$ the polynomial $A_5$ contributes nothing. By §2.2 the Laurent polynomial $[R+(-1)^l\widetilde R]_{\ge-N}$ at $z=l/L$ has modulus at most
$$
       E=\exp(C_H N\log(N+2))\,\|f\|_\infty+e^{-BN}\mathcal M .    \tag{Z7}
$$
Here and below the freely chosen accuracy exponent $B$ can be enlarged by a fixed amount to absorb harmless prefactors. The first term follows by Legendre orthogonality and $1/|w_l|\le\exp(C L\log(L+2))$.

For each parity take $2N+1$ rows with nodes in $[1,2]$ spaced by at least $1/(4N)$, possible for $H$ sufficiently large. Multiplication by $z^N$ gives degree at most $2N$. Lagrange interpolation bounds every coefficient by $\exp(C_4N)E$, with $C_4$ independent of $H$. Indeed the denominator product at node $j$ in increasing order starting at zero is at least $(4N)^{-2N}j!(2N-j)!$, and the coefficient-sum norm of the numerator is at most $3^{2N}$. Adding and subtracting the two results gives the same bounds separately for $R$ and $\widetilde R$, down to order $-N$.

Apply §2.3 to the polynomial part of $R$. Since the plane terms have degree at most $K-1$, the coefficients $u_d$ for $d\ge K$ appear unchanged as its coefficients in the $P_d$ basis. They are bounded by $\exp(C_5 N)E$. Subtract those columns also on the finitely many rows in §2.4, taking $N\ge m_0$. Their individual Laurent entries are bounded by $C_1^{d+1}$ by §2.2. The finite inverse in §2.4 bounds all remaining $u_d,v_d$ by $C L^{C_K}\exp(C_6 N)E$. The same applies to the tilded coefficients. We have obtained
$$
                \mathcal M\le C L^{C_K}\exp(C_7 N)E
$$
with $C_7$ independent of $B$ and $H$. Choose $B>C_7+2$ first and then fix $H$ as required in §2.2. The last term of (Z7) can now be absorbed for large $N$. Reversing the coefficient normalization costs at most a fixed multiple of $L$ for large $L$. This proves (Z2). The finitely many smaller $N$ follow by (B3) and finite dimensionality, or by padding the degree bound to one sufficiently large fixed order.

## 3. Applying the lemma to the true gate

We give the changes to mirror-gate-price.md §§4–8 explicitly. All the following constants except the chosen scale constant $B_0$ can be taken independent of how large that constant is, once $a$ is sufficiently small depending on it. In particular the angular lemma constants are chosen before this scale, using just $b$ and the fixed pressure-jet degree from (K6).

Write
$$
      A=\log(1/a),\quad T=B_0\log A,\quad d=e^{-T}=A^{-B_0},
      \qquad J=\left\lceil(P+5)\frac A T\right\rceil .             \tag{Z8}
$$
Here $B_0$ is a large fixed constant. The fixed polynomial volume exponent $P$ in (K8) can be chosen using only $d\ge a$, as in that proof. Take $C_*=3B_0$. Then the contrary measurement bound in (Z1) is exactly $\exp[-\exp(\exp(3T))]$ as used in (K7). The same real Cauchy continuation, free-annulus recovery and far-field alternative therefore give (K7). The planar chain length is $O(d^{-2})=O(A^{2B_0})$. The remaining negative log is at least
$$
                      \exp(A^{9B_0/4}-C A^{2B_0}),
$$
which dominates every fixed power of $1/a$ for $B_0>1$. The remote normal chains have length $O(A)$. Thus both the plane jumps of the negative-side reconstruction and the remote collar errors are negligible to every power. The finite multipole reconstruction (K8) works unchanged because $JT\ge(P+5)A$ and $J=o(A)$. The same holds for the trace estimate (K9) with a fixed derivative order $m$.

For the remainder we use repeatedly the following precise choice of constants. Given any finite set of fixed costs $\exp(C J\log(J+2))$ and any $\varepsilon>0$, their product is at most $a^{-\varepsilon}$ for all sufficiently small $a$ if $B_0$ is sufficiently large, because
$$
                  \frac{J\log(J+2)}{A}\ \longrightarrow\
                                  \frac{P+5}{B_0}.
$$
All propagation powers and all costs below are fixed independently of $B_0$. We describe the absorptions in order so that the exponents of smallness can also be chosen independently of it.

First the normalized field $Y_a$ of (K8) has each of the fixed required derivative bounds off the origin at most $\exp(C J\log(J+2))$. On the fixed belt take the value and first derivative losses at most $a^{-1/8}$. The $O(a)$ pressure comparison (K6) and displacement of the completed sphere still give (K10), with right side $Ca^{1/2}\|\varphi\|_{C^m}$ as written there. If necessary make the $C^1$ loss smaller, at most $a^{-1/(8m+24)}$, before the mollification at radius $a^{1/(4m+12)}$. This gives (K11) with a fixed positive $\kappa$. The collar test uses the full actual real trace condition throughout.

In the two tests of (K12) the multipliers of $e^{-ibt},e^{ibt}$ are differences or individual values of the fixed pressure corrections times $\lambda_a$. They have bounded degree $K$ independently of $J$. All other polynomial degrees are at most $N=J+K+2$. On a fixed complex disk the cost of the coefficient bounds for the tests is $\exp(C J\log(J+2))$. The fixed-power continuation from the belt interval to $[-1,1]$ therefore gives a fixed positive power of $a$ by the preceding choice, making its disk loss smaller than half the propagated exponent. Use (Z2) in place of (K2). Its cost is again $\exp(C J\log(J+2))$, which can consume less than half of the remaining exponent. This proves (K12) at the scale (Z8), with a fixed positive exponent.

The constant-trace step in §8 of mirror-gate-price.md still works. The factors $\rho^{2J+1}$ on the fixed belt, the polynomial coefficient sizes on a fixed complex disk, and the $J!$ from the selected coefficient at $3J+1$ each cost at most $\exp(CJ\log(J+2))$. The intervening continuation uses a fixed positive power. Thus the full multipole trace on the belt is smaller than a fixed positive power of $a$. The inverse division per character, multiplication by $\rho^{2J+1}$ and ordinary polynomial interpolation cost no more than the same type of factor.

One further sharpening is necessary. The cofactor estimate for the triangular harmonic system in (K13) would cost too much. We prove the needed bound directly. For character $j$, $m=|j|$, after the indicated division and before multiplication by $\rho^{2J+1}$ the $l$th Laurent column has top exponent $l-m$. Its diagonal multiplier $d_l$ has modulus and reciprocal bounded by $\exp(CJ\log(J+2))$ as shown there. Divide each column by its own $d_l$. A coefficient $p$ powers below that top exponent is now bounded by
$$
                       (C(J+1))^{C p}\qquad (p\ge1).             \tag{Z9}
$$
Indeed the coefficient at decrement $r$ in the outgoing Hankel polynomial is bounded by $(2J+2)^{2r}$ by its factorial formula. In the derivative Legendre polynomial at argument $\rho/(2b)$ the ratio at decrement $2n$ to the leading term is in modulus
$$
  \frac{(2l-2n)!}{(2l)!}
  \frac{l!}{(l-n)!}
  \frac{(l-m)!}{(l-2n-m)!}
  \frac{(2b)^{2n}}{n!},
$$
for $2n\le l-m$. This costs at most $(C(J+1))^{3n}$. Summing over $r+2n=p$ proves (Z9). Keep rows of degrees $0,\ldots,J-m$. In the finite inverse of the resulting unit triangular matrix each term crossing $p$ places is a product along a strictly monotone path. Its bounds in (Z9) multiply to the same power for the total decrement $p$, and there are at most $2^p$ paths. Thus the inverse norm, also after reinstating the diagonal and summing over characters, costs only $\exp(CJ\log(J+2))$. This yields (K13) with some fixed positive exponent $\kappa_4$.

All the losses just listed are finite in number. At each fixed-power continuation one may reserve half the exponent left after that continuation, and divide the remaining half among the finitely many subsequent exponential-in-$J\log J$ costs before the next continuation. The resulting finite list of requirements is met by one large $B_0$ in (Z8). In particular we also reserve sufficiently small loss for the next step.

Since (K13) forces $L_a=1$ eventually in the normalization of (K8), the incident coefficient is one. The multipole tends to zero on each fixed compact patch off the origin together with every required fixed derivative. To make clear that the choice of $B_0$ works even as the patch approaches the pole, the explicit mode bound on any fixed such patch is of the form
$$
        C_{\rm patch,m}\,C_{\rm patch}^{J}
                     \exp(C J\log(J+2))
$$
for fixed derivative order $m$, with the coefficient $C$ of $J\log J$ absolute for the finitely many required derivative orders. This follows from the factorial formulas, since inverse distances in the differentiated kernel cost at most a fixed power depending linearly on $J$, and harmonic derivatives at a fixed order cost polynomial factors in $J$. For each fixed patch $C_{\rm patch}^J=a^{-o(1)}$. Choose the universal log-factor loss smaller than $\kappa_4/2$. With a single convergent subsequence of the bounded pressure coefficients of (K6), the distributional test (K10) on every remote patch yields
$$
                 \Im\big(\bar p(Q+\partial_\nu u_f)\big)=0
                               \quad\text{off the pole}.
$$
This is excluded by (B1). It proves (Z1).

The price is for the true affine comparison in the shrinking family. No finite-order model is substituted for the pressure of the original body. The finite correction in (K6) is justified by the true optical estimate and source expansion, and the order in (K8) tends to infinity.

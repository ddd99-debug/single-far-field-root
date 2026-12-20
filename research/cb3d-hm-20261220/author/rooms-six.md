# Six concentric sources. A certified pole fit and two obstructions

HM author proof, computer assisted. This treats one choice of six carriers and a small box of pole data. It is a higher-order test of actual complex zero traces. The fourth-order reduced system really does have an exact zero there. We show why two further necessary conditions fail, and quantify the change of sign caused by keeping the order-three density.

## 1. Setting and results

Use (F1)–(F3), (F5) of [rooms-rings.md](rooms-rings.md), replacing the five radii by the ordered tuple
\[
  (c_1,\ldots,c_6)=(185,211,237,263,289,315)/25 .
\]
In particular $p=e^{iz}$ with coefficient one, the kernel is $e^{i|X-Y|}/|X-Y|$, $Y=(0,c\sin\psi,c\cos\psi)$, and the angular measure is $d\psi/(2\pi)$. The densities may be arbitrary complex periodic distributions invariant under $\psi\mapsto-\psi$ ($J$ symmetry). The four equations (F3) are the vanishing of $F=U|_{x=0}$ and $\partial_r F$ at $r=7,13$ for all angles. They are (S2) in the main calculation. Write
\[
 I=\frac1{4\pi}\int_{S^2}|A|^2-\Im A(e_z),\qquad
 G=\frac1{2\pi}\int_{r<7}(|\nabla F|^2-|F|^2)
\]
using the two-dimensional area element in $G$, with $A$ the scattered amplitude in the convention $e^{iR}A(\omega)/R$.

Seek two local smooth real zero graphs $x=f(y,z),g(y,z)$ about the axis $y=z=0$. Write $X=(f(0),g(0),f_z(0),g_z(0))$, with all slopes taken in the positive $z$ direction. Let $B_\epsilon$ be the closed maximum-norm box with radius $\epsilon$ about the following exact decimal center:
\[
 X_*=(2.979860925495554,\ 14.926710525160857,\
       0.051044672936148915,\ 0.5050519002046004).
\]

**Theorem.** Impose (F3). Then the following assertions hold.

1. The four real reduced pole equations $R_{11}=R_{22}=0$ defined below have exactly one root in $B_{10^{-11}}$. The equations impose selected Taylor coefficients and do not require all fourth-order terms.
2. No such pair of local zero graphs exists for any $X\in B_{10^{-6}}$. The first entry of the next residual $R_{32}$ is greater than $10^{-3}$ throughout that box.
3. Independently of this next residual, force just the density modes through $|m|=3$ by the recurrence below, for any $X\in B_{10^{-8}}$. Even if the tests $R_{11}=R_{22}=0$ are dropped, one has
\[
                      I+G>100-10^{-18}.                      \tag{T1}
\]
All higher modes can vary subject only to the indicated symmetry and (F3). On retaining just the modes through $|m|=2$ of that reconstruction, there are smooth densities obeying (F3) and that shorter prescription for which $I+G<-1+2\cdot10^{-6}$. This also applies at the exact reduced root.

Part 2 uses neither a hidden-wall sign nor an optical theorem. Part 3 tests the cost of the forced density before demanding the higher wall equations. For a physical sound-soft wall enclosing all carriers, $I=0$ by the flux identity proved in §1 of rooms-rings.md. A source-free chamber over the disk with wall normal $n_x\ge0$ out of the fluid has $G\le0$ by the same section. Thus (T1) alone rules out that physical configuration under the longer prescription. The shorter prescription admits negative joint energy but imposes neither an entire zero wall nor $I=0$ separately.

## 2. Exact finite pole equations

Use $s=z+iy,\ t=z-iy$. Taylor coefficients are ordinary series coefficients including the factorial divisors. At the two axial points write $x=h+\delta$ with $h=(f(0),g(0))$ and $\delta=\sum_{i+j>0}d_{ij}s^it^j$. Quantities for these points are pairs with componentwise products unless matrix notation is used. A zero graph through a point with $U_x\ne0$ is uniquely determined locally by one real projection of the equation by the implicit function theorem. Consequently it inherits the $J$ symmetry of the field. Reality and this symmetry require $d_{ij}=d_{ji}$ real, with $d_{10}=d_{01}=(f_z(0),g_z(0))/2$. The nonvanishing of both axial derivatives will follow from the forced zeroth mode, before using graph symmetry.

For $n=|m|\le63$ solve the four complex equations (F3) of this order on columns $1,2,5,6$, using the modal formulas in (F5). The two free complex coefficients are the column $p_n=(\lambda_{c_3,m},\lambda_{c_4,m})^T$, the same for both signs. Denote the resulting map by
\[
          (1,\lambda)^T= V_n(1,p_n)^T .
\]
Here and below augmented columns include the fixed plane term. All the stated inverses are certified as described in §3.

Let $P_{kij}$ denote the pair of coefficients of $\delta^ks^it^j$ before graph substitution. They depend affinely on $p_{|i-j|}$. Indeed the squared distance to a source is
\[
 h^2+c^2+2h\delta+\delta^2+st-c(se^{-i\psi}+te^{i\psi}).
\]
For $g(v)=e^{i\sqrt v}/\sqrt v$ define $g_j=g^{(j)}/j!$. The equation $4vg''+6g'+g=0$ follows by differentiation, giving
\[
 4v(j+2)(j+1)g_{j+2}=-(4j+6)(j+1)g_{j+1}-g_j .
\]
The source at radius $c$ contributes, by multinomial expansion,
\[
 \lambda_{c,|i-j|}\sum_{l=0}^{\min(i,j)}\sum_{q=0}^{\lfloor k/2\rfloor}
 \frac{g_N(h^2+c^2) N!(2h)^{k-2q}(-c)^{i+j-2l}}
      {q!\,l!\,(k-2q)!\,(i-l)!\,(j-l)!},\qquad N=k+i+j-q-l.
\]
The incident term contributes the coefficients of $\exp(i(s+t)/2)$ with imaginary unit $i$, only for $k=0$. All computations here concern finite jets of a nonsingular field near the axis. A mode of order $n$ needs at least one exponent $\ge n$ and graph substitution only adds nonnegative exponents. Thus all coefficients tested through bidegree $(3,2)$ and its transpose use only the four orders $0,1,2,3$. Their values are independent of arbitrary higher densities.

Write $T_{ij}$ for the trace coefficient after substitution with unassigned entries of the densities' free pairs and of the graph set to zero. In the following recurrence $T_{ij}$ is recomputed whenever its inputs change.

* Solve $T_{00}=0$ for $p_0$. Compute $e=P_{100}$ at these values. Both entries are nonzero on the full box. Assign $d_{10}=d_{01}$ as above and solve $T_{10}=0$ for $p_1$.
* With $d_{11}$ omitted, put $R_{11}=\Im(T_{11}/e)$ and $d_{11}=-\Re(T_{11}/e)$.
* For $n=2,3$ successively, let $K_n,K'_n$ denote the complex $2\times2$ linear parts of $P_{0,n,0},P_{1,n,0}$ in $p_n$. Form $a=T_{n0}$ with $p_n,d_{n0}$ omitted. The pure row $T_{n0}=0$ forces
\[
 p_n=p_*+L d_{n0},\qquad p_*=-K_n^{-1}a,\qquad L=-K_n^{-1}\operatorname{diag}e.
\]
At $p_n=p_*$ with $d_{n0},d_{n1}$ and their transposes omitted let $b=T_{n1}$. The full mixed row is
\[
 b+\left[\operatorname{diag}(d_{01})K'_n L+
       \operatorname{diag}(2d_{01}P_{200}+P_{101})\right]d_{n0}
       +e d_{n1}=0 .                                             \tag{T2}
\]
Indeed the new order $n$ enters this bidegree only from $\delta s^n$ with one $t$ supplied by the slope. A factor $d_{n0}s^n$ can only be multiplied by one $t$, from a second displacement in $\delta^2$ or directly from $\delta t$. The term $d_{n1}$ enters linearly via $e$. Divide by $e$ and take imaginary parts. Solve the resulting two real linear equations for $d_{n0}$, assign $p_n$ by its formula and then $d_{n1}$ by the negative real part of the divided row with $d_{n1}$ omitted. Assign the symmetric graph entries as well.
* Put $R_{22}=\Im(T_{22}/e)$ with $d_{22}$ omitted, then $d_{22}=-\Re(T_{22}/e)$. Finally set $R_{32}=\Im(T_{32}/e)$ with $d_{32}$ omitted. Any real zero graphs require these residuals and $R_{11}$ all to vanish. Assigning the real corrections even when an imaginary part fails defines the relaxed prescription in part 3. The prescription through order two stops after (T2) at $n=2$.

No $s^4$ coefficient is used in this argument. The $(2,2)$ calculation is independent even of the $n=3$ entries. In particular the reduced root only concerns $R_{11}$ and $R_{22}$.

## 3. Finite enclosures and the reduced root

[rooms-six-cert.py](../checks/hm-rooms/rooms-six-cert.py) and [the raw run](../checks/hm-rooms/rooms-six-cert.log) supply the finite strict inequalities in this proof. The script is self-contained and takes no floating fits besides the displayed rational center, entered in decimal. Run with Python and python-flint 0.7.1 via `python -X utf8 rooms-six-cert.py`. All checks are made with Arb/Acb balls. Precision is 320 bits except in the finite middle range of §5, where it is 640. Printed floating preconditioner diagnostics are computed only after the ball comparisons. The computations are computer assisted and have no proof-assistant verification.

### Kernel enclosures

The DFT and quadrature arguments of §§3.1–3.2 in rooms-rings.md apply with the following changed bounds. In the modal kernel use $D(r,c,\phi)=r^2+c^2-2rc\cos\phi$. For $r\in[0,7]\cup\{13\}$ and $|\Im\phi|\le s_0=1/40$,
\[
 \Re D\ge0.16-327.6(\cosh s_0-1)>0.05,\qquad
       |\sqrt D|\le 13+12.6\cosh s_0<26 .
\]
For the positive real branch continued to this strip both $e^{i\sqrt D}/\sqrt D$ and its radial derivative are bounded by $10^{16}$. The derivative multiplies the kernel by $(i-1/\sqrt D)(r-c\cos\phi)/\sqrt D$. The aliasing error at DFT size $N$ through order $n$ is at most $2\cdot10^{16}e^{-s_0(N-n)}/(1-e^{-s_0N})$ by two contour shifts and a geometric sum. For $(N,n)=(6144,63),(24576,383)$ the respective added radii $10^{-48},10^{-199}$ suffice in each component. The sinc kernel in (F5) is entire in $D$. On $|\Im\phi|\le1/2$ with both radii $\le12.6$, we have $|D|\le25.2^2(1+\cosh(1/2))/2<26^2$, hence the sinc is bounded by $10^{12}$ by its power series. The DFT of size 512 through order 63 then has error below $10^{-80}$.

### Pole root

The script constructs $V_n$ by solving on the four indicated columns after checking each determinant. The routines for the pole computation implement §2 by truncated polynomial multiplication. Division by every variable denominator, including each $2\times2$ determinant and each entry of $e$, requires a strictly positive lower bound on its modulus. Square roots on variable inputs require strictly positive real part.

For each complex expression $w$ the computation carries an enclosure of $w(X_*)$ and four enclosures $D_j$ for its real-coordinate derivatives on the full box. An enclosure of $w$ there is given by
\[
          w(X_*)+\sum_{j=1}^4 D_j[-\epsilon,\epsilon].
\]
This follows by integrating along a segment. The usual differential rules on these enclosures propagate derivative bounds, including real and imaginary projection. In particular the coefficient of each derivative is itself enclosed on the full box. This justifies the evaluation by the class `Jet`. On $B_{10^{-6}}$ the routine certifies $(R_{32})_1>0.001$. This proves part 2 and shows every solve above is regular on the stated boxes.

Let $\mathcal F=(R_{11},R_{22})$ be the four-component real residual. For a constant real matrix $B$ chosen from the inverse of the midpoint Jacobian at the center, the script checks on $B_{10^{-11}}$
\[
 \|1-BD\mathcal F\|_\infty<1/2,\qquad
                \|B\mathcal F(X_*)\|_\infty<2\cdot10^{-13}.
\]
Here $1$ denotes the identity and the matrix norm is maximum absolute row sum. The first inequality implies $B$ has full rank. The map $X\mapsto X-B\mathcal F(X)$ contracts the closed box into itself by the two inequalities. Its unique fixed point proves part 1. The script also prints the same norm for the wider $10^{-8}$ box, where contraction is neither verified nor needed. That computation is used only to enclose the forced density coefficients.

## 4. The infimum through order 63

Use the seven-dimensional augmented column in the construction of $Z_n$ from (F5) and §3 of rooms-rings.md. Thus the optical source block is the Gram matrix $H_n$ there and the upper row on the source columns is $i\overline{P_n(c)}/2$, with $P_n(r)=i^nJ_n(r)$. The disk matrix is the integral from $0$ to $7$ of
\[
        r\left[h'(r)^*h'(r)+(n^2/r^2-1)h(r)^*h(r)\right]
\]
where $h$ is the row of the incident coefficient and the six outgoing modal kernels $L_n$ of (F5). The coefficient at $r=0$ is interpreted by continuity. The decomposition into all signed modes and positivity of $H_n$ were established in §2 of rooms-rings.md without using the particular number of carriers.

Use the Bernstein ellipse with parameter $\rho=3/2$ for the segment $[0,7]$. It has $|r|\le(7/2)(1+(\rho+\rho^{-1})/2)<7.30$. For real angle the two roots of $D$ in $r$ have modulus $c$, so the physical square root continues to this disk with $0.10<|\sqrt D|<20$. The derivative formula above and the plane Fourier integral give bounds $10^{14}$ for entries of $h,h'$ there. For $n>0$ the value $h(0)=0$ gives the same bound for $h/r$ by integrating $h'$ along a segment. The analytic continuation of each conjugate factor uses $\overline{h(\bar r)}$ with transposition when needed. Thus the integrand is bounded entrywise by $10^{34}$ for all $n\le63$. The 270-node Gauss–Legendre rule has error at most
\[
        28\cdot10^{34}\rho^{-539}/(\rho-1)<10^{-53}
\]
by the Chebyshev tail and polynomial exactness argument of §3.2 there. This error is added before the substitution by $V_n$.

Write $M_n=V_n^* Z_n V_n$, with free $2\times2$ block $C_n^{\rm free}$ on the last two columns and rows and upper-right row $u_n$. The script checks the leading diagonal entry and determinant of this Hermitian block are strictly positive for all $0\le n\le63$. The minimum over the two free complex entries is then
\[
             \mu_n=(M_n)_{00}-u_n(C_n^{\rm free})^{-1}u_n^*
\]
by completing the square. Put $Q_n=w_n^*M_n w_n$ with $w_n$ the column formed by appending the two forced entries of $p_n$ below one. On $B_{10^{-8}}$ the certificate gives
\[
 \begin{split}
 Q_0+2Q_1+2Q_2+2Q_3+2\sum_{n=4}^{63}\mu_n&>100,\\
 Q_0+2Q_1+2Q_2+2\sum_{n=3}^{63}\mu_n&<-1 .
 \end{split}                                                      \tag{T3}
\]
The two sums are enclosed in $103\pm0.257$ and $-1.1\pm0.0115$ respectively. Equal coefficients at opposite signed orders attain each indicated minimum simultaneously. In particular (T3) does not arise from minimizing independent copies of a variable constrained to have different values.

## 5. Uniformly bounding every higher order

Use $C=c_4c_5=10.52\cdot11.56$, $s_c=\max(7/c,7c/C)\ge7/10.52$, $d_n=4^{-n}\binom{2n}{n}$. For $n\ge64$ define
\[
 {\cal R}_n(f)=
 \begin{pmatrix}
 f(7)\\
 (f'(7)-nf(7)/7)/14\\
 (7/6)^n f(6)\\
 (7/5)^n f(5)\\
 (91/C)^n f(13)\\
 (91/C)^n(f'(13)+nf(13)/13)/26
 \end{pmatrix}.
\]
Let $A_n$ have columns $\mathcal R_n(L_n(\cdot,c))/(d_n s_c^n)$. We prove
\[
                       \|A_n^{-1}\|_\infty\le40000 .               \tag{T4}
\]
For every interval matrix $\mathcal A$ constructed below, the script takes a constant matrix $P$ by midpoint inversion and verifies
\[
                  \|P\|_\infty<20000,\qquad
                         \|1-P\mathcal A\|_\infty<1/2 .
\]
The geometric series for $(P A_n)^{-1}$ gives (T4). From $64$ to $383$ use the larger DFT size in §3 for each matrix. For the entire infinite range $n\ge384$ the enclosure is as follows.

At $r=5,6,7,13$ let $R=\max(r,c)$, $q=\min(r,c)/R$, $D_0=|c^2-r^2|$, $S=\min(r^2,c^2)$, $W(t)=D_0+St$. As in §5.1 of rooms-rings.md, the first four entries of a column are the values at $7,6,5$ and the $r^2$ derivative at $7$ of $K_n=q^{-n} L_n/d_n$ in the indicated order, times $[(7/c)/s_c]^n$. The last two are the value and $r^2$ derivative at $13$ times $[(7c/C)/s_c]^n$. For $c\le c_4$ the inner multiplier is one and the outer is $(c^2/C)^n$. For $c\ge c_5$ the outer multiplier is one and the inner is $(C/c^2)^n$. The latter small factors $z^n$ are enclosed by $[-z^{384},z^{384}]$.

The normalized kernel expansion and derivative (F10)–(F12) in that proof hold for all these radii, since $q<1$ and $n$ exceeds the retained indices. Here $D_0\ge5.76$, $W\le169$, $q^2\le(12.6/13)^2$ and $(1-q^2)^{-1}<17$. For clarity the required modifications to the estimates are as follows.

* In the direct Laurent bound for indices $\ell\ge64$, the sum of $(\ell+1+j)q^{2j}$ over $j\ge0$ is bounded by $320(\ell+1)$. Hence the remainder in each part of $K_n$ and its derivative is at most
\[
    \sum_{\ell\ge64}320(\ell+1)(2\ell+1)\frac{26^{2\ell}}{(2\ell)!}
          <10^{-26}.
\]
Twice the first term suffices by the successive ratio.
* For $16\le\ell\le63$ we still have $W>1$ and all factors $n+1/2-i$ in (F12) exceed 65. Thus the bound $(\ell+1)(13/20)^\ell/\ell!$ for either quantity applies unchanged. Twice its first term is below $10^{-13}$. The omitted indices together are covered by the added radius $10^{-12}$.
* For $0\le\ell<16$ use the moment recurrence in §5.3 of that proof with $u=1/n$. Use the same Taylor polynomial in $t$ through degree 17 with absolute remainder at most $|a_{18}|b_{\ell,18}$ there. This estimate uses positivity of $D_0,S$ and the sign of the exponent $p-18$, with no smallness assumption on $S/D_0$. The script covers $[0,1/384]$ by 512 equal closed intervals in $u$. Each yields the asserted preconditioner bounds.

This proves (T4) without any truncation of the unobserved tail.

## 6. Both signs of the test

For $n\ge64$ each $G_m\ge0$ and for $r=5,6$
\[
            |f_m(r)|\le \sqrt{\log(7/r)}\sqrt{G_m}
                       \le\sqrt{G_m},
\]
by $f_m(7)=0$ and Cauchy–Schwarz with weight $r$. Use
\[
 D_n=\frac{2(n+1)(13/2)^n}{n!},\qquad
 C_n=\frac{12\cdot40000(2n+1)(6.3\cdot10.52/5)^n}{n!}.
\]
The Bessel series bound $|J_n(r)|\le 2(r/2)^n/n!$ for $0\le r\le13$ and the derivative formula give $\|\mathcal R_n(P_n)\|_\infty\le(7/5)^n D_n$. The exponent $169/(4(n+1))$ in the absolute series estimate has exponential less than two. Apply (T4) to $\mathcal R_n(f_m-P_n)$, using all four zero conditions. Since $d_n\ge1/(2n+1)$,
\[
       |\lambda_{c,m}|\le40000(2n+1)(10.52/5)^n(\sqrt{G_m}+D_n).
\]
The Gram term of (F5) is nonnegative, so bounding the forward term with $c/2\le6.3$ gives
\[
 I_m+G_m\ge G_m-C_n(\sqrt{G_m}+D_n)
                   \ge -C_n^2/4-C_nD_n .
\]
Both successive ratios of $C_n,D_n$ are below $1/4$. Since $C_{64}<4\cdot10^{-10}$ and $D_{64}<2\cdot10^{-35}$, summing losses over all orders and both signs above the cutoff costs less than $10^{-18}$. The first line of (T3) now proves (T1).

For the shorter prescription choose the exact quadratic minimizers in the second line of (T3). For each $n\ge64$ solve the six equations $\mathcal R_n(f_m)=0$ by (T4). This auxiliary choice sets the two interior values to zero as well. The solution has
\[
            |\lambda_{c,m}|\le M'_n=40000(2n+1)(10.52/5)^nD_n .
\]
These symmetric coefficients decay faster than any power, so the full prescription is realized by smooth complex densities. For real $0\le r\le7$ the absolute radial derivative of the kernel is bounded by $1/0.4+1/0.4^2=8.75$, since $|r-c\cos\phi|\le\sqrt D$. Also $|P'_n|\le D_n$ by the Bessel bound and derivative identity including the limit at zero. Thus $|f'_m|,|f_m/r|\le55M'_n$, using $f_m(0)=0$. Every entry of $H_n$ has absolute value at most one, as does $P_n(c)$ by its Fourier integral. Consequently
\[
 I_m+G_m\le \left[\frac{49}2(1+n^2)55^2+36\right](M'_n)^2+6M'_n .
\]
Here $M'_{64}<3\cdot10^{-8}$ and $M'_{n+1}/M'_n<1/4$ directly from its formula. Each summand on the right has successive ratio at most $1/4$ since $(1+(n+1)^2)/(1+n^2)<4$. The sum over both signs and all $n\ge64$ is less than three times the displayed bound at $64$, which is below $2\cdot10^{-6}$. This proves the second assertion of part 3.

These results concern the fixed six-source ansatz, the symmetry and the stated small boxes. They impose no claim on other source locations, other branches of axial roots, nonsymmetric distributions or arbitrary wall geometries. In particular the local obstruction and the global sign failure together do not give a classification of physical matching. The carrier restrictions are essential to the finite pole inversion used here.

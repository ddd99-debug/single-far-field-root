# The five-ring field fails the joint optical and hidden-disk test

HM author proof with a reproducible ball-arithmetic certificate. The five complex densities retain a free complex coefficient in each large positive and negative Fourier order after imposing both circle conditions. We bound a quadratic functional on the whole resulting affine space. The forward optical term is retained with the coefficient of the incident plane fixed at one.

## 1. Physical target

Normalize to $k=1$, $p=e^{iz}$. On $x=0$ write $u=r(\sin\phi,\cos\phi)$ and set $a=7,b=13$. Use the five radii $c=8,9,10,11,12$. For arbitrary complex periodic distributions $\lambda_c$ of finite order, with angular measure normalized by $1/(2\pi)$ for ordinary functions, put
\[
  U(X)=p(X)+\sum_c\int
       \frac{\exp(i|X-Y_c(\psi)|)}{|X-Y_c(\psi)|}
                           \lambda_c(\psi)\frac{d\psi}{2\pi},
  \qquad Y_c(\psi)=(0,c\sin\psi,c\cos\psi).
                                                                  \tag{F1}
\]
Write $F=U|_{x=0}$ in the regular region of the plane, and $A$ for the outgoing amplitude of $U-p$ in the normalization $e^{iR}A(\omega)/R$. Thus the FF4 amplitude is $4\pi A$. Use the following quantities.
\[
 \begin{split}
 I&=\frac1{4\pi}\int_{S^2}|A|^2-\operatorname{Im} A(e_z),\\
 G&=\frac1{2\pi}\int_{|u|<7}(|\nabla_u F|^2-|F|^2)\,du .
 \end{split}                                                       \tag{F2}
\]

**Theorem.** For the exact condition
\[
              F=F_r=0\quad\text{on } r=7,13                       \tag{F3}
\]
one always has
\[
                           I+G>18-10^{-20}.                       \tag{F4}
\]
This does not assume an angular cutoff, a density norm budget, real densities or the additional $J$ symmetry. In particular no choice of these five distributions produces the legal mirror construction of the question with both crossings (F3) and a hidden positive chamber on which the outward normal from the fluid satisfies $n_x\ge0$ on the genuine wall. This includes every smooth positive graph roof over the disk. A returning wall with reverse-facing pieces would at least have to satisfy $G>18-10^{-20}$.

Here is the deduction for the physical case. All carriers lie inside the common material. The field is even under $M(x,u)=(-x,u)$ and has genuine outgoing scattered part. If it vanished on one entire legal wall it would be its actual physical solution and also that of the mirror. At either crossing with local graph $x=f(r,\phi)$, differentiating the trace and using $U_x=0$ gives (F3). On any bounded chamber in question there are no sources.

The optical identity gives $I=0$. For clarity, integrate the imaginary flux of $\bar U\nabla U$ on a large sphere. It is zero by the physical equation and the complete Dirichlet wall. The plane self-term integrates to zero and the scattered term tends to $\int|A|^2$. Put $t=\omega_z$. The mixed term tends to $-4\pi\operatorname{Im} A(e_z)$. Indeed with $v=U-p$ its imaginary integral equals that of $\bar p\partial_Rv-v\partial_R\bar p$, whose leading integral is
\[
         iR\int_{S^2}(1+t)e^{iR(1-t)} A(\omega)\,d\omega .
\]
Azimuthal integration about $e_z$ and one integration by parts in $t$ give $-4\pi A(e_z)+o(1)$. The pole at $t=-1$ has coefficient zero. The subleading integrals tend to zero by oscillation. The expansion with one further term and its differentiated version follow by expanding the kernel of (F1) in $1/R$ uniformly in all source derivatives needed for the distributions. The azimuthal averages are smooth at the endpoints by analyticity of the amplitudes.

On the positive chamber the stress
\[
    2\operatorname{Re}(\bar U_x\nabla U)-e_x(|\nabla U|^2-|U|^2)
\]
has zero divergence. Its flux through the disk with normal $-e_x$ integrates to $2\pi G$ since $U_x=0$. On the rest of the wall its flux is $n_x|\partial_n U|^2$. Consequently $G\le0$ if $n_x\ge0$, and $G<0$ for a graph with positive height, by Cauchy uniqueness. This contradicts (F4). Both the plane term in $I$ and the conormal orientation in the hidden chamber matter here.

## 2. Modal formulas

For an order $m\in\mathbb Z$ write $n=|m|$ and $\lambda=(\lambda_{c,m})_c$. Each entry is the coefficient against $e^{-im\psi}$ with the stated normalization. In formulas for a single order the sign of $m$ enters only through these unknowns. Put
\[
 \begin{split}
  D(r,c,\phi)&=r^2+c^2-2rc\cos\phi,\\
  L_n(r,c)&=\int_0^{2\pi}e^{-in\phi}
       \frac{e^{i\sqrt{D(r,c,\phi)}}}{\sqrt{D(r,c,\phi)}}\frac{d\phi}{2\pi},\\
  P_n(r)&=i^nJ_n(r),\qquad
  f_m(r)=P_n(r)+\sum_c L_n(r,c)\lambda_{c,m}.
 \end{split}
\]
Here $J_n$ denotes the ordinary Bessel function. The plane coefficients follow by expanding $e^{ir\cos\phi}$, or by the two exponential power series in $e^{\pm i\phi}$. The derivative is $P_n'=i^n(nJ_n/r-J_{n+1})$. The four prescribed rows are $f_m=f_m'=0$ at $7,13$. Parseval and the far-field transform of (F1) give $I=\sum_m I_m,\ G=\sum_m G_m$ with
\[
 \begin{split}
 I_m&=\lambda^*H_n\lambda
               -\operatorname{Im}\sum_c \overline{P_n(c)}\lambda_{c,m},\\
 (H_n)_{cd}
   &=\int_0^{2\pi}e^{-in\phi}
          \frac{\sin\sqrt{D(c,d,\phi)}}{\sqrt{D(c,d,\phi)}}\frac{d\phi}{2\pi},\\
 G_m&=\int_0^7 r\left[|f_m'|^2+(n^2/r^2-1)|f_m|^2\right]\,dr .
 \end{split}                                                       \tag{F5}
\]
Indeed $A(\omega)=\sum_c\int e^{-i\omega\cdot Y_c(\psi)}\lambda_c(\psi)\,d\psi/(2\pi)$. The forward coefficient is the stated integral at $\omega=e_z$. Spherical averaging of $e^{i\omega\cdot (Y_c-Y_d)}$ gives $\sin|Y_c-Y_d|/|Y_c-Y_d|$ by integrating in the cosine of the polar angle. Rotational convolution then gives the displayed $H_n$. It is positive semidefinite since it is the Gram matrix of the individual far fields for that order. All plane and far kernels are smooth in source variables away from the carriers. The density coefficients have at most polynomial growth, so all expansions for these regular outputs converge with derivatives. The two nonnegative gradient and mass contributions on the disk may also be summed separately in Cartesian $H^1$ by rotation projections. Thus the infinite decompositions do not require an assumption on unobserved tails.

We split the proof at $n=64$. In the low orders we compute the entire minimum under (F3) by rigorous enclosures. In the other orders we use just one interior value and the four prescribed rows. The optical power there is dropped only after using its nonnegativity.

## 3. Low orders

Use the six-dimensional column $v=(1,\lambda)^T$ with source entries ordered by increasing radius. Let $Z_n$ be the Hermitian matrix of $I_m+G_m$ before imposing the four equations. For the optical part its source block is $H_n$, and the first-row source entries are $i\overline{P_n(c)}/2$ with conjugate first column. The disk part is the integral of
\[
       r\left[d(r)^*d(r)+(n^2/r^2-1)h(r)^*h(r)\right],
\]
where $h=(P_n,L_n(\cdot,8),\ldots,L_n(\cdot,12))$ and $d=h'$. Use $x=\lambda_{10,m}$ as a free complex parameter. The certificate checks invertibility of the four prescribed rows on the remaining four source columns. Solving for them gives $v=V_n(1,x)^T$. Put $B_n=V_n^*Z_nV_n$, using indices $0,1$. The checks in [rooms-rings-cert.py](../checks/hm-rooms/rooms-rings-cert.py), function `lower`, are
\[
 \begin{split}
  (B_n)_{11}&>0\quad(0\le n\le63),\\
  \sum_{n=0}^{63}(2-{\bf1}_{n=0})
      \left[(B_n)_{00}-\frac{|(B_n)_{01}|^2}{(B_n)_{11}}\right]&>18 .
 \end{split}                                                       \tag{F6}
\]
The quantity in brackets is the exact unconstrained complex quadratic minimum after (F3). It can be negative. The factors in (F6) count two separate orders of the same size, each minimized independently. The enclosure of the sum is $18.1618346556768569\pm1.32\cdot10^{-17}$. The following analytic bounds justify the finite operations, including both quadrature errors.

### 3.1 Angular DFT

For the real $r\in[0,7]\cup\{13\}$ in the computation and $\left|\operatorname{Im}\phi\right|\le1/16$ one has
\[
 \operatorname{Re}D\ge1-312(\cosh(1/16)-1)>3/8,\qquad
           |\sqrt D|\le r+c\cosh(1/16)<26 .
\]
The square root is the positive branch on the real axis. Both the kernel and its radial derivative are bounded by $10^{14}$ on this strip. Indeed the derivative is the kernel times $(i-1/\sqrt D)(r-c\cos\phi)/\sqrt D$ and $e^{26}<2\cdot10^{11}$.

For a $2\pi$ periodic holomorphic integrand bounded by $M_0$ on $|\operatorname{Im}\phi|\le s$, the Fourier coefficients are bounded by $M_0e^{-s|j|}$ by contour shifts. An $N$-point equispaced DFT divided by $N$ sums all coefficients congruent to the requested order. For $0\le n<N$ the error is at most $2M_0e^{-s(N-n)}/(1-e^{-sN})$. Thus at $N=2048$, $n\le63$ the added radius $10^{-38}$ covers the error in each real and imaginary part. At $N=4096$, $n\le127$ the radius $10^{-88}$ suffices.

For the optical kernel take $s=1/2$. The sinc is entire in $D$ including at zero. For $c,d\le12$,
$|D|\le 24^2(1+\cosh(1/2))/2<25^2$.
The power series gives bound $e^{25}<10^{11}$. The aliasing error at $N=512$ through $n=63$ is below $10^{-80}$. The true coefficients are real. All three DFT calculations use the reflected array of values, allowed by evenness in the source angle.

### 3.2 Disk quadrature

On the Bernstein ellipse of parameter $\rho=9/5$ for $[0,7]$,
\[
               |r|\le \tfrac72(1+(\rho+\rho^{-1})/2)<7.63 .
\]
In this entire disk in $r$, for real $\phi$ the two roots of $D$ have modulus $c\ge8$, so the square root extends holomorphically with the real physical choice. Its modulus is between $0.37$ and $20$. The bound $10^{13}$ covers all entries of $h,d$ by the same derivative formula and the plane Fourier integral. When $n>0$, $h(0)=0$ and the same bound holds for $h(r)/r$ by integration of $d$ along the segment. For $n=0$ this quotient is unnecessary. In products with conjugates use the holomorphic replacement $u^\sharp(r)=\overline{u(\bar r)}$. Each entry of the displayed disk integrand is holomorphic on this ellipse with bound $10^{31}$ for $n\le63$.

If a function on the ellipse is bounded by $M_0$, its pullback by the affine rescaling of $(z+z^{-1})/2$ has Laurent coefficients bounded by $M_0\rho^{-|j|}$ by Cauchy's inequality. Grouping opposite powers gives a polynomial of degree $359$ with error at most $2M_0\rho^{-359}/(\rho-1)$ on the segment. The 180-point Gauss–Legendre rule is exact on that polynomial, has positive weights and integrates the constant to seven. Thus the integral error per entry is at most $28\cdot10^{31}\rho^{-359}/(\rho-1)<10^{-50}$. The code adds this radius before the change of variables $V_n$. Node, weight, DFT and arithmetic errors are separately enclosed by ball operations.

## 4. The five rows for the upper tail

Set
\[
 d_n=4^{-n}\binom{2n}{n},\qquad
 s_c=\max(7/c,7c/110)\ge7/10 .
\]
For $n\ge64$ define the five row map on radial functions by
\[
 {\cal R}_n(f)=
 \begin{pmatrix}
 f(7)\\
 (f'(7)-nf(7)/7)/14\\
 (7/6)^n f(6)\\
 (91/110)^n f(13)\\
 (91/110)^n(f'(13)+nf(13)/13)/26
 \end{pmatrix}.
\]
Use the matrix $A_n$ whose column at $c$ is
$\mathcal R_n(L_n(\cdot,c))/(d_n s_c^n)$. The bound we verify is
\[
                     \|A_n^{-1}\|_\infty\le10^{10}
                          \quad(n\ge64),                          \tag{F7}
\]
in the maximum absolute row-sum norm. The interior row is used only for the estimate. Its value is not prescribed.

For any candidate satisfying (F3), positivity of $G_m$ and the fundamental theorem of calculus give
\[
          |f_m(6)|\le\sqrt{\log(7/6)}\sqrt{G_m}\le\sqrt{G_m},
\]
by Cauchy–Schwarz with radial weight $r$. Also
\[
 |J_n(r)|\le\frac{(r/2)^n}{n!}\exp\!\left(\frac{r^2}{4(n+1)}\right)
              \le 2\frac{(r/2)^n}{n!},\qquad 0\le r\le13,
\]
by the Bessel series, and $d_n\ge1/(2n+1)$ by the largest binomial coefficient. Apply (F7) to $\mathcal R_n(f_m-P_n)$ using (F3) and the stated plane derivative. It follows that
\[
       |\lambda_{c,m}|\le 10^{10}(2n+1)(10/6)^n(\sqrt{G_m}+D_n),
          \qquad D_n=\frac{2(n+1)(13/2)^n}{n!}.
\]
Indeed the plane terms in the five rows are bounded by $(7/6)^n D_n$, and the unknowns in the matrix equation are $d_n s_c^n\lambda_{c,m}$. Thus
\[
 \begin{split}
 C_n&=10^{11}(2n+1)10^n/n!,\\
 I_m+G_m&\ge G_m-C_n(\sqrt{G_m}+D_n)
                \ge -C_n^2/4-C_nD_n .                            \tag{F8}
 \end{split}
\]
Here $c\le12$ was used in the forward row and the Gram contribution was nonnegative. Both successive ratios for $C_n,D_n$ are less than $1/5$. Since $C_{64}<2\cdot10^{-12}$ and $D_{64}<2\cdot10^{-35}$, the sum of these losses over both signs and all $n\ge64$ is less than $10^{-20}$.

## 5. Uniform inverse verification

For each interval matrix $\mathcal A$ use a constant complex preconditioner $P$ obtained by inverting the midpoint and keeping the midpoint of that inverse. Only the following inequalities are used.
\[
        \|P\|_\infty<5\cdot10^9,\qquad
                 \|1-P\mathcal A\|_\infty<1/2 .                  \tag{F9}
\]
Here $1$ denotes the identity matrix. The bounds hold for every enclosed matrix. The geometric series for the inverse of $P A_n$ then proves (F7). Orders $64$ through $127$ are checked individually by the second DFT bound of §3.1. For $n\ge128$ we give the enclosure used for infinitely many integers at once.

### 5.1 Normalized modal kernel

At each of $r=6,7,13$, set
\[
 R=\max(r,c),\quad q=\min(r,c)/R,\quad
 D_0=|c^2-r^2|,\quad S=\min(c^2,r^2),\quad W(t)=D_0+St .
\]
Let $K_n=q^{-n}L_n/d_n$. We need this quantity and the derivative $\partial_{r^2}K_n$ with $c$ fixed. The derivative is taken **after** the exponential factor has been removed. In $A_n$ the first three rows for a given source are the value at seven, this derivative at seven, and the value at six, all multiplied by $[(7/c)/s_c]^n$. The last two rows are the value and this derivative at thirteen times $[(7c/110)/s_c]^n$. The equalities follow by differentiating $q$ on each side. The inner factors are one for $c\le10$ and $(110/c^2)^n$ for $c\ge11$. The outer factors are $(c^2/110)^n$ for $c\le10$ and one otherwise. Any small factor $z^n$ is enclosed by the interval $[-z^{128},z^{128}]$.

Expand the real kernel in powers $(-1)^\ell D^{\ell-1/2}/(2\ell)!$ and the imaginary part in $(-1)^\ell D^\ell/(2\ell+1)!$. With $\zeta=q e^{i\phi}$ we have $D=R^2(1-\zeta)(1-q^2/\zeta)$. Before division by $d_n$ we take the Laurent coefficient of $\zeta^n$. For $\ell\le63$ the imaginary part contributes zero since $n>\ell$. The normalized real summand for these indices equals
\[
 B_\ell=\frac1{\pi d_n(2\ell)!}\int_0^1
       t^{\ell-1/2}(1-t)^{n-\ell-1/2} W(t)^{\ell-1/2}\,dt .       \tag{F10}
\]
To check it, for $j\ge\ell$ the coefficient of $\zeta^j$ in $(1-\zeta)^{\ell-1/2}$ is
\[
       \frac{(-1)^\ell}{\pi}\int_0^1
                     t^{\ell-1/2}(1-t)^{j-\ell-1/2}\,dt .
\]
This follows by the beta integral or its elementary integration-by-parts recurrence with the initial half-power integral $\pi$. Set $j=n+s$ and sum the coefficients from $(1-q^2/\zeta)^{\ell-1/2}$ for $s\ge0$. This introduces $(1-q^2(1-t))^{\ell-1/2}$, which with the power of $R$ gives (F10). The two alternating signs cancel. For the derivative replace the power of $W$ in (F10) by
\[
       (\ell-1/2) W(t)^{\ell-3/2}
       \begin{cases}t-1,& r<c,\\1,&r>c.\end{cases}              \tag{F11}
\]

### 5.2 Remainders in the kernel expansion

For $\ell\ge64$ use a direct Laurent majorant, valid even beyond $n$. Write $a_j$ for the coefficients of either $(1-\zeta)^{\ell-1/2}$ or $(1-\zeta)^\ell$. We have
\[
             |a_s|\le2^\ell,\qquad
             |a_{n+s}|/d_n\le2^\ell(2\ell+1)\quad(s\ge0).
\]
Indeed the first power uses the convolution of a binomial polynomial with $d_j$. For $n\le\ell$ the second bound follows from $1/d_n\le2n+1$. For $n>\ell$ use $d_{n+s-j}\le d_{n-\ell}$ when $0\le j\le\ell$, and $d_n\ge d_{n-\ell}d_\ell$ by the central term in binomial convolution. The polynomial alone obeys the same bounds.

In the normalized Laurent coefficient the summand contains $q^{2s}$. Differentiation in $r^2$ of this factor and $R^{2\ell-1}$ or $R^{2\ell}$ costs at most a multiplier $\ell+1+s$. We have $q^2\le144/169$, so the sum of $(\ell+1+s)q^{2s}$ is bounded by $56(\ell+1)$. Therefore the tail for each real or imaginary part, including the derivative case, is bounded by
\[
   \sum_{\ell\ge64}56(\ell+1)(2\ell+1)\frac{26^{2\ell}}{(2\ell)!}
                               <10^{-26} .
\]
The first term times two suffices by the successive ratio. This also gives absolute domination of the differentiated series.

For $16\le\ell\le63$ use (F10). Write
\[
   b_{\ell j}=
     \frac{(1/2)_{\ell+j}}
          {(n+1)_j\prod_{i=1}^{\ell}(n+1/2-i)}
     =\frac1{\pi d_n}\int_0^1
                t^{\ell-1/2+j}(1-t)^{n-\ell-1/2}\,dt ,            \tag{F12}
\]
where $(v)_j$ is the rising factorial. As $15\le W\le169$ and the factors in the product below are at least $65$,
\[
    |B_\ell|\le 169^\ell b_{\ell0}/(2\ell)!
                          \le (13/20)^\ell/\ell! .
\]
The derivative costs at most $\ell+1$ times this last bound. Twice the first term including that multiplier is below $10^{-13}$. Thus an extra $10^{-12}$ radius in both components covers all omitted indices of either normalized quantity.

### 5.3 Covering the unbounded set of orders

Use the real interval variable $u=1/n\in[0,1/128]$. The quantities in (F12) are computed by the recurrences
\[
  b_{00}=1,\qquad
  \frac{b_{\ell+1,0}}{b_{\ell0}}=
        \frac{(2\ell+1)u}{2-(2\ell+1)u},\qquad
  \frac{b_{\ell,j+1}}{b_{\ell j}}=
        \frac{(2\ell+2j+1)u}{2(1+(j+1)u)} .
\]
These express multiplications and extend to $u=0$. For $0\le\ell<16$ expand $W^p$ in $t$ at zero, with $p=\ell-1/2$ for (F10) or $\ell-3/2$ for (F11). Use
\[
    a_j=\frac{D_0^p}{(2\ell)!}\binom pj(S/D_0)^j
\]
with the further factor $\ell-1/2$ for (F11). Sum $a_j b_{\ell j}$ for $j=0,\ldots,17$, replacing $b_{\ell j}$ by $b_{\ell,j+1}-b_{\ell j}$ in the inner derivative. The absolute error is at most $|a_{18}| b_{\ell,18}$ in all cases. Indeed the Taylor remainder after extraction of that coefficient and $t^{18}$ has the remaining factor $(1+\theta S t/D_0)^{p-18}$ for some $0\le\theta\le1$. It is at most one, as is $|t-1|$.

Divide $[0,1/128]$ into 128 equal closed intervals. Evaluating the recurrences, normalization and bounds above on each interval gives enclosures for all five columns simultaneously. On all these intervals (F9) is certified. This proves (F7) and finishes the summable tail bound (F8). Combining (F6) and (F8) proves (F4).

## 6. Certificate and scope

The script [rooms-rings-cert.py](../checks/hm-rooms/rooms-rings-cert.py) uses Python with `python-flint` 0.7.1 at 320 bits. Run `python -X utf8 rooms-rings-cert.py` from this directory. [The raw run](../checks/hm-rooms/rooms-rings-cert.log) gives the interpreter and platform, all 64 finite block checks, the sum, and the two inverse tests. The kernel and derivative data are recomputed inside the script. There are no imported floating fits. The Gauss–Legendre roots and weights, ordinary Bessel values, DFTs, linear solves and enclosures use Arb/Acb ball arithmetic. The printed approximate preconditioner diagnostics use ordinary floats only after the ball comparisons. All success conditions use inequalities on the enclosing balls and explicitly raise on failure. This is a computer-assisted certificate and has no formal proof-assistant status.

The same conclusion holds under scaling and rotation to any preassigned physical frequency and direction, with the ring locations scaled by the inverse frequency. The incident amplitude remains one. The argument excludes the five specified carriers and sign class. It makes no assertion that every physical field with these crossings is representable by those carriers, or that a large positive $G$ can be realized by any reverse wall. It also does not apply to general unequal hidden branches. The nonzero single-wave forward term came from the prescribed incident wave and its outgoing correction. Substitution of another incident field would change both that term and the affine data in (F6) and (F8).

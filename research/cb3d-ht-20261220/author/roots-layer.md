# CB with one unit plane: testing the entire angular response of a compact grazing layer

Author-side research for the half-turn construction. No verification was submitted. The first result concerns the full physical correction carried by two angularly unrestricted radial profiles. It applies to infinitely many angular modes and to smooth compact sources. Even the local transverse walls fail. A second result deals with arbitrary folded planar seams when one real projection of the physical field is a standing entire wave.

## 1. The construction and obstruction

Normalize $k=1$, $p=e^{iz}$. Use $x$ normal to the source plane, and $z=\rho\cos\phi,\ y=\rho\sin\phi$ in that plane. Let
\[
   U(x,\rho,\phi)=e^{i\rho\cos\phi}
       +\int\frac{e^{i\sqrt{x^2+\rho^2+a^2-2\rho a\cos(\phi-\psi)}}}
                    {4\pi\sqrt{x^2+\rho^2+a^2-2\rho a\cos(\phi-\psi)}}
                    \,d\sigma(a,\psi).                              \tag{L1}
\]
The square root is positive for real points off the compact source. The notation includes compact distributions using duality where appropriate. This is an actual outgoing correction with FF4 $\langle\sigma,e^{-i(\omega_y y'+\omega_z z')}\rangle$, even in $x$. It is also even under the required half-turn $R_{\rm ax}(x,y,z)=(-x,-y,z)$ if the source is invariant under $y\mapsto-y$. The obstruction below does not require this latter invariance.

Fix $0<a_1<a_2<R$. Assume the source lies at radii bounded strictly below $R$. For all sufficiently large $n=|m|$ suppose its $m$-th angular Fourier coefficient is a sum of two prescribed radial profiles with **arbitrary complex scalar amplitudes** $c_{1m},c_{2m}$. This means, absorbing $1/(4\pi)$ into the amplitudes, that the $m$-th Fourier coefficient of the correction on $x=0$ is
\[
       \sum_{i=1}^2 c_{im}\int H_n(\rho,a)\,d\mu_{in}(a),\qquad
       H_n(\rho,a)=[w^n]\frac{\exp(i\sqrt{Q})}{\sqrt Q},\qquad
       Q=\rho^2+a^2-\rho a(w+w^{-1}),                              \tag{L2}
\]
where $[w^n]$ is the Laurent coefficient starting on $|w|=1$. The even kernel has the same coefficient at $-n$. In area-density notation absorb the polar Jacobian into the radial measure. Each profile may be of any one of the following types.

* A ring $\delta_{a_i}$, with no restriction on the angular distribution.
* A smooth narrow annulus, given by the pushforward of a fixed real smooth compactly supported density of integral one in the variable $v$ by $a=a_i+v/(n+1)^2$. Fixed scale factors may be included in $v$. This realizes a width choice allowed in the compact planar construction of historical Proposition 52 with two radial controls per angular index. Merely bounding an arbitrary varying width above and below by multiples of $(n+1)^{-2}$ is not used as a substitute for this specific profile law.
* A fixed real radial measure supported at $0\le a\le a_i$, with a nonzero atom at $a_i$ and an arbitrary finite signed remainder having no atom there. Alternatively it has no endpoint atom and is a smooth density of a finite order of vanishing at the upper endpoint, with an arbitrary finite signed remainder supported strictly below that endpoint. A density of order zero is allowed.

The profiles for positive and negative angular indices are the same at high $|m|$. All finitely many lower coefficients may use arbitrary compact radial sources in the plane. No upper bound on the amplitudes is used beyond existence of the field in (L1).

**Theorem.** Such a field cannot have two distinct smooth zero surfaces meeting transversely along the circle $x=0,\rho=R$, or even along a nonempty open arc of that circle. The two surfaces may be folded elsewhere. No star shape, meridional formula, prescribed curvature, winding, or condition on their higher jets is required. This includes the zero amplitude in one of the two channels.

The construction being tested has a genuine starting point. For two generic distinct ring radii the full equations $U=U_\rho=0$ on the circle are solvable with supergeometrically decreasing angular amplitudes, as in Proposition 52. The narrow bumps give smooth compact densities also, adjusting finitely many low indices if necessary. The failure shown here is a necessary compatibility for **any** actual zero surfaces after those first two equations, even allowing arbitrary changes of both angular amplitude sequences. The small contribution that defeats reality comes from the sine part of the outgoing free-space kernel.

## 2. The curvature test uses the actual field

At a transverse intersection a gradient annihilating both tangent planes is zero, also for complex $U$ by taking both quadratures. Hence
\[
                       U=U_\rho=0\qquad (x=0,\rho=R)
\]
on the open arc. The functions of angle are analytic there and around the whole circle, so these two equalities hold on the entire circle. Put
\[
              A(\phi)=U_{\rho\rho}(0,R,\phi),\qquad
              B(\phi)=U_{\rho\rho\rho}(0,R,\phi).
\]
The Helmholtz equation and evenness in $x$ give at the circle
\[
           U_{xx}=-A,\qquad U_{xx\rho}=-B-A/R .
\]
Take a point where $A\ne0$. The quadratic term in the meridian plane is $A((\rho-R)^2-x^2)/2$. Each surface cuts that plane in a smooth curve (the surface contains the angular tangent). Its tangent must be a zero line of the quadratic. Thus $\rho-R=\epsilon x+\Lambda x^2+O(x^3)$ with $\epsilon=\pm1$ and $\Lambda$ real. The cubic coefficient of $U$ on this curve gives
\[
                     \Lambda=\frac{B}{3A}+\frac1{2R}.             \tag{L3}
\]
Consequently $B/A$ must be real, wherever defined on the arc. In particular, with $w=e^{i\phi}$ and $f^\sharp(w)=\overline{f(1/\bar w)}$, we must have
\[
                         B A^\sharp=A B^\sharp .                 \tag{L4}
\]
This holds by angular analytic continuation if $A$ is not identically zero. The estimates below prove that fact and yield holomorphic continuations of these Laurent series on $0<|w|<\infty$. The continuation is used on the **jet functions**, not on the wall as a function of angle.

## 3. Controlling cancellation in exponential sums

A simple class of scalar sequences will keep track of the complete error, including under matrix inversion. Say $(h_n)$ has representation $\mathcal L$ if for every $T>0$, for all large integers $n$,
\[
       h_n=h_\infty+\int_{(0,T]}e^{-nt}\,d\mu_T(t)+O_T(e^{-nT})    \tag{L5}
\]
with a finite complex measure on $(0,T]$. In particular $h_n\to h_\infty$. The measure can depend on $T$ and has no atom at zero. Real sequences can use real measures. Any supergeometrically small error has this representation with vanishing constant and measure. Merely knowing a complete expansion in powers of $1/n$ would not be sufficient for the alternating sums below.

We record the closure properties used here, with proofs.

1. Sums and products preserve (L5). Interpret constants as atoms at zero, multiply by convolution, and discard the part beyond $T$. A reciprocal preserves (L5) when $h_\infty\ne0$. Divide out the constant and take the convolution geometric series for the remaining measure with alternating signs, restricted to $[0,T]$. For some fixed $n_0$ its norm in total variation weighted by $e^{-n_0 t}$ is less than one, by dominated convergence and no atom at zero. The series converges in that norm and hence in ordinary total variation on $[0,T]$. The convolution product agrees with the identity there. Beyond $T$ the error in the transform is $O_T(e^{-nT})$, using the finite measures on $[0,T]$. This also proves matrix inversion for a fixed size with invertible limiting matrix.
2. Analytic functions of $1/n$ near zero have (L5), by using for $j\ge1$
\[
             n^{-j}=\int_0^\infty e^{-nt}
                                \frac{t^{j-1}}{(j-1)!}\,dt.
\]
   The transformed Taylor series has at most exponential growth by Cauchy bounds. More generally a representation with a constant and a smooth kernel on $[0,T]$ depending holomorphically on a parameter in a fixed neighborhood allows substitution of a parameter analytic in $1/n$. Expand in $1/n$ and apply the same convolution with $t^{j-1}/(j-1)!$. The bounds are uniform on compact parameter sets by a geometric majorant on Taylor coefficients and the factorial denominator in the convolution. This argument also works after integrating over any fixed compact set of additional parameters with a finite measure. When needed one first works on $[0,T+1]$ and restricts, absorbing polynomial factors times $e^{-n(T+1)}$.
3. If $h(t)$ is smooth on every finite interval beginning at zero, then
\[
      \sqrt n\int_0^{T+1} e^{-nt} t^{-1/2} h(t)\,dt
\]
   has the form (L5) at length $T$, with constant $\sqrt\pi\, h(0)$. Indeed multiply the integral by $n$ times the Laplace transform of $t^{-1/2}/\sqrt\pi$. Up to $T+1$ the convolution is the smooth function
\[
                 \frac1{\sqrt\pi}
                \int_0^1\frac{h(tv)}{\sqrt{v(1-v)}}\,dv .
\]
   Integrate by parts once to remove $n$. Contributions from beyond $T+1$ are exponentially negligible at length $T$ by the explicit convolution bound. The same proof works with smooth kernels depending analytically on auxiliary parameters. Products of such representations have smooth kernels away from the constant atom, smoothly up to zero from the right, by ordinary convolution. A reciprocal with nonzero constant also has a smooth kernel in this case, as follows from the convolution equation for the inverse and differentiation of its Volterra integral. More explicitly, for a kernel bounded by $M$ on a finite interval its $j$-fold convolution is bounded by $M^j t^{j-1}/(j-1)!$ there. The inverse series gives a continuous kernel, and differentiation of the integral equation raises its regularity one order at a time.
4. For later use suppose $c_n(a)$ has a smooth-kernel representation as in item 3 with uniform derivatives in $a$ near an endpoint $a_i>0$, and is bounded uniformly for $0<a\le a_i$. For a fixed measure of the last type in §1 there is a nonzero real normalization $d_{in}$, independent of $\rho$, such that
\[
        \frac1{d_{in}}\int (a/a_i)^n c_n(a)\,d\mu_i(a)
              \quad\text{has (L5) with constant } c_\infty(a_i).   \tag{L6}
\]
   For an endpoint atom choose its mass for $d_{in}$. The other part becomes a finite measure at positive $t=\log(a_i/a)$, and convolution with the parameter-dependent kernels proves (L5), provided the kernels are uniform on every closed positive subinterval. Only such subintervals are needed at a specified length $T$. For a smooth density of order $l$ at the endpoint, its pushforward has density $b t^l+O(t^{l+1})$ near zero with $b\ne0$. Choose $d_{in}=b l!/n^{l+1}$. If that density is smooth on all positive radii, the transform of the weighted integral has a smooth kernel vanishing to order at least $l$ near zero. Its leading term there is $b c_\infty(a_i)t^l$, since convolution with the nonconstant kernel adds one degree. Integrating by parts $l+1$ times gives (L6).

   **Qualification for a nonsmooth remainder below the endpoint in the last case.** Multiplying a Laplace transform at a positive gap by $n^{l+1}$ need not preserve the finite-measure representation (L5) for every $T$. In this case use (L5) with the additional allowance of a finite sum of terms $n^j\int_{[\eta,T]}e^{-nt}\,d\mu(t)$, $j$ a nonnegative integer and $\eta>0$ a fixed gap. For this extended version allow the truncation error $O_T(n^{j_T}e^{-nT})$ for a fixed integer $j_T$ at each length. The polynomial degrees may differ with $T$. Their inclusion is harmless as follows. On any fixed length decompose a sequence into its smooth or finite-measure part and these positive-gap terms with an exponentially small remainder. Products of the extra terms add their gaps, and convolution with an ordinary measure preserves a positive gap. Inverting a sequence with nonzero limiting constant, first invert its ordinary part as in item 1 and then expand the remaining geometric series for only finitely many powers, until the gap exceeds $T+1$. All higher powers are $O_T(e^{-nT})$. Truncating the finite convolution terms at $T$ gives errors of the allowed polynomial times exponential form. A smooth cutoff isolates the smooth upper endpoint in (L6), leaving a measure with a fixed positive gap for the other terms. The estimates on the sums in §6 below allow these extra positive-gap terms, with a fixed extra polynomial factor for a truncation error harmless by the strict choices of $T$. This extended interpretation is needed only for nonsmooth remainders multiplied by such powers of $n$.

## 4. Two parts of the exact free-space kernel

Let
\[
       b_n=4^{-n}\binom{2n}{n},\quad
       \lambda=R^2/4,\quad d_n=\lambda^n/(n!)^2,\quad
       D_n=\partial_\rho+n/\rho,\qquad \kappa=2/R .
\]
The next estimates are for $n\to\infty$. We prove that, for $0\le j\le3$,
\[
 \frac{\left.D_n^j\int H_n(\rho,a)d\mu_{in}(a)\right|_{\rho=R}}
               {(a_i/R)^n b_n d_{in}}
         = C_{ji,n}+ i\, d_n\, n^j S_{ji,n},                       \tag{L7}
\]
where $d_{in}=1$ for the first two types of §1 and is as in (L6) for the last type. Both $C_{ji,n}$ and $S_{ji,n}$ are real and have (L5), with respective limits
\[
        c_i^{(j)}(R),\qquad \frac\pi2\kappa^j,\qquad
        c_i(\rho)=(\rho^2-a_i^2)^{-1/2}.
\]
In particular the leading sine factor does **not** depend on the chosen ring. Its small absolute size cannot be used to remove it from the physical calculation.

### 4.1. The cosine part

For one radius $a$ close to either fixed radius, denote by $C_n^0(\rho,a)$ the Laurent coefficient with kernel $\cos(\sqrt Q)/\sqrt Q$. For any fixed $T'>0$ we have
\[
  \frac{C_n^0(\rho,a)}{(a/\rho)^n}
      =\frac1\pi\int_0^{T'}e^{-nt}
          \frac{\cosh\sqrt{q(t)}}{\sqrt{q(t)}}\,dt+O_{T'}(e^{-nT'}),
  \qquad q(t)=(e^t-1)(\rho^2-a^2e^{-t}).                           \tag{L8}
\]
To check the contour, use $v=(a/\rho)w$ in the Laurent integral. Now
$Q=\rho^2(1-v)(1-(a/\rho)^2/v)$. Start on any circle with $(a/\rho)^2<|v|<1$. The square root from the real locus uses the two factors with their principal square roots there. Enlarge to $|v|=e^{T'}$ with a cut along $[1,e^{T'}]$. At $v=e^t$ the upper and lower boundary values of $1/\sqrt Q$ are $i/\sqrt{q(t)}$ and $-i/\sqrt{q(t)}$. The difference gives (L8), the endpoint at one has an integrable root singularity, and the outer arc gives the indicated remainder. The same bounds hold for $\rho$ near $R$, uniformly for $0<a\le a_2$ and also slightly beyond $a_2$. In the scaled variable $v$ the inner circle can be fixed. The formula is analytic in the parameters on slightly smaller complex neighborhoods, including the extension of the normalized coefficient to $a=0$, by the displayed factorization, and hence also applies after any fixed number of parameter derivatives.

The kernel in (L8) is $t^{-1/2}$ times a smooth function of $t$ with value $c(\rho,a)=(\rho^2-a^2)^{-1/2}$ at zero. Moreover
\[
            b_n=\frac1\pi\int_0^\infty e^{-nt}(e^t-1)^{-1/2}\,dt
\]
by the beta integral, or substitution $v=e^{-t}$ and the elementary trigonometric recurrence. Multiplication of both expressions by $\sqrt n$ and §3 with $T'=T+1$ show
\[
        \frac{C_n^0(\rho,a)}{(a/\rho)^n b_n}
                 \ \text{has (L5) with limit }c(\rho,a).
\]
The representation and its smooth kernels are uniform for parameter differentiation. Applying $D_n$ to $(a/\rho)^n$ times a function just differentiates the latter function after removal of the common factor. This proves the first part of (L7) for the ring.

### 4.2. The sine part

Use the exact normalized Bessel factor
\[
 J_n^*(v)=\frac{n! J_n(v)}{(v/2)^n}
     =1+\sum_{j\ge1}\frac{(-v^2/4)^j}{j!}\frac{n!}{(n+j)!}.
\]
The value at zero is defined by the series. The identity
\[
       \frac{n!}{(n+j)!}
          =\int_0^\infty e^{-nt}
                \frac{e^{-t}(1-e^{-t})^{j-1}}{(j-1)!}\,dt
\]
gives (L5) with constant one and a smooth kernel for bounded complex $v$, uniformly including derivatives on smaller compact sets. These formulas follow also by expanding the azimuthal Fourier coefficients of the exponential directly.

For the coefficient $S_n^0$ of $\sin(\sqrt Q)/\sqrt Q$ there is an exact formula
\[
  S_n^0(\rho,a)=
      \int_0^1 J_n(\rho\sqrt{1-v^2})J_n(a\sqrt{1-v^2})\,dv .
\]
Indeed the kernel is the average of $e^{i\omega\cdot(Y-Y')}$ on the unit sphere for planar vectors $Y,Y'$ of radii $\rho,a$. Use $v$ for the coordinate of $\omega$ normal to the plane. The azimuthal average pairs opposite Fourier indices of the two exponentials, cancelling their constant phases. Consequently
\[
  \frac{S_n^0(\rho,a)}{(a/\rho)^n b_n}
    =\frac{(\rho^2/4)^n}{(n!)^2}\,\mathcal S_n(\rho,a),\qquad
  \mathcal S_n=\frac1{b_n}\int_0^1(1-v^2)^n
                 J_n^*(\rho\sqrt{1-v^2})J_n^*(a\sqrt{1-v^2})\,dv .
\]
With $t=-\log(1-v^2)$ the measure is $e^{-t}dt/(2\sqrt{1-e^{-t}})$. After the change of variables the numerator integral is a Laplace transform of $t^{-1/2}$ times a smooth kernel at finite $t$, of leading coefficient $1/2$. In detail, for each $t$ the product of the two $J_n^*$ factors is one plus the transform in a second variable $s$ of a smooth kernel $b(t,s)$ with uniform bounds on compact parameter sets. This follows from the factorial formula and one convolution. The contribution of the second kernel to the transform at variable $\tau=t+s$ has density
\[
         \int_0^\tau\frac{e^{-t}}{2\sqrt{1-e^{-t}}}
                        b(t,\tau-t)\,dt .
\]
It is $\tau^{1/2}$ times a smooth function by scaling the integration interval. The tails past any enlarged fixed length are negligible as in §3, using the bounded arguments of the Bessel factors and the explicit exponentially decaying kernels in $s$ up to a fixed polynomial. Thus $\mathcal S_n$ has (L5) with limit $(\sqrt\pi/2)/(1/\sqrt\pi)=\pi/2$, uniformly with derivatives. After removing $(a/\rho)^n$, differentiating the factor $(\rho^2/4)^n$ $j$ times gives the leading multiple $n^j(2/\rho)^j$, with the falling factorial correction a polynomial in $1/n$ after normalization. Derivatives of $\mathcal S_n$ of positive order cost lower powers of $n$ in this normalization. This proves the second part of (L7) for the ring.

### 4.3. The profiles in §1

For fixed profiles apply (L6) to both parts just calculated. For the narrow bumps, substituting $a=a_i+v/(n+1)^2$ leaves the factor
\[
         (a/a_i)^n
          =\exp\!\left(n\log(1+v/(a_i(n+1)^2))\right),
\]
analytic in $1/n$ at zero with value one, uniformly on the fixed compact support in $v$. The parameter version of §3 applies under the bump integral. This proves (L7). In particular it does not replace a narrow bump by a delta measure at the precision of the small sine term.

## 5. What the first two traces force in every large angular order

Normalize a Fourier coefficient of order $m$ by $i^n(R/2)^n/n!$, $n=|m|$. This works for both signs of $m$, since the coefficient of $e^{i\rho\cos\phi}$ is $i^n J_n(\rho)$. For the incident term define
\[
          p_{j,n}=\frac{D_n^j J_n(R)}{(R/2)^n/n!},
\]
where the derivative acts before evaluation. Then $n^{-j}p_{j,n}$ is real with representation (L5) and limit $\kappa^j$. This follows as in §4.2 from the factor $(\rho/2)^n J_n^*(\rho)$, with $D_n=\partial_\rho+n/\rho$.

Absorb the radius normalizations of (L7) and the incident normalization into the two complex coefficients $u_{1n},u_{2n}$. Suppress the index $n$ on row vectors $C_j,S_j$ from (L7). The zero value and first derivative become the two exact scalar rows
\[
          p_{j,n}+(C_j+i d_n n^j S_j)u_n=0,\qquad j=0,1 .          \tag{L9}
\]
The limiting real matrix $M$ has columns $(c_i(R),c_i'(R))^t$. It is invertible since $c_i'(R)/c_i(R)=-R/(R^2-a_i^2)$ differ. Thus the rows determine $u_n$ uniquely at all large orders, with the same answer for $m=n,-n$. In particular the high angular amplitudes cannot be chosen independently after these equations.

By (L5) and matrix inversion, $\Re u_n/n$ has a representation with real limit $v=(v_1,v_2)^t$ satisfying
\[
                      M v=(0,-\kappa)^t.
\]
We have $v_1+v_2\ne0$, since the first row entries of $M$ are nonzero and distinct. Also $\Im u_n/(d_n n^2)$ has (L5) and is bounded. Indeed the imaginary parts of (L9) give exactly
\[
      \begin{pmatrix}C_0\\ C_1\end{pmatrix}\frac{\Im u_n}{d_n n^2}
           =-\begin{pmatrix}S_0/n\\ S_1\end{pmatrix}
                       \frac{\Re u_n}{n}.
\]
This last identity is important because estimates with an absolute supergeometric error alone could lose the whole imaginary term.

Let $a_n,b_n^{\rm jet}$ be the normalized coefficients of $A,B$, respectively, using the same $i^n(R/2)^n/n!$ convention. The normalized $D_n^2$ row equals $a_n$ by the two zero traces. For the third row subtract $3n a_n/R$ from the normalized $D_n^3$ row to obtain $b_n^{\rm jet}$. It follows that
\[
 \begin{array}{ll}
   \Re a_n=n^2\alpha_n, &\Im a_n=d_n n^3 \beta_n,\\
   \Re b_n^{\rm jet}=n^3\gamma_n, &\Im b_n^{\rm jet}=d_n n^4\eta_n ,
 \end{array}                                                       \tag{L10}
\]
where all four real sequences have (L5), with
\[
 \alpha_\infty=\kappa^2,\qquad \beta_\infty=\tfrac\pi2\kappa^2(v_1+v_2)\ne0,
 \qquad \gamma_\infty=-\kappa^2/R,\qquad \eta_\infty=-\beta_\infty/R .
                                                                    \tag{L11}
\]
For example, the imaginary part of the second row is $C_2\Im u_n+d_n n^2 S_2\Re u_n$. Division by $d_n n^3$ gives the nonzero limit in (L11). The third row before the subtraction has corresponding limits $\kappa^3$ and $\tfrac\pi2\kappa^3(v_1+v_2)$. This proves (L10)–(L11), including the sign of the third derivative. In particular $A$ is not identically zero, and the Fourier series of the actual jet functions and their reflected conjugates converge holomorphically on $\mathbb C\setminus\{0\}$, since their coefficients are bounded by a polynomial times $(R/2)^n/n!$.

The conditional calculation is not based on a failure to fit (L9). Indeed solving these rows at high $n$ gives amplitudes $c_{im}$ bounded by a polynomial times $(R^2/(2a_i))^n/n!$, by (L7) and $b_n\asymp n^{-1/2}$. In particular for the shrinking smooth bumps every fixed spatial derivative of the high-order density converges absolutely, since differentiation and the bump normalization cost only additional fixed powers of $n$. For completeness the two low-order rows can also be paid for generic ring radii. Fix any one $n$. As $a\uparrow R$ with $h=R-a$,
\[
  H_n(R,a)=\frac{1+o(1)}{\pi R}\log(1/h),\qquad
  \partial_R H_n(R,a)=-\frac{1+o(1)}{\pi R h},
\]
where the derivative keeps $a$ fixed. In the Fourier integral localize at angular difference zero and set $v=2\sqrt{Ra}\sin(\phi/2)$. The singular integral has weight $1/(2\pi\sqrt{Ra})$ at zero against $(h^2+v^2)^{-1/2}\,dv$. The error from the smooth weight after subtracting its value is bounded, and its derivative against this kernel or the differentiated kernel is $O(1+|\log h|)$. The difference of the exponential kernel from this singular kernel is bounded with bounded first radial derivative. These estimates give the two displayed leading terms by elementary integration on a fixed short $v$ interval. Thus the two rows as functions of $a$ cannot be proportional. The two-radius determinant at that $n$ is analytic and nontrivial on $0<a_1<a_2<R$. The complement of its zero set is open dense. Intersecting those open dense sets over countably many $n$ leaves a dense set of radius pairs, and the finitely many low angular orders can also be fitted with sufficiently narrow smooth bumps by continuity. The obstruction is to extending such a fit to a real zero wall.

## 6. An alternating sum that detects the small sine component

We need estimates for the complete sums, including possible cancellations. We prove them here. Let $h_n$ have (L5), allowing the fixed positive-gap terms in §3 when present. Finitely many omitted indices contribute only fixed polynomials. For every fixed integer $p\ge0$ write
\[
      E_{p,h}(X)=\sum n^p h_n X^n/n!,\qquad
      W_{p,h}(Y)=\sum n^p h_n Y^n/(n!)^3 .
\]
For real $X\to+\infty$ we have
\[
 \begin{split}
 E_{p,h}(X)&=(h_\infty+o(1))X^p e^X,\\
 |E_{p,h}(-X)|&=O(e^{X/2}),\\
 |W_{p,h}(Y)|&\le C(1+Y)^p e^{3Y^{1/3}} \quad (Y\ge1).
 \end{split}                                                       \tag{L12}
\]
For the first bound use $h_n\to h_\infty$ and the identity $\sum n^p X^n/n!=e^X P_p(X)$ with monic polynomial $P_p$ of degree $p$, by repeated $X\partial_X$. For the second take a fixed length with $e^{-T}<1/4$. Each measure term sums by this polynomial identity at $-X e^{-t}$, bounded by a fixed polynomial in $X$ also for the extra fixed powers of $n$. The error contributes at most $O((1+X)^p e^{X/4})$. For the third, use boundedness of $h_n$ and majorize the sum by the triple product of two ordinary exponential series with one $p$-th moment exponential series, all at $Y^{1/3}$. This contains all the required diagonal terms.

The key estimate, for $r\to+\infty$, is
\[
 W_{p,h}(-r^3)=
    \frac{r^{p-1}e^{3r/2}}{\pi\sqrt3}
       \left[
          h_\infty\cos\left(\frac{3\sqrt3}{2}r+(p-1)\frac\pi3\right)
                      +o(1)\right].                               \tag{L13}
\]
First take $h_n=1$ for all orders, using $0^0=1$ for the constant term. With $u=r e^{i\theta}, v=r e^{i\varphi}$ the exact integral is
\[
    \frac1{(2\pi)^2}\int_{[0,2\pi]^2}
       e^{u+v-r^3/(uv)} P_p(-r^3/(uv))\,d\theta\,d\varphi .
\]
Indeed the angular averages select the equal powers in the three exponential series. The phase divided by $r$ is
$\Phi=e^{i\theta}+e^{i\varphi}-e^{-i(\theta+\varphi)}$.
Its real part has maximum $3/2$ precisely at $\theta=\varphi=\pm\pi/3$ modulo $2\pi$. To see this put $a=(\theta+\varphi)/2,\ b=(\theta-\varphi)/2$, so the real part is $1+2\cos a\cos b-2\cos^2a\le3/2$, with equality requiring $|\cos a|=1/2$ and $\cos b=\operatorname{sgn}(\cos a)$. At the two points, with $\zeta=e^{\pm i\pi/3}$, the full complex gradient vanishes, the phase is $3\zeta$ and the Hessian is
\[
                 -\zeta\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\]
In a small fixed neighborhood the real part drops at least quadratically. Rescale the deviations by $\sqrt r$ and divide out $r^{p-1}e^{3r\zeta}$ from the corresponding integral. The integrands converge under a fixed Gaussian majorant, with amplitude limit $\zeta^p$. The two-dimensional Gaussian integral is $2\pi/(\sqrt3\,\zeta)$ by diagonalization and continuation from positive real Gaussian coefficients into the right half-plane. Thus the contribution is
\[
           r^{p-1}e^{3r\zeta}
                 \left(\frac{\zeta^{p-1}}{2\pi\sqrt3}+o(1)\right).
\]
The complement is exponentially smaller. Addition proves (L13) for this constant sequence and a bound by $C_p r^{p-1}e^{3r/2}$ for all $r\ge1$.

For general $h_n$ choose a fixed representation length $T$ with $3e^{-T/3}<3/2$. The error in (L5) contributes $o(r^{p-1} e^{3r/2})$ by the positive-series bound at $r^3 e^{-T}$. The measure part contributes the integral of the constant-sequence expression at $r e^{-t/3}$. For $0<t\le T$ each such expression is $o(r^{p-1}e^{3r/2})$ at fixed $t$, with uniformly bounded ratio for large $r$. Dominated convergence and the absence of a zero atom give a negligible contribution. The extra positive-gap terms, when present, replace $p$ by $p+j$ but $t\ge\eta>0$, so the exponential gap dominates every fixed power. This establishes (L13). In particular the oscillation at leading order is retained even in the presence of the full kernel error.

## 7. The contradiction with real curvature

Evaluate (L4) at $w=-2iX/R$ for real $X\to+\infty$, and put $r=(\lambda X)^{1/3}$. For $A$ the positive-index high terms are
\[
        E_{2,\alpha}(X)+ i W_{3,\beta}(\lambda X).
\]
For $A^\sharp$ the corresponding terms are
\[
        E_{2,\alpha}(-X)- i W_{3,\beta}(-\lambda X).
\]
Indeed $i^n(R/2)^n w^n=X^n$ and coefficient conjugation on $|w|=1$ reverses the Laurent index. The high coefficients at opposite indices agree by (L9). The negative-index tails at this argument are bounded because $|1/w|\to0$, and all unprescribed low modes contribute at most a fixed polynomial in $X$. The same formulas hold for $B,B^\sharp$ with $(2,\alpha),(3,\beta)$ replaced by $(3,\gamma),(4,\eta)$.

Equations (L10)–(L12) now give at this argument, writing $J=B/A$,
\[
      \Re J=-X/R+o(X),\qquad
      |\Im J|\le \exp(-X+O(X^{1/3}+\log X)),\qquad
      |\Re A^\sharp|\le C e^{X/2}.                                \tag{L14}
\]
The first two estimates use a denominator with real part $(\kappa^2+o(1))X^2 e^X$. The imaginary parts of the high terms on the indicated ray come only from the $W$ sums, since the four sequences in (L10) are real. Take an unbounded sequence of $r$ for which the cosine for $p=3$ in (L13) is one, and use $X=r^3/\lambda$. By $\beta_\infty\ne0$, (L13) gives
\[
       |\Im A^\sharp|\ge c r^2 e^{3r/2},\qquad
       |\Im B^\sharp|\le C r^3 e^{3r/2} .                          \tag{L15}
\]
These bounds absorb the arbitrary low-mode polynomials. On the other hand (L4) would give
\[
             \Im B^\sharp=(\Re J)\Im A^\sharp
                                      +(\Im J)\Re A^\sharp .
\]
The last term tends to zero by (L14), whereas the first term has magnitude at least $c' r^5 e^{3r/2}$ on this sequence. This contradicts (L15) and proves the theorem.

In particular the real part of the free-space kernel, which controls the large angular coefficients of the source fit, does not on its own detect this incompatibility. The sine part and the two signs of the actual incident angular spectrum have both been used. No analytic cutoff in the number of angular modes can certify the contradiction at (L15).

## 8. A different obstruction at arbitrary planar seams

This test applies without the two radial profiles. Let a true crossing of two smooth zero sheets of one Helmholtz field have a nonempty seam arc in a plane parallel to the incidence direction. Suppose some nonzero real quadrature of the field there is the restriction of
\[
                   H(x)=\cos(z+\alpha)+
                        \int_{S^2} e^{i\theta\cdot x} g(\theta)
                                                    \,d\sigma(\theta)
\]
with $g\in L^1(S^2)$, after rotating and translating coordinates so that the plane is $x=0$ and absorbing the constant incident phase. Then this crossing is impossible. The argument adapts the proper-projection observation of historical Proposition 29 to the critical set of a **standing** quadrature on a plane.

Indeed let $h(y,z)=H(0,y,z)$. On the seam $h=h_z=0$ because the original field and gradient vanish there. Both functions are entire in $(y,z)\in\mathbb C^2$. On each strip $|\Im y|\le M$, for $|\Im z|\to\infty$ the Herglotz term divided by $e^{|\Im z|}$ is $o(1)$, uniformly in all real parts. This follows by dominated convergence with weight $e^M e^{-|\Im z|(1\pm\theta_z)}$, whose exceptional pole has area zero. The same holds for the $z$ derivative. The incident cosine and sine each have magnitude comparable to $e^{|\Im z|}$ at the two imaginary ends. With both imaginary parts bounded, the Herglotz terms for $h$ and $h_z$ tend uniformly to zero as $|(\Re y,\Re z)|\to\infty$. For an elementary justification project the absolutely continuous spherical measure to the $(\theta_y,\theta_z)$ disk. Its density belongs to $L^1$ by change of variables on the two hemispheres. The bounded imaginary translation weights form a compact family in $L^1$, so the usual Fourier decay and a finite-net argument apply. Since $\cos^2(z+\alpha)+\sin^2(z+\alpha)=1$, joint zeros are bounded on each such strip.

The projection of the joint zeros to the complex $y$ line is therefore closed, with finite fibres because neither individual entire slice in $z$ is the zero function. It is locally cut out by one holomorphic resultant. To see this, at a given $y_0$ take a circle in the $z$ plane enclosing all possible joint roots for $y$ near $y_0$ and avoiding individual roots at $y_0$. On a smaller neighborhood both functions are nonzero on the contour. The argument principle gives constant root counts and holomorphic power sums there, hence monic root polynomials with holomorphic coefficients by the elementary symmetric identities. Their resultant vanishes exactly for a joint root, with no roots interpreted as the constant polynomial one. Thus if the projection has an accumulation point it contains a neighborhood of that point. By connectedness the existence of a nonempty such neighborhood forces the whole complex line, using the same local argument at any boundary point of the interior. This is impossible for large real $y$. A seam arc has a projection with an accumulation point since it contains infinitely many points and each fibre is finite. This proves the test.

In particular a compact planar source of one fixed complex phase times any real compact distribution cannot produce the crossing. Rotate the total by a constant scalar of modulus one so that the source becomes real and take the imaginary part. The sine kernel divided by distance equals the spherical plane-wave average, so this projection has precisely the displayed entire form with a smooth angular density. This argument also applies whenever the measured FF4 admits an entire standing quadrature. In that case the outgoing and incoming parts of the specified real projection agree outside an enclosing ball with an entire Herglotz wave plus the real projection of the incident plane. Equality propagates to the crossing in a connected actual fluid. For the compact layer application the identity holds directly off the source. No circular shape or global star parameter is needed in this part.

## 9. Scope in the physical half-turn problem

If a compact source inside the common material produced two legal zero walls and the field (L1) were even under the half-turn, restriction to either own exterior would give the correct plane-wave total by exterior uniqueness. The equal far field would then be the actual one, with no unidentified source in a fluid. The theorem excludes this route for all the profiles in §1 if the exchanged walls cross on the stated circle, even if the portions away from that circle are nonradial or folded. In fact the field need only supply the two zero sheets near the arc itself. Section 8 is a separate test on unrestricted angular and radial dependence subject to its standing-projection condition.

The proof leaves open a general complex density with additional independent radial variation at high angular orders, a noncircular seam without a standing quadrature, and nonplanar sources. With three unrestricted radial amplitudes per angular mode, (L9) no longer determines the complete high-order response used in (L10). The analysis of the two-profile construction supplies no lower bound on the size or phase structure of every such additional amplitude. It does not imply half-turn symmetry of an obstacle from symmetry of the measured pattern in general.

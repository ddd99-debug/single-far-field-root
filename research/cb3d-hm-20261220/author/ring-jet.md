# A single finite angular jet test for any finite number of interior rings

HM author result. We use the actual outgoing ring representation (S1) of rings.md, with arbitrary complex finite-order periodic distributions on $N$ distinct concentric circles. No decay or symmetry of the source Fourier coefficients is imposed. We use only the outer observation circle, and do not prescribe the aperture traces in the hidden component. The inner wall and both distant caps may vary.

## 1. Statement

Take $0<c_1<\cdots<c_N<b$ and the axis $x$. Near $r=b$, write
$$
            S=(r-b)/b,\qquad X=x/b.
$$
Suppose a real smooth zero wall for (S1) has the local graph
$$
             X=G(S,\phi)=\sum_{\ell=1}^J g_\ell(\phi)S^\ell
                            +O(S^{J+1}) .                           \tag{W1}
$$
Assume $g_1$ is a nonzero constant. Constancy is automatic at a transverse finite nonzero slope. Indeed the least nonzero transverse degree is finite by analytic Cauchy uniqueness, and the leading term is harmonic in $(S,X)$, even in $X$. Thus $\cos(m\arctan g_1)=0$ on a dense open set for some fixed integer $m$. The slope is continuous on a connected circle. To see that the nonzero set is dense here, the transverse coefficient is analytic along the circle because the field is analytic off the supports.

For $N\ge2$ impose the following **finite** condition. For some integer $L\ge1$, take $J=2L(N-1)$. Suppose each $g_\ell$, $1\le\ell\le J$, is a trigonometric polynomial and, writing $d_\ell$ for its degree and omitting each identically zero entry,
$$
 \max_{1\le\ell\le J}\frac{1+d_\ell}{\ell}
          =\max_{1\le\ell\le L}\frac{1+d_\ell}{\ell}.                \tag{W2}
$$
There is no assumption on higher jets or on the size of the coefficients. For example $d_\ell\le\ell-1$ through order $2(N-1)$ suffices by $L=1$. More generally any finite polynomial in $S$ with arbitrary trigonometric polynomial coefficients and the given slope satisfies the test, by taking $L$ at least its degree in $S$ and allowing arbitrary changes beyond $J$. The graph need not have a rotational patch.

**Conclusion.** Every density in (S1) satisfies a Fourier bound $C D^{|m|}/|m|!$. Hence such a zero wall cannot be a legal physical completion of the distinct mirror pair of rings.md. The first assertion uses no global wall geometry. For the second one needs the full legal body, its distinct legal reflection, all carriers inside the common material, and the global trace and illumination of (S1) as in rings.md §1. The last implication is exactly rings.md §4 and its compact-cut dependency R191. The case $N=1$ already follows from (S4) and the zero trace on the circle by taking a single high-order mode at a time.

The proof uses a polynomial matrix on radial derivatives whose columns are independent in every complex angular shift. Several order-dependent changes of scale are needed for (W2) when a single jet coefficient has high angular degree. The number $N$ is fixed throughout. No bounds uniform as $N\to\infty$ are claimed.

## 2. The outgoing finite-dimensional radial data

Let $W=U-p$ be the given sum of layers and let $W_m(S,X)$ be its angular coefficient at $m\to+\infty$. The negative sequence is handled at the end. Write $\kappa=kb$,
$$
   D_m=(1+S)^m W_m,\qquad
   a_{i,m}=m^{-i}\partial_S^iD_m(0,0),\qquad 0\le i<N ,
$$
where $(0,0)$ denotes the two transverse variables. Put $a_m=(a_{0,m},\ldots,a_{N-1,m})$. The incoming plane is excluded from this vector. By (S4), with $d_m^*=4^{-m}\binom{2m}m$,
$$
 \partial_S^iD_m(0,0)=\sum_{j=1}^N
       d_m^* (c_j/b)^m\lambda_{j,m}
          \left[\partial_S^i(b^2(1+S)^2-c_j^2)^{-1/2}\big|_{S=0}
                                                    +O_i(m^{-1})\right].
                                                                    \tag{W3}
$$
This is true for every fixed $i$ and retains the full complex outgoing kernel. The leading matrix for $0\le i<N$ is invertible by the Vandermonde argument of rings.md §3. In detail one can first differentiate in $b^2(1+S)^2$ at $b^2$ instead. This is an invertible triangular change. Extraction of the order $-1/2$ factors from the columns and nonzero factors from rows leaves powers of the distinct numbers $(b^2-c_j^2)^{-1}$.

Consequently $a_m$ is bounded and even exponentially decreasing because the input density coefficients grow at most polynomially. For every fixed $i\ge N$,
$$
         |m^{-i}\partial_S^iD_m(0,0)|
                       \le C_i m^{-1}\|a_m\| .                      \tag{W4}
$$
Indeed the scaled source entries in (W3) are bounded by $C m^{N-1}\|a_m\|$. All of these maps are linear in the vector $a_m$ for high $m$, regardless of exceptional low modes.

In variables $Z=mS,\ Y=mX$ put $\mathcal D_m(Z,Y)=D_m(Z/m,Y/m)$. The exact axisymmetric Fourier equation with its cylindrical weight becomes
$$
   \partial_Y^2\mathcal D_m=
      -\partial_Z^2\mathcal D_m+
      \frac{2-1/m}{1+Z/m}\partial_Z\mathcal D_m
                          -\frac{\kappa^2}{m^2}\mathcal D_m .       \tag{W5}
$$
Every layer is even in $X$. Through total degree $J$ at zero,
$$
  \mathcal D_m(Z,Y)
    =\sum_{i=0}^{N-1}a_{i,m}\Omega_i(Z,Y)
            +O_J(m^{-1}\|a_m\|),\qquad
  \Omega_i(Z,Y)=\sum_{h=0}^i\frac{Y^{2h}}{(2h)!}
                 (2\partial_Z-\partial_Z^2)^h\frac{Z^i}{i!}.        \tag{W6}
$$
The error denotes a bound on each Taylor coefficient through that total degree. For the plane data this is (W4), with exact retained rows. Successive use of (W5) gives all even normal derivatives by the indicated limiting operator with $O_J(m^{-1})$ coefficient errors. Each recursion uses derivatives of no greater total order, so a fixed finite calculation suffices. The odd derivatives are zero. In particular $\Omega_i$ has top $Y$ term $2^iY^{2i}/(2i)!$, and the coefficient of $Y^{2h}$ has $Z$ degree at most $i-h$.

## 3. Radial rows as finite shifts

Let $0\le\sigma\le1$, and fix a large real $A>1$ to be chosen once. Use the weights and variables
$$
  B_m^\sigma=(m!)^\sigma A^{-m},\qquad b_m^\sigma=B_m^\sigma a_m,\qquad
  \rho=\max_{\ell\le J}\frac{1+\sigma d_\ell}{\ell}\ge1.           \tag{W7}
$$
The superscript on $B_m^\sigma$ denotes the chosen weight, including the factor $A^{-m}$. Initially boundedness of the weighted vector is known only at $\sigma=0$.

Take the $n$th angular coefficient of the full trace on (W1), multiply by $(1+S)^n$, and take its first $J+1$ Taylor rows after $S=n^{-\rho}\tau$. Multiply all rows by $B_n^\sigma$. For large $n$ only $m=n-j>0$ with bounded $|j|$ occur because the graph coefficients through degree $J$ have finite angular support and $G(0,\phi)=0$. For the scattered column the exact contribution of that $m$ to the rows, before the factor $B_n^\sigma$, is given through degree $J$ by extracting the $j$th angular coefficient of
$$
               (1+S)^j\mathcal D_m(mS,mG(S,\phi)).
$$
In particular this is a finite system of shifts valid for the entire infinite tail. It was obtained by differentiating the zero trace at the circle. Normal Fourier convergence there and of each fixed derivative follows from the separation of the real sources, or directly from (W3)–(W5).

Write $g_{\ell,j}$ for the coefficient at frequency $j$. In expanding the preceding expression, each factor from $mG$ contributes
$$
        (m/n)n^{1-\rho\ell}g_{\ell,j'}\tau^\ell
$$
at frequency $j'$. The total weight ratio is
$$
        B_n^\sigma/B_{n-j}^\sigma
                         =n^{\sigma j} A^{-j}(1+O_J(n^{-1})).
$$
Here and below constants may depend on all the fixed frequencies in (W1). Distribute the powers $n^{\sigma j}A^{-j}$ among the factors according to their individual frequencies $j'$. Every exponent $1-\rho\ell+\sigma j'$ is nonpositive, since $j'\le d_\ell$. The remaining input $mS$ is $(m/n)n^{1-\rho}\tau$ and the factor $(1+S)^j$ has constant term one and all other coefficients $O(n^{-\rho})$. Thus the error in (W6) is still bounded at the weighted level by $O(n^{-1})$ times the relevant weighted input. This step is why extracting the radial power before computing the angular shifts is useful.

For a Laurent variable $z$ define
$$
 H(\tau,z)=
      \sum_{1-\rho\ell+\sigma j=0}
                    g_{\ell,j}A^{-j}z^j\tau^\ell,\qquad
 Z_*(\tau)=
      \begin{cases}\tau&\rho=1,\\0&\rho>1.\end{cases}
$$
The sum is taken over the finite given coefficients. Let $M(z)$ be the $(J+1)$-by-$N$ matrix with $i$th column the coefficients in $\tau$ through order $J$ of
$$
                       \Omega_i(Z_*(\tau),H(\tau,z)).
$$
Write $\mathscr S$ for the backward shift $(\mathscr S b)_n=b_{n-1}$. For each fixed $\sigma$ the equations become
$$
      (M(\mathscr S)b^\sigma)_n+\sum_{|j|\le h}R_{n,j} b_{n-j}^\sigma
                = B_n^\sigma f_n,\qquad
                   \|R_{n,j}\|\le C n^{-\varepsilon}.             \tag{W8}
$$
Here $h$ is finite and $\varepsilon>0$ may depend on $\sigma$. All strictly negative powers of $n$ arising above have a positive gap from zero at this fixed $\sigma$. The right side is the negative of the specified plane contribution, with
$$
                        \|f_n\|\le C D^n/n! .                      \tag{W9}
$$
Indeed before weighting it consists of the first $J+1$ coefficients of
$-(1+S)^n i^n J_n(\kappa(1+S))$ at the displayed scale. On $|\tau|\le1$ and $\rho\ge1$ the Bessel series gives the claimed bound with $D$ independent of $\sigma$. Choose $A>2D$. The fixed unit plane is essential in (W9).

## 4. Full rank on every nonzero complex shift

First suppose the maximum in (W2) is strictly greater than one. For every fixed $\sigma$, $M(z)$ has rank $N$ at every complex $z\ne0$.

If $\rho=1$, then $\sigma<1$. No $\ell>L$ can be active. Indeed at $\sigma=1$ its ratio is at most that of a maximizing index at most $L$, and at $\sigma=0$ it is strictly smaller than that same index's ratio. Interpolation preserves strict inequality for $\sigma<1$. The polynomial $H$ therefore has degree at most $L$ in $\tau$, and its linear term is $g_1\tau$. For fixed nonzero $z$ let its actual degree be $d\ge1$. By (W6) the polynomial $\Omega_i(\tau,H)$ has degree exactly $2id$, since for $h<i$ one has
$$
                       2hd+i-h<2id .
$$
The leading term is nonzero and all these degrees are at most $J$. They are distinct.

If $\rho>1$, then $\sigma>0$. Every active coefficient has $j=d_\ell$, with at least one maximizing $\ell\le L$ by the same interpolation and (W2). This uses reality of (W1) so the positive top frequency is present. The polynomial $H(\cdot,z)$ has first nonzero degree $\ell_0\le L$ for all $z\ne0$. The polynomials $\Omega_i(0,H)$ are related by a constant invertible triangular transformation to the powers $H^{2i}$, because their top coefficients are $2^i/(2i)!$. Those powers have distinct initial degrees $2i\ell_0\le J$. This gives rank even if tied higher terms of $H$ exceed degree $L$.

There is consequently a Laurent polynomial matrix $Q(z)$ with
$$
                               Q(z) M(z)=I_N .                       \tag{W10}
$$
In fact, after clearing monomial denominators, the maximal minors have no common zero other than possibly zero. Their polynomial greatest common divisor is a monomial up to a unit. Bézout's identity and the adjugates of the square minors give (W10) after allowing division by a monomial. No pointwise inverse with unbounded shift range is used.

## 5. Transfer between weights

Apply $Q(\mathscr S)$ to (W8) at sufficiently large indices. This gives
$$
    b_n^\sigma+\sum_{|j|\le h'}E_{n,j} b_{n-j}^\sigma
                 =\big[Q(\mathscr S)(B^\sigma f)\big]_n,\qquad
                \|E_{n,j}\|\le C' n^{-\varepsilon},              \tag{W11}
$$
with a new finite $h'$. The left-inverse identity is an algebraic identity of finite shifts and uses no prior boundedness at this weight.

Choose $\eta>0$ so small that $h'\eta<\varepsilon/2$. For any $\sigma'$ within $\eta$ of $\sigma$ in $[0,1]$, multiply (W11) by $(n!)^{\sigma'-\sigma}$, placing the corresponding factor at each shifted input to use $b^{\sigma'}$. The coefficients next to the shifted inputs are then $O(n^{-\varepsilon/2})$. The right side stays bounded. Each contributing shifted entry is bounded by
$$
        C n^{C'} (n!)^{\sigma'-1}(D/A)^n
$$
after changing the constants, by (W9) and finiteness of the shifts. This is a conjugation of **the same system** (W11) and does not recompute $\rho$.

Choose a large tail cutoff for which the sum of the error norms is below $1/2$. Move the finitely many inputs below the cutoff to the right side at their actual known values with the applicable weights. At each such $\sigma'$ there is exactly one bounded solution of the resulting tail system by the geometric inverse series on $\ell^\infty$. Suppose the true coefficients are known bounded at some $\sigma_0$ within the neighborhood. For any larger $\sigma_1$ in that same neighborhood, solve the bounded system there and divide the solution by $(n!)^{\sigma_1-\sigma_0}$. The result is bounded and solves the system at $\sigma_0$ with the same true lower data. By uniqueness it is the true sequence there. This proves boundedness of the true sequence at $\sigma_1$. Only necessity of (W11) for the true sequence is required.

The neighborhoods just constructed cover $[0,1]$. Compactness gives a finite partition with each closed subinterval contained in one of them. Starting at $\sigma=0$ and using the transfer on successive subintervals reaches $\sigma=1$.

### The endpoint case with no degree excess

Suppose instead $d_\ell\le\ell-1$ for all retained nonzero rows. Here one may take $\rho=1$ throughout. Use just the constant matrix $M_0$ of coefficients of $\Omega_i(\tau,g_1\tau)$. Its rank is $N$ by the degree computation in §4 and $2(N-1)\le J$. Fix a constant left inverse. In the weighted expansion of §3 all terms containing a higher graph coefficient have a strictly negative power of $n$ uniformly for $0\le\sigma\le1$, except possibly terms with positive total shift $j$. More explicitly the power from the graph factors is
$$
                      \sigma j-\sum_{\rm factors}(\ell-1)
$$
and the sum is at least one if any higher coefficient occurs. For $j\le0$ the power is then at most $-1$. For $j>0$ it is at most zero and the weight supplies $A^{-j}$. The remaining terms from (W6), from $(1+S)^j$ and from $m/n$ have their additional $O(1/n)$ errors for fixed $A$. There are only finitely many contributions. Increase $A$ first, then the tail cutoff, to make the sum of the error norms after the constant left inverse below $1/2$ at both $\sigma=0$ and $\sigma=1$. The two systems differ only by conjugating the exact equations by the factorial weight, since $\rho$ and the left inverse are fixed. The same uniqueness argument transfers directly from zero to one. This avoids any assertion of Laurent polynomial rank for a larger set of tied endpoint coefficients.

## 6. Returning to the physical question

At $\sigma=1$ we have $\|a_m\|\le C A^m/m!$. The inverse estimate after (W3) gives
$$
       |\lambda_{j,m}|\le
            C (d_m^*)^{-1}(b/c_j)^m m^{N-1} A^m/m!
                       \le C' (D')^m/m!
$$
for positive $m$. Replacing $\phi$ by $-\phi$ proves the same statement for negative $m$, since the plane is unchanged and the real graph has the same degrees after reflection. Increase the constants to include all remaining modes.

As detailed in rings.md §4, these bounds give the linear exponential growth in complex azimuth of the actual outgoing germ at large radial coordinate and its conjugate counterpart. The compact-cut argument in R191 then forbids any transverse angular patch on a complete physical wall. A rotational wall and its distinct reflection would have the rotated nonaxial incidence family and the impossible infinite-dimensional fixed-eigenvalue room. Thus no such completion exists. This last step uses the exterior germ, legitimate material, and actual connected own exterior. A formal wall on only an open patch does not supply these hypotheses.

Conditions (W1)–(W2) are assumptions on a finite set of real wall jets. The theorem does not conclude that analytic walls have those trigonometric degrees. Neither arbitrary analytic angular dependence at the first bending row nor an unbounded number of independent support circles is covered.

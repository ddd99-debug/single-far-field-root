# NPY33-2. A strict power-window threshold for arbitrary signed coefficients on fixed wall channels

Use the actual operator, incidence and norm of NPY33-1 and N231. Fix any finite-dimensional complex space $W\subset C^\infty(\partial B)$, without any spectral or geometry restrictions. At every integer $j$ in a window $n\le j\le N$ choose an arbitrary density $h_j\in W$, allowing complex cancellations between all orders and channels. Let
\[
      v=\sum_{j=n}^{N}R_m^j\Gamma^*h_j,\qquad
      K_{n,N}(W)=\sup_{v\ne0}\frac{|\langle v,p\rangle|^2}{{\cal N}(v)^2},
      \qquad x_k=\frac{m^2}{m^2+k^2}.
\]
The powers are all at the same positive real mass. Assume $N\to\infty$ and $n/N\to\tau\in[0,1]$.

* If $\tau>\sqrt{x_k}$ the costs stay bounded, uniformly over the coefficients. If $\tau=1$ they tend to zero.
* If $\tau<\sqrt{x_k}$ and some $h\in W$ has $\langle h,\Gamma U_A^{+,d}\rangle\ne0$, the costs tend to infinity, already using just that one channel. If every such pairing is zero the costs on $W$ are bounded for every window.

There is no assertion at the critical ratio. In the unrestricted wall problem the channels can vary with $N$. The first part does not assert uniformity in $W$, even for one-dimensional spaces changing with $N$. The broad-window conclusion is a test for a fixed channel and is not a proof of nonzero physical trace. The point is the strict loss for the narrow windows, with a sharp boundary for a channel that actually sees the incidence.

## Pairing and spectrum

Write $s=U_A^{+,d}-p$ on $G$. Its original outgoing condition gives
\[
             |\langle v,s\rangle|\le C {\cal N}(v).                  \tag{1}
\]
Indeed extend $s$ continuously through $A$ by $-p$. Its modulated extension is in $\dot H^1$ by the outgoing expansion and smooth exterior regularity. The total $u=p+s$ is the bounded generalized eigenfunction of the inner Dirichlet operator. Thus, putting $x=m^2/(m^2+\lambda)$,
\[
  F(x)=\sum_{j=n}^N m^{-2j}x^j h_j,\qquad
  \langle v,p\rangle=\langle F(x_k),\Gamma u\rangle-\langle v,s\rangle .
                                                                     \tag{2}
\]
The notation $F$ here is a wall polynomial, not the scattering pattern. The formula follows by applying the bounded positive-mass resolvent to $u$ and iterating, with the decaying test kernels. Uniqueness follows by comparison for the positive-mass Dirichlet problem. Replacing $u$ by a mixed total while keeping only the prescribed subtraction need not satisfy (1).

In coordinates of a fixed basis of $W$ let $d\Sigma$ be the positive matrix spectral measure of the surface loads. Concretely use the spectral measure of $(1+H)^{-1/2}\Gamma^*h$ and multiply it by $1+\lambda$. Its integral with weight $(1+\lambda)^{-1}$ is finite by the trace theorem. The spectral theorem and the elementary estimate against $H^1_0(G)$ test functions give
\[
  \|v\|_2^2=\int F(x)^* d\Sigma(\lambda) F(x),\qquad
  \int\frac{F(x)^*d\Sigma(\lambda) F(x)}{1+\lambda}\le C{\cal N}(v)^2. \tag{3}
\]
For the estimate, the ordinary gradient of the zero extended test multiplied by $e^{-ikr}$ is controlled by its $H^1$ norm.

On any bounded frequency interval the density in the variable $b=\sqrt\lambda>0$ is real analytic, continuing up to zero, with positive definite values away from the Dirichlet shell eigenfrequencies and the endpoint. Indeed the resolvent of a smooth surface load restricted back to the wall has a holomorphic continuation in the outgoing frequency near each real $b\ge0$. Use the free single layer plus the smooth correction on the separated inner body, solved near positive $b$ by the invertible combined potential of 76-DR545 and near zero by the Newton single layer on $A$ as in N92. The imaginary part of the paired resolvent is $b$ times the squared outgoing amplitude norm by Green's formula, with the amplitude convention $e^{ibr}a/r$. Stieltjes inversion in $\lambda$ multiplies by $1/\pi$, then by $2b$ in the $b$ variable. It applies directly to the weighted spectral measure above since the resolvent pairs integrate $(\lambda-z)^{-1}$ against $d\Sigma$. A vanishing amplitude implies a zero exterior field beyond $B$ by Rellich. The inner restriction is then a Dirichlet shell mode, and away from a shell eigenfrequency the jump gives zero load. This proves definiteness for the whole finite matrix, with no assumption on shell multiplicity.

In particular for each fixed small $\delta>0$ a scalar polynomial $P_\delta$ can be chosen, not identically zero, such that
\[
                 \int_\delta^1 |P_\delta(x)F(x)|^2\,dx
                                 \le C_\delta {\cal N}(v)^2 .        \tag{4}
\]
The finitely many exceptional points on the corresponding compact $b$-interval are zeros of finite order of the determinant, since the determinant is real analytic and not identically zero. Use boundedness of the other eigenvalues and the change of variables between $b$ and $x$. A sufficiently high finite power of the product of the corresponding linear factors in $x$ supplies (4), including the endpoint $x=1$. Norms of vectors here are in the fixed coordinate system.

## Exponential suppression when $\tau>\sqrt{x_k}$

Let $Q$ be any scalar sum of powers $x^j$ for $n'\le j\le N'$ with $n'/N'\to\tau>0$. If $0<\beta<\tau^2$, then for some $c>0$ and all sufficiently large $N'$,
\[
          \sup_{0\le x\le\beta}|Q(x)|\le e^{-c N'}\|Q\|_{L^2(0,1)}.    \tag{5}
\]
The normalized orthogonal basis ordered by degree has members
\[
 Q_j(x)=\sqrt{2j+1}\ \frac1{2\pi i}\oint
        \frac{x^z}{z-j}\prod_{\ell=n'}^{j-1}\frac{z+\ell+1}{z-\ell}\,dz ,
\]
with the contour encircling the poles $n',\ldots,j$ in the right half-plane. The sum of residues gives the claimed degrees. Pairing against $x^l$ inserts $(z+l+1)^{-1}$ in the integral. The only possible additional pole is at $-l-1$. It cancels for $n'\le l<j$. The moment at $l=j$, multiplied by the leading coefficient of $Q_j$, equals one by the residue there, proving normalization.

For $0<x\le\beta$ move the contour to $\Re z=\sigma=\epsilon N'$ with $\epsilon>0$ small, closing to the right. First integrate by parts on the closed contour to differentiate the rational factor and use $x^z/\log x$. The boundary at infinity then vanishes and the vertical integral converges absolutely. On the line the product of fractions has modulus bounded by
\[
 \prod_{\ell=n'}^{j-1}\frac{\ell+1+\sigma}{\ell-\sigma}
 \le \exp\{2\sigma\log(N'/n')+O(1+\epsilon^2 N')\}.
\]
This follows by summing the elementary logarithm expansion with uniform remainder for $\sigma/\ell$ small. The integral of the absolute rational derivative costs at most a polynomial factor times this bound. The derivative of $(z-j)^{-1}$ is integrable in absolute value, and each logarithmic derivative of a factor costs at most $C N'/(N'^2+|\Im z|^2)$, with $\ell-\sigma$ bounded below by a fixed multiple of $N'$. The additional $\beta^\sigma$ makes the bound exponentially small for fixed sufficiently small $\epsilon$ since $\log\beta+2\log(1/\tau)<0$. Summing the finite orthogonal expansion with Cauchy-Schwarz proves (5), also at zero by continuity.

Choose $\beta$ strictly between $x_k$ and $\tau^2$, and $\delta<\beta$. Apply (5) to the polynomial $P_\delta F$ entrywise. The part on $[0,\delta]$ can be absorbed into the left side of its full $L^2$ norm, giving a uniform bound by (4). Multiplication by $P_\delta$ costs no more than a polynomial factor to remove, and the same applies to $F/x$. To see this, outside intervals of radius $N^{-4}$ about the finitely many real zeros and zero itself, $|xP_\delta(x)|$ is bounded below by an inverse power of $N$. On the deleted pieces apply the polynomial Markov inequality $\|q'\|_\infty\le C N^2\|q\|_\infty$ on $[0,\beta]$ to $q=F/x$. Compare the maximum to a point outside those pieces at distance $O(N^{-4})$, absorbing the resulting $O(N^{-2})$ relative error. Thus
\[
                \sup_{[0,\beta]} |F/x|\le C e^{-c'N}{\cal N}(v).     \tag{6}
\]
This proves boundedness by (1)–(2), with the evaluation term exponentially small. It also bounds the ordinary $L^2$ spectral tail of $v$ on $x\le\beta$ by (3), since $x^2\le C/(1+\lambda)$.

For $\tau=1$ the argument works for every $\beta<1$. Normalize $\mathcal N(v)=1$. Then (3) and (6) imply bounded $L^2$ norms and spectral concentration at $\lambda=0$. There is no zero eigenvector of $H$ by the Dirichlet energy, so $v$ tends weakly to zero in $L^2(G)$. The second term of (2) tends to zero by approximating the modulated extension of $s$ in $\dot H^1$ by compact smooth tests and using (1) with this norm. This proves the uniform assertion by the sequential criterion.

## Approximation by the broad windows

Suppose $\tau<\sqrt{x_k}$ and take $h\in W$ with $c_h=\langle h,\Gamma u\rangle\ne0$. We use the true incoming resolvent at the fixed frequency as an intermediate test. It can be approximated in the needed norms by the actual real powers, without any radiation hypothesis on a second wall.

First, all smooth scalar filters $f(x)$ compactly supported in $(\tau^2,1)$ can be approximated by polynomials in the given window, with any fixed number of derivatives and any fixed power loss $x^{-q}$ near zero, along any sequence of sufficiently large windows. If $\tau=0$, it suffices to use a subwindow with positive limiting ratio $\tau'$ smaller than the square root of the support's lower endpoint. Here are details for positive $\tau$.

Put $t=-\log x$, $\ell=-2\log\tau$. Under the unitary Laplace transform onto the Hardy space on the right half-plane (using the boundary norm $d\xi/(2\pi)$), the span of $e^{-(j-q)t}$ for $n\le j\le N$ is the orthogonal complement of
\[
             B_N H^2,\qquad B_N(z)=
                \prod_{j=n}^{N}\frac{j-q-z}{j-q+z},
\]
where $q$ is fixed and $n>q$. Indeed orthogonality means vanishing at these distinct positive nodes, and division by each elementary inner factor preserves the Hardy norm and removes the zero. Equivalently one can use the Fourier transform on the half-line and the causal convolution for each factor. The products converge pointwise on the imaginary axis to $e^{-\ell z}$ by summing the logarithms, and have modulus one there. The multipliers and their adjoints converge strongly by dominated convergence (for the adjoints use boundary multiplication by the conjugate and Hardy projection). Hence the projections onto the exponential spans converge strongly to restriction to $0<t<\ell$, since the limiting inner factor is translation by $\ell$ in causal time.

Write $g(t)=f(e^{-t})$. For any integer $r\ge1$, approximate $e^{q t}g^{(r)}$ in $L^2(0,\infty)$ by the indicated exponentials. After multiplication by $e^{-q t}$ integrate $r$ times from infinity to get the polynomial in $e^{-t}$. For $q>0$ the error through derivative order $r-1$ is $o(1)e^{-qt}$ uniformly by Cauchy-Schwarz against the square-integrable kernels $s^j e^{-q s}$. Taking $q,r$ sufficiently large gives the claimed approximation in $x$ variables.

## Transfer to the phased Newton norm and a divergence test

For $h$ fixed, put $\gamma=(1+H)^{-1}\Gamma^*h$, an exponentially decaying $L^2$ function with finite first spatial moment. For a scalar filter $q(\lambda)$ the norm $\mathcal N(q(H)\Gamma^*h)$ is bounded by a constant times a suitable finite smooth weighted norm of the filter. In detail set $D(\xi)=(1+\xi^2)q(\xi^2)$ on $\mathbb R$. If $D$ and its first four derivatives are integrable, then
\[
        \|(1+r)D(\sqrt H)\gamma\|_2
                  \le C_\gamma(\|D\|_{L^1}+\|D^{(4)}\|_{L^1}).
\]
Indeed use the cosine Fourier representation, whose Fourier coefficient has integrable first moment by the displayed derivative assumptions. Finite propagation for the Dirichlet wave gives
$\|\mathbf1_{r>R+|t|}\cos(t\sqrt H)\gamma\|_2
\le\|\mathbf1_{r>R}\gamma\|_2$ by truncating the initial datum, then using contraction. Integrating the squared tails gives the bound $C(1+|t|)\|(1+r)\gamma\|_2$ on the weighted norm of each cosine. The global Hardy inequality on tests bounds $\mathcal N$ by the weighted $L^2$ norm. An additional constant in $D$ is harmless. These estimates prove convergence of the polynomial approximations from the preceding paragraph in $\mathcal N$ and in evaluation at $x_k$.

Choose $\chi\in C_c^\infty((0,\infty))$ equal to one near $k^2$, with the image of its support under $x=m^2/(m^2+\lambda)$ contained in $(\tau^2,1)$. Use
\[
             q_\epsilon(\lambda)
                  =\frac{\chi(\lambda)}{\lambda-(k-i\epsilon)^2}.
\]
The evaluation has modulus asymptotic to $(2k\epsilon)^{-1}$. Meanwhile
\[
                \mathcal N(q_\epsilon(H)\Gamma^*h)
                                      \le C\epsilon^{-1/2}.          \tag{7}
\]
For the part removed from the full resolvent, $(1+\xi^2)(1-\chi(\xi^2))/(\xi^2-(k-i\epsilon)^2)$ is one plus a uniformly bounded family in the smooth integrable norm just used. For the full resolvent the positive-real-part mass is $a=\epsilon+ik$. The wall-source free layer with the Dirichlet correction on $A$ gives bounded local $L^2$ norms up to $\epsilon=0$ and the exterior end
\[
 e^{-ikr}R(a)\Gamma^*h
       =r^{-1}e^{-(\epsilon+2ik)r}
                           [b_\epsilon(\theta)+O(1/r)] ,
\]
uniformly by the compact kernels and local incoming continuation of 76-DR545. The remainder costs $O(\epsilon^{-1/2})$ in Newton norm by the weighted $L^2$ estimate. For the leading term pair against a $\dot H^1$ test $\psi$ and integrate the radial exponential by parts against $r\psi$, with a smooth cutoff to the exterior end. The divisor $\epsilon+2ik$ stays away from zero. The $L^2(dr\,d\theta)$ norm of $\partial_r(r\psi)$ is controlled by $\|\nabla\psi\|_2$, by integration by parts first on compact smooth tests. The exponential's radial norm is $O(\epsilon^{-1/2})$ and the cutoff derivative is on a fixed annulus. This proves (7).

For each fixed $\epsilon$ approximate the filter in every sufficiently late window as above, taking the scalar polynomial times $h$. Equations (1)–(2) now bound the square root of the window supremum below, in the lower limit, by $c\,|c_h|\epsilon^{-1/2}-C$ for small $\epsilon$. Send $\epsilon$ to zero. If all channel pairings instead vanish, (2) and (1) already prove uniform boundedness.

The full wall has not been replaced by these channels. In particular for a nonmatching body some smooth $h$ tests its nonzero trace, but that assertion presumes precisely the physical information still sought in the original question. For a shell conormal $h$ of a genuine Dirichlet mode, the pairing vanishes by shell Green whether or not the prescribed plane matches. Smooth mixed matched illumination after subtracting only $p$ fails the finite-energy step (1).
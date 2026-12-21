# Simultaneous infinite correction via weighted Kelvin moments

This construction concerns a different receiver chart. The actual wave is $e^{iz}$, $K=1$, $\eta=1$. At $P$ use orthonormal coordinates $a=(t-x)/\sqrt2$, $Y=(u,s)=((t+x)/\sqrt2,y)$, $t=z-b$, $P=(0,0,b)$. The formal tangent wall $a=0$ will have infinite order of agreement with the wall at this one point. We do not keep a planar open piece. Put $\lambda>1$ and
$$
 \Phi(R)=\int_0^R\frac{dv}{[\log(e+v)]^\lambda}.
$$
It is increasing, concave, subadditive, and comparable to $R/\log^\lambda(e+R)$ by splitting the integral at $\sqrt R$. Our target for the wall is
$$
      |H(Y)|\le C\exp[-c\Phi(1/|Y|)] .                            \tag{K0}
$$
We are interested in all finite $\lambda>1$, fixed one at a time. All constants may depend on this choice. The following weighted estimates are uniform in the number and degrees of the rows. They will be used on a physical material with genuine scattered fields throughout the proof.

## 1. A polynomial space with degree-independent estimates

Fix an even integer $B\ge 8$ and, on the real $\xi=(\xi_1,\xi_2)$ plane, $R=|\xi|$, use
$$
 \Psi(R)=\Phi(\sqrt{1+R^2}),\qquad
 W^2(\xi)=\xi_1^4 R^{B-3}e^{-2\Psi(R)},\qquad
 \|p\|_{\mathcal H}=\|Wp\|_{L^2(\mathbb R^2)} .
$$
In this section $p$ denotes a polynomial. Real polynomials are completed in this norm. Here are facts needed about the completion:
$$
\begin{split}
 \|p\|_{\mathcal H} &\asymp
 \|(1+R)^{(B-3)/2}(1+|\xi_1|)^2 e^{-\Psi(R)}p\|_2=:\|p\|_+,\\
 |p(\xi+i\theta)| &\le C_M (1+R)^{-(B-3)/2}(1+|\xi_1|)^{-2}
                 e^{\Psi(R)}\|p\|_{\mathcal H},\qquad |\theta|\le M .
                                                               \tag{K1}
\end{split}
$$
Each element is represented by an entire function; the same second inequality holds for every fixed real derivative, with constants allowed to depend on the order.

For a proof, take any $\lambda'$ strictly between 1 and $\lambda$, and take an infinite convolution on the frequency line of normalized interval indicators of half lengths $a_n=c/(n\log^{\lambda'}(e+n))$, $n\ge1$. Its probability measure exists by taking independent summands and using the summable absolute bound; it has support in a fixed finite interval. Convolve that measure with the indicator of a larger centered interval so the result is one around zero. With the Fourier phase $-i y\xi$ its inverse transform is an entire function given by the corresponding sinc product times a constant. For complex argument $z$ in a fixed horizontal strip each factor is bounded by $e^{a_n|\Im z|}\min(1,(a_n|z|)^{-1})$ by the integral and sine formulas. At least $c_1 |z|/\log^{\lambda'}(e+|z|)$ initial factors have $a_n|z|\ge2$ at large $|z|$. Thus the transform decays as $C_M\exp[-c_2 |z|/\log^{\lambda'}(e+|z|)]$, and the frequency cutoff is smooth by inversion. Take the product for two coordinates, denoting the inverse transform by $K_0$ with the normalization $\int K_0=1$. The cutoff is constant one near zero, so all moments except order zero vanish. Consequently $p=K_0*p$ for every polynomial, also by continuation in complex arguments on each strip.

The ratio of the weight in $\|\cdot\|_+$ at two real points a distance $s$ apart is bounded by $C(1+s)^{(B+1)/2}e^{\Phi(s)}$ in either order. The same bound with an enlarged constant applies to $\Psi$ since $R\mapsto\sqrt{1+R^2}$ is 1-Lipschitz. This cost is absorbed by the faster kernel decay. Weighted Cauchy–Schwarz gives the pointwise bound of (K1) with $\|p\|_+$ first. To compare norms, put $v(\xi)=(1+R)^{(B-3)/2}(1+|\xi_1|)^2e^{-\Psi(R)}$. On the real plane the convolution gives
$$
 v|p|\le K_1*(v|p|),
$$
where $K_1$ is nonnegative bounded and rapidly decreasing. By Cauchy–Schwarz against $K_1$ and integration, the integral of $v^2|p|^2$ on $|\xi_1|<\delta$ is bounded by $C\delta\|p\|_+^2$, since every translate of this strip has $K_1$ mass at most $C'\delta$. Outside the strip $v\le C_\delta W$. Take a small fixed $\delta$. This proves the norm equivalence, with the opposite direction immediate. Passage to the completion and differentiation follow from local normal convergence and Cauchy estimates. The resulting entire representative equals the weighted $L^2$ limit almost everywhere, so the identification is injective. In particular the homogeneous pieces $p_j$ of a unit vector satisfy $\sup_{|\xi|\le1}|p_j(\xi)|\le C_A A^{-j}$ for every fixed $A>1$, also on the complex unit ball.

## 2. Local singular test fields

Fix small $r>0$ (a scale, not an order). Physical coordinates remain $(a,Y)$, and $d_X=\sqrt{a^2+|Y|^2}$ is real distance. For each homogeneous polynomial $p_{n-1}(Y)$ of degree $n-1$, $n\ge1$, let $D_n$ be the odd-in-$a$ homogeneous harmonic polynomial of degree $n$ with $\partial_a D_n(0,Y)=p_{n-1}(Y)$. It is
$$
 D_n(a,Y)=\sum_{j\ge0}\frac{(-1)^j a^{2j+1}\Delta_Y^j p_{n-1}(Y)}{(2j+1)!},
$$
a finite sum. Its sphere norm is bounded by $C^n$ times the coefficient norm of $p_{n-1}$ by the formula (or Cauchy on a fixed complex ball). Use the real singular solution
$$
 H_{n,r}=r^n d_X^{-2n-1}D_n(a,Y) S_n(d_X),\qquad
 S_n(z)=\sum_{j\ge0}\frac{z^{2j}}
 {2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)}.                        \tag{K2}
$$
The radial ODE for $d_X^{-n-1}S_n(d_X)$ in degree $n$ proves the formula, since the multiplier at order $2j$ is $-2j(2n+1-2j)$. The denominators are nonzero odd factors; omission of their absolute values gives the majorant $\exp(|z|^2/2)$. We use the finite sum $H_{p,r}=\sum H_{n,r}$ for each test polynomial $p=\sum p_{n-1}$, never inserting these poles into the physical wave.

On $a=0$ put $\xi=rY/|Y|^2$, $R=r/|Y|$. Then
$$
 H_{p,r}(0,Y)=0,\qquad
 \partial_a H_{p,r}(0,Y)=r^{-2}R^3
        \sum_{k\ge0} p_k(\xi)S_{k+1}(r/R).                       \tag{K3}
$$
For the sum in (K3), on $R\ge r^{1-\beta}$ with fixed $0<\beta<1$, write it as $p(\xi)+E_r p(\xi)$. With characteristic functions understood on this range we have
$$
 \|E_r p\|_+\le C r^{2\beta}\|p\|_{\mathcal H}.                    \tag{K4}
$$
This estimate uses cancellation between polynomial degrees. Taking absolute values in the inverse moment matrix at each order would not prove it.

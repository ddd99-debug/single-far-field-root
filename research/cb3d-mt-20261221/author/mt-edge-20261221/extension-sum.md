# A degree-independent bound in the norm of the combined leading kernel

MT author estimate for a possible change of moment coordinates. In **extension-curvature.md** a nonumbilic perturbation of the planar Kelvin map produced, after the common radial factor, a kernel correction $R^{-3}Q$ with $Q$ a harmonic polynomial in two variables. Bounding $Q$ as a perturbation of the old polynomial in the original norm failed. Here we estimate the *sum*. No assertion about all higher terms of a real curved-wall expansion is implied.

Fix the weight of (K1) for $\lambda>1$, $B\ge8$, $R=|\xi|$ and $d=(B-3)/2$:
$$
   \Psi(R)=\int_0^{\sqrt{1+R^2}}\frac{dt}{\log^\lambda(e+t)},\qquad
   W=|\xi_1|^2 R^d e^{-\Psi(R)},\qquad
   v=(1+|\xi_1|)^2(1+R)^d e^{-\Psi(R)} .
$$
Let $p$ be an arbitrary polynomial in two real variables and $Q$ a harmonic polynomial there, allowing complex coefficients. Put
$$
                     F=p+R^{-3}Q,\qquad M=\|WF\|_2 .
$$
A term may be omitted, and no relation between their degrees or coefficients is required.

**Claim.** There are constants $c,C>0$, independent of degrees, such that on $R\ge 1$ and the complex ball $|z-\xi|\le c$,
$$
                       |F(z)|\le C v(\xi)^{-1} M .                \tag{H1}
$$
Here $R$ is continued by the square root of $z\cdot z$ positive at $\xi$. The same bound with order-dependent constants holds for every fixed real derivative. For each fixed $A<\infty$ one also has
$$
             \sup_{z\in\mathbb C^2,\ |z|\le A}
                       (|p(z)|+|Q(z)|)\le C_A M .               \tag{H2}
$$
In particular high-degree growth of one part in its own full weighted norm is not required to be small for (H1)–(H2). On the punctured neighborhoods $R\ge c_*>0$ one may replace the lower cutoff one by $c_*$ at the cost of changing constants. The singularity at zero is retained.

## 1. Regularized norm and coefficients from off-origin Fourier tests

Write
$$
 G=R^4 F=R^4p+R Q,\qquad v_0=(1+R)^{-4}v,\qquad M_0=\|v_0G\|_2 .
$$
First prove the estimates using $M_0$, then remove the regularization by a strip estimate. Use the Fourier convention $e^{-i\omega\cdot\xi}$. In $\omega=\rho(\cos\theta,\sin\theta)$ and $\xi=R(\cos\varphi,\sin\varphi)$ let
$$
 Q=\sum_{m\in\mathbb Z} a_m R^{|m|} e^{im\varphi}.
$$
The sum is finite. Away from the frequency origin,
$$
    \widehat G(\omega)=\sum_{m\in\mathbb Z}
         c_m\rho^{-|m|-3}e^{im\theta},\qquad
 c_m=-2\pi(-i)^{|m|}(2|m|+1)!!\,a_m.                            \tag{H3}
$$
Indeed $\Delta R=1/R$ in distributions by the vanishing inner flux. The transform of $1/R$ is $2\pi/\rho$, for instance by integrating
$R^{-1}=\pi^{-1/2}\int_0^\infty t^{-1/2}e^{-tR^2}dt$ against Schwartz tests with Fourier transformation of the Gaussian. Multiplying $R$ by $(\xi_1\pm i\xi_2)^{|m|}$ differentiates the transform and gives (H3). The polynomial contributes only at zero.

For every $\epsilon>0$ we have
$$
                    |c_m|\le C_\epsilon\epsilon^{|m|} M_0.       \tag{H4}
$$
To show this, take a nonzero nonnegative radial smooth bump $\phi$ supported in $2<|\omega|<4$ whose inverse transform satisfies
$$
       |K(z)|\le C\exp[C_0|\Im z|-c_0\Phi'_{\!*}(|\Re z|)],
 \qquad \Phi'_{\!*}(t)=t/\log^{\lambda'}(e+t),\quad 1<\lambda'<\lambda .
$$
The prime here labels a faster weight, not differentiation. For construction use the one-dimensional sinc product of (K1), formed from probability convolutions on intervals of half-length $c/(n\log^{\lambda'}(e+n))$, with a slightly larger interval indicator to give a cutoff. The support can be made arbitrarily small.
 For complex arguments the factor estimate
$e^{a_n|\Im z|}\min(1,1/(a_n|z|))$ gives the stated decay by counting the initial $c_1\Phi'_{\!*}(|\Re z|)$ factors of size at most $1/2$ apart from their exponentials. Taking a product in two coordinates, translating the frequency cutoff by a vector of length three, then averaging over rotations gives the required bump. We likewise have a radial compactly supported smooth cutoff $\chi$ equal to one on $\rho\le1$, with inverse transform $K_0$ satisfying the same estimate, by enlarging the indicator and averaging about zero.

For $m\ge0$ test (H3) against $(\omega_1-i\omega_2)^m\phi(\omega/\tau)$ with fixed $0<\tau<1$. By angular integration the result is a nonzero fixed multiple of $c_m/\tau$, since the radial power including the measure is $\rho^{-2}$. The other sign handles negative $m$. On the physical side the transform of the test is, up to constants and reflection, $\tau^{m+2}$ times an $m$th directional derivative of $K$ at $\tau\xi$ in a fixed complex direction. For $m>0$ use Cauchy's formula on a circle of radius $m$ in that direction. The factorial divided by $m^m$ is at most one. For $\tau R\ge 4m$ the result is bounded by
$$
            C\tau^{m+2} C_1^m e^{-c_1\Phi'_{\!*}(\tau R)}
$$
with constants independent of $\tau,m$. When $\tau R<4m$ omit the decay factor. The $L^2$ norm of these bounds against $v_0^{-2}$, taking the square root, is at most $C_\tau (C_2\tau)^m$ with $C_2$ independent of $\tau$. In the first region this follows by the faster weight at every fixed scale $\tau$. In the second region the fixed polynomial losses in $m/\tau$ and $e^{\Psi(4m/\tau)}$ are at most $C_\tau e^m$ by sublinearity for fixed $\tau$. The case $m=0$ uses the original bump estimate. Cauchy–Schwarz against $v_0 G$ now proves (H4) by taking $\tau$ sufficiently small.

## 2. Control on a complex neighborhood of the exterior

Separate $G=K_0*G+H$. On every fixed horizontal strip the first term satisfies
$$
          |(K_0*G)(\xi+i t)|\le C_T v_0(\xi)^{-1}M_0,\qquad |t|\le T.
$$
Indeed the weight ratio at separation $s$ costs at most $C(1+s)^C e^{\Phi(s)}$, $\Phi(s)=\int_0^s\log^{-\lambda}(e+t)\,dt$, by concavity and subadditivity. The faster decay of $K_0$ absorbs this in Cauchy–Schwarz. The integral is entire by its locally uniform absolute convergence.

The remainder has Fourier transform $(1-\chi)\widehat G$ supported outside $\rho\le1$. By (H3)–(H4) it is integrable with norm $O(M_0)$, giving
$$
                \|H\|_\infty\le C M_0,\qquad
     \sup_{R\ge1/2}|D^j H|\le C^{j+1}j!\, M_0\quad(j\ge0).       \tag{H5}
$$
Here are details of the derivative assertion to avoid requiring an analytic Fourier cutoff. Denote $G_m=a_m R^{|m|+1}e^{im\varphi}$ and $l=|m|$. For $l\ge j$, the $j$th derivatives of the high-frequency part are bounded by
$C|c_m|\int_1^\infty \rho^{j-l-2}d\rho$, summable by (H4). For $l<j$ write that part as $G_m-K_0*G_m$. Away from zero the direct derivative of $G_m$ has size at most
$C^{j+l+1}j!\,|a_m| R^{l+1-j}$ by analytic continuation on balls of radius a small fixed multiple of $R$. For $R\ge1/2$ this is admissible. If $j=l+1$ the direct derivative is a bounded function on the whole plane in the distributional sense, since lower derivatives vanish at zero and the inner boundary terms vanish. Convolve it with $K_0$.
 If $j>l+1$ then the Fourier transform of the derivative is locally integrable at zero, given by multiplying its term of (H3) by the derivative monomial. This is exact because it is homogeneous of degree $j-l-3>-2$ by scaling, and a distribution supported at zero is a sum of derivatives of the point mass, homogeneous only in degrees $\le-2$ unless zero. Thus the derivative of $K_0*G_m$ is at most $C^{j+1}|c_m|$ by the bounded frequency support. Summing these bounds proves (H5).

The real factorial derivative estimates of (H5) give a holomorphic extension of $H$ by Taylor's formula to a fixed complex neighborhood about every point $R\ge1$, with uniform bound $C M_0$. The combination $G/R^4$ therefore gives (H1) with $M_0$, since the complex denominator there stays comparable with $R^4$ and $v_0$ is bounded above. The extension agrees with the stated branch of the original expressions by equality on real open sets.

To remove the regularization, the same convolution proof gives
$v_0|K_0*G|\le K_1*(v_0 |G|)$
with $K_1$ nonnegative bounded and rapidly decreasing. Cauchy–Schwarz against $K_1$ and integration over $|\xi_1|<\delta$ bound the squared norm on that strip by $C\delta M_0^2$: every translate of the strip has $K_1$ mass at most $C\delta$. By the global sup bound in (H5) and $\int_{|\xi_1|<\delta}v_0^2\le C\delta$, the $H$ term satisfies the same estimate. Off this strip $v_0|G|\le C_\delta W |F|$. Taking $\delta$ fixed sufficiently small proves $M_0\le C M$, and hence (H1).

## 3. Separate coefficients on every fixed complex disk

By (H3)–(H4) the coefficients of $Q$ are bounded by $C^l M/l!$, proving its part of (H2). Moreover
$$
                     R^4 p=K_0*G-\sum_m K_0*G_m                 \tag{H6}
$$
because the cutoff reproduces polynomials. Each term on the right is entire. We claim that the Taylor derivatives at zero of order $j$ for the sum have bounds $C^{j+1} M$.

Indeed for $l>j$ the derivative at zero is zero by rotation covariance of the radial convolution: a degree-$j$ polynomial contains no angular frequency of absolute value above $j$. For $j=l$ and $j=l+1$ use the direct derivative bound as in §2, now integrated against $|K_0|$ at the origin. The radial factor is at most $1+R$ and $j!|a_m|\le C^{j+1}M$ at these indices by (H3)–(H4). For $j>l+1$ the compact-frequency bound of §2 applies. This proves the claim, giving a uniform bound for the entire sum on every fixed ball by its Taylor series. The first term on the right of (H6) has the same compact bound by convolution. In the two independent complex coordinates $\xi_1+i\xi_2,\xi_1-i\xi_2$ the polynomial $R^4$ is the product of their squares. Divide out that monomial using Cauchy's formula on a larger bidisk to conclude (H2) for $p$.

## Interpretation and limits

The proof applies even when the angular coefficients in $Q$ are restricted to a formal image of $p$. It recovers evaluation and derivative estimates for the sum without any small operator estimate for the change from $p$ to $Q$. This controls the first nonumbilic term in a changed norm. It does not control Taylor-series remainders of a full curved Dirichlet kernel in that norm. Such remainders can involve other radial powers and angular projections. Uniform estimates on the actual combined kernel, suitable high constraints, their nonlinear chart and a legitimate global physical wall would still be required. This is not a construction or an impossibility proof for a nonflat wall.

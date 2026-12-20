# How the two spectral tests resolve the same physical disk

HM author contribution. This gives a comparison with leading coefficient one, including the case where the limit of either spectral cost is finite. Use the fixed two-circle geometry of k-threshold.md and the local estimates in k-dyadic.md §6. Frequency is scaled to one. We first allow larger source spaces **as operator tests** and then apply the result to an actual physical return.

## 1. Statement

For $0\le s<1/2$ let $b$ be any $H^{-s}(\mathbb R^2)$ distribution supported in $\bar I$. Define
$$
        M_b=\|b\|_{H^{-s}},\qquad
        B_b(R)=\|{\bf1}_{|\xi|\le R}\widehat b(\xi)\|_2
$$
using the unitary horizontal Fourier transform. Use either one of the following costs, keeping all rows at the indicated cutoff.

1. Spherical test with target $\mathcal H b$ in k-reentry.md:
$$
     C_n(b)=\min\{\|z\|_{L^2(I)}:\Pi_n\mathcal Hz=\Pi_n\mathcal H b\}.
$$
2. Chamber test with target $Tb$ in ports.md:
$$
     C_n(b)=\left(\sum_{s_j\ge e^{-n}}\frac{|\langle Tb,v_j\rangle|^2}{s_j^2}
                                                        \right)^{1/2}.
$$
Here $n$ is a large integer, and the two tests have separate constants. In the $J$-even version assume $b$ has that symmetry. There is $\sigma>0$ such that for all sufficiently large $n$,
$$
 B_b(n^\sigma)\ \le\ (1+C n^{-\sigma})C_n(b)+C n^{-\sigma} M_b .
                                                                    \tag{F1}
$$
For each fixed $p>0$ there is $L_p>0$ such that
$$
                  C_n(b)\le B_b(n^{L_p})+C_p n^{-p} M_b .             \tag{F2}
$$
All constants are independent of $b,n$. In particular the two choices of spectral rows see the actual horizontal low-frequency norm at polynomially changed scales. These estimates are not a claim of identical constants in a logarithmically divergent norm.

At a genuine mirror match apply the first test to $h$ and the second to $\alpha=h-i g$ of (6), extended by zero. They are exactly $A_n$ and $P(n)$ of k-price.md and k-threshold.md. For some $\sigma>0$ depending on the fixed negative geometry there is a finite $C$ such that
$$
       0\le \|h\|_2^2-A_n^2\le C n^{-\sigma},\qquad
       0\le \|\alpha\|_2^2-P(n)^2\le C n^{-\sigma}.                 \tag{F3}
$$
The constant in (F3) can depend on the actual disk smoothness. The prior bounds in (D7) of k-dyadic.md, in contrast, required no such information. With (R3) of k-return-tail.md a genuine match with different hidden branches and analytic graph through the closed inner disk requires **both** a positive inverse-power lower bound and an inverse-power upper bound on $\|h\|^2-A_n^2$. Hence neither arbitrarily fast saturation nor convergence slower than every power can realize such a return. The same two-sided conclusion uses only a nonzero finite jet of $b_h$ there, with (F3) valid even without this jet.

## 2. The enlarged tests and the upper estimate

The source functional on the disk is bounded by pairing against the zero-extended local trace of a test function in $H^{1/2}(\mathbb R^2)$. For $K$ extend the test by zero across $K$ and localize near the disk within the annulus in the plane. For $Q_-$ localize away from $\Sigma$ and extend through the Dirichlet wall in the lower half-space before taking the flat trace. These are the same constructions as for (D3) and (D6). Equivalently approximate $b$ by smooth densities compactly supported in $I$ in $H^{-s}$: first compress its support slightly by dilation about the disk center, then mollify. Scaling is strongly continuous by density and uniform boundedness on a compact interval of scales. The bounded mixed or outgoing inverse therefore gives the corresponding fields with $H^1$ norms on fixed truncations bounded by $C M_b$. The pressure on $\Sigma$ in the chamber test is in $L^2$ by separation and the cutoff estimate of ports.md. Both maps have thus been extended continuously. Their dual formulas use the same pairings as on the original load space.

There is a common dual expression
$$
                     C_n(b)=\sup_{\|v\|_2=1,\ v\in E_n}|\langle b,v\rangle| .
$$
Here $E_n=\mathcal H^*Y_n$ in the first case and $E_n=\operatorname{span}\{u_j:s_j\ge e^{-n}\}$ in the second. The functions are extended by zero from $I$. Use the finite Gram formula in k-price.md §1 or the exact singular equations, first for smooth sources and then by continuity. Both families satisfy
$$
               \|v\|_{H^{1/2}(\mathbb R^2)}\le C n^{C_0}\|v\|_2
                     \qquad(v\in E_n).                              \tag{F4}
$$
For the first use the cutoff in (R4) at a small fixed multiple of $n^{-1/\gamma}$, or directly (T3) and (P4) as in (D7). For the second write $v=T^*\psi$ with $\|\psi\|\le e^n\|v\|$ and use (D8) and its cutoff trace estimate. These are local estimates for the *tests*, independent of the presence of a solution of the physical return problem. Split the pairing at $R=n^{L_p}$. The lower frequencies cost $B_b(R)$ with coefficient one. The upper frequencies cost at most $C M_b R^{s-1/2} n^{C_0}$ by (F4). This proves (F2).

## 3. A negative layer test for the lower estimate

Let $z_n$ be the disk minimizer of the first test or the truncated singular inverse of the second. Its norm equals $C_n(b)$. Put $r_n=b-z_n$ and $N=M_b+C_n(b)$. In the first case use $V=2G_K[r_n\delta_I]$ on the negative side of $G_K$, with outward derivative $r_n$ at the disk. In the second use $V=w_-(r_n)$, with outward derivative $r_n+i V|_I$. These formulas are weak and the trace estimates from §2 give local $H^1$ bounds $C N$ in the needed regions.

For small $\tau>0$ the entire negative strip
$$
                  D_\tau=\{-2\tau<x<-\tau,\ r<a\}
$$
is in the free room, where $a$ is the aperture radius. We have
$$
          \|V\|_{H^1(D_\tau)}
                \le C N \tau^{-C}\exp(-c n\tau^\lambda)              \tag{F5}
$$
for some $\lambda>0$ independent of $n,\tau,b$.

Indeed in the spherical test the far coefficients through $n$ are zero. The outgoing Hankel ratio from k-price.md §3 gives an $L^2$ bound $C N e^{-cn}$ on a fixed outer shell. Use the vertical chains of (T2) near the disk (or (T2) itself). For the chamber test use (F2) and $B_b(R)\le (1+R^2)^{s/2} M_b$ to get $C_j(b)\le C(1+j)^C M_b$ at all large $j$. The omitted pressure satisfies
$$
         \|T r_n\|_2^2
              \le\sum_{j\ge n}e^{-2j} C_{j+1}(b)^2
              \le C e^{-n} M_b^2 .
$$
To get an interior starting ball, extend $V$ by zero across a small interior smooth patch of $\Sigma$. In that ball its sole source for $-\Delta-1$ is $T r_n$ on the patch. Subtract the single layer of this pressure localized there. Its local volume norm is bounded by $C\|T r_n\|_2$ since $|X-Y|^{-2}$ is locally integrable in the volume variable. The remaining Helmholtz solution is small on an exterior subball. Three-ball propagation to an interior subball and addition of the layer there give $C N e^{-cn}$ on that interior subball, with changed $c>0$. Now use connectedness of $Q_-$ and the negative vertical chains of (T2) to get (F5). The fixed disk $r\le a$ at a sufficiently small fixed negative depth has positive clearance in $Q_-$, by the fixed smooth graph collar. At depth comparable to $\tau$ the clearance is at least $c\tau$ throughout $D_\tau$. Only the fixed geometry is used.

Take any $\varphi$ of horizontal frequency at most $R\ge2$ with $\|\varphi\|_2=1$. In particular $\|\varphi\|_\infty\le C R$, $\|\nabla_u\varphi\|_2\le R$. Use a planar cutoff $\theta_l$ equal to one up to radius $a-l$ and zero past $a-l/2$, bounded by one and with derivative $O(1/l)$. Then
$$
    |\langle b,\varphi\rangle|
       \le C_n(b)+|\langle r_n,\theta_l\varphi\rangle|
                   +C M_b R\, l^{1/2-s}.                            \tag{F6}
$$
For the first term use $\|z_n\|=C_n(b)$. For the last one, in the pairing with $b$ localize $(1-\theta_l)\varphi$ by a cutoff equal to one on the full rim collar of width $l$, with support in the collar of width $2l$. This does not change the pairing by the support of $b$. Its $L^2$ norm is at most $C R l^{1/2}$ by area and its $H^1$ norm at most $C R l^{-1/2}$. Interpolation bounds the $H^s$ norm as indicated. The possible aperture edge has thus not been discarded.

In the negative strip test the weak equation by $\eta(x/\tau)\theta_l(u)\varphi(u)$, with $\eta=1$ on $[-1,0]$ and zero on $(-\infty,-2]$. Its vertical derivative is supported in $D_\tau$. The terms not involving that derivative cost $C N \sqrt\tau (1+l^{-1}+R)$ by Cauchy–Schwarz and the ambient energy bound. If the impedance term is present use
$$
    \|V|_I\|_2\le C\tau^{-1/2}\|V\|_{L^2(D_\tau)}
                                  +C\sqrt\tau\,N ,
$$
by vertical integration from each level there and averaging. Hence
$$
    |\langle r_n,\theta_l\varphi\rangle|
         \le C N\left(\sqrt\tau(1+l^{-1}+R)
                     +\tau^{-C}e^{-c n\tau^\lambda}\right).
$$
Choose $\tau=n^{-1/(2\lambda)}$, $l=\tau^{1/4}$, and $R=\tau^{-(1/2-s)/8}=n^\sigma$. In (F6) the extra terms are at most $C N n^{-\sigma}$. Taking the supremum over $\varphi$ proves (F1).

For the application (F3), use $s=0$. The two functions restricted to the disk are smooth up to its circle by genuine own-wall smoothness. The zero extension of either has translation differences of squared $L^2$ norm at most $C|z|$ for small horizontal displacements $z$, by the mean value theorem and the area of the edge strip. Consequently $B_b(R)^2\ge\|b\|_2^2-C/R$. Indeed average those squared differences over $|z|\le1/R$ and use Plancherel. The average multiplier $\operatorname{avg}_{|v|\le1}|e^{iv\cdot\xi/R}-1|^2$ is bounded below for $|\xi|\ge R$ by continuity, strict positivity away from zero and decay of the Fourier transform of the disk at infinity. Squaring (F1), with $C_n(b)\le\|b\|_2$, proves (F3).

## 4. Sharpness at the actual operators, with deliberately different data

Fix the same smooth two-circle geometry. Choose smooth compact cutoffs $\chi_1(y),\chi_2(z)$ supported in a small product strictly inside $I$, with $\chi_1$ even and one near zero, $\chi_2$ nonzero. Take the impedance load
$$
                       b(y,z)=\chi_1(y)\chi_2(z)|y|^{-1/2}.
$$
Then $b\in H^{-s}$ for each $s>0$, with bounded $L^2$ norms in every dyadic band, and $B_b(R)^2$ grows comparably to $\log R$. Indeed the $y$ Fourier factor is a nonzero constant times $|\xi_y|^{-1/2}+O(|\xi_y|^{-1})$ at large modulus. To see this, the cosine transform on the positive half-line of $y^{-1/2}$ is $\sqrt{\pi/2}\,|\xi_y|^{-1/2}$ by inserting a decaying exponential and taking its coefficient to zero in the gamma integral. The tail removed by the cutoff is $O(|\xi_y|^{-1})$ by one integration by parts. The $z$ factor is rapidly decreasing and has positive mass on a fixed bounded interval. These facts give the logarithmic estimates by integration, including the uniform dyadic bound by splitting according to which frequency coordinate dominates.

Take the actual mixed solution $w_-(b)$ in the enlarged sense of §2. Then $b'=b+i w_-(b)|_I$ differs from $b$ by an $L^2$ function and has the same growth of $B_{b'}(R)$. For the chamber pressure $\beta'=Tb$ and the spherical target $D'=\mathcal H b'=-\mathcal J\beta'$ the identity follows by density from (K2). Both corresponding costs grow comparably to $\sqrt{\log(2+n)}$ by (F1)–(F2). In particular no $L^2$ input works, even though the entire pair of operator targets is linked correctly and the logarithmic orders in (D7) hold. The chamber test realizes a square-root double logarithm along some dual rows as well: on the span $s_j\ge e^{-n}$ choose a maximizing $\psi_n$ for the cumulative cost. Then $\|\psi_n\|/\|T^*\psi_n\|\le e^n$, and
$$
         \frac{|\langle\beta',\psi_n\rangle|}{\|T^*\psi_n\|}
                                         \ge c\sqrt{\log(2+n)} .
$$
The dyadic bound on $b$ gives the upper estimate of (D7) directly by the same sum, so a smaller asymptotic loss cannot follow from that dyadic hypothesis and these fixed operators alone. This is an operator sharpness test. In particular $\beta'$ has not been identified with the measured pressure of $O$ under the unit plane. The aperture load is singular and no source-free smooth positive-chamber return could have it as its true impedance input.

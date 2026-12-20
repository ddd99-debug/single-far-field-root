# A full derivative obstruction with unlimited signed-sphere bandwidth

HM author proof. The center is the actual finite body (W5) of wave-body.md, physical $k=1$ and length unit eight, hence $K=8$ and $p=e^{iKz}$ in the numerical coordinates. We use (M2)–(M5) of rim-moments.md and the overlapping-disk estimate (W2) of rim-wave.md with the rotation to **negative** angle $-.33$. The normal below points from the material into its own exterior.

## 1. The actual linear experiment

Let $U$ be the physical total, $q_A=\partial_\nu U$ its true pressure. For a real smooth normal velocity $H$ on the whole actual wall the true Eulerian derivative $V_H$ is the outgoing Helmholtz solution with trace $-H q_A$. Set $W=U+V_H$. The real projected affine cancellation in (8), on any nonempty visible plane patch and at any constant phase, would give $W=W\circ M$ in $E$. Indeed the projected difference has zero Cauchy data, hence is zero in $E$, and the difference is purely outgoing because the prescribed plane is invariant. The two sequences of radii $2\pi j/K$ and $(2\pi j+\pi/2)/K$ in FF4 give both components of the far field of the difference, then Rellich gives the claim. In particular $W_x=0$ on the exterior plane and (10) holds on the exposed face. The wall trace of $W$ on **both** sides of the actual rim is $-H q_A$ by the Eulerian condition. This uses the real solution of the full scattering problem, without changing the illumination.

In signed-sphere variables $S=t+C$ of (W5), allow the actual vertical velocity
$$
       \dot X=\frac{S^2 L_{.001}(S)}{.08+S^2}\,P(S,\phi),\qquad
              H=\nu_x\dot X                                         \tag{A1}
$$
near the rim, with $P$ any real $C^\infty$ function there. Assume some transverse Taylor coefficient of $P$ at $S=0$ is not identically zero as a function of angle. Everywhere else on the wall the velocity is arbitrary smooth. The theorem also applies if the velocity is identically zero on a collar of the rim. In this latter case $W$ itself has zero Dirichlet data there and the impossibility follows directly from rim-wave.md and finite boundary order.

**Claim.** No such $H$ gives real projected affine cancellation. There is no bound on the angular frequencies of $P$, on its signed-sphere order, or on the size or the support of the global extension. This includes the entire union over cutoffs in whole_wave.py. A trigonometric polynomial with coefficients polynomial in $t$ and $r$ on the signed sphere either has a finite first nonzero transverse coefficient or is zero on a collar. For arbitrary smooth $P$ flat but nonzero arbitrarily near zero the argument below need not apply.

Use the actual coordinates of (M2), and put $w=\sqrt r\,W$, $w_U=\sqrt r\,U$. Use $c=\sqrt a$, $\gamma=a\sqrt a/C$, $\alpha=(.0005/\gamma)^{1/3}$, $u=\alpha s^{-1/3}$, $b=40^{1/3}>3.4$, $\kappa=2^{1/3}<1.26$. Put $d_\pm(s,\phi)=-h(\pm s,\phi)$. The computation of wave-body.md §2 applies on **each** side, since the signed $S$ for $(0,\pm s)$ is $\pm\gamma s(1+O(s))$ with analytic error. Thus
$$
 d_\pm(s,\phi)=\Im\{a_\pm(s)e^{(-1+ib)u}\}
       +s^2 e^{-\kappa u}(B(\phi)+o(1)),\qquad
 a_\pm(s)=s^2(A+O(s^{2/3})),\qquad A=\frac{.2\gamma^2}{4a\sqrt a}>0.  \tag{A2}
$$
Here $a_\pm$ are holomorphic and satisfy the indicated estimates on $|\arg s|<.4$, and $d_\pm$ and their derivatives of orders $\le2$ are bounded by $Ce^{-.99u}$ on the real ray. Indeed the implicit substitution error in $d_\pm$ or its derivatives of any fixed finite order is bounded by $s^{-N}e^{-2u}$ for some $N$, by implicit differentiation. Write
$$
 g_\pm(s,\phi)=w(-d_\pm,\pm s,\phi)=-\sqrt r\, H q_A\ \text{on that wall}.
$$
Then $|g_+|\le Cs^2 e^{-\kappa u}$, and $g_\pm$ also satisfy the indicated derivative bounds, since $S=\pm\gamma s(1+O(s))$ smoothly on those sides.

On the negative side we have, for some integer $j\ge0$,
$$
             g_-(s,\phi)=s^{j+2}e^{-\kappa u}(D(\phi)+o(1)),
                    \qquad D\not\equiv0 .                          \tag{A3}
$$
Indeed there is an open arc with a nonvanishing first transverse coefficient of $P$. On every subarc the physical pressure has some finite transverse coefficient not identically zero. Otherwise the Dirichlet and Neumann data of $U$ have all jets zero there, hence so does $U$ by the differential equation in normal coordinates. This contradicts the finite order argument of rim-moments.md §5 for a nonzero quadrature of $U$. Thus the smooth product $\sqrt r\,\nu_x P q_A$ has a first nonzero transverse coefficient somewhere, since $\nu_x\ne0$ at the rim. Factoring out $S^2L_{.001}/(.08+S^2)$ gives (A3), with uniform remainder, including the correction of order $O(s^{2/3})$ in the exponent. This step uses only the finite order property of $U$, not of the inhomogeneous $W$.


## 2. A positive-side test on the actual interior normal ray

For each fixed $\phi$ define $F(s)=w(s,0,\phi)$ for small real $s>0$. It is holomorphic in every small sector $|\arg s|<\pi/2-\delta$, with a polynomial bound there. This property of an interior normal observation does not require an analytic wall. Indeed apply the physical Helmholtz Green formula to $W$ on the true own fluid inside a fixed large sphere. Write $X(s)$ for the physical observation point. Its analytic parametrization is $X(s)=X_0+sN+O(s^2)$ at the rim with $N$ nonzero, real and perpendicular to the wall. For real wall points $Y$ at distance $\le C|s|$ from $X_0$, the complex squared distance (bilinear) is
$$
 s^2|N|^2+|Y-X_0|^2+O_C(|s|^3).
$$
This stays uniformly off the nonpositive cut at distance $\gtrsim_\delta |s|^2$ for small $s$. For the remaining sources take $C$ large and use the dominant positive real square. Thus the fundamental solution and its source derivatives on these fixed real surfaces use one holomorphic root and are bounded by fixed powers of $|s|^{-1}$. This proves the assertion by integration, also after multiplication by $\sqrt r$.

Suppose $W$ has any nonzero jet at the rim. Let $l$ be its least transverse order anywhere there. This is positive by (A1). The leading part of $w$ is harmonic in the two transverse variables as in (M2). It is zero at $\xi=0$ by flatness of the wall and of $g_\pm$. The putative symmetry interchanges $\xi,\upsilon$ on an interior cone of comparable positive coordinates by flatness and connection to the visible plane. Thus the polynomial is symmetric and vanishes also at $\upsilon=0$. Take a fixed $\phi$ where it is not identically zero. By harmonic Cauchy uniqueness on this last line,
$$
          \partial_\upsilon w(s,0,\phi)=s^{l-1}(A_W+O(s)),\qquad A_W\ne0.
$$
The positive wall point $(-d_+,s)$ lies on the exposed face and its image $(s,-d_+)$ lies in the own fluid. This follows also from the fiber inequalities $0<f<g$ at $r>a$. Thus $w(s,-d_+,\phi)=g_+$ by taking the limit of symmetry from the common fluid. Taylor expansion entirely in the own fluid gives
$$
 F(s)=g_+(s,\phi)+d_+\partial_\upsilon w(s,0,\phi)+O(d_+^2)
      =s^{l+1}e^{-u}(A A_W\sin(bu)+o(1)).                         \tag{A4}
$$
Consequently $G(u)=u^{3(l+1)}F((\alpha/u)^3)$ is holomorphic for large $|u|$ through the sector $-.34\le\arg u\le0$, with a polynomial bound, and
$G(u)=e^{-u}(C_1\sin(bu)+o(1))$ for real $u$, with $C_1\ne0$. The Laplace integral
$$
        \mathcal L(p)=\int_{u_0}^\infty e^{-pu}G(u)\,du
$$
is holomorphic for $\Re p>-1$. For $p_*=-1+ib$, Abel averaging gives $\eta\mathcal L(p_*+\eta)\to C_1/(2i)$ as $\eta\downarrow0$, since the other oscillation has nonzero frequency and the bounded error tends to zero. On the other hand for real $p>0$ rotate the infinite ray to $\arg u=-.34$, keeping the finite joining arc. The result is holomorphic for $\Re(p e^{-.34i})>0$, a half-plane containing $p_*$ because $b\sin(.34)>\cos(.34)$. It coincides on the connected overlap by analytic uniqueness. This contradicts the Abel limit.

This part only used that the positive trace was $O(e^{-(1+\epsilon)u})$ and flat, and that the rim jet of $W$ was nonzero. A possible flat inhomogeneous $W$ requires a separate test.


## 3. The zero-jet alternative on the negative side

Suppose all jets of $W$ vanish on the rim. Take a real quadrature of $w$ making that of $D$ nonzero, use the same symbols for these real quantities in this section, and choose a fixed finite trigonometric polynomial $P_0=\sum a_m e_m$ with $\int P_0D>0$. Use the full Green tests $\sum a_m e_m v_m$ of (M4)–(M5) with $\lambda=4n+2/3$ in the intersection sector of rim-moments.md §6. Their outer and residual terms are bounded by $C^{1+\lambda}$ as there. The inner arc tends to zero for each $n$ directly by flatness. Symmetry gives the plane Neumann condition.

Write $d=d_-$, $Q=\partial_\xi w(0,-s,\phi)$ using a smooth extension into the small gap if needed. It is flat uniformly in $\phi$. With $D_m(s)=s^\lambda\partial_\theta v_m(s,\omega)$, the side flux, up to one common sign, is
$$
 s^{-1-\lambda}\int (g_-+dQ)\sum a_m e_m D_m(s)\,d\phi
       + O((1+\lambda)^3s^{-4-\lambda}e^{-1.9u}).                    \tag{A5}
$$
On $d\ge0$ this is just $w(0,-s)=g_-+dQ+O(d^2)$. On $d<0$ the side is $\xi=\beta=-d$. The outward conormal flux there, for $q=(c+\xi)^{-2}+(c+\upsilon)^{-2}$ in (M2), is
$$
 w(-v_\xi-\beta_s v_\upsilon+q\beta_\phi v_\phi)
           +v(w_\xi+\beta_s w_\upsilon-q\beta_\phi w_\phi),
$$
where $v$ denotes the full test. Taylor from $\xi=0$ gives
$v(\beta)=d\,\partial_\theta v(0,-s)/s$ to first order, and $-v_\xi(0,-s)=\partial_\theta v(0,-s)/s$. Since $w(\beta)=g_-$ and $w_\xi(\beta)=Q+O(|d|)$, all omitted terms contain two small factors from $g_-, d,\nabla d$ and obey the stated estimate by the derivative bounds of rim-wave.md §4 along $\rho\ge s$. Integrating on $s$ to a fixed small $s_0$ is valid up to an outer term of cost $C^{1+\lambda}$ by adjusting the cut away from the vertex.

Orienting by $-\sin(\lambda\omega)$, the $g_-$ term gives at least
$$
          c_1\lambda\int_0^{s_0}s^{j+2-\lambda}e^{-\kappa u}\frac{ds}{s}
$$
by (A3) and (M4) for small $s_0$. The nonoscillatory part of $dQ$ is uniformly absorbable for that choice, shrinking $s_0$ further, since $Q=o(s^j)$. The oscillatory part of $dQ$ admits precisely the comparison (W2). Indeed $w(0,-s)=g_-+d\int_0^1w_\xi(-\tau d,-s)\,d\tau$ has the same $C^2$ exponential estimate as before, and the extension residual remains $O(|d|^4)$ by smooth extension from the own fluid. Thus the half-disk corrections and difference estimates of rim-wave.md §§2–3 apply to each retained order. The leading amplitude $a_-$ is radial, so the rotation to $-.33$ and shared-arc comparison of §5 give, including the error in (A5), the absolute bound
$$
 C^{1+\lambda}+C(1+\lambda)^3
     \int_0^{s_0}s^{-\lambda-5}e^{-1.36u}\frac{ds}{s}.
$$
The ratio to the displayed lower bound tends to zero by the same gamma integral comparison, now of orders $3(\lambda+5)$ and $3(\lambda-j-2)$, since $\kappa<1.26<1.36$. This contradicts the actual Green bound. The two jet alternatives exhaust (A1).

The result concerns the full affine derivative at a specific legal finite geometry. It rules out exact cancellation at all the indicated bandwidths and amplitudes. It gives no estimate uniform in bandwidth for a positive norm gap, and does not rule out all possible real smooth wall velocities. The nonlinear exclusion of the center itself is separately established in wave-body.md.


# Sign changes at every scale in the actual physical mixed collar

HM author. The two main ingredients are the exact singular tests from rim-moments.md and a comparison of *overlapping* analytic patches for one fixed finite set of transverse projections. An arbitrarily small nonoscillating secondary displacement can dominate the singular moments. An $O(s)$ relative error in the leading amplitude alone cannot be used through such cancellations.

## 1. A class including the oscillatory numerical center

Use $s=-\upsilon$ on the lower side in the coordinates of rim-moments.md, $d(s,\phi)=-h(-s,\phi)$. Write $u=s^{-1/3}$ in this proof only. Suppose the smooth flat displacement has the following form for sufficiently small $s>0$.
$$
 d(s,\phi)=\Im\{ a(s)\exp[(-1+i b)\alpha u]\}
       +s^2\exp[-\kappa\alpha u]\,[B(\phi)+o(1)] ,
 \quad \alpha>0,\quad b\ge3.4,\quad 1<\kappa\le1.26.            \tag{W1}
$$
Here $a$ is independent of $\phi$, holomorphic for $0<|s|<s_0$, $|\arg s|<0.4$ with $|a(s)|\le C|s|^2$. The second remainder is uniform, with continuous $B$ nonzero on a dense set. Require also
$$
            \|\partial_s^i\partial_\phi^j d\|_\infty
                       \le C_{ij}\exp[-0.99\alpha u],\qquad i+j\le2 .
$$
These derivatives are at real $s$ only and the factors $C_{ij}$ are allowed to depend on the fixed geometry.

**Conclusion.** The same impossibility as §§1 and 6 of rim-moments.md holds, including the real plane experiment with this rim and arbitrary legal completion. The fractional range exclusion of rim-price.md under its remaining hypotheses holds as well. No spectral assumption on either chamber is needed.

## 2. A local analytic estimate with an explicit fraction of the radius

For a fixed Fourier order $m$ write (M2) near the bounding ray as
$$
       L=\partial_\xi^2+\partial_s^2+P(\xi)+Q(s),
$$
where $P,Q$ are real analytic with bounded holomorphic extensions to a fixed complex neighborhood. Let $v$ solve $Lv=0$ in the real half-disk centered at $(0,t)$ of radius $R$ on the $\xi>0$ side, with zero value on the diameter. Suppose $|v|\le M$ and $R,t$ are small. For **each** fixed $0<\delta<1$ the function $\partial_\xi v(0,s)$ is holomorphic in $|s-t|<R$, bounded on $|s-t|\le\delta R$ by $C_\delta M/R$. This also estimates differences of solutions. We only need real solutions, smooth on the open diameter by local Dirichlet regularity.

Here are details giving the indicated radius. For one variable $x$ and potential $p(x)$ set
$$
 (Tf)(x)=f(x)+\int_{-x}^x K(x,y)f(y)\,dy,\qquad
 K_{xx}-K_{yy}=-p(x)K,\quad
 K(x,x)=-\tfrac12\int_0^x p,\quad K(x,-x)=0.
$$
Use $\mu=(x+y)/2,\nu=(x-y)/2$. Integrating $K_{\mu\nu}=-p(\mu+\nu)K$ twice starting at the axes is a contraction on a sufficiently small fixed complex bidisk in the sup norm, by boundedness of $p$. Thus $K$ is bounded analytic uniformly for small real translates of the potential. Two integrations by parts give $(\partial_x^2+p)T=T\partial_x^2$ from the indicated diagonal data. For a zero value at $x=0$ on the positive half-axis one can use the same formula on an odd extension, equivalently the kernel $K(x,y)-K(x,-y)$ for $0<y<x$. Integration by parts has no term at zero because both the value and this kernel vanish there. In both cases $T$ fixes the value and first derivative at zero. On each small centered real interval the operator differs from identity in sup norm by $O(R)$ and is invertible. On a centered complex disk the same applies to holomorphic inputs by integrating along straight segments. Differentiation under the integral gives smooth real inverses on smaller domains, either by solving for successive derivatives using the integral equation or by differentiating in a passive parameter and inverting there.

Apply the half transform in $\xi$ and the full one in $x=s-t$. They and their inverses act on the same real half-disk, since reflections in $s=t$ and contractions of either coordinate toward the center stay in it. They commute. Their combined inverse sends $v$ to a harmonic function there, with zero trace and sup norm at most $CM$. Reflect oddly. The normal derivative along the diameter extends holomorphically with the asserted bound on every smaller disk by the ordinary harmonic power series (order $n$ coefficient at most $CM R^{-n}$). Applying the full $s$ transform back on this holomorphic derivative gives the assertion, since the half transform fixes the first derivative. This proof uses no analytic continuation of the original physical wall.

## 3. How to approximate the unknown pressure, with control on overlaps

Use the smooth candidate quadrature $w$ of rim-moments.md and extend smoothly through its wall into the missing part of the model sector, keeping it unchanged in its own fluid. For this one may use any smooth extension across the smooth wall, or a fixed sufficiently high order Taylor extension in $\xi$ from $\xi=h$ with smooth coefficients on the actual wall. Taking order at least eight, the residual in the full operator of (M7)'s proof is $O(|d|^4)$ in the gap by Taylor's theorem, since its derivatives through order four vanish at the actual wall. This extension is only an auxiliary function in estimates. In particular for
$$
         f_m(s)=\int e_m(\phi)\partial_\xi w(0,-s,\phi)\,d\phi
$$
and the corresponding $w_m$ on the half-disk centered at $(0,t)$, $R=.55t$, one has
$$
 \|Lw_m\|_\infty+\|w_m|_{\xi=0}\|_{C^2}
                \le C e^{-0.84\alpha t^{-1/3}} .
$$
Indeed $s\le1.55t$, $0.99/1.55^{1/3}>0.84$, and
$w(0,-s,\phi)=d(s,\phi)\int_0^1 w_\xi(-\tau d,-s,\phi)\,d\tau$.
The half-disk lies strictly on the negative side of the diagonal except possibly for the wall itself and the extension gap.

Subtract from $w_m$ a solution $z$ of $Lz=Lw_m$ with boundary data on the entire half-disk given by the diameter trace extended constantly in $\xi$. Such a solution exists by scaling and Dirichlet coercivity for small $t$. After subtracting the indicated extension, a quadratic barrier for the zero-trace Poisson problem and a sup norm absorption of the bounded potential give
$$
 \|z\|_\infty\le C e^{-0.84\alpha t^{-1/3}},\qquad
 |\partial_\xi z(0,s)|\le C t^{-1} e^{-0.84\alpha t^{-1/3}}
 \quad(|s-t|\le .49t).
$$
The gradient bound follows also by odd reflection of the zero-trace remainder and the interior gradient estimate for the Poisson equation on scaled disks. Define $F_t$ as the holomorphic normal derivative of $w_m-z$ as in §2. For $|s-t|\le .49t$ its norm is $\le C/t$, and it approximates $f_m$ on the real interval with the indicated derivative error.

A stronger comparison is essential. For two consecutive centers $t,t'=1.04t$, the real half-disk of radius $.45t$ about $t$ lies in both half-disks. On this overlap the two homogeneous solutions differ by the difference of the two $z$'s. They both have zero diameter trace. By §2, on the **complex** disk $|s-t|\le .39t$,
$$
             |F_t(s)-F_{t'}(s)|
              \le C t^{-1}e^{-0.81\alpha t^{-1/3}}.               \tag{W2}
$$
Indeed $0.84/1.04^{1/3}>0.81$. Equality with the local analytic continuation used here follows on the real interval and then by holomorphic uniqueness on the disk. This avoids any uncontrolled propagation of errors through an infinite number of overlapping balls.

## 4. The actual side flux

Use the intersection sector proof in §6 of rim-moments.md. Keep its notation $l,A$, the test order $\lambda=4n+2/3$, and choose $P=\sum a_m e_m$ with $\int PAB>0$. In the side integral over $0<s<s_0$ one can replace the flux by
$$
 s^{-1-\lambda}\int d(s,\phi) w_\xi(0,-s,\phi)
      \sum_m a_m e_m(\phi) D_m(s)\,d\phi,\qquad
 D_m(s)=s^\lambda\partial_\theta v_m(s,\omega).
 \tag{W3}
$$
The absolute error is bounded by
$$
             C (1+\lambda)^3 s^{-4-\lambda}e^{-1.9\alpha u}.
$$
Indeed on $d\ge0$ the sole error is quadratic in $d$ in the wall Taylor formula. On $d<0$ expand $v_m$ from zero at $\xi=0$ to $\xi=-d$. The linear term is $d\partial_\theta v_m(s,\omega)/s$. Along this segment $\rho\ge s$ and the test derivatives of orders $j=0,1,2$ are at most $C(1+\lambda)^2 s^{-\lambda-j}$ by (M4)–(M5), with second angular derivatives from (M5). The correction to $w_\xi$ is $O(|d|)$, and the surface factor differs from one by $O(|\nabla d|^2)$. This proves the bound, without any uniform Taylor expansion in $\lambda d/s$.

In (W3), $D_m$ extends to $|\arg s|\le .33$ for small $|s|$ and
$$
           D_m(s)=-\lambda\sin(\lambda\omega)+O(|s|^{2-\varepsilon})
$$
there uniformly by the very same polynomial norm estimate used in (M5), since $|\log s|\le|\log|s||+.33$. The nonoscillatory second term of (W1), with orientation $-\sin(\lambda\omega)$, therefore contributes at least
$$
        c\lambda\int_0^{s_0}s^{\,l+1-\lambda}
                     e^{-\kappa\alpha u}\frac{ds}{s}                \tag{W4}
$$
for small fixed $s_0$, using $w_\xi(0,-s,\phi)=s^{l-1}(A(\phi)+O(s))$.

## 5. Deforming the oscillatory rows

Consider each $m$ separately for the first term. Since the amplitude is radial, its contribution in (W3) uses only $f_m$. Treat the complex exponential before taking the imaginary part. Partition $(0,s_0]$ into intervals $[t,1.04t]$ with $t=s_0(1.04)^{-j}$, $j\ge1$. Replace $f_m$ on this interval by $F_t$. The total error is bounded by a fixed polynomial in $\lambda$ times
$$
             \int_0^{s_0}s^{-\lambda-5} e^{-1.75\alpha u}\,\frac{ds}{s}.
$$
Rotate each interval to angle $-.33$ with its two circular joins. The entire sector of rotation lies within $|s-t|\le .39t$. For $s=|s|e^{-i.33}$ the power $u$ is $|s|^{-1/3}e^{i.11}$ and the exponential has modulus at most $e^{-1.36\alpha |s|^{-1/3}}$, since $\cos(.11)+3.4\sin(.11)>1.36$. On the joining arcs the corresponding coefficient is at least one. Along a shared arc the two terms enter with opposite signs, so by (W2) one gains a further $0.81$ in that coefficient when $|s|=t$ (apply (W2) at the smaller of the two centers if necessary). The outer endpoint costs $C^{1+\lambda}$. For each fixed $\lambda$ the final inner arc tends to zero.

For clarity the sum over shared arcs, apart from polynomial factors in $\lambda$, is bounded by
$$
       C\sum_{j\ge1} t_j^{-\lambda-5} e^{-1.75\alpha t_j^{-1/3}},
       \qquad t_j=s_0(1.04)^{-j}.
$$
Integrate over $[t_j/1.04,t_j]$ against $ds/s$. There $s^{-\lambda-5}\ge t_j^{-\lambda-5}$ and $1.36(1.04)^{1/3}<1.75$. Thus all errors and rotated intervals together cost at most
$$
       C^{1+\lambda}+C(1+\lambda)^3
       \int_0^{s_0} s^{-\lambda-5}e^{-1.36\alpha u}\,\frac{ds}{s}.
$$
This is little-oh of (W4). Substitution $u=s^{-1/3}$ expresses the integrals as gamma integrals above a fixed cutoff, of respective orders $3(\lambda+5)$ and $3(\lambda-l-1)$, with exponential rates $1.36\alpha$ and $\kappa\alpha$. The fixed cutoff removes a term at most exponential in $\lambda$, whereas the complete integrals grow superexponentially by integration on $[\lambda,2\lambda]$. The quotient of gamma factors grows only polynomially by the integer shift. The rate ratio gives a factor $(1.26/1.36)^{3\lambda}$. Hence the signed integral grows faster than every fixed exponential in $\lambda$, contradicting the actual Green rows. The argument of rim-price.md now applies because it would produce this same smooth field satisfying the mixed conditions if the fractional range inclusion held.

The calculation gives a restriction on **constructing** a match by introducing rapidly alternating displacements flat at every algebraic order. It does not forbid all alternating departures. For example a pure first term with no secondary drift has no lower bound (W4), and the proof does not control general nonradial leading oscillations.


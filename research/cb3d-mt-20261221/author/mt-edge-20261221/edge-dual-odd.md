# Critical circle jets. A uniform inequality for antisymmetric tests

Native Rethlas author note ED, 2026-12-21 UTC. This is a local Green-function estimate. The artificial boundary below belongs only to the local inverse.

## 1. Statement

Fix $b>0$, $K=1$, $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$, $z=a+iu$, $d=|z|$ and $M(a,u)=(u,a)$. Work in the circular tube $d<T$, with the genuine angular variable $\theta$ and with zero Dirichlet outer condition at $d=T$. The unitary conjugation $Y=\sqrt\rho\,U$ from volume $\rho\,da\,du\,d\theta$ to product measure and the Fourier expansion in $\theta$ give, for $-\Delta-1$, the operators
$$
 L_n=-\Delta_z+V_n(t),\qquad V_n(t)=\frac{n^2-1/4}{(b+t)^2}-1,\quad n\in\mathbb Z.
 \tag{ED1}
$$
Here $\Delta_z$ is the ordinary planar Laplacian. Write $N=|n|$. We fix $T$ sufficiently small in terms of $b$ so that $T<\min(b/4,1/8)$, $V_n\ge-C_b$ and $4/T^2>2C_b$. Then $\varphi=2-d^2/T^2$ has $L_n\varphi>0$. Testing by $v/\varphi$ in the ground-state identity
$$
 \int (|\nabla v|^2+V_n|v|^2)=
 \int\varphi^2|\nabla(v/\varphi)|^2+\int (L_n\varphi/\varphi)|v|^2
$$
for zero Dirichlet functions gives coercivity. Dividing by $\varphi$ gives the comparison principle on every subannulus as well. Let $G_n$ be the corresponding real Dirichlet Green kernel on the planar disk, equivalently the angular mode kernel after multiplication of the tube kernel by the two endpoint factors $\sqrt\rho$. It is invariant under simultaneous $M$ at both arguments by uniqueness.

Consider
$$
 v(z)=\sum_{j=0}^J c_j\left.\partial_{x_y}\partial_{t_y}^{\,j}G_n(z,y)\right|_{y=0},\qquad c_j\in\mathbb C.
 \tag{ED2}
$$
The estimate holds equally for every distribution near the center solving $L_nv=0$ off the center in the disk, smooth up to $d=T$ from inside away from the center, vanishing there, and satisfying $v(Mz)=-v(z)$ off the center. In particular odd point tests of any finite order are allowed. Singular distributions supported exactly at the center are ignored when taking norms on punctured regions.

Let $C_0\ge0$, $\lambda>1$, $A>0$, and put
$$
 \mathcal O_r=\{0<d<r,\ a<-C_0d^2\},\qquad
 \Phi_\lambda(d)=\frac{1}{d^2(\log(1/d))^\lambda},\qquad
 D_r(v)=\|e^{-A\Phi_\lambda(d)}v\|_{L^2(\mathcal O_r;da\,du)}.
$$
Thus the squared-norm density may be $e^{-\Phi_\lambda}$ on taking $A=1/2$. For $\ell=\log(1/r)$ set
$$
 E_r=1+\ell+A r^{-2}\left(\ell^{-\lambda}+\frac{\ell^{1-\lambda}}{\lambda-1}\right).
$$
There exist constants $c_b,C_b',\epsilon_b>0$ such that, for $0<R\le T/8$ and $0<r<\min(\epsilon_b R,1/(10^4(1+C_0)))$,
$$
 \sup_{R/2\le d\le2R}\bigl((1+RN)|v|+R|\nabla v|\bigr)
 \le \exp(C_b'E_r-c_b NR)\,D_r(v).
 \tag{ED3}
$$
Constants are independent of the number, order and coefficients of the poles and of $n$. The same constants apply when $T$ is further decreased subject to $R\le T/8$. We prove (ED3) for real $v$ with $D_r(v)\le1$. Division by $D_r(v)+\delta$ and passage to $\delta\downarrow0$ cover the zero-norm case. Real and imaginary parts give the complex case, with a harmless absolute factor.

We will only use the finite-order growth assertion
$$
 |v|+|\nabla v|\le C(v,n)d^{-m(v,n)}
 \quad\text{near }0.
 \tag{ED4}
$$
For completeness, a distribution of order $k$ locally at $0$ pulled back to unit coordinates on a ball of radius $d/4$ about a point of modulus $d$ has norm $O_v(d^{-2-k})$ on unit-ball tests of $C^k$ norm one. Hence it is bounded by the same quantity in $H^{-k-2}$ by planar Sobolev embedding. On the scaled ball the potential and all fixed derivatives are bounded for fixed $n$. Interior elliptic regularity on nested balls then gives (ED4), including the inverse length factor for the derivative. The gain from negative orders follows by applying $(1-\Delta)^{-1}$ on the plane to the equation with a cutoff, whose commutator costs at most one derivative, and iterating. Formula (ED2) defines such distributions, for example by the Dirichlet inverse on finite derivatives of point masses, or by transposition against the jets at zero of the smooth Dirichlet solution on a test function. In particular $D_r(v)$ is finite.

## 2. Exterior mass bound and holomorphic reduction

Put $d_0=r/10$ and $B=\max_{d=d_0}|v|$. For $N\ge N_b$ one has $V_n\ge\nu_bN^2$ with $\nu_b>0$. Then $B\exp(-\sqrt{\nu_b}N(d-d_0))$ is a supersolution on the annulus $d_0<d<T$, including the favorable contribution from the radial first derivative. For the remaining modes use $B\varphi$ as supersolution. By comparison with both signs of $v$,
$$
 |v|\le C_b B\exp(-c_bN(d-d_0)),\quad d_0\le d\le T.
 \tag{ED5}
$$
Here and below $C_b,c_b$ can change between occurrences. Interior estimates on balls of radius $cR/(1+NR)$ with small absolute $c$ yield
$$
 \sup_{R/2\le d\le2R}\bigl((1+RN)|v|+R|\nabla v|\bigr)
 \le C_b B e^{-c_b NR}.
 \tag{ED6}
$$
Indeed we may first take $r<R/10$. A ball of this size lies where $d-d_0\ge R/4$. On scaling a ball of radius $h<1$ with $Nh\le1$ to unit size, $h^2V_n$ and its derivatives are bounded uniformly in $n$. Thus the estimate follows from (ED5), absorbing $1+NR$ into a reduced exponential rate. Likewise,
$$
 |\nabla v|\le C_b(r^{-1}+N)B,\qquad 0.4r\le d\le0.6r.
 \tag{ED7}
$$

Let $\psi=\psi_n(t)$ solve $\psi''=V_n\psi$, $\psi(0)=1$, $\psi'(0)=0$. For the high modes this function is positive and nondecreasing on each ray starting at zero. The ray derivative of its logarithm obeys $g'=V_n-g^2$, $g(0)=0$, so lies between zero and $C_b(1+N)$ by comparison. For the finitely many remaining modes diminish $T$ in terms of $b$ to ensure positivity and a uniform logarithmic derivative bound. Thus on the disk
$$
 \psi>0,\qquad |\nabla\log\psi|\le C_b(1+N).
$$
Use $\partial=(\partial_a-i\partial_u)/2$ and $\bar\partial=(\partial_a+i\partial_u)/2$. For real $p=v/\psi$ the equation is $\mathrm{div}(\psi^2\nabla p)=0$. Consequently on the punctured disk
$$
 w=2\psi\partial p,\qquad \bar\partial w=-(\partial\log\psi)\overline w.
$$
In particular $|w|=\psi|\nabla p|$. Set $\beta=-(\partial\log\psi)\overline w/w$ on $0<d<r$, $w\ne0$, and set it to zero elsewhere. Then
$$
 S(z)=\frac1\pi\int_{|\xi|<r}\frac{\beta(\xi)}{z-\xi}\,dA_\xi,\qquad
 |S|\le C_b(1+N)r,\qquad H=e^{-S}w
 \tag{ED8}
$$
give a continuous $S$ and a holomorphic $H$ on $0<d<r$. Indeed translation continuity of the locally integrable kernel on bounded sets gives continuity, and $\bar\partial S=\beta$ distributionally. Mollifying $S$ proves $\bar\partial H=0$ locally away from $0$ by uniform convergence and $L^1_{\rm loc}$ convergence of the mollified right side. By (ED4), $H$ has at most a finite pole at zero. No bound on its order enters the constants.

Antisymmetry gives $p=0$ where $a=u$. Integrate $p$ along the circle $d=d_0$ starting at such a point and use the logarithmic derivative bound on $\psi$ to obtain
$$
 B\le C_b r \exp(C_b(1+N)r)\sup_{d=d_0}|H|.
 \tag{ED9}
$$

## 3. Reaching the two sides at the critical angle

The weight forces care with the angle near the origin. Put $\kappa=8(1+C_0)$ and
$$
 z=\Psi(\zeta)=\zeta+\kappa(1-i)\zeta^2,\qquad \zeta=X+iY,\qquad s=r/2.
$$
On $|\zeta|\le 2r$ this map is injective by the difference formula, its image contains $d\le r$ by the boundary argument principle, and $0.95|\zeta|\le d\le1.05|\zeta|$. Explicitly,
$$
 a=X(1+\kappa X+2\kappa Y)-\kappa Y^2,\qquad
 u=Y(1+\kappa Y+2\kappa X)-\kappa X^2.
$$
If $X\le0$ and $0<|\zeta|\le s$, then $a\le-|X|/2-\kappa Y^2\le-\kappa|\zeta|^2\le-(C_0+2)d^2$. If $Y\le0$ the corresponding bound holds on $u$. By oddness and preservation of $d$, the reflected observation region $M\mathcal O_r$ has the same weighted norm. Thus all these points, including both boundary rays of the first quadrant, have a ball of radius
$$
 h=\frac{c\,d^2}{1+Nd^2}
$$
in one of the controlled regions, with $c>0$ an absolute small constant. In fact the gradients of $a+C_0d^2$ and $u+C_0d^2$ are bounded by $2$ there. On this ball the modulus lies between $|\zeta|/2$ and $2|\zeta|$. The scaled interior $L^2$ to $C^1$ estimate and (ED8) now imply
$$
 \log^+|H(\Psi(\zeta))|
 \le C_b\left(1+Nr+\log\frac1{|\zeta|}
     +\frac{A}{|\zeta|^2\log^\lambda(1/(2|\zeta|))}\right).
 \tag{ED10}
$$
Here and below $\log^+0=0$. Indeed $|w|\le|\nabla v|+C_b(1+N)|v|$ is bounded at the center by $C_b h^{-2}$ times the unweighted $L^2$ norm on the ball since $Nh\le1$. This last norm is at most the exponential of $4A/(|\zeta|^2\log^\lambda(1/(2|\zeta|)))$. Finally $\log(1+Nd^2)\le Nr$. On the whole arc $|\zeta|=s$ one also has
$$
 \log^+|H(\Psi(\zeta))|
 \le \log^+ B+C_b(1+\ell+Nr)
 \tag{ED11}
$$
by (ED5), (ED7), (ED8) and $\log(1+Nr)\le Nr$.

## 4. Removing the pole without a loss depending on its order

Map the first quadrant $|\zeta|<s$ by $\xi=\zeta^2$ onto the upper half-disk of radius $s^2$. There the function
$$
 h_*(\xi)=\log^+|H(\Psi(\sqrt{\xi}))|
$$
is subharmonic. Let $g(\tau)$ be the right side of (ED10) evaluated at $|\zeta|=\sqrt{|\tau|}$ for $0<|\tau|\le s^2$, extended by zero outside this interval. It is integrable since
$$
 \int_0^{s^2}\frac{dt}{t\log^\lambda(1/(2\sqrt t))}
     =\frac{2}{\lambda-1}\ell^{1-\lambda}.
 \tag{ED12}
$$
Write $\mathcal P g(\xi)$ for the upper half-plane Poisson extension. Define
$$
 \omega(z)=\frac2\pi\arg\frac{1+z}{1-z}, \qquad |z|<1,\quad \Im z>0.
$$
This is the harmonic measure of the upper unit semicircle. Its values lie between zero and one. The side bound (ED10) and the arc bound (ED11) imply
$$
 h_*(\xi)\le\mathcal P g(\xi)+
 \omega(\xi/s^2)\bigl(\log^+B+C_b(1+\ell+Nr)\bigr).
 \tag{ED13}
$$
To justify the missing endpoint at zero, first cut out $|\xi|\le\varepsilon$ and add to the right side
$$
 C_{v,n,r}(1+\log(1/\varepsilon))\,\omega(-\varepsilon/\xi).
$$
This dominates the inner boundary data by (ED4), (ED8). All other sides have the required domination by nonnegativity and the specified boundary limits. The finitely many corner points can be omitted by adding arbitrarily small positive multiples of $\log(4s^2/|\xi-\xi_{\rm corner}|)$ on this bounded domain, applying the maximum principle, and then decreasing these multiples to zero. At each fixed interior point $\omega(-\varepsilon/\xi)=O(\varepsilon/|\xi|)$ as $\varepsilon\downarrow0$. This proves (ED13) for each finite pole before taking any supremum over tests.

At $d=d_0$, the preimage satisfies $|\zeta|\asymp r$ and $|\zeta|\le s/2$, so $|\xi|\asymp r^2$ and $|\xi|\le s^2/4$. Thus the harmonic measure factor in (ED13) is bounded by an absolute $\eta<1$. For $|\tau|\le c_1 r^2$ with small absolute $c_1$, the Poisson kernel is $O(1/r^2)$. Integrate (ED10) on that portion using (ED12) and $\int_0^{s^2}\log(1/t)\,dt=O(r^2(1+\ell))$. On the remaining portion use the uniform bound for $g$ there and Poisson mass at most one. This gives $\mathcal P g(\xi)\le C_b(E_r+Nr)$.

For preimages outside the open first quadrant, (ED10) already gives the same bound. Hence
$$
 \sup_{d=d_0}\log^+|H|\le\eta\log^+B+C_b(E_r+Nr).
$$
By (ED9), $(1-\eta)\log^+B\le C_b(E_r+Nr)$. Inserting this in (ED6) and choosing $\epsilon_b$ small enough to absorb the $Nr$ term proves (ED3).

## 5. Scope

The proof only needs control of the two curved sides to order $d^2$ with a fixed margin, plus the points outside their intervening quadrant on the inner comparison circle. It uses neither analyticity of a physical wall nor a replacement of the original PDE by its frozen symbol. The outer Dirichlet condition is used in (ED5). An arbitrary regular addition to the kernel cannot be silently inserted. The estimate for all finite odd tests is uniform, so it applies to their completion under the observation norm for the exterior observation map. It does not follow that a norm limit still has a pole of finite order. The borderline $\lambda=1$ makes (ED12) divergent, which locates the failure of this argument and does not itself prove impossibility. The symmetric low rows, the realization of a control by a physical wall, and any implication for a genuine matching obstacle require separate arguments.

# Simultaneous real jets and a lattice of genuine pairs

Use all conventions of kelvin.md. We retain $\lambda>1$. The following refinement adds exact zeros at both endpoints of many intervals. The scale $r$ is chosen only once at the end. All required estimates are uniform for sufficiently small $r$, including for arbitrarily many pairs. The points used are exactly on the prescribed physical schedule. At the end of this section all statements involving the scale $r$ are for one fixed choice.

## 1. The actual schedule on a perturbed lattice

Let $i\ge i_0$ be an integer, and $m_i$ the exponent of 2 dividing $i$. Write
$$
 \theta_m=\pi/[12(m+1)],\qquad c_m=\cos\theta_m,\quad s_m=\sin\theta_m,
 \qquad e_m=(a_m,a_m,s_m),\quad a_m=c_m/\sqrt2
$$
in the $(a,u,s)$ frame. Use
$$
 X_i^\pm=P+(r/\rho_i^\pm)e_{m_i},\qquad
 \rho_i^- = r(D+(2j_i)^{1/3}),\qquad
 \rho_i^+= r(D+(2j_i+1)^{1/3}).
$$
Choose $j_i$ in the progression $2^{m_i}(2l-1)$, $l\ge1$, so that $z_i^-=c_{m_i}\rho_i^-$ is as near $i$ as possible (choose the smaller index at a tie). Write $z_i^+=c_{m_i}\rho_i^+$ and $d=(i,\pm)$ for an individual node. Uniformly for $i\ge i_0$, with small $r$ and $rD\le1$,
$$
    |z_i^\pm-i|\le C r^3/i,\qquad
    \Delta_i=\rho_i^+-\rho_i^-\asymp r^3/i^2 .
$$
Indeed the ideal real index is comparable to $(i/r)^3$, and rounding changes it by at most $2^{m_i}\le i$. Apply the mean value theorem. All groups are disjoint because different directions have disjoint progressions and for the same direction there is unit separation in the unperturbed $z$ lattice. The first selected index is past any fixed prefix for sufficiently small $r$. For every fixed $m$ there are at least
$$
                 C_m H_1^{1/3}                                    \tag{L1}
$$
selected $j_i\le H_1$ with $m_i=m$ when $H_1$ is sufficiently large. This follows by counting $i\le c r H_1^{1/3}$ in the corresponding arithmetic progression. Constants can depend on the one final material. Indeed in each direction $\sum_i 1/\rho_i^-$ diverges, but $\sum_i(\rho_i^-)^{-1-\epsilon}<\infty$ for every $\epsilon>0$, and $\sum_i 1/j_i<\infty$. The first divergence is not the required Blaschke condition.

## 2. Actual interior source tests and the inverted-plane data

Translate $P$ to zero in this calculation. Let $J$ negate $a$ and keep $Y=(u,s)$. For each node let $Z_d=e_{m_i}/\rho_d$, so the physical source is at $rZ_d$. Use the real test
$$
 H_d(X)=r\,\partial_{X'_x}\left[
       \frac{\cos |X-X'|}{4\pi|X-X'|}
       -\frac{\cos |X-JX'|}{4\pi|X-JX'|}\right]_{X'=r Z_d}.
                                                               \tag{L2}
$$
The derivative acts on the source variable, including through $J$. Its direction is $e_x=(-1,1,0)/\sqrt2$. This test is odd in $a$, has one pole in the fluid and its image in the material, and is regular at zero. All real fluid points in question are strictly in the stated cone. Their images are strictly below the actual wall, since their negative $a$ coordinate has size comparable to their distance to zero. Both points lie under the region where the cutoff is one in (K11).

For $A>0$, $V\in\mathbb R^2$ write
$$
 P_0(A,V;\xi)=\frac{A}{2\pi(A^2+|\xi-V|^2)^{3/2}},\qquad
 Q_\rho^0(\xi)=\rho^3\left.\partial_{e_x}^{(A,V)}
                    P_0(A,V;\xi)\right|_{(A,V)=\rho e_m}.
$$
The direction $m$ is held fixed when the radius varies. Use the real-analytic function on the inverted plane
$$
 Q_d(\xi)= Q_{\rho_d}^0(\xi)+
  \int_0^1 L_{\rho_d}(t) Q_{\rho_d/t}^0(\xi)\,dt,\qquad
 L_\rho(t)=\sum_{j\ge1}
 \frac{(-r^2/(4\rho^2))^j}{j!(j-1)!}\,t^{3/2}(1-t)^{j-1}.         \tag{L3}
$$
In particular the integral is uniformly convergent, even on a complex strip of small fixed width, since $Q_\rho^0$ is a uniformly bounded function of $\xi/\rho$ there. The equation connecting (L2) and (L3) is that the expansion in (K2) of $H_d$ outside its pole sphere uses exactly the homogeneous Taylor coefficients of $Q_d$ at the origin as the $p_k$.

First work in the variable $X/r$ at wave number zero, with test multiplied by $r$. Kelvin inversion of the odd difference of Newton kernels with source $Z$ gives the odd difference with source $Z/|Z|^2$, times $|Z|^{-1}$. This follows from the exact inversion formula for distance. The original source derivative after scaling is $\partial_{Z_x}$, tangent to the sphere at $Z=Z_d$. Hence the prefactor derivative is zero and the source change is $\rho_d^2 e_x$. Taking the $a$ derivative on the plane of the inverted variable gives precisely $Q_{\rho_d}^0$, since the normal derivative of the odd Newton difference is $P_0$. The homogeneous Taylor terms therefore give the harmonic multipoles in (K2) with $S_n=1$.

For nonzero wave number the angular coefficient of order $n$ is multiplied by $S_n(|X|)$ at the outer radius and by
$$
 T_n(r/\rho)=\sum_{j\ge0}\frac{(-r^2/(4\rho^2))^j}{j!(n+3/2)_j}
$$
at the source, with rising factorial notation. To see this directly, project the fundamental solution onto a unit spherical harmonic. As a function of the two radii it is regular at the smaller radius zero and solves the radial homogeneous equation away from equality. The regular solution normalized by the leading power of the radius has the displayed multiplier by the radial recurrence. At the larger radius the singular solution is exactly the one in (K2): the Taylor expansion in the smaller source variable, homogeneous of order $n$ there, has only powers $-1-n+2j$ of the larger radius by the cosine series, so cannot have the regular component starting at $n$ and increasing by two. Here one may first take the order-$n$ harmonic moment in the source angle: the zonal distance kernel pairs equal angular degrees only, by orthogonality (equivalently the addition formula for spherical harmonics). Its leading outer singular coefficient agrees with the Newton coefficient by that same series. Thus both multipliers, and no extra term, occur. This also follows from NIST DLMF 10.60.1. The source derivative is tangential, so it does not differentiate the regular radial multiplier. These expansions converge normally at least when the radius ratio is sufficiently small, by the Taylor series in the vector source and the harmonic bounds of §2 of kelvin.md. For $k=n-1$, the identity
$$
 \frac1{(k+5/2)_j}=\frac1{(j-1)!}\int_0^1 t^{k+3/2}(1-t)^{j-1}\,dt
$$
and $Q_\rho^0(t\xi)=Q_{\rho/t}^0(\xi)$ prove (L3).

## 3. The dual from an antisymmetric harmonic function

We need the estimates (K1) uniformly on **all finite sums**
$$
                 q=q_{\rm pol}+\sum_d b_d Q_d,                    \tag{L4}
$$
where $q_{\rm pol}$ is an arbitrary polynomial. The precise paired bound we prove is
$$
          |b_i^-+b_i^+|+|\Delta_i b_i^+|
                      \le C e^{C_0 i}\|q\|_+.                    \tag{L5}
$$
This avoids the inverse separation of the two nodes. The auxiliary harmonic calculation below concerns only the norm of this system of *test functions*. The exact Helmholtz correction (L3) is retained.

### 3.1. A decaying factor in the seam direction

Use $1<\lambda_0<\lambda$. Choose $p_j=c/[j\log^{\lambda_0}(e+j)]$, $j\ge1$, with $c>0$ so small that $\sum p_j<1/4$. Use
$$
 \phi(s)=e^{is}\prod_{j\ge1}
         \frac{\sin(p_j s+i)}{(p_j s+i)\sinh(1)} .
$$
Here and in complex arguments $i$ as the imaginary unit will be clear from context. This product is entire by normal convergence. The individual sinc factor is the characteristic function at $p_js$ of a probability on $[-1,1]$ with density proportional to $e^{-y}$. Hence $\phi$ has frequencies supported in $[3/4,5/4]$ by summing independent bounded variables. The integral bound and sine formula give
$$
 |\phi(s+i b)|\le C\exp(C|b|-c' |s|/\log^{\lambda_0}(e+|s|))
                           \qquad(s,b\in\mathbb R).               \tag{L6}
$$
Indeed each factor costs at most $e^{p_j|b|}\min(1,C/(p_j|s|))$, and the first $c'|s|/\log^{\lambda_0}(e+|s|)$ factors gain a fixed factor for large $|s|$. Thus every polynomial moment in $s$ vanishes, also for each fixed imaginary translation, by the frequency gap. In a fixed strip $|\Im s|\le2$ the function has no zeros and $|\phi'/\phi|\le C$. This follows from the logarithmic derivative of the sinc factors as $1+p_j\Im s\ge1/2$ and $\sum p_j<\infty$. Consequently $|\phi(s)|\ge e^{-C|s|}$ on the real axis.

### 3.2. How the true poles act

For an entire function $g$ satisfying
$$
        |g(t+i b)|\le C_g \exp(-A t+2\pi|b|),
                             \quad t\ge0,\ b\in\mathbb R,         \tag{L7}
$$
where $A$ is a sufficiently large **fixed** constant, set
$$
 W(t,x,s)=x\,\mathop{\rm avg}_{\omega\in S^2}
           g(t+i x\omega_1)\phi(s+i x\omega_2).
$$
This auxiliary $W$ is unrelated to the physical outgoing difference. The sphere average has total mass one. It is harmonic in $(t,x,s)$, with value zero and $x$ derivative $g(t)\phi(s)$ at $x=0$. Indeed expand the entire functions in $x$ on compact sets. The sphere average of $(\omega_1 X+\omega_2 Y)^{2l}$ is $(X^2+Y^2)^l/(2l+1)$ by rotation and integration, as an identity of polynomials. Thus the coefficient of $x^{2l+1}$ is $(-1)^l(\partial_t^2+\partial_s^2)^l[g(t)\phi(s)]/(2l+1)!$, and the even coefficients vanish. This proves the equation. The function is antisymmetric under $a\leftrightarrow u$. In the quadrant $a,u\ge0$, so $|x|\le t$, it is bounded by
$$
 C C_g \exp[-c t-c|s|/\log^{\lambda_0}(e+|s|)]
$$
by (L6)–(L7) and the large choice of $A$.

Let $h(u,s)=W(u/\sqrt2,u/\sqrt2,s)$ for $u\ge0$, extended oddly in $u$. This is continuous, since $W$ has the factor $x$. We have $\|h/v\|_2\le C C_g$ by the decay and $\lambda_0<\lambda$, and all polynomial moments vanish by the $s$ frequency gap and Fubini. Let $V$ be the Poisson integral with data $h$ in $a>0$. It is bounded harmonic, continuous to the boundary, odd in $u$. Then
$$
              V(a,u,s)-V(u,a,s)=W(t,x,s)
                     \qquad(a,u>0).
$$
Both sides have the same values on the two faces of the quadrant. Uniqueness of bounded harmonic functions here follows by odd reflections through both faces, then Liouville. Indeed one can first reflect across a face away from the edge and then across the other plane, where the reflected function has continuous zero values including at the edge. These are harmonic Dirichlet reflections, with no extension of the physical wall being posited.

The point $(a,u,s)=\rho e_m$ is on the diagonal. It follows that
$$
     \int h Q_\rho^0=\rho^3(\partial_x V)(\rho e_m)
                         =\tfrac12\rho^3g(c_m\rho)\phi(s_m\rho).
$$
Put $\beta_i=s_{m_i}/c_{m_i}$, $c=c_{m_i}$ in any formula for group $i$. In view of (L3),
$$
  \int h Q_i^\pm =
     \tfrac12(\rho_i^\pm)^3 \phi(\beta_i z_i^\pm)
                         \mathcal L_i g(z_i^\pm),                 \tag{L8}
$$
where
$$
 \mathcal L_i g(z)=g(z)+\int_0^1 L_{z/c}(v')\, (v')^{-3}
        \frac{\phi(\beta_i z/v')}{\phi(\beta_i z)}\,g(z/v')\,dv' .
$$
The integrals interchange directly, for instance by the uniform bound on $Q_{\rho/v'}^0$ and integrability of $h$. In estimating the analytic perturbation of the identity near a pair we use
$$
 \left|\frac{\phi(\beta_i z/v')}{\phi(\beta_i z)}\right|
        \le C \exp\big[C |z|(1/v'-1)\big],
                    \qquad |z-i|\le1/4,\quad 0<v'\le1 .            \tag{L9}
$$
To see this, compare along the segment using the bounded logarithmic derivative when $|\beta_i z(1/v'-1)|\le1$ or the whole segment stays in the strip. Otherwise leaving the strip requires $1/v'-1$ bounded below by a fixed large constant. Now use (L6) for the numerator and the strip lower bound for the denominator.

### 3.3. Uniform interpolation at the perturbed integer pairs

Use the entire function
$$
 B(z)=\sin^2(\pi z)
             \prod_{j\ge i_0}\frac{(z-z_j^-)(z-z_j^+)}{(z-j)^2}.
$$
For $|z-j|\ge1/8$ for all those integers, the product is bounded above and below in modulus by fixed positive constants. Indeed the sum of $C r^3/(j|z-j|)$ is uniformly bounded, by Cauchy–Schwarz and the integer spacing, and each ratio change is small. The product converges normally off the centers. The removable values and the maximum principle on disks give $|B(z)|\le C e^{2\pi|\Im z|}$ everywhere. Write
$$
       D_i(z)=(z-z_i^-)(z-z_i^+),\qquad B_i(z)=B(z)/D_i(z).
$$
On $|z-i|\le1/4$, $B_i$ has modulus bounded above and below by positive constants by the same product with the $i$ factor removed and the sine divided by its central zero.

Seek an entire function of the form
$$
 g(z)=e^{-A z}B(z)\sum_{j\ge i_0}
       \frac{\alpha_j+\delta_j(z-z_j^-)}{D_j(z)},\qquad
       \|b\|_*=\sup_j j(|\alpha_j|+|\delta_j|)<\infty .            \tag{L10}
$$
All singularities are removable. Outside the disks of radius $1/8$ the sum converges normally and is bounded by $C\|b\|_*$, using again $\sum1/(j|z-j|)$. The maximum principle on those disks applied before multiplying by $e^{-Az}$ proves (L7) with $C_g=C\|b\|_*$.

For each $i$ divide $\mathcal L_i g(z)$ by $e^{-Az}B_i(z)$ near the pair. Report its value at $z_i^-$ and its divided difference between the two nodes with denominator $z_i^+-z_i^-$. The term from $g$ alone gives exactly $(\alpha_i,\delta_i)$ since all other terms vanish at those two points. The normalized integral is holomorphic for $|z-i|<1/4$ and bounded there by
$$
                       C r^2 i^{-2}\|b\|_* .
$$
Indeed $|L_{z/c}(v')|\le C r^2 i^{-2}(v')^{3/2}$ and (L7) and (L9), with $A$ fixed sufficiently large, leave exponential decay $C\exp[-c' i(1/v'-1)]$ after division by $e^{-A z}B_i(z)$. Cauchy bounds the divided difference by the same type of bound independently of the tiny spacing. The sequence map is identity plus an operator of norm $O(r^2)$ in the displayed norm. It is invertible by the Neumann series.

For a given group $k$, prescribe (L8) equal to $1,1$ there, or respectively $0,\Delta_k$, and zero elsewhere. After division by $\tfrac12(z/c)^3\phi(\beta_i z)e^{-Az}B_i(z)$ the resulting value and difference sequence has norm at most $C e^{C_0 k}$. Indeed on the target disk the prescribed values come from either $1$ or $(z-z_k^-)/c_{m_k}$, and the lower bounds and Cauchy apply. Thus (L10) supplies $g$ satisfying (L7) at this cost. Integrating (L4) against the two resulting $h$ and using weighted Cauchy–Schwarz proves (L5).

## 4. The enlarged estimates without loss in the number of nodes

Return to (L4). The precise high-frequency bound underlying the construction is, for $|\zeta|\ge1$,
$$
 |\widehat Q_\rho(\zeta)|+
       |\partial_\rho\widehat Q_\rho(\zeta)|
       \le C (1+\rho|\zeta|)^C e^{-c\rho|\zeta|}.                  \tag{L11}
$$
Here $Q_\rho$ means (L3) at fixed $m$. For $Q_\rho^0$ this follows by differentiating $e^{-\rho a_m|\zeta|-i\rho(a_m,s_m)\cdot\zeta}$ in the source, then multiplying by $\rho^3$. In (L3) use $|L_\rho|+|\partial_\rho L_\rho|\le C t^{3/2}$ and absorb any fixed powers of $t^{-1}$ in the stronger exponential with $\rho/t$. Formula (L5) now applies, because the contributions of each group are exactly
$$
 (b_i^-+b_i^+) Q_i^-+(\Delta_i b_i^+)\,\frac{Q_i^+-Q_i^-}{\Delta_i}.
$$
For any fixed strip width, choose a sufficiently large compact Fourier cutoff equal to one on a disk of radius $T_0$, with the faster decay kernel of (K1). Then
$$
             q=K_0*q+q_{\rm high},\qquad
 \sup_{|\Im\xi|\le M}|q_{\rm high}(\xi)|\le C_M\|q\|_+             \tag{L12}
$$
for $M$ fixed below a small constant times $i_0$. Indeed the polynomial part has no high frequencies. For the other terms use the mean value theorem in $\rho$ in (L11) and take $T_0$ large enough to absorb $e^{C_0 i}$. The resulting Fourier integrals with factor $e^{M|\zeta|}$ are summable over all groups. This argument works for arbitrarily many groups at once.

The proof of (K1) now applies to $q$ instead of a polynomial. The extra term is bounded in the strip by (L12), hence also by $C_M v(\Re\xi)^{-1}\|q\|_+$ since $v$ is bounded. Its squared mass with weight $v^2$ in $|\xi_1|<\delta$ is at most $C\delta\|q\|_+^2$. Taking $\delta$ small as there gives the equivalence of norms and the same evaluation and fixed derivative estimates. In the completion the representatives need be holomorphic only in a fixed strip. Choose $i_0$ so that the strip includes the complex ball of radius 100 about zero, increasing this fixed constant if needed. The coefficient estimates there hold with any fixed smaller radius. The proof of (K4) uses just such a fixed radius, since the subtraction of the $k<j$ terms is made with $tR\le1$ for the small-argument Taylor bound, and the individual coefficients on the unit disk suffice on the remaining range.

For a finite combination let $H_{q,r}$ be the sum of the corresponding multipoles and (L2). Equations (K3)–(K6) hold in their stated ranges and with the same type of constants. To clarify continuation in (K3), use the integral formula in the proof of (K4) for each $j\ge1$, including the separately treated $k<j$ terms, and use $q(\xi)$ for the order-zero radial sum. This defines a real analytic function on the real punctured annulus in question, also in the small complex neighborhoods used in (K5) by the same normal convergence estimates. Near the low-$R$ end the homogeneous series converges and gives (K3) by the exterior expansion of (L2). Hence throughout the annulus this representation equals the actual plane derivative by real analytic continuation. The $a$ series for (K5) is valid because the Cauchy data are analytic there, and reducing the fixed $c_0$ if needed the real neighborhoods are away from all poles: each pole is at normal distance comparable to its own full radius. Formula (K6) follows directly from the exterior expansion at $r/S$ small, with bounded Taylor coefficients of $q$ on a fixed disk. In particular all bounds with low Taylor terms removed hold in the enlarged space.

## 5. The true simultaneous equations

Replace $\mathcal P$ in §3 of kelvin.md by the closed span of its original tests and all $Q_d$. Each homogeneous Taylor term of a new test satisfies the original test-space condition. In fact, in degree $n$ its harmonic pairing with a regular odd-in-$a$ harmonic polynomial is proportional to the source derivative of that polynomial at the node, by the Newton expansion and reflection in the plane $a=0$. Equivalently integrate the harmonic Green form on a large half sphere containing the node, where only degree $n$ contributes, and use the odd images and zero trace on the plane. The source multiplier $T_n(r/\rho_d)$ depends only on the radius and does not affect this assertion. The direction $e_x$ is normal to the mirror, so this derivative annihilates every harmonic invariant under interchange of $a,u$. This is why the low Taylor subtraction of §5 is still legitimate. The weighted orthogonal decomposition still takes out the entire space of polynomials through degree one first.

For each $Q_d$ replace the flux in (K7) by the **actual** functional $r\,\partial_x\Re U(P+rZ_d)$. That is the correct term in (K11): the distribution $-(\Delta+1)H_d$ pairs against a smooth function as $r$ times its source derivative in the physical fluid, since the image is outside the fluid. Integrating the cutoff divergence, or excising the pole, adds this functional to the left side of (K11) and does not change its right side. The regular target with leading polynomial $au$ is symmetric on the mirror, so the target for $Q_d$ is zero. Finite polynomial test relations remain the original jet equations. These assignments are unambiguous by (L5).

Keep the chart (K8) and finite calibration, including the initially prescribed imaginary pressure and complex prefix. Choose $i_0$ large, independent of the small $r$. The estimates just proved replace the polynomial-only estimates of §§1–2. They are uniform in $r$ and the allowed homogeneous terms of every new test through $d_0$ are exactly among the calibrated ones. Thus the center defect estimate follows with the very same subtraction and (K6), even though the center was **not** calibrated separately at the new points. The remaining estimates in §§4–6 use only strip analyticity of controls, those uniform bounds, the exact Green formula and the two lowest polynomial levels. For fixed small $r$ the completion and node list do not depend on the auxiliary parameters. Therefore the same two contractions followed by the auxiliary Brouwer step give one physical material with the jet, low pressure, entire two-dimensional eigenspace, fixed prefix and independent strict mismatch of kelvin.md, and in addition
$$
                 \partial_x\Re U_A(X_i^-)=
                 \partial_x\Re U_A(X_i^+)=0\quad\text{for every }i.
$$
The displacement is still smooth and analytic off $P$, obeys (K0) and preserves the seam. The uniform bounds are for all node counts at one fixed scale, and at no point was a decaying point value treated as an exact zero. Each solution pays both members of every selected pair. Count (L1) is still below the threshold required to force identity. The obstruction at a point of the reflected wall is unchanged.

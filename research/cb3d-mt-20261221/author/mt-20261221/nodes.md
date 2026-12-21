# Actual pairs together with the full real jet by an enlarged moment space

Continue with all conventions of kelvin.md. We keep $\lambda>1$ fixed and independently choose any $\sigma>1$. The following refinement adds exact zeros at both endpoints of many intervals. The scale $r$ is chosen only once at the end. All estimates required before that choice are uniform for sufficiently small $r$. In particular the construction does not change the prescribed physical schedule. The Kelvin coordinate of a point on it does depend on the final chosen $r$.

## 1. A separated set of pairs

For group $i$ use the physical points $X_i^\pm=P+(r/\rho_i^\pm)e_{m_i}$, where
$$
 \rho_i^- = r(D+(2j_i)^{1/3}),\qquad
 \rho_i^+= r(D+(2j_i+1)^{1/3}),\qquad
 e_m=(a_m,a_m,s_m)
$$
in the $(a,u,s)$ frame, with $a_m=\cos(\pi/[12(m+1)])/\sqrt2$ and $s_m=\sin(\pi/[12(m+1)])$. Use the specified indices $j_i=2^{m_i}(2l_i-1)$. Write the index $d=(i,\pm)$ for an individual node, $\rho_d=\rho_i^\pm$. Set $R_n=2^n$. In each block $n\ge n_0$ assign $m_i$ equal to the exponent of 2 in $n$, and select
$$
       M_n=\left\lfloor R_n/(\log R_n)^\sigma\right\rfloor
$$
pairs, with $\rho^-$ approximately equally spaced on $[R_n,1.1 R_n]$. More precisely divide this interval into $M_n$ equal parts and round each midpoint to the nearest admissible $\rho^-$. The rounding error is $O(n r^3/R_n^2)$ by the mean value theorem, since $2^{m_i}\le n$ and $rD\ll R_n$. The paired separation is comparable to $r^3/R_n^2$. Thus all groups are disjoint, beyond any fixed initial prefix by making $r$ small. The separation within each block between different groups is at least $c(\log R_n)^\sigma$ times the difference of their positions in the list. For any fixed $m$, the gap in block indices having this assignment is $2^{m+1}$. Consequently for every sufficiently large $H_1$ at least
$$
              c_m H_1^{1/3}/(\log H_1)^\sigma                      \tag{L1}
$$
of the selected $j_i\le H_1$ have that direction. Indeed the last full block of the appropriate assignment has $R_n$ comparable to $rH_1^{1/3}$ with constants depending on $m$. The sum of $1/\rho_d$ is finite. In particular this selection itself does not pay the divergent Blaschke cost.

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

## 3. Dual interpolation with a common exponential weight

We need (K1) uniformly on *all finite sums*
$$
                 q=q_{\rm pol}+\sum_d c_d Q_d                     \tag{L4}
$$
with $q_{\rm pol}$ an arbitrary real polynomial. The following coefficient estimate will suffice:
$$
                  |c_d|\le C e^{C_0\rho_d}\|q\|_+.                \tag{L5}
$$
All constants are independent of $r$, the degree and the finite set. Individual evaluation at the two nearly coincident poles could cost their inverse separation $O(R_n^2 r^{-3})$. For this reason we will prove a **paired** version instead of (L5) as written. Put
$$
      \Delta_i=\rho_i^+-\rho_i^-,\quad b_i=c_i^-+c_i^+,\quad
      d_i=\Delta_i c_i^+ .
$$
The precise bound is
$$
      |b_i|+|d_i|\le C e^{C_0 R_n}\|q\|_+,\quad i\text{ in block }n. \tag{L6}
$$
Below all dual tests use the plus weight. It has no zero along the line $\xi_1=0$.

### 3.1. Analytic interpolation on each Fourier direction

Write $\omega(\theta)=(\cos\theta,\sin\theta)$, initially on a short interval around zero and then in a fixed small complex neighborhood. Put
$$
 \gamma_i=a_{m_i}+i\omega\cdot(a_{m_i},s_{m_i}),\qquad
 z_i^\pm=\gamma_i\rho_i^\pm,\qquad \mu=(-1+i\cos\theta)/\sqrt2.
$$
Uniformly, $\Re\gamma_i>c>0$, $|\mu|>c$, and $0.9<|\gamma_i|<1.1$ on a sufficiently small neighborhood, since at zero the modulus is $\cos(\pi/[12(m_i+1)])$. In particular different dyadic blocks are separated by a positive fraction of the larger modulus. All the constructions in this subsection are holomorphic in that same neighborhood, without conjugating $\gamma_i$.

For a holomorphic function $f$ define a row at either node of group $i$ by
$$
 (\mathcal L_i f)(z)
       = f(z)+\int_0^1 L_{z/\gamma_i}(t)t^{-3}f(z/t)\,dt .          \tag{L7}
$$
We will construct a function $f$ holomorphic on $\Re z>-1$, decaying at infinity, so that for a fixed target group $k$ of block $n(k)$ the two values
$$
              \mu(\rho_i^\pm)^3(\mathcal L_i f)(z_i^\pm)           \tag{L8}
$$
are both 1 at $i=k$, or are respectively $0,\Delta_k$ there, with all other values zero. We require uniform estimates in the angle and group. Set $1<\lambda_0<\min(\lambda,\sigma)$ and
$$
 B(z)=\prod_{i,\pm}\left(1-\frac{z^2}{(z_i^\pm)^2}\right),\qquad
 E(z)=\exp\left[-z-\frac{C_*+z}{[\log(C_*+z)]^{\lambda_0-1}}\right].
$$
Use principal branches with $C_*$ a sufficiently large fixed real constant. The product converges normally. In the region $\Re z\ge-1$,
$$
 \log|B(z)|\le C+C |z|/\log^\sigma(e+|z|),\qquad
 |E(z)|\le C e^{-\Re z-c |z|/\log^{\lambda_0}(e+|z|)}.            \tag{L9}
$$
Indeed for $T=|z|$ sum $C M_n\log(1+C T^2/R_n^2)$ above and below $R_n=T$. For $R_n<\sqrt T$ the cost is $O(\sqrt T\log(e+T))$. Between $\sqrt T$ and $T$ use a geometric series with a linear factor, and above $T$ use geometric decay. For the second bound, the argument of $w=C_*+z$ is decreased in absolute value by $(\lambda_0-1)|\arg\log w|$ on division by the logarithmic power. This is comparable to $1/\log |w|$ near the extreme angles and the cosine stays positive uniformly on the middle angles. The choice of $C_*$ also ensures that the derivative of $w/(\log w)^{\lambda_0-1}$ is bounded and tends to zero at infinity.

For group $i$ let $D_i(z)=(z-z_i^-)(z-z_i^+)$ and set $B_i=B/D_i$. For $|z-z_i^-|\le3$,
$$
 \begin{split}
 |B_i(z)|&\ge e^{-C R_n},\qquad |B_i'(z)/B_i(z)|\le o_{n_0}(1),\\
 \left|\frac{E(z/t)B_i(z/t)}{E(z)B_i(z)}\right|
        &\le C\exp[-c R_n(1/t-1)],\qquad 0<t\le1.                 \tag{L10}
 \end{split}
$$
To prove these bounds, count the remaining zeros, including the artificial negative ones. Their reciprocal distances from $z$ sum to $o_{n_0}(1)$: within the block the bound is $C(1+\log M_n)/(\log R_n)^\sigma$ by spacing, smaller blocks cost $C\sum_{l<n}M_l/R_n$, and larger ones cost $C\sum_{l>n}M_l/R_l$. This also controls the positive growth of the modulus ratio along any segment by the exponential of its length times that sum, by taking ratios factor by factor. On the ray to $z/t$ the factor $E$ dominates this cost since $\Re z\ge cR_n$, and the logarithmic derivative of its second exponential is small. For the lower bound, smaller blocks have individual factors bounded below by a positive constant and all sufficiently smaller ones by one. Larger blocks cost at most $C\sum_{l>n} M_l R_n^2/R_l^2$ in the negative logarithm, using the fixed block separation. In the same block a crude loss $C M_n\log R_n$ suffices from the spacing, and removing the two linear factors costs only another $O(\log R_n)$. This proves (L10).

Seek
$$
 f(z)=E(z)B(z)\sum_j
       \frac{\alpha_j+\beta_j(z-z_j^-)}{D_j(z)},\qquad
       \sup_j(|\alpha_j|+|\beta_j|)<\infty .                       \tag{L11}
$$
All singularities are removable. The sum converges normally away from its poles by $\sum M_n/R_n<\infty$. For unit coefficient norm, on the complement of the unit disks about the paired centers its absolute value before multiplication by $EB$ is bounded. Indeed sum the inverse distances to the centers (one distance per group). Away from the at most finitely many blocks of radii comparable to $|z|$, use the dyadic bounds in (L10). On each comparable block the centers lie on one line with the stated spacing, giving a bounded nearest term plus the harmonic-sum bound. On the unit disks use the maximum principle for $f$. Consequently
$$
       |f(z)|\le C e^{-\Re z-c |z|/\log^{\lambda_0}(e+|z|)}
                    \quad(\Re z\ge-1).                            \tag{L12}
$$
The constants are uniform for complex $\theta$ in the chosen neighborhood.

Take the two values of $\mathcal L_i f$ divided separately by $E B_i$, and report the first such value and the difference quotient with respect to $z$ of the two. For $f$ alone this map is exactly $(\alpha_i,\beta_i)$, since all other terms vanish there. For the integral in (L7) it is an operator of small norm on the bounded coefficient sequences. Here are details including the tiny separations. For $|z-z_i^-|\le2$, write $w=z/t$. For the $i$ term (L10) bounds $|f_i(w)/(E(z)B_i(z))|$ by
$$
                  C(1+|w-z|)\exp(-c|w-z|).
$$
For each $j\ne i$ remove the two positive zeros of group $j$ as well in the product ratio estimate, so that one never divides by a factor near $w$. The new numerator acquires $D_i(w)$, and the denominator acquires $D_j(z)$. The linear numerator of group $j$ costs at most $C(1+|w-z|+|z-z_j^-|)$. Summing by (L10) gives the bound $C(1+|w-z|)^3\exp(-c|w-z|)$ for the whole normalized expression. Since $|L_{z/\gamma_i}(t)|\le C r^2 R_n^{-2}t^{3/2}$, the normalized integral has size at most $Cr^2 R_n^{-2}$ there. It is holomorphic throughout this disk by local uniform integrability. By Cauchy the divided difference has the same bound. Hence the operator is identity plus a perturbation of norm less than $1/2$ for the chosen scales.

For the data (L8) the right side after the same division and differencing has norm at most $C e^{C R_{n(k)}}$. Indeed on the target disk divide the analytic functions $1$ or $(z-z_k^-)/\gamma_k$ by $\mu(z/\gamma_k)^3 E(z)B_k(z)$ and use (L10) and Cauchy. Solve by the Neumann series. The result satisfies (L12) times $C e^{C R_{n(k)}}$. All coefficients are holomorphic in the angle, using termwise holomorphy and locally uniform convergence in the bounded iteration (for each fixed row the tail of the sum is uniformly summable). This handles both members of each pair with no inverse power of $r$.

### 3.2. From the analytic interpolant to actual two-dimensional duals

Take
$$
        F_\theta(z)=-\int_0^\infty f(z+t)\,dt.
$$
It has derivative $f$ and the same bound (L12) with the target cost. Let $\chi_0$ be a real smooth function of integral one compactly supported on the short real interval of angles, with
$$
 \|\chi_0^{(j)}\|_\infty\le C^{j+1}[j\log^{\lambda_0}(e+j)]^j.
$$
The normalized convolution of intervals of lengths comparable to $1/(n\log^{\lambda_0}(e+n))$, rescaled into this interval, does this. Differentiate $j$ of the factors in the sense of measures at cost twice the reciprocal lengths and bound the next in supremum norm. Define the complex test
$$
              \varphi(\xi)=\int \chi_0(\theta)
                    F_\theta(i\omega(\theta)\cdot\xi)\,d\theta .
$$
We claim
$$
 |\varphi(\xi)|\le C e^{C R_{n(k)}}e^{-c|\xi|/\log^{\lambda_0}(e+|\xi|)},
       \qquad \int_{\mathbb R^2}\varphi(\xi) q_{\rm pol}(\xi)\,d\xi=0.
                                                                  \tag{L13}
$$
To check this, write $F_\theta(iy)=\int h_\theta(s)e^{-isy}\,ds$ with the usual $1/(2\pi)$ factor in $h$. Shifting the integration line to $\Re z=T\to+\infty$ using (L12) shows $h$ vanishes for $s<1$. Shifting by $-1/2$ instead and differentiating gives, with $j,l\ge0$,
$$
 |\partial_s^j\partial_\theta^l h_\theta(s)|
 \le C e^{C R_{n(k)}} C^{j+l+1}l!\,[j\log^{\lambda_0}(e+j)]^j
                    e^{-s/2},\qquad s\ge1 .
$$
Use Cauchy in $\theta$ and integrate $|z|^j e^{-c|z|/\log^{\lambda_0}(e+|z|)}$ on the shifted line. The bound on this last moment follows by dividing at $|z|=j\log^{\lambda_0}(e+j)$ and on larger arguments writing $|z|$ as this value times $t\ge1$. There the decay exponent is at least $c'j t^{1/2}$, after a fixed adjustment of constants since $(1+\log t)^{\lambda_0}\le C t^{1/2}$. The conventions for order zero are by continuity of the bounds.

In polar coordinates on the frequency plane the density is $\chi_0(\theta)h_\theta(s)/s$ with support in $s\ge1$. Its directional derivatives of order $j$ have $L^1$ norms at most $C e^{C R_{n(k)}}C^{j+1}[j\log^{\lambda_0}(e+j)]^j$. In detail, product derivatives have this type of bound by Leibniz. On any real line in a unit direction, the radius and angle functions have Taylor coefficients of positive degrees bounded by $C^l$ on this support, by the analytic square-root and local angle formulas away from zero. In the chain rule expand increments of the two functions to order $j$. The coefficient of order $j$ of a product of $d\le j$ increments costs at most $C^j\binom{j-1}{d-1}$, and the $d$th polar derivatives divided by their multi-factorials cost at most $C^{d+1}[\log^{\lambda_0}(e+j)]^d$ times $e^{-s/2}$ and the target cost. Multiplication by $j!$ gives the assertion. The density extends smoothly by zero. Integrating by parts along the $\xi$ direction and taking $j$ a small constant times $|\xi|/\log^{\lambda_0}(e+|\xi|)$ proves the decay. The Fourier gap proves the polynomial assertion. In particular $\|\varphi/v\|_2\le C e^{C R_{n(k)}}$ since $\lambda_0<\lambda$.

For real angles, pairing the Poisson kernel with $F_\theta(i\omega\cdot\xi)$ gives $F_\theta(A+i\omega\cdot V)$ by Fourier inversion, since the plane Poisson transform has multiplier $e^{-A|s|}$ on these waves. This multiplier follows also by solving the bounded harmonic equation for a single Fourier frequency. Thus pairing $Q_d$ with this one angular test gives exactly (L8), by (L3) and $\partial_{e_x}(A+i\omega\cdot V)=\mu$. Interchanges before averaging are justified by boundedness of the test and $\|Q_\rho^0\|_1\le C\rho^2$, with $\int_0^1 t^{-2}|L_\rho(t)|dt<\infty$. Consequently $\int \varphi q$ equals the desired $b_k$ or $d_k$. Weighted Cauchy–Schwarz proves (L6).

## 4. The enlarged estimates without loss in the number of nodes

Return to (L4). The precise high-frequency bound underlying the construction is, for $|\zeta|\ge1$,
$$
 |\widehat Q_\rho(\zeta)|+
       |\partial_\rho\widehat Q_\rho(\zeta)|
       \le C (1+\rho|\zeta|)^C e^{-c\rho|\zeta|}.                  \tag{L14}
$$
Here $Q_\rho$ means (L3) at fixed $m$. For $Q_\rho^0$ this follows by differentiating $e^{-\rho a_m|\zeta|-i\rho(a_m,s_m)\cdot\zeta}$ in the source, then multiplying by $\rho^3$. In (L3) use $|L_\rho|+|\partial_\rho L_\rho|\le C t^{3/2}$ and absorb any fixed powers of $t^{-1}$ in the stronger exponential with $\rho/t$. Formula (L6) now applies, because the contributions of each group are exactly
$$
 b_i Q_i^-+d_i\,\frac{Q_i^+-Q_i^-}{\Delta_i}.
$$
For any fixed strip width, choose a sufficiently large compact Fourier cutoff equal to one on a disk of radius $T_0$, with the faster decay kernel of (K1). Then
$$
             q=K_0*q+q_{\rm high},\qquad
 \sup_{|\Im\xi|\le M}|q_{\rm high}(\xi)|\le C_M\|q\|_+             \tag{L15}
$$
for $M$ fixed below a small constant times $R_{n_0}$. Indeed the polynomial part has no high frequencies. For the other terms use the mean value theorem in $\rho$ in (L14) and take $T_0$ large enough to absorb $e^{C_0R_n}$. The resulting Fourier integrals with factor $e^{M|\zeta|}$ are summable over all groups. This argument works for arbitrarily many groups at once.

The proof of (K1) now applies to $q$ instead of a polynomial. The extra term is bounded in the strip by (L15), hence also by $C_M v(\Re\xi)^{-1}\|q\|_+$ since $v$ is bounded. Its squared mass with weight $v^2$ in $|\xi_1|<\delta$ is at most $C\delta\|q\|_+^2$. Taking $\delta$ small as there gives the equivalence of norms and the same evaluation and fixed derivative estimates. In the completion the representatives need be holomorphic only in a fixed strip. Choose $n_0$ so that the strip includes the complex ball of radius 100 about zero, increasing this fixed constant if needed. The coefficient estimates there hold with any fixed smaller radius. The proof of (K4) uses just such a fixed radius, since the subtraction of the $k<j$ terms is made with $tR\le1$ for the small-argument Taylor bound, and the individual coefficients on the unit disk suffice on the remaining range.

For a finite combination let $H_{q,r}$ be the sum of the corresponding multipoles and (L2). Equations (K3)–(K6) hold in their stated ranges and with the same type of constants. To clarify continuation in (K3), use the integral formula in the proof of (K4) for each $j\ge1$, including the separately treated $k<j$ terms, and use $q(\xi)$ for the order-zero radial sum. This defines a real analytic function on the real punctured annulus in question, also in the small complex neighborhoods used in (K5) by the same normal convergence estimates. Near the low-$R$ end the homogeneous series converges and gives (K3) by the exterior expansion of (L2). Hence throughout the annulus this representation equals the actual plane derivative by real analytic continuation. The $a$ series for (K5) is valid because the Cauchy data are analytic there, and reducing the fixed $c_0$ if needed the real neighborhoods are away from all poles: each pole is at normal distance comparable to its own full radius. Formula (K6) follows directly from the exterior expansion at $r/S$ small, with bounded Taylor coefficients of $q$ on a fixed disk. In particular all bounds with low Taylor terms removed hold in the enlarged space.

## 5. The true simultaneous equations

Replace $\mathcal P$ in §3 of kelvin.md by the closed span of its original tests and all $Q_d$. Each homogeneous Taylor term of a new test satisfies the original test-space condition. In fact, in degree $n$ its harmonic pairing with a regular odd-in-$a$ harmonic polynomial is proportional to the source derivative of that polynomial at the node, by the Newton expansion and reflection in the plane $a=0$. Equivalently integrate the harmonic Green form on a large half sphere containing the node, where only degree $n$ contributes, and use the odd images and zero trace on the plane. The source multiplier $T_n(r/\rho_d)$ depends only on the radius and does not affect this assertion. The direction $e_x$ is normal to the mirror, so this derivative annihilates every harmonic invariant under interchange of $a,u$. This is why the low Taylor subtraction of §5 is still legitimate. The weighted orthogonal decomposition still takes out the entire space of polynomials through degree one first.

For each $Q_d$ replace the flux in (K7) by the **actual** functional $r\,\partial_x\Re U(P+rZ_d)$. That is the correct term in (K11): the distribution $-(\Delta+1)H_d$ pairs against a smooth function as $r$ times its source derivative in the physical fluid, since the image is outside the fluid. Integrating the cutoff divergence, or excising the pole, adds this functional to the left side of (K11) and does not change its right side. The regular target with leading polynomial $au$ is symmetric on the mirror, so the target for $Q_d$ is zero. Finite polynomial test relations remain the original jet equations. These assignments are unambiguous by (L6).

Keep the chart (K8) and finite calibration, including the initially prescribed imaginary pressure and complex prefix. Choose $n_0$ large, independent of the small $r$. The estimates just proved replace the polynomial-only estimates of §§1–2. They are uniform in $r$ and the allowed homogeneous terms of every new test through $d_0$ are exactly among the calibrated ones. Thus the center defect estimate follows with the very same subtraction and (K6), even though the center was **not** calibrated separately at the new points. The remaining estimates in §§4–6 use only strip analyticity of controls, those uniform bounds, the exact Green formula and the two lowest polynomial levels. For fixed small $r$ the completion and node list do not depend on the auxiliary parameters. Therefore the same two contractions followed by the auxiliary Brouwer step give one physical material with the jet, low pressure, entire two-dimensional eigenspace, fixed prefix and independent strict mismatch of kelvin.md, and in addition
$$
                 \partial_x\Re U_A(X_i^-)=
                 \partial_x\Re U_A(X_i^+)=0\quad\text{for every }i.
$$
The displacement is still smooth and analytic off $P$, obeys (K0) and preserves the seam. The uniform bounds are for all node counts at one fixed scale, and at no point was a decaying point value treated as an exact zero. Each solution pays both members of every selected pair. Count (L1) is still below the threshold required to force identity. The obstruction at a point of the reflected wall is unchanged.

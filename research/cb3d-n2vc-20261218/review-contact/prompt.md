Run_id: 20261218T135136Z_342eda84e115. Statement: Under the data of Lemma 1, from any maximum-radius point of the outer wall the connected simultaneous locus has a limiting contact (C2) on the principal tube with $Q_0=C_As$ there. A real double or higher height root of $W$ exists at a strictly larger radius. For these points and any further real double roots at radii at least $R_A$, (C3) holds for every $t>0$ using the same phase and the same density. Put $N=2\int_{-1}^1|H|^2\,d\mu$, which equals $k\Im f(1)$ when the physical optical identity in the question holds. Then
\[
 N\ \ge\ \frac{2\sinh^2\tau}{\int_{-1}^1 e^{-2\tau\mu}j_{\rho_*}(\mu)^2\,d\mu}
 \ >\ \tau\tanh\tau,\qquad \tau=kT.
\]
An additional location-independent test using only the radii is
\[
 N>\frac{2}{\displaystyle\int_{-1}^1
  [J_0(v)^2+J_1(v)^2]\,
  \left(\frac{\cosh(\tau_0\mu)}{\cosh\tau_0}\right)^2\,d\mu},
 \quad v=kR_B\sqrt{1-\mu^2},\qquad \tau_0=k(R_B-R_A).
 \tag{C6}
\]
These are necessary conditions and exclude candidates violating any one of them. They apply to folded meridians.. Proof:
# Lemma 1. Two compactness statements and the wall germ

## statement
Use these conditional rank-one data throughout. Let $k>0$, $|\alpha|=1$, and let $A,B$ be bounded smooth rotational bodies with common axis $z$, $\overline A\subset B$, and $0<R_A<R_B$, where $R_D=\max_{\overline D}\rho$. Write $s$ for a real smooth axial density on $\partial A$, and put
\[
 P(z)=\frac{\alpha e^{ikz}+\bar\alpha e^{-ikz}}2,\qquad
 Q_0(z)=\frac{\alpha e^{ikz}-\bar\alpha e^{-ikz}}{2i}.
\]
Use $C_As,J_As$ for the layers with respective kernels $\cos(kr)/(4\pi r),\sin(kr)/(4\pi r)$, $r^2=(X-Y)\cdot(X-Y)$ bilinear, target $X=(\rho,0,z)$ and source $Y$. Assume
\[
 W=P+J_As,\qquad \Psi=Q_0-C_As
\]
both vanish on $\partial B$ and have no simultaneous zero of their two meridian gradients at any point of $\partial B$ with $\rho=R_B$. These are the data supplied in the matched real rank-one setting by the representation in frozen review-rank, Lemma 1, and the nonzero complex wall pressure, taking $s=\partial_{\nu_A}\Im(\alpha U_A)$. Those implications are inputs here. No global graph property is assumed.

The function $W$ is entire in $(\rho,z)$, and $\Psi$ is jointly holomorphic near every point of
\[
 \mathcal T=\{(\rho,z):\rho\ \text{real},\ \rho>R_A,\quad |\Im z|<\rho-R_A\}
\]
on the principal determination. All nonreal height zeros of $W$ at real $\rho\ge R_B$ lie in one compact set of $(\rho,z)$ space. No such height fiber of $W$ is identically zero. All simultaneous zeros in $\mathcal T$ with $\rho\ge R_B$ are bounded.

At each meridian maximum $(R_B,z_B)$ of $\rho$ on $\partial B$, the real wall is locally a real analytic graph $\rho=\beta(z)$ whose complexification lies in the joint zero locus near the maximum. For each sufficiently small positive $h$, this graph yields nonreal conjugate simultaneous roots with $\rho=R_B+h$.

## proof
The sine kernel is entire in $r^2$. In the tube, with $z=x+iy$, the real part of $r^2$ is at least $(\rho-R_A)^2+(x-Y_3)^2-y^2>0$ for all sources. Uniform separation on the compact source gives joint holomorphy in a complex neighborhood by taking the principal square root.

Use the density and angular normalization
\[
 H(\mu)=-\frac{k}{8\pi}\int_{\partial A}
 e^{-ik\mu Y_3}J_0(k\rho_Y\sqrt{1-\mu^2})s(Y)\,dS_Y,\qquad
 j_\rho(\mu)=J_0(k\rho\sqrt{1-\mu^2}).
\]
Here $\rho_Y$ is source radius and $J_0(v)$ is the circular mean of $\exp(iv\cos\varphi)$. The sine kernel equals $k/(16\pi^2)$ times the integral of $\exp(ik\omega\cdot(X-Y))$ on the unit sphere, by polar integration on real arguments followed by analytic continuation. Axial averaging therefore gives
\[
 W(\rho,z)=P(z)-\int_{-1}^1 H(\mu) j_\rho(\mu)e^{ik\mu z}\,d\mu. \tag{C1}
\]
$H$ is entire in $\mu$ by the even Bessel series and satisfies $H(-\mu)=\overline{H(\mu)}$ on the real line. For real $\rho$ we have $|j_\rho|\le1$ on $[-1,1]$. Thus $|P(x+iy)|\ge\sinh(k|y|)$ whereas the correction is bounded by $\|H\|_\infty\,2\sinh(k|y|)/(k|y|)$ for $y\ne0$. This bounds $|y|$ at every zero and rules out an identically vanishing fiber.

On any bounded imaginary strip the two layers decay uniformly as $\rho^2+x^2\to\infty$ at real $\rho$. Indeed $|r|$ grows uniformly and $|\Im r|\le |y|$, as follows from $|r^2|\le |(\rho,0,x)-Y|^2+y^2$. In particular at large real targets $W^2+\Psi^2$ tends to one, which handles the remaining real simultaneous zeros. For the single function $W$, center disks of radius $\pi/(4k)$ at the real simple zeros of $P$. Off these open disks in the given closed strip $|P|$ has a uniform positive lower bound by periodicity of its modulus. The same holds on the circles, enlarging the strip first if necessary. At sufficiently distant real bases $(\rho,\text{disk center})$, the entire disk boundary thus satisfies $|W-P|<|P|$. By Rouché's theorem there is precisely one zero counted with multiplicity inside each such disk. It is real by conjugation symmetry. Real bases of nondistant disks and all possible exceptional points outside disks are bounded. This proves both compactness assertions in the sense of containment.

The tangent at a radial maximum is vertical. One field has nonzero radial derivative there and gives the desired analytic graph by the implicit function theorem. The real wall lies on this graph, so the other field vanishes along its complexification by the identity theorem. A constant graph contradicts the fiber assertion. Hence locally
\[
 R_B-\beta(z)=(z-z_B)^{2m}a(z),\qquad m\ge1,\quad a(z_B)>0,
\]
with $a$ real analytic on the real line. Using $(z-z_B)a(z)^{1/(2m)}$ as a local real-symmetric holomorphic coordinate reduces the equation to a $2m$-th power equal to $-h$. Its roots are nonreal conjugate pairs in the tube and vary continuously to the maximum. This selects the wall even when a second nodal branch of $W$ passes through it.

# Lemma 2. The connected joint locus and the separate outer double root

## statement
In the simultaneous zero set in $\mathcal T$ with real $\rho\ge R_B$, take the connected component containing a chosen maximum $(R_B,z_B)$. Its supremal radius $\rho_*$ is finite and strictly greater than $R_B$. Its closure contains $(\rho_*,x_*+iT)$ and its conjugate, with
\[
 T=\rho_*-R_A>R_B-R_A,\qquad W(\rho_*,x_*+iT)=0.
 \tag{C2}
\]
At these points $Q_0=C_As$ holds with the continuous principal limiting layer value, as an absolutely convergent integral. Separately there are $\rho_{\rm out}>\rho_*$ and a real $z_{\rm out}$ with $W=W_z=0$ there. The conclusion at the real multiple root concerns $W$ alone.

## proof
We first give the local projection argument, allowing a return to real heights. Suppose $(r_0,z_0)$ in the open tube is approached by simultaneous roots with real radii distinct from $r_0$ and tending to it. Take a small closed height disk on which the central fiber of $W$ has only the isolated root $z_0$ in the interior and none on the circle. Both functions are holomorphic on a neighborhood of the resulting local product, also for complex radii near $r_0$. The number $m$ of roots inside, counted with multiplicity, is locally fixed by the argument principle. The sums of powers of their heights and the sums of powers of their $\Psi$ values are holomorphic in the radius. Indeed for powers $1\le l\le m$ they are the integrals of
\[
 \frac{1}{2\pi i}F^l\frac{W_z}{W}\,dz,\qquad F=z\ \text{or}\ \Psi
\]
on the circle. Newton's identities give a monic polynomial $p$ in height for the roots and a holomorphic product of their $\Psi$ values. This product vanishes identically by the accumulating radii. Every nearby radius therefore has a simultaneous zero in the disk.

To obtain connected continuation, divide $p$ by its monic gcd with $p_z$ over the field of meromorphic germs in radius at $r_0$. The resulting monic polynomial $q$ is square free in characteristic zero. For all sufficiently close punctured radii, $q$ has simple roots, precisely the distinct roots of $p$. Indeed its nonzero discriminant has no zeros there after shrinking, all coefficients involved are holomorphic there, and the divisibilities $q\mid p$, $p\mid q^m$ persist by the polynomial identities. On a small right real interval the roots of $q$ can thus be labeled analytically by the implicit function theorem. Continuation across any interior interval point follows by isolating its simple roots in disjoint disks. All of them tend to $z_0$ at the left end by compactness and isolation. Along at least one of these finitely many labels $\Psi$ vanishes identically, since a finite union of discrete zero sets cannot cover the interval. Adjoining the left endpoint gives a connected right continuation.

Call the stated component $E$. By Lemma 1 it is bounded with supremum $\rho_*>R_B$, and the projection of $E$ contains every radius strictly between $R_B$ and $\rho_*$ by connectedness. Choose points of $E$ at radii tending strictly increasingly to $\rho_*$ and pass to a convergent subsequence. An interior tube limit is still in $E$ because the simultaneous zero set is relatively closed and each of its components is closed therein. The local argument would enlarge the projection of that same component to the right, a contradiction. Thus the limit is on the tube boundary. Conjugation preserves $E$ because it fixes the initial maximum. Continuity of $W$ proves (C2). This reasoning does not require choosing a simple joint root at all intermediate radii.

At the upper limit the real part of $r^2$ is nonnegative and can vanish only at the single possible point $Y=(R_A,0,x_*)$. If that point belongs to the wall, its meridian tangent is vertical and $Y_3$ is a smooth local surface coordinate together with the azimuth. For nearby tube targets the absolute value of $r^2$ is at least $2|y|\,|x-Y_3|$ by its imaginary part. Hence the reciprocal root is uniformly bounded in surface $L^p$ there for any $1<p<2$ by integrating $|x-Y_3|^{-p/2}$, since $|y|$ stays away from zero. The cosine factor is uniformly bounded. Off every small neighborhood of the possible point we have uniform convergence of the principal kernels. Hölder's inequality on the omitted neighborhood lets its contribution tend uniformly to zero. This gives the asserted limiting value and absolute convergence, and the conjugate case follows as well. No normal derivative or claim about nonremovable singularities at this boundary is needed.

Finally, a nonreal height zero of $W$ persists at all nearby real radii by the argument principle on a small disk avoiding the real axis. Thus the set of radii at least $R_B$ supporting a nonreal zero has a finite supremum $\rho_{\rm out}>\rho_*$ by Lemma 1 and (C2). Take a limiting height along this set at its supremum. It must be real by persistence. Its multiplicity is at least two because both conjugates approach it, again by root count on a small circle. This proves the last assertion.

# Lemma 3. Strict finite interpolation for pressures of the inner body

## statement
On the real Hilbert space $H(-\mu)=\overline{H(\mu)}$ on $[-1,1]$ use inner product $\int d_t\Re(H\overline G)$, with $d_t=t(1+\mu^2)+(1-\mu^2)$, $t>0$. For any finite list of real double roots $W=W_z=0$ at points $(r,x)$ with $r\ge R_A$ and the upper complex zero of (C2), define $E_{r,x}=e^{-ik\mu x} j_r(\mu)$, $\theta_x=kx+\arg\alpha$, $\tau=kT$. The Riesz representatives, multiplied by $d_t$, and the targets are as follows.
\[
\begin{array}{c|cc}
 & d_t\,\text{representative}&\text{target}\\ \hline
 \text{real value}& E_{r,x}&\cos\theta_x\\
 \text{real negative derivative divided by }k&i\mu E_{r,x}&\sin\theta_x\\
 \text{complex real part}&E_{\rho_*,x_*}\cosh(\tau\mu)&
       \cos\theta_{x_*}\cosh\tau\\
 \text{complex negative imaginary part}&i E_{\rho_*,x_*}\sinh(\tau\mu)&
       \sin\theta_{x_*}\sinh\tau
\end{array}
\]
One may also use the real pairs alone if the list is nonempty. Let $K_t$ be the real Gram matrix of the representatives and $b$ the target column. For the actual $H$ in (C1),
\[
 b\in\operatorname{Ran}K_t,\qquad
 b^{\mathsf T}K_t^\dagger b < \int_{-1}^1 d_t |H|^2\,d\mu . \tag{C3}
\]
The strict assertion here is for the stated selection of rows.

## proof
In (C1), $H(\mu)e^{ik\mu x}$ has even real part and odd imaginary part. Pairing $\pm\mu$ gives the displayed rows, using $P(x+iT)=\cos\theta_x\cosh\tau-i\sin\theta_x\sinh\tau$. For the evaluation operator $M$ given by the real rows we have $MH=b$ and $MM^*=K_t$. Their ranges agree since their adjoint kernels agree and the output dimension is finite. The projection onto the span of the representatives is $M^*K_t^\dagger b$, as is seen by testing the residual against every representative. Its squared norm is the left quadratic form.

Equality would make $d_t H$ a real linear combination of the second column of the table. Such an equality on the interval extends to all complex $\mu$ by entireness. The inner pressure representation gives, for every integer $N\ge1$ and real $m\to+\infty$,
\[
 H(m)=O_N\big(m^{-N}e^{kR_A m}\big). \tag{C4}
\]
In fact the circular mean in the representation of $H$ may equivalently be integrated on the physical wall using the exponential
$\exp(k\sqrt{m^2-1}\,Y_1-ikm Y_3)$,
by rotational invariance. Cover the compact set of maximum radius by finitely many surface charts with radius $\beta(Y_3)$ and angle $\varphi$. The rest of a smooth partition of unity is supported at radii bounded strictly below $R_A$. On a maximum chart divide the exponent by $m$, getting
\[
 \Phi=k\sqrt{1-m^{-2}}\beta(Y_3)\cos\varphi-ikY_3 .
\]
The derivative in $Y_3$ has modulus at least $k$ and all fixed-order derivatives are uniformly bounded on the chart support. With smooth compactly supported amplitudes, repeated integration by parts using $e^{m\Phi}=\partial_{Y_3}(e^{m\Phi})/(m\partial_{Y_3}\Phi)$ proves (C4). The other supports give exponentially smaller bounds. Multiplication by $d_t$ preserves (C4) for all $N$.

For any fixed $r>0$ one has
\[
 j_r(m)=\frac{e^{krm}}{\sqrt{2\pi krm}}(1+o(1)).
\]
Indeed for $v=kr\sqrt{m^2-1}$ the circular mean is that of $e^{v\cos\varphi}$. Remove $e^v$ and scale $\varphi$ by $v^{-1/2}$ on $[-\pi,\pi]$, using $1-\cos\varphi\ge 2\varphi^2/\pi^2$ there for Gaussian domination. Also $v-krm=o(1)$.

Merge repeated real locations and drop zero coefficients. A remaining real pair has factor $a+i b' m$ with real $a,b'$, and exponential rate $kr$. The complex pair has factor
$a\cosh(\tau m)+i b'\sinh(\tau m)$,
so its growing coefficient is $(a+i b')/2\ne0$ if present and its total rate is $k(\rho_*+T)$. A real value row at precisely this latter rate and the same height could in principle cancel a leading complex coefficient. Equality of these rates would require $r=\rho_*+T>\rho_*$. The following two-term asymptotics handle even this possible coincidence.

More precisely, with $l=kr$,
\[
 j_r(m)=\frac{e^{lm}}{\sqrt{2\pi lm}}
 \left(1+\frac{c(l)}m+o(m^{-1})\right),\qquad
 c(l)=\frac1{8l}-\frac l2 . \tag{C5}
\]
In the scaled integral above the integrand is $e^{-u^2/2}(1+u^4/(24v)+\cdots)$. To justify the first correction, multiply the difference from $e^{-u^2/2}$ by $v$. Inside the scaled interval its absolute value is bounded by $(u^4/24)e^{-2u^2/\pi^2}$ by Taylor's bound and the mean value theorem. The missing Gaussian tail times $v$ tends to zero. The normalized fourth Gaussian moment is three by integration by parts. This gives the correction $1/(8v)$ and $v=lm-l/(2m)+O(m^{-3})$ gives (C5).

Take the largest rate $\lambda$ among remaining terms. It is at least $kR_A$. Multiply the identity for $d_tH$ by $e^{-\lambda m}m^{-1/2}$ and let $m$ tend to infinity. By (C4) and (C5) the sum of the resulting leading oscillations from the real derivative coefficients at this rate tends to zero. A finite sum of distinct real frequencies $e^{-ikxm}$ tending to zero has all coefficients zero, by averaging its squared modulus on $[1,M]$ as $M\to\infty$. Thus no such derivative survives at the top rate. Now use $e^{-\lambda m}m^{1/2}$ to see that the sum of leading value coefficients at each height vanishes. The only possible cancellation there is one real value term with one complex term. Since those sums vanish identically, scaling instead by $e^{-\lambda m}m^{3/2}$ shows that the same coefficients weighted by $c(kr)$ for their respective Bessel radii must sum to zero at each height. But $c$ is strictly decreasing and the two radii differ by $T>0$. All top coefficients must vanish, contradicting the choice of rate. The combination cannot be empty either, since each pair of targets has a nonzero entry. This proves strictness.

# Theorem. A principal tube contact, an exterior real double root, and quantitative costs

## statement
Under the data of Lemma 1, from any maximum-radius point of the outer wall the connected simultaneous locus has a limiting contact (C2) on the principal tube with $Q_0=C_As$ there. A real double or higher height root of $W$ exists at a strictly larger radius. For these points and any further real double roots at radii at least $R_A$, (C3) holds for every $t>0$ using the same phase and the same density. Put $N=2\int_{-1}^1|H|^2\,d\mu$, which equals $k\Im f(1)$ when the physical optical identity in the question holds. Then
\[
 N\ \ge\ \frac{2\sinh^2\tau}{\int_{-1}^1 e^{-2\tau\mu}j_{\rho_*}(\mu)^2\,d\mu}
 \ >\ \tau\tanh\tau,\qquad \tau=kT.
\]
An additional location-independent test using only the radii is
\[
 N>\frac{2}{\displaystyle\int_{-1}^1
  [J_0(v)^2+J_1(v)^2]\,
  \left(\frac{\cosh(\tau_0\mu)}{\cosh\tau_0}\right)^2\,d\mu},
 \quad v=kR_B\sqrt{1-\mu^2},\qquad \tau_0=k(R_B-R_A).
 \tag{C6}
\]
These are necessary conditions and exclude candidates violating any one of them. They apply to folded meridians.

## proof
Lemmas 1 through 3 prove the contact, the real root and the strict projection test. Cauchy–Schwarz in (C1) at the contact gives the first lower bound. The denominator is strictly smaller than $\sinh(2\tau)/\tau$ since the circular average has modulus strictly less than one at positive real arguments. This gives the second bound.

For the last test use just the complex pair of Lemma 3 with the unweighted norm (or equivalently $d_1=2$ with the constant canceled). The representatives are real-orthogonal. Dividing the two rows by $\cosh\tau,\sinh\tau$, respectively, gives
\[
 N>2\left(\frac{\cos^2\theta_{x_*}}{A}+\frac{\sin^2\theta_{x_*}}{B}\right),\qquad
 (A,B)=\int_{-1}^1 j_{\rho_*}(\mu)^2
 \left(\frac{\cosh^2(\tau\mu)}{\cosh^2\tau},
       \frac{\sinh^2(\tau\mu)}{\sinh^2\tau}\right)\,d\mu .
\]
Here $0<B<A$ by strict increase of $\tanh$ on positive arguments. Also $\cosh(\tau\mu)/\cosh\tau$ decreases in $\tau>0$ for $|\mu|<1$ by logarithmic differentiation. Finally $J_1=-J_0'$ and $J_0''+J_0'/v+J_0=0$ by the circular mean's power series. Thus $(J_0^2+J_1^2)'=-2J_1^2/v$ on the positive axis, with continuous extension of the sum at zero. Since $\rho_*>R_B$ and $\tau>\tau_0$, the denominator in (C6) dominates $A$, proving (C6). The pure plane fixes the unit sinusoid, and the additional strict projection argument uses support and smoothness of its actual inner pressure. No universal violation of these bounds follows from this proof.


Use AGENTS.md to verify the above proof for the statement.
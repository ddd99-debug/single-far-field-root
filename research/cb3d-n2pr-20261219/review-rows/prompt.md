Run_id: 20261219T040105Z_9a3725850850. Statement: Consider two materials as in Lemma 1, strictly nested with common axis. Assume equality of the full complex far fields at the given unit plane and that the restricted total spans with its real and imaginary parts the full real two-dimensional axial Dirichlet shell space. Use real rank one for the map from this space to $-(4\pi)^{-1}\int_{\partial D} e^{-ik\omega\cdot y}\gamma_D\xi(y)\,dS_y$ with material normal derivatives, for either wall. Then neither wall can satisfy either positive coefficient estimate of Lemma 1. In particular a single wall satisfying Lemma 2, including the entire eventual family of Lemma 3 at any fixed material index, rules out this rank-one configuration for every other legal wall. For $j$ corresponding to the first positive zero of $j_1$ on the reference unit ball, two even angular coefficients alone suffice for the coefficient estimate (P2) throughout the eventual family. These tests give lower bounds on the full space with additional finite smooth rows by (P3). They do not require a short phase interval.. Proof:
# Lemma 1. Recovering finitely many pressure coordinates from smooth rows

## statement
Fix $k>0$, $p=e^{ikz}$, a nonempty bounded connected smooth sound-soft material $D$ with compact connected embedded one-sided boundary $\Gamma$, connected exterior, invariant under axial rotations and meeting the z-axis. Use $dS$, material outward normal $\nu$ and $b=\nu_z$. Let $S=C+iJ$ denote the outgoing single layer with kernel $e^{ik|x-y|}/(4\pi |x-y|)$ split into cosine and sine parts, also denoting traces. On $X=L^2_{\rm ax}(\Gamma;\mathbb R)$ use
\[
 Hh=2(\partial_\nu^- Ch+kbJh)=h+Th,\qquad
 Sh|_\Gamma=c p+g,\quad c=\langle p,Sh\rangle/\|p\|^2,\quad g=Rh
\]
with interior derivative and Hermitian projection, conjugating the first argument. Denote by $\Lambda$ and $\mathcal F$ the exterior outgoing Dirichlet-to-Neumann map and the outgoing far coefficient map for prescribed boundary value (factor $e^{ikr}/r$). Thus $\mathcal F p=-f$, with $f$ the scattered coefficient of the actual unit incident plane. Put
\[
 K a(x)=\frac{k}{4\pi}\int_{S^2}e^{ik\omega\cdot x}a(\omega)\,d\omega,\quad
 D_0 v=\Re(\Lambda v)+kb\Im v,\quad Bv=\Im v-(K\mathcal Fv)|_\Gamma .
\]
Then as real-linear identities
\[
 h=Hh/2-D_0(cp)-D_0 g,\qquad Bg=-M(c),\quad
 M(c)=\Im(cp)+c K f|_\Gamma.                                      \tag{P1}
\]

For any finite list $A$ of smooth real-linear observations of complex traces (real or imaginary integrals against smooth functions), suppose $\|AM(c)\|\ge a|c|$, $a>0$. A second option is a finite list of angular tests $A'$ for which
\[
 \|A'(I-\mathcal J)(c f)\|\ge a |c|,\qquad
 \mathcal J v(\omega)=\overline{v(-\omega)}.                         \tag{P2}
\]
Then put $Yg=ABg$ or $Yg=A'(I-\mathcal J)\mathcal Fg$, respectively. For a finite smooth orthonormal real basis projection $P$ with $\eta=\|(I-P)T\|<1$ let $d_P=\sup_{|c|=1}\|P D_0(cp)\|$. There is a lower bound using only finitely many smooth rows of $g$
\[
 \big(\|Hh\|^2+k^2\|Yg\|^2+k^2\|P D_0g\|^2\big)^{1/2}
 \ge\frac{1-\eta}{\sqrt{9/4+(d_P/(ka))^2+k^{-2}}}\ \|h\|.          \tag{P3}
\]
The rows can be chosen from the geometry and the frequency before knowing any possible second column. None uses a second physical incidence.

## proof
The layer has exterior trace $v=cp+g$ and is outgoing. The interior minus exterior derivative is $h$ on the real part by the single-layer jump for real densities. This proves the first identity. By the plane average of the sine kernel and the explicit far field,
\[
 \mathcal F v(\omega)=(4\pi)^{-1}\int_\Gamma e^{-ik\omega\cdot y} h(y)\,dS_y,\quad
 \mathcal J\mathcal Fv=\mathcal Fv,\quad J h=K\mathcal Fv.
\]
Since $Jh=\Im v$ on the wall, this proves the second identity and both ways to bound $|c|\le\|Yg\|/a$. The true scattered field is used with a minus sign in $\mathcal Fp$.

Here $S$ maps $L^2$ into $H^1$ on the boundary by the standard smooth-wall layer bounds. The normal kernel in $T$ and the trace kernel are bounded by $C/|x-y|$ since $\nu(x)\cdot(x-y)=O(|x-y|^2)$, so cutting off distances below $\epsilon$ costs $O(\epsilon)$ in operator norm by the Schur test. This proves compactness and gives projections as stated, for instance in orthogonalized cumulative area polynomials, with norm error verifiable by cutoff and the $L^2$ error of projecting the truncated smooth kernel. Here the area variable t runs from south to north and $|\Gamma|dt=2\pi\rho\,dl$ for arclength l. It parametrizes the orbit interval even at folds, and is smooth on the surface at horizontal poles, varying to first order in squared polar radius. To see smoothness of rows observe that $\int w\Lambda v=\int v\Lambda w$ for smooth data by Green's formula and cancellation of outgoing terms at infinity. This extends to $H^1$ data against smooth w. Moreover the exterior representation gives $\mathcal Fv$ via integrals of $v,\Lambda v$ against smooth plane kernels and their normal derivatives. Moving $\Lambda$ as just shown yields a smooth far kernel by smooth Dirichlet regularity and parameter dependence. Thus all rows pull back to real and imaginary parts of Hermitian integrals against smooth axial functions (average rotationally if necessary). In particular the use of $\Lambda$ can be implemented by computing smooth test functions, independent of $h$. Using real-linear row combinations only requires the corresponding list of complex measurements, with their known matrix norm if converting the lower bound.

By projection of (P1),
$\|P h\|\le\|Hh\|/2+d_P\|Yg\|/a+\|P D_0g\|$.
Also $\|(I-P)h\|\le\|Hh\|+\eta\|h\|$. Addition and Cauchy-Schwarz give (P3). In particular the reduction does not assume invertibility of $H$, and the tails are controlled on the whole real space.

# Lemma 2. A geometric estimate for the two coefficients

## statement
Keep Lemma 1 and suppose $k\|f\|_{L^2(S^2)}/\sqrt{4\pi}\le F$. Take $a_0\in\mathbb R$, integer $m\ge1$ and $\ell>0$ with
\[
 h_0=\ell/(m+1),\qquad 0<\theta=kh_0\le\pi/3,\qquad F/\sqrt{m+1}\le1/8 .
\]
Let $s=\sin(\theta/2)$ and take
\[
 k(1+F)\epsilon\le s^{m+1}/8 .                                    \tag{P4}
\]
Suppose the wall meets each open ball of radius $\epsilon$ about $(a_0+jh_0)e_z$, $0\le j\le m+1$. Then two complex rows (four real observations) of $M$ give $\|AM(c)\|\ge |c|/4$. Thus (P3) holds. Even a very short positive interval is allowed. For the physical experiment $F$ may also be bounded using the optical theorem with the same normalization.

## proof
Average in each such ball against a smooth nonnegative axial bump of integral one on the wall. Use forward differences of orders $l=m,m+1$ of the averages starting at $j=0$, dividing by $(2s)^l$. These are the two rows. At the exact axial centers the normalized differences of the plane contribution are
\[
 \Im\!\left(c e^{ika_0} e^{il(\pi/2+\theta/2)}\right).
\]
Their maximum absolute value is at least $|c|/2$ since the sum of squares divided by $|c|^2$ for $c\ne0$ is at least $1-|\cos(\pi/2+\theta/2)|\ge1/2$. The multiplier for the angular integral has modulus
$|\sin(\theta\omega_z/2)/s|^l\le |\omega_z|^{l/2}$.
Indeed $\sin^2 u/u$ is increasing for $0<u\le\pi/6$ by $2u\cos u>\sin u$. Thus its $L^2$ norm is at most $\sqrt{4\pi/(l+1)}$, and the diffuse term costs at most $|c|/8$ in either row. The full field $M(c)$ has gradient bounded in every unit direction by $k(1+F)|c|$ on real space. Replacing point values by the averages costs at most $k(1+F)|c|\epsilon s^{-l}\le |c|/8$. This proves the assertion. The usual flux identity here reads $k\|f\|^2=4\pi\Im f(e_z)$ for the unit plane.

# Lemma 3. A uniform application along exact resonances

## statement
In dimensionless coordinates, let $\mu$ be the vertical coordinate on the unit sphere. Keep the transverse coordinates, and send the height to
\[
 z_n(\mu)=\mu+L v^n(1+2n(1-v)),\qquad v=(1+\mu)/2,\quad L>0.           \tag{P5}
\]
Use the enclosed body $D_n$, for integer n sufficiently large. For any fixed axial Dirichlet index $j\ge1$ with multiplicity, put
\[
 c_n=\sqrt{\lambda_j^{\rm ax}(D_n)}/k,\qquad \widehat D_n=c_nD_n.
\]
These are analytic embedded bodies satisfying the geometry of Lemma 1 without any rigid symmetry reversing the axis direction. They have height reversal along their meridians, $k^2$ is precisely a material axial Dirichlet eigenvalue, and Lemma 2 applies to all sufficiently large n with common axial grid, radii and difference orders. The remaining projections and lower constants in (P3) are allowed to depend on the wall.

## proof
For $\mu>0$, $z_n(\mu)>z_n(-\mu)$ for large n. On $0\le\mu\le1/2$ the perturbation and its first derivative on $[-1/2,1/2]$ tend uniformly to zero. For larger $\mu$ the lower height perturbation is uniformly small and the upper one nonnegative. Thus the branches never cross. At the equator the height derivative tends to one, elsewhere off the poles the radial derivative is nonzero, and at poles the transverse chart is regular. This gives an analytic sphere bounding the connected region between the two height graphs over the disk, with connected exterior and open axial interval. Since $z_n'(1)=1-Ln/2<0$ whereas $z_n'(0)>0$, the meridian folds in height. A direction-reversing rigid symmetry must preserve the transverse projected disk, thus has no transverse translation. It must exchange the two poles, requiring a vertical translation $L$, but the radius-one circle would require translation $2z_n(0)\to0$.

The perturbation is uniformly bounded, tends to zero away from the north pole, and the solids eventually contain every compact subset of the open unit ball. Outside any neighborhood of the closed ball and a fixed finite segment on the positive axis they are eventually absent. The axial eigenvalues converge to those of the unit ball. For the upper bound use compactly supported smooth axial trial spaces approximating the first j modes in $H^1_0$ (average approximations by rotations). For the lower bound extend the first j normalized modes by zero into a fixed larger ball. By the upper bound, subsequences converge weakly in $H^1_0$ and strongly in $L^2$. Limits remain orthonormal and axial, vanish a.e. outside the unit ball by the support observation, and hence have zero trace there. Apply lower semicontinuity to each fixed linear combination on a subsequence attaining the lower limit and use min-max. Consequently $c_n\to c_*>0$. Scaling gives the asserted exact resonance.

We give details of a uniform far bound even though these walls have no assumed uniform chart estimates. Write $D_* $ for the ball of radius $c_*$. Choose an enclosing sphere $\Sigma$ with a fixed free collar and write $V_n$ for the physical total at the scaled body extended by zero in the material. On the enclosing ball the variational equation tested against any $H^1$ function w vanishing in the scaled material is
\[
 \int(\nabla V_n\cdot\nabla\bar w-k^2 V_n\bar w)
 -\langle\Lambda_\Sigma V_n,w\rangle_\Sigma
 =\langle\partial_r p-\Lambda_\Sigma p,w\rangle_\Sigma .
\]
Here $\Lambda_\Sigma$ is the outgoing exterior map with radial derivative, pairing against conjugates. It is bounded $H^{1/2}\to H^{-1/2}$ and its real part is bounded above in form sense by $C\|w\|_{L^2(\Sigma)}^2$. Indeed the spherical multipliers $k(h_l^{(1)})'(kR)/h_l^{(1)}(kR)$ at radius R have leading behavior $-(l+1)/R+O(1)$ by the standard fixed-argument large-order spherical Hankel asymptotics, and no real positive poles by the Wronskian.

If the $H^1$ norms were unbounded along a subsequence, normalize by them. Weak $H^1$ and strong volume and boundary $L^2$ compactness give a limit zero inside $D_*$. The limit solves the homogeneous variational problem first against smooth tests vanishing near the closed ball $ \bar D_* $ and the axial segment. These tests are dense among $H^1$ tests zero in the ball. First approximate by smooth functions vanishing near the ball by the smooth trace theorem. Then multiply each by a transverse logarithmic cutoff rising from zero at radius $\delta^2$ to one at $\delta$, extended by constants. Its Dirichlet energy is $O(1/|\log\delta|)$ on the enclosing ball, so the cost tends to zero, and it can be smoothed. This proves the density. By outgoing uniqueness for the limiting ball the weak limit is zero. In the normalized equation take the normalized solution itself as test. The upper bound for the real part of the boundary form and the two strong convergences force the gradients to zero, a contradiction. We have uniform $H^1$ bounds. The exterior representation from $\Sigma$ therefore bounds the far norm uniformly by trace continuity. This argument also gives weak convergence to the ball total with the original right side and convergence of every fixed far moment by continuity of the sphere representation.

Finally for any $w\in(0,L)$ a point of the perturbed upper branch has height $1+w$ and transverse radius tending to zero by continuity between $\mu=1$ and a fixed smaller positive latitude, and uniform convergence away from 1. Hence any finite grid in a closed interval strictly inside $(c_*,c_*(1+L))$ is approached. Fix the uniform F and choose m large, then $\epsilon$ by (P4), before choosing the threshold for n. This gives the same two difference prescriptions for all sufficiently large n.

# Theorem. Single-body obstructions to a real rank-one match

## statement
Consider two materials as in Lemma 1, strictly nested with common axis. Assume equality of the full complex far fields at the given unit plane and that the restricted total spans with its real and imaginary parts the full real two-dimensional axial Dirichlet shell space. Use real rank one for the map from this space to $-(4\pi)^{-1}\int_{\partial D} e^{-ik\omega\cdot y}\gamma_D\xi(y)\,dS_y$ with material normal derivatives, for either wall. Then neither wall can satisfy either positive coefficient estimate of Lemma 1. In particular a single wall satisfying Lemma 2, including the entire eventual family of Lemma 3 at any fixed material index, rules out this rank-one configuration for every other legal wall. For $j$ corresponding to the first positive zero of $j_1$ on the reference unit ball, two even angular coefficients alone suffice for the coefficient estimate (P2) throughout the eventual family. These tests give lower bounds on the full space with additional finite smooth rows by (P3). They do not require a short phase interval.

## proof
For a match the normal derivatives of the restriction are the physical pressures, by exterior uniqueness from the far field and smooth continuation from the inner body. The silent real line gives a unit $\alpha$ with $r=\Re(\alpha q)$ of zero far transform at both walls (the transform agrees by shell Green identity). Hence $Sr=0$ outside by Rellich, and $Jr=0$ everywhere by analyticity and reality. Write $h=\Im(\alpha q)$. The zero-extension formula for the physical total gives $S(r+i h)=\alpha p$ inside each wall. Thus $Sh=-i\alpha p$ on the wall, $c=-i\alpha\ne0$, $g=0$. Both proposed coefficient estimates contradict (P1) or (P2) with the Hermitian symmetry of $\mathcal F Sh$. In fact $Hh=0$ as well since $Ch=\Im(\alpha p)$ inside and $Jh=-\Re(\alpha p)$ on the wall. The pure right side matters for the exact value of c and vanishing g.

For the last assertion use real orthonormal Legendre coefficients on $S^2$, indices 0 and 2. On the limiting sphere at $x=kc_*$ the outgoing coefficient of order l is
\[
 f_l=\frac{i}{k}\sqrt{4\pi(2l+1)}\frac{j_l(x)}{j_l(x)+i y_l(x)}
\]
by separation of the plane, imposing zero trace and the outgoing Hankel asymptotic. At $j_1(x)=0$, $j_0\ne0$, $j_2=-j_0$ and $j_0 y_2-y_0 j_2=(3/x)(j_0 y_1-y_0 j_1)\ne0$ by the Wronskian and recurrence. So $\Im(f_0\bar f_2)\ne0$. This persists with positive margin by Lemma 3. On these even modes $I-\mathcal J$ gives twice i times the imaginary part, so the two real observations on $cf$ have a uniform positive minimum on $|c|=1$. No claim of a shell eigenvalue realization is made.


Use AGENTS.md to verify the above proof for the statement.
# Exact double room resonance and wrong physical pressure sign on the very same finite bay

Author addendum to [rooms-bay.md](rooms-bay.md). This result uses its small visible opening and the true prescription $p=e^{ikz}$. The positive hidden chamber can supply two independent $J$-even returns at precisely the same frequency. None can supply the actual full pressure. The sign obstruction continues to rule out all subsequent hidden graph changes preserving the fixed exposed faces, regardless of what their spectra become.

## 1. Choice of dimensions and isolated reference pair of modes

Take a variant of the housing dimensions in §2 of the bay proof. Write
\[
 L=14,\qquad \rho=2^{-1/4},\qquad m=2^r,\qquad
 a_0=L\sqrt{\frac{3/2}{5m^2+\sqrt{2}}},\qquad A=L+a_0 ,
\]
with $r$ a sufficiently large fixed integer. Use
\[
 D_0=(-A,A)\times(-\rho L/2,\rho L/2)\times(-L,0).
\]
The square footprint half-width $a$ of the small visible bay and its depth $a$ will be arbitrarily close to $a_0$. Here $a_0<1/4$. The housing remains fixed while choosing $a$. At $a=a_0$ the bay first eigenvalue $\lambda_* = 3\pi^2/(2a_0^2)$ is a **double** eigenvalue of the reference room box
\[
         Q_* = (-A,-a_0)\times(-\rho L/2,\rho L/2)\times(-L,0).
\]
Indeed its eigenvalues are $\pi^2(n_x^2+\sqrt{2}n_y^2+n_z^2)/L^2$ for positive integer indices. Equality at $\lambda_*$ requires $n_y=1$ by irrationality and $n_x^2+n_z^2=5\cdot4^r$. Reducing modulo four and dividing out $4$ repeatedly gives just $(2m,m)$ and $(m,2m)$ for the last pair in that equation. Thus the two modes, denoted $\phi_1,\phi_2$ and chosen real orthonormal, are both $J$-even. The gap
\[
 \gamma_*=\min\{|\mu-\lambda_*|:\mu\in\operatorname{spec}(-\Delta_{Q_*}^D),
                                                   \ \mu\ne\lambda_*\}
\]
is strictly positive. A finite formula is to minimize with the indices at most $1+\lceil\sqrt{2(5m^2+\sqrt2)}\rceil$, since any larger index gives more than twice $\lambda_*$ and the first level already lies below it.

## 2. What changes in the bay geometry

Use the proof of (B3)–(B10) unchanged with the above fixed rectangular housing. The disk and the cavity $C$ are as there. All analytic and energy estimates only need a fixed flat patch and a bounded housing with connected exterior. In particular $a$ may be chosen in any small open interval about $a_0$ satisfying (B3). The cutoff $\sigma$ is unchanged and the chamber-face cutoff $\theta$ is chosen after fixing $a$.

In §5 of that proof replace the housing half-widths and depth by $A,\rho L/2,L$ as appropriate. In the outer fold formula replace $5$ by $A-1$ and the back $6$ by $A$. Take a small hidden disk about $(0,-7)$ of radius $d$ with $0<d\le a/4$, fixed and positive after the smallness choices below. The important change on the overlap is to use $f=-a$ in place of $-1/2$ there away from all collars. Thus the chamber gap $f=a$ over the visible bay and the overlap value $f=-a$ have the **same upper endpoint $-a$ for the room**. Keep the inner height $a/10$ on the hidden disk away from its collar. The smoothing widths are taken sufficiently small also relative to $d$. Formula (B11) again imposes the exact outer slope one. Before the local tuning described below the wall is real analytic. It also meets all the interface, orientation, exterior convergence and hidden-chamber nonresonance tests of the bay proof. The effective hidden area tends to $\pi d^2$ and its volume to $(a/5)\pi d^2$ as the fitting parameter $t\downarrow0$ at fixed $a,d,\varepsilon$. The symmetric difference volume is $2\int(g-|f|)$ on the footprint, bounded below uniformly by integrating over an interior rectangle away from the bay, disk, collars and tuning patches.

There is no rotational patch of this analytic initial wall. The centered second moments are close to those of the box $(-a,A)\times(-\rho L/2,\rho L/2)\times(-L,0)$. The material difference from that box has volume at most $C(a^2+t)+o(1)$ in a fixed larger box, with absolute constants for small $a$. The smallest gap of the three box moments normalized by volume is at least $c a_0$ when $a$ lies between $0.9a_0$ and $1.1a_0$, since the differing side lengths are $L+a_0+a,\rho L,L$. For sufficiently large fixed $m$ followed by small $t$, the moment gaps persist. The analytic tangency argument of §5 of the bay proof applies.

## 3. A spectral limit at fixed $m$

As $a\to a_0$, $d,\varepsilon,t\to0$ with the preceding smallness requirements, the unadjusted room $Q$ converges to $Q_*$ in the following two senses.

* Every compact subset of $Q_*$ lies in $Q$ eventually. On a compact subrectangle of the footprint, the lower endpoint tends uniformly to $-A$. The upper endpoint is bounded below by $-a-o(1)$, since the small signed-distance collars and transitions between $-a$ and $a$ cannot push it farther down, and the outer fold strip lies outside that compact subrectangle.
* Every compact subset away from the closure of $Q_*$ and from the possible limiting protrusions is eventually disjoint from $Q$. The protrusions can only lie over the edges of the projected bay, over the limiting hidden disk center and over the housing footprint boundary. These vertical sets have three-dimensional measure zero. Indeed off those planar exceptional sets the upper endpoint tends locally uniformly to $-a_0$, or the footprint is absent.

Consequently the inverse Dirichlet Laplacians $K_Q$ on zero extensions to an ambient fixed larger box converge in operator norm on $L^2$ to $K_{Q_*}$. For any bounded right sides converging weakly in that space the extended solutions are uniformly bounded in $H^1_0$ of the larger box by the energy identity. A subsequence converges strongly in $L^2$. The second property forces the limit to vanish almost everywhere outside the closed box $Q_*$, so by the box trace theorem its restriction is in $H^1_0(Q_*)$. The first property permits testing against every compactly supported smooth function in that box, identifying the limit uniquely. This proves convergence on weakly converging right sides, and compactness of the limiting inverse then gives norm convergence by contradiction. The same proof holds after applying ambient diffeomorphisms converging smoothly to any fixed small one. In this preliminary convergence assertion $d\to0$ only establishes that **all sufficiently small positive** $d$ are allowed. The selected pair keeps a positive disk.

## 4. Three buried motions and the full spectral projection

On a fixed rectangle of the upper face of $Q_*$ well inside the overlap, say close to $y=0,z=-3$, the outward derivatives of the two box modes are nonzero constant multiples of
\[
 \cos(\pi y/(\rho L))\sin\big(m\pi(z+L)/L\big),\qquad
 \cos(\pi y/(\rho L))\sin\big(2m\pi(z+L)/L\big).
\]
Their ratio on an open subinterval where the first does not vanish is nonconstant. Choose three distinct positions at $y=0$ there with distinct ratios, and disjoint small smooth $J$-even nonnegative unit-integral bumps $b_j$ on disks around them. They may be chosen analytic inside the disks and flat on their boundaries. The three vectors of integrals of $(q_1^2,q_1q_2,q_2^2)$ against them are independent, where $q_i$ denote these two derivatives. This follows from the Vandermonde determinant at the three centers and continuity as the supports shrink.

Take a smooth cutoff $\chi$ equal to one near $-a_0$ and supported in $(-3a_0/2,-a_0/2)$. Write
\[
      \Psi_\alpha(x,u)=(x+\chi(x)\textstyle\sum_{j=1}^3\alpha_j b_j(u),u).
\]
For a small fixed closed parameter ball these are increasing diffeomorphisms in $x$ and preserve $f<0$ on the supports. They take the room $Q$ exactly into the new room obtained by changing the negative real wall there, with the other body always following by reflection. The local material still fills the interval $(-g,g)$ in the union. Thus the filled obstacle $O$ and its actual exterior solution, $\Sigma$ and $I$ all remain fixed. This step changes $Q_-$, so it is **not** claimed to leave $T$ fixed. At the end all pressure and spectral statements concern the same tuned member.

For a domain $D$ equal to the unadjusted $Q$ or $Q_*$, put $K=K_{\Psi_\alpha D}$, with $\Pi$ its spectral projection on a small circle around $1/\lambda_*$ excluding the rest of the inverse spectrum at the center. Choose the ball and perturbations so the rank stays two. Define the three independent real coordinates of
\[
        \mathcal F_{ij}(D,\lambda,\alpha)
          =\big\langle (K-1/\lambda)\Pi\phi_i,\Pi\phi_j\big\rangle.
 \tag{D1}
\]
The projected vectors remain a basis, and both are even because the operators commute with $J$. At $Q_*,\lambda_*,0$ this matrix is zero and its differential for a face velocity $b$ is
\[
                       \lambda_*^{-2}\int b\, q_iq_j .            \tag{D2}
\]

Here are details of (D2). Pull the gradient form and the right side back by the diffeomorphism. The gradient coefficients are $|\det D\Psi|(D\Psi)^{-1}(D\Psi)^{-T}$, differentiable in $L^\infty$, and the forms remain uniformly coercive. For any ambient $L^2$ right side the change in its pulled-back functional is bounded by $C|\alpha|$ times its norm in the dual estimate on $H^1_0$. Indeed composition of a zero-extended test with these maps or their inverses changes it in $L^2$ by at most $C|\alpha|$ times its $H^1$ norm, by integration along the maps. Solving on the reference domain and pushing forward gives $O(|\alpha|)$ operator-norm change in the extended inverse. The resolvent formula gives the same change in the projection. Thus replacements of the projected basis by the fixed vectors in the first variation only introduce second-order errors since $(K-1/\lambda_*)\phi_i=0$ initially.

For the individual right side $\phi_i$ extended by zero, the pullback is differentiable in $L^2$ since this extension is $H^1$. Differentiating the variational inverse gives the material derivative. In fixed coordinates the Eulerian derivative is harmonic, by differentiating on compact interior sets, with boundary trace $-b q_i/\lambda_*$ obtained by differentiating the zero trace, and zero elsewhere. Subtracting the convective term needs smoothness only on the compact moving patch. The derivative of the zero extension in $L^2$ has no boundary delta by the zero trace. Pairing this harmonic derivative with $\phi_j=-\Delta\phi_j/\lambda_*$ and integrating by parts gives exactly (D2). This proof also works for a smooth moving patch on a fixed Lipschitz domain at an isolated two-dimensional level.

By the choice of bumps the derivative $B_0$ in (D2) is invertible. Take a small closed ball of radius $s_0>0$ on which
\[
 \|\alpha-B_0^{-1}\mathcal F(Q_*,\lambda_*,\alpha)\|
                                   \le\|\alpha\|/3.
\]
By §3 the inverses converge uniformly over that ball, using compactness of the parameter set and the version with smoothly converging diffeomorphisms. The same holds for the projections by the resolvent formula. Hence for all sufficiently small perturbations, including $|\lambda-\lambda_*|$ small, the continuous map $\alpha\mapsto\alpha-B_0^{-1}\mathcal F(Q,\lambda,\alpha)$ sends the ball into itself. Brouwer gives a zero of (D1). This places the **entire** cluster at $\lambda$, with exactly two real independent $J$-even modes. By initially choosing the parameter ball and perturbation tolerances small, the gap to every other eigenvalue exceeds $\gamma_*/2$. For example exclude the rest of the inverse spectrum on the compact inverse image of $[\lambda_*-3\gamma_*/4,\lambda_*+3\gamma_*/4]$ outside the projection circle, and impose $|\lambda-\lambda_*|<\gamma_*/4$. No assertion of an $m$-uniform gap is needed.

These local analytic-inside bumps create no rotational patch. If an affine rotation field were tangent on an open patch of a changed disk it would be tangent throughout its interior by analyticity. On its boundary all jets agree with the original analytic wall, forcing tangency on an original open patch by Taylor expansion. This was already excluded in §2.

## 5. Compatibility of the choices and what the return actually does

The order is as follows.

1. Fix $m$, then the controls, their ball and the tolerances of §4. Choose $a$ sufficiently close to $a_0$ to meet the tolerances including $|3\pi^2/(2a^2)-\lambda_*|$ small, and so that (B3) holds for the fixed housing. This is possible by §2 of the bay proof.
2. Choose a sufficiently small but positive $d$. Now fix sufficiently small $\varepsilon>0$, so the real tuning $\lambda=\lambda_\varepsilon$ is within tolerance and (B10) has the strict positive sign. No lower bound on (B3) uniform in $a$ is required since $a$ is already fixed.
3. Choose a sufficiently small **positive** geometric fitting parameter $t$ and the analytic approximation. Along the limit $t\downarrow0$ the housing, disk opening and hidden disk size are now fixed. The proof of (B12) applies because the changed negative plateau and the fixed positive hidden region do not affect the filled domain there. The exposed sign (B2) persists. Tune by §4. Throughout the tuning the exposed pressure stays exactly the one giving (B2).

For the aperture operators at the selected frequency, take either room eigenmode, and on $I$ form $a_{\rm in}=(\partial_x-i)w|_I$ from its negative restriction. This is in $L^2$ by local smoothness across the rim. The positive restriction has input $-C_- a_{\rm in}$ and output $-a_{\rm in}$, so $C_+ C_- a_{\rm in}=a_{\rm in}$. The mixed problems have trivial nullspaces by the imaginary-part identity and Cauchy uniqueness, with existence by compact perturbation of the coercive form. Conversely a fixed input glues the two solutions to a Dirichlet eigenfunction by equality of the two traces with the correct opposite outer normals. Hence the fixed space has exactly complex dimension two, both modes $J$-even. Neither this fixed space nor **any** positive graph substituted later with the same negative and exposed geometry can meet the actual whole pressure, by (B1)–(B2).

At this finite member, even the three first-order controls for keeping the full cluster in place can be placed on an arbitrary nonempty open subpatch of the positive hidden wall together with its $J$ image, with $O$ and $Q_-$ both fixed. For the two independent real modes at the tuned level, the ratio of their normal derivatives on any patch where the first is nonzero cannot be constant on an open subset, by boundary Cauchy uniqueness. Such a patch exists for the same reason. Choose three distinct ratios, and use the pressure-product test (D2) with symmetric bumps. Thus the linear three-row map is onto. This has no implication that the full exterior matching equations can be solved. The sign obstruction applies even after large retunings of the hidden graph.

Scaling as in the bay proof gives the statement at every prescribed $k_{\rm phys},d$. The frequency scales in the Helmholtz equation, and the impedance operators can be defined afresh with coefficient $i$ at the physical scale. Their fixed-space interpretation is identical since it uses only the two opposite outer normals and the common Dirichlet mode.

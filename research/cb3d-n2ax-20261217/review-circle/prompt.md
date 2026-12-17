Run_id: 20261217T113314Z_4edf40fbc58e. Statement: Fix $k>0$ and smooth strictly nested coaxial sound-soft materials $\bar A\subset B$ in $\mathbb R^3$ with positive-radius shell meridian M a Jordan disk bounded by the two pole-to-pole wall arcs and the two free axis segments. Use $\rho,z$ in that order and write $\Omega=B\setminus\bar A$. Assume the axial shell field u is smooth through the free axis and up to the walls, satisfies the three-dimensional Helmholtz equation with zero wall values, and has the following structural properties. Its two real components span a two-dimensional real Dirichlet eigenspace at $k^2$. There is one simple meridian zero at positive radius. Its current stream S, defined by $S_\rho=\rho\Im(\bar u u_z), S_z=-\rho\Im(\bar u u_\rho)$ with boundary zero, has constant strict sign $\varepsilon$. With $\phi$ a positive Dirichlet ground state, $u/\phi$ extends smoothly by normal division at the walls, is nowhere zero on the meridian boundary, and its direction is a homeomorphism there of degree $-\varepsilon$. These are conditional hypotheses supplied for a hypothetical N2 match by the frozen boundary theorem.

Write $U_*=v+iw=\Re u+i\varepsilon\Im u$, $s=\varepsilon S$ and $Q=\partial_n U_*$ with shell-outward n. Order the boundary clockwise, using the increasing angle $\theta$ of $-U_*/\phi$. For regular axial Helmholtz tests smooth on the shell closure, also allowing finite linear combinations with axial monopoles $G_t=e^{ikr_t}/r_t$ and their conjugates, $r_t^2=\rho^2+(z-t)^2$, with t not a pole of a wall, use the two-wall measure obtained by pushing $\rho |Q| f\,ds$ to this angle. Add at each source on a free segment the atom $2c_t|u(0,t)|\delta_{\theta(0,t)}$, where $c_t$ is its total coefficient of $1/r_t$. Call the resulting measure $\mu_f$ and put $m_j(f)=\int e^{-ij\theta}\,d\mu_f$.

Then $m_{\pm1}=0$, and for all such tests, including coincident singularities,
\[
 -2\int_M \rho\,\Delta_2s\, f\bar g
 =\int_{\eta<\theta}\sin(\theta-\eta)\,d\mu_f(\eta)\,d\overline{\mu_g}(\theta)
 =\frac1{2\pi}\sum_{j\ne\pm1}\frac{m_j(f)\overline{m_j(g)}}{1-j^2}.
\]
Here $\Delta_2$ is the flat meridian Laplacian. The form on the complex measure image has positive index at most one. Nonzero null measures have nonzero mean and independent null measures are not orthogonal. The two planes $p=e^{ikz},\bar p$ and all the individual monopoles and their conjugates give nonzero null measures. The planes pair to $8k^2\int_M \rho s e^{2ikz}\ne0$. Each free-axis angle span is strictly below $\pi$. Along any increasing homeomorphic pairing of the two material wall arcs from south to north, the physical-orientation derivatives $q_D=\partial_{\nu_D}u$ agree in direction exactly once, and $\Im(\bar q_A q_B)$ has strictly opposite endpoint signs.

Finally, away from the zero set use the circle value $e^{i\Theta}=-U_*/|u|$. For every integer j the full source moments obey
\[
 m_j(f)=(j^2-1)\int_M\rho |u|\,|\nabla\Theta|^2 e^{-ij\Theta} f
\]
also for the singular tests. No single-valued phase on the punctured meridian is assumed. These conclusions concern the conditional shell structure only.. Proof:
# The whole meridian form, with axis sources

We prove a theorem under the explicit shell assumptions at the end. In the three-dimensional sound-soft problem they are supplied in the one-lower-eigenvalue case by the boundary-phase theorem in commit 5f6557a6aedc64ed9eabf8593dbb6c8d5551f738, research/cb3d-n2sv-20261217/review-boundary/manuscript.md, Part III (including Parts I and II). No assertion about existence of such physical matching is needed. The starting stream calculation is related to N145, research/cb3d-nested-20261216/N-stream-shell.md at that commit. Its equation (5) treated zero inner traces. We derive the full identity here.

## Conventions

The components of the physical axes and walls are the smooth revolutions of the stated meridian pieces, with smooth one-sided closed material boundaries and regular poles. We work at positive radius x, writing $x=\rho$. The operator for axial fields is $L=\partial_{xx}+x^{-1}\partial_x+\partial_{zz}+k^2$. Integrals on the meridian use $dx\,dz$, and wall arclength is denoted by $dl$ to distinguish it from s. The omitted azimuthal factor is $2\pi$. Put $J(a,b)=(b,-a)$. With n pointing out of the shell, $T=Jn$ traverses the boundary clockwise. The stream of $v,w$ is $s$, with $\nabla s=xJ(v\nabla w-w\nabla v)$. Its first derivatives vanish on the boundary. Indeed at a wall the fields vanish, and at a free axis one has even smooth dependence in signed radius. There $s=O(x^2),\nabla s=O(x)$ and $\Delta_2 s=O(1)$. All wall quotients are taken by division by a smooth local boundary defining function in three dimensions. In particular Hopf's lemma gives $\partial_n\phi<0$ at a wall. Conjugating u if $\varepsilon=-1$ makes the degree of the normalized direction minus one for positive boundary orientation. Thus the clockwise angle of $-U_*/\phi$ runs strictly increasingly around the whole circle, with $e^{i\theta}=Q/|Q|$ on the walls. The argument does not differentiate the inverse of that parametrization.

# Lemma 1. Stream primitives and their jumps

## statement
The two first harmonics of each test measure vanish. The mixed volume integral in the final theorem equals the ordered sine integral, independent of the cut.

## proof

For a test f define two scalar primitives $\beta,\gamma$ by
\[
 \nabla\omega(a,f)=xJ(a\nabla f-f\nabla a),\qquad
 \beta=\omega(v,f),\quad\gamma=\omega(w,f).
\]
The equations make these forms closed: the weighted divergence of $a\nabla f-f\nabla a$ is zero. Even a singular test is regular in the open disk M, so primitives exist globally there. On the regular boundary parts the derivatives extend smoothly up to the boundary. The primitives have limits also at the ordinary corners, using bounded derivatives and local corner paths. On a wall the vector $b=(\beta,\gamma)$ has derivative
\[
 \partial_T b=-x |Q|f(\cos\theta,\sin\theta).
\]
On each source-free axis interval it is constant, with potentially different constants on different intervals. We use just one pair of additive constants in the entire disk.

At a source $(0,t)$ on a free interval remove a half disk of radius d in M. The boundary of the remaining region traverses this semicircle from lower to upper, with $n=-e_r$. Write $a_0=a(0,t)$ and $c=c_t(f)$. Uniformly there $f=c/d+O(1),\ \partial_n f=c/d^2+O(1)$, and $\partial_r f=-c/r^2+O(1)$ nearby with the tangential gradient after removing the radial singularity bounded. We have
\[
 \partial_T\omega(a,f)=x(a\partial_n f-f\partial_n a).
\]
The integral along the semicircle tends to $2ca_0$, since $\int x\,dl=2d^2$. More precisely, on all partial semicircles from the lower end,
\[
 b=b_-+ c(v_0,w_0)\int_{\text{partial arc}} x d^{-2}\,dl+O(d).
\]
Here $b_-$ is the constant from below. This gives boundedness uniformly as the pole is approached. The jump is $2c(v_0,w_0)=-2c|u(0,t)|(\cos\theta_t,\sin\theta_t)$. On going around the full boundary the primitive returns to its initial value, proving
$\int(\cos\theta,\sin\theta)\,d\mu_f=0$, including the jumps. This gives both first harmonics also for complex data.

Set $D=v\gamma-w\beta$. In the open disk one has
\[
 \nabla D=\gamma\nabla v-\beta\nabla w-f\nabla s,\qquad
 LD=-2f\Delta_2 s .
\]
Indeed $\Delta_2 s=s_x/x+2x(v_xw_z-v_zw_x)$ and
$\nabla v\cdot\nabla\gamma-\nabla w\cdot\nabla\beta
 =\nabla f\cdot\nabla s-2xf(v_xw_z-v_zw_x)$.
Taking weighted divergence of the first formula gives the second. On both walls D is zero. On each small semicircle $\nabla D=O(1)$ by the preceding bounds and $D=v_0\gamma_- - w_0\beta_-+O(d)$, since the leading change of b is parallel to $(v_0,w_0)$.

Choose a cut avoiding atoms and normalize b to zero there. Define the continuous function
\[
 y_f(\theta)=\int_{\eta<\theta}\sin(\theta-\eta)\,d\mu_f(\eta).
\]
On the walls $b=-\int_{\eta<\theta}(\cos\eta,\sin\eta)\,d\mu_f$ and
$\partial_n D=|Q|y_f$. At a free source the limiting value of D just computed is $-|u(0,t)|y_f(\theta_t)$, using the direction of $-U_*$ on the axis. The atom at the point makes no contribution to that value because the diagonal sine is zero.

Apply the weighted second Green identity to D and $\bar g$ with cuts at the union of the two finite pole sets. The boundary expression is $x(\bar g\partial_n D-D\partial_n\bar g)$. Regular axis parts contribute zero (one may first truncate at positive radius and pass to the limit with fixed cuts). On each small semicircle the first term tends to zero after integration, and the second gives
$2\overline{c_t(g)} |u(0,t)| y_f(\theta_t)$.
This includes the case when both tests have a singularity there. The volume integral is absolutely convergent since $x |f g|=O(1/r)$ near any of these points. We have proved
\[
 -2\int_M x\Delta_2 s\, f\bar g =\int y_f\,d\overline{\mu_g}.
\]
Changing the two original constants adds only first harmonics to the expression paired with $\overline{\mu_g}$. They vanish by the full moment cancellation, not by any separate cancellation on the two walls. Moving the cut has the same effect, since the primitive returns to its initial value. Cuts through atoms can also be treated by using a one-sided start and placing the atom exactly once.

# Lemma 2. Signature and support

## statement
The Fourier expression in the final theorem holds. The space of finite complex measures with both first moments zero has at most one complex positive direction for this Hermitian form, and a nonzero null measure has nonzero mean. Two independent null measures have nonzero pairing. A nonzero atomless null measure cannot be supported in a closed semicircle.

## proof

One has $y_f''+y_f=\mu_f$ on the circle as distributions. Indeed off the cut this follows by differentiating the causal sine kernel, whose first derivative jumps by one at zero. The zero first harmonics give matching initial and terminal values of y and its derivative at a cut avoiding atoms. The function y is Lipschitz with first derivative of bounded variation. Its Fourier series is absolutely convergent, with coefficients $m_j(f)/(2\pi(1-j^2))$ apart from the two first modes. Those two coefficients do not contribute to the pairing. This proves the asserted series and Hermitian symmetry, and works for arbitrary finite measures with the two cancellations. On zero mean this series is strictly negative for every nonzero such measure by uniqueness of Fourier coefficients. This proves the index assertion, since the mean is one complex coordinate. The same argument over real signed measures gives real positive index at most one. We do not claim real index one on the realification of the full complex space. Two orthogonal, complex-linearly independent, nonzero null measures would span a totally null plane containing a nonzero zero-mean vector, impossible.

Suppose a nonzero atomless measure of this class is supported in a closed arc of length $l\le\pi$. Take the initial point as the cut. Then y and its first derivative vanish at both ends, y vanishes on the complement, and
\[
 \int y\,d\overline\mu=\int_0^l(|y|^2-|y'|^2)\,d\theta
\]
by the weak equation and integration by parts. One may mollify periodically, using uniform convergence of y and $L^2$ convergence of the derivatives. The Dirichlet interval inequality $\int |y'|^2\ge(\pi/l)^2\int|y|^2$ rules out a null value except possibly for $l=\pi$ and $y=C\sin\theta$ in interval coordinates. Absence of endpoint atoms gives continuity of the first derivative there, forcing $C=0$. This too would give zero measure.

# Lemma 3. Null tests and the two gaps

## statement
Both planes, all individual axial Green waves in the statement and their conjugates are null for the measure form. The plane measures are linearly independent, and the gaps and endpoint conclusions of the theorem hold.

## proof

For each indicated test f, integrate $-2x|f|^2\Delta_2s$ by parts twice. Both s and its gradient vanish at the regular boundary. For a free pole, $x|G_t|^2=x/r_t^2=O(1/r_t)$ with gradient $O(1/r_t^2)$ while $s=O(r_t^2)$ and $\nabla s=O(r_t)$. The extra flat Green boundary integrals tend to zero, including at the singular diagonal. Away from the pole both $x$ and $x/r_t^2=\partial_x\log r_t$ are flat harmonic. This proves the null values.

A vanishing measure forces zero traces on both open walls by injectivity of the angle, positive x and nonvanishing pressure. It forces all free-pole coefficients zero since wall measures have no atoms. Thus on regular tests the zero-measure kernel is exactly the shell solutions of zero wall trace. The listed individual tests have nonzero measures. The planes have independent measures since $e^{2ikz}$ cannot be constant on a wall joining distinct poles. Also two monopoles at distinct axial locations, with either conjugation, have independent measures: otherwise their modulus ratio would be constant on both walls, forcing both full walls into the same sphere or plane by the equal-distance-ratio equation. This is impossible for disjoint compact embedded closed surfaces, since an embedded surface contained in such a surface is relatively open as well as closed. The same modulus argument separates a monopole from either plane. No independence of arbitrary finite lists is needed.

By Lemma 2 the planes pair nontrivially. Moving the flat Laplacian to $x e^{2ikz}$ gives
\[
 \mathcal B(p,\bar p)=8k^2\int_M xs e^{2ikz}\ne0 .
\]
If either free-axis gap had length at least $\pi$, the atomless nonzero plane measure would be supported in a single closed semicircle, contradicting Lemma 2. Thus each gap has length strictly between zero and $\pi$.

For the relative signs choose the angle zero at the south B pole. The increasing order is lower free interval, A south to north, upper free interval, B north to south. Write the two gap lengths as $g_-,g_+$ and the wall spans as $\ell_A,\ell_B$. For $U_*$ in the material normals, use angle $\theta_A-\pi$ on A and $\theta_B-2\pi$ on B, with $\theta_B$ ending at $2\pi$ at its south pole. Along any simultaneous increasing homeomorphic pairing of the materials from south to north, the B-minus-A angle difference decreases strictly and continuously from $\pi-g_-$ to $g_+-\pi$. These endpoints lie in $(0,\pi)$ and $(-\pi,0)$ respectively. Thus there is exactly one equal direction, and the determinant has strict opposite signs at the two ends. Returning to the original u multiplies the oriented determinant by $\varepsilon$. We obtain no fixed sign for all cross-wall pairs.

# Lemma 4. Independent distributional test of the atoms

## statement
The volume formula for $m_j$ in the theorem holds for all integers j and all stated tests.

## proof

Let $r=|u|$, $e^{i\Theta}=-U_*/r$ where defined and $F_j=r e^{-ij\Theta}$ in the shell, extended by zero elsewhere. Locally differentiate a lift of the phase. The Helmholtz equation gives
$(\Delta_3+k^2)r=r|\nabla\Theta|^2$ and
$2\nabla r\cdot\nabla\Theta+r\Delta_3\Theta=0$ away from the zeros. Therefore as a distribution on all three-dimensional space,
\[
 (\Delta_3+k^2)F_j=(1-j^2)r|\nabla\Theta|^2 e^{-ij\Theta}\mathbf1_\Omega
       +\sum_D |q_D|e^{-ij\theta}\,dS_D .
\]
In fact near the walls the quotient by $\phi$ is smooth and nonzero, $F_j$ has zero trace and shell-outward derivative $-|Q|e^{-ij\theta}$, with this sign on both walls. Near the interior zero ring the modulus is comparable to distance d to the ring by simplicity, the phase derivative is $O(d^{-1})$, the bulk density is locally integrable and $\nabla F_j=O_j(1)$. Integrating by parts outside a tube and using its boundary area $O(d)$ leaves no concentrated term. Free-axis interior points are regular since the boundary direction hypothesis makes u nonzero there.

Pair with a regular shell test by Green's identity, or first remove small three-dimensional balls at all free sources. On each removed sphere the integration normal for the remaining region is $-e_r$. In the bracket $f\partial_n F_j-F_j\partial_n f$ the first term has vanishing integral and the second tends to $-4\pi c_t F_j(0,t)$. On the walls the contribution is minus the wall moment times $2\pi$. The left side is the bulk term paired with f. Division by $2\pi$ and rearrangement give exactly the formula with the added $2c_t|u(0,t)|$ atom. The integrals are finite since the ring is away from the axis. In particular the total zeroth moment is minus the integral against the same nonnegative volume density for every test. This derivation checks the atom coefficients but the mixed Green identity was proved separately in Lemma 1.

# Theorem. Whole boundary and axial source identities

## statement
Fix $k>0$ and smooth strictly nested coaxial sound-soft materials $\bar A\subset B$ in $\mathbb R^3$ with positive-radius shell meridian M a Jordan disk bounded by the two pole-to-pole wall arcs and the two free axis segments. Use $\rho,z$ in that order and write $\Omega=B\setminus\bar A$. Assume the axial shell field u is smooth through the free axis and up to the walls, satisfies the three-dimensional Helmholtz equation with zero wall values, and has the following structural properties. Its two real components span a two-dimensional real Dirichlet eigenspace at $k^2$. There is one simple meridian zero at positive radius. Its current stream S, defined by $S_\rho=\rho\Im(\bar u u_z), S_z=-\rho\Im(\bar u u_\rho)$ with boundary zero, has constant strict sign $\varepsilon$. With $\phi$ a positive Dirichlet ground state, $u/\phi$ extends smoothly by normal division at the walls, is nowhere zero on the meridian boundary, and its direction is a homeomorphism there of degree $-\varepsilon$. These are conditional hypotheses supplied for a hypothetical N2 match by the frozen boundary theorem.

Write $U_*=v+iw=\Re u+i\varepsilon\Im u$, $s=\varepsilon S$ and $Q=\partial_n U_*$ with shell-outward n. Order the boundary clockwise, using the increasing angle $\theta$ of $-U_*/\phi$. For regular axial Helmholtz tests smooth on the shell closure, also allowing finite linear combinations with axial monopoles $G_t=e^{ikr_t}/r_t$ and their conjugates, $r_t^2=\rho^2+(z-t)^2$, with t not a pole of a wall, use the two-wall measure obtained by pushing $\rho |Q| f\,ds$ to this angle. Add at each source on a free segment the atom $2c_t|u(0,t)|\delta_{\theta(0,t)}$, where $c_t$ is its total coefficient of $1/r_t$. Call the resulting measure $\mu_f$ and put $m_j(f)=\int e^{-ij\theta}\,d\mu_f$.

Then $m_{\pm1}=0$, and for all such tests, including coincident singularities,
\[
 -2\int_M \rho\,\Delta_2s\, f\bar g
 =\int_{\eta<\theta}\sin(\theta-\eta)\,d\mu_f(\eta)\,d\overline{\mu_g}(\theta)
 =\frac1{2\pi}\sum_{j\ne\pm1}\frac{m_j(f)\overline{m_j(g)}}{1-j^2}.
\]
Here $\Delta_2$ is the flat meridian Laplacian. The form on the complex measure image has positive index at most one. Nonzero null measures have nonzero mean and independent null measures are not orthogonal. The two planes $p=e^{ikz},\bar p$ and all the individual monopoles and their conjugates give nonzero null measures. The planes pair to $8k^2\int_M \rho s e^{2ikz}\ne0$. Each free-axis angle span is strictly below $\pi$. Along any increasing homeomorphic pairing of the two material wall arcs from south to north, the physical-orientation derivatives $q_D=\partial_{\nu_D}u$ agree in direction exactly once, and $\Im(\bar q_A q_B)$ has strictly opposite endpoint signs.

Finally, away from the zero set use the circle value $e^{i\Theta}=-U_*/|u|$. For every integer j the full source moments obey
\[
 m_j(f)=(j^2-1)\int_M\rho |u|\,|\nabla\Theta|^2 e^{-ij\Theta} f
\]
also for the singular tests. No single-valued phase on the punctured meridian is assumed. These conclusions concern the conditional shell structure only.

## proof

Lemmas 1–4 prove all assertions. As a unit outgoing source moves up either open free segment its positive atom runs strictly through the whole open gap, with mass tending to zero at the poles by the original zero wall traces. No formula for a pole lying on a wall is used.


Use AGENTS.md to verify the above proof for the statement.
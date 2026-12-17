Run_id: 20261217T121109Z_dc5a2ff3f248. Statement: Assume the conditional structural and physical hypotheses of Parts I and II, with the following open-piece conclusions of the frozen boundary theorem explicit: the oriented angle has strictly positive arclength derivative in the clockwise direction on each open wall and each open free axis segment. No nonzero arclength derivative at a pole is assumed. Write $x=\rho$ and let d denote inward distance to one of the walls in a sufficiently thin three-dimensional shell collar, used separately on each wall.

Then $s/(x^2d^3)$ extends smoothly and is strictly positive on the closed collar (in signed radial coordinates near the axis). In particular along either open wall in the clockwise direction T, $(\partial_T\theta)/x$ extends to a strictly positive smooth even radial function at each pole. The angle is a smooth regular parameter in the meridian wall area coordinate $\int x\,dl$ including the poles.

For the normalized inequality (15) proved above let $\mathscr D_t(g)$ denote left side minus right side, with $t\in I_A$, $h_t=e^{-ikt}G_t$, $w=g-P[g]h_t$. Let $\mathcal G$ consist of smooth axial shell test solutions whose two traces are also the traces of one Helmholtz solution in the whole exterior of A, smooth up to A, with purely outgoing Sommerfeld condition and no exterior sources. Only the traces need agree with this exterior solution. There exists $\kappa>0$ for the fixed configuration, independent of t and g, such that
\[
 \mathscr D_t(g)\ \ge\ \kappa\,\|\mu_w\|_{H^{-1}(\mathbb S^1)}^2
       \qquad(t\in I_A,\ g\in\mathcal G).
\]
In particular for another constant $\kappa'>0$ the right side can be replaced by $\kappa' |V[g]-b(t)P[g]|^2$. This covers finite outgoing combinations of interior axial sources and their source derivatives, as well as the test p under the matching assumption. In the derivative test (16) the difference of the two sides is at least $\kappa' |b'(t)|^2$. No geometry-independent constant, no similar bound for arbitrary exterior point-source tests, and no resolution of N2 is asserted.. Proof:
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


# Part II. Arc bounds, radiation and a band-limited test

The preceding derivation is included to specify the exact normalization of the whole-boundary form. Here we use the additional physical hypotheses stated in the last theorem. In particular the supplied single plane always has coefficient one, even when the phase orientation in Part I required conjugation. All poles of walls are excluded as locations of point sources.

# Lemma 5. An interval inequality, with exact deficit

## statement
For a finite complex measure $\lambda$ on an angle interval of length $2h\in(0,2\pi)$ centered at angle $\beta$, use local coordinate $x=\theta-\beta$ and define
\[
 m=\int d\lambda,\quad X=\int\cos x\,d\lambda,\quad Y=\int\sin x\,d\lambda,
 \qquad
 A(\lambda)=\frac12\iint \sin|x-y|\,d\lambda(y)\,d\bar\lambda(x).
\]
For $2h<\pi$ one has
\[
 A(\lambda)\le U_2(X,Y):=\tfrac12(\tan h\,|X|^2-\cot h\,|Y|^2),
\]
with equality just for endpoint measures. For every $2h<2\pi$ there is an upper bound $U_3$ at fixed $(m,X,Y)$, attained exactly by a constant density plus endpoint masses as given below.

## proof

Write $s_h=\sin h,\ c_h=\cos h$. For the short arc let $\lambda_0=a_0\delta_{-h}+a_1\delta_h$ with $a_0+a_1=X/c_h$, $a_1-a_0=Y/s_h$. The symmetric kernel applied to it is
\[
 \tfrac12\{(a_0+a_1)s_h\cos x-(a_1-a_0)c_h\sin x\}.
\]
In particular $A(\lambda_0)=U_2$. The difference $\lambda'=\lambda-\lambda_0$ has zero first moments, so its cross term with this function vanishes. For a first-moment-free measure, the ordered sine form equals this symmetric form. Indeed the difference between the ordered form and its reverse, on any pair of such measures, integrates the full antisymmetric sine kernel, zero by the two first harmonics. This argument does not replace a general single-wall ordered integral by a real number. After extending by zero to the circle the causal sine primitive of $\lambda'$ vanishes off the arc and is Dirichlet at its endpoints. Atoms can change the derivative at the ends but not the value there. By the interval inequality in Lemma 2, $A(\lambda')<0$ unless $\lambda'=0$.

For all the stated lengths set
\[
 C=\frac{X-m c_h}{2(s_h-hc_h)},\quad
 a_0+a_1=m-2hC,\quad a_1-a_0=Y/s_h,\qquad
 \lambda_0=C\,dx+a_0\delta_{-h}+a_1\delta_h .
\]
Here $s_h-hc_h$ is positive by its derivative $h\sin h$ and value at zero. These three moments agree with the given ones. The symmetric kernel maps $\lambda_0$ to
\[
 C+\left(\tfrac12s_h m-(c_h+h s_h)C\right)\cos x
 -\tfrac12\cot h\,Y\sin x .
\]
Define
\[
 U_3=\Re\left(C\bar m+
   \left(\tfrac12 s_h m-(c_h+h s_h)C\right)\bar X\right)
       -\tfrac12\cot h\,|Y|^2 .
\]
This is $A(\lambda_0)$. The cross term with $\lambda'$ vanishes as before, now using all three moments. With both first harmonics and the mean zero, Lemma 2 gives $A(\lambda')<0$ unless $\lambda'=0$, on any such arc. Thus in either construction the deficit is precisely $-A(\lambda')$. For $h\ne\pi/2$ the expressions also give
\[
 U_3=U_2-\frac{c_h}{2(s_h-hc_h)}\left|m-\frac{X}{c_h}\right|^2 ,
\]
where $U_2$ here denotes its algebraic formula. Thus dropping the extra term is not justified for a long arc. At $h=\pi/2$ the three-moment formula itself remains regular.

# Lemma 6. Assembly including mixed tests

## statement
Take a cut at the south B pole. Use in order the lower free-axis block, A, the upper free-axis block and B. For each test let $d_i$ be the two-vector of integrals of $(\cos\theta,\sin\theta)$ in block i, with its sign built into the original pushforward in Part I. For a free block retain its atomic measure. Then
\[
 \mathcal B(f_1,f_1)=\sum_i A_i+
     \Re\sum_{i<j}\det(d_i,\bar d_j).
\]
Each $A_i$ is the same symmetric interval form on its block, including all distinct pairs of atoms in a gap. Replacing either or both wall terms by admissible bounds from Lemma 5 gives a Hermitian upper form. Its matrix minus the actual mixed matrix of $\mathcal B$ is positive semidefinite for every finite family of tests.

## proof

The ordered form is real on the diagonal for the full first-moment-free measure. Its within-block terms have real parts $A_i$ by symmetrization. The ordered cross terms are the displayed determinants, from $\sin(\theta-\eta)=\cos\eta\sin\theta-\sin\eta\cos\theta$. Endpoints have zero wall mass. In a gap the angle order is the actual order of the atoms. In particular with no gap atoms the wall vectors are opposite, so the cross term has real part zero. With one atom of vector d on the lower gap the cross term is $\Re\det(d,d_A^{\,\mathrm{conj}})$, and for the upper gap it is $\Re\det(d_A,\bar d)$, where $d_A^{\,\mathrm{conj}}=\bar d_A$. These follow by adding the vectors to zero. No gap term has been suppressed for sources in the fluid.

Every vector, moment and interpolant is linear in the test. Polarize the diagonal identity over the complex field with first slot linear. For a combination of any finite list, the matrix deficit on that coefficient vector is the sum over the replaced walls of $-A(\lambda')$. It vanishes exactly when the corresponding wall measures of that combination equal the indicated interpolants on each replaced wall. In particular with two short intervals and both two-moment bounds, equality requires both wall measures zero since the actual wall measures have no atoms. With three-moment bounds an atomless measure must be a constant density in the angular coordinate for equality on that interval. These are exact equality tests, without asserting that finite lists are automatically independent. The construction uses the full mixed volume matrix from Part I. In general the mixed entries need not vanish.

# Lemma 7. Physical normalizations

## statement
At real axial coordinates t away from wall poles, let $G_t=e^{ik r_t}/r_t$. On any wall use $q_D$ in its true physical orientation, and introduce a pair of linear functionals of an axial test f by
\[
 P_D[f]=\tfrac12\int_{\Gamma_D^{\rm mer}} \rho q_D f\,dl,\qquad
 V_D[f]=\tfrac12\int_{\Gamma_D^{\rm mer}} \rho \bar q_D f\,dl .
\]
For $G_t$ these are exactly the two single layers in the theorem. For p they equal $-f_{\rm far}(-1)$ and $-\overline{f_{\rm far}(1)}$ respectively, writing $f_{\rm far}$ for the common scattered amplitude. One has the stated formula for Z, the optical identity, and the following values on the axis:
\[
 P_D(t)=
 \begin{cases}
  e^{ikt} &t\in I_D,\\
  e^{ikt}-U_D(0,t)&t\notin\overline{I_D}.
 \end{cases}
\]
For $t\in I_B\setminus\overline{I_A}$ one has $P_A=P_B-u(0,t)$ and $V_A=V_B-\bar u(0,t)$.

## proof

The extension by zero of the physical total to the material has source $q_D\,dS_D$ for $\Delta+k^2$, by the outward material convention. Subtract p and use outgoing uniqueness for the whole-space problem with the fundamental solution of source minus a delta. This gives $U_D^0=p-S_D^+q_D$ and
\[
 4\pi f_{\rm far}(\omega)=-\int_{\Gamma_D}e^{-ik\omega\cdot y}q_D(y)\,dS_y .
\]
Both evaluations follow by $dS=2\pi\rho\,dl$ after integration in azimuth. For a conjugate test the pair is $(\bar V_D[f],\bar P_D[f])$. In taking the two first moments of the wall measure in Part I, let $\sigma_B=1,\sigma_A=-1$. Then
\[
 \left(\int e^{i\theta}d\mu^D_f,\int e^{-i\theta}d\mu^D_f\right)
   =2\sigma_D
 \begin{cases}
 (P_D[f],V_D[f]) &\varepsilon=1,\\
 (V_D[f],P_D[f]) &\varepsilon=-1.
 \end{cases}
\]
The center of the actual angle interval in Part I is $\varepsilon\beta_D+\arg\sigma_D$ modulo $2\pi$. This handles the inner sign independently of conjugation.

Indeed $P_D-\overline{V_D}$ pairs the density $q_D$ with twice i times the sine part of the outgoing kernel. The elementary spherical average $\int e^{ik\omega\cdot y}d\omega=4\pi\sin(k|y|)/(k|y|)$ gives on the axis
\[
 P_D(t)-\overline{V_D(t)}
 =-\frac{ik}{2\pi}\int_{\mathbb S^2}f_{\rm far}(\omega)e^{ik\omega_z t}\,d\omega
 =-ik\int_{-1}^1 f_{\rm far}(\mu)e^{ik\mu t}\,d\mu .
\]
This entire function Z is common to the two bodies. The formula also yields the asserted free-axis relation for V. Here V is not the total or layer for a reversed incident plane.

For completeness $\Im\int_{\Gamma_D}\bar q_D p=4\pi\Im f_{\rm far}(1)$ by the far formula. Substitution of the continuous single layer for p on the wall, followed by the same sine-kernel computation with the conjugate density, shows this equals $k\int_{\mathbb S^2}|f_{\rm far}|^2$. The cosine part is real by symmetry. The amplitude is not identically zero by Rellich and the nonvanishing incident trace. Plancherel on the line thus gives
\[
 \int_{\mathbb R}|Z|^2=2\pi k\int_{-1}^1|f_{\rm far}|^2=4\pi\Im f_{\rm far}(1)>0 .
\]
Changing the incident field to a plane plus a nonzero smooth Herglotz correction changes the interior value of $P_D$ to that entire corrected incident field on D. The plane-specific optical and material-axis tests below cannot be applied to that experiment as they stand.

# Lemma 8. The aperture test

## statement
For short walls the strict tests in the last theorem hold. They give an open disk, half-plane or exterior of a closed disk in the ratio plane according to the sign of c.

## proof

For the test p or any of the nonsingular point sources in the statement, the two walls have common P,V by Lemma 7. For p both signs may be changed simultaneously in a quadratic expression. The wall measure is atomless and nonzero on each open arc. In the coordinate centered at the wall midpoint one has
\[
 X_D=e^{-i\beta_D}P+e^{i\beta_D}V,\qquad
 Y_D=\varepsilon (e^{-i\beta_D}P-e^{i\beta_D}V)/i .
\]
Here use the actual functionals for p before the common sign change. The signs $\sigma_D$ have canceled with the angle shift at the center. For the short wall the two-moment upper bound is
\[
 U_2=-\cot\ell_D (|P|^2+|V|^2)
       +2\csc\ell_D\,\Re(e^{-2i\beta_D}P\bar V).
\]
By the strict endpoint-interpolation bound on each such wall and the absence of gap atoms, their sum is strictly above the zero value of $\mathcal B$. This proves the asserted strict inequality without dropping any nonzero real cross term.

The angle order in Lemma 3 gives $2(\beta_B-\beta_A)=\varepsilon(g_+-g_-)$ modulo $2\pi$. Thus
\[
 c=\frac{\sin(\ell_A+\ell_B)}{\sin\ell_A\sin\ell_B},\qquad
 |\alpha|^2-c^2=
 \frac{2\{\cos(g_+-g_-)-\cos(\ell_A+\ell_B)\}}{\sin\ell_A\sin\ell_B}
 =\frac{4\sin g_+\sin g_-}{\sin\ell_A\sin\ell_B}>0.
\]
If $P\ne0$, put $r=V/P$. For $c>0$ the inequality is
$|r-\alpha/c|<\sqrt\Delta/c$.
For $c=0$ it is $\Re(\bar\alpha r)>0$, and for $c<0$ it is $|r-\alpha/c|>\sqrt\Delta/|c|$. If $P=0$, the unscaled inequality permits it only for $c<0$ with $V\ne0$. In particular $c\ge0$ (equivalently total span at most $\pi$ for the two short arcs) excludes zero backscatter. At equality of total span and $\pi$ the strict forward-backward condition is $\Re(\alpha f_{\rm far}(-1)f_{\rm far}(1))>0$. For positive c the scalar bound follows by comparing with $2|\alpha|\,|P||V|$ and solving the resulting quadratic, using $\Im f_{\rm far}(1)>0$.

For a wall of length at least $\pi$, Lemma 5 instead uses the actual extra moment $m=\int\rho |q_D|f\,dl$. In particular for a point test this is exactly twice the outgoing single layer of $|q_D|$ on the axis. It is real-analytic as a function of t on each interval away from the poles, by interior analyticity of the layer on either side. Neither the plane data on the inside nor the sine correction identifies this moment with a free scalar parameter. It must be retained.

# Theorem. Necessary physical tests at the axial doublet

## statement
Assume the structural shell hypotheses of the preceding whole-boundary theorem and a physical match as follows. Fixed $k>0$, $d=e_z$, $p=e^{ikz}$ of coefficient one. The bounded connected smooth sound-soft materials have connected embedded one-sided full walls, connected own exteriors, $\overline A\subset B$, and meet their common axis in their open materials. The Dirichlet totals for that same plane have three-dimensional Sommerfeld outgoing scattered waves with equal complete complex amplitudes f in $e^{ikr}/r$ units, $f=F/(4\pi)$, a function of $\mu=\hat x\cdot d$. The shell field u is the restriction of the inner total. Let $\ell_D,\beta_D$ be the span and midpoint of a continuous phase of the original material pressure $q_D$ along its full wall meridian. Write $I_D$ for its open axial material interval. Define $P_D=S_D^+q_D$, $V_D=S_D^+\bar q_D$ evaluated on the axis, with single-layer kernel $e^{ikr}/(4\pi r)$.

Then $P_D-\bar V_D=Z=-ik\int_{-1}^1 f(\mu)e^{ik\mu t}\,d\mu$ and $\int_\mathbb R |Z|^2=4\pi\Im f(1)$. For $\ell_A,\ell_B<\pi$, put
\[
 \alpha=\sum_{D=A,B}e^{-2i\beta_D}/\sin\ell_D,\quad
 c=\sum_{D=A,B}\cot\ell_D,\qquad \Delta=|\alpha|^2-c^2>0 .
\]
One has the strict test
\[
 2\Re(\alpha P\bar V)>c(|P|^2+|V|^2)
\]
for $(P,V)=(f(-1),\overline{f(1)})$ and $(P,V)=(P_B(t),V_B(t))$ whenever $t\in I_A$ or $t\notin\overline{I_B}$. On $I_A$, $P_B=e^{ikt}$ and $V_B/P_B=e^{-2ikt}-e^{-ikt}\bar Z$. In particular for $c\ge0$ set $r_0=c/(|\alpha|+\sqrt{\Delta})$. Then $|f(-1)|/|f(1)|>r_0$, also $<1/r_0$ if $c>0$. With $b(t)=r_0-\cos(2kt+\arg\alpha)$ one has
\[
  2\pi\Im f(1)>\int_{I_A} b(t)_+^2\,dt,\qquad
  \int b\,d\sigma < \sqrt{2\pi\Im f(1)}
 \left(\iint\frac{\sin(2k(t-s))}{\pi(t-s)}\,d\sigma(t)d\sigma(s)\right)^{1/2}
\]
for every finite nonzero positive measure carried by $I_A$. If $c>0$ one also has the strict integrated squared distance test to the disk of center $\alpha/c$ and radius $\sqrt\Delta/c$ specified in the proof.

For all wall spans, including a wall of length at least $\pi$, the polarized arc bounds of the proof give positive semidefinite tests on finite sets of sources and planes, with exact remainder and equality criterion. They retain the free-axis atoms when present. These are necessary conditions only.

## proof

Lemmas 5–8 prove the tests apart from the integrated and simultaneous bounds. Write $f=f_{\rm far}$. On $I_A$ we have $r=e^{-2ikt}-e^{-ikt}\bar Z$. If $c>0$ and $\mathcal C$ is the open disk of Lemma 8, this implies
\[
 \int_{I_A}\operatorname{dist}(e^{-2ikt},\mathcal C)^2\,dt
 \le\int_{I_A}|Z|^2\,dt<4\pi\Im f(1).
\]
Strictness follows because Z is a nonzero entire function and the interval is bounded.

For $c\ge0$ let $\alpha=|\alpha|e^{i\psi}$. The disk has leftmost rotated coordinate $r_0$ and the limiting half-plane has left edge zero, so
$\Re(e^{-i\psi}r)>r_0$ in both cases. Hence the real function
\[
 H_0(t)=-\Re\big(e^{-i\psi}e^{-ikt}\overline{Z(t)}\big)
\]
is strictly greater than $b(t)=r_0-\cos(2kt+\psi)$ on $I_A$. Using transform $\widehat h(\xi)=\int e^{-i\xi t}h(t)\,dt$, the function inside the real part has frequency support in $[-2k,0]$. As an $L^2$ function it is orthogonal to its conjugate. Thus $H_0$ has spectrum in $[-2k,2k]$ and
$\|H_0\|_2^2=\tfrac12\|Z\|_2^2=2\pi\Im f(1)$.
This gives the strict positive-part integral bound, using strictness where $b>0$, or the nonzero norm if the positive part vanishes. For any positive measure as in the assertion,
\[
 \int b\,d\sigma <\int H_0\,d\sigma
 \le \|H_0\|_2\left(\frac1{2\pi}\int_{-2k}^{2k}|\widehat\sigma(\xi)|^2\,d\xi\right)^{1/2}.
\]
This uses Fourier inversion on a finite band, valid pointwise for the continuous representative and integrable against a finite measure. The last factor equals the square root in the theorem by Fubini, with diagonal value $2k/\pi$ for the kernel. This includes simultaneous point samples. The separate finite mixed matrix assertion, also for sources on the two free intervals, follows from Lemma 6 and Part I. The plane and the point waves are tests of the same physical pair, not additional incident data.


# A mixed inequality without a singular coefficient at a semicircle

The final theorem uses the assumptions and notation of Parts I–II above. In this part all sources are in the inner axial interval. The differentiation is in the test-source variable. It will annihilate one material moment only. We never differentiate a radiating total as though it were the plane.

# Lemma 9. Sign of the normalized two-column determinant

## statement
With $a,C,F,D$ as in the last theorem,
\[
 |F|^2-C^2=aD .
\]
For any nonsingular axial shell test g, its pair $(P,V)$ is the same on both walls. Put
\[
 N(g,g)=2\Re(FP\bar V)-C(|P|^2+|V|^2)
\]
and polarize with first argument linear. For $a\ne0$ set $M_0=N/a-\mathcal B$. With $h=h_t$ in the last theorem, $N(h,h)=H(t)>0$. On the two columns $h,g$,
\[
 a\det M_0[h,g]\ge0
\]
with strict inequality when the two full wall measures are independent.

## proof

The first identity follows by expanding and using $2(\beta_B-\beta_A)=\varepsilon(g_+-g_-)$ modulo $2\pi$ and $\ell_A+\ell_B+g_++g_-=2\pi$. In fact
$D=2\{\cos(g_+-g_-)-\cos(\ell_A+\ell_B)\}$. The common-moment fact is Lemma 1 with the sign and orientation in Lemma 7. On such tests there is no gap atom, and the real part of the block cross term vanishes. For $a\ne0$ the algebraic sum of the two endpoint expressions $U_2$ equals $N/a$, by the centered calculation of Lemma 8. For h the moment pair is $(1,b)$ by Lemma 7, and $\mathcal B(h,h)=0$.

If $a>0$ both walls are short. Lemma 5 gives $M_0\ge0$, with equality only for zero measures on both walls because the actual measures have no atoms. This gives $H(t)>0$ and the positive determinant for independent columns. If $a<0$ one wall is long and the other short. Then $C<0$ and $|F|<-C$ by the identity. Consequently N is positive definite in the two moments and $H(t)>0$ again. On the long wall of half-length l the difference of the symmetric interval form and its algebraic endpoint expression is
\[
 A-U_2=\frac{-\cos l}{2(\sin l-l\cos l)}
             |m-X/\cos l|^2-(U_3-A).
\]
The coefficient is positive. On the kernel of the single linear functional in that square the interpolant of Lemma 5 has zero constant density. Hence there $U_2-A\ge0$, and equality for an atomless measure requires it to be zero. The short companion has that property everywhere. Thus on the two-column span $M_0$ has a strictly positive direction if the measures are independent, by taking a nonzero combination killing the long-wall functional. Since $M_0(h,h)=H/a<0$, its determinant is negative in that case. For proportional full measures the determinant is zero since all entries are measure forms. Here the zeroth moment has been eliminated from a sign test, not identified.

# Lemma 10. Removing the apparent pole

## statement
Inequality (15) with its equality assertion holds for all spans, including $a=0$.

## proof

First let $a\ne0$. Use $h,w=g-P h$ as columns. The new moment pair of w is $(0,j)$ with $j=V-bP$, and $\mathcal B(w,h)=\tau$. Then
\[
 N(w,h)=\overline{(F-Cb)}j,\qquad N(w,w)=-C|j|^2,\qquad
 |F-Cb|^2=aD-CH .
\]
Expansion gives
\[
 a\det M_0[h,w]
 =-H\mathcal B(w,w)-D|j|^2+
   2\Re(\overline{(F-Cb)}j\bar\tau)-a|\tau|^2.
\]
Completing the square yields (15) by Lemma 9. If the measures are dependent, the first coordinate of the moment pair of h being one forces the w measure to be zero. Conversely a zero w measure forces equality, and is equivalent to the two zero wall traces by Part I.

Now let one span be $\pi$, label that wall L and the short wall S, and set $\eta=e^{-2i\beta_L}$, $s_0=\sin\ell_S>0$. Here
\[
 F=s_0\eta,\quad C=-s_0,\quad
 N(g,g)=s_0|V+\eta P|^2,\quad H=s_0|b+\eta|^2 .
\]
On any test with $V+\eta P=0$, the centered cosine moment on L is zero. Lemma 5 then gives $U_{3L}=0$ with no constant density. On S its short bound is exactly
\[
 -2\{\cos\ell_S+\cos(2\beta_L-2\beta_S)\}|P|^2/s_0
   =-D |P|^2/s_0 .
\]
It follows that $\mathcal B(g,g)\le-D|P|^2/s_0$ on this kernel, with equality only when both measures vanish. In particular h cannot belong to it, by its null value and $P[h]=1$, so $H>0$. Apply this inequality to
\[
 g_0=w-\lambda h,\qquad \lambda=j/(b+\eta).
\]
Its first coordinate is $-\lambda$. We obtain
\[
 -\mathcal B(w,w)\ge D|j|^2/H-2\Re(\bar\lambda\tau).
\]
This is exactly (15) since $F-Cb=s_0(\eta+b)$ and $|F-Cb|^2=-CH$. A vanishing measure of $g_0$ implies $\lambda=0$ and hence zero w measure. Conversely zero w measure gives equality. This treats the critical angle directly.

# Theorem. All-span mixed estimate and pure axial derivative obstruction

## statement
Assume exactly the shell structure and physical match of Parts I and II. Write
\[
 a=\sin\ell_A\sin\ell_B,\quad C=\sin(\ell_A+\ell_B),\quad
 F=e^{-2i\beta_A}\sin\ell_B+e^{-2i\beta_B}\sin\ell_A,\quad
 D=4\sin g_+\sin g_->0 .
\]
Here F is a scalar angular coefficient, unrelated to any far-field normalization. For $t\in I_A$ put
\[
 h_t=e^{-ikt}G_t,\quad b(t)=e^{-2ikt}-e^{-ikt}\overline{Z(t)},\qquad
 H(t)=2\Re(F\bar b)-C(1+|b|^2).
\]
For any smooth axial shell Helmholtz test g put $P=P_B[g]$, $V=V_B[g]$ as in Lemma 7 and $\tau=\mathcal B(g,h_t)$. Then $H(t)>0$, and with $w=g-P h_t$,
\[
 -\mathcal B(w,w)\ \ge\
 \frac{C}{D}|\tau|^2+\frac{D}{H(t)}
 \left|V-bP-\frac{F-Cb}{D}\tau\right|^2,                      \tag{15}
\]
with equality exactly for w of zero trace on both walls. In particular this is a joint Hermitian test on every finite family, requiring no zeroth moment and valid even at a wall span of $\pi$.

Put $r=r_t$, $\zeta=(z-t)/r$ and use the following real quantities from the physical shell:
\[
 L=\int_M \rho s\,\zeta/r^4,\qquad
 I=\int_M \rho s\left\{r^{-6}+ k^2(1+\zeta)(1-4\zeta)r^{-4}\right\}.
\]
At every such t one necessarily has
\[
 4I > \frac{36 k^2 C}{D} L^2+
 \frac{D}{H(t)}\left|b'(t)+\frac{6ikL}{D}(F-Cb(t))\right|^2 .       \tag{16}
\]
If $C>0$ one also necessarily has
\[
 \int_{I_A}\left(2k-2\sqrt{I(t)/C}\right)_+^2\,dt
       <16\pi k^2\Im f(1).
\]
The derivative b' and norm bound here use precisely the one incident unit plane. This theorem gives necessary tests only.

## proof

Lemmas 9 and 10 prove the first assertions. All quantities in (15) depending on g inside moduli are linear in that test. Polarization thus retains the full Hermitian inequality on any finite list. Fix $t\in I_A$ and take
\[
 g=\partial_t h_t
   =h_t\{\zeta/r-ik(1+\zeta)\}.
\]
This is smooth on the closed shell with positive distance to the source. Differentiation under the wall integrals is legitimate locally in t. The physical moment of $h_t$ is identically one on this open interval, so $P[g]=0,\ V[g]=b'$ and $w=g$. The bracket has nonzero imaginary part on the positive-radius walls. Thus the inequality is strict.

Here are the volume entries. Write
$\mathcal L_4=\partial_{\rho\rho}+2\rho^{-1}\partial_\rho+\partial_{zz}$.
This is used only in the product identity
$\Delta_2(\rho T)=\rho\mathcal L_4 T$.
By two integrations by parts using the zero first jet of s on the whole boundary,
\[
 \mathcal B(g,h_t)=-2\int_M \rho s\,\mathcal L_4(g\bar h_t),\qquad
 \mathcal B(g,g)=-2\int_M \rho s\,\mathcal L_4(|g|^2).
\]
For $r^\gamma v(\zeta)$ the expression after applying $\mathcal L_4$ is
$r^{\gamma-2}\{\gamma(\gamma+2)v+(1-\zeta^2)v''-3\zeta v'\}$ by direct differentiation. For
$g\bar h_t=\zeta/r^3-ik(1+\zeta)/r^2$
this gives $3ik\zeta/r^4$. For
$|g|^2=\zeta^2/r^4+k^2(1+\zeta)^2/r^2$
it gives $2/r^6+2k^2(1+\zeta)(1-4\zeta)/r^4$.
Consequently $\tau=-6ikL$ and $\mathcal B(g,g)=-4I$. This proves (16).

For $C>0$ both walls are short. The original two-moment estimate on g alone is strict and gives $4I>(C/a)|b'|^2\ge C|b'|^2$. This yields the necessary pointwise bound $|b'|<2\sqrt{I/C}$. Since $b=e^{-2ikt}-e^{-ikt}\bar Z$, the positive part in the final integral is bounded by the modulus of the derivative of $e^{-ikt}\bar Z$. That function has spectrum in $[-2k,0]$ and nonzero finite norm by Part II. The squared norm of its derivative is strictly below $4k^2\|Z\|_2^2$ since the endpoints have zero Lebesgue measure. This proves the last strict estimate. No assertion is made that the kernel defining I has one sign. The physical derivative step changes if an extra entire axial illumination changes $e^{-ikt}P_B(t)$ inside the material.


# A positive margin for the outgoing trace relation

The boundary angle input on the open pieces is made explicit in the last theorem. The new point at the poles is a bound in area coordinate, which will be used for very weak boundary norms. No smoothness of the inverse arclength parametrization by angle at a pole is needed.

# Lemma 11. The collar at a pole

## statement
The collar and wall-area assertions of the last theorem hold.

## proof

Work in a thin shell collar of either whole wall, with d the inward distance, and write $|u|=d\,r$ with smooth $r>0$ by normal division and nonvanishing pressure. The collar may be chosen disjoint from the zero ring and the other wall, with $|\nabla d|=1$. The functions d and r are smooth and even in signed radius near an axis point of this collar. By the phase equation in this zero-free open collar at $x>0$,
\[
 \nabla s/(x |u|^2)=J\nabla\Theta,\qquad
 \mathcal L s=0,\qquad
 \mathcal L=\Delta_2-\left(x^{-1}e_x+2d^{-1}\nabla d+2\nabla\log r\right)\cdot\nabla .
\]
Here the divergence of a rotated phase gradient is zero locally. The first identity uses the orientation of Part I.

The stream is smooth and even across the free axis, by $s_x=x\Im(\overline{U_*}\partial_zU_*)$ and its zero value there. It vanishes to second order there. At a wall its gradient is $O(xd^2)$ by factoring d from both components. In particular s vanishes to third order in d. Near a pole $(x,d)$ are smooth independent coordinates after signed reflection since $|d_z|=1$ at the pole. The two vanishing orders give a smooth quotient by $x^2d^3$: first divide by $d^3$, then the even quotient still vanishes at $x=0$ for $d>0$, hence also at the corner. All these statements use one-sided smoothness in d. On the open axis
\[
 (s/x^2)|_{x=0}=\tfrac12 |u|^2\partial_z\theta>0
\]
by the positive sweep from lower to upper. In particular on any fixed sufficiently close parallel surface $d=d_0>0$ the continuous quotient $s/(x^2d_0^3)$ has a positive minimum by compactness.

For an explicit comparison put $l=\log r$ and $\chi=x^2d^3e^{md}$, with constant $m>0$. In the interior,
\[
 \frac{\mathcal L\chi}{\chi}=
 m^2+4m/d+(5/d+3m)d_x/x+(3/d+m)\Delta_2d
          -4l_x/x-2(3/d+m)\nabla l\cdot\nabla d .
\]
All of $d_x/x,l_x/x,\Delta_2d,\nabla l$ are bounded up to the closed collar by smoothness and parity. A sufficiently large fixed m therefore gives $\mathcal L\chi>0$ in its open part. Choose a small positive constant c with $s\ge c\chi$ at $d=d_0$. On the wall and free axis both functions vanish. A negative minimum of $s-c\chi$ would be interior at positive x and d, contradicting $\mathcal L(s-c\chi)<0$ there. This proves a positive lower bound for the smooth quotient including the corners.

Along normal lines into the shell, $\partial_d s=x\,\Im(\overline{U_*}\partial_T U_*)$ with $T=Jn$ extended from the wall by the parallel normal. Dividing by $d^2$ and using $U_*=-dQ+O(d^2)$ gives on the open wall
\[
 \left.s/(x^2d^3)\right|_{d=0}
      =\frac{|Q|^2}{3}\frac{\partial_T\theta}{x}.
\]
This proves the rate assertion. In wall coordinates near a pole the wall height is smooth even in x, and $dl/dx$ in absolute value is smooth even and positive. Thus the area coordinate from that end is a smooth function of $x^2$ with positive first derivative. Smooth even functions of x are smooth as one-sided functions of $x^2$ (by Taylor expansion to every order). With the sign of traversal at the corresponding end, the angle is a smooth function of area coordinate with strictly positive derivative everywhere. In particular smooth axial wall functions, including $|q_D|$ and its reciprocal, are smooth functions on the closed angle interval. Their $C^1$ norms in this coordinate are bounded by fixed multiples of their wall $C^2$ norms, using evenness to bound a first derivative divided by x near each pole.

# Lemma 12. What the exterior trace relation preserves in the weak norm

## statement
Let $\mathcal Y$ be the closure in $H^{-1}(\mathbb S^1)$ of the wall measures from $\mathcal G$. Each element has smooth B trace density in wall area coordinates after extracting the B block. An element with zero B block is zero.

## proof

We use complex distributions with the usual pairing against smooth test functions. The two wall arcs are separated by positive angular gaps. Each block therefore depends continuously on the full distribution by a smooth cutoff equal to one near that arc and zero near the other. On either closed interval, pairing the pushed measure of a smooth wall trace r against $\psi/|Q|$ recovers $\int x r\psi\,dl$. For a smooth axial wall function $\psi$, the angle version of $\psi/|Q|$ may be extended continuously and piecewise smoothly to a periodic $H^1$ function, interpolating on the complement of the interval. Its $H^1$ norm is bounded by a fixed multiple of the wall $C^2$ norm of $\psi$ by Lemma 11. Thus if a sequence of measures from $\mathcal G$ converges in $H^{-1}$, the corresponding A traces converge as functionals on smooth axial wall functions, with a uniform $C^2$-dual bound. Conversely zero as a distribution of wall traces implies zero angular block, since smooth functions of the angle pull back to smooth axial functions and multiplication by $|Q|$ is smooth. These observations apply to B as well.

We specify the exterior smoothing and injectivity used here. Let $r_j$ be the A traces of a convergent sequence, and $Y_j$ the purely outgoing realizing solutions in the exterior of A. At any exterior point X, Green representation gives
\[
 Y_j(X)=\int_{\partial A} r_j(y)
 \left\{\partial_{\nu_y}\Phi(X,y)
             -\Lambda_A[\Phi(X,\cdot)](y)\right\}\,dS_y,\qquad
 \Phi=e^{ik|X-y|}/(4\pi|X-y|).
\]
Here $\Lambda_A$ is the full scalar outgoing map in the material normal. Its bilinear symmetry follows by the exterior second Green identity and cancellation at infinity for two outgoing fields. We use the standard smooth exterior Dirichlet well-posedness and elliptic regularity for a smooth bounded obstacle with connected exterior. In particular the map from smooth data to normal derivative is continuous in smooth topologies. One justification is to truncate outside a surrounding sphere with the exact outgoing spherical boundary condition. Equivalently, take the space of smooth Helmholtz functions on the closed exterior in the compact smooth topology, with the outgoing restriction imposed by Green representation from Cauchy data on that sphere to its outside. This is a closed subspace: the representation passes to the limit on every compact set beyond the sphere, and its layer potentials are outgoing. Trace on A is a continuous bijection from this Fréchet space to smooth data by the smooth exterior Dirichlet theorem, hence has continuous inverse by the open mapping theorem. This gives the asserted continuity of the normal derivative.

Average the kernel in y about the axis when testing the axial traces. On compact subsets of the exterior, all derivatives in X give smooth kernels with bounded wall $C^2$ norms. Consequently $Y_j$ converges smoothly on such compact sets to a solution Y, including in a full neighborhood of B. This proves the B smoothness assertion. Moreover in a fixed narrow exterior collar there are constants $c,N$ independent of j with
\[
 |Y_j(X)|\le c\,\operatorname{dist}(X,\partial A)^{-N}.
\]
Indeed continuity just proved bounds the $C^2$ norm of the mapped kernel by finitely many data derivatives. Derivatives of $\Phi$ up to any fixed order on the bounded collar satisfy such polynomial bounds, and averaging preserves the bounds. The trace functionals are uniformly bounded on $C^2$.

If the limiting B block is zero, the B traces converge smoothly to zero, since the limit is smooth and vanishes as a distribution. Exterior uniqueness and continuous dependence for B give $Y=0$ in its exterior. Hence $Y=0$ in all of the connected exterior of A by continuation. To recover the limiting A trace it suffices to test any smooth axial $\psi$ there. Choose a smooth compactly supported function W on the closed exterior of A with
\[
 W|_{\partial A}=0,\quad\partial_\nu W=\psi,\quad
 (\Delta_3+k^2)W=O(d_A^{N+1})
\]
near A, with $d_A$ exterior distance to the wall. This only requires a finite normal Taylor polynomial: start with $d_A\psi$, then cancel the coefficients of orders $j=0,\ldots,N$ of the residual successively by coefficients of $d_A^{j+2}$, since the leading normal second derivative has coefficient one. Cut off in the collar, leaving that polynomial unchanged near zero. Green's identity pairs $r_j$ with $\psi$ up to sign by integrating $Y_j(\Delta_3+k^2)W$ on the exterior. Dominated convergence applies by the polynomial bound and the interior convergence to zero. Hence the A trace limit is zero as a functional. The initial observation now gives zero A block, as claimed.

# Lemma 13. Absence of a zero direction on the outgoing trace relation

## statement
Use $\mathcal Z$ for the $H^{-1}$ closure of finite complex measures supported on the two wall arcs with vanishing first harmonics and common $P=0$. (The other common moment V is free.) The form
\[
 Q_t(\xi)=-\mathcal B(\xi,\xi)-\frac C D|\mathcal B(\xi,h_t)|^2
 -\frac D{H(t)}\left|V[\xi]-\frac{F-Cb(t)}D\mathcal B(\xi,h_t)\right|^2   \tag{19}
\]
is continuous and nonnegative there, with continuous dependence in operator norm up to the endpoints of $I_A$. In this formula $\mathcal B$ denotes its angular form, and $h_t$ inside that form denotes its measure. On the closed subspace $\mathcal Y\cap\mathcal Z$ it has no nonzero null vector, including for the endpoint limits in t.

## proof

First moments on each wall are evaluations on smooth cutoffs times first harmonics and hence continuous on these distributions. Their P and V coordinates are given by the inverse of the two-vector relation in Lemma 7. Vanishing of the total first harmonics is exactly equality of the two material moment pairs. The series of Lemma 2 defines a continuous form on the first-harmonic-free $H^{-1}$ space by weighted Cauchy–Schwarz.

The base measures of $h_t$ depend continuously in total variation on t even as t tends to either endpoint of $I_A$: on either wall the density is bounded in modulus by $|Q|$ relative to meridian arclength because $x/r_t\le1$, and convergence holds almost everywhere. They stay atomless, are null by continuity and still have first material moment one and other moment $b(t)$ extended by its continuous formula. We use only these angular limits, not any extra assertion of Green's formula at a pole. In particular $H(t)>0$ holds on the compact closure by the algebraic proof in Lemmas 9 and 10: the short bounds are strict for nonzero atomless measures, the long case uses a definite moment form and the critical case uses the zero cosine kernel argument.

The same two lemmas give (19) nonnegative for every first-harmonic-free two-wall measure $\xi$ with $P=0$, not only those coming from a Helmholtz solution. To spell out the extension, for $a>0$ the difference from the two endpoint expressions is nonnegative in the direction $N/a-\mathcal B$ by Lemma 5. For $a<0$ it is nonnegative on the kernel of the single long-wall functional, with the base direction strictly negative. Thus its two-column determinant with that base is nonpositive: on a two-dimensional span one direction is nonnegative and the base negative, while dependent columns give zero. For $a=0$ the kernel estimate in Lemma 10 applies without a strictness assumption there. These arguments use the symmetric interval kernels on finite measures, allowing endpoint atoms. The completion of the square is the same, with no need for the equality criterion there. Closure now proves nonnegativity on $\mathcal Z$, and continuity of all coefficients with the strictly positive H proves operator norm continuity.

Fix t in this closed interval. Suppose $\xi\in\mathcal Y\cap\mathcal Z$ has $Q_t(\xi)=0$. The polarized form vanishes against *all* of $\mathcal Z$ by nonnegativity on that larger space. In particular test against smooth densities $\nu$ supported compactly inside either open wall interval with both first harmonics zero. Such densities have $P=V=0$ per wall. From (19) with first slot linear it follows that
\[
 \mathcal B(\xi-\lambda h_t,\nu)=0
\]
for one complex scalar $\lambda$ independent of $\nu$ and of the wall: all the terms other than $\mathcal B(\xi,\nu)$ are scalar multiples of $\overline{\mathcal B(\nu,h_t)}$. Put $\xi_0=\xi-\lambda h_t$. The periodic distribution y with Fourier coefficients $m_j(\xi_0)/(2\pi(1-j^2))$ for $j\ne\pm1$ and zero at the two remaining indices satisfies $y''+y=\xi_0$, and pairs with the conjugate of $\nu$ as this form. In particular test with the density $\nu=\psi''+\psi$ for arbitrary smooth $\psi$ compactly supported in either open arc. This density has both first harmonics zero. It follows that $\xi_0$ vanishes as a distribution on both open arcs.

On the B block, $\xi$ has smooth trace by Lemma 12 and the base has smooth trace there as well, even for the limiting t by strict nesting. Both are atomless finite measures there. Hence $\xi_0$ has zero B block, including its endpoints. Its B moment P equals $-\lambda$, so $\lambda=0$. Now $\xi$ itself has zero B block and belongs to $\mathcal Y$. Lemma 12 forces $\xi=0$.

# Theorem. Area regularity and uniform mixed margin for the interior outgoing tests

## statement
Assume the conditional structural and physical hypotheses of Parts I and II, with the following open-piece conclusions of the frozen boundary theorem explicit: the oriented angle has strictly positive arclength derivative in the clockwise direction on each open wall and each open free axis segment. No nonzero arclength derivative at a pole is assumed. Write $x=\rho$ and let d denote inward distance to one of the walls in a sufficiently thin three-dimensional shell collar, used separately on each wall.

Then $s/(x^2d^3)$ extends smoothly and is strictly positive on the closed collar (in signed radial coordinates near the axis). In particular along either open wall in the clockwise direction T, $(\partial_T\theta)/x$ extends to a strictly positive smooth even radial function at each pole. The angle is a smooth regular parameter in the meridian wall area coordinate $\int x\,dl$ including the poles.

For the normalized inequality (15) proved above let $\mathscr D_t(g)$ denote left side minus right side, with $t\in I_A$, $h_t=e^{-ikt}G_t$, $w=g-P[g]h_t$. Let $\mathcal G$ consist of smooth axial shell test solutions whose two traces are also the traces of one Helmholtz solution in the whole exterior of A, smooth up to A, with purely outgoing Sommerfeld condition and no exterior sources. Only the traces need agree with this exterior solution. There exists $\kappa>0$ for the fixed configuration, independent of t and g, such that
\[
 \mathscr D_t(g)\ \ge\ \kappa\,\|\mu_w\|_{H^{-1}(\mathbb S^1)}^2
       \qquad(t\in I_A,\ g\in\mathcal G).
\]
In particular for another constant $\kappa'>0$ the right side can be replaced by $\kappa' |V[g]-b(t)P[g]|^2$. This covers finite outgoing combinations of interior axial sources and their source derivatives, as well as the test p under the matching assumption. In the derivative test (16) the difference of the two sides is at least $\kappa' |b'(t)|^2$. No geometry-independent constant, no similar bound for arbitrary exterior point-source tests, and no resolution of N2 is asserted.

## proof

Lemma 11 proves the pole and collar assertions. On the first-harmonic-free space use the equivalent squared $H^{-1}$ norm
\[
 \|\xi\|_*^2=\frac1{2\pi}\left(|m_0|^2+\sum_{|j|\ge2}
                              \frac{|m_j|^2}{j^2-1}\right).
\]
By the full circle formula $-\mathcal B(\xi,\xi)=\|\xi\|_*^2-|m_0|^2/\pi$. Thus $Q_t$ is this squared norm plus a finite-rank form. It is uniformly coercive on $\mathcal Y\cap\mathcal Z$: otherwise choose unit vectors there with $Q_{t_j}$ tending to zero and pass to a convergent subsequence of the parameters in the closed interval. Operator norm continuity gives the same conclusion for the limiting t. Take a weakly convergent subsequence of the unit vectors in the closed subspace. The finite-rank terms converge on that sequence, and lower semicontinuity of the norm and nonnegativity imply a zero of $Q_t$ at its weak limit. Lemma 13 makes that limit zero. But now all the finite-rank terms tend to zero, leaving the unit squared norm, a contradiction.

For $g\in\mathcal G$ the wall measure of $g-P[g]h_t$ belongs to this intersection: $h_t$ is outgoing with its source inside A and has first coordinate one, and the two-wall moment balance holds. Its value in (19) equals the deficit because $\mathcal B(h_t,h_t)=0$. The equivalent norm bound proves the result, and the estimate for the V moment follows by its continuity. In particular for $g=\partial_t h_t$ the moment V is $b'$ and $P=0$, so the asserted improvement of (16) follows from its proof. All sources and source derivatives inside A give outgoing exterior solutions. Finally the scattered part of the inner physical solution taken with a minus sign has trace p on A and on B under matching, since the inner total also vanishes on B. Thus the plane test belongs to $\mathcal G$ in the specified trace sense. This argument makes no claim that the plane itself is outgoing. All uniformity is for one fixed configuration.


Use AGENTS.md to verify the above proof for the statement.
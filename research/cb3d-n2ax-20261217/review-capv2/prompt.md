Run_id: 20261217T120936Z_e2b5b9219115. Statement: Under the conditional structural and physical hypotheses of Parts I and II of this manuscript, let $f(\mu)$ be the common physical scattered amplitude in $e^{ikr}/r$ units, $R_*=\sup_M\rho$, $C=\sin(\ell_A+\ell_B)$ and $D=4\sin g_+\sin g_-$. For $0\le m<1$ set $\lambda=k\sqrt{1-m^2}$,
\[
 g_m=J_0(\lambda\rho)e^{-ikmz},\quad E(m)=\mathcal B(g_m,g_m),\quad
 T(m)=\mathcal B(g_m,\bar p).
\]
Use the real Bessel functions of the first kind. The following are necessary conditions.

For each $0<L\le k$, writing $m(\lambda)=\sqrt{1-\lambda^2/k^2}$, one has the strictly positive identity
\[
 \int_0^L \frac2L(1-\lambda/L)\, E(m(\lambda))\,d\lambda
       =4\int_M \rho s\,\frac{J_1(L\rho)^2}{\rho^2}>0.              \tag{17}
\]
For $j=+1,-1$ with $f(j)\ne0$, put $T_+=T,\ T_-=\bar T$. For every $0\le m<1$,
\[
 2\Re\left(\frac{\overline{f(jm)}}{\overline{f(j)}} T_j(m)\right)>
 E(m)+\frac{C|T(m)|^2}{D|f(j)|^2}.                               \tag{18}
\]
These statements include long and semicircular walls. In particular a positive or zero right side forbids a vanishing $T$ or $f(jm)$. The squared positive-part lower bounds for both caps must fit strictly in the single optical norm as specified in the proof.

If $\ell_A+\ell_B\le\pi$ then both $f(j)\ne0$ and for $0\le m<1$ with $k^2R_*^2(1-m^2)<8/5$,
\[
 \frac{|f(jm)|}{|f(j)|}>d_*(m),\qquad
 d_*(m)=\frac{1+m}{2(5+m)}
 \left(6-\frac{15}4 k^2R_*^2(1-m^2)\right)_+ .
\]
Consequently
\[
 \big(|f(1)|^2+|f(-1)|^2\big)\int_0^1 d_*(m)^2\,dm
      <\frac{2}{k}\Im f(1).
\]
These are exclusion tests, not a proof of nonexistence for all shapes.. Proof:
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


# Angular tests and the same optical norm

We retain Parts I, II and the mixed proof above. The probe below is the azimuthal average of a plane wave whose propagation direction has axial coordinate $-m$. Its conjugate is used for the opposite sign. The angular variable of the **scattered amplitude** always refers to the original unit plane, never to illumination by the probe.

# Lemma 11. A transverse average with an exact positive kernel

## statement
With the notation of the last theorem put $y=\lambda\rho$ and use $J_1(y)/y=1/2$ at zero. Then
\[
 \begin{split}
 E(m)&=4\lambda^2\int_M \rho s
   \left(J_0(y)^2-J_1(y)^2+J_0(y)J_1(y)/y\right),\\
 T(m)&=2\lambda^2\int_M\rho s\,e^{ik(1-m)z}
       \left(\frac{2}{1+m}J_0(y)+J_1(y)/y\right).
 \end{split}
\]
Identity (17) holds. The tests have $P[g_m]=-f(m),\ V[g_m]=-\overline{f(-m)}$.

## proof

The elementary angular integral for $J_0(y)$ is the mean of $\exp(iy\cos\varphi)$ over one revolution. This follows by the exponential series and the even cosine moments $\binom{2n}{n}4^{-n}$. Thus the asserted test is a regular axial Helmholtz solution. Lemma 7's far-field formula averaged at axial coordinate m gives P, and conjugation gives V. Equivalently the regular parts of the axial point tests generate these functions in limits: the spherical integral gives
\[
 (G_t-\bar G_t)/(2i)=\frac{k}{2}\int_{-1}^1
      J_0(k\rho\sqrt{1-\mu^2}) e^{ik\mu(z-t)}\,d\mu .
\]
For example, taking derivatives of order n at a fixed allowed $t_0$ by finite differences gives the integrands weighted by all polynomials in $\mu$ times $e^{-ik\mu t_0}$. By polynomial approximation on the real interval one can restore the compensating phase and approximate continuous approximate identities about $\mu=-m$ there. The convergence on a compact shell is uniform with any prescribed finite number of spatial derivatives by uniform continuity of the corresponding integrands, first approximating each fixed weight to arbitrarily small error. No point evaluation at a wall pole is needed.

Use $J_0'=-J_1$, $J_1'=J_0-J_1/y$, also immediate from the series. The same product rule as in the preceding theorem gives $E=-2\int_M \rho s\mathcal L_4(J_0^2)$ and $T=-2\int_M \rho s\mathcal L_4(J_0 e^{ik(1-m)z})$. Differentiation and $\lambda^2+k^2(1-m)^2=2k^2(1-m)$ give the stated expressions.

To average, first use a uniform transverse disk of radius q. For $q>0$,
\[
 \int_0^q (2\lambda/q^2)J_0(\lambda\rho)^2\,d\lambda
    =J_0(q\rho)^2+J_1(q\rho)^2
\]
by differentiation in q after multiplication by $q^2$. Now take the uniform mean in q from 0 to L. The resulting density for $\lambda$ is $2(1-\lambda/L)/L$ by integrating $2\lambda/(Lq^2)$ from $\lambda$ to L. For the averaged square K, the derivative identity $(J_0^2+J_1^2)'=-2J_1^2/y$ gives
\[
 \rho^2 K'(\rho)=-\frac2L\int_0^{L\rho}J_1(v)^2\,dv,\qquad
 \mathcal L_4 K=-2J_1(L\rho)^2/\rho^2 .
\]
All averages commute with differentiation on the bounded meridian by smoothness, with the limiting values supplied by the even series. This proves (17). The right side is strictly positive since s has strict sign after orientation, the positive-radius meridian is open and nonempty, and the zeros of the nontrivial analytic function $J_1$ are isolated.

# Theorem. A two-cap obstruction for the single physical amplitude

## statement
Under the conditional structural and physical hypotheses of Parts I and II of this manuscript, let $f(\mu)$ be the common physical scattered amplitude in $e^{ikr}/r$ units, $R_*=\sup_M\rho$, $C=\sin(\ell_A+\ell_B)$ and $D=4\sin g_+\sin g_-$. For $0\le m<1$ set $\lambda=k\sqrt{1-m^2}$,
\[
 g_m=J_0(\lambda\rho)e^{-ikmz},\quad E(m)=\mathcal B(g_m,g_m),\quad
 T(m)=\mathcal B(g_m,\bar p).
\]
Use the real Bessel functions of the first kind. The following are necessary conditions.

For each $0<L\le k$, writing $m(\lambda)=\sqrt{1-\lambda^2/k^2}$, one has the strictly positive identity
\[
 \int_0^L \frac2L(1-\lambda/L)\, E(m(\lambda))\,d\lambda
       =4\int_M \rho s\,\frac{J_1(L\rho)^2}{\rho^2}>0.              \tag{17}
\]
For $j=+1,-1$ with $f(j)\ne0$, put $T_+=T,\ T_-=\bar T$. For every $0\le m<1$,
\[
 2\Re\left(\frac{\overline{f(jm)}}{\overline{f(j)}} T_j(m)\right)>
 E(m)+\frac{C|T(m)|^2}{D|f(j)|^2}.                               \tag{18}
\]
These statements include long and semicircular walls. In particular a positive or zero right side forbids a vanishing $T$ or $f(jm)$. The squared positive-part lower bounds for both caps must fit strictly in the single optical norm as specified in the proof.

If $\ell_A+\ell_B\le\pi$ then both $f(j)\ne0$ and for $0\le m<1$ with $k^2R_*^2(1-m^2)<8/5$,
\[
 \frac{|f(jm)|}{|f(j)|}>d_*(m),\qquad
 d_*(m)=\frac{1+m}{2(5+m)}
 \left(6-\frac{15}4 k^2R_*^2(1-m^2)\right)_+ .
\]
Consequently
\[
 \big(|f(1)|^2+|f(-1)|^2\big)\int_0^1 d_*(m)^2\,dm
      <\frac{2}{k}\Im f(1).
\]
These are exclusion tests, not a proof of nonexistence for all shapes.

## proof

In the proofs of Lemmas 9 and 10 the only properties needed of the base column h are absence of atoms, the moment normalization $P[h]=1$, and its null value. Indeed read b as $V[h]$ throughout those proofs. The strict positivity of H on a short pair follows from nonzero measure, on a long pair from definite N, and at a semicircle from the same kernel argument. Thus (15) applies with any such h. Take $r_+=\bar p$, $r_-=p$ so $P[r_j]=-f(j)$. For nonzero $f(j)$ choose $h=-r_j/f(j)$ and $g=g_m$ for j positive or $g=\bar g_m$ for j negative. Then
\[
 P[g]=-f(jm),\qquad \tau=-T_j/\overline{f(j)},\qquad
 \mathcal B(g,g)=E(m).
\]
The modulus of g is not constant on the walls: the radius varies from zero through a nontrivial interval and $\lambda>0$. Thus g cannot be proportional in measure to h. Expanding the left side of (15) and dropping only its last nonnegative term gives precisely the strict inequality (18). In particular if $T=0$ the right side must be strictly negative.

For clarity define $D_j(m)=0$ if $f(j)=0$ or $T(m)=0$, and otherwise
\[
 D_j(m)=\frac{|f(j)|}{2|T(m)|}
        \left(E(m)+\frac{C|T(m)|^2}{D|f(j)|^2}\right)_+.
\]
Then $|f(jm)|\ge D_j(m)$, strictly when the latter is positive. Hence
\[
 \int_0^1 (D_+^2+D_-^2)\,dm < \frac2k\Im f(1).
\]
Indeed if the right-bound functions vanish almost everywhere, the strict inequality follows from nonzero optical norm, and otherwise from strictness on a positive-measure set. Here $f(1)\ne0$ by Lemma 7. In particular an arbitrarily assigned pair of angular functions cannot simply have separate norm budgets.

If $\ell_A+\ell_B\le\pi$ both walls are short, $C\ge0$, and the backward amplitude is also nonzero by Part II. For $0\le y^2\le 8/5$ the alternating Bessel series give
\[
 1-y^2/4\le J_0(y)\le1,\qquad
 1/2-y^2/16\le J_1(y)/y\le1/2
\]
since successive magnitudes decrease. Both lower bounds are positive. The bracket in E is therefore bounded below by
\[
 (1-y^2/4)^2-y^2/4+(1-y^2/4)(1/2-y^2/16)
 \ge 3/2-15y^2/16 .
\]
The modulus of the bracket in T is at most $2/(1+m)+1/2$. Put $S_0=\int_M \rho s>0$. In the open range of the last theorem this gives
\[
 E(m)\ge 4\lambda^2 S_0(3/2-15\lambda^2R_*^2/16)>0,\qquad
 |T(m)|\le \lambda^2 S_0(5+m)/(1+m).
\]
Since $T(m)\ne0$ here, (18) gives
\[
 \frac{|f(jm)|}{|f(j)|}>\frac{E(m)}{2|T(m)|}
 \ge \frac{1+m}{2(5+m)}\left(6-\frac{15}4\lambda^2 R_*^2\right).
\]
In particular the lower bound tends to one at the incident or reflected endpoint as $m$ increases to one. Their interval has positive measure near $m=1$ for any finite radius bound. Integrating the two squared bounds against $dm$ and using Lemma 7 proves the last strict optical test. It stays necessary on replacing $R_*$ by any upper bound. The uniform disk averaging in (17) uses no sign assumption on C. For $C<0$ it is essential to retain the signed term in (18). None of these strict inequalities asserts that the physical energy must violate them.


Use AGENTS.md to verify the above proof for the statement.
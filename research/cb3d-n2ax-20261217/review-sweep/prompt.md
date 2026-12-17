Run_id: 20261217T114811Z_1fffd0b8be5b. Statement: Under all the shell and physical assumptions of the preceding two theorems in this manuscript, use the original inner total $U_A$ for the coefficient-one plane. The following are necessary tests for a one-lower-eigenvalue match. They use only the inner body, its actual field and a choice from a finite list of axial pole pairs recovered from it.

1. The possible outer poles are simple axial zeros of $U_A$ outside $\overline{I_A}$. The two *nearest* exterior zeros bracketing $I_A$ must be the poles. The oriented wall spans, including $\ell_B$, centers modulo $2\pi$, the free gaps and the sign of the stream are determined by inner data. The meridian for the volume matrix is the component of the strict sign set of the inner stream adjacent to the inner wall, as specified in the proof.
2. With two short walls and $\ell_A+\ell_B<\pi$, the restriction of the common band function $Z(t)=-ik\int_{-1}^1 f(\mu)e^{ik\mu t}\,d\mu$ on $I_B$ excluding wall poles must satisfy the moving open disks and the joint complex sampling inequalities below. This includes both free intervals. For any short B, even with a long A, the exact-inner inequality below holds, with no zeroth pressure moment of B.
3. For any finite test family of the first theorem, form $C_B$ by subtracting from $\mathcal B$ all the gap terms, the exact inner symmetric term and the block cross terms, as specified below. If $\ell_B<\pi$, $C_B-U_{2B}$ is nonpositive. If $\ell_B=\pi$, $C_B$ is nonpositive on the kernel of the outer centered cosine moment. For $\ell_B>\pi$, $C_B-U_{2B}$ has positive index at most one, with $U_{2B}$ given by the algebraic two-moment formula. For distinct outgoing point sources in $I_B$ off the wall poles, nonpositivity in the first two tests is strict on nonzero vectors of the indicated subspaces, and in the last case at least $n-1$ eigenvalues are strictly negative for n sources.
4. With either wall strictly longer than $\pi$, for n distinct outgoing point sources in $I_A$, the matrix $\mathcal B-U_{2A}-U_{2B}$ has exactly one positive and $n-1$ negative eigenvalues. The strict pairwise lower bound in the proof holds also for the two planes. These tests eliminate the unknown long-arc zeroth moment from necessary inequalities only. They do not prove impossibility of matching.. Proof:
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


# Part III. Inner data, the moving source and a mixed test for a long wall

We give the formulas used in the final theorem. No new scattering experiment is made. Use the physical pressure, not its oriented replacement, in P and V. We use the assumptions and Lemmas 1–8 above. All references to a wall length in the angle variable denote phase spans. All matrix indices count complex dimensions.

# Lemma 9. Recovery of the scalar inputs

## statement
The pole, orientation and integration-region assertions in item 1 of the final theorem hold. All block cross terms of Lemma 6 and the first moments of the outer wall are determined by inner data for the tests considered there, using the test functions on M and on A and their source coefficients.

## proof

On the two open exterior rays of the inner axial interval the physical inner total is real analytic in the axis variable. It is nonzero sufficiently far out by the unit plane and outgoing decay. It has nonzero one-sided axial derivative at the A poles since there the material normal is axial and the pressure is nonzero. Consequently its axial zeros outside $\overline{I_A}$ form a finite set: there is no accumulation at either inner pole, infinity, or a point of analyticity. At a B pole it must vanish, with nonzero derivative, by equality with the outer total on the common exterior and smoothness through that artificial wall for the inner total. There are no zeros on either open intervening segment by the boundary direction hypothesis. This forces the nearest pair. In particular the process does not search over arbitrary assignments of values for a free-segment source.

The normal at the lower pole of each material is $-e_z$ and at the upper pole is $e_z$, by smooth axial invariance and the material interval. Thus the original B pressure values at both poles are obtained by signed differentiation. On A use its own true pressure. The sign of the nonzero stream near the open inner wall on the fluid side gives $\varepsilon$. Equivalently one can determine the orientation by the nonconstant angular sweep on A. In that orientation the B arc goes from north to south and has length in $(0,2\pi)$, so its two endpoint directions determine its whole angle interval and hence the original center modulo $2\pi$. Use the wall sign on A, and the direction of $-U_*$ on the intervening intervals. This recovers all angles needed in the formulas.

For clarity, one can compute the volume matrix without integrating to an unspecified second surface. In the positive-radius exterior meridian of A the inner current has a global stream. Indeed the positive-radius A wall is a simple crosscut of the right half-plane with two distinct axial endpoints. In a sufficiently large right half-disk the region outside A on that side of the crosscut is a Jordan disk, bounded by the crosscut, parts of the axis and the outer semicircle. This follows by the Jordan curve and Schoenflies theorems, and exhausts the exterior meridian. Each closed curve therefore contracts there. The closed current form has a primitive, normalized to vanish on A as in the shell. The continuation from the shell has the same normalization. Under the hypotheses, M is exactly the component of $\{\varepsilon S_A>0\}$ in this open meridian containing a small inner fluid-side collar of an interior A wall point. Indeed M is connected, has that strict sign everywhere and its relative boundary in this exterior meridian lies on B, where the stream is zero. It is thus open and relatively closed within the indicated sign set. This conditional recovery does not infer zero Dirichlet data from a zero level of a stream.

In the four ordered blocks of Lemma 6 the A measure is known, as are all the atoms on the two open free segments. The total two-vector is zero. Hence the B two-vector is the negative sum of the other three. Its coordinates in the centered axes give $X_B,Y_B$, and all the block cross terms follow by Lemma 6. The volume integration just described uses only the inner field and the test functions. No incoming layer is replaced by a plane.

# Lemma 10. Moving disks and complex sampling

## statement
For $t\in I_B$ away from wall poles set $p_t=e^{ikt}$, $w=0$ on $I_A$ and $w=U_A(0,t)$ on the free intervals. Put $\sigma=0$ on $I_A$, $+1$ below it and $-1$ above it in $I_B$. For a short wall put
\[
 a_D=e^{-2i\beta_D}\csc\ell_D,\quad c_D=\cot\ell_D,\quad
 T_D(P,Z)=2\Re(a_D P(P-Z))-c_D(|P|^2+|P-Z|^2).
\]
Then for a short B one must have
\[
 0<A(\mu^A_{G_t})+T_B(p_t,Z)
       +2\sigma\varepsilon\Im(\bar w(2p_t-Z)).                 \tag{9}
\]
This uses the exact A interval measure with its angle from Part I. For two short walls put $P_A=p_t-w,\ P_B=p_t$ and
\[
 \bar W=\sum_D(c_D\bar P_D-a_D P_D)+i\sigma\varepsilon\bar w,\qquad
 J_0=2\sum_D\{\Re(a_D P_D^2)-c_D|P_D|^2\}
      +4\sigma\varepsilon\Im(\bar w p_t).
\]
Then $-c|Z|^2+2\Re(\bar W Z)+J_0>0$. When $c>0$ the functions
\[
  h=W/c,\qquad R=\sqrt{|W|^2+cJ_0}/c
\]
have strictly positive radicand and
\[
 |Z(t)-h(t)|<R(t),\qquad
 \int_{I_B} (|h|-R)_+^2\,dt < 4\pi\Im f(1).                   \tag{10}
\]
For every finite nonzero complex measure $\lambda$ carried by these admissible t in $I_B$,
\[
 \left|\int h\,d\bar\lambda\right| <
 \int R\,d|\lambda| + \sqrt{4\pi\Im f(1)}
 \left(\iint \frac{\sin k(t-y)}{\pi(t-y)}
                 d\bar\lambda(t)d\lambda(y)\right)^{1/2}.       \tag{11}
\]
Here f denotes the physical scattered amplitude and the diagonal kernel is $k/\pi$.

## proof

Identify a complex scalar z with the real vector $[z]=(\Re z,\Im z)$ and put $E_\varepsilon=\operatorname{diag}(1,\varepsilon)$. For a free source the added vector is $d=-2E_\varepsilon[w]$, using the full atom, and
\[
 \Re d_A=-E_\varepsilon[2P_A-Z].
\]
Indeed before the A sign and the orientation change, the two complex coordinates from the first moments are $P_A+V_A,(P_A-V_A)/i$, and $V_A=\overline{P_A-Z}$. The lower cross term is $\det(d,\Re d_A)$ and the upper term its negative, by Lemma 6 for the respective single atom. This gives precisely $2\sigma\varepsilon\Im(\bar w(2p_t-Z))$, since $\bar w w$ is real. A single atom has zero symmetric self term. On $I_A$ the cross term vanishes. By Lemma 3 the whole form is zero. The B two-moment bound is strict for this test on a short B and equals $T_B(p_t,Z)$ by the centered calculation in Lemma 8, which applies wall by wall. This proves (9). Replacing also the short A term by its upper bound and expanding gives the asserted polynomial. In particular the term from $-2\sigma\varepsilon\Im(\bar w Z)$ contributes $i\sigma\varepsilon\bar w$ in $\bar W$.

For $c>0$ completing the square gives the first part of (10). On $I_A$ one has $h=p_t-\bar\alpha\bar p_t/c,\ R=\sqrt\Delta/c$, consistent with Part II. On the two free intervals the center and radius depend on the actual axial total at the moving source, including its modulus. The coefficients are bounded on their domains since the inner field has bounded traces up to the endpoints. The positive part in (10) is bounded by $|Z|$. The strict norm bound follows from Lemma 7 and nonzero entire Z outside the bounded interval. Integrating the pointwise disk inequality against the variation measure gives
\[
 |\int h\,d\bar\lambda|\le |\int Z\,d\bar\lambda|+\int|h-Z|\,d|\lambda|
 <|\int Z\,d\bar\lambda|+\int R\,d|\lambda| .
\]
Apply Plancherel and Cauchy–Schwarz in $[-k,k]$ as in Part II, now to the complex function Z itself. The squared norm of the evaluation functional on this band is the displayed double integral by Fourier inversion and Fubini, proving (11). With $c=0$ or $c<0$ the polynomial inequality stays valid, without the asserted disk interpretation.

There is an exact meaning of the joint test at the level of band constraints. If in (11) one uses a non-strict sign and all finite point measures on the admissible set, these tests are sufficient for *some* continuous band-limited function of norm at most $\sqrt{4\pi\Im f(1)}$ to meet all the **closed** disks there. Indeed at finitely many distinct t, the vectors of sampled values of the closed Hilbert ball form a compact convex set: the ball is weakly compact and point evaluation is weakly continuous in this band. The set of vectors of independent errors of moduli bounded by the respective radii is also compact convex. The support function of their sum in each complex direction (using the real pairing) is exactly the right side of (11) by the norm formula and the disk support functions. Real separation puts the sampled center vector in this sum by the tests. Thus every finite intersection of the weakly closed constraints in the ball is nonempty. Weak compactness gives the full intersection. Necessity for the relaxed problem follows by the same estimate. This assertion neither prescribes its actual Fourier density nor turns weak inequalities into the physical strict tests.

# Lemma 11. Elimination by mixed inertia

## statement
For any test on the finite span in Part I define a Hermitian form by polarizing
\[
 C_B(f,f)=\mathcal B(f,f)-A(\mu^A_f)-A(\mu^-_f)-A(\mu^+_f)
                 -\Re\sum_{i<j}\det(d_i,\bar d_j),             \tag{12}
\]
where the superscripts $-,+$ denote the two gap blocks in Lemma 6. The assertions in items 3 and 4 of the last theorem hold.

## proof

By Lemma 6 this form is exactly the symmetric contribution on B, but (12) computes it without the unknown B measure, using Lemma 9. On a short B its difference from $U_{2B}$ is nonpositive. At $\ell_B=\pi$, on the kernel $X_B=0$, Lemma 5 gives $C=0$ in the formula for the interpolant, and $U_{3B}=0$. In both cases equality on the indicated subspace forces the atomless B measure to be zero, since only the endpoint interpolant remains.

When $\pi<\ell_B<2\pi$, write $h_B=\ell_B/2$. The same lemma gives on the full test family
\[
 C_B-U_{2B}=\frac{-\cos h_B}{2(\sin h_B-h_B\cos h_B)}
          |m_B-X_B/\cos h_B|^2-D_B,\qquad D_B\ge0 .            \tag{13}
\]
Here $D_B$ is the three-moment deficit, and the coefficient is positive. The positive square has rank at most one. On its linear kernel the interpolant again has constant-density coefficient zero. Thus equality there forces the wall measure to vanish. This proves the index bound without evaluating $m_B$.

For a finite list of n distinct outgoing axial sources inside B off wall poles, no nonzero combination can have zero B measure. Otherwise its whole B trace would vanish. Exterior Dirichlet uniqueness for the outgoing combination gives zero in the exterior, hence zero in space punctured at the n sources by unique continuation. The individual singular coefficients must vanish. This proves the strict assertions on the short and semicircle tests, and strict negativity on a subspace of dimension at least $n-1$ in (13).

For the final assertion let the long wall be either one and the companion wall short. Use only tests with no atoms and with common P,V, as holds for the planes and sources in $I_A$. The real cross contribution vanishes identically on their span. The algebraic formula for $U_2$ is used on both walls, even though on the long wall alone it is not an upper bound. Write $H=-U_{2A}-U_{2B}$. Then
\[
 H(f,f)=c(|P|^2+|V|^2)-2\Re(\alpha P\bar V).
\]
The angular computation of Lemma 8 was algebraic and still gives
\[
 c>0,\qquad |\alpha|^2-c^2=
       \frac{4\sin g_+\sin g_-}{\sin\ell_A\sin\ell_B}<0.
\]
Indeed the total wall span lies strictly between $\pi$ and $2\pi$ and the denominator is negative. Thus H is positive definite in the two moment variables. Each indicated individual test has $H(f,f)>0$, since on $I_A$ one has the unit plane value P, and for the planes one moment is nonzero by the optical identity.

Now $D=\mathcal B+H$ is a sum of the two wall differences from the corresponding algebraic $U_2$. On the kernel of the single long-wall functional in (13) with that wall's label it is nonpositive, and equality forces both wall measures zero. For interior outgoing sources just proved independent on B, or for the two planes independent there by Lemma 3, this is negative definite on that kernel in coefficient space. Moreover $D(f,f)=H(f,f)>0$ for each individual column by the null identity. This proves the strict inertia by the dimension count. In particular for any two distinct such sources, and separately for the two planes, the determinant is negative and
\[
 |\mathcal B(f_i,f_j)|>
       \sqrt{H(f_i,f_i)H(f_j,f_j)}-|H(f_i,f_j)|\ \ge 0.         \tag{14}
\]
For the plane pair the left side is $8k^2|\int_M \rho s e^{2ikz}|$. For distinct interior sources the mixed entry is the actual volume integral in Part I, not a diagonal approximation. At the semicircle no singular cotangent formula was used.

# Theorem. Single-body tests including the free axis and the long arc

## statement
Under all the shell and physical assumptions of the preceding two theorems in this manuscript, use the original inner total $U_A$ for the coefficient-one plane. The following are necessary tests for a one-lower-eigenvalue match. They use only the inner body, its actual field and a choice from a finite list of axial pole pairs recovered from it.

1. The possible outer poles are simple axial zeros of $U_A$ outside $\overline{I_A}$. The two *nearest* exterior zeros bracketing $I_A$ must be the poles. The oriented wall spans, including $\ell_B$, centers modulo $2\pi$, the free gaps and the sign of the stream are determined by inner data. The meridian for the volume matrix is the component of the strict sign set of the inner stream adjacent to the inner wall, as specified in the proof.
2. With two short walls and $\ell_A+\ell_B<\pi$, the restriction of the common band function $Z(t)=-ik\int_{-1}^1 f(\mu)e^{ik\mu t}\,d\mu$ on $I_B$ excluding wall poles must satisfy the moving open disks and the joint complex sampling inequalities below. This includes both free intervals. For any short B, even with a long A, the exact-inner inequality below holds, with no zeroth pressure moment of B.
3. For any finite test family of the first theorem, form $C_B$ by subtracting from $\mathcal B$ all the gap terms, the exact inner symmetric term and the block cross terms, as specified below. If $\ell_B<\pi$, $C_B-U_{2B}$ is nonpositive. If $\ell_B=\pi$, $C_B$ is nonpositive on the kernel of the outer centered cosine moment. For $\ell_B>\pi$, $C_B-U_{2B}$ has positive index at most one, with $U_{2B}$ given by the algebraic two-moment formula. For distinct outgoing point sources in $I_B$ off the wall poles, nonpositivity in the first two tests is strict on nonzero vectors of the indicated subspaces, and in the last case at least $n-1$ eigenvalues are strictly negative for n sources.
4. With either wall strictly longer than $\pi$, for n distinct outgoing point sources in $I_A$, the matrix $\mathcal B-U_{2A}-U_{2B}$ has exactly one positive and $n-1$ negative eigenvalues. The strict pairwise lower bound in the proof holds also for the two planes. These tests eliminate the unknown long-arc zeroth moment from necessary inequalities only. They do not prove impossibility of matching.

## proof

Lemmas 9–11 prove the statements. In particular (11) uses the single optical norm, the real positions of the two free intervals and their actual point strengths together. The mixed tests can reject a proposed one-lower-value match by inertia even if the long-wall mean is left unspecified. They retain no claim of sufficiency for constructing a second physical wall. The use of the inner plane and the common radiative density in Lemma 10 and the nonzero moment in Lemma 11 is specific to the physical hypotheses. The pure-plane optical identity and the interior values of P do not follow from a shell with a double eigenvalue alone.


Use AGENTS.md to verify the above proof for the statement.
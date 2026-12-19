# The normal component of the outgoing vector equation and the direction of wall pressure

Use orthonormal coordinates with the symmetry axis the z-axis and $d=e_z$, with the origin chosen at height $d\cdot x=0$ on that line. In statements about one obstacle let D be a bounded connected nonempty open material of revolution meeting the axis, with compact connected embedded one-sided smooth complete boundary $\Gamma$ and connected exterior. At $k>0$ take the exterior sound-soft total $U$ for the single coefficient-one plane $p=e^{ikz}$ with $U-p$ Sommerfeld outgoing. Write $q=\partial_\nu U$ using the material normal $\nu=a e_\rho+b e_z$. Let $\tau=-b e_\rho+a e_z$ along the generating arc from south to north, without any graph assumption, and $H=\operatorname{div}_\Gamma\nu$. The surface inner product is conjugate-linear in the first slot with full area, i.e. $2\pi\rho\,ds$ for axial integrands. Set $W=\Im(\bar q\,\partial_\tau q)$ on the open arc.

Let $\Lambda$ be the outgoing exterior Dirichlet-to-Neumann map with derivative along $\nu$, acting on the complete wall. On azimuthal order $m$ remove the factor $e^{im\varphi}$ on input and output to define $\Lambda_m$. We use classical exterior Dirichlet solvability and regularity on smooth compact walls with connected exterior, differentiability of the outgoing far expansion, Rellich uniqueness and elliptic regularity. These are all exterior problems at real positive k, including interior resonances.

# Lemma 1. Normal equation without an interior exception

## statement
In the preceding setting define
\[
 N h=a\Lambda_1(a h)+b\Lambda_0(b h)+Hh+ik b h,\qquad
 C_0 h=a\Lambda_0(b h)-b\Lambda_1(a h)
\]
on smooth axial data. Then
\[
 \ker_{\mathbb C}(N:H^1_{\rm ax}(\Gamma)\to L^2_{\rm ax}(\Gamma))
       =\mathbb C q,\qquad
 \partial_\tau q=ik a q+C_0q.                                      \tag{8}
\]
N is the axial restriction of an elliptic operator of order one, with principal symbol $-|\xi|_\Gamma$. For any smooth real nonnegative weight on the open arc such that $\chi\tau$ extends to a smooth tangential field on $\Gamma$, $\chi C_0$ is bounded in axial $L^2$. Smooth compactly supported open-arc weights are allowed.

## proof
For any scalar function on the whole surface define the vector
$Lh=(\Lambda(\nu_jh))_{j=1}^3$. By rotational and meridional reflection symmetry, for axial h its radial component is $\Lambda_1(ah)$ and its vertical component is $\Lambda_0(bh)$. Indeed the two signed orders $\pm1$ have identical reduced maps. Thus
\[
 N h=\nu\cdot Lh+(H+ikb)h,\qquad C_0h=\tau\cdot Lh .
\]
These formulas use Cartesian smooth inputs, including at the poles. The second formula refers to the open arc, and multiplication by $\chi$ makes it a smooth contraction there and over the poles.

For clarity the standard smooth-surface pseudodifferential fact used here is that the exterior $\Lambda$ has order one and symbol $-|\xi|_\Gamma$. In the layer proof, with fundamental solution $e^{ik|x|}/(4\pi |x|)$, the exterior representation is double layer of h minus single layer of $\Lambda h$. Its trace gives $S\Lambda=K-I/2$ with S the single-layer trace and K the mean double-layer trace. S has order $-1$ and principal symbol $1/(2|\xi|_\Gamma)$ from the Fourier transform of $1/(4\pi|x'|)$ on the tangent plane. K has order at most $-1$ because the normal component of a surface chord vanishes to second order. These order statements use the usual classical layer calculus, equivalently expansion in homogeneous kernels in each smooth chart. Applying an elliptic parametrix for S gives the stated principal symbol. The smoothing remainder composed with the DtN map remains smoothing by bilinear symmetry (Green's formula for two outgoing solutions) and smooth-data regularity. No invertibility of S is used. Hence N has the asserted symbol by $\sum_j\nu_j^2=1$, and every null vector is smooth by elliptic regularity. In $\chi C_0$, the leading common term vanishes by tangency. What remains is $\sum_j(\chi\tau)_j[\Lambda,\nu_j]$, of order zero and bounded on $L^2$. The product $\chi a=(\chi\tau)\cdot d$ is smooth as well.

At the wall $\nabla U=\nu q$. In the Hessian the $(\nu,\nu)$ entry is $-Hq$ by the boundary normal formula for the Laplacian, and the $(\nu,\tau)$ entry is $\partial_\tau q$ by differentiation. The vector $(\nabla-ikd)U$ is componentwise outgoing since the plane is annihilated, and has trace $\nu q$. Its normal derivative is $Lq$. Taking normal and tangent components gives (8) in the forward direction, using $\tau\cdot d=a$. Both tangential sides vanish at the poles in the limiting interpretation by smooth axial symmetry. The vector of transverse derivatives alone would kill the opposite plane too, but the longitudinal derivative here sends $e^{-ikz}$ to $-2ik e^{-ikz}$, which is not outgoing.

For the converse, take a null vector h and let F be the outgoing vector solution with trace $\nu h$. Its tangential trace vanishes, so on the wall
\[
 (\nabla+ikd)\cdot F=\nu\cdot\partial_\nu F+Hh+ikbh=Nh.
\]
The left side solves the outgoing Helmholtz problem and hence vanishes in the exterior. Write the leading amplitude of F as $F_\infty(\omega)$ in $e^{ikr}/r$ units. Then $(\omega+d)\cdot F_\infty=0$. Uniqueness under the group of rotations and reflections fixing d gives equivariance of F and its amplitude. At nonpolar directions the reflection fixing d and $\omega$ forces the amplitude into their complex span. It is therefore parallel to $\omega-d$. Thus $(\omega-d)\times F_\infty=0$ at every direction by continuity, and componentwise Rellich gives $(\nabla-ikd)\times F=0$.

Extend $e^{-ikz}F$ by zero through D. Its distributional curl is zero since the tangential trace vanishes. On $\mathbb R^3$ it is the gradient of a global $H^1_{\rm loc}$ potential by the weak Poincaré lemma (or mollify, integrate the smooth curl-free fields on balls and use Poincaré's inequality after normalizing constants). Subtract its one constant on connected D. Multiplication of the potential by $e^{ikz}$ gives v with zero trace and $F=(\nabla-ikd)v$ in the exterior. The divergence equation shows $(\Delta+k^2)v=0$. No line of integration through the material is needed.

Take a smooth cutoff $\eta$ zero on a neighborhood of the obstacle and one outside a large ball. Extend $\eta v$ globally by zero and put $v_o=-\Gamma_k*((\Delta+k^2)(\eta v))$ with $(\Delta+k^2)\Gamma_k=-\delta_0$ and outgoing $\Gamma_k$. Its source is smooth and compactly supported. Then $E=\eta v-v_o$ solves the entire homogeneous equation. The entire $(\nabla-ikd)E$ is outgoing since it agrees near infinity with $F-(\nabla-ikd)v_o$. It vanishes by entire outgoing uniqueness. Thus $E=c_0p$, and $v-c_0p$ is outgoing. Dirichlet uniqueness gives $v=c_0U$, including $v=0$ when $c_0=0$. Taking traces gives $h=c_0q$. Conversely q is nontrivial by Cauchy uniqueness and the prescribed incident behavior. For nonzero h the recovered $c_0$ is nonzero and division by it returns the prescribed unit coefficient.

# Lemma 2. Coercivity with finitely many low modes

## statement
Use the real weights of Lemma 1. On axial complex $L^2$ define
\[
 W_\chi=k\chi a+\frac{\chi C_0-(\chi C_0)^*}{2i}.
\]
Then $\langle q,W_\chi q\rangle=\int_\Gamma\chi W\,dS$. Strict positivity of this number is equivalent to existence of $s,\eta_0>0$ such that
\[
 \langle h,W_\chi h\rangle+s\|Nh\|^2\ge\eta_0\|h\|^2
                 \quad(h\in H^1_{\rm ax}(\Gamma)).                   \tag{9}
\]
There is also a finite-section sufficient test, eventually successful when the integral is strictly positive. Let $T=(1-\Delta_\Gamma)^{1/2}$ on the axial subspace and fix finite upper bounds $\beta\ge\|N+T\|_{2\to2}$, $w\ge\|W_\chi\|_{2\to2}$. Let P project onto all modes of T through a cutoff and let t be the lowest omitted eigenvalue. For $s>0$ let
\[
 l=\lambda_{\min}\big(PW_\chi P+s(PNP)^*(PNP)\big|_{\operatorname{ran}P}\big).
\]
For $0<\delta<1$, set
\[
 A=l-s\frac{\delta}{1-\delta}\beta^2,\qquad
 B=s\delta(t-\beta)^2-2s\beta^2-w .
\]
If $t>\beta,\ A>0,\ B>0,\ AB>w^2$, then (9) holds with $2s$ in place of s and $\eta_0=(A+B-\sqrt{(A-B)^2+4w^2})/2$. The finite blocks, once the norm bounds are supplied, require only auxiliary outgoing solves on the given geometry.

## proof
The quadratic identity is the imaginary part of (8) paired with $\chi q$. Taking $h=q$ proves necessity. If the integral is positive, write h as $c q/\|q\|+v$, with $v\perp q$. On this complement $\|Nv\|\ge c_1\|v\|$ for some $c_1>0$, by the order-one estimate and compact embedding. Indeed normalized counterexamples would be bounded in $H^1$ with a strongly $L^2$ convergent subsequence and give a second null direction. Put $m=\langle q,W_\chi q\rangle/\|q\|^2$. The lower bound
\[
 m|c|^2-2w|c|\|v\|+(sc_1^2-w)\|v\|^2
\]
is positive definite for large s.

For the independent finite test, $N+T$ has order zero by the standard positive elliptic square-root calculus and Lemma 1. Write $h=x+y$ with $x=Ph$, $y=(1-P)h$. Then $\|PNy\|\le\beta\|y\|$, $\|(1-P)Nx\|\le\beta\|x\|$ and $\|(1-P)Ny\|\ge(t-\beta)\|y\|$. Thus
\[
 2\|PNh\|^2\ge\|PNx\|^2-2\beta^2\|y\|^2,\qquad
 \|(1-P)Nh\|^2\ge\delta(t-\beta)^2\|y\|^2-\frac{\delta}{1-\delta}\beta^2\|x\|^2.
\]
Use the second bound for one of the two copies of that squared norm, dropping the other. The full form is bounded below by $A\|x\|^2-2w\|x\|\|y\|+B\|y\|^2$.

For eventual success choose s satisfying (9). As the cutoff increases, $\liminf l\ge\eta_0$. Otherwise take normalized low-mode minimizers along a subsequence with $l\le\eta_0-\epsilon$. Their $PNx$ are bounded, so $\|Tx\|\le\|PNx\|+\beta$ gives an $H^1$ bound. Along a subsequence $x\to x_*$ strongly in $L^2$ and weakly in $H^1$, and $PNx\rightharpoonup Nx_*$ in $L^2$ since P converges strongly to the identity. Lower semicontinuity contradicts (9) for $x_*$. First take $\delta$ small enough that $s\delta\beta^2/(1-\delta)<\eta_0/4$, then increase the cutoff. The test follows. This proves no uniform cutoff or uniform estimate for the two input norm bounds over arbitrary shapes.


# Lemma 3. A bound by the crossings on an independent surrounding surface

## statement
Let M be a smooth bounded open body of revolution about the same axis, with the same connectivity and regularity requirements as D, containing $\bar D$. Write $\Sigma=\partial M$. Assume the Dirichlet ground eigenvalue of $M\setminus\bar D$ is greater than $k^2$. Its ground state is axial by simplicity. Suppose $U|_\Sigma$ is nonzero everywhere and has a strictly increasing phase lift along the generating arc of $\Sigma$ from south to north. Its span L need not be less than a turn.

For every unit scalar c consider $g=\Re(cq)$ on the inner arc. Count each open-arc zero by its order in arclength and each pole zero by **half** its order. The total is at most the number of strict sign changes of $\Re(cU)$ on the open outer arc. In particular, if Z counts distinct zeros of the complex q including the poles, then
\[
 \pi Z+\int_{q\ne0}\left|\Im(q'/q)\right|\,ds\le L.                  \tag{10}
\]
Here prime denotes derivative in oriented arclength. The statement also holds upon simultaneous complex conjugation of U and q, requiring then the conjugate trace to have increasing phase. The crossing argument uses the real equations in the bounded gap.

## proof
The generating arcs and intervening axis intervals bound a Jordan disk in the closed meridian half-plane. In fact the connected compact boundary of each solid has orbit space a connected compact one-dimensional manifold, with boundary at the axial points by the smooth horizontal tangent-plane charts there. The open axis intersection and boundedness give poles, so the quotient is a simple arc with two poles. The intervening axis belongs to the material. Jordan separation and strict containment give the claimed disk, with both arcs ordered south to north. The actual field U is axial by uniqueness.

Fix $v=\Re(cU)$. It is nontrivial by the behavior at infinity. We recall the local orders carefully. At every wall point v has finite vanishing order from the exterior. To see this, locally divide v by a strictly positive real Helmholtz solution f such as $\cos(k(z-z_*))$ centered at the chosen height. The quotient solves $\operatorname{div}(f^2\nabla(v/f))=0$. In smooth boundary normal coordinates the divergence matrix is Lipschitz, positive definite, symmetric, with zero mixed normal-tangential entries. Reflect the quotient oddly and the block diagonal matrix evenly across the boundary. The reflected function is a weak solution by zero trace and equality of the two normal fluxes. Apply strong unique continuation for Lipschitz real uniformly elliptic divergence matrices (Garofalo and Lin, [Monotonicity properties of variational integrals, weights and unique continuation, Theorem 1.2(i)](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf#page=3)). Infinite order would give local vanishing, hence global vanishing in the connected exterior.

The leading Taylor polynomial in Cartesian coordinates is harmonic and zero on the tangent plane. Off the axis it is independent of the azimuthal tangent variable, by rotational invariance or by Taylor expansion in $(\rho,z)$. In the meridian half-disk it is a nonzero multiple of $r^j\sin(j\theta)$ with $\theta$ measured from the boundary tangent. Its normal derivative on the wall has order $j-1$, so the real pressure zero of order $m=j-1$ supplies $m+1$ successive sectors of alternating strict signs of v. Rays chosen strictly within these sectors retain their signs close to the point. At a pole take polar angle from the axial direction into the exterior. The leading polynomial is the axial solid harmonic $r^j P_j(\cos\theta)$ up to a nonzero factor. Vanishing on the tangent plane makes j odd. The meridian quarter-disk $0<\theta<\pi/2$ contains $(j-1)/2$ sign changes by the simple Legendre roots. Since $P_j'(0)\ne0$, the wall pressure has order $j-1$ in arclength from the pole. These computations also show that projected zeros are isolated, including from the pole side, hence finite by compactness.

Every component of a strict sign of v in the three-dimensional gap reaches a point of the same strict sign on $\Sigma$. Otherwise v restricted to that component and zero elsewhere would have zero trace on the whole gap and Rayleigh quotient $k^2$. For justification one may first cut at signed levels above $\epsilon>0$ in the component and use the truncated positive part, then pass to zero in $H^1$ by dominated convergence. The zero extension is continuous at the outer boundary under the supposition, and the positive-level truncations vanish near it. This contradicts the ground eigenvalue hypothesis. By continuity one can end on the open outer arc. Paths may be chosen to avoid the axis except at prescribed starting points by polygonal perturbation within open sign regions, then projected to the meridian.

Read the sectors successively along the inner arc, beginning at the south axis side and ending at the north axis side. At an interior zero read the sectors from the preceding wall side to the following wall side. Adjacent lists agree in sign across the intervening nonzero pressure segment by the first-order normal expansion and the sector descriptions. At the poles read from the axis to the wall at the south end and from the wall to the axis at the north end. In this way one obtains an alternating list with as many transitions as the claimed weighted total, merging a repeated endpoint sign. One can also omit pole sectors and start and end with the signs of g just inside its two ends. If no zero occurs, use one ordinary wall point.

Each selected sign has an arc to $\Sigma$, initially a short ray in its sector. For precision when several rays start at one point, replace each marked boundary point of the Jordan disk by its closed interval of inward angles in a smooth flattening chart (a quadrant at a pole). In polar coordinates this is the local rectangle $[0,r_0]\times[0,\theta_0]$ with a separate endpoint at radius zero for each angle. The result is still a closed topological disk, as is also seen by radially pushing each such edge out to a small circular cut in disjoint charts. The rays start at distinct ordered points. Interior paths run at positive radius from all marked points, and may be reduced to simple crosscuts keeping the same endpoints. Opposite signs guarantee disjointness. Two selected arcs of the same sign have a selected opposite-sign crosscut starting between them, which separates them in the disk, so they too are disjoint. Consequently the outer endpoints occur in the very same linear order, including their initial sign. This proves the crossing count. In particular, if the two counts are equal, the first sign of the list must agree with the outer sign just inside its south end.

Integrate the count over the phase of c modulo $\pi$. The outer count integrates to L by strict monotonicity. Every common zero costs at least $\pi$, including at a pole. On the nonzero open portions of q the one-dimensional area formula for local argument modulo $\pi$ gives the remaining lower bound in (10), by exhaustion if necessary. The weight in that formula is absolute derivative in arclength, with no surface-area factor.

# Lemma 4. Recovering strict orientation even when several turns are allowed

## statement
Under Lemma 3 suppose q never vanishes, and choose phase lifts $\theta$ of q and $\Theta$ of the outer trace. If
\[
 |\theta(S)-\Theta(S)|<\pi,\qquad |\theta(N)-\Theta(N)|<\pi           \tag{11}
\]
using the respective south and north endpoints, then $W>0$ on the entire open arc. Moreover $\Im(q'/q)/\rho$ has strictly positive limits at both poles. If the outer span is less than $\pi$, nonvanishing of q and (11) follow without extra assumptions.

## proof
For each real $\alpha$ use the pressure projection $|q|\sin(\theta-\alpha)$ and the corresponding outer projection. Take endpoints just inside each arc so no projected zeros are lost from the open arcs and the endpoints are nonzero for this projection. Condition (11) still holds there. Denote the floors of $(\theta-\alpha)/\pi$ by $u_S,u_N$ at these two inner endpoints and similarly use $v_S,v_N$ for $\Theta$. The strict outer count is $n=v_N-v_S$. The signed count of inner crossings is $m=u_N-u_S$, counting upward transitions positively and downward transitions negatively. Therefore
\[
 n-m=(u_S-v_S)+(v_N-u_N)\le2.
\]
A downward transition, or a projected zero in the open arc of order at least two, makes the open-arc sum of orders at least $m+2$ (an even tangency contributes zero to m). Lemma 3 forces equality everywhere. But then $u_S-v_S=1$, so the initial inner sign and outer sign are opposite. This contradicts equal counts in the ordered list with pole sectors omitted. Choosing $\alpha$ equal to the phase at any given open point thus gives a simple upward passage, proving strict positivity.

At a pole take $\alpha$ equal to the endpoint phase. The projected zero has order $2j$ for some $j\ge1$. If $j\ge2$, the count including this pole is at least $m+2$ and again equality is forced. If the pole is north, the list still starts with the ordinary inner sign. If it is south, $j=2$ and the two added transitions preserve that initial sign. In either case this contradicts $u_S-v_S=1$. Thus the endpoint phase displacement has exact order two. Since $\rho$ vanishes simply and the phase increases, the claimed limits follow.

Finally, for outer span less than $\pi$, rotate so the real outer trace is strictly positive. Its real field is strictly positive in the gap by the ground state condition and the maximum principle (test the negative part, then use superharmonicity). Hopf gives strictly positive real pressure, also at the poles. For the ratio of imaginary to real trace, apply the same nonnegativity argument to imaginary minus minimum ratio times real, then maximum ratio times real minus imaginary. Taking derivatives into the gap shows the inner pressure ratio lies between the two outer extrema. Both lifts can thus be taken in the same interval of length less than $\pi$.


# Lemma 5. Direction from tests away from moving walls

## statement
Take a sequence $D_n$ in our one-body setting at fixed k. We treat two cases.

* Thin case. Their closures are contained in $\rho\le\epsilon_n\to0$ with extreme heights tending to $a_*<b_*$ respectively, both finite. Take the reference segment $[a_*,b_*]$ with values $e^{ikz}$.
* Solid case. Take a fixed legal smooth coaxial body $D_*$ meeting the axis, with its physical pressure $q_*$ never zero and $\Im(q_*'/q_*)/\rho$ strictly positive on the open arc with strictly positive limits at both poles. The inner parallel core of $D_*$ of distance $>\epsilon_n$ lies in $D_n$, whose closure is within distance $\epsilon_n$ of $\bar D_*$, with $\epsilon_n\to0$. Take the reference generating arc with values $q_*$.

Write $[A,B]$ for the values from first to last of an increasing phase lift on the reference (use $kz$ in the thin case). For all sufficiently late n the actual pressure $q_n$ never vanishes and $\Im(q_n'/q_n)/\rho$ is strictly positive in the open arc with strictly positive limits at the poles. One can choose phase lifts with endpoint values tending respectively to A and B.

## proof
**Convergence on fixed free sets.** The exterior totals $U_n$ extended by zero in the materials converge weakly in local $H^1$, strongly in local $L^2$ to p or the similarly extended $U_*$ respectively, and smoothly on free compact subsets away from the reference segment or $\bar D_*$. Indeed take a fixed large sphere S enclosing all sets strictly after discarding finitely many terms. Write $\Lambda_S$ for its outgoing map. In the enclosing ball for tests h vanishing in $D_n$ one has
\[
 \int(\nabla U_n\cdot\nabla\bar h-k^2U_n\bar h)-\int_S\bar h\Lambda_S U_n
   =\int_S\bar h(\partial_r-\Lambda_S)p
\]
with surface terms in trace duality. The operator is bounded $H^{1/2}\to H^{-1/2}$ and has nonpositive real part on diagonal data by its spherical multipliers. For instance $|x h_l^{(1)}(x)|^2$ for real $x>0$ is a polynomial in $x^{-2}$ with positive coefficients, by the finite spherical Hankel expansion (or insert the finite Laurent polynomial in $A'''+4(1-l(l+1)/x^2)A'+4l(l+1)A/x^3=0$, the squared-modulus equation for $x h_l^{(1)}(x)$, starting with constant 1).

If the $H^1$ norms were unbounded along a subsequence, normalize by them and take a weak limit. In the solid case it vanishes in $D_*$ by the inner inclusion. Test away from the closed limiting set, allowing tests to reach S. Such smooth tests are dense among $H^1$ functions zero on $D_*$ by the smooth trace theorem in the solid case. In the thin case they are dense among all $H^1$ functions by cutting smooth tests off the axis with a logarithmic ramp between $\rho=\delta^2$ and $\rho=\delta$ at squared gradient cost $O(1/|\log\delta|)$. The limit thus solves the homogeneous outgoing problem and vanishes by uniqueness, in free space or outside $D_*$ as appropriate. Compact volume $L^2$ convergence and the real part tested with the normalized field force its gradient norm tending to zero, a contradiction. Without normalization the same argument identifies the asserted limits. S can be taken arbitrarily large, and interior estimates give smooth convergence on the indicated sets.

**Upper bound.** In the thin case take as outer surface a fixed ellipsoid of revolution extending from $a_*-\delta$ to $b_*+\delta$ with positive transverse radius so small that confinement to a transverse strip gives ground eigenvalue greater than $k^2$ by the one-dimensional Poincaré inequality. For this fixed choice the ellipsoid strictly encloses all late bodies. Its limiting trace is p, with increasing phase $kz$ and phase derivative divided by $\rho$ strictly positive even in the endpoint limits. This persists for all late n by smooth convergence on the fixed surface. Indeed axial smooth functions have zero derivative at the poles, so $C^2$ convergence controls derivatives divided by distance from either endpoint. The ground eigenvalue condition in the gap follows by inclusion.

In the solid case take the surface parallel to the reference wall at small fixed distance $\delta$ into the fluid. A full parallel collar of thickness $2\delta$ centered on the reference wall has ground eigenvalue at least $c/\delta^2$ by normal segment Poincaré and bounded Jacobians. It contains the gap for all late n. The trace of $U_*$ pulled back on the normals and divided by $\delta$ tends in $C^2$ to $q_*$ as $\delta\downarrow0$. Thus for small fixed $\delta$ and all late n the outer trace satisfies the increasing hypothesis of Lemma 3, using the same pole argument for smooth axial pullbacks. In either setting the outer phase endpoints can be kept arbitrarily close to A and B for all late n by first fixing such a surface. Therefore
\[
 \limsup_{n\to\infty}\left(\pi Z_n+\int_{q_n\ne0}|\Im(q_n'/q_n)|\,ds\right)\le B-A.        \tag{12}
\]

**Ordered samples.** For any finite ordered list of distinct interior reference points, prescribe at each an open semicircle containing its phase. The actual pressure phases occur in those semicircles in order on every sufficiently late wall. We detail the argument, using the full-ball accessibility method of the frozen manuscript (commit b0241b785e8002340fd677fca24438bf403a7f4b, research/cb3d-n2af-20261219/review-windowsv2, Lemmas 1–2). This step presupposes no orientation of the actual pressures.

Choose disjoint small rotational windows (balls about the axis points or tubes about latitude circles). In each, rotate by a scalar c of modulus one so its semicircle corresponds to positive real part. For the thin case the limiting projection is positive throughout a sufficiently small window. In the solid case $\Re(cq_*)>0$ on the patch, so by Taylor expansion the limiting projection is positive on the fluid side and zero on the material side in a small window. Choose centers $x_n$ in the open materials. For the thin case take them at the selected height by connectedness and convergence of extreme heights, so they tend to the selected axis point. In the solid case use a fixed center sufficiently close to the selected point on its inward normal. In each case fix a radius $0<r_2<\pi/k$ such that the entire closed balls of this radius are within the window for all late n, and the limiting open ball contains a compact ball of positive radius separated from the limiting set on which the limiting projection is strictly positive.

For an enclosing arc here we may use a sufficiently thin fixed ellipsoid or close parallel surface as above. In each window take an anchor on that arc separated from the limiting set, with a path in the free side to the compact ball kept a fixed positive distance from the limiting set. In the thin case use an off-axis ball and a radial path at the selected height. In the solid case take the anchor and ball along the exterior normal. The windows can be taken so all their intersections with this outer arc lie in ordered disjoint subarcs by the ellipsoid height parametrization or simplicity of the reference arc. Choose a nonnegative smooth radial weight $\kappa$ supported in $(0,r_2)$ positive throughout the distances from all late centers to a smaller compact ball. Smooth convergence on the path and ball ensures that for $w=\Re(cU_n)$ the component C of $\{w>0\}$ containing the anchor in the window contains that ball. Its weighted positive mass is bounded below, whereas the weighted mass of $w^-=\max(-w,0)$ tends to zero by $L^2$ convergence.

To see why this gives actual access to positive pressure, retain w on all other positive components in the window, setting it to zero elsewhere to form v. Its Helmholtz operator is a nonnegative measure. Indeed take a smooth increasing cutoff in w from zero to one between levels $\epsilon,2\epsilon$ on the retained components, zero elsewhere. The primitive from zero has source there equal to the derivative of the cutoff times $|\nabla w|^2$ plus $k^2$ times the primitive minus $k^2w$ times the cutoff. The last two terms together are bounded in magnitude by $2k^2\epsilon$. More precisely the source is bounded below by $-2k^2\epsilon$, which suffices on taking the limit. The primitive extended by zero converges to v in local $H^1$ by dominated convergence. If C reaches no strictly positive projected pressure patch, then near every such patch v agrees with w by the positive collar. Hence $(\Delta+k^2)v\ge\Re(cq_n)\,dS$ as measures since the right side is nonpositive elsewhere and $(\Delta+k^2)w=\Re(cq_n)\,dS$ by zero extension. Thus $V=w-v=\mathbf1_Cw-w^-$ vanishes near $x_n$ and has nonpositive source. If m is its spherical mean, $(tm)''+k^2(tm)$ on $0<t<r_2$ is the radial pushforward of this source divided by $4\pi t$, by radial testing. The zero initial conditions and nonnegative sine propagator up to $r_2$ give $m\le0$, contradicting the weighted mass comparison. A positive path from each anchor therefore reaches a positive-pressure patch along a short final normal. Choose paths avoiding the axis and ending off it, then project to the meridian. Keep the part after the last crossing of the outer arc and reduce to a simple crosscut. The windows are disjoint, so Jordan separation gives the desired order.

**Recovery of endpoints.** Use the expression in parentheses in (12) as a budget, counting each common zero once. Between two sampled nonzero pressures their circular distance costs at most the budget on that subinterval, charging $\pi$ if a zero intervenes. By (12) the total is bounded by $B-A+1$ for large n. Thus samples may be forced arbitrarily close to any given interior reference phase, within any fixed small reference neighborhood, preserving the order of finitely many neighborhoods. Indeed relative to that value alternately prescribe the semicircles
\[
 (-\epsilon/2,\pi-\epsilon/2),\qquad
 (-\pi+\epsilon/2,\epsilon/2)
\]
at sufficiently many nearby distinct ordered points. Outside the open $\epsilon$-arc about the desired point the remaining parts of their closures are separated by positive circular distance for small $\epsilon$. If all samples avoided the arc, the alternations would exceed the budget.

Fix $0<\eta<\pi/30$. Choose finite interior lift values from within $\eta$ of A to within $\eta$ of B with strictly positive successive increments below $\pi/4$. For all late n obtain samples with representatives within less than $\eta$ of these values and errors so small that the increments remain positive and below $\pi/3$. The circular distances sum to at least $B-A-4\eta$. By (12) at most $5\eta$ of budget remains beyond those distances. No complex zero can intervene, since that would add at least $2\pi/3$ beyond the charged distance. Nor can a zero occur before the first or after the last sample, including at the poles. Fix the actual lift at the first sample to its chosen representative. No subsequent sample can differ from its representative by a nonzero turn, since the first such increment would cost at least $2\pi-\pi/3$. The remaining budget bounds the two endpoint errors relative to A and B by $7\eta$ each. This proves nonvanishing and endpoint convergence (choose the lift with first endpoint nearest A). Finally use a fixed outer surface with endpoint errors less than $\pi/4$ and Lemma 4. This gives strict orientation up to the poles in the stated sense.


# Theorem. Exact pressure kernel, uniform direction classes, and their use in strict nesting

## statement
Fix any real $k>0$ and unit direction d and the sole plane $p=e^{ikd\cdot x}$ of coefficient exactly one. Materials are bounded connected nonempty open subsets of three-space with compact connected embedded one-sided $C^\infty$ complete boundaries and connected exteriors. Each physical total solves the exterior Helmholtz equation, vanishes on its full wall, and differs from p by a Sommerfeld outgoing field. For a material rotational about a line parallel to d and meeting it in its open set, write $q=\partial_\nu U$ in the material normal and $W=\Im(\bar q\partial_\tau q)$ with the meridian tangent directed south to north in coordinates with $d=e_z$.

1. The normal contraction operator N of Lemma 1 has precisely $\mathbb C q$ as its axial complex kernel, irrespective of the interior spectrum. Equations (8), (9) and the finite-section criterion hold in their stated scopes. Lemmas 3–4 give a fixed-surface orientation test.
2. For any $L_0>0$ there exists $r_0(k,L_0)>0$ such that **every** such body of total height at most $L_0$ contained within distance $r_0$ of the axis has nonvanishing pressure on its full wall and $W>0$ on the entire open generating arc. In addition, the same conclusion holds for all sufficiently close coaxial solids squeezed between the inner and outer parallels of any fixed smooth reference with nowhere zero pressure and $\Im(q'/q)/\rho$ strictly positive continuously up to the poles. Neither class imposes derivative or curvature bounds on the varying walls. In both, (9) holds with the fixed geometric choice $\chi=\rho$, using constants allowed to depend on the material.
3. In a strict nesting $\bar A\subset B$ with A as above and both materials meeting the original physical requirements, equality of complete complex far fields implies B is coaxial and meets the axis. For coaxial such pairs the equality is equivalent to some nonzero complex axial Dirichlet shell eigenfunction u at $k^2$ satisfying $N_B(\partial_{\nu_B}u)=0$ on the full outer wall. The two blocks of finite projection from the stated radiation test imply only the corresponding projected normal equation. Using as frozen input the pressure-direction result for a match with exactly one lower axial eigenvalue (counting azimuthal order zero with multiplicity) from commit b0241b785e8002340fd677fca24438bf403a7f4b, research/cb3d-n2sv-20261217/review-boundary, last theorem, a match at that position is excluded if both materials have the positive direction certified here. This implication treats either real rank and does not decide unrestricted nesting.

## proof
Lemmas 1–4 prove the operator, quadratic and fixed-surface assertions. For the tube statement, suppose there were failures with radii tending to zero. Translate axially to keep the lowest heights at zero. The incident plane in translated coordinates acquires only a scalar phase that can be divided out, preserving zeros and signs. Pass to a subsequence whose highest heights converge in $[0,L_0]$. If the limit is positive, Lemma 5 gives a contradiction. If zero, the limiting reference is a point. The convergence argument in Lemma 5 still applies since the axis cutoff suffices. Use a fixed enclosing sphere centered at the limit point of radius $1/k$. Its ground Dirichlet eigenvalue is $\pi^2 k^2$, and the limiting trace p has phase span 2 and strictly positive phase derivative divided by $\rho$ even in the pole limits. Hence for late n we have the hypotheses of Lemma 4 with span below $\pi$. This is again a contradiction. The solid neighborhood assertion follows by the sequence criterion from Lemma 5. In both cases $\rho\tau=-b(x_1,x_2,0)+(\nu\cdot(x_1,x_2,0))d$ extends smoothly and the weighted integral with $\chi=\rho$ is strictly positive, so Lemma 2 applies. The geometry fixes the weight in advance. The independent input for positivity in the tube class is the free plane limit with its increasing phase. No such sign is asserted for additional incident fields.

For instance start with a straight narrow ellipsoid of revolution with height less than $L_0$ and transverse radius less than $r_0/2$. For an asymmetric version first reparametrize physical height by a smooth small vertical deformation fixing the widest circle and shifting the north pole slightly, preserving the bounds. On a compact subarc away from poles where the radius is strictly increasing with positive derivative, perturb height as a function of radius by a small smooth cut-off sine supported away from the endpoints, leaving radius unchanged. One can choose amplitude small enough to keep that subarc embedded and separate from the other branch at the same radii, then frequency high enough to create arbitrarily many height reversals. The poles are unchanged by the oscillation. The widest circle still has unique height, and the unequal pole distances from it prohibit an isometry reversing d. Rotation gives the required smooth connected wall with connected interior and exterior. The direction conclusion is a property of true single-body pressures. Narrow outer tubes already have a direct spectral obstruction by transverse confinement when sufficiently narrow, and no new shell spectral realization is claimed for these examples.

For a match, Rellich and continuation give $U_A=U_B$ in the exterior of B. The rotation generator around the axis of A annihilates $U_A$ by uniqueness. On the B wall the generator is thus tangent wherever $q_B\ne0$, a dense set by local zero Cauchy uniqueness and the nonzero incident wave at infinity. Tangency everywhere implies preservation of that compact wall and its bounded side by the rotation flow, and inclusion gives open axial intersection. Restriction of $U_A$ to the shell gives the desired u by Lemma 1. Conversely, the shell is connected because every point can follow an exterior path for A to the connected inner collar of the B wall before first exit from B. Thus a nonzero u has normal trace not identically zero on the B wall by Cauchy uniqueness. Lemma 1 gives $\partial_{\nu_B}u=c_0 q_B$ for some nonzero scalar. Glue $u/c_0$ to $U_B$ on the outer side. Both value and normal derivative agree, so this is a distributional and hence classical Helmholtz solution in the exterior of A with zero A trace and the prescribed unit plane plus outgoing field. It equals $U_A$ by uniqueness. For a real shell basis with outer normal traces $r_j$, the sum of the two projected first-derivative rows on a linear combination h of the traces is
\[
 \int_\Gamma r_i\{a[\Lambda_1(ah)+Hah+b\partial_\tau h]
            +b[\Lambda_0(bh)+Hbh-a\partial_\tau h+ikh]\}\,dS
   =\int_\Gamma r_i Nh\,dS.
\]
The tangential terms cancel and $a^2+b^2=1$. Vanishing of these integrals gives no proof of pointwise vanishing of Nh. Finally the cited frozen result gives opposite strict pressure directions on the two open arcs of a one-lower match. Two positive directions contradict it. A positive direction on just one wall does not give this contradiction.

# NCO. A real-source obstruction to exact latitude completion by shrinking the generating set

Research status: no decision of the full axial strictly nested problem. The obstruction below concerns actual Helmholtz fields in the R970 construction and variants. It does not impose an extra condition on the problem by fiat.

## NCO-1. No complete wall for a common-phase ring source on a meridian set of zero length

Let $k>0$, $p=e^{ikz}$, and let $r$ be signed radius. All spatial kernels below are three-dimensional, averaged over the source azimuth. For a meridian source $y=(u,h)$, $u>0$, write
\[
  Q=r^2+(z-h)^2+u^2-2ru\cos\varphi,\quad
  C_y=\left\langle\frac{\cos(k\sqrt Q)}{\sqrt Q}\right\rangle,
  \qquad
  S_y=\left\langle\frac{\sin(k\sqrt Q)}{\sqrt Q}\right\rangle.
\]
Brackets denote normalized integration over the full azimuth. On real points off the source circles use the positive square root. Let $K$ be a compact subset of $\{u>0\}$ of zero one-dimensional Hausdorff measure. Use a real source functional
\[
             L(F)=\sum_{|\gamma|\le m}\int_K
                        \partial_y^\gamma F(y)\,d\mu_\gamma(y)
\]
with real finite measures. Constants including the fundamental solution normalization can be absorbed in the measures.

Take any real phase $\delta$ and any axial entire correction $E$ obtained as the Herglotz wave of the Fourier restriction to $kS^2$ of a compact finite-order spatial distribution. This class includes spherical-polynomial densities and the compact-source feedback term of R970. Consider the field
\[
                  U=p+E+i e^{-i\delta} L(C_y+i S_y).
                                                        \tag{1}
\]
There is **no nonconstant smooth regular meridian zero arc** in the real half-plane $r>0$ disjoint from $K$. In particular there can be no legal single zero wall enclosing the sources, much less two. The result allows any finite number of coaxial circular multipoles of arbitrary finite orders, with the common phase as in (1). No simplicity, positivity of source weights, or independence of the different rings' periods is needed.

### Entire quadrature and the analytic curve

On the real meridian write
\[
 W=\Re(e^{i\delta}U)=\cos(kz+\delta)+E_1-L(S_y),\qquad
 V=\Im(e^{i\delta}U)=\sin(kz+\delta)+E_2+L(C_y).
                                                        \tag{2}
\]
Here $E_1,E_2$ denote the entire continuations of the two real components of $e^{i\delta}E$. The functions $E_1,E_2,L(S_y)$ are entire and even in $r$, with real Taylor coefficients in real coordinates. Indeed the sine quotient has its entire power series in $Q$, and the identity
\[
 \int_{S^2} e^{ik\theta\cdot(x-y)}dS(\theta)
           =\frac{4\pi}{k}\,\frac{\sin(k\sqrt{(x-y)^2})}{\sqrt{(x-y)^2}}
\]
follows by elementary integration for real $x,y$ and then analyticity. The square in the spatial argument uses the bilinear dot product. Thus compact spatial distributions are allowed by differentiation in $y$, and axial averaging does not change an axial output. In particular $W$ is entire and nonzero: at large real radius on a fixed horizontal plane the nonplane terms tend to zero, whereas $\cos(kz+\delta)$ can be fixed nonzero.

Suppose the arc exists. Choose an irreducible component of $W=0$ carrying a real subarc, and let $\Sigma$ be its connected normalization. Here we use the ordinary complex plane analytic curve normalization as in NAG-04 and R1747: the irreducible curve is closed, the normalization map to it is proper with locally finite fibers, and away from its discrete singularities it is a local biholomorphism. Local finiteness of the components and isolation of singularities allow the base subarc to be taken on one smooth component. The real physical germ of $V$ vanishes identically along this complex germ by the identity principle.

Put
\[
            a=r+iz,\qquad b=r-iz,\qquad
            A_y=(a-u-ih)(b-u+ih),\quad
            B_y=(a+u-ih)(b+u+ih).
\]
Neither $a$ nor $b$ is constant on $\Sigma$ since either one determines both real coordinates on the real arc. Remove from $\Sigma$ all points where $r=0$ or some $A_y B_y=0$ for $y\in K$. The removed set is closed and has zero one-dimensional Hausdorff measure in local charts: away from the discrete critical sets the coordinate maps have local Lipschitz inverses, and the forbidden coordinate values have zero length. The complement $\Sigma_0$ is path connected. In a coordinate ball a closed zero-length set can be avoided by joining two points through a generic intermediate point, since the radial projections of the forbidden set from either endpoint have zero angular length. A finite chain of balls along a path gives the general assertion. The same argument applies in charts in a smaller relatively compact domain.

### The marked periods and their real splittings

For clarity we give the needed transport argument from R1747 Appendix T. At a real base point $0<A_y<B_y$ and
\[
 C_y=\frac1\pi\int_{A_y}^{B_y}
       \frac{\cos(k\sqrt v)\,dv}{\sqrt{v(v-A_y)(B_y-v)}}.
\]
This follows by $v=A_y+(B_y-A_y)(1-\cos\varphi)/2$. A companion $D_y$ is the correspondingly normalized arc from $0$ to $A_y$. The arcs are real and purely imaginary in period value, respectively. They stand for doubled arcs on the double cover of the $v$-sphere branched at $0,A_y,B_y,\infty$, with the same factor $1/(2\pi)$ on closed cycles. Doubling means returning on the opposite sheet. This genus-one cover has these cycles as an integral basis, by their single transverse intersection in a square-root coordinate at the common endpoint. The differential is holomorphic away from the unique point over infinity. Removing that point does not change first homology, so the periods transport by integral unimodular changes of basis. Local deformations of disjoint neighborhoods of the four branch points carry the cycles and give holomorphic continuation. The contours can be chosen to avoid the branch points for differentiation. Along each compact path in $\Sigma_0$ these transports can be performed locally uniformly in $y$ on a neighborhood of $K$ by finite covers and continuation. At the target in any locally continuous endpoint basis the integral matrices are locally constant on $K$. They take finitely many values. All the identities apply also to source derivatives because they hold for neighboring source parameters with the same integer coefficients.

Along $\Sigma_0$, fix a path from the real base point to another point with real $z$ and real $r^2$, in a region where all $A_y,B_y$ are close to a large positive real number relative to its size. We will produce these points with a real arc of that kind below. On this target arc there is a short period $C'_y$ joining $A_y$ to $B_y$ on the straight segment, using the square root of $v$ close to the positive real branch. Explicitly
\[
 C'_y=\frac1\pi\int_0^1
 \frac{\cos(k\sqrt{A_y+t(B_y-A_y)})}{\sqrt{A_y+t(B_y-A_y)}}
                      \frac{dt}{\sqrt{t(1-t)}}.
\]
It is real for either real $A_y,B_y$ or a conjugate pair. It is a primitive integral cycle. Conjugation on the elliptic cover fixes this cycle and acts by a determinant $-1$ involution on homology. For conjugate endpoints, conjugation reverses the segment and switches the sheet of the square root of $(v-A_y)(B_y-v)$ on it, preserving the doubled cycle. For real positive endpoints the sheet on the segment can be taken real. Both assertions also follow by writing that root as $(B_y-A_y)\sqrt{t(1-t)}$. The cover is defined over the reals since $A_y+B_y,A_yB_y$ are real. The differential is real under conjugation. The anti-holomorphic involution reverses orientation and hence the intersection form. Its $+1$ eigenspace is therefore exactly the line of $C'_y$.

Allow arbitrary **real locally constant** coefficient functions $(c(y),d(y))$ on $K$ multiplying the two transported basis cycles $C_y,D_y$. Use the same $L$ on that combination, keeping coefficients fixed in each source neighborhood when differentiating. This is well defined since such a pair takes finitely many values on disjoint compact open-and-closed parts of $K$. Let $\mathcal K$ be the real subspace for which the resulting period sum vanishes identically as a germ on the base curve. At the base it splits as $\mathcal K_C\oplus\mathcal K_D$ since the two parts there are real and purely imaginary along the real arc. Identity along the curve permits the same kernel to be read at the target in the transported basis.

Write $R$ for the target conjugation on cycles expressed back in the base basis. At each $y$ it is an integral determinant $-1$ involution. It acts on our coefficient functions and preserves $\mathcal K$: a vanishing sum on the target arc has vanishing conjugate on that arc, and continuation back preserves the identity. Write $e=(1,0)$ for the base short cycle at every source, and $Re=(\alpha,\beta)$. The entire term $\sin(kz+\delta)+E_2$ is real along the target arc, including at imaginary $r$ since $E_2$ is even. The continued equation $V=0$ gives
\[
                           Re-e\in\mathcal K .
\]
In particular $\alpha-1\in\mathcal K_C$. For $v\in\mathcal K_C$, the first coordinate of $R(v,0)$ gives $\alpha v\in\mathcal K_C$. By polynomial interpolation on the finite range of $\alpha$, the indicator of $\{\alpha\ne1\}$ belongs to $\mathcal K_C$. Thus this entire part of the base $C$ sum can be discarded when restricted to the curve.

On the remaining set $\{\alpha=1\}$, the real part of the transported base period is represented by $(e+Re)/2=(2,\beta)/2$. Its double is a fixed integral cycle of the target conjugation, hence an integer multiple of $C'_y$. Since an integral change of basis preserves the greatest common divisor of a vector's entries, this multiple has absolute value $\gcd(2,\beta)\le2$. Consequently, along the target arc
\[
                  |\Re L(C_{\rm transported})|
           \le \sum_{|\gamma|\le m}\|\mu_\gamma\|_{\rm TV}
                          \sup_{y\in K}|\partial_y^\gamma C'_y| .       \tag{3}
\]
This bound is independent of the path and all its turns. In particular it does not simply assume that different rings have independent periods. The real splitting at the base and the conjugation at the target are both used.

### Two positive rays and the harmonic minimum

Fix $0<\epsilon<1$ and put
\[
           T=r^2+(1-\epsilon)z^2,\qquad
           S^2=r^2+z^2=ab=T+\epsilon z^2 .
\]
Take $\epsilon$ for which $T$ is nonconstant on $\Sigma$. At most one value is excluded, since otherwise $z^2$ and $r^2$ would both be constant. We show $T$ omits the positive real ray past some finite threshold.

First consider any point of $W=0$ where $T>0$ is real and tends to infinity. Let $M=1+|r|+|z|$. The two quantities $|a|,|b|$ must be bounded below by a positive multiple of $M$ for all such sufficiently large points. Otherwise along a sequence $|S|=o(M)$ and $|z|$ is comparable to $M$, with $T=-\epsilon z^2+o(M^2)>0$, so $|\Im z|$ is comparable to $M$. Yet every sine quotient in $W$ has squared argument $S^2+O(M)$, hence magnitude at most $\exp(o(M))$, also after finitely many source derivatives by the same estimate in a fixed complex neighborhood and Cauchy bounds. For example use $\sin(k\sqrt Q)/\sqrt Q=\int_0^k\cos(t\sqrt Q)\,dt$. This contradicts the growth of the plane cosine.

We now have $|S|\asymp M$. For bounded sources the square root of every squared argument in the nonplane terms can be chosen as $S+O(1)$. The sine quotients and their needed derivatives are bounded by $C e^{k|\Im S|}/M$. But
\[
         |\Im S|^2=\frac{|T+\epsilon z^2|-T-\epsilon\Re(z^2)}{2}
                     \le\epsilon |\Im z|^2 .
\]
Since $|\cos(kz+\delta)|\ge|\sinh(k\Im z)|$, the equality $W=0$ first gives $|\Im z|=O(1)$ and then $|\Im z|=O(M^{-1})$. The real part of $kz+\delta$ is within $O(M^{-1})$ of a simple cosine zero. In fact **$z$ is real**. With $T$ fixed, the nonplane part of $W$ is entire in $z$ after substituting $r^2=T-(1-\epsilon)z^2$, by evenness. On the unit disk about the given $z$ its magnitude is $O(1/M)$: there $S^2$ changes by $O(M)$, $|S|\asymp M$, $|\Im S|=O(1)$, and $|r|=O(M)$ even near $r=0$. Its first derivative on the half disk is $O(1/M)$ by Cauchy. It is real on the real diameter. Thus its imaginary part at the given $z$ is at most $C|\Im z|/M$. The plane cosine has imaginary part of absolute value $|\sin(k\Re z+\delta)\sinh(k\Im z)|\ge k|\Im z|/2$. This proves reality. In particular $r^2$ is real, $S$ can be chosen positive real and $|\sin(kz+\delta)|\ge1/2$.

If $T$ attained arbitrarily large positive real values on $\Sigma$, the local open mapping theorem and isolation of critical points would supply real intervals of arbitrarily large values with local inverse branches. Their images include subarcs in $\Sigma_0$ because the deleted set has zero length. On each such target arc, the preceding estimates apply. All $A_y,B_y$ lie within $O(M)$ of $S^2\asymp M^2$, and are real or conjugate. The short-period formula gives $|\partial_y^\gamma C'_y|\le C_\gamma/M$ by Cauchy bounds in a fixed complex source neighborhood. The same bound holds for $E_2$. Taking the real part of the continued equation $V=0$ on this arc and using (3) contradicts $|\sin(kz+\delta)|\ge1/2$. This establishes the ray omission on the full normalization.

Finally choose two distinct such parameters and call their functions $T_1,T_2$. Pick $R$ beyond both thresholds. For $0<\gamma<1/2$ the principal powers give a harmonic function on $\Sigma$
\[
          h_*=\sum_{j=1}^2\Re (R-T_j)^\gamma
                    \ \ge\ \cos(\pi\gamma)\sum_{j=1}^2 |R-T_j|^\gamma .
\]
The linear map from $(r^2,z^2)$ to $(T_1,T_2)$ is invertible. By properness of the normalization into $\mathbb C^2$ this harmonic function tends to infinity on every escaping sequence. The surface is noncompact since otherwise its holomorphic coordinates would be constant. Hence $h_*$ attains a minimum and must be constant, a contradiction. This proves NCO-1.

## NCO-2. What the obstruction does to an attempted exact construction

The following proposed NO route is therefore excluded. Replace the arbitrary compact interior control in R970 by a collection of ring multipoles, of any finite orders and on arbitrarily many radii and heights. Impose the real quadrature walls and the spectral crossing as there, then solve the missing imaginary quadrature identically using the remaining source freedoms. Even a single real arc of that final step is impossible under the representation (1). This includes $\lambda=0$ with the prescribed plane exactly, and the R970 real-gain correction $\lambda H\widehat q$ because that correction is in the stated entire class. Actual smooth volume sources in R970 have meridian support of positive length. They are not covered merely by being compact.

There is also a limit obstruction. Suppose the meridian sources along a proposed recovery sequence are represented with uniformly bounded derivative orders and total variations of the coefficient measures, supported in shrinking neighborhoods of a single compact zero-length $K$. Suppose the enclosing wall arcs stay a fixed distance from $K$, converge in $C^1$ on a compact interval to a regular positive-radius arc, and that exact zero test sets become dense in the interval with mesh tending to zero. Assume the incident fields converge locally to the pure plane, or to the plane plus an entire correction of the allowed compact-source class. Allow the overall common phases to vary. Subsequence weak-star compactness in a fixed compact neighborhood, and compactness of the phases, give a limit of the stated form. The layer fields converge uniformly on the arcs: every kernel derivative needed is uniformly smooth there, and the corresponding compact families of test functions admit finite sup-norm nets. Consequently the limit arc is a zero arc by continuity and mesh convergence, violating NCO-1. This proves the loss of such uniform source bounds if all other requirements are maintained. It applies to shrinking smooth tubes as well as discrete rings.

The argument does not show that a physical pure match must admit a common-phase source with zero-length meridian support. The real source is essential to making $W$ entire, and the projection assumption is used in continuing $V$ on that entire curve. For the true scattered layer of an arbitrary smooth obstacle the density is complex, and the allowed set of singularities can block an entire projected arc. In a real-source experiment such as R970 a volume control can have positive area. No bound above justifies replacing it by a uniformly controlled point or ring source in an exact limit. R998 has neither the required common-phase representation nor a guaranteed compact-source correction for its belt, and remains a genuine mixed example.

## NCO-3. Boundedly many ring multipoles cannot pass the whole family of latitude tests, even at unbounded strength

For this result keep the unit atom and consider an arbitrary finite ring version of the R970 source ansatz
\[
                  U=p+i e^{-i\delta}\big(s_q+\lambda H\widehat q\big),
         \qquad s_q=\Phi_k^+*q,\quad
          \widehat q(\theta)=\langle q,e^{-ik\theta\cdot x}\rangle .       \tag{4}
\]
Use $\Phi_k^+=e^{ikR}/(4\pi R)$ and $H$ with sphere surface measure. The real distributions $q$ consist of at most $N$ azimuthally averaged point rings in the meridian with real multipole coefficients up to order $m$ as in NCO-1. The real numbers $\lambda$ stay in a bounded interval, including zero, and $\delta$ is arbitrary real. **There is no bound on the multipole coefficients or on how close the rings are to each other.** Keep the ring locations in a fixed compact set with $u>0$.

Consider a sequence of complete smooth toroidal walls of revolution, with regular periodic meridian parametrizations converging in $C^1$ to a legal one of the same type, containing all the sources in the material with uniform positive clearance. Then the full complex zeros of (4) on these walls cannot become dense in parameter with mesh tending to zero. If the parametrizations converge holomorphically on a common complex strip, the total number of distinct real parameter zeros is bounded throughout the sequence. The claims are for fixed $m,N$. By subselection the second applies in particular to the uniformly regular analytic compact families of R970. A single wall suffices.

### Analytic curve selection used below

We include an argument for the needed basic open version of real analytic curve selection (the general local lemma is also used in R1697). If strict inequalities in finitely many real analytic germs at the origin hold at nonzero points tending to zero in a finite-dimensional real space, they hold for $0<t\ll1$ on a nonconstant real arc analytic up to $t=0$ with value zero there. The one-dimensional case is the fixed sign on one side after removing leading powers. In higher dimension, pass to a convergent sequence of directions. Discard inequalities already strict at zero and choose the last coordinate axis nonparallel to the limiting direction and avoiding the zero sets of the first nonzero homogeneous parts of all remaining germs. Write the variables as $(y,x)$ with $x$ last. Include $C^2|y|^2-x^2>0$ for sufficiently large $C$ so the subsequence satisfies it. By Weierstrass preparation the local signs are those of polynomials $P_i(y,x)$ in $x$ with real analytic coefficients and constant leading signs, absorbing the signs of all units. The added bound keeps an admissible $x$ small whenever $y$ is small.

Existence of such an $x$ for given $y$ is a finite Boolean condition on signs of real analytic functions of $y$. Here are details to avoid an additional projection theorem. The product $Q=\prod P_i$ has two real roots bounding every admissible interval, because of the added constraint. There exists a point with all signs positive exactly when some real root of $Q_x$ has all those signs, by Rolle's theorem between adjacent distinct roots of $Q$. For each $g=\prod P_i^{a_i}$, $a_i=1,2$, the sum of $\operatorname{sign}g$ over distinct real roots of $Q_x$ is the signature of the real symmetric matrix
\[
             \left[\sum_\xi \xi^{j+l}g(\xi)\right]_{0\le j,l<\deg Q_x},
\]
where $\xi$ runs through the complex roots of $Q_x$ with multiplicity. Indeed the quadratic form evaluates real polynomials at these roots. Interpolation gives independent real variables at distinct real roots and complex variables at one member of each conjugate pair. Each complex pair contributes zero signature and multiplicities give positive factors at the real roots. The entries are analytic by the power sum identities. The signature can be determined by finitely many sign tests on analytic expressions by symmetric elimination and clearing denominators (a nonzero off-diagonal entry allows a sum of two basis vectors as a nonzero diagonal pivot if necessary). The identity $\mathbf1_{s>0}=(\operatorname{sign}s+\operatorname{sign}^2s)/2$ thus gives the required count of roots.

The projection in $y$ is open by strictness. Remove identically vanishing sign tests, perturb each member of the projected sequence slightly within that open set to avoid all remaining zero sets, and pass to a subsequence with fixed signs. Induction gives an analytic arc $y(t)$ along which the required projected condition holds. Along this arc a root of $Q_x$ with the desired signs can be chosen analytic after a finite power substitution. Indeed the local plane analytic curve parametrization of the monic polynomial in $(t,x)$ gives finitely many branches with the first coordinate a power after a local change of parameter, covering the roots for small positive $t$. Here all roots tend to zero since the prepared polynomials specialize to signed powers at zero. Of the finitely many determinations, one is real and satisfies the signs infinitely near zero. The imaginary part then vanishes identically and the real analytic signs persist for all small positive parameters. The resulting lifted arc proves the claim.

### Compactness after physical normalization

We use the following consequence for a real analytic family of Helmholtz fields $F(\eta)$ with a finite tuple of real parameters near $\eta_0$. Let the fields be real analytic on a fixed connected open spatial domain, with parameter expansions converging locally in every smooth norm. In the application they also converge on sufficiently small complex thickenings of compact receiver sets. Fix a nonempty ball $B_0$ compactly contained in the domain and set $d(\eta)=\|F(\eta)\|_{L^2(B_0)}$. For every compact receiver set and each fixed number of derivatives,
\[
                     \|F(\eta)\|_{\rm receiver}\le C d(\eta)         \tag{5}
\]
near $\eta_0$, where for complex thickenings one uses a smaller one on which all continuations are from the real domain.

To prove this, first take the squared receiver norm $A(\eta)$ to be the integral of the squared absolute value on a larger compact neighborhood (real or complex as appropriate) with nonempty interior. Both $A$ and $d^2$ are real analytic. If the bound fails with $d>0$, use the strict inequalities $s>0,\ d^2>0,\ s A>d^2$ at points tending to $(0,\eta_0)$. Curve selection gives an analytic arc. The first nonzero Taylor coefficient of $F$ on $B_0$ has positive $L^2$ norm there; all lower coefficients vanish throughout the domain and its indicated complex continuation by uniqueness. Thus $A/d^2$ stays bounded along the arc, impossible. When $d=0$ the estimate is automatic. Interior estimates for real Helmholtz fields and the local mean value and derivative bounds for holomorphic functions on complex balls give (5).

It follows that normalized fields with $d>0$ have convergent subsequences locally on the real domain and on smaller complex receiver neighborhoods whenever the parameters converge. The limit is nonzero on $B_0$. Moreover **each such limit is a positive multiple of a first nonzero coefficient along one real analytic parameter arc**. If $F_j/d_j\to V_0$ on $B_0$ and $d_j\to0$, apply curve selection in $(s,\tau,\eta)$ to
\[
                  s>0,\quad \tau>0,\quad
                  \|F(\eta)-\tau V_0\|_{L^2(B_0)}^2<s^2\tau^2
\]
at $(0,0,\eta_0)$, using $\tau_j=d_j$ and suitable $s_j\downarrow0$. The expansions along the selected arc give the statement by comparing leading orders. If $d(\eta_0)>0$ use the value itself. Equality extends to the connected spatial domain. The argument requires no coefficientwise bound after the physical normalization.

### Application to collisions and wall limits

For any sequence in (4) pass to convergent subsequences of the finitely many locations, gains and phases modulo $2\pi$. Multiply (4) by the reciprocal of the Euclidean norm of the coefficient vector including the incident coefficient one. This makes a bounded parameter family $F=t p+i e^{-i\delta}(s_q+\lambda H\widehat q)$, $t>0$ possibly tending to zero. All zeros are preserved. Take small closed solid torus neighborhoods of the distinct limiting source circles, pairwise disjoint and strictly inside the limiting material. In their connected common exterior the kernels and the parameter dependence are analytic for nearby locations, including collisions. This follows directly by integration over the source azimuth with a uniformly positive distance on each compact receiver set, which also permits local complex continuation through compact portions of the receiver wall. Normalize by the positive $d$ in (5); $t p$ cannot be canceled identically in the exterior by the decaying spherical terms.

Every normalized limit is therefore a nonzero field of the form
\[
                t_*p+i e^{-i\delta_*}(s_{q_*}+\lambda_* H\widehat{q_*}),
                                                               \tag{6}
\]
where $q_*$ is a real finite multipole distribution on the limiting circles, possibly of larger finite order. To verify this assertion even when parameters vary simultaneously, expand along the selected arc. At order zero and then at each order preceding the first nonzero one, the lower source coefficients already have zero scattered field in the connected receiver exterior and zero far pattern. Hence the coefficient at the order in question has the form (6) using the phase and gain at the limit, with a new $t$ and new finite multipoles given by differentiating the ring locations. If it vanishes, the nondecaying plane forces $t=0$. The two labelled spherical amplitudes of the remaining expression, apart from the common phase, are
\[
       (1+4\pi C\lambda_*)f,\qquad -4\pi C\lambda_* f,\qquad
           f=\widehat{q_*}/(4\pi),\quad C=2\pi/(ik).
\]
These follow by the standard endpoint integration of a smooth Herglotz density, as in NBL-3. Thus the far pattern and outgoing field vanish, completing the induction. The same expansion at the first nonzero order proves (6).

A dense mesh of exact zeros now makes (6) vanish on the entire limiting wall by uniform convergence. If $t_*\ne0$, divide by it and apply NCO-1. If $t_*=0$, integrate the imaginary scalar Green flux through the limiting exterior. The zero trace gives zero flux, while the amplitudes above give $k\|f\|_2^2$, since $\lambda_*$ is real and $C$ purely imaginary. It follows that $f=0$ and (6) vanishes by outgoing uniqueness, a contradiction.

For the last zero-count assertion, take any allegedly unbounded sequence and use convergence of the holomorphic parametrizations and (5) on a smaller complex neighborhood. The compositions with the normalized fields converge holomorphically near the real parameter circle. The limit is not identically zero by the same contradiction. Its real zeros are finite, and in disjoint small disks around them the nearby number of zeros is bounded by the respective orders by the argument principle. Uniform convergence excludes zeros on the remaining real compact set. This proves the asserted bound, including sequences of highly clustered tests.

**Scope.** In R970 each additional latitude is solved with unrestricted real-source freedom. Under the uniform wall and clearance hypotheses, any attempt to solve unboundedly many distinct latitude tests with bounded $N,m$ fails, regardless of coefficient growth or source collision. The actual smooth-volume control space of R970 remains infinite dimensional. The argument neither gives a uniform bound as $N,m$ increase nor excludes a different pure field with no such source representation.

## NCO-4. Every fixed polynomial source budget fails on shrinking tubes

Use the geometry and real gain hypotheses of NCO-3. Now allow unrestricted real smooth volume sources in the union of at most $N$ meridian disks of radii $\delta_j\downarrow0$, still a fixed distance from the receiver walls and axis. Their number of degrees of freedom within each disk is unrestricted. If the tested latitude sets become dense on the converging walls, then
\[
            \delta_j^L\|q_j\|_{L^1(\mathbb R^3)}
                      \longrightarrow+\infty\qquad\text{for every fixed }L>0 .
\]
The same conclusion holds for an unboundedly increasing number of distinct exact zeros tending to infinity, with no mesh restriction, when the walls converge holomorphically as in NCO-3.

Indeed on a violating subsequence the source mass is $O(\delta_j^{-L})$. Use the meridian measure obtained by including the full azimuthal volume weight $2\pi u\,du\,dh$. Partition between disks if necessary without changing total variation. Taylor-expand the azimuthally averaged spatial kernels in the two real source coordinates about each center through a fixed order $m>L$. The coefficient moments give a real multipole replacement $\widetilde q_j$ supported at those centers with $N,m$ fixed. For the outgoing fundamental solutions and for the complete Herglotz correction the field errors are $O(\delta_j^{m+1-L})$ in a fixed complex neighborhood of the limiting receiver wall and on a fixed exterior ball. This follows by the positive clearance, bounded source housing, and Cauchy estimates or integral Taylor remainder in the source variables. The same conclusion holds for derivatives of real finite measures of any fixed maximal order with a corresponding polynomial bound on the sum of the variations, by expanding the differentiated kernels.

For the finite replacements the exterior ball norm $d_j$ of the full field in (4) with incident coefficient one has a uniform positive lower bound, regardless of their strengths. In the bounded-parameter formulation of NCO-3 this says $t\le C d$. Otherwise apply curve selection to $s>0$, $t>0$, $s t^2>d^2$ at a limit with $s=0$. Along the arc the order of vanishing of the field on the ball would strictly exceed that of $t$. At the latter order the nonzero plane coefficient would be canceled by decaying fields throughout the connected exterior by continuation, impossible. This proof also allows coincident centers and varying bounded real gains.

After division by $d_j$ the field errors therefore tend to zero. The exact original fields and the normalized replacements have the same nonzero limit (6). Dense meshes or the analytic zero count give the same contradiction as in NCO-3. No restriction on angular bandwidth or on auxiliary optical latitude values was used. This is a lower cost for **shrinking** the source control region. It makes no claim of a bound for an arbitrary fixed positive-volume tube.

## NCO-5. Topological form of the meridian support obstruction

In NCO-1 and NCO-2 the compact zero-length set $K$ can in fact be any compact **totally disconnected** meridian set (every connected subset is a point). This permits, for instance, products of compact nowhere dense subsets of the line with positive length, of positive planar area. We give the details because replacing an entire continuum of projection barriers by discrete poles would not be justified.

A nonconstant holomorphic coordinate on the normalization has totally disconnected preimage of $K$: the image of every connected subset is one point, hence the subset belongs to a discrete fiber. On each compact coordinate disk, the finite union of the forbidden closed totally disconnected sets is again totally disconnected. To verify this, a compact metric totally disconnected space has a basis of sets both open and closed. Indeed, the class of a point under chains of steps shorter than $1/n$ is open and closed. The decreasing intersection of these classes is connected: if it split into two disjoint compact parts, for large $n$ the class would lie in two separated neighborhoods, meeting both despite its chain property. Thus the intersection is a point and the classes shrink to it. Now a nontrivial compact connected subset of a finite union would have a nonempty relatively open part lying in one closed piece. A sufficiently small open-and-closed neighborhood of a point in that part, in the closed piece restricted to the connected subset, gives a proper nonempty open-and-closed part of the connected subset. This is impossible. Passing to closures treats arbitrary connected subsets.

For completeness, within a disk one can join any two allowed points by a path avoiding the forbidden set. Work on a slightly larger compact disk where that set is compact. Take the segment between the points. Partition the forbidden compact set into finitely many disjoint compact open-and-closed pieces whose diameters are much smaller than the distance of either endpoint from the set and the distance of the segment from the larger disk's boundary. The preceding basis and compactness supply this partition. Cover each piece by a finite union of small open round disks centered on the piece, with disjoint closures between different pieces, keeping the same diameter margins. Radii can be chosen in general position so that the boundary circles have only transverse pairwise intersections and no triple intersections. Each connected component of the resulting union has an outer boundary made of circular arcs forming a simple closed curve, as is seen by following the boundary at each transverse intersection. Fill its holes and retain only the outermost such closed regions. They are pairwise disjoint, still have the small diameter bound since filling stays in the convex hull, and their outer boundaries miss the forbidden set. Neither endpoint is in them. Replace each portion of the segment from first entry to last exit in any such region by a joining path on its outer boundary, ignoring regions bypassed by an earlier replacement. The detours remain in the larger disk. A finite chain of coordinate disks gives path connectedness on the normalization. No open arc is contained in a totally disconnected closed set. These facts replace exactly the two uses of the zero-length assumption in NCO-1. All the locally constant marking arguments and measure bounds there apply without change.

Thus a successful common-phase real source representation of the indicated kind must carry a nontrivial continuum of projected singular support in any allowed compact meridian control set. The assertion concerns a necessary property of a representing support, not a claim about the minimal analytic singularities of every equivalent layer.

## NCO-6. Escape to a real end, and a uniform obstruction even for positive-volume sources

There is a second way to finish NCO-1, which also handles certain genuine smooth volume controls without bounding the source strengths. First we establish the following fact about its entire quadrature.

**Real end of every component.** Let $W=\cos(kz+\delta)+G$ with $G$ even in $r$, real on the real section, a Herglotz field of compact-spatial-source density as in NCO-1. Every irreducible complex curve component of $W=0$ containing a regular real wall arc also contains an unbounded **real** zero arc at bounded height, with $|r|\to\infty$.

Use the two parameters $\epsilon$ of NCO-1. The harmonic minimum argument there, applied to $W$ alone, shows that at least one $T_\epsilon$ takes arbitrarily large positive real values. At such points the estimates for $W$ alone show $S\asymp M$, $z$ real and within $O(1/M)$ of a zero $z_0$ of the plane cosine. Choose one sufficiently large value $T_0$ with $r\ne0$, using openness and isolation of axis hits. Now keep this $z_0$ fixed. For every real $T\ge T_0$ and $|z-z_0|\le c$ with fixed $0<c<\pi/(3k)$, insert $r^2=T-(1-\epsilon)z^2$ in $G$. By evenness the resulting function is holomorphic. It satisfies the uniform estimate
\[
       |G|\le C/\sqrt{T+\epsilon z_0^2}.
\]
Indeed the perturbed squared distances differ from $T+\epsilon z_0^2$ by $O(\sqrt{T+\epsilon z_0^2})$, and the square roots therefore have bounded imaginary part. This includes crossing the axis and all fixed source derivatives. Rouché's theorem on this disk gives exactly one simple zero $z(T)$ of the perturbed cosine, real by conjugation. At $T_0$ it is the given root. The simple root depends analytically on $T$ along the entire real ray. Lift $r^2=T-(1-\epsilon)z(T)^2$ from the given initial sign of $r$, using complex detours around the isolated zeros of this analytic function on a finite interval. It is strictly positive for all sufficiently large real $T$. The continued germ stays on the original component and eventually has real signed radius tending to positive or negative infinity. The implicit equation can equivalently be solved for $z$ at fixed large signed $r$ since on this end the correction and its fixed-height derivative are $O(1/|r|)$. This proves the assertion.

**Fixed markings on that end.** A real branch with bounded $z$ and $r\to+\infty$ or $-\infty$ has $A_y,B_y$ real, both comparable to $r^2$, with gap $4|r|u$ in absolute value. The physical short period is $O(1/|r|)$ and a companion is $O(\log |r|/|r|)$, locally uniformly for $y$ in any compact real region off the axis. Write $a_0=\min(A_y,B_y)$ and $b_0=\max(A_y,B_y)$. For the companion use the arc from $0$ to $a_0$, which up to a constant is
\[
             \int_0^1\frac{\cos(k\sqrt{a_0}v)}
                  {\sqrt{1-v^2}\sqrt{b_0-a_0v^2}}\,dv .
\]
The absolute denominator has a lower bound $c |r|\sqrt{1-v^2}\sqrt{1-v^2+1/|r|}$, giving the stated estimate. It persists for the same analytic labels in a fixed small complex source neighborhood since the relative gap is controlled from below by $u>0$ and $\Im\sqrt{a_0}$ stays bounded. Cauchy bounds thus cover finite source derivatives. Any marking transported by a **fixed compact path** to this end has bounded integer coefficients on the compact source set. They do not change during travel along the real ray in the indicated real bases. Consequently the continued cosine term tends to zero there. This argument needs no assertion about a sequence of markings on unrelated paths. It provides a shorter alternative to the splitting argument of NCO-1 by continuing to a single real end on the same component, avoiding the deleted set as in NCO-5.

### Shrinking supports of unrestricted strength

Let $K_*$ be any compact totally disconnected meridian subset of $u>0$. Consider actual R970-type fields
\[
         U_j=p+i e^{-i\delta_j}(s_{q_j}+\lambda_j H h_j),\qquad
                      h_j=\widehat q_j ,
\]
where $q_j$ are real smooth compact axisymmetric volume sources, supported in meridian neighborhoods of $K_*$ shrinking to it, the gains are real and bounded, and the phases are arbitrary. Assume that $h_j$ are bounded in angular $L^2$ and converge weakly to a compact-spatial-source density, including as examples a fixed spherical polynomial or zero. Let regular candidate meridian arcs at positive distance from $K_*$ and the axis converge in $C^1$ on a compact interval to a regular arc. Then it is impossible for the **whole** complex trace to vanish on each such arc. No norm bound on the volume sources is required.

Pass to convergent phase and gain subsequences. The real quadratures $W_j=\Re(e^{i\delta_j}U_j)$ are entire,
\[
                   W_j=\cos(kz+\delta_j)-\frac{k}{16\pi^2}Hh_j ,
\]
using the three-dimensional fundamental solution. Indeed the real sources give real $Hh_j$ on real points. Weak angular convergence implies convergence uniformly on every complex compact with derivatives by compactness of the families of plane kernels in angular $L^2$. Thus $W_j\to W_*$ of the type above. The limiting real arc lies on $W_*=0$. Some point of the arc is regular for $W_*$: otherwise both its Cauchy data vanish on the corresponding open surface, contradicting that it is nonzero. Nonvanishing follows also directly by decay of the Herglotz term on real rays. Take the component there and its unbounded real arc just proved.

On the normalized component choose a **fixed finite path** from the base germ to a point of that real end with sufficiently large signed radius. Avoid $r=0$, the two forbidden projection sets of $K_*$ and the discrete singular and critical points of the reduced component as needed. This is possible by NCO-5. Here the defining $W_*$ has multiplicity one along the component since its gradient is nonzero at the base, so its gradient zeros there are isolated as well. The path has a positive margin from all forbidden values by compactness. At the endpoint $z$ is uniformly near a fixed plane cosine zero and $W_{*,z}\ne0$.

The path lifts to nearby zero paths of $W_j$ for all sufficiently large $j$. Explicitly, cover it by finitely many implicit graph boxes where one partial derivative of $W_*$ is nonzero and subdivide the path into segments lying inside the smaller boxes with overlapping endpoints. On smaller closed base-coordinate disks the simple graphs persist uniquely by uniform convergence and the implicit function theorem. At each common endpoint the nearby graphs represent the same germ by uniqueness in a still smaller box, allowing the joining point to move. The starting graph contains the nearby actual zero arc by uniqueness. At the final signed radius one obtains the unique nearby root in $z$, real by conjugation. The entire lifted path stays away from the projected support of $q_j$. Hence $V_j=\Im(e^{i\delta_j}U_j)$, continued as in NCO-1, vanishes along that path and as a germ at the last point. This is analytic continuation of the actual zero germ. It does not follow from a finite sample.

The endpoint can be chosen sufficiently far that the $W_j$ graphs then continue for **all** larger absolute real radii close to the corresponding plane cosine zeros. In fact uniformly for $|\Im z|\le1$ at real $r$,
\[
                 |Hh_j(r,z)|\le C\|h_j\|_2 (1+|r|)^{-1/2}.
\]
Average in azimuth to obtain the Bessel factor $J_0(k r\sqrt{1-t^2})$, $-1\le t\le1$. Its bound $C(1+|x|)^{-1/2}$ follows from the integral of $e^{ix\cos v}$ by cutting out intervals of length $|x|^{-1/2}$ at stationary endpoints and integrating by parts once elsewhere. Squaring the bound and integrating against $dt$ uses $\int_{-1}^1(1-t^2)^{-1/2}dt<\infty$. Cauchy–Schwarz proves the claim. A fixed small disk around each nearby simple cosine zero therefore contains exactly one perturbed zero for every radius on the end. It is real, varies continuously, and approaches the plane zero. The continued $V_j$ must vanish along the whole real arc by the identity theorem. But for **each fixed $j$** the marked source term tends to zero there by the fixed-marking estimate, and the gain correction tends to zero by the displayed angular bound. The plane sine has absolute value tending to one. This contradiction proves the claim.

This rules out an exact shrinking-volume realization with compatible weak angular limit in the indicated class, even if one changes the full source at every step. For instance the local Runge targets in the real quadrature of R970 can be taken from a finite family of spherical polynomials by approximation and a partition of unity. Approximating them in angular norm, shrinking the core and requiring actual full zero walls would contradict this result. A genuine nonpolynomial smooth angular limit need not be of compact-spatial-source type. No passage from finite zero sets to exact zero germs under unbounded strengths, and no shrinking of a fixed positive-volume core of an unknown exact solution, is justified here.

## NCO-7. Remaining obstruction for the full problem

The failed construction attempts are distinct. Keeping finitely many ring locations and finite orders fails even with unbounded coefficients. Allowing arbitrary smooth controls on shrinking tubes under any polynomial strength budget still fails, and with the weak angular limit in NCO-6 even unrestricted strengths cannot support exact zero arcs throughout the shrinking sequence. The real-source hypothesis gave a global entire quadrature. It does not follow from the Dirichlet or Sommerfeld condition for a general complex layer. Even when one quadrature is entire, connected projection barriers of a fixed volumetric source can separate the base germ from its real end. Analytic continuation of the *restricted* zero germ across a barrier does not establish continuation of the source representation there. R998 supplies a true mixed experiment, not a path whose limiting source has the assumptions above. Its belt cannot be identified with a nonzero compact-spatial-source density by angular analyticity. These are barriers to the attempted construction and do not settle the original axial strict nesting question.

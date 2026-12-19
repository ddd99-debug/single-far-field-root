Run_id: 20261219T035840Z_961054940edd. Statement: At any base real rank-one one-lower-level match subject to the structural inputs in Lemma 1, in fixed axial coordinates and for the same single unit plane and frequency, there are a $C^8$ graph neighborhood, finite $N$ and $C<\infty$ such that any two smooth axial matches of the same branch there satisfy
\[
 \|h_A\|_{L^1(\partial A_*)}+\|h_B\|_\infty
       \le C\|P_N(f_1-f_2)\|_2,                                       \tag{L7}
\]
\[
 \max_{D=A,B}\|h_D\|_\infty
       \le C\left(\|P_N(f_1-f_2)\|_2+
                        \sum_{p_i\in Z_{A,*}} |h_A(p_i)|\right).         \tag{L8}
\]
Here $h_D$ is the difference of the two normal graph functions on the base wall. $Z_{A,*}$ consists only of the base inner poles where the pressure of the entire real projection vanishes. Thus even with polar zeros, finitely many complex axial far coefficients distinguish these nearby pairs. The sup norm Lipschitz estimate without polar terms is claimed when $Z_{A,*}$ is empty. This does not assert existence or isolation of any match.. Proof:
# Lemma 1. Real projection and its boundary zeros

## statement
Fix the origin and axis, $d=e_z$, $k>0$ and only the incident $p=e^{ikz}$. Use bounded connected open materials $\bar A\subset B$ in three dimensions with connected exteriors and smooth compact connected embedded one-sided walls. Both are coaxial and meet the axis in open material. For each, the exterior Helmholtz total $U_D$ has zero Dirichlet data and $U_D-p$ is Sommerfeld outgoing. Assume the full complex far fields in the $e^{ik|x|}/|x|$ convention coincide, denoted by $f$. We work on the one-lower-level, real rank-one branch with the following frozen inputs, stated explicitly to delimit this local result.

* There is just one axial Dirichlet eigenvalue below $k^2$ in the shell $\Omega=B\setminus\bar A$, counting multiplicity. In the full real axial eigenspace at $k^2$ the components of $u=U_A|_\Omega$ form a basis. The real rank of
\[
 g_v(\omega)=-\frac1{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}\gamma_D v(y)\,dS_y
\]
is one. Here $\gamma_D$ differentiates from the shell along the material-outward unit normal $\nu_D$.
* Use the following additional structural facts at the **base** match. The open positive-radius meridian of the shell is a Jordan disk bounded by the two pole-to-pole arcs and two free axial intervals. The real projections of $u$ by any unit phase have as zero set inside this meridian one properly embedded smooth line. Divided by the positive ground state, each such projection has a continuous boundary value with exactly two distinct boundary zeros. The complex pressures $q_D=\partial_{\nu_D}U_D$ never vanish, and $\Im(\bar q_D\partial_\tau q_D)\ne0$ on the open generating arcs with arclength tangent $\tau$.

These are the structural inputs of the G4 and boundary theorems in the frozen library (research/cb3d-n2-20261217/review-g4 and research/cb3d-n2sv-20261217/review-boundary). All comparisons below use the first bullet for each match. We prove a local implication under the stated inputs.

There is a unit phase $\alpha$, determined up to sign, with
\[
 \alpha f(\omega)=-\overline{\alpha f(-\omega)},\qquad
 W(x)=\Re(\alpha p(x))+\frac{ik\alpha}{4\pi}
             \int_{\mathbb S^2}e^{ik\omega\cdot x}f(\omega)\,d\omega .          \tag{L1}
\]
This $W$ is a nonzero real entire solution equal to $\Re(\alpha U_D)$ on both respective exteriors and zero on both walls. At the base, $r_D=\partial_{\nu_D}W$ has only simple zeros in normalized cumulative area $t$ from south to north, including one-sided simplicity at polar zeros. There are at most two such zeros over both walls in the meridian.

## proof

The second Green identity with a plane wave in the shell gives the same $g_v$ on either wall. Rellich uniqueness and continuation give $U_A=U_B$ on the exterior of $B$, hence the shell derivative of $u$ on either wall equals the respective physical pressure. Rotation invariance and uniqueness give axial fields. Take the phase for which $\Re(\alpha u)$ spans the kernel and write $\alpha q_D=r_D+i s_D$ for now. Extending each exterior total by zero gives
\[
 \alpha U_D^0=\alpha p-(C_D+iJ_D)(r_D+i s_D)
\]
with cosine and sine layers of the outgoing kernel $e^{ik|x-y|}/(4\pi|x-y|)$. The distributional sources under $\Delta+k^2$ are $(r_D+i s_D)dS$ on both sides and the difference is entire outgoing. Thus $\alpha f=i g_{\Im(\alpha u)}$, giving the antipodal relation by reality of $s_D$. The outgoing layer of $r_D$ vanishes outside the material by its zero far field. Taking real parts there gives $\Re(\alpha p)+J_Ds_D$ as the entire extension. Indeed integrating the plane kernel over the unit sphere gives $4\pi\sin(k|x-y|)/(k|x-y|)$, which yields precisely (L1). The sine layer is $O(|x|^{-1})$, so this extension is nonzero. Continuity and exterior differentiation identify the wall values and derivatives.

At the base let $\phi$ be the ground state. The boundary limit on wall arcs including endpoints is $r_D/\gamma_D\phi$ by smooth normal division and Hopf's lemma. On an open arc the identity $\Im(\bar q_D\partial_\tau q_D)=r_D\partial_\tau s_D-s_D\partial_\tau r_D$ proves simplicity at a zero. We give the pole argument (compare the frozen real rank-one manuscript, research/cb3d-n2of-20261218/review-rank, Lemma 3). Near a pole take axial coordinate $Z$ centered there. The tangent plane is horizontal by rotation, so the wall is a smooth even graph $Z=h(\rho)=O(\rho^2)$ in signed radius. The first nonzero homogeneous term of the analytic $W$ has degree $m\ge1$ and is harmonic and axial. It equals $cR^m P_m(Z/R)$ with $c\ne0$, $R^2=Z^2+\rho^2$, by the ordinary spherical harmonic equation, with $P_m$ the Legendre polynomial. Its $m$ roots are distinct and interior to $(-1,1)$ by orthogonality. The trace forces $P_m(0)=0$, so $m$ is odd, and $r_D=0$ at the pole forces $m\ge3$.

Each of the $(m-1)/2$ Legendre roots strictly to the shell side of the tangent plane produces a distinct nodal arc in the open shell meridian tending to this pole. Divide the Taylor series by $R^m$ in $(R,Z/R)$ and apply the implicit function theorem at the simple root. The other boundary zero of the quotient also receives at least one end. At a pole this follows by the same argument, and at a free-axis zero the leading axial harmonic has degree at least one with a simple interior root, now with no adjacent wall. At an open wall zero the quotient is smooth and has nonzero tangential derivative, giving an arc by the implicit function theorem. Each disjoint arc approaching the boundary takes up a distinct end of the one proper line, since its inverse image in a line parametrization contains a tail escaping every compact interval. Hence $m=3$. The cubic $c(Z^3-3Z\rho^2/2)$ gives $r_D=\pm(3c/2)\rho^2+O(\rho^3)$ on the wall. The area from that pole divided by wall area is $\pi\rho^2/|\partial D|+O(\rho^4)$, since area is $2\pi\rho\,dl$ for meridian arclength $l$. Smooth axial scalars are smooth in $\rho^2$ here. This proves the asserted simplicity including the endpoint.

# Lemma 2. Shape estimates in the area norm and independence at points

## statement
Take a fixed smooth wall $\Gamma=\partial A_*$ of the base match, with normal $\nu$. Let $A_j$ be smooth normal graphs $Y_j(y)=y+a_j(y)\nu(y)$ sufficiently close in $C^8(\Gamma)$, $j=1,2$. Put $h=a_1-a_2$, with norms on the fixed wall. For the single-material scattering problems there are uniform bounds
\[
 \|f_1-f_2\|_{L^2(\mathbb S^2)}
     +\|U_{A_1}-U_{A_2}\|_{C^0(K)}\le C_K\|h\|_{L^1(\Gamma)}                 \tag{L2}
\]
on any fixed compact $K$ in the base exterior, after shrinking the neighborhood for $K$. Also
\[
 f_1(\omega)-f_2(\omega)=\int_\Gamma h(y)\mathcal K_{12}(\omega,y)\,dS_y,
\quad
 \mathcal K_{12}(\omega,y)\longrightarrow
   -q_*(y)\partial_{\nu_y}G_*^\infty(\omega,y)                                \tag{L3}
\]
uniformly as both graphs tend to the base. Here $q_*$ is the base exterior pressure, $G_*$ is the outgoing exterior Dirichlet Green kernel of $-\Delta-k^2$, and infinity means the far coefficient in its first argument. For finitely many distinct wall points $p_i$ the functions $\partial_{\nu_y}G_*^\infty(\cdot,p_i)$ are complex linearly independent.

## proof

We detail the PDE facts used for the moving walls. Truncate by a fixed large sphere with the exact outgoing Dirichlet-to-Neumann operator $\Lambda$ there. For totals the outer data for $\partial_n-\Lambda$ are $(\partial_n-\Lambda)p$. Extend the normal graphs by a smooth collar cutoff times the displacement, identically zero near the sphere and away from the wall. This gives diffeomorphisms near identity. On the fixed truncated exterior with zero inner trace the weak operator has bounded inverse at the base. Indeed the boundary term is $-\Lambda$ and differs compactly in the form from that for Laplace decay. On spherical harmonics of order $l$ the multipliers for radius $R$ are $k(h_l^{(1)})'(kR)/h_l^{(1)}(kR)=-(l+1)/R+O(1/l)$ by fixed-argument Hankel asymptotics (or its adjacent-order recurrence). Thus the difference is compact from $H^{1/2}$ to $H^{-1/2}$, the volume mass term is compact, and the Laplace form is coercive by Poincaré and the nonnegative outer contribution. The kernel is zero by exterior uniqueness. Pullback changes the volume coefficients continuously and differentiably in operator norm along straight graph paths, by the Jacobian and inverse derivative formulas. The inverse stays bounded and differentiable by the inverse identity.

In particular pulled-back solutions converge in $H^1$ and are differentiable there along a smooth path. On a smaller collar they converge in $C^1$ up to the wall, uniformly also for incident planes with direction on the sphere. To spell out this regularity step, the pulled-back divergence coefficients are uniformly elliptic and converge in $C^6$, the inner data are zero, and local Dirichlet $H^m$ estimates on nested collars give uniform bounds through $m=5$ from the $H^1$ bound by iteration. Compact embedding gives the convergence, including along any converging sequence of directions. Higher regularity of the derivative for each smooth path follows by differentiating the pulled-back equation with the same local estimates. Interior convergence away from the wall follows similarly. These arguments apply also to scattered fields with smooth incident point sources separated from the wall, by subtracting a cutoff lifting of the smooth Dirichlet data. All estimates are uniform over compact source sets disjoint from the shrinking collar.

Let $Y_\theta=Y_2+\theta h\nu$ and let $G_\theta$ denote the corresponding Green kernel, the free fundamental solution plus its scattered field. Bilinear Green identities give reciprocity $G_\theta(x,y)=G_\theta(y,x)$ since the outgoing outer pairing vanishes. The far coefficient $G_\theta^\infty(\omega,y)$ equals the total at $y$ for incident $e^{-ik\omega\cdot y}/(4\pi)$. Indeed by reciprocity take the source $x$ to infinity in the free plus scattered decomposition. The rescaled incoming kernel converges smoothly on a fixed wall collar to this plane, and the solution bounds above give convergence up to its wall normal derivative. Thus $\partial_{\nu_y}G_\theta(x,y)$ for $x\in K$, and its far counterpart, have the required uniform bounds and continuity after pullback.

Differentiating the total at fixed spatial points gives an outgoing Helmholtz solution with wall value $-h(y)(\nu(y)\cdot\nu_\theta(Y_\theta y))q_\theta(Y_\theta y)$. Indeed subtract the transport derivative from the pullback derivative, whose trace is zero. The gradient at the wall is normal. Differentiation commutes with the equation on compact interior sets and with the fixed outer radiation operator and far map by the outer trace representation. The Dirichlet solution for smooth datum $b$ is the integral of $b\,\partial_{\nu_y}G_\theta$ by Green's identity, since the exterior domain normal points opposite to the material normal. Integrating the shape derivative in $\theta$ proves (L2) and (L3), with the kernel given by the averaged product of the negative pressure, normal dot product, surface Jacobian and far Green derivative. No derivative of $h$ enters this bound. Nothing requires the path to consist of matches.

If a combination with coefficients $c_i$ of the far functions vanishes, the same combination of $\partial_{\nu_y}G_*(x,p_i)$ vanishes throughout the exterior by Rellich and continuation. These are outgoing solutions in $x$ by taking the source derivative up to the wall, justified by reciprocity and smooth dependence away from the diagonal as above. For every smooth source compactly supported in the open exterior, integration against this identity gives $\sum c_i\partial_\nu v(p_i)=0$ for its outgoing zero-trace solution $v$, by reciprocity and Green representation. This holds also for smooth sources supported up to the wall in a fixed bounded region. Approximate in $L^4$ by sources away from the wall. The truncated inverse gives $H^1$ convergence and local Dirichlet $W^{2,4}$ estimates then give $C^1$ convergence on a smaller closed collar (use $H^1\subset L^4$ on the bounded truncation). Apply this to $(-\Delta-k^2)v$ for arbitrary smooth compactly supported $v$ on the closed exterior with zero trace. Its normal values at the distinct points are arbitrary by local collar cutoffs, so all $c_i=0$.


# Lemma 3. Uniform division and angular tails

## statement
Consider two matches near the base of Lemma 1, indexed by $j=1,2$ and given by smooth axial normal graphs $a_{D,j}$ in a sufficiently small $C^8$ neighborhood of the two base walls. Let $h_D=a_{D,1}-a_{D,2}$, $F=f_1-f_2$. Denote by $P_N$ the orthogonal projection to axial spherical harmonics of degrees $0,\ldots,N$. There are consistent sign choices of the phases in (L1), an integer $l_0$ and $\epsilon_N\to0$ such that on any fixed closed ball containing the walls and collars, for $N\ge l_0$,
\[
 \|W_1-W_2\|_{C^2}\le C\|P_N F\|_2 +\epsilon_N\|F\|_2 .                   \tag{L4}
\]
For the base pole zeros $Z_{D,*}$ of $r_D$,
\[
 \|h_D\|_\infty\le C\left(\|W_1-W_2\|_{C^2}
                   +\sum_{p_i\in Z_{D,*}}|h_D(p_i)|\right).             \tag{L5}
\]
For a sequence of such comparisons tending to the base and $b>0$ varying along it, if $\|W_1-W_2\|_{C^2}=o(b)$, then away from neighborhoods of the base pole zeros $h_D/b\to0$ uniformly. In each sufficiently small fixed pole neighborhood it is a function of one sign plus a uniformly $o(1)$ error, with sign allowed to vary between comparisons.

## proof

The base far field is nonzero by exterior uniqueness for zero far field and the nowhere vanishing incident trace. Fix one nonzero coefficient $f_{*,l_0}$ in a real orthonormal Legendre basis. Nearby it stays away from zero by (L2). By the antipodal relation, $\alpha f_{l_0}$ is purely imaginary for even $l_0$ and real for odd $l_0$. Fix the sign, so that $\alpha$ is a fixed unit constant times $\overline{f_{l_0}}/|f_{l_0}|$. The phase difference is bounded by $C\|P_N F\|_2$ for $N\ge l_0$. The integral in (L1) maps angular $L^2$ compactly into $C^m$ on the ball for every fixed $m$, by the uniform bounds on the differentiated kernels through order $m+1$. On the axial subspace its composition with $I-P_N$ therefore tends to zero in norm, by weak convergence to zero of unit-bounded tails. This proves (L4) since the far fields stay bounded. It also gives convergence of the individual $W_j$ to the base in every fixed $C^m$.

On a base wall with point $y$ and normal $\nu$, put $Y_j=y+a_{D,j}\nu$. The two exact zero traces yield
\[
 R h_D=B,\qquad
 R=\int_0^1\nabla W_1(Y_2+\theta h_D\nu)\cdot\nu\,d\theta,\qquad
 B=-(W_1-W_2)(Y_2).                                                   \tag{L6}
\]
As functions of the base area parameter, $R$ tends to $r_D$ in $C^1$ and $\|B\|_{C^1}\le C\|W_1-W_2\|_{C^2}$. Indeed the corresponding convergence and bound first hold on the surface in $C^2$ by composition. At a pole the pullback of any axial scalar to signed radius is even, with radial derivative bounded by $\rho$ times a second derivative bound. Divide by $|dt/d\rho|\asymp\rho$, using continuity at zero by the second derivative limit. Elsewhere the area chart is regular irrespective of height reversals.

Use small disjoint intervals around the simple base zeros, with $|R'|\ge c>0$ on them. Outside, $|R|$ is bounded below. At interior zeros the nearby $R$ has a zero in the interval by its endpoint signs. Whenever $R$ vanishes in a chosen interval, so does $B$ there at the same point, and the mean value estimate gives $|h_D|\le\|B'\|_\infty/c$ throughout by continuity. At an endpoint interval where $R$ has no zero use the coordinate $s$ increasing from the pole. Then $|R(s)|\ge |R(0)|+cs$ since $R$ and its inward derivative have the same sign there by comparison at the nonpolar end. Thus
\[
 h_D(s)=\frac{B(0)}{R(s)}+\frac{B(s)-B(0)}{R(s)} .
\]
The first term has one sign and magnitude at most $|h_D(0)|$, and the second is bounded by $\|B'\|_\infty/c$. This proves both assertions.

# Theorem. Two-pair finite observations, with an area estimate at the inner poles

## statement
At any base real rank-one one-lower-level match subject to the structural inputs in Lemma 1, in fixed axial coordinates and for the same single unit plane and frequency, there are a $C^8$ graph neighborhood, finite $N$ and $C<\infty$ such that any two smooth axial matches of the same branch there satisfy
\[
 \|h_A\|_{L^1(\partial A_*)}+\|h_B\|_\infty
       \le C\|P_N(f_1-f_2)\|_2,                                       \tag{L7}
\]
\[
 \max_{D=A,B}\|h_D\|_\infty
       \le C\left(\|P_N(f_1-f_2)\|_2+
                        \sum_{p_i\in Z_{A,*}} |h_A(p_i)|\right).         \tag{L8}
\]
Here $h_D$ is the difference of the two normal graph functions on the base wall. $Z_{A,*}$ consists only of the base inner poles where the pressure of the entire real projection vanishes. Thus even with polar zeros, finitely many complex axial far coefficients distinguish these nearby pairs. The sup norm Lipschitz estimate without polar terms is claimed when $Z_{A,*}$ is empty. This does not assert existence or isolation of any match.

## proof

First prove the inner area estimate of (L7). If it failed, for arbitrarily large integers $n$ we could choose comparisons in neighborhoods shrinking to the base with $b=\|h_A\|_1>0$ and $\|P_n F\|_2<b/n$. By (L2) and (L4),
\[
 \|F\|_2\le C b,\qquad \|W_1-W_2\|_{C^2}=o(b).
\]
Take a weak-star converging subsequence of the real measures $h_A\,dS/b$ on the base inner wall, of total variation one. By Lemma 3 the limit is supported on $Z_{A,*}$ and has total variation one. Indeed, if there are no such points the uniform convergence to zero is already impossible. Otherwise choose fixed small disjoint polar intervals and pass to a subsequence fixing the signs in the last assertion of Lemma 3. A continuous function of modulus at most one equal to those signs on the respective closed intervals pairs to $1+o(1)$ with the measures, since their densities are uniformly negligible off the intervals and the sign errors are uniformly negligible inside. The limit thus has the form $\sum c_i\delta_{p_i}$ with $\sum |c_i|=1$.

By (L3) the normalized differences $F/b$ converge uniformly on the sphere to
\[
 -\sum_i c_i q_*(p_i)\partial_{\nu_y}G_*^\infty(\cdot,p_i).
\]
Uniformity follows since the limiting continuous kernel sections form a compact family in $C(\partial A_*)$. Every fixed-degree axial coefficient of the limit vanishes by construction, and the limit is axial. This contradicts Lemma 2 and the nonvanishing **complex** base pressure. Hence the area estimate holds with some finite $N$, which we may increase to at least $l_0$.

For the outer wall take $K$ a fixed compact collar around it in the base inner exterior. The two inner totals vanish on their own respective outer walls by the matching assumption. At each base outer point, divide the difference of those trace equations as in (L6), now using the **complex** field $U_{A_1}$ in the averaged normal derivative. This average converges uniformly to $q_{B,*}$ by interior $C^1$ convergence in Lemma 2 and equality with $U_{B,*}$ outside the base outer wall. Its modulus is uniformly bounded below. Therefore $\|h_B\|_\infty\le C\|U_{A_1}-U_{A_2}\|_{C^0(K)}\le C'\|h_A\|_1$ by (L2), proving (L7). Finally (L4), (L2) and (L7) control $\|W_1-W_2\|_{C^2}$ by $C\|P_N F\|_2$, so (L5) proves (L8). The area estimate already gives injectivity by continuity of the graphs. No estimate here divides an unknown inner pole value by a uniformly nonzero real derivative.


Use AGENTS.md to verify the above proof for the statement.
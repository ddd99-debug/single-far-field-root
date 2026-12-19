# A test of the centre inequality with arbitrary finite point profiles

This is a reverse test for the proposed construction. Its negative conclusions concern a generic housing and a specific small-aperture regime, not all admissible pairs. A point profile is never counted as a physical obstacle. The sources are the proof of R1293 for transfer between two walls, R1040 for the finite-room limit and the problem's equations (1)–(11).

## Conventions

Work at the common prescribed positive frequency $k$, with incident plane $p=e^{ikd\cdot x}$ of coefficient one. Let $\Sigma=\partial B_0$ be a connected analytic reference surface with analytic physical total $U_*$ on its closed two-sided analytic normal tube $T$, $q_0=\partial_{\nu_0}U_*$ nowhere zero and not confined to one real line in $\mathbb C$. Put $e=q_0/|q_0|$. A housing $K$ is a smooth obstacle with connected complete wall, material and exterior. Its closure is strictly in the inside of the innermost tube leaf. Use the small normal graphs and fixed clearance in the main construction. For a field $U$ sufficiently close to $U_*$ in $C^2(T)$, let $x(y)=y+t(y)\nu_0(y)$ be the unique zero of $\Re(\bar e U)$ along the fibre in $T$. The surface $\Gamma$ of these points is a connected smooth graph with $\nu_0\cdot\nu_\Gamma>0$. Put
\[
 W=\partial_t U(x(y)),\qquad \sigma=\Re(\bar e W)>0,\quad
 b=\Im(\bar e W)/\sigma,\qquad
 L z=\Im(\bar e z)-b\Re(\bar e z)=\Im(\mu z),\quad
 \mu=(1-ib)\bar e.
\]
The variable $t$ always means distance in direction $\nu_0(y)$, not the normal of $\Gamma$. Take a single sufficiently small tube and tolerance such that $W$ has two real-linearly independent values for every such $U$ (by choosing two points for $q_0$). Every Helmholtz field here is real analytic across $\Gamma$. The implicit function theorem then gives a real analytic graph. Let $P_0$ remove the mean on the **fixed** $\Sigma$.

For a smooth housing use operators $\mathcal P_K^\pm$ for its exterior outgoing/incoming Dirichlet solutions and $\Lambda_K^\pm$ for the corresponding normal derivatives in the material-outward convention. Point data are surface measures, transferred by the smooth off-wall Poisson kernel $\partial_{\nu_y}G_K^\pm(x,y)$, where $(\Delta+k^2)G=-\delta$. For a positive finite number $m$ of distinct wall points $s_j$, consider
\[
 U=U_K[p]+\mathcal P_K^+\sum_{j=1}^m c_j\delta_{s_j},\qquad
 f=a U_K[p]+\mathcal P_K^+\sum_{j=1}^m z_j\delta_{s_j},\qquad c,z\in\mathbb C^m,\quad a\in\mathbb R.
\]
Allow $(a,z)$ independently of $c$. Define the real function
\[
 \mathcal D(K,s,c;a,z)= P_0 L f(x(\cdot)).
\]
In particular $\mathcal D(K,s,c;1,c)$ is the projected remaining trace for $U$. Taking $a=1$ and $z=c+d'$ adds the projected first variation for arbitrary complex amplitude changes $d'$ at the same sites. The functional $L$ includes the motion of the real zero surface. No stationarity of the angular data is assumed.

# Lemma 1. Two facts about wall transfer

## statement
Write $P^\pm$ for the trace on $\Gamma$ of $\mathcal P_K^\pm$. These are injective maps $L^2(\partial K;\mathbb C)\to L^2(\Gamma;\mathbb C)$ with dense range. They satisfy $P^+=H P^-$ for an invertible $H$ with $H-I$ smoothing. The complexification of the map on real data $h\mapsto\Im P^+h$ has range with finite-codimensional closure. If $Q$ is the conormal on an open disk of $\partial K$ of a field zero there, solving Helmholtz throughout $G_K$ with incident wave $\alpha p$, $\alpha\ne0$, and outgoing remainder decaying as $O(r^{-1})$, then
\[
 h\ \longmapsto\ L P^+(Q h)
\]
has infinite real rank on real smooth functions supported in that disk. The same holds with no incident wave for a nonzero outgoing field. Singular boundary data elsewhere are allowed.

## proof
Here and below smooth pullback between $\Gamma$ and $\Sigma$ does not change finite rank. Recall the argument of R1293, including why the radiation correction matters. The zero trace of either Poisson field on $\Gamma$ forces it to vanish outside by radiation uniqueness and hence inside by continuation, recovering the boundary datum. For $L^2$ data the trace follows by testing the equation against smooth functions vanishing on the wall with arbitrary smooth conormal and approximating the data by smooth ones. Indeed the opposite-radiation resolvent on compactly supported $L^2$ loads is bounded into local $H^2$ up to the wall, so the dual Poisson fields converge in local $L^2$. For density the adjoint-null datum makes its opposite-radiation Green single layer on $\Gamma$ have zero Cauchy data on $\partial K$. The shell is connected, as one can join any point in it to the connected outside collar of $\partial K$ by a path inside the outer body up to the first meeting with $\overline K$. Continuation, trace continuity, exterior uniqueness and the jump of the normal derivative give a zero layer density.

Let $S_K^+$ be the single layer with the outgoing Green kernel of $K$, traced on $\Gamma$. Pasting the incoming solution in the shell to the outgoing solution outside with the same outer trace and cancelling the normal jump by a single layer gives
\[
 H=I+S_K^+(\Lambda_\Gamma^+-\Lambda_\Gamma^-).
\]
Reversing signs and using the dense ranges gives its inverse. The second factor of $H-I$ is $2ik E^*E/(16\pi^2)$ by polarized flux, where $E$ is the outgoing Dirichlet-to-FF4 operator for the body enclosed by $\Gamma$. This factor is smoothing, injective by exterior uniqueness and Rellich's lemma, with dense range. The layer is bounded on $L^2$ and takes smooth data to smooth traces, by the free single-layer mapping property and the smooth correction from $\partial K$. Its adjoint kernel is finite-dimensional. Indeed a zero incoming trace gives a zero exterior field, and the interior part is a Dirichlet shell eigenfunction, determining the density by the jump. This proves that the closure of the range of $(P^+-P^-)/(2i)=(H-I)P^-/(2i)$ has finite codimension. The operator on the left is precisely the indicated complexification.

The infinite-rank proof uses only the conormal on a smaller disk. The conormal is nonzero somewhere and cannot be confined to a line on any open subdisk: otherwise a real quadrature vanishes with its conormal there, hence everywhere in the exterior by zero extension and continuation, impossible at infinity. With no incident wave the same reasoning would make a nonzero outgoing field globally real up to a constant phase. It would then also be incoming and hence zero by the two radiation conditions and Rellich's lemma. Shrinking the patch, take coordinates $(s,t)$ such that $Q/\bar Q=e^{is}$, with $|Q|$ bounded below, on a rectangle $J\times D$ where $J$ is a nonempty arc of length less than $2\pi$. Finite rank would imply by complexification
\[
 C M = V C+R,\qquad C=P^-|_{J\times D},\quad
 M h=e^{is}h,\quad V=H^{-1}M_{\bar\mu/\mu},
\]
with $R$ finite rank. Indeed take the difference $\mu P^+(Qh)-\bar\mu P^-(\bar Qh)$ and divide by the nonvanishing factors. $C$ is injective Hilbert-Schmidt, $V$ invertible with $V^*V-I$ trace class. For $D_0=C^*C$, $p_\epsilon(D_0)=D_0(D_0+\epsilon I)^{-1}$ is trace class and converges strongly to $I$. The differences between $M^*D_0 M$ and $D_2=C^*V^*VC$, and between their $p_\epsilon$ images, have rank at most $2\operatorname{rank}R$. The latter difference has norm at most one. Moreover
\[
 p_\epsilon(D_2)-p_\epsilon(D_0)
 =\sqrt\epsilon(D_0+\epsilon I)^{-1}C^*(V^*V-I)
 C(D_2+\epsilon I)^{-1}\sqrt\epsilon
\]
tends to zero in trace norm: the left factor is uniformly bounded and strongly tends to zero by the spectral multipliers $\sqrt{\epsilon x}/(x+\epsilon)$ in the polar decomposition, and the right factor is bounded using $V^{-1}$. Approximate the middle factor by finite rank. Hence $\limsup\|[p_\epsilon(D_0),M]\|_1\le 2\operatorname{rank}R$. Upon removing the smooth measure density by unitary conjugacy, compress $S^*P_{\ge0}$ on the full circle to $J$, with $S$ multiplication by $e^{is}$ and $P_{\ge0}$ the nonnegative Fourier projection. Its commutator with $S$ in the order $[S,S^*P_{\ge0}]$ is minus the projection onto frequency $-1$ before compression. Compression commutes with the multiplier. Tensor the compressed test with a rank-$N$ orthogonal projection in the $D$ coordinate, obtaining a contraction $Y_N$ with $[M,Y_N]$ finite rank of trace $-N|J|/(2\pi)$. Cyclicity and strong convergence in the traces of $p_\epsilon(D_0)[M,Y_N]$ now give $N|J|/(2\pi)\le2\operatorname{rank}R$ for all $N$, a contradiction.

# Lemma 2. Boundary kernel and shape dependence used below

## statement
For either smooth enclosing wall $S$ used here, the off-diagonal kernel of the outgoing exterior normal operator, relative to surface area, satisfies
\[
 \Re\Lambda^+(y,s)=\frac{1+o(1)}{2\pi |y-s|^3}\quad(y\to s).
\]
Its imaginary part is smooth. For an analytic inner wall the separated Poisson kernel, with any fixed number of derivatives on the distant tube, is real analytic in the inner variable with estimates uniform over the tube. The fields with point data on the inner wall are smooth on $T$, with continuously varying first derivatives in site parameters and smooth shape families (with sites transported by the wall chart). For a normal speed $h$ supported away from the sites the shape derivative, evaluated at fixed exterior points, is $-\mathcal P_K^+(q h)$ for $q$ the conormal of the unperturbed field on that patch.

## proof
The imaginary part assertion follows from the flux factorization in Lemma 1. Here is one way of checking the real principal singularity used in R1040. Truncate outside $S$ at a large sphere and take the ordinary zero-boundary Laplace Green function on the truncated domain. Cut it off smoothly to retain it in a fixed collar of $S$ and vanish near the sphere. For a pole in a smaller collar the difference from the outgoing Helmholtz Green function is bounded in local $H^2$ uniformly in the pole. Indeed the cut-off Green function is bounded by $C/|x-y|$ by the maximum principle, its cutoff derivative errors involve only regions a fixed distance from the pole with bounded gradients, and the remaining $k^2$ term is uniformly $L^2$. The exterior resolvent gives the assertion. Thus the outgoing Green function is bounded by $C(1+|x-y|^{-1})$ there. Rescale coordinates about $s$ by $r=|y-s|$ and multiply the kernel by $r$. On separated patches in the rescaled variables there is smooth convergence up to the two walls to the Dirichlet Green function of the half-space. In detail the scaled graphs converge smoothly to the tangent plane, and local boundary estimates first in one variable and then in the other, by reciprocity, give compactness with derivatives on every pair of separated patches. For each fixed interior pole the limit has the fundamental Laplace singularity by the distribution equation and uniform local integrability of $C/|x-y|$. It vanishes on the plane and tends to zero at infinity by the same pointwise bound. Reflection gives the unique limit, also identifying all boundary derivatives by smooth compactness away from the diagonal. The two inward-to-fluid normal derivatives of the difference of free and reflected Newton kernels at unit tangential separation give $1/(2\pi)$. This proves the asserted limit along all directions.

For analyticity, near the inner wall the Green functions with distant poles and their indicated pole derivatives solve the homogeneous analytic elliptic equation with analytic zero boundary values. Analytic boundary regularity is used only on this fixed separated collar. To recall the estimates, in flattened analytic coordinates the equation is in divergence form with analytic coefficients whose order-$j$ derivatives are bounded by $C_0^{j+1}j!$. Write $A_n(r)$ for the largest half-ball $H^1$ norm on radius $r$ of a tangential derivative of order $n$. For $r<R<r_0<1$, differentiating the divergence-form equation tangentially and testing by a squared cutoff times the differentiated solution gives for $n\ge1$
\[
 A_n(r)\le C\left((R-r)^{-1} A_{n-1}(R)+
 \sum_{j=1}^n {n\choose j} C_0^{j+1} j!\, A_{n-j}(R)\right).
\]
There is no flat-face contribution, since the tangential derivatives vanish there. The first term uses the $L^2$ norm of the order-$n$ derivative bounded by $A_{n-1}$. With $R=r+(r_0-r)/(n+1)$ induction gives $A_n(r)\le C_1 M^n n!(r_0-r)^{-n}$: the first ratio is at most $2eC/M$, the remaining ratios bounded by $e C C_0\sum_{j\ge1}(C_0/M)^j$. The constants are uniform for the bounded starting norms on the separated patches. Testing the weak conormal with extension by a fixed normal cutoff and integrating the tangential derivatives by parts gives the same factorial bound on a smaller face in $H^{-1}$, with a larger exponential constant by the product rule. A further three tangential derivatives give a uniform bound by cutoff, the Fourier characterization of $H^2$ and two-dimensional Sobolev embedding. The analytic wall area factor is harmless. This yields uniform analyticity and allows integrating the distant variable against $L^2$ tests.

For the shape assertion, on $T$ the kernel is obtained by taking a wall normal derivative of the Green function with pole in $T$. Construct the latter as the free kernel minus the outgoing solution for its smooth wall trace. Pull back the zero-trace variational problem on a fixed large ball with the exact outgoing DtN at its sphere, using a diffeomorphism equal to the identity near $T$ and near that sphere. The base inverse exists by the exterior Dirichlet theorem. Coefficients in the variational form depend differentiably on each smooth finite-dimensional shape family, hence so does the inverse by the resolvent identity. Local boundary elliptic estimates applied to the difference quotients yield the same conclusion in each fixed higher wall norm. This also gives continuity of these shape derivatives under $C^\infty$ convergence of speeds, since the differentiated operator coefficients and trace lifts depend linearly on the speed and finitely many derivatives in any such estimate. Thus evaluating at transported sites is legitimate. For $h$ away from the sites, differentiating the zero wall value of the Green function gives
\[
 \dot G(x,z)=-\int_{\partial K}P^+(x,y)P^+(z,y)h(y)\,dS_y,
\]
where $P^+(x,y)$ here denotes the Poisson kernel with exterior first argument. Indeed the free singularity is fixed and the derivative is outgoing with the differentiated Dirichlet data. Take the conormal in $z$ at each unmoved site by smooth separation, then add the ordinary derivative for $U_K[p]$. This gives exactly $-\mathcal P_K^+(q h)$.

# Lemma 3. Infinite rank for the affine first-order error

## statement
At any of the configurations above with real analytic $\partial K$ and at least one $c_j\ne0$ and $(a,z)\ne0$, the real derivative of $\mathcal D$ in the housing, with supports off the sites, has infinite rank. No independence of the vectors $c$ and $z$ is required.

## proof
Use a global minus sign on the shape derivative so that $u=\mathcal P_K^+(q_U h)$ and $v=\mathcal P_K^+(q_f h)$ have positive input signs. Then the graph changes by $-\Re(\bar e u)/\sigma$ with this convention. Put
\[
 B=\Re(\bar e f)/\sigma,\qquad A=L(\partial_t f-B\partial_t^2 U)/\sigma .
\]
All evaluations are on the moving graph. Differentiating $b$ by the quotient rule shows that the derivative before $P_0$ is
\[
                 L v-A\Re(\bar e u)-B L \partial_t u.                 \tag{S}
\]
This retains all terms from the moving graph and the variable projection. Suppose (S) has finite real rank, as it must if its projection does. Work on $\Gamma$ by pullback. For any real $L^2$ row annihilating its range, the coefficient of $h(y)$ in its integrated formula vanishes for all $y$ off the sites. This coefficient is a real-linear combination of $q_U(y),q_f(y)$ with real analytic coefficients in $y$, by Lemma 2. Near a site with $c_j\ne0$, up to smooth remainders these conormals are $c_j\Re\Lambda_K^+(y,s_j)$ and $z_j\Re\Lambda_K^+(y,s_j)$, respectively. The same real-linear combination applied to the **constants** $c_j,z_j$ is therefore a real analytic function $a_0(y)$ with $a_0(y)\Re\Lambda_K^+(y,s_j)$ extending smoothly across $s_j$.

This forces $a_0$ to vanish identically. If its first nonzero homogeneous Taylor term in orthonormal tangential coordinates has degree $n<3$, the product is unbounded along a ray. For $n\ge3$ its degree-$n-3$ leading term would have to be a homogeneous polynomial equal on the unit circle to the original degree-$n$ polynomial divided by $2\pi$. The two parities are opposite, which is impossible. Analyticity and connectedness conclude. As this works for every annihilating row, the new operator (S) with constant conormals $c_j,z_j$ has range contained in the original finite-dimensional space. This step uses the full set of off-site speeds, not a truncation.

Abbreviate $c_j=c_*$ and $z_j=z_*$. Write $D^\pm$ for the exterior oblique derivative at $\Gamma$ of the corresponding radiating solution with given trace on $\Gamma$. Thus $D^\pm=(\nu_0\cdot\nu_\Gamma)\Lambda_\Gamma^\pm+\partial_{\nu_0^{\tan}}$. In (S) for the constant conormals replace $\partial_t u$ by $c_* D^+ P^+ h$. Complexify the resulting real operator by expressing conjugates with $P^-,D^-$ and put $P^+=H P^-$. It has the form $Q P^-$ with
\[
 Q=M_{\Im(\mu z_*)-A\Re(\bar e c_*)}
              -M_{B\Im(\mu c_*)}D^-+\text{a smoothing operator}.
\]
Indeed $D^+-D^-$ and $H-I$ are smoothing. $Q$ is continuous from $L^2$ to $H^{-1}$ and takes smooth functions to smooth ones, as does its formal adjoint. By density of $P^-$ its range in $H^{-1}$ must be finite-dimensional and smooth. Its kernel as an operator is then smooth: take a smooth orthonormal basis of its range in $L^2$ and apply the formal adjoint to those basis elements for the other factors. Off the diagonal the $|x-y|^{-3}$ singularity of $D^-$ from Lemma 2 therefore forces $B\Im(\mu c_*)=0$. This test cannot discard an arbitrary compact remainder in place of a smoothing one. Since $\Im(\mu c_*)=\Im(\bar W c_*)/\sigma$ is real analytic and not identically zero, $B=0$ everywhere.

Now the finite-rank operator on real inputs is $\Im(\alpha P^+h)$, where $\alpha=\mu z_*-i A\bar e c_*$. The same density argument yields a finite-rank $Q=M_{\Im\alpha}+\text{a smoothing operator}$. A multiplication operator with smooth kernel is zero, so $\Im\alpha=0$. The actual operator becomes $\alpha\,\Im P^+h$. Its finite rank and Lemma 1 imply $\alpha=0$, because multiplication by a nonzero smooth function has infinite rank even after restriction to a closed finite-codimensional subspace. Thus
\[
 \gamma=z_*/c_*=iA/(1-i b)
\]
is constant and cannot be real and nonzero, by real parts in $(1-i b)\gamma=iA$. With this relation (S) on the **original** conormals is $L P^+((q_f-\gamma q_U)h)$. On any site-free disk the field $f-\gamma U$ has zero trace and has plane coefficient $a-\gamma$. This is nonzero unless $a=\gamma=0$, in which case $f$ is a nonzero outgoing field by its nonzero point data. For the latter assertion, every nonzero point coefficient gives an off-site unbounded conormal by the singularity in Lemma 2. In both cases Lemma 1 gives infinite rank. This contradiction proves the assertion.

# Theorem. A generic obstruction for every finite array, including all independent changes of its complex masses

## statement
For the given non-spherical reference, take the inward parallel analytic housing as base, with clearance in the collar and the three prescribed interior balls. In arbitrarily small analytic graph perturbations of this base one may fix a single housing $K$ before any number of outlets is specified, with the following property:

For every finite array of distinct sites on its wall, every $c$ with at least one nonzero entry giving $U$ in the indicated open $C^2(T)$ neighborhood of $U_*$, and **every** $(a,z)\neq0$, one has
\[
                  \|\mathcal D(K,s,c;a,z)\|_{L^2(\Sigma)}>0.                 \tag{G}
\]
For each compact family of the parameters $s,c$ the lower bound is at least $\beta\sqrt{a^2+|z|^2}$ with a single $\beta>0$. Thus even letting all three rooms vary their main amplitudes and all the fixed outlet shares does not suffice at the point-profile level, including for the test of (11) at $h=0$. The statement about the constant-free projection does not require a flux identity for the point sources.

## proof
Use radial coordinates $\theta\in S^2$ for the prescribed approximately spherical base housing, which is star-shaped at the specified small parameters. Use normal displacement there, in the real Banach space with norm $\sum_{\ell,m} e^{\kappa\ell}|b_{\ell m}|$ in a real orthonormal spherical harmonic basis, with fixed $\kappa>0$. This space embeds continuously in $C^\infty$, consists of real analytic functions and contains a dense subset of $C^\infty$ in its smooth topology. For the first claim one can use polynomial bounds for each fixed derivative of the harmonics from elliptic estimates on the sphere. For the second, in a finite cover of the sphere by rotation charts use a product of two rotations about fixed axes as analytic local coordinates. On degree $\ell$ each real rotation is unitary with generator norm at most $\ell$, by the usual azimuthal Fourier basis and conjugation. The product at complex parameters costs at most $\exp(\ell(|\Im t_1|+|\Im t_2|))$ and real point evaluation has norm $\sqrt{(2\ell+1)/(4\pi)}$ by the addition formula. The series is thus holomorphic on smaller chart strips. The last claim follows from smooth spherical harmonic approximation by finite sums (repeat integration by parts with the spherical Laplacian). Restrict to an open ball retaining all clearances, so this is a Baire space. Transport the sites by their base-surface coordinates. An arbitrary actual smooth speed off them can be effected to first order by a smooth chart direction, dividing by the positive scalar product of base and current normals. Lemma 2 and smooth approximation then preserve every finite witness of rank in Lemma 3 for allowed analytic chart directions. The approximants need not keep the sites fixed in space. Their derivatives include the transported-site terms, which converge because the limiting test directions vanish near the sites. No uniform analytic norm for all these approximants is required.

For fixed $m$, restrict $(a,z)$ to the real unit sphere. The site coordinates, the array $c$ and this unit vector have combined real dimension $p=6m$. Exhaust them by compacts with pairwise base separations bounded below, bounded coefficients, $\max_j|c_j|$ bounded below by a positive number, and $\|U-U_*\|_{C^2(T)}$ at most a closed threshold strictly below the open tolerance. The last inequality depends continuously on the housing. For each choice of these closed bounds, absence of zeros is open in housing space by compactness. To see density, at any housing cover the compact set of zeros in its parameter set by finitely many neighborhoods. On each, $p+1$ real rows of the output have an invertible $(p+1)$-minor in finitely many analytic housing directions by Lemma 3. Choose one common finite-dimensional slice containing these directions, of dimension $D$. Every zero subject to the closed bounds for sufficiently small slice displacements is still in the union of the chosen neighborhoods by compactness. In the slice times parameter space the vanishing of each corresponding $p+1$-tuple of rows is locally a $C^1$ submanifold of dimension $D-1$. Its projection to the slice has Lebesgue measure zero, by a countable cover of bounded Lipschitz coordinate patches. A small displacement outside this null set removes all zeros subject to the bounds. If there was no zero to begin with, take the original housing itself. Baire intersection over all positive integers and rational exhaustion bounds proves (G). The compact lower bound follows from continuity, compactness of the unit sphere and homogeneity.

If desired the case $c=0$ may be excluded from the neighborhood altogether. For a sufficiently small fixed inward offset $\delta$, the housing physical pressure is uniformly close to $q_0$ after pullback, with a uniform $C^2$ collar bound on its total field by smooth forward continuity. At points of $\Sigma$ normal distance $\delta$ from the base housing, the physical total for that housing has modulus at least $\delta\min|q_0|/2$ by Taylor expansion, after reducing $\delta$. This lower bound with denominator $4$ persists under a sufficiently small further perturbation. The sole field for $c=0$ is this housing total. Choose the open tolerance smaller than the latter lower bound. Actual approximations to $U_*$ can then be chosen with arbitrarily much margin inside the tolerance.

# Corollary. Quantitative use at positive aperture and limits of the test

## statement
Fix the housing in (G), a finite array family with $s,c$ compact as there, and positive tube margins. Suppose a genuine inner body $A$ is the housing remnant, with actual (positive) mouth sets $M_j$ around the separate slots. Before a possible inward move it agrees with the housing off the mouths. Let $\tau$ on $\partial K$ be the actual total $U_A$ restricted there and $\eta_h$ the trace there of its outgoing shape derivative $V_h$ for a real velocity in the proposed budget. Choose $c_j=\int_{M_j}\tau$ and $z_j=c_j+\int_{M_j}\eta_h$. For a finite measure $t$ write
\[
 D(t)=\int_{\partial K\setminus\cup M_j} |dt|+
       \sum_j \operatorname{diam}(M_j\cup\{s_j\})\,|t|(M_j)
\]
using intrinsic distances. Let $R(0)=P_0 L_{U_A}U_A$ with graph evaluation understood, $DR(0)[h]=P_0 L_{U_A}V_h$. There are constants $C_1,C_2$ from separated propagation and the tube such that, when $D(\tau)$ is sufficiently small and the listed compact bounds hold,
\[
 \|R(0)+DR(0)[h]\|_2\ \ge\
 \big(\beta-C_1D(\tau)\big)\sqrt{1+|z|^2}
              -C_2 D(\tau+\eta_h).                                     \tag{H}
\]
The corresponding estimate with $h=0$ bounds the uncorrected physical residual. A version for a web that also moves uses continuity as described below.

## proof
On the tube, $U_A=U_K+\mathcal P_K^+\tau$ and $V_h=\mathcal P_K^+\eta_h$ by exterior uniqueness, since at the nominal configuration the whole outside of $K$ is fluid. Boundary traces where the walls agree are understood from outside. The change in the Poisson field after replacing each mouth restriction of $t$ by its integral at the slot and discarding the remaining data is bounded in $C^2(T)$ by $C_P D(t)$, directly from the maximum of the kernel and its first tangential derivative in the inner variable, including spatial derivatives up to order two. In particular $\|U_A-U\|_{C^2}\le C_P D(\tau)$. The real zero graphs differ in uniform norm by at most $\|U_A-U\|_\infty/\inf\sigma_{\rm tube}$, by the mean value theorem with the positive tube derivative margin. The corresponding $b$ differ by at most $C\|U_A-U\|_{C^1}$ using the bounded second derivatives of $U$. Evaluate the difference of the two projected traces by first replacing $U_A+V_h$ with $f$ at the same graph, then changing the graph and $L$. The first error costs at most $C_2 D(\tau+\eta_h)$. The second costs at most $C_1D(\tau)\sqrt{1+|z|^2}$ since $\|f\|_{C^1}\le C\sqrt{1+|z|^2}$. This proves (H).

For example, impose $C_1D(\tau)\le\beta/4$ and $C_2D(\tau+\eta_h)\le(\beta/4)\sqrt{1+|z|^2}$ throughout a shape budget. Then the distance from zero to $R(0)+DR(0)H$ is at least $\beta/2$. For a compact symmetric parameter box with the summability in the question the image is compact convex. A nearest point gives a unit separating row $\lambda$ with
\[
 \langle\lambda,R(0)\rangle-
       \sum_j \rho_j|\langle\lambda,DR(0)e_j\rangle|\ge\beta/2.
\]
Project the row by $\Pi_n$ (or approximate by rows in its range) using strong convergence and boundedness of the compact image. Dropping columns only decreases the support sum. Thus (11) fails already at the centre for every sufficiently large $n$ and every $N$, under those quantitative conditions.

For the nonlinear test alone, allow every candidate configuration to have its own $s,c$ within the stated compact bounds. With $h=0$ in (H), small enough $D(\tau)$ uniformly gives a strictly positive lower bound for the **actual** projected traces, independently of the choice of amplitudes. This persists if the housing of each remnant is sufficiently close in smooth geometry to the chosen $K$ and the site parameters are transported along the chart. Indeed the point-source fields for normalized $(a,z)$ and the corresponding test vary continuously on the compact set by Lemma 2. First reduce $\beta$ by a factor of two, retaining graph margins, then apply (H) with uniform constants for the moving housings. In particular (4) is then impossible for a compact family of genuine configurations in this range. At a positive global minimum, (7) directly measures failure of (8) once the minimum is independently bounded below this way.

In the fixed-array small-width constructions of R1040 the unvaried trace is concentrated in the actual mouths with uniformly bounded total variation. Indeed the three real wall profiles divided by their absolute masses have variation one, the three main coefficients stay bounded by the positive radiation matrix, and the complementary trace has $L^1$ norm $O(|\cup M_j|)$ by the gap estimate. Each slot's mass converges to the corresponding principal coefficient times the assigned share by the negative-mass estimate and separated supports. For compact parameter-uniform variants the same argument requires uniform versions of those bounds, as in the use of the calibrated root set in R1452. Thus at fixed outlets, with strict margins to spare and the limiting fields in a compact subset of the tube neighborhood, one can take a single sufficiently small positive aperture for (H) at zero velocity. Strict positivity survives a small open neighborhood by forward continuity. The lower bound is not uniform across refinements of the slots. Solving any prescribed finite collection of tests with a freshly refined array is consistent with the corollary.

**Limit of this obstruction.** No differentiated estimate on $D(\eta_h)$ for arbitrary physical controls follows from R1040. Motion of the web gives $\eta_h=-q_A h$ off the mouths, and moving the slots or differentiating a nearly singular room response can make the total variation large even when the undifferentiated field is controlled. The theorem permits arbitrary changes of the complex masses, but does not replace dipoles, distributed web velocities or aperture-edge derivatives by point masses. For unrestricted controls (H) is a necessary price of successful correction, not a proof of its impossibility. Nor does a strict lower bound in an arbitrarily small neighborhood rule out a larger legal compact family. No claim of CB uniqueness follows from a generic choice of $K$.

## Short counterchecks

- R1040 includes the zero far field in its closure. Exact zero is impossible for a nonempty sound-soft body by outgoing uniqueness and the nowhere-zero plane. Shrinking mouths and increasing slot count do not give a single compact family of legal embedded walls.
- R801 has exponentially small but strictly positive differences. The limiting thin connections do not preserve a uniform embedded wall chart. The present compactness conclusions do not use bounded housing as a replacement for that chart.
- R1451 and its full packet R1452 (binding R1459) permit a regular real quadrature on two whole walls and a second shell eigenvalue. The other quadrature changes sign and need not vanish. Here every nonconstant real row in $P_0 L$ is retained. R1380 and R1386 similarly prevent inferring a complex zero from just the modulus or phase.
- The proof uses the infinite-rank portion of R1293, rederived in Lemma 1, not surjectivity for any prescribed tuple of extrema. The stationary results in 72-U2B and the regularization failures of 71-RCA do not remove the active faces of a compact budget. The separation estimate above applies to the entire stated budget, including such faces.

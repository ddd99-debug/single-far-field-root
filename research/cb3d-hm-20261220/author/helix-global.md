# The full pressure and far field of the same focusing apparatus

HM author proof. This is a global countercheck on the physical step after (Y12). There are **two** distinct problems even when one has obtained smooth mixed data to every order around the entire original rim. The remote end forces a large real pressure mismatch of its own. The exit of the connecting stem is important in identifying the correct pressure space. The bound below is independent of choosing the freely available exterior graph either to pass or to fail the projected zero test.

## 1. Result

Use focus.md and rooms-oblique-cloud.md, with $N$ denoting the number of **negative** satellites. Thus the complete list of $2N$ centers contains $X_j$ and $M X_j$ for $1\le j\le N$, $x(X_j)\le-\delta R$, $R\le |X_j|\le2R$, $N\asymp R$. Assume (DC1). The actual material $A$ has only the negative satellites. Use mirror-tree.md with a single stem exit, the unchanged hidden chamber, and sufficiently thin connections at each fixed finite configuration. Take fixed smooth central bodies as there, including the outer graph and the exit chart, and allow all sufficiently small central controls in the reserved collar. Smallness for the central controls here can be taken in $C^2$ independently of $R$. Use the exact pure incident plane. Take any fixed ball radius $a>0$, including one at which $k^2$ is an interior eigenvalue. The focusing argument itself only needs small fixed $a$.

Write $Q^{\rm sat}$ for the positive reflected appendage outside $A$, $S^{\rm sat}$ for its wall exposed to $E$ away from the cut, $\beta^{\rm sat}$ for the **true filled-envelope** pressure there, and $n$ for the direction from this appendage into $E$. The infimum below allows the entire complexified Dirichlet eigenspace at $k^2$ in this appendage (the zero space when off spectrum). There is $c>0$ such that
$$
  \inf_w\|\partial_n w-\beta^{\rm sat}\|_{L^2(S^{\rm sat})}
                                                  \ge c\sqrt N . \tag{Y13}
$$
It suffices to take subsets on the satellite ends strictly away from all ports. On the same sequence, for every smooth observation weight $\psi$ on $S^2$,
$$
  \frac1N\int_{S^2}\psi |F_A-F_{MA}|^2\,d\omega
               \ \longrightarrow\ 2\int_{S^2}\psi |F_a|^2\,d\omega ,
                                                                    \tag{Y14}
$$
where $F_a$ is the FF4 scattering amplitude of one ball at the origin for the prescribed plane. In particular every fixed open observation patch sees a discrepancy of order $\sqrt N$ in $L^2$. These are assertions on the true fields, with no division by the focusing gain.

For each $R$ first take connections sufficiently thin, then optional smooth perturbations sufficiently small for that fixed configuration, including removal of all rotational patches. Thresholds can be chosen for the whole allowed central control ball. In (Y14) make errors from connections and perturbations $o(\sqrt N)$, for example at most one in unscaled $L^2$. Any additional smallness requirements of helix-start.md can be imposed at the same time. In particular (Y13) applies to **single finite members** with the full jet construction when the order of choices there is used and $R$ is large. Varying $R$ does not perform the diagonal iteration of helix-limit.md.

## 2. The extra room and the reference pressure

In the positive half-space the original $A_0$ is unchanged by the attachment. The protrusion of $B=MA$ beyond this part of $A_0$ is joined to its old material inside $A_0$, crossing the exposed positive boundary of $A_0$ in just one disk of the stem section. The exterior part of the tree has no other contact. Thus the portion outside $A_0$ is a full **separate component** of $O\cap G_A$, closed off at the inside end by that disk on the real wall. This follows also by tracing the path argument for $E$ in mirror-tree.md §3. The puncture at the crossing is not an opening from this component to $I$. A putative matching total has zero trace on the disk by the real condition and on the remaining face by equality on $E$. Hence its restriction is among the $w$ of (Y13) and has precisely the pressure $\beta^{\rm sat}$. The central input $a_I$ at $I$ does not appear in this additional equation. Conversely we do not assert that (Y13) is a test of $T$ on the original negative face alone.

For an isolated ball let $q_a$ be the true total pressure and let $P_a$ be the complex space of all outward pressures of its Dirichlet modes at $k^2$. The pressure $q_a$ is outside $P_a$. Otherwise gluing an interior mode to that total with matched trace and pressure produces an entire Helmholtz solution equal to the plane plus an outgoing field. The correction is an entire outgoing solution, hence zero by the imaginary flux and Rellich. The plane does not vanish on the sphere. Both the pressure and the mode traces are real analytic as functions on the sphere. One elementary justification uses separation of variables. The interior modes involve only finitely many angular degrees by their Rayleigh quotient. For the plane the regular coefficients are the spherical Bessel factors $4\pi \mathrm i^l j_l(kr)$ times spherical harmonic evaluation at the incident direction. This expansion follows by the Legendre projection and integration by parts using Rodrigues' formula. At fixed radius the integral after $l$ integrations is bounded by $C(ka)^l/(2^l l!)$, with the same bound times a polynomial in $l$ for its first radial derivative. The scattered derivative at the sphere multiplies the negative value by the outgoing DtN coefficient growing at most linearly by oblique.md §2. These series are analytic on the sphere, for example using the addition formula and the at-most-exponential growth of Legendre polynomials on a fixed complex neighborhood from their recurrence.

Consequently on each hemisphere $D$ of the sphere
$$
          \operatorname{dist}_{L^2(D)}(q_a,P_a)\ge c_a>0 .
$$
The bound is uniform in its pole. Indeed restriction to $D$ is injective on the finite-dimensional span including $q_a$, and the associated Gram matrices vary continuously over the compact pole set by dominated convergence. Choose on each reflected ball the hemisphere away from its terminal contact. We can keep a whole surrounding free margin at fixed $R$ before thickening the tree. Denote their disjoint union by $D_R$.

## 3. Scattering before the connections

First work with the disconnected cloud, for either the actual own problem (negative balls only) or the filled-envelope problem (both lists). Their central problems are the exterior Dirichlet problems of the original body and of the original filled envelope, respectively. The latter may have a Lipschitz rim. Both exteriors are connected. On a fixed truncation with full spherical radiation map, the same coercive shift, compactness and imaginary flux proof as (DC4) gives the bounded central response (DC5) without mirror parity. Small central graph perturbations in the own problem are covered by its inverse series in fixed coordinates. The protected inner collar controls on the negative wall inside the overlap leave the envelope unchanged. More generally one may keep the central domains in a compact family of bi-Lipschitz charts continuous in $W^{1,\infty}$ with connected exteriors. This includes closures of sufficiently small central $C^2$ graph balls in $C^1$ fixing the crossing and its first jet. For the folded choice of graph on either side of the circle use separate vertical charts in the sectors or a cutoff leaving the opposite side alone, with derivative cost bounded by the inverse distance to the circle and compensated by the vanishing height. Small changes in these charts give small changes of the weak form. Thus there is a common bound on the inverses.

For either list write $\mathbf G$ for the germs incident on each ball including secondary illumination and $H$ for the corresponding incidence at the center. Equations (DC6)–(DC11) work without the even subspace. Submatrices of the full transfer satisfy the same bounds. Explicitly the coupled equations at unit plane and zero auxiliary load give
$$
 H=p+\mathsf C_R\mathbf G,\qquad
 (1-\mathsf T_R)\mathbf G=\mathbf p+\mathsf D_R H,\qquad
       \mathbf p_j(\xi)=p(Y_j)p(\xi).
$$
Here $\|\mathsf C_R\|+\|\mathsf D_R\|=O(R^{-1/2})$, $\|\mathsf T_R\|=o(1)$. These follow by the separated outgoing kernel estimate, the finite operator-valued partition in (DC8) and (DC1). Eliminating one block gives
$$
 \|H\|_{H^1(B_T)}=O(1),\qquad
                  \|\mathbf G-\mathbf p\|_{\ell^2(\mathcal K)}
                                                    =o(\sqrt N). \tag{Y15}
$$
The norm is the Hilbert direct sum of the actual complex germ spaces. The estimates are uniform in the stated central family. Superposition solves the exterior problem by the exact zero traces and radiation, so (Y15) is not a one-scattering approximation.

For the envelope the map from a ball's incident germ to its total pressure is bounded into $L^2$ by the fixed-ball solution bound, smooth-wall $H^2$ regularity on a smaller annulus and the trace theorem. Thus on $D_R$ before connecting, the envelope pressure differs in $L^2$ by $o(\sqrt N)$ from the direct sum of $p(Y_j)q_a$ over the reflected balls, in their translated coordinates. Its distance from the sum of the translated $P_a$ restricted to those hemispheres is at least $(c_a-o(1))\sqrt N$ by §2.

## 4. Passage to actual material and arbitrary resonances

At fixed finite $R$ the tree connections on either side are supported in shrinking neighborhoods of fixed finite unions of smooth curves. The actual own exterior and the filled exterior in the truncation are obtained by removing these additions, with zero Dirichlet data. In the filled exterior the stem portions inside the original filling do not enter. The same capacity argument as (TS1)–(TS3) applies with full outer sphere and zero extension, even at the meeting circles. In detail, the fixed truncation gives a compact lower-order remainder for the real part. Cutting off at distance $\lesssim\rho$ from the tree costs $O(1/|\log\rho|)$ in squared gradient by the dyadic-shell estimate, with the cutoff one past $\sqrt\rho$. Bounded tests approximate all tests by truncation. Thus a weak limit of solutions satisfies the correct limiting problem by using the approximating tests. A normalized blow-up would give a weakly zero sequence and contradict the compact remainder estimate. Testing against the solutions and strong approximants to the limit gives strong convergence from that estimate. This also proves uniformity on the central family by extracting a convergent subsequence of its charts supported away from the tree, with the forms converging in norm there. We obtain convergence of the actual far fields by the free-annulus representation and of the envelope derivatives in $L^2(D_R)$ by local smooth regularity on the fixed unchanged wall.

Now extend by zero any family of modes in $Q^{\rm sat}$ normalized to unit volume $L^2$. Its gradient norm is $k$ and it has a strongly $L^2$ convergent subsequence in a fixed enclosing ball as $\rho\downarrow0$. The limit is supported in the reflected closed balls up to a null set, since the remaining tree tends to finitely many curves. It belongs to the direct sum of $H^1_0$ on the balls by the trace theorem and solves the eigen-equation in each by interior tests. It has norm one. Its pressures on $D_R$ are the strong limits of the respective pressures by uniform local smooth-wall estimates on slightly larger unchanged patches. Those limiting derivatives cannot all vanish by Cauchy uniqueness. In particular there is a positive lower bound for the pressure norm of every such normalized mode on $D_R$ for sufficiently thin connections at fixed $R$.

If the asserted lower bound with $c=c_a/2$ failed on $D_R$ along arbitrarily thin connections at a fixed sufficiently large $R$, the candidate pressures would be bounded there. Hence the modes have bounded volume norm by the preceding argument. Taking a subsequence as above contradicts the disconnected estimate of §3. This proves (Y13) including at resonances and without a multiplicity bound. After connecting, take additional smooth perturbations small in fixed charts. The same proof for perturbations tending to zero uses pullback on the fixed Lipschitz domains, compactness of bounded eigenfunctions, and boundary regularity on the selected smooth patches. Geometry changes and surface densities there tend to their original values in smooth norms. Thus one can retain $c=c_a/4$. At the stem cut keep the orthogonal models or use changes flat there to preserve the corner chart. Central changes in the reserved neighborhood are independent of this cut. The pressure is used only on compact smooth pieces. If taken on the whole exposed part, its $L^2$ norm dominates those pieces (or use the extended norm). This argument does not assume a uniform spectral gap or convergence of eigenvalue multiplicities.

## 5. The missing far field

For germs $g_j$ on the translated balls let $D(g_j)$ be their isolated scattered amplitudes at the local origin, bounded in each fixed $C^l(S^2)$ by (DC6)–(DC7). For the full $2N$ list put
$$
         \mathcal D\mathbf g=\sum_j e^{-ik\omega\cdot Y_j}D(g_j)(\omega).
$$
For any fixed smooth $\psi$ we claim
$$
 \int\psi|\mathcal D\mathbf g|^2
       =\sum_j\int\psi |D(g_j)|^2+o(1)\|\mathbf g\|^2.             \tag{Y16}
$$
For two distinct indices the angular integral has oscillation $e^{ikr\omega\cdot v}$ with $r=r_{ij}$ and $v$ the appropriate signed unit direction. For a smooth amplitude $b(\omega)$ write $B(t)$ for its integral over azimuth at latitude $\omega\cdot v=t$. The area element is $dt\,d\ell$. Two integrations by parts in $t$ give
$$
    \int e^{ikr\omega\cdot v}b(\omega)d\omega
       =\frac{2\pi}{ikr}\big(e^{ikr}b(v)-e^{-ikr}b(-v)\big)
                                   +O_k(r^{-2}\|b\|_{C^6}).
$$
The uniform $C^2$ bound on $B$ up to the endpoints follows by Taylor expansion in tangent Cartesian coordinates through degree five with differentiated remainders. Odd powers average to zero, and the other terms there are polynomials in $1-t^2$.

Apply this to $\psi D(g_i)\overline{D(g_j)}$. The remainder matrix sums to $o(1)\|\mathbf g\|^2$ by the fourth-power sum in (DC1). The leading terms are bounded sesquilinear forms on pairs of germ spaces continuous in $v$ in operator norm. Approximate each by a finite partition of unity in $v$ with constant form values on its sample points, as in (DC8). The error is bounded by the uniform approximation error times $(\sum r_{ij}^{-2})^{1/2}\|\mathbf g\|^2$. Each fixed summand has norm tending to zero by (DC1), the tensor product bound and complex conjugation for the negative exponential. This proves (Y16).

In particular $\mathcal D$ is uniformly bounded into $L^2$. Before connecting, the central amplitude is bounded by (Y15) and the fixed central free-annulus representation. The incident germs on the negative balls can be replaced by $\mathbf p$ at a total $L^2$ amplitude cost $o(\sqrt N)$ by (Y15)–(Y16). The same applies to the reflected body on the positive balls. Their difference therefore has, up to that error, the representation $\mathcal D\mathbf g$ with $g_j=p(Y_j)p$ on the negative list and its negative on the reflected list. The diagonal in (Y16) is exactly $2N\int\psi |F_a|^2$. Passing to the actual connections and smooth changes by §4 proves (Y14). The diagonal limit is positive on any open patch by analytic continuation and nonvanishing of the ball scattering, the latter following from Rellich and the nonzero incident trace. This proof tests the exact plane and both full outgoing fields, not only the even mixed experiment.

The bound also forbids using these remote ends at a sequence of resonant radii **fixed in advance of the cloud limit** to cancel the global cost. It has no asserted uniformity as the isolated radius, central body size or the gain parameter in the density design varies with $R$. In particular the angular aperture estimate does not use any inverse bound on testing (8) on a small near-field patch. Neither (Y13) nor (Y14) is an affine non-controllability assertion about arbitrary velocities in (10).

# Proposition 452. A uniform transverse derivative estimate on an unbounded slab, independent of the number of active regions

## statement

Let \(\Phi(x)=e^{ik|x|}/(4\pi |x|)\). Use coordinates \(x=(x',z)\) with \(z=e\cdot x\) for an arbitrary real unit vector \(e\). For every compactly supported \(H^{-1}(\mathbb R^3)\) source \(\nu\) in \(|z|\le H\),
\[
 \|\partial_z(\Phi*\nu)\|_{L^2(|z|\le H)}
       +\|\widehat\nu(k\theta)\|_{L^2(|e\cdot\theta|>\delta)}
                       \le C\|\nu\|_{H^{-1}},                       \tag{452.1}
\]
for \(0<\delta<1\), where the constants do not depend on horizontal size. Use \(\widehat\nu(\xi)=\langle\nu(x),e^{-i\xi\cdot x}\rangle\).

Consider finitely many centers \(x_i\) in a fixed slab with horizontal separations at least \(L\), packets \(\nu_i\in H^{-1}\) in balls of fixed radius \(a\) at those centers, and receiver balls \(B_i\) there of fixed radius \(b\). For all sufficiently large \(L\), independently of the finite number and positions, and for any fixed integer \(r\ge0\),
\[
 \sum_i\left\|\partial_z\Phi*\sum_{j\ne i}\nu_j
                              \right\|_{C^r(B_i)}^2
                          \le \frac C L\sum_i\|\nu_i\|_{H^{-1}}^2 .   \tag{452.2}
\]
For every smooth angular weight \(\chi\) supported where \(|e\cdot\theta|>\delta\), and any fixed \(M>0\),
\[
 \left|\int\chi(\theta)
     \left(\left|\sum_i\widehat\nu_i(k\theta)\right|^2
                           -\sum_i|\widehat\nu_i(k\theta)|^2\right)d\theta\right|
             \le C_M L^{-M}\sum_i\|\nu_i\|_{H^{-1}}^2 .             \tag{452.3}
\]

## proof

Write a source as \(f_0+\sum_{\ell=1}^3\partial_\ell f_\ell\) with squared sum of \(L^2\) norms at most \(C\|\nu\|_{H^{-1}}^2\), first by the Fourier representation with denominator \(1+|\xi|^2\), then multiplying the distribution by a fixed smooth cutoff one on its support and using the product rule. For (452.1) take the cutoff in the vertical coordinate alone. For each packet use a translated cutoff in its radius-\((a+1)\) ball. Enlarge the vertical working interval to contain all these and the radius-\((b+1)\) receivers.

In horizontal Fourier variables \(\xi\in\mathbb R^2\), write \(\gamma=(k^2-|\xi|^2)^{1/2}\) positive real or positive imaginary. The outgoing kernel is
\[
 \frac{i}{2\gamma}\exp(i\gamma|z-z'|).
\]
This follows from the one-dimensional derivative jump for \(-\partial_z^2-\gamma^2\), first with \(k+i\epsilon\), then by the locally integrable inverse square-root limit. Its vertical derivative has kernel
\[
          -\tfrac12\operatorname{sgn}(z-z')\exp(i\gamma|z-z'|).
\]
For horizontal derivative inputs multiply this by \(i\xi_\ell\), and for \(\partial_z f_3\) take its next derivative in \(z\), namely \(-\delta(z-z')-(i\gamma/2)\exp(i\gamma|z-z'|)\). All are uniformly bounded operators on the fixed vertical \(L^2\) interval. On bounded frequencies this is immediate. At \(|\xi|>2k\) use exponential decay at rate comparable to \(|\xi|\) and the integral kernel bound in both variables. The limiting absorption calculation passes first on smooth compact sources and then by continuity in the decomposed norm. This proves the spatial estimate by Plancherel. On the indicated caps use \(\xi=k\theta'\) as coordinates with bounded Jacobian on each hemisphere. The remaining vertical integral against \(e^{-ik\theta_z z}\) costs a fixed constant by Cauchy–Schwarz, and all derivative factors are bounded. This gives the angular estimate.

Each of the vertical operator symbols above is uniformly Hölder \(1/2\) in the horizontal frequency. On a compact frequency disk this follows from the square root and finite vertical interval. At high frequency, differentiation of the kernel costs a bounded prefactor or the factor \(O(|z-z'|)\) on its exponential, giving bounded operator derivatives by the same two integral bounds. Convolve the symbols in \(\xi\) with an approximate identity \(L^2\varphi(L\xi)\), where \(\varphi\) is Schwartz of integral one with inverse transform supported in the horizontal radius-\(1/3\) disk. The operator norm error on the slab is \(O(L^{-1/2})\) by Hölder continuity and Plancherel. The approximating kernels have horizontal range at most \(L/3\).

Apply this to the sum of all decomposed packet inputs. Their enlarged supports are disjoint, so the squared norm of the error is at most \(C L^{-1}\sum_i\|\nu_i\|_{H^{-1}}^2\). On each enlarged receiver the finite-range part comes only from its own input. Subtract the errors for each individual input on its own enlarged receiver, whose squared norms obey the same sum bound. This gives the \(L^2\) version of (452.2) on the enlarged receivers. The off-diagonal field is homogeneous Helmholtz there, giving all the asserted interior estimates.

Finally remove the factors \(e^{-ik\theta\cdot x_i}\) from the transforms. The remaining angular amplitudes have every fixed \(C^m\) norm bounded by \(C_m\|\nu_i\|_{H^{-1}}\) by compact support in centered coordinates. On the support of \(\chi\) the sphere-tangent gradient of \(\theta\cdot(x_i-x_j)\) has magnitude at least \(c|x_i'-x_j'|\) for large \(L\), since the vertical differences are bounded. Integration by parts on the sphere gives the off-diagonal bound \(C_m|x_i'-x_j'|^{-m}\|\nu_i\|\|\nu_j\|\). The row sums of these scalar weights are \(O_m(L^{-m})\) for \(m>2\) by disk packing in the plane. This proves (452.3).

The undifferentiated multiplier has a genuine grazing singularity. The disappearance of that singularity in (452.2) uses the derivative perpendicular to the slab.

# Proposition 453. A pressure bound for unshared active regions with the entire residual retained

## statement

Use Proposition 452 and write \(p(x)=e^{ikd\cdot x}\). Let a compact \(H^{-1}\) source \(\mu\) in the slab have a decomposition
\[
 \mu=\sum_{i=1}^{N}\tau_{x_i}\lambda_i+\nu,\qquad
 I_i=\Phi*\lambda_i,\qquad E^2=\sum_i\|\lambda_i\|_{H^{-1}}^2 ,
\]
where \(\tau\) is translation of distributions, the centers are as in Proposition 452, and \(\nu\) includes every remaining contribution in the slab. In centered coordinates suppose each \(\lambda_i\) is supported on the boundary of a closed Lipschitz solid \(K_i\subset B_a\) with connected interior and connected exterior, with an open ball \(V_i\) compactly contained in its interior. Require that the collection of triples of normalized nonzero packets, solids and balls has compact closure in strong \(H^{-1}\), Hausdorff distance and ball parameters, with every limiting triple obeying these same support and geometry hypotheses. Zero packets may be included using balls from the same compact collection of ball parameters of positive radius. All constants can depend on this collection. Suppose
\[
 \Phi*\mu=p\quad\text{on }x_i+V_i,\qquad
 F(\theta)=-\widehat\mu(k\theta),\qquad
 2\Im F(d)=\frac{k}{8\pi^2}\|F\|_{L^2(S^2)}^2.                 \tag{453.1}
\]
These conditions hold for actual total-field pressures with the balls inside the material. There is no requirement that \(\nu\) be generated independently of the other terms.

Uniformly for large \(L\),
\[
 \begin{split}
 \sum_i\|\partial_e I_i-ik(e\cdot d)p(x_i)p\|_{L^2(V_i)}^2
     &\le C\big(L^{-1}E^2+\|\nu\|_{H^{-1}}^2\big),\\
 E^2&\le C\big(N+\|\nu\|_{H^{-1}}^2+|\widehat\nu(kd)|\big).       \tag{453.2}
 \end{split}
\]
Consequently along sequences with \(L\to\infty,\ \|\nu\|=o(\sqrt N),\ |\widehat\nu(kd)|=O(N)\) one can select a bounded packet at each stage and a subsequence so that, after division by its arrival phase \(p(x_i)\), its limiting interior field satisfies
\[
 I=p+h,\qquad \partial_e h=0,\qquad(\Delta+k^2)h=0                 \tag{453.3}
\]
on the connected interior of a limiting solid for a nonzero limiting packet. For \(e\cdot d\ne0\) the selected limit is necessarily nonzero. For \(e\cdot d=0\) a zero limit is possible and the derivative requirement on it is vacuous. The conclusion for a nonzero limit is local independence along \(e\), without identification of different components of a fiber.

If on every normalized limiting or original triple the transverse derivative of the interior field is **never** a complex multiple of \(p\) on its ball, including the multiple zero, then for large \(L\)
\[
 E^2+Nk^2|e\cdot d|^2\ \le\ C\|\nu\|_{H^{-1}}^2 .                \tag{453.4}
\]
This last estimate does not require the far-field identities.

## proof

The first inequality follows by differentiating the interior identity and applying (452.2) to the off-diagonal terms and (452.1) on the disjoint translated balls to the residual, enlarging the slab by a fixed amount if needed. Fix a smooth nonnegative angular weight \(\chi\) positive on an open set and supported away from grazing. We claim
\[
 \|\lambda_i\|^2\le C\left(
       \|\partial_e I_i\|_{L^2(V_i)}^2+
       \int\chi(\theta)|\widehat{\lambda_i}(k\theta)|^2\,d\theta\right).
\]
Here and below a source norm without a subscript is \(H^{-1}(\mathbb R^3)\). Both observations are continuous on the compact normalized collection. For the first one use (452.1) and absolute continuity of the integral on moving balls. For the second one test against the exponentials with a fixed cutoff. If both observations vanish, analyticity of the transform on the sphere and exterior Rellich uniqueness give zero exterior field. The potential is locally \(H^1\) by local elliptic regularity. In the interior its derivative along \(e\) vanishes by unique continuation from the ball. Its global weak derivative in that direction therefore vanishes almost everywhere, and the field has compact support. It must vanish, so \((-\Delta-k^2)I_i=\lambda_i=0\). This excludes simultaneous vanishing on the compact unit collection and proves the claim. It allows interior Dirichlet resonances.

Sum the claim. By (452.3), (452.1) for the residual, the derivative estimate and bounded ball volumes,
\[
 E^2\le C\big(N+L^{-1}E^2+\|\nu\|^2+\|F\|_2^2\big).
\]
By (453.1) and the uniform centered support bound,
\(\|F\|_2^2\le C(\sqrt N E+|\widehat\nu(kd)|)\). Absorb the small quadratic term and use Young's inequality. This proves (453.2). Under the sequence hypotheses at least half the packets have bounded norm for a suitable bound, and the mean squared error of the derivative tends to zero. Choose among those bounded packets one with minimal error. Pass to a subsequence of the norms, phases and, when needed, normalized triples. On the limit ball the rephased derivative is \(\partial_e p\), which proves the assertion about nonvanishing and gives (453.3) by unique continuation.

Under the last hypothesis compactness also gives
\[
 \|\partial_e I_i-cp\|_{L^2(V_i)}^2
                     \ge c_0(\|\lambda_i\|^2+|c|^2)
\]
with \(c_0>0\). Indeed otherwise normalize the right-hand sum to one and take a limit. A zero limiting packet is impossible because the ball still has positive volume, and a nonzero one contradicts the hypothesis. Insert \(c=ik(e\cdot d)p(x_i)\), sum and absorb \(CL^{-1}E^2\). This proves (453.4). The same argument is uniform in \(e,d\) if the compact test holds for the entire set of limiting directions, by rotation of coordinates in (452.1) and ordinary continuity for the bounded receivers.

# Proposition 454. What a sparse design of active double walls would have to supply

## statement

Consider the following auxiliary designs. A separated site as in Proposition 453 contains one distinct pair \(A_i,B_i\) of smooth original solids in centered coordinates. Use either strict nesting, or the exposed transverse configuration of Proposition 253 with Lipschitz filled solid \(K_i\), connected interior, and a finite smooth rim. All hidden fluid is included in the fill. No symmetry is required. Compare the two unions of translated \(A_i\)'s and of translated \(B_i\)'s in free space. At a true unit-plane match the pressure of the filled exterior on each site belongs to the finite-dimensional space below and obeys (453.1) with \(\nu=0\). The compactness hypothesis of Proposition 453 holds for a finite menu of such pairs, including arbitrary rotations, or for compact smoothly varying families of strictly nested pairs with strict limiting nesting. Take a compact family of interior receiver balls as there.

In particular fix two concentric balls of positive radii \(a_0<b_0\). In a sufficiently small smooth neighborhood of this nested pair, allow **independent** choices of both walls and their orientations at every site. For all sufficiently large slab separations no such finite array can match at the prescribed plane, uniformly in the number of sites, directions and the individual choices. More generally for an actual connected design whose entire pressure satisfies the decomposition and ball conditions of Proposition 453 with packets in these same nearby spaces, the remaining source must satisfy (453.4). In particular it cannot be \(o(E)\) for a sequence of such designs with \(E>0\) and \(L\to\infty\). This last assertion is conditional on the packet description, with unrestricted remainder.

## proof

At a site omit subscripts. Let \(E_0\) be the unbounded joint fluid, \(K=\mathbb R^3\setminus E_0\), and \(Q_j=G_j\setminus\overline{E_0}\) for \(j=A,B\). On the face of \(\partial E_0\) belonging only to \(A\) prescribe the normal derivative of a member of \(\ker(-\Delta_{Q_B}^D-k^2)\), taken toward \(E_0\) from \(Q_B\). Use \(Q_A\) analogously on the other face, using a single eigenfunction per whole open set. Define the packet space to be the \(H^{-1}(\mathbb R^3)\) distributions supported on \(\partial E_0\) having those restrictions as surface densities for some such functions. Empty rooms contribute zero. These eigenspaces are finite dimensional by boundedness and compact Dirichlet embedding. Smooth face traces away from the rim follow locally by Dirichlet regularity. A distribution in \(H^{-1}\) supported on the rim is zero, by the logarithmic tubular cutoffs in Proposition 253. Thus restriction to the two open faces is injective and the dimension of this packet space is at most the sum of the two multiplicities.

The complement of disjoint site balls is connected and each site exterior can escape its own ball before meeting any other site. Hence the global filled solid is exactly the union of the translated fills. At equality the two true fields agree on the whole unbounded joint fluid, with zero traces on its exposed walls. Extending that field by zero on the fill gives a local \(H^1\) function \(U^0\). Then \(\mu=(\Delta+k^2)U^0\) is supported on those walls, is in \(H^{-1}\), and equals the conormal into the unbounded fluid on every open face. On an exposed \(A\) face the field for \(B\) continues smoothly from the exterior into \(Q_B\). Its restriction to that entire room is Dirichlet at \(k^2\), with zero boundary values on its own wall and on the other exposed wall. In particular it belongs to \(H^1_0(Q_B)\), by the zero trace there or by cutting off at small distance from the frontier, using its bounded gradient and continuous zero values. This includes any portion of the bounded common fluid in that room. The same proof applies with labels reversed. The individual translated summands therefore belong to the indicated spaces. The outgoing representation \(U^0=p-\Phi*\mu\) follows by the free equation and radiation. The optical identity follows from the true exterior flux, or by pairing the interior equality with \(\bar\mu\) in the trace sense and taking imaginary parts using \(\Im\Phi(x)=k(16\pi^2)^{-1}\int e^{ik\theta\cdot x}\,d\theta\). This proves (453.1). On the filled interior the actual local incident field is exactly \(I_i\), since in centered coordinates it is the plane with its arrival factor minus the potentials of all other sites.

Finite menus give compactness of unit packets by finite dimensionality and rotation continuity. For smooth compact nested families use the Dirichlet shell between the two walls. It is connected, since paths in the inner body's exterior can be returned inside the outer wall by detouring in a connected interior collar of that wall. The whole outer conormal is injective on the shell modes by Cauchy uniqueness and continuation. Pull back along smooth identifications converging to the identity at a limiting pair, using tubular extensions of the two wall graphs. Shell eigenfunctions normalized in volume \(L^2\) have uniform bounds in every fixed Sobolev norm, by the energy identity and smooth uniform elliptic estimates on the limiting shell. Subsequential smooth convergence gives a nonzero limiting mode. Its outer conormal is nonzero. The conormal distributions converge in ambient \(H^{-1}\). For instance in graph coordinates the difference of two test traces at graph heights differing by \(\epsilon\) in sup norm costs at most \(C\sqrt\epsilon\) times the \(H^1\) test norm in local \(L^2\), by integration in the vertical coordinate. The smooth coefficients and area factors converge uniformly. This proves the asserted compactness after normalizing the conormals.

On a concentric shell each mode has only harmonics with \(\ell(\ell+1)\le k^2 b_0^2\), by projection and the angular energy bound. Its outer layer potential inside the ball is therefore a finite regular spherical expansion. This follows by projecting the free equation onto harmonics and using regularity at the center and outgoing uniqueness for the missing orders. The finite expansion extends to an entire Helmholtz solution decaying as \(O(1/|x|)\) with its first derivatives on the real end, by the fixed-degree spherical Bessel formulas. If its derivative in any direction \(e\) equals \(cp\) on an interior ball, analytic identity and decay give \(c=0\). Constancy on lines and decay give zero interior field. Its exterior trace is then zero too, so outgoing uniqueness and the source equation force the whole packet to vanish.

The uniform lower bound in the last part of Proposition 453 thus holds with positive constant for all sufficiently small smooth deformations. Otherwise a sequence approaching the concentric pair with normalized sum of squared packet norm and squared scalar equal to one and derivative discrepancy tending to zero would contradict the compactness argument just given, after also taking limits of the directions and the balls. One may use a fixed central receiver ball strictly inside the smaller radius. For the arrays use this uniform lower bound directly in the first inequality of (453.2), which needs no other compactness. With \(\nu=0\) all packets must vanish. This contradicts the nonzero plane on the balls. The residual assertion follows by the same absorption.

For a single fixed distinct core with an accessible empty enclosing annulus the older continuation argument in native record 44-PC1 already precludes sufficiently remote passive compensation, even outside slabs. Its stabilization radius need not be uniform under changing both walls. The present uniform estimate concerns active double walls and includes a measured cost for all departures from the packet model. It does not exclude the common controllers of local reference 1365, for which no second wall supplies the asserted mode restriction. The separated unions with multiple sites are auxiliary experiments only.

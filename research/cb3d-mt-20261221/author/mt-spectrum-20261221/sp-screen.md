# One tilted planar screen, its exact inverse, and passage to a smooth conductor

Author lemma for MT. Wavenumber one, outgoing kernel \(\Phi(X)=e^{i|X|}/(4\pi |X|)\). All amplitudes below are complex. The incident plane always has coefficient one. The limiting screen is an auxiliary boundary value problem. Only the positive-thickness approximants can be legal materials.

## 1. Statement in physical units

Let \(P\) be fixed. Let \(d,\ell\) be unit vectors with \(d\ne\ell\), \(n=(d-\ell)/|d-\ell|\), \(\mu=n\cdot d>0\). Write \(\Pi_w\) for projection onto \(w^\perp\). In the plane \(n^\perp\) use the ellipse
\[
 D=\{W:|\Pi_\ell W|^2<2\alpha\},\qquad \alpha>0 .
\]
The screen is the closed plate with relative interior
\[
 \Gamma_R=\{Y=c+\sqrt R W: W\in D\},\qquad c=P-R\ell .
\]
For \(R\to\infty\) the true scattered field of this *isolated Dirichlet screen* under \(p(X)=e^{id\cdot X}\) satisfies
\[
 v_R(P+Z)= e^{id\cdot P+iR(1-d\cdot\ell)}
       (e^{i\alpha}-1)e^{i\ell\cdot Z}+o(1).                       \tag{S1}
\]
The convergence holds in every fixed \(C^r\) on fixed compact sets of \(Z\). It is uniform in compact subsets of the given parameter range. In particular, if \(\ell_x<0\) and \(P_x=0\), the entire screen lies strictly on the positive side for sufficiently large \(R\).

The radius factor controls the modulus \(2\sin(\alpha/2)\) monotonically for \(0<\alpha<\pi\). A bounded change of \(R\) controls the phase because \(1-d\cdot\ell=2\mu^2>0\). Both assertions concern the coefficient in (S1). Exact finite-dimensional fitting requires a separate continuity or degree argument. The estimates below also give an operator statement for coupling several screens with no specular transition through any middle one.

## 2. The planar inverse

Identify a screen plane with \(\mathbb R^2\) by orthonormal coordinates \(y\), centered at \(c\). Take the Fourier transform \(\widehat f(\xi)=\int e^{-iy\cdot\xi}f(y)\,dy\) and \(d\lambda=d\xi/(2\pi)^2\). The single layer trace is the compression to the screen of the Fourier multiplier
\[
 \sigma(\xi)=i/(2\gamma(\xi)),\qquad
 \gamma(\xi)=
 \begin{cases}
 \sqrt{1-|\xi|^2},&|\xi|<1,\\
 i\sqrt{|\xi|^2-1},&|\xi|>1 .
 \end{cases}
\]
Indeed for \(1+i\epsilon\) take the tangential Fourier transform of \((-\Delta-(1+i\epsilon)^2)\Phi_\epsilon=\delta\). The decaying one-dimensional solution with derivative jump \(-1\) is \(i e^{i|x_n|\gamma_\epsilon}/(2\gamma_\epsilon)\), with the square root of positive imaginary part. At \(\epsilon\downarrow0\) this converges in distributions, by the integrable singularity \(C|1-|\xi|^2|^{-1/2}\) on bounded frequency sets and the \(C/|\xi|\) tail for large \(|\xi|\). The physical kernel has the same limit.

Let \(V_\Gamma=\widetilde H^{-1/2}(\Gamma)\) denote the closure of compactly supported smooth test densities in \(H^{-1/2}(\mathbb R^2)\). Use the equivalent norm
\[
 \|f\|_*^2=\int |\sigma||\widehat f|^2\,d\lambda .
\]
The lower comparison is immediate. The upper comparison for a *fixed* bounded screen follows from bounded evaluation of \(\widehat f\) on bounded frequency sets by duality against a fixed cutoff plane wave, and the \(C/|\xi|\) high-frequency bound. We never use a uniform upper comparison as the screen grows. With \(\langle S f,g\rangle=\int\sigma\widehat f\,\overline{\widehat g}\,d\lambda\) one has
\[
 |\langle Sf,g\rangle|\le\|f\|_*\|g\|_*,
 \qquad \Re(e^{-i\pi/4}\langle Sf,f\rangle)=2^{-1/2}\|f\|_*^2.
\]
Consequently for any prescribed incident trace \(p\) extended as \(g\) to the plane,
\[
 S f=-p \quad\hbox{on }\Gamma,\qquad
 \|f\|_*\le\sqrt2\|g\|_\natural,\qquad
 \|g\|_\natural^2=\int|\sigma|^{-1}|\widehat g|^2\,d\lambda .         \tag{S2}
\]
It suffices that the last integral be finite. This is the rotated coercive form theorem, with constants independent of the size of \(\Gamma\).

The actual scattered field is the outgoing single layer with density \(f\). Its local \(H^1\) regularity follows by the Fourier formula just proved. For \(|\xi|\ge2\) integrate the squared tangential and normal first derivatives and value in the normal variable, bounded by \(C\int_{|\xi|\ge2}|\xi|^{-1}|\widehat f|^2\,d\lambda\). For \(|\xi|\le2\) the Fourier integral and first derivatives are locally bounded, since \(\widehat f\) is bounded there and \(|\sigma|\) integrable. Both sides have the same trace. For radiation, the source is a compactly supported distribution, and the standard outgoing kernel expansion with finitely many source derivatives applies. Screen uniqueness follows by the outgoing flux identity and exterior continuation, using the trace space justification in §6.

The elementary inverse above was rederived here for the weighted norm. For background the corresponding unweighted screen formulation is in S. N. Chandler-Wilde and D. P. Hewett, *Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens* ([arXiv:1407.6863](https://arxiv.org/abs/1407.6863), §§2–4, especially (34), (36), (53)). The estimates in the following sections are derived directly.

## 3. A modulated trace on a growing screen

Write \(h=\sqrt R\). Consider a screen \(hD\) and the incident trace
\[
 p_h(y)=e^{i\tau\cdot y}a_h(y/h),\quad |\tau|\le 1-c_0<1,\quad
 \mu_\tau=\sqrt{1-|\tau|^2}.
\]
The complex amplitudes are bounded in every fixed \(C^r\) on a uniform neighborhood of the bounded ellipses \(D\). Smooth extensions can be cut off in a fixed compact set. The following estimates are uniform over such classes, with the \(D\)'s from compact parameter ranges. For any such compactly supported \(a_h\), putting \(g_h=e^{i\tau\cdot y}a_h(y/h)\) gives
\[
 h^{-2}\int w(\xi)|\widehat g_h(\xi)|^2\,d\lambda(\xi)
     =w(\tau)\int|a_h(W)|^2\,dW+o(1)                               \tag{S3}
\]
for \(w=|\sigma|,\ |\sigma|^{-1}\) and \(w=|\sigma|^{-1}|1+2i\mu_\tau\sigma|^2\). Indeed \(\widehat g_h=h^2\widehat a_h(h(\xi-\tau))\). Near \(\tau\) the multiplier is uniformly smooth. Off a fixed neighborhood use rapid decay of \(\widehat a_h\), the integrable singularity at the unit circle and at most linear growth at infinity. This also proves (S3) with an \(o(1)\) uniform in the indicated parameters. The last multiplier is zero at \(\tau\).

For \(0<\varepsilon\ll1\), choose smooth cutoffs \(\chi_-,\chi_+\) in the scaled coordinates with \(\chi_-\) supported inside \(D\) and equal to one except in the edge strip of width \(O(\varepsilon)\), and \(\chi_+\) equal to one on \(D\) and supported inside its \(O(\varepsilon)\)-enlargement. They take values in \([0,1]\). At fixed \(\varepsilon\) the derivatives are uniformly bounded. Denote their physical rescalings by \(\chi_{\pm,h}(y)\). The trial density \(f_h^0=2i\mu_\tau p_h\chi_{-,h}\) has a true residual on the screen extended by
\[
 (I+2i\mu_\tau S_{\mathbb R^2})(p_h\chi_{-,h})+
               p_h(\chi_{+,h}-\chi_{-,h}).
\]
From (S2)–(S3) and the area of the strip the exact density \(f_h\) obeys
\[
 \|f_h\|_*=O(h),\qquad
 \limsup_{h\to\infty}h^{-1}\|f_h-f_h^0\|_*\le C\sqrt\varepsilon .     \tag{S4}
\]
The right side constant is independent of \(\varepsilon\), with the order of limits as written. No assertion of pointwise convergence of charge at the rim is used.

## 4. Propagation at distance of order \(h^2\)

Let the receiver be \(X=c+h^2\lambda w+hZ\), for a unit vector \(w\), \(\lambda\) bounded above and bounded away from zero, and \(Z\) in a bounded set. The source point is \(Y=c+hW\). Then
\[
 \Phi(X-Y)=e^{ih^2\lambda+ihw\cdot Z} h^{-2}
                    e^{-ihw\cdot W}\,b_h(Z,W),
 \qquad
 b_h=\frac{\exp(i|\Pi_w(Z-W)|^2/(2\lambda))}{4\pi\lambda}+O(h^{-1}).
\]
Taylor expansion of the Euclidean distance gives this with all fixed derivatives in the scaled coordinates. Multiply by a cutoff in \(W\) equal to one on the source. The last carrier times \(h^{-2}b_h\), and every scaled \(Z\)-derivative after removal of the receiver carrier, have \(\|\cdot\|_\natural\) norm \(O(1/h)\). This follows directly from the scaling of the Fourier transform, since \(|\sigma|^{-1}\le C(1+|\xi|)\) and the carrier frequency is bounded. The same estimate holds for the conjugates. Thus:

* Densities with \(\|f\|_*/h\le1\) produce receiver fields of the form \(e^{ih^2\lambda+ihw\cdot Z}\) times envelopes bounded in all fixed \(C^r\). This conclusion allows arbitrary such densities.
* For the incident traces in §3, in the resulting receiver envelope the replacement \(f_h\mapsto f_h^0\) costs at most \(C_r\sqrt\varepsilon\) in the \(\limsup\) by (S4). The trial envelope is
\[
 2i\mu_\tau\int_D e^{ih(\tau-\Pi_n w)\cdot W}
       b_h(Z,W)\,a_h(W)\,\chi_-(W)\,dW .                           \tag{S5}
\]
When \(|\tau-\Pi_n w|\) is bounded below by a positive constant, this tends to zero with every fixed \(Z\)-derivative by integration by parts at fixed \(\varepsilon\). Letting \(\varepsilon\downarrow0\) gives \(o(1)\) for the exact envelope, uniformly over the incident classes. When \(\tau=\Pi_n w\), replacing \(b_h\) by its leading term and \(\chi_-\) by one in (S5) gives the exact envelope up to \(o(1)\), by the same two limits.

For (S1), \(w=\ell,\ \lambda=1,\ \tau=\Pi_n d=\Pi_n\ell,\ a_h=e^{id\cdot c}\). Use the receiver scaled coordinate \(Z/h\) for a physical displacement \(Z\). The geometric coefficient is
\[
 \frac{2i\mu}{4\pi}\int_D e^{i|\Pi_\ell W|^2/2}\,dW
 =i\int_0^\alpha e^{it}\,dt=e^{i\alpha}-1 .
\]
Here projection onto \(\ell^\perp\) has area Jacobian \(|n\cdot\ell|=\mu\) on \(n^\perp\). The remaining phase is \(e^{iR+i\ell\cdot Z+id\cdot c}\), giving (S1) with its sign.

## 5. A bound for the full inverse in the absence of specular paths

Consider finitely many screens as above with sizes \(hD_j\), allowing different ellipses with uniform bounds, and pairwise center distances comparable to \(h^2\). Write \(w_{ij}=(c_j-c_i)/|c_j-c_i|\) for the direction from \(i\) to \(j\), and \(n_j\) for the normal at \(j\). Assume for some \(c_1>0\)
\[
 |n_j\cdot w_{ij}|\ge c_1,\qquad
 |\Pi_{n_j}(w_{ij}-w_{jk})|\ge c_1
       \quad(i\ne j,\ j\ne k),                                   \tag{S6}
\]
including \(i=k\). On the product of the density spaces take the maximum of \(\|f_i\|_*/h\). Let \(T_{ji}\) send the density on \(i\) to the **negative** single-screen inverse applied to its trace on \(j\), with zero diagonal. Then
\[
                  \|T\|=O(1),\qquad \|T^2\|=o(1).
\]
Indeed the first bullet in §4 gives the uniform envelope class on \(j\), to which (S2)–(S3) apply. For a second propagation, the second bullet applies with the tangential mismatch in (S6), yielding on \(k\) a modulated trace with all fixed envelope derivatives \(o(1)\). The bounds hold on a neighborhood of its entire scaled plate. A cutoff there and (S2)–(S3) give \(o(1)\) in the normalized density norm upon applying the inverse on \(k\). The bounds are operator bounds because every estimate started with any unit vector of the source space and uniform derivative bounds. Summing finitely many paths proves the claim. In particular
\[
              (I-T)^{-1}=(I+T)(I-T^2)^{-1}
\]
is uniformly bounded. An analogous argument applied to an incident plane on \(i\) shows \(Tf^{\rm inc}=o(1)\) in the product norm if all \(|n_i\cdot d|\) are bounded below and \(|\Pi_{n_i}(d-w_{ij})|\) are bounded below for \(i\ne j\). Here \(f^{\rm inc}\) is the list of isolated-screen densities for the plane. This gives the sum of (S1) to \(o(1)\) at common bounded receivers, whenever the individual focusing hypotheses hold. No Neumann expansion from a one-step small-norm assumption is used.

Adding a disjoint fixed smooth bounded central obstacle does not affect this leading approximation for the *incoming* field on any fixed bounded region away from the screens. More precisely, suppose its inverse, as a map from smooth incoming Helmholtz fields on its neighborhood to the exterior scattered field, has the standard bounded smooth dependence and radiation estimates, uniformly on the compact family considered. The field of any unit list of normalized densities has bounded smooth norms on the central neighborhood by §4. Its scatter from the center reaching any screen is a modulated trace with all scaled amplitude derivatives \(O(h^{-2})\), by expanding the kernel from a fixed enclosing sphere as in §4. This follows by Green representation with the bounded Cauchy traces there. The same statement holds for the scatter of the given incident plane from the center. The inverse screen estimate in (S2) and \(|\sigma|^{-1}\le C(1+|\xi|)\) thus give \(O(h^{-2})\) in the product norm for both the additional feedback operator and the additional right side. The uniformly bounded inverse absorbs this. Finally apply the center's true incoming-to-total map. This last step must not be omitted when the observation is near a physical wall.

## 6. Thickening, joining, and what passes to the limit

Here \(R\) and the number of screens have been fixed at finite values. Use a compact continuously varying configuration of pairwise disjoint smooth closed solids and closed elliptic plates, each with positive separation from the others. Suppose that the complement of their union \(K\) is connected, and that a finite tree of smooth simple connecting arcs can be chosen continuously, disjoint except for attachment at distinct regular points, meeting the surfaces normally there. The arcs avoid any protected neighborhood on the solid walls. Let \(C\) denote their union. The estimates below need only a fixed compact parameter family, so there is no claim uniform in the number of screens or in the largest \(R\).

For instance thicken each plate to a filled ellipsoid with exactly that section as its equator and transverse semiaxis \(t\downarrow0\). At finitely many attachment points in the relative interior move the arc endpoints to the appropriate side, choosing the short final segments normal there. Join by outward thin solid necks about the arcs, shrinking the radii after choosing \(t\). These can be arranged to contain the original solids and thickened plates. In normal boundary coordinates use a circular collar replacing the intersection of a flat boundary and a straight normal cylinder. In the two normal section coordinates measuring the radial excess over the neck radius and the longitudinal distance above the boundary, replace the nonnegative axes meeting at the origin by a smooth decreasing rounded arc in the first quadrant, tangent to the axes and agreeing with them outside a square of side smaller than the neck radius. Such an arc is obtained by integrating a unit tangent with a smooth monotone turning angle, constant near both ends, then translating to meet the two axes. Fill the side containing the old solid and neck. Continue with tubular coordinates on the straight final segment and along the curve, adjusting the collar chart to the tube by using a local chart flattening the wall and preserving the central normal, equal to ambient coordinates farther along that segment. The neighborhoods and radii can be taken small enough for disjointness and continuous dependence on parameters, by compactness at each fixed thickness. A tree attachment gives connected material, connected smooth boundary by removal of paired disks and insertion of annuli, and connected exterior by separation. If the original solids are balls topologically, so is the result. Nothing requires a permanent rotational or planar patch on the final thickened plates. For additional small smooth perturbations of the constructed surfaces one can use continuity at each positive thickness.

Call the resulting closed obstacles \(K_t\), where the auxiliary radii are chosen to tend to zero with \(t\). They contain the original solids and plates and lie within \(o(1)\) of \(K\cup C\). For the fixed input plane the actual fields extended by zero on the solids converge in \(H^1\) on every fixed enclosing ball to the solution with the smooth solids and zero-thickness Dirichlet plates. In protected neighborhoods of unchanged walls convergence holds in all fixed smooth norms from the fluid side. These conclusions are uniform over the compact continuously varying configurations, with the parameter convergence understood in smooth charts and with the protected neighborhoods remaining disjoint from the changing parts in the thickening. Here is a variational proof.

Use a large enclosing ball \(\mathcal B\) with a common empty collar. For the limiting \(K\), the space of \(H^1(\mathcal B)\) fields zero in the solids and with zero trace on each open plate is the closure of smooth functions vanishing on a neighborhood of \(K\cup C\), with no prescribed condition at \(\partial\mathcal B\). In fact each finite smooth arc, and each rim of a plate, has zero \(H^1\) capacity. A function zero within distance \(\delta^2\), linear in log distance until distance \(\delta\), then one, has squared gradient integral \(O(1/|\log\delta|)\) by the tubular volume bound. First truncate the real and imaginary parts, then multiply by these cutoffs, to approximate in \(H^1\). Away from the rims the trace-zero approximation follows in a flat chart on each side by extending by zero, translating off the flat boundary and smoothing. A partition of unity gives the claim. The same proof without plates works on a smooth solid. Thus a sequence bounded in \(H^1\) and zero in \(K_t\) has weak limits in the stated limiting space, and each limiting test function admits a strongly converging approximation. For varying parameters take a convergent subsequence. Zero traces on any compact subplate pass to the limit by pulling back by a convergent rigid motion and using weak continuity of trace, and the interior solid condition follows from compact subsets of the interior. Smooth test functions supported off the limiting union remain admissible for all sufficiently close configurations.

On each such closed subspace the weak form is
\[
 B(u,v)=\int_{\mathcal B}(\nabla u\cdot\nabla\bar v-u\bar v)
       -\langle \Lambda u,v\rangle_{\partial\mathcal B},\qquad
 B(u,v)=\langle \partial_\nu p-\Lambda p,v\rangle_{\partial\mathcal B},
\]
where \(\Lambda\) is the outgoing exterior Dirichlet-to-Neumann map of the sphere at frequency one. The form is bounded on \(H^1\), and
\(\Re B(u,u)\ge \|\nabla u\|_2^2-\|u\|_2^2\). For example on a sphere of radius \(r\) the eigenvalues of \(\Lambda\) are the logarithmic derivatives \({h_j^{(1)}}'(r)/h_j^{(1)}(r)\). Their imaginary parts are \(1/(r^2|h_j^{(1)}(r)|^2)>0\) by the Wronskian. Their real parts lie between \(-(j+1)/r\) and \(-1/r\), since \(r^2|h_j^{(1)}(r)|^2\) is a polynomial in \(r^{-2}\) of degree \(j\) with positive coefficients and constant term one. To see the last identity, use the finite inverse-power expansion of \(r h_j^{(1)}(r)\) times \(e^{-ir}\), obtained by the spherical Hankel recurrence from orders 0 and 1. Its squared modulus is an even polynomial in \(1/r\). The equation \(w''+(1-j(j+1)/r^2)w=0\) for \(w=r h_j^{(1)}\) gives the coefficient recursion
\[
 c_0=1,\qquad c_{a+1}=c_a\frac{(2a+1)(j(j+1)-a(a+1))}{2(a+1)}
\]
by differentiating \(|w|^2\) three times. This also bounds the imaginary parts by one. These facts give the claimed form bounds by the trace theorem.

Adding twice the volume mass makes the form coercive. Compactness of the \(H^1\) to \(L^2\) embedding reduces solvability to uniqueness. For a homogeneous solution the imaginary part forces zero spherical trace and hence zero exterior field. Continuation in the connected complement gives zero. For a limiting collection of screens plus a smooth center the single-layer solution with the center's scattered correction belongs to this weak space and satisfies the form by density of the tests, so it is the same solution. If a sequence of approximants had unbounded \(H^1\) norms, normalization, weak compactness, the converging tests just constructed and uniqueness would force the normalized weak limit to vanish. Strong \(L^2\) convergence and the form bound then contradict normalization. The bounded sequence similarly has the unique limiting weak solution. To obtain strong convergence test against the difference with an admissible strong approximation of the limit, use the equation and weak convergence, then apply the form bound. Local elliptic estimates on unchanged wall charts and interior compact subsets give the stated stronger convergence. If the solid wall varies smoothly with the compact parameter, take smooth local pullbacks to one chart before applying the estimates. The same subsequence argument gives continuity of the limiting solutions, and at positive thickness smooth diffeomorphic variation gives continuity of the observations.

One useful separate consequence concerns a *Dirichlet room* that acquires thin appendages. Suppose the varying room contains every compact subset of a bounded limiting Lipschitz room (or a finite disjoint union of such rooms) eventually, and its closure stays in a shrinking neighborhood of the limiting closed room plus finitely many plates and curves of volume zero. Extend room functions by zero to the ball. Any weak \(H^1\) limit vanishes almost everywhere outside the limiting closed room, so lies in the limiting \(H^1_0\) space by the Lipschitz property. Compactly supported smooth tests in the limiting room are recovered. The Dirichlet resolvents of \(-\Delta+1\) on the ball with these zero extensions converge in \(L^2\) operator norm: for any weakly convergent unit-ball data subsequence the solutions are uniformly bounded in \(H^1_0\), and every subsequence has the same strong \(L^2\) limit by the two test properties. The fixed limiting resolvent is compact, so a contradiction with any sequence witnessing non-convergence in norm follows. Hence each isolated complete spectral projection converges, with multiplicities, by integration around a fixed resolvent contour. In applications one must check these room hypotheses on the actual mirror difference and separately establish the needed control of the limiting spectral matrix. The argument supplies no common finite geometry for unbounded lists of constraints.

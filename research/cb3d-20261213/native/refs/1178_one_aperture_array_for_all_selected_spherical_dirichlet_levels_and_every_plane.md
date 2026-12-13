# A single perforated shell at arbitrary spherical Dirichlet levels and all incident directions

## Statement

Let \(R>0\). Choose any nonempty finite subset \(\Lambda\) of the positive Dirichlet eigenvalues of the ball \(B_R\), allowing arbitrarily large angular multiplicities. There are distinct centers \(R\omega_i\) and positive relative radii \(r_i\) on its spherical wall, fixed for the entire set and every incident direction, such that the following holds. Let \(K_\epsilon\) be the sphere with the open geodesic disks of radii \(\epsilon r_i\) deleted. For all sufficiently small \(\epsilon>0\), the true hard screen total has connected nonzero set in its full fluid for every individually prescribed coefficient-one plane with \(d\in S^2,\ k^2\in\Lambda\). For each such \(\epsilon\) there are thickness and area-coverage tolerances as in (1) of one-plane-uniqueness-for-perforated-spherical-shells-at-arbitrarily-high-radial-resonances.md, and an open neighborhood of the selected positive wave numbers, on which every original positive-thickness smooth body satisfying that condition is identified by its one prescribed plane against all original competitors, simultaneously for all \(d\). The thresholds can depend on \(\epsilon\) and on the chosen finite spectrum. The reference and competitor are allowed arbitrary topology with each material, complete smooth embedded one-sided wall and own fluid connected. The data in every assertion are the complete complex FF4 of one incident plane only.

## Proof

Write \(t=kR\). The ball eigenspace at \(k^2\) has the form \(j_l(kr)Y(\omega)\), where \(Y\) belongs to the full space of degree-\(l\) spherical harmonics. For completeness different orders do not share a positive zero. Every positive zero of a spherical Bessel function is transcendental. At a nonzero algebraic real argument \(x\), the finite spherical Hankel formulas would make \(j_l(x)=0\) imply \(e^{2ix}\) is algebraic: the two polynomials in \(1/x\) multiplying the exponentials in \(h_l^{(1)},h_l^{(2)}\) are both nonzero there, since the real-argument Wronskian precludes a zero Hankel function. This contradicts the Hermite–Lindemann theorem. If two distinct orders \(l,l+p\) vanish at \(x\), adjacent orders cannot both vanish by the derivative recurrence and ODE uniqueness. At a zero of \(j_l\), \(j_{l+p}\) is \(j_{l+1}\) times a nonzero polynomial in \(1/x\) with integer coefficients, starting with \(1\) at \(p=1\), of degree \(p-1\) by the three-term recurrence. This again is impossible. In particular at positive zeros of \(j_l\), \(l\ge1\), \(j_0\) is nonzero.

Use the weights \(w_i=r_i^3\), chosen as the normalized areas of positive-area cells of a sufficiently fine finite partition of \(S^2\) (one distinct interior sample point in each). Denote normalized area measure by \(\sigma\) and the sampled measure by \(\mu=\sum_i w_i\delta_{\omega_i}\). Distributions on this sphere of directions are pushed forward to the physical sphere \(S_R\); when interpreted as an ordinary surface density a normalized area mass acquires the fixed factor \(1/(4\pi R^2)\). Let \(g_d=\partial_r U_{B_R}(k,d;R\omega)\) and \(\gamma=k j_l'(t)\ne0\).

The companion radial-shell theorem, independently verified under 20261203T214447Z_45c897f6a1c7, already treats \(l=0\) by precisely such sufficiently fine partitions, using their zero and first moments. We prove that refining the mesh sufficiently also covers every selected \(l\ge1\). Finitely many simultaneous accuracy requirements can be met.

For either \(\nu=\mu\) or \(\nu=\sigma\), let \(\gamma Y_d^\nu\) be the least-squares fit to \(g_d\) in degree \(l\) for the measure \(\nu\). The degree-\(l\) Gram matrix for \(\mu\) is nonsingular for sufficiently fine mesh, by convergence to the positive definite uniform Gram matrix. Define in the ball the regular Poisson solution
\[
   W_d^\nu=P^0\!\left[c_*(g_d-\gamma Y_d^\nu)\nu\right].
\]
Here \(P^0\) is the finite part at \(k^2\) of the real Dirichlet interior Poisson operator, giving the mode-orthogonal homogeneous interior solution on compatible traces. The residual distribution is orthogonal to every degree-\(l\) conormal by the fit. Interior values and all derivatives are integrals against smooth functions of the boundary point, so the interior solution for this distribution is well defined. Uniform Riemann sum convergence gives \(Y_d^\mu\to Y_d^\sigma\) in all sphere derivatives and \(W_d^\mu\to W_d^\sigma\) in every fixed interior compact \(C^b\) norm, uniformly in \(d\) as the sampling mesh tends to zero. In the second convergence the smooth regular Poisson kernel and all its derivatives range over compact continuous families on such interior compacts. There are two choices of small scale here: first choose and keep the finite mesh, then take \(\epsilon\) small with those fixed centers.

For any sequence of incident directions \(d_\epsilon\to d\) at a selected level, the true interior total has the exact decomposition
\[
       U_\epsilon(r,\omega)=j_l(kr)Y_\epsilon(\omega)+\epsilon^3 W_\epsilon(r,\omega),
       \qquad Y_\epsilon\to Y_d^\mu,\quad W_\epsilon\to W_d^\mu             \tag{1}
\]
in all fixed angular norms for the degree-\(l\) coefficient and all compact interior smooth norms for the remainder. Indeed the full-rank aperture formula, verified under 20261203T211653Z_f9422a4c5582, with ordinary ball interior, gives the fit of the limiting mode and weak convergence with bounded variation of \(\epsilon^{-3}\) times the actual trace to \(c_*(g_d-\gamma Y_d^\mu)\mu\). Applying the regular Poisson kernel gives (1). Importantly \(Y_\epsilon-Y_d^\mu\) is merely \(o(1)\); no \(o(\epsilon^3)\) bound for the modes is assumed.

The uniform-area solution is zonal:
\[
 Y_d^\sigma=A_l P_l(\omega\cdot d),\qquad
 A_l={(2l+1)i^l(-ik)\over \gamma t^2h_l^{(1)}(t)},\qquad
 A_0^{g}:=\int g_d\,d\sigma={k\over t}e^{-it}.
\]
These formulas follow from the closed-ball conormal expansion derived in the radial-shell theorem. At a root of \(j_l\), \(h_l^{(1)}(t)=iy_l(t)\), so \(A_l\) is a nonzero real multiple of \(i^l\). Moreover \(t\) is not an integer multiple of \(\pi/2\) for \(l\ge1\). At \(t=h\pi\), the recurrence with initial normalized values \(0,-1/t\) gives nonzero integer polynomials in \(1/t\) in all degrees \(l\ge1\). At \(t=(h+1/2)\pi\) divide by \(\sin t\) and start with \(1/t,1/t^2\); the leading degree increases by one at each recurrence. In both cases \(1/t\) is transcendental. It follows that \(\Im(\bar A_l A_0^g)\ne0\).

Take \(\rho=\bar A_l/|A_l|\) and \(V_d=\Im(\rho W_d^\sigma)\). The order-zero boundary coefficient of \(V_d\) is a nonzero multiple of \(\Im(\rho A_0^g)\), since the degree-\(l\) fit has zero uniform mean for \(l\ge1\). Its radial factor is \(j_0(kr)/j_0(t)\). Thus
\[
 V_d(0)\ne0,\qquad V_d(r_h,\cdot)\not\equiv0
 \quad\hbox{at every positive inner zero }r_h\hbox{ of }j_l(kr).
\]
For the second assertion use \(j_0(kr_h)\ne0\). The continuum \(V_d(r,\omega)\) depends only on \(r\) and \(u=\omega\cdot d\). It is analytic at interior points. The circle latitudes at the \(l\) simple roots of \(P_l(u)\) divide the sphere into angular regions. The positive inner zeros of \(j_l(kr)\) divide \(0<r<R\) into radial intervals. There are finitely many product regions.

We describe quantitative nonvanishing choices for the continuum problem. They hold by strict inequalities and hence survive a sufficiently fine fixed sampling mesh.
   
* At each inner radial zero \(r_h\) and in each angular region choose \(u\) with \(P_l(u)\ne0\) and \(V_d(r_h,u)\ne0\). Such \(u\) exist throughout the indicated open region by analyticity and the nonzero mean at \(r_h\). Choose a short radial segment there on which the latter inequality persists, with endpoints in the two neighboring radial intervals.
* At each angular root \(u_*\) and in each radial interval choose two radii \(s_1,s_2\) in that interval for which \(V_d(s_1,u_*)/j_l(ks_1)\ne V_d(s_2,u_*)/j_l(ks_2)\). If the quotient were constant there, analytic continuation along the ray would give \(V_d(r,u_*)=C j_l(kr)\) at \(r=0\), contradicting \(V_d(0)\ne0\) and \(l\ge1\).
* In some open band \(P_l(u)\Im(\rho g_d(u))\ne0\), since the second factor has nonzero mean. Retain a smaller band with both factors bounded away from zero. For every rotation of the incident axis a sufficiently fine mesh has a center in that band.

The numbers \(u,s_1,s_2,r_h\) and the margins in all these choices are independent of the orientation \(d\), by closed-ball covariance. For every \(d\), \(\Re(\rho Y_d^\mu)\) is \(C^2\)-close to \(|A_l|P_l(\omega\cdot d)\). Its angular zero set consists of \(l\) disjoint smooth latitude graphs, one near each simple root, and its angular regions are connected. Indeed the meridional derivative is bounded away from zero on small disjoint fixed latitude strips, the end signs are opposite there, and the function is bounded away from zero outside these strips. This argument is uniform in meridional longitude. Each product of a radial interval with an angular region of this *fitted real part* is connected. Compact paths in it are nonzero for the actual field for late sequence members by (1).

For an inner radial segment from the first choice, fix its angular direction \(\omega\). On this ray test the imaginary part after multiplying by \(\overline{Y_\epsilon(\omega)}/|Y_\epsilon(\omega)|\). This removes the entire mode in (1), including its unknown error. For fine mesh the limiting rotation differs by a small amount from \(\rho\) or \(-\rho\), according to the sign of \(P_l(u)\); the denominator is bounded away from zero. The rotated imaginary part of \(W_d^\mu\) stays nonzero on the chosen segment by its uniform closeness to \(W_d^\sigma\). Thus the actual field is nonzero on the segment for late \(\epsilon\), joining adjacent radial regions inside each angular band.

For the angular crossings we give the two-radius argument to handle mode errors in (1). Fix a unit \(e\perp d\), and use the meridian \(\omega(u)=ud+\sqrt{1-u^2}\,e\) across the strip about \(u_*\). Put \(Z_\epsilon(u)=\rho Y_\epsilon(\omega(u))\), \(Z(u)=\rho Y_d^\mu(\omega(u))\). For \(s=s_1,s_2\) write
\[
  {\rho U_\epsilon(s,\omega(u))\over j_l(ks)}
           =Z_\epsilon(u)+\epsilon^3 B_\epsilon(s,u),\qquad
  B_\epsilon(s,u)\longrightarrow B(s,u)
           ={\rho W_d^\mu(s,\omega(u))\over j_l(ks)} .
\]
All these convergences are \(C^2\) on the compact strips being used. Let \(z_\epsilon^0\to z\) be the unique zero of \(\Re Z_\epsilon\) there, \(z\) the zero of \(\Re Z\). The real part of the full expression has a single zero \(z_\epsilon(s)\) on the same strip by uniform monotonicity. The mean-value theorem gives
\[
 {z_\epsilon(s)-z_\epsilon^0\over\epsilon^3}
           \longrightarrow-{\Re B(s,z)\over\Re Z'(z)} .
\]
Consequently its imaginary part at that zero equals
\[
 \Im Z_\epsilon(z_\epsilon^0)+\epsilon^3
 \left[\Im B(s,z)-{\Im Z'(z)\over\Re Z'(z)}\Re B(s,z)+o(1)\right].     \tag{2}
\]
The leading term here is the same at both radii, irrespective of its size. For uniform sampling \(\nu=\sigma\) the difference of the bracketed expressions is precisely the nonzero difference in the second choice, since \(z=u_*\) and \(\Im Z'=0\). For the fine fixed mesh, \(z\) stays uniformly near \(u_*\), \(\Re Z'\) is separated from zero, and (by the uniform derivative estimates) the difference remains nonzero. Subtracting (2) at the two radii proves that at least one of the two actual real-part zeros has nonzero imaginary part for each sufficiently late \(\epsilon\). The whole short meridian segment across the strip at that radius is therefore nonzero. Its two endpoints belong to the two predetermined adjacent angular regions in the same radial interval. Either radius suffices, since compact paths to both possible fixed end pairs are available inside their respective regions. Thus every adjacent pair of angular regions connects even if the leading complex fitted harmonic has an entire common zero curve.

Finally, the third continuum choice and the uniform fit show that some fixed center at the limiting \(d\) has \(g_d(\omega_i)\) and \(\gamma Y_d^\mu(\omega_i)\) independent over \(\mathbb R\). Indeed the second complex number is uniformly close to \(\gamma A_lP_l\), with this term bounded away from zero on the smaller band, and \(|\Im(\rho g_d)|\) has a fixed positive margin there. At this center the two-scale normal passage from the companion radial-shell theorem applies: the outer linear slope is \(g_d(\omega_i)\), the inner slope is \(\gamma Y_d^\mu(\omega_i)\), and the scaled residual disk trace is their difference times \((2|D|)^{-1}1\). This conclusion uses only the full-rank trace limit and Taylor bounds on the actual fitted modes, both available here. On the central axis of the open disk the positive harmonic extension of the disk function gives a nonzero scaled field between these independent slopes. From \(L\epsilon r_i\) to fixed normal distance the global \(H^1\) bound \(O(\epsilon^{3/2})\) on the Poisson corrections gives \(C\epsilon^{3/2}s^{-1/2}\) at distance \(s\), dominated by the nonzero linear slopes for large \(L\). Thus a fixed outermost product-region point connects to the nonzero exterior of the ball and then to infinity by C139. In choosing the inner end take its small normal segment short enough that the limiting angular sign is the chosen one and \(j_l(kr)\) has no other root before the end.

Every fixed interior point off the finitely many radial zeros, the origin and the angular zero curves of \(\Re(\rho Y_d^\mu)\) now connects to infinity for late members, by a compact path in its region and the finite connections above. Exterior nonzero limiting points have the same property by C139. The excluded sets have volume zero. Formula (1) and the exterior supported trace bound give the common large ball beyond which all totals are nonzero. A persistent bounded nonzero component would have indicator converging to zero almost everywhere and hence vanishing volume; each such component supports the actual restricted Dirichlet field at \(k^2\) and has volume at least \(c k^{-3}\). This contradiction yields connectedness, by subsequence compactness uniformly over directions and the finitely many levels. At fixed \(\epsilon\), persistence on frequency neighborhoods and the transfer from these zero-volume screens to all smooth reference bodies satisfying (1) are exactly the compact-path, Mosco and interior-volume arguments of the companion theorem. They compare with unrestricted original competitors and require no symmetry of the thickened reference or its competitor.


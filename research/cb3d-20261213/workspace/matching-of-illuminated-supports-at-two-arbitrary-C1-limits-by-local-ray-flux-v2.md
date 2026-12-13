# Illuminated supports from one column at two moving C¹ limits

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A_j,B_j\) be two sequences of original smooth solids whose full complex far fields agree for one \(k_j\to\infty,\ d_j\to d\) at each index. Write \(h=1/k_j\). Suppose they converge to bounded solids \(A,B\) with compact embedded \(C^1\) walls in the following sense. Closed materials converge in Hausdorff distance, with local \(C^1\) graph convergence of the full walls, marked sides and no extra sheets. No convexity or higher derivative control is imposed. All support directions \(N\) in the assertions range over the **unit sphere** \(S^2\). Write \(H_X(N)=\max_{\bar X}N\cdot x\). Use the volume \(L^2\) norms \(\|U_{A_j}\|_{L^2(H\cap G_{A_j},dx)}\) and \(\|U_{B_j}\|_{L^2(H\cap G_{B_j},dx)}\) of the actual total fields, where \(H\) is a common fixed open ball enclosing the two closed limit materials with positive clearance.

* If both norms are bounded then
\[
                        H_A(N)=H_B(N)\qquad (d\cdot N\le0).           \tag{Q1}
\]
* If both norms are only subexponential (logarithm of two plus the norm is \(o(k_j)\)), there exists \(\epsilon>0\) for which (Q1) holds on \(-\epsilon<d\cdot N\le0\).

These are equalities for the limits, and do not assert identification in a single finite experiment.

## Proof

We use equality of the actual totals on the unbounded component of the joint exterior, by Rellich and continuation. All tests take place on fixed neighborhoods chosen before passing to high frequency. The labels \(X,Y\) will denote either ordering of \(A,B\), with their corresponding sequences.

### 1. Availability of energy bounds

In the bounded case we have local \(L^2\) bounds on every fixed ball. Indeed cutting off the scattered field to zero inside the housing with transition in its free annulus gives the outgoing potential of a source with polynomial norm by the equation and interior estimates. For boundedness beyond the housing one may use the following direct energy argument. Take a smooth radial cutoff \(\chi\) equal to zero inward and one outward with transition in that annulus. The outgoing field \(\chi s\) has \(P_h=1+h^2\Delta\) source of \(L^2\) norm \(O(h)\). On bounded balls the free outgoing inverse with fixed compact inputs has local \(L^2\) norm \(O(1/h)\): in three dimensions integrate \(e^{it/h}\sin(t\sqrt{-\Delta})/\sqrt{-\Delta}\) over positive times with the factor \(-1/h^2\), between these input and output cutoffs. This gives the outgoing inverse by the spherical wave formula and vanishes as an integrand beyond the largest relevant distance. Integrating by parts once gives the bound from the \(L^2\) contraction of the cosine. In a sufficiently far ring the scattered part pairs to \(O(h^\infty)\) with a smooth test oscillating against any inward plane direction in a small cone pointing from that ring toward the housing. Indeed its source has polynomial norm and the outgoing kernel phase has uniformly separated gradient there. We use rings large compared with the housing.

In the subexponential case we use instead the outer annulus and strip argument reproduced at the end. For any fixed \(n_0\perp d\) it gives local uniform \(L^2\) bounds on every fixed ball, restricted for each body to
\[
                         n_0\cdot x> H_X(n_0)-\gamma                 \tag{Q2}
\]
with fixed \(\gamma>0\) common to the two. Here (Q2) uses the appropriate body's own support. The argument uses only \(C^1\) convergence for the normal margin. In the far ring the same inward tests for the scattered part give rapid decrease since we may put the cutoff source in a bounded-energy annulus first, as explained there. We will keep compact tube segments in (Q2) with margin whenever using this version. We can take the remote sampling ring fixed before choosing the tilt, and use free annuli as large as needed.

In either version put \(U=U_{X_j}\), extended by zero in the solid. The equation and zero trace give the local bound on \(h\nabla U\) by integration by parts with a cutoff in any region of these estimates. We also have the local wall bound
\[
                         \|Q_j\|_{2}\le C,\qquad Q_j=h\partial_{\nu_j}U ,
\]
with normal out of the material. The divergence of
\(\Re(h\nabla U\otimes h\nabla\bar U)+\tfrac12(|U|^2-|h\nabla U|^2)I\)
is \(\nu_j|Q_j|^2dS/2\) distributionally by the equation and zero trace. Test against a limiting normal times a nonnegative cutoff where its dot product with \(\nu_j\) exceeds \(1/2\).

### 2. Local ray flux

Consider a limiting wall point \(y\) and outward unit velocity \(w\) with \(\nu(y)\cdot w>0\). Use a short clear outgoing segment along \(w\) ending in an open fluid sample, allowing any fixed finite length as long as it is clear of the closed material after \(y\). Require the incoming segment in the mirror direction \(v=w-2(w\cdot\nu(y))\nu(y)\) to be clear before \(y\) from the far ring. Assume the energy requirements above on these fixed tubes. Define on the small patch
\[
 a(x)=-d\cdot\nu(x),\quad e(x)=d+2a(x)\nu(x),\quad
 {\cal L}(x)=(e(x),\pi_{e(x)}x),
\]
where \(\pi_\omega\) denotes orthogonal projection onto \(\omega^\perp\), so the last pair describes an oriented line. The local outgoing flux in a sufficiently small neighborhood of the tested line is zero if \(v\ne d\). If \(v=d\) it is precisely the pushforward of \(a(x)dS(x)\) from this patch by \({\cal L}\), restricted to the neighborhood. We give the normalization, proof and meaning of this assertion.

Use coordinates centred at \(y\) with vertical axis \(\nu(y)\), and write the moving walls locally as \(T_j(z)=(z,g_j(z))\) tending in \(C^1\) to \(T(z)=(z,g(z))\), with \(g(0)=0,\ \nabla g(0)=0\). The capital \(X\) here denotes a spatial position in these coordinates. Parametrize small incoming and outgoing direction patches by
\[
             \omega_\pm(\eta)=(\eta,\ \pm\sqrt{1-|\eta|^2})
\]
near the common horizontal projection \(\eta_0\) of \(v,w\). The graph disk and patches can be made arbitrarily small, keeping the vertical components bounded away from zero. Use smooth tube coordinates \(s=\omega\cdot X\), \(b=\pi_\omega X\) in a smoothly chosen orthonormal frame of \(\omega^\perp\). In each patch choose a smooth amplitude \(a_\pm(\eta,b)\) supported close to \((\eta_0,0)\), and a longitudinal cutoff \(\chi_\pm(s)\) equal to one around the wall crossing. One transition of the cutoff lies strictly in the limiting material and the other in a clear fluid sample. In the incoming case use a sample sufficiently far upstream, in the outgoing case the specified sample. The clear segments, compactness away from their starting point, and transversality at \(y\) allow these choices for all large \(j\). After narrowing the tubes the support meets only the chart, with cutoff one on that intersection. The physical plane in the shifted coordinates may have an irrelevant constant factor of modulus one.

Use the equation \(P_h U=h Q_j\,dS\) and test against \(e^{-i\omega\cdot X/h}a_\pm(\eta,b)\chi_\pm(s)\). We obtain
\[
\begin{split}
  C_{\pm,j}(\eta)
   &= (2\pi h)^{-1}\int_{\partial X_j}
       e^{-i\omega\cdot X/h} Q_j a_\pm(\eta,b)\chi_\pm(s)\,dS\\
   &= (2\pi h)^{-1}\int
       U e^{-i\omega\cdot X/h}
       \left[-2i a_\pm(\eta,b)\chi_\pm'(s)
                  +h\Delta_X(a_\pm\chi_\pm)\right]\,dX .              \tag{P3}
\end{split}
\]
The last term gives \(O(h)\) in \(L^2(d\eta)\). Indeed on each horizontal slice the integral with normalization \((2\pi h)^{-1}\) has bounded \(L^2\) operator norm, uniformly on the bounded interval of slices. Remove the vertical phase, a unit factor on the output, and expand the remaining smooth spatially compact amplitude in horizontal Fourier series on a fixed box, with coefficients summable in the supremum norm over the other variables. Plancherel for each shifted horizontal Fourier transform, then integration over the bounded vertical range, proves this assertion. This bound does not require any field regularity on the wall.



The flux tested by \(|a_\pm|^2\) is the limit of \(\tfrac14\int|C_{\pm,j}|^2\,d\omega\), using spherical measure. It can be compared on identical fluid samples by (P3), with the same global transverse amplitude and the same fluid transition in global coordinates. A change of origin introduces only a unit factor and translations in tube coordinates. One can choose the very same longitudinal cutoff derivative there, allowing dependence on direction to express such a translation. The cutoff derivative on the material side makes zero contribution. Thus with coincident totals on the sample the outgoing fluxes agree, provided the transforms stay bounded as proved below.

For the incoming test the scattered field gives rapid decrease on the fluid transition by the far-ring observation. The plane gives rapid decrease if \(v\ne d\) on a sufficiently small patch. If \(v=d\), the squared norm with spherical measure tends to
\[
                           4\int |a_-(\eta_0,b)|^2\,db .             \tag{Q3}
\]
Indeed use orthonormal tangent coordinates \(\tau\) on the sphere at \(d_j\) and put \(\tau=h\lambda\). After removal of the constant phase, \(h C_{-,j}\) for the plane contribution from the fluid transition converges to \(\pm 2i\) times the unitary two-dimensional Fourier transform of \(a_-(\eta_0,\cdot)\) at \(\lambda\), identifying the frames by a converging rotation. The longitudinal integral is signed one, as the first velocity variation is transverse. The bound \(C_M(1+|\lambda|)^{-M}\) follows from integration by parts in the full spatial variables, and the measure Jacobian after removing \(h^2\) tends to one. This proves (Q3) by Plancherel. The \(O(h)\) errors are taken in norm.

### 3. Comparing the two wall integrals with only C¹ convergence

Absorb the surface Jacobian and a fixed graph cutoff in the pressure \(f_j(z)\), bounded in \(L^2(dz)\), choosing the cutoff one on both wall footprints. For either sign the transform is
\[
      (2\pi h)^{-1}\int e^{-i\varphi_j(z,\eta)/h}
                               A_j(z,\eta) f_j(z)\,dz,
 \quad
 \varphi_j=z\cdot\eta+g_j(z)\omega_3(\eta),\quad
 A_j=a_\pm(\eta,\pi_\omega T_j(z)).
\]
All amplitudes can be restricted by an extra smooth cutoff to the graph disk without affecting the integrals. Their limits are denoted \(A\) locally in this step. For the phase difference between \(z,z'\), write
\[
 \varphi_j(z,\eta)-\varphi_j(z',\eta)
       =(z-z')\cdot[\eta+D_j(z,z')\omega_3(\eta)],\qquad
 D_j=\int_0^1\nabla g_j(z'+t(z-z'))\,dt .
\]
All gradients are sufficiently small on this convex disk that the bracket is a smooth change of variables \(\eta\mapsto\xi\) on a fixed small convex angular chart containing the supports, with uniformly bounded inverse derivatives in the angular variables. This follows by a small Lipschitz perturbation of the identity. Consequently the squared norm equals, up to \(o(1)\),
\[
 \mathcal B_h(c,f_j)=(2\pi h)^{-2}\iiint
   e^{-i(z-z')\cdot\xi/h} c(z,\xi)f_j(z)\overline{f_j(z')}\,d\xi\,dz\,dz',
\quad
 c(z,\xi)=\frac{|A(z,\eta)|^2}
        {|\det\partial_\eta(\eta+\nabla g(z)\omega_3(\eta))|},          \tag{P4}
\]
where \(\xi=\eta+\nabla g(z)\omega_3(\eta)\), extending by zero beyond the chart. Indeed the exact kernel uses \(A_j(z,\eta)\overline{A_j(z',\eta)}\) and the inverse Jacobian for \(D_j\). Its symbol has uniformly bounded derivatives of any fixed order in \(\xi\), and converges to the diagonal symbol in (P4), with these derivatives, uniformly as \(j\to\infty\) and \(|z-z'|\to0\). Compact interior angular support permits extension by zero throughout. Integration by parts in \(\xi\) bounds the kernels by \(C h^{-2}(1+|z-z'|/h)^{-4}\). The part \(|z-z'|>L h\) has operator norm \(O(L^{-2})\) by integration in either spatial variable. In the rest, for fixed \(L\), the diagonal replacement costs \(o(1)\) by the same estimate with vanishing constants. This proves (P4), using only first derivatives of the graphs.

For every nonnegative symbol of this regularity the real part of \(\mathcal B_h(c,f_j)\) has nonnegative lower limit. Here is a direct proof. Take a fixed finite smooth partition with \(\sum_i\zeta_i^2=1\) on the compact support of the inputs, each piece of diameter at most \(\epsilon\), within the chart. Inserting \(\sum_i\zeta_i(z)\zeta_i(z')\) costs \(o(1)\) by the same kernel bound for fixed partition. On each resulting input freeze \(z\) in \(c\) at a point of that piece. The total error is bounded by \(o_{\epsilon\downarrow0}(1)\sum_i\|\zeta_i f_j\|_2^2\) since \(c\) and its first four \(\xi\)-derivatives are uniformly continuous in \(z\). The frozen forms are nonnegative by Plancherel. Taking the limits in this order proves the claim.



We use (P4) with spherical measure, thus multiplying its symbol by \(1/|\omega_3|\). At either crossing the full denominator is now
\[
    |\omega_3-\nabla g(z)\cdot\eta|
             = J(z)|\nu(T(z))\cdot\omega|,\qquad J=\sqrt{1+|\nabla g|^2}.
\]
At equal \((z,\xi)\) the two directions have equal tangential components at the point \(T(z)\), so they are mirror images and these denominators are equal. The map
\[
    (z,\xi)\longmapsto(\eta,\pi_{\omega_\pm(\eta)}T(z))
\]
is a local homeomorphism on each branch. In fact one first passes to \((z,\eta)\) by the small-slope substitution, then projects the transverse graph, with a \(C^1\) inverse in this last step. Choose an outgoing test compactly supported sufficiently near the central line. Pull its amplitude back by this map and transfer to the incoming coordinates. The resulting continuous compactly supported incoming amplitude can be uniformly approximated by smooth ones with supports in a common small chart. To pass through (P4) no derivative convergence is needed. The absolute difference of the two diagonal symbols for a fixed approximation is bounded by \(o(1)\) as approximation improves times a fixed nonnegative smooth bump in \((z,\xi)\) equal to one on all supports. Apply the positivity of (P4) to that majorant plus and minus the symbol difference, first taking the limits in \(j\). The form on the fixed bump is bounded by the kernel estimate. This proves equality of the limiting squared outgoing norm and the incoming norm computed by (Q3) or zero, with the continuous transferred amplitude. In particular the limits exist. For \(v=d\) project the incoming footprint along \(d\), with \(db=a\,dS\). At these points the outgoing velocity is exactly \(e(x)\). This proves the flux assertion. Squared smooth amplitudes determine the local measures by uniform approximation of square roots of nonnegative compactly supported tests.

We also use the following free version. If the entire incoming continuation of an outgoing test line from the sample backward to the remote ring is clear for the other body, with energy bounds along it, the sample flux for that body is zero for \(w\ne d\). Use (P3) with both cutoff transitions in the fluid, the other at the incoming end and no wall term. The plane and scattering tests vanish there in the limit as above. Only the fluid-transition part of (P3) is being compared in all these arguments.


### 4. From a strict support gap to two matching line maps

In the bounded case suppose \(N\) satisfies \(-d\cdot N>0,\ H_X(N)>H_Y(N)\) and take **any** supporting point \(p\) of \(X\) there. Its outward normal is \(N\). In the subexponential version assume failure of the thin-band conclusion. By continuity we may choose strictly illuminated \(N_i\to n_0\perp d\) with this same strict support ordering after passing to a subsequence. Choose any corresponding supporting points \(p_i\), taking \(p_i\to p_0\), so \(n_0\cdot p_0=H_X(n_0)\ge H_Y(n_0)\).

In this latter version the ray \(p_0-[0,\infty)d\) meets \(\bar Y\). Otherwise for large fixed \(i\) the outgoing test velocity \(e_i=d-2(d\cdot N_i)N_i\) at \(p_i\) has a clear backward continuation past \(Y\) to the ring by compact separation, since \(e_i\to d\). Its sample at \(p_i+\rho e_i\) for small \(\rho>0\) lies strictly above both supports in direction \(N_i\), giving coincident totals on a neighborhood for large \(j\). All tubes are within (Q2) with margin after narrowing, since their limiting central segments are at \(n_0\)-height \(H_X(n_0)\) and their lengths are bounded. Sections 2–3 give positive flux on every sufficiently small neighborhood of this line for \(X\), by continuity and strict illumination, and zero for \(Y\) by the free test since \(e_i\ne d\). This contradiction proves the meeting, hence equality of the transverse heights.

Consider
\[
     m(x)=\min_{y\in\bar Y}(d\cdot y+|x-y|).
\]
For the subexponential version \(m(p_i)-d\cdot p_i\to0\) by the meeting and continuity. Every cluster point of minimizers lies on the limiting backward ray by equality in the length bound. Thus all those minimizing feet converge in height to \(H_Y(n_0)\), and their normals to \(n_0\) whenever they are boundary points. We use below one sufficiently large fixed \(i\), omitting its index, with all these height margins. For the bounded version no such preparatory limit is needed.

Take \(x\) on a small open disk of \(\partial X\) about \(p\). Write \(n=\nu_X(x)\) and \(a=-d\cdot n>0\). Every \(y\in\bar Y\) satisfies
\(n\cdot(x-y)>\delta>0\)
by shrinking the disk using the strict supporting gap. For a minimizer put \(t=|x-y|,\ w=(x-y)/t\). The bounds imply \(w\ne d\) and \(n\cdot w\) bounded below by a positive constant. The gradient \(d-w\) at the minimum is nonzero and must point into \(Y\), so \(y\) is a boundary point, \(w-d\) is a positive multiple of \(\nu_Y(y)\), and equal lengths imply transverse specular reflection there. The incoming ray along \(d\) to \(y\) is clear, since an earlier hit gives strict improvement by the triangle inequality with \(w\ne d\). The open segment toward \(x\) is clear, since positive travel along it decreases the objective by the travel length times \(1-d\cdot w\). It stays clear slightly past \(x\).

For \(X\) the outgoing segment from \(x\) in direction \(w\) and the backward ray from \(x\) with velocity \(-v\), \(v=w-2(w\cdot n)n\), are clear as well. Indeed their directions have a uniform positive component along \(N\) after shrinking. Near \(p\) the small slope of a graph over \(N^\perp\) gives clearance up to a fixed travel distance, then the half-space above \(H_X(N)\) suffices. We may take \(x+\rho w\) in that half-space for small fixed \(\rho>0\), reducing the disk again. It is a shared fluid sample, with actual totals identical on a neighborhood for large \(j\). In the strip version all the segments used here satisfy the energy requirement. At \(p_i\) the minimizers have normals tending uniformly to \(n_0\), hence \(w\to d\) by reflection there, and \(v\to d\) as well. Their paths of bounded length stay in (Q2) with margin. For each large fixed \(i\) the margins persist on shrinking the disk by compactness of the minimizer relation.

The sample flux for \(Y\) is positive in every sufficiently small open neighborhood of the line. For \(X\) it would vanish locally unless \(v=d\). It follows that
\[
              w=e(x)=d+2an,\quad y=x-t e(x),\quad \nu_Y(y)=n.
\]
The minimizer is unique because the cost on this line is \(d\cdot x+2a^2t\), strictly increasing with \(t\). It varies continuously by compactness, and the differential of \(m\) along this disk is \(e(x)\cdot dx\), by bounding its differences using the minimizers at the two endpoints. Consequently on the disk
\[
                   m(x)-d\cdot x=2c>0,\qquad t=c/a^2 .               \tag{Q4}
\]
The differential vanishes for the difference since \(n\cdot dx=0\).

Apply the flux equality on one fixed open line neighborhood about the reflected line at \(p\), with corresponding patches at \(p,y(p)\). On each small patch the line map is one-to-one, since a line near the central one crosses a transverse small-slope graph at most once there. After shrinking the disk, all its reflected lines lie in this neighborhood, with matching lower points in the lower patch by continuity. For each compact subset \(E\) of the disk, comparison on its compact line image therefore gives
\[
                  \int_E a\,dS_X=\int_{y(E)}(-d\cdot\nu_Y)\,dS_Y.   \tag{Q5}
\]
In particular \(y\) is injective there. This uses the entire local outgoing measure on the test neighborhood. No absence assertion about other momenta is needed.


### 5. Area on the set of supporting points

We show that the normals of the globally supporting points on a smaller disk have spherical area zero. This step allows a set of such points with no relative interior.

Write the upper disk as \(x(z)=(z,b(z))\) in orthonormal coordinates with last axis \(N\). For \(x'=x(z')\) in the same disk, (Q4) and comparison with the foot at \(x\) give
\[
              0\le (e(x)-d)\cdot(x'-x)+C|x'-x|^2.
\]
Here the distance to the foot is bounded below and the disk may be decreased once. Thus with a uniform constant
\[
      b(z')\ \ge\ b(z)+\nabla b(z)\cdot(z'-z)-C|z'-z|^2 .           \tag{Q6}
\]
At a global supporting point \(z\) the affine function on the right without the quadratic is also an upper bound on the disk. On a smaller closed disk let \(S\) be the closed set of such supporting parameters, that is, the tangent plane bounds the entire closed \(X\) from above. Then for \(z\in S\) and **arbitrary nearby** \(q\) in the open disk,
\[
                         |\nabla b(q)-\nabla b(z)|\le C'|q-z|.
\]
Indeed apply (Q6) at \(q\) toward \(q\pm |q-z|u\) for every unit \(u\), bound from above by the plane at \(z\), and use (Q6) at \(z\) toward \(q\). In particular the normal and the foot map are Lipschitz on \(S\), the latter by (Q4).

Extend \(\nabla b|_S\) Lipschitzly to the plane, for instance by scalar Lipschitz extensions of its components. At almost every \(z\in S\) we have density one and differentiability of this extension by the density and Rademacher theorems. In fact the true gradient is differentiable there with the same differential: every \(q\to z\) has distance \(o(|q-z|)\) to \(S\) by density, and the preceding estimate applies from the nearest point. The differential is symmetric by integrating the gradient around shrinking coordinate squares using this first-order expansion, and negative semidefinite by the supporting upper plane and second-order expansion along lines. Thus on the common tangent space at \(x,y\), the normal derivative \(D_x\nu_X=W\) is symmetric positive semidefinite. In graph coordinates its bilinear form on graph lifts is \(-D^2 b/\sqrt{1+|\nabla b|^2}\).

Set \(d_T=d+an,\ P=I-d_T\otimes d_T>0\) on that tangent space. At each such point the differential of the foot map is
\[
                       L=I-2at P^{-1}W .                            \tag{Q7}
\]
Indeed differentiate \(y=x-(c/a^2)(d+2an)\) using \(da=-d\cdot dn\) and \(P^{-1}=I+d_T\otimes d_T/a^2\). Optimality at \(x,x'\) gives
\[
       |x-y|+|x'-y'|\le |x-y'|+|x'-y|,\qquad y'=y(x').
\]
Expanding this mixed difference at \(x,y\) gives \(u\cdot P L u\ge0\) for every tangent \(u\), since the mixed Hessian of the distance is \(-(I-e\otimes e)/t\) with tangent restriction \(-P/t\), and \(x'\) is arbitrary on the disk. Thus
\[
              0\le P^{1/2}L P^{-1/2}
                  = I-2at P^{-1/2}W P^{-1/2}\le I .
\]
The two-dimensional Jacobian of \(y\) on the wall is \(|\det L|\le1\), with equality only if \(W=0\).

Apply the Lipschitz area formula on the part parametrized by \(S\) to the injective map \(y\). Its tangential differential there is (Q7) almost everywhere, since the true map has this differential at the density points just considered. Taking the corresponding compact set in (Q5), and using equality of the two normals and \(a>0\), forces \(W=0\) almost everywhere on this part. A second application of the area formula, now to the Lipschitz normal on this set, gives spherical area zero for its image. This proves the assertion on every smaller disk, including the case of zero planar measure.

In the bounded case take the entire set of supporting points at all strict-gap illuminated normals in the chosen ordering. Each point admits one such smaller disk with the point in its relative interior. A countable subcover shows that this set of normals has area zero. But it is open, since support functions are continuous and every direction attains a support. Thus it is empty, proving (Q1) by reversing roles and taking limits.

In the strip case the same argument is available for all large \(i\) at \(p_i\). To ensure a whole open set of normals in the argument, choose the \(N_i\) initially with unique \(X\)-support. This is possible inside the open strict ordering, by differentiability almost everywhere of the Lipschitz support on the sphere (a supporting point has fixed normal component and its tangential component is determined by that derivative). At a fixed large \(i\) all supports for nearby normals then lie inside the chosen smaller disk by compactness. This contradicts zero area and proves the second assertion.

### Auxiliary estimates for the subexponential version

In the following estimates \(H\) denotes the original housing ball and the subscript \(C\) denotes either of the two solids. The wall charts need only the normal margin, since the estimates end with the scaled energy. Use \(h=1/k_j\), and incoming tests in the distant ring as in Section 1. The proof of the strip estimate is included below the ring argument.


### An outer ring and a transverse band

We verify a uniform volume bound in sufficiently distant fixed annuli. Use coordinates centered on \(H\). The cutoff of the outgoing scattered field to zero near the bodies, transitioning inside a free annulus in \(H\), is an outgoing free potential of a source \(f\) supported in \(|x|\le R\) with subexponential \(L^1\) norm. This follows by commuting the cutoff through Helmholtz, using the elementary interior gradient estimate there. Take the sign of \(f\) to use the outgoing kernel \(e^{ik|x-y|}/(4\pi|x-y|)\). Here \(k=k_j\). We have \(F(\omega)=\int e^{-ik\omega\cdot y}f(y)\,dy\).

The orthogonal projections onto spherical harmonics of degrees \(\le M k\) and higher degrees split both \(F\) and \(s(r\omega)\) for all \(r\ge 10R+1\). For fixed sufficiently large \(M\) the high parts are exponentially small in \(L^2(S^2)\) and for \(F\) also in supremum norm. Indeed in the complex variable \(z=\omega\cdot y/|y|\) both kernels are analytic for \(|z|\le2\) with bound \(C e^{C_R k}\), uniformly in such \(r\): use the positive branch at zero of \(\sqrt{r^2+|y|^2-2r|y|z}\) which differs from \(r\) by \(O(R)\). Taylor truncation gives uniform error \(C e^{C_R k}2^{-\lfloor Mk\rfloor}\) before integration. Projection onto low degrees costs \(O(1+Mk)\) from \(L^2\) to supremum norm by the addition theorem. This proves the claims.

By the optical theorem with this normalization, \(\|F\|_2^2=(16\pi^2/k)\Im F(d_j)\). This is the usual flux identity obtained by integrating \(\Im(\bar U\partial_r U)\) on a sphere, taking the radius to infinity with the two plane stationary points (the backwards term cancels). Thus the same addition bound on the low part implies \(\|F\|_2=O(1)\). For each outgoing radial coefficient of \(r s(r\omega)\) of degree \(m\le Mk\), write \(g(t)\) for that coefficient with \(t=kr\). Then
\[
 \big(|g'|^2+(1-m(m+1)/t^2)|g|^2\big)'=2m(m+1)|g|^2/t^3 .
\]
The quantity in parentheses tends to twice the squared modulus of the corresponding coefficient of \(F/(4\pi)\). For \(r> 2M+10R+3\) the coefficient of \(|g|^2\) is at least \(1/2\) for large \(j\). Summation and the high part bound prove the asserted uniform annular bound. Fixed separated exterior derivatives cost only powers of \(k\) by local elliptic estimates. In particular the scattering part has no incoming semiclassical wavefront in a still further ring, by the free outgoing representation with a cutoff in this bounded annulus.

Fix any unit \(n_0\perp d\). For a body \(C\) put \(H_C(n)=\max_{\bar C} n\cdot x\). On the whole wall of \(C_j=A_j,B_j\) lying sufficiently close in height to its own support in direction \(n_0\), the normal has dot product at least \(1/2\) with \(n_0\), uniformly in \(j\). Otherwise compactness gives a limiting supporting point with the wrong normal. Use the local estimate (E3) proved in Appendix I with this direction, separately on each body. Subexponential bounds extend from \(H\) to every fixed ball by the cutoff representation. In (E3) take the effective housing to be a sufficiently large ball so all the outer annular bounds just proved hold. There is an \(\eta>0\) such that on every fixed ball we have uniform volume bounds for each total and its scaled gradient in
\[
                        n_0\cdot x>H_C(n_0)-\eta,\qquad C=A,B.          \tag{2}
\]
Indeed choose the levels within the fixed normal margin and then \(\eta\) smaller than the final depth, using convergence of the supports. 

## Appendix I. Local estimate on a band

Use the following elementary estimate. For one body in a common fixed ball called the housing, \(V\) is its zero-extended total, \(r=N\cdot(x-y)\) with \(y\) any support point in direction \(N\). Condition (E1) is \(N\cdot\nu\ge b>0\) everywhere on the wall with \(r>-\tau\). Take \(-\tau<u<v<0\), and let \(L\) enclose the housing with positive clearance. The needed outer bounds are assumed in this estimate and were proved above.
 We claim on every fixed larger ball \(L'\)
\[
 \int_{L'\cap\{r\ge v\}} (|V|^2+|h\nabla V|^2)
    + \int_{\text{wall}\cap\{r\ge v\}}|h\partial_\nu V|^2\,dS
       \ \le\ C\left(1+e^{-a/h}\int_{L\cap\{u<r<v\}} |V|^2\right)=:CE
                                                               \tag{E3}
\]
for some \(C,a>0\) and all sufficiently small \(h\). We may take the annuli and enlarged \(L'\) concentric with \(L\).

Use the zero-extension identities from the zero trace (differentiate on the fluid side and keep the normal stress at the wall),
\[
 \frac{h^2}{2}\Delta|V|^2=|h\nabla V|^2-|V|^2,\qquad
 {\rm div}\left(\Re(h\nabla V\otimes h\nabla\bar V)-
           \frac{h^2}{4}\Delta|V|^2 I\right)=\tfrac12\nu|h\partial_\nu V|^2\,dS .
\]
In particular on smaller fixed strips or annuli the gradient energy is controlled by the volume mass on slightly larger ones, by testing the scalar identity with smooth cutoffs.

Let \(l=(v-u)/6\). Take \(\chi\) a product of a cutoff zero for \(r\le u+l\), one for \(r\ge u+2l\), and a radial cutoff one on \(L'\), zero outside a fixed larger ball. Both take values in \([0,1]\). On this larger ball use
\[
 s=r+\epsilon|x-y|^2,\quad n=\nabla s,\quad A_0=|n|^2,\quad s_0=u+4l,
\]
where \(\epsilon>0\) is fixed so small that \(0\le s-r<l\) there and \(n\cdot\nu\ge b/2\) on the wall there with \(r\ge u\). Write
\[
       p(s)=\exp[-(\lambda/h)(s_0-s)_+^4],\qquad
       g(s)=\int_{-\infty}^s p(t)\,dt,\qquad F'=g ,
\]
where \(0<h\le\lambda\le 1\) and \(\lambda\) will be fixed last. On the bounded range in question
\[
       p/g\le C_1(1+\lambda/h)
\]
by integrating over the preceding interval of length \((1+\lambda/h)^{-1}\), on which \(p(t)/p(s)\) is bounded below uniformly. Here \(C_1\) is independent of \(\lambda,h\). On this range \(g,p,h p',h^2p''\) are uniformly bounded. They are \(O(e^{-a/h})\) on the strip of derivatives of the first cutoff, since \(s\le s_0-l\) there (use half the exponent to integrate the far tail). The exponent \(a>0\) may be decreased.

Test the stress against \(\chi g(s)n\), integrating the Laplacian of \(|V|^2\) twice by parts onto the divergence of this vector field. Terms where derivatives hit \(\chi\) cost \(O(E)\). Indeed the outer transition is in a bounded-energy annulus and factors differentiated from \(g\) in the scalar term have the prefactor \(h^2\). The low transition has exponential smallness and the gradient there is estimated on a slightly larger strip within \(u<r<v\), using an outer annulus overlapping into the clearance of \(L\) for contributions near and outside its edge. We obtain
\[
 \tfrac12\int_{\text{wall}}\chi g(n\cdot\nu)|h\partial_\nu V|^2\,dS+
 \int\chi\left\{p|h n\cdot\nabla V|^2+2\epsilon g |h\nabla V|^2-
                       \tfrac{h^2}4\Delta^2 F(s)|V|^2\right\}\le CE .
\]
Expansion gives
\[
 \Delta^2 F(s)= p''A_0^2+2p'{\rm div}(A_0 n)+pR,\qquad
 R=\Delta A_0+2n\cdot\nabla\Delta s+(\Delta s)^2,
\]
since \(\Delta^2s=0\). Replace the first volume term by the square \(|h n\cdot\nabla(\sqrt p\,V)|^2\). The integral of the old term minus that of the square with weight \(\chi\) is
\[
 \frac{h^2}4\int\chi\big[(2p''-(p')^2/p)A_0^2+
                   2p'{\rm div}(A_0 n)\big]|V|^2
       +\frac{h^2}2\int p' A_0(n\cdot\nabla\chi)|V|^2 .
\]
This uses integration by parts on \(\nabla |V|^2\) with no wall cost. Hence the only remaining potential in the braces is
\[
 \frac{h^2}4 p\big[(\log p)'' A_0^2-R\big]|V|^2 .
\]
Its absolute coefficient is at most \(C_2(\lambda^2+h\lambda+h^2)g\), as \((\log p)''=-12(\lambda/h)(s_0-s)_+^2\). Finally testing the scalar identity by \(\chi g\) gives
\[
          \int\chi g|V|^2\le\int\chi g |h\nabla V|^2+O(E)
\]
because \(\Delta g(s)=p'A_0+p\Delta s\ge0\), with the same cutoff estimates. Fix \(\lambda\) small in terms of the test geometry and \(\epsilon\), then take \(h\) small. Absorb the potential using at most \(\epsilon\) of the gradient coefficient. The remaining terms have favorable signs, and \(g\ge v-s_0>0\) on \(r\ge v\). This proves (E3).




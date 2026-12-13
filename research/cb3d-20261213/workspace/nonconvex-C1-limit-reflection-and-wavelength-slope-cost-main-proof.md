# High-frequency matching at nonconvex C¹ limits and variation of the wall slope on the scale of a wavelength

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a smooth convex reference \(A\) with everywhere positive principal curvatures. Suppose smooth original \(B_j\ne A\) give the same one full complex column as \(A\) at the individual \(k_j\to\infty,\ d_j\to d\), with \(h=1/k_j\). Allow arbitrary topology and no convexity of \(B_j\). Suppose their closed materials converge to the closure of a bounded solid \(K\) with embedded compact \(C^1\) wall, in the sense of Hausdorff convergence and local \(C^1\) graph convergence of their full walls with the material sides marked and no extra sheets. Assume also that the actual totals \(U_{B_j}\) have bounded \(L^2\) norm in their own fluids in a fixed open ball enclosing all solids with clearance.

1. The limiting support satisfies
\[
                       H_K(N)=H_A(N)\qquad (N\cdot d\le0),            \tag{P1}
\]
where \(H\) is the maximum of \(N\cdot x\) on the closed solid. The entire strictly illuminated part of the reference boundary occurs on the limiting wall.
2. Near normal incidence write the top in direction \(N_0=-d\) as \(r=a(z)\) on \(A\) and \(r=b_j(z)\) on \(B_j\), with \(z\in\mathbb R^2\) centred below the top point and \(r=N_0\cdot x\). These charts exist on a fixed disk with \(b_j\to a\) in \(C^1\) and \(b_j<a\). On **every** sufficiently small fixed disk \(D\) about zero, with charts on a larger disk,
\[
     \frac1h \sup_{|u|\le h}\int_D
             |\nabla b_j(z+u)-\nabla b_j(z)|^2\,dz
                           \ \longrightarrow\ +\infty.                \tag{P2}
\]
In particular such matches cannot persist under uniform \(C^{1,1/2}\) bounds, even just near the indicated top once \(C^1\) convergence holds.

For example the norm assumption holds for smooth bodies weakly star-shaped about points of their closed materials, with no uniform strictness required. Thus any family of such bodies precompact in the indicated marked \(C^1\) sense with uniform local \(C^{1,1/2}\) graph bounds admits a single high frequency uniqueness threshold against the fixed reference, in every direction. The theorem does not assume a uniform pointwise curvature bound on the competitors. It leaves individual fixed-frequency collisions open.

## Proof

We use the fixed-reference facts and local gap proof of the appendix. The reflection argument at a moving competitor is given here. The convex competitor assumption in the appendix will not be made on \(B_j\).

### 1. Local energy and two tests on the same wall

Write \(P_h=1+h^2\Delta\), and extend \(U=U_{B_j}\) by zero. The assumed bound and the equation give \(\|h\nabla U\|_{L^2}=O(1)\) on smaller balls by integration by parts with a fixed cutoff, using zero trace. These local bounds can be used on every compact set. Outside a common housing they follow also from equality with the fixed reference and its local bounds (the radial multiplier argument in the appendix). Near each fixed limiting wall point \(y\),
\[
             \|Q_j\|_{L^2(\partial B_j\ {\rm locally})}\le C,\qquad
                       Q_j=h\partial_{\nu_j}U .
\]
Indeed the stress
\[
     {\cal T}=\Re(h\nabla U\otimes h\nabla\bar U)
                     +\tfrac12(|U|^2-|h\nabla U|^2)I
\]
has distributional divergence \(\nu_j |Q_j|^2dS/2\) by the Helmholtz equation and Dirichlet condition, with outward material normal \(\nu_j\). Pair with a fixed limiting normal times a nonnegative cutoff where its dot product with all normals is \(>1/2\). No upper derivative estimates enter. For the weakly star-shaped assertion the multiplier under “Uniform bounds and free rays” in the appended support proof only needs \((x-o_j)\cdot\nu_j\ge0\), with bounded centres \(o_j\), to bound volume energy. The preceding local test supplies pressure bounds regardless of zeros of that weight.

Fix a limiting wall point \(y\) and a direction \(d\) with \(d\cdot\nu(y)<0\), and put
\[
                   w=d-2(d\cdot\nu(y))\nu(y).
\]
We establish the following implication. Suppose the full incoming ray up to \(y\) in direction \(d\) is clear of \(\bar K\) before \(y\). Then on a clear outgoing segment starting at \(y\) in direction \(w\) the following situation is impossible: on an open ball about a point of that segment the total \(U\) is a finite sum of smooth real-phase waves with momenta separated from \(w\), plus a rapidly decreasing error. Here phases and amplitudes may vary with \(j\), with uniformly bounded derivatives of every fixed order (polynomial amplitude cost of fixed degree is also harmless with the same derivative convention), and separation is uniform. We need just this absence test on the outgoing side.

Use coordinates centred at \(y\) with vertical axis \(\nu(y)\), and write the moving walls locally as \(X_j(z)=(z,g_j(z))\) tending in \(C^1\) to \(X(z)=(z,g(z))\), with \(g(0)=0,\ \nabla g(0)=0\). The capital \(X\) here denotes a spatial position in these coordinates. Parametrize small incoming and outgoing direction patches by
\[
             \omega_\pm(\eta)=(\eta,\ \pm\sqrt{1-|\eta|^2})
\]
near the common horizontal projection \(\eta_0\) of \(d,w\). The graph disk and patches can be made arbitrarily small, keeping the vertical components bounded away from zero. Use smooth tube coordinates \(s=\omega\cdot X\), \(b=\pi_\omega X\) in a smoothly chosen orthonormal frame of \(\omega^\perp\). In each patch choose a smooth amplitude \(a_\pm(\eta,b)\) supported close to \((\eta_0,0)\), and a longitudinal cutoff \(\chi_\pm(s)\) equal to one around the wall crossing. One transition of the cutoff lies strictly in the limiting material and the other in a clear fluid sample. In the incoming case use a sample sufficiently far upstream, in the outgoing case the proposed ball. The clear segments, compactness away from their starting point, and transversality at \(y\) allow these choices for all large \(j\). After narrowing the tubes the support meets only the chart, with cutoff one on that intersection. The physical plane in the shifted coordinates may have an irrelevant constant factor of modulus one.

Use the equation \(P_h U=h Q_j\,dS\) and test against \(e^{-i\omega\cdot X/h}a_\pm(\eta,b)\chi_\pm(s)\). We obtain
\[
\begin{split}
  C_{\pm,j}(\eta)
   &= (2\pi h)^{-1}\int_{\partial B_j}
       e^{-i\omega\cdot X/h} Q_j a_\pm(\eta,b)\chi_\pm(s)\,dS\\
   &= (2\pi h)^{-1}\int
       U e^{-i\omega\cdot X/h}
       \left[-2i a_\pm(\eta,b)\chi_\pm'(s)
                  +h\Delta_X(a_\pm\chi_\pm)\right]\,dX .              \tag{P3}
\end{split}
\]
The last term gives \(O(h)\) in \(L^2(d\eta)\). Indeed on each horizontal slice the integral with normalization \((2\pi h)^{-1}\) has bounded \(L^2\) operator norm, uniformly on the bounded interval of slices. Remove the vertical phase, a unit factor on the output, and expand the remaining smooth spatially compact amplitude in horizontal Fourier series on a fixed box, with coefficients summable in the supremum norm over the other variables. Plancherel for each shifted horizontal Fourier transform, then integration over the bounded vertical range, proves this assertion. This bound does not require any field regularity on the wall.

For the outgoing test the first term on the right tends to zero in \(L^2\) by repeated nonstationary integration by parts on the fluid sample and vanishing in the material. This holds for every amplitude in a sufficiently small fixed outgoing patch and tube. For the incoming test the scattered field likewise gives a rapidly decreasing sample integral. Indeed there \(U\) equals the reference total, and the reference scattered wave is a layer with polynomially bounded density on its fixed compact wall. The unit vectors from the sources to the distant upstream sample stay uniformly separated from the tested \(\omega\), so integration in \(X\) gives the assertion. The incident plane term, in contrast, has norm bounded below when the amplitude is nonnegative and positive at \((\eta_0,0)\). To see this take \(\eta=\eta_j+h\lambda\), where \(\omega_-(\eta_j)=d_j\). At \(\lambda=0\) the limiting integral before the normalization and after removing the constant phase is \(-2i\int a_-(\eta_0,b)\,db\) up to a sign, since the fluid transition has signed integral one up to sign. The limit on bounded \(\lambda\)-sets is continuous and the convergence uniform there by the first-order expansion of the direction. A fixed small \(\lambda\)-disk thus gives a strictly positive lower bound for the squared norm after the change of variables. We next show why these two conclusions of (P3) contradict each other.

### 2. Comparing the two wall integrals with only C¹ convergence

Absorb the surface Jacobian and a fixed graph cutoff in the pressure \(f_j(z)\), bounded in \(L^2(dz)\), choosing the cutoff one on both wall footprints. For either sign the transform is
\[
      (2\pi h)^{-1}\int e^{-i\varphi_j(z,\eta)/h}
                               A_j(z,\eta) f_j(z)\,dz,
 \quad
 \varphi_j=z\cdot\eta+g_j(z)\omega_3(\eta),\quad
 A_j=a_\pm(\eta,\pi_\omega X_j(z)).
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

Choose a fixed outgoing amplitude positive in a neighborhood of its central arguments. Its symbol \(c_+\) is strictly positive near \((z,\xi)=(0,\eta_0)\). Now choose the incoming amplitude as in (P3) with support sufficiently small that \(c_-\) is supported inside this positive neighborhood. Indeed the mapping from \(z\) to transverse projection is locally invertible for every tested direction by transversality and is uniformly one-to-one on the small graph, by the small slope. At the centre \(\nabla g=0\) and both angular maps give the same \(\xi=\eta_0\). We have \(c_-\le C c_+\) for a fixed finite \(C\). Applying the positivity just proved to \(C c_+-c_-\) gives
\[
             \|C_{-,j}\|_2^2\le C\|C_{+,j}\|_2^2+o(1),
\]
contrary to (P3). This proves the local reflection assertion without assuming a reflected expansion at the varying wall.

### 3. Recovering the whole illuminated cap

The fixed-reference half-space theorem in the appendix applies to arbitrary original rivals. It gives \(H_{\bar B_j}(N)<H_A(N)\) uniformly in the sense of strict inequality throughout each compact subcap \(d\cdot N<0\) for large \(j\). Thus \(H_K\le H_A\) on the illuminated hemisphere. At a point of equality in the open hemisphere every maximizing point of \(\bar K\) equals the unique \(A\)-support \(x(N)\). Indeed its linear support function touches \(H_A\) from below there on an open neighborhood, so the tangential derivatives agree, and the value fixes the remaining coordinate.

On the open set of strict inequality in the open hemisphere take \(x=x(N)\) and
\[
     m(x)=\min_{y\in\bar K}\{d\cdot y+|x-y|\},\qquad
                 t=|x-y|,\quad w=(x-y)/t
\]
at any minimizer. We have \(N\cdot w>0\), so \(w\ne d\). First variation at the \(C^1\) body gives an incident and reflected pair at \(y\), with \(w-d\) a positive multiple of the outward normal. Indeed the objective gradient \(d-w\) must point into the material, is nonzero, and equal lengths give \(d\cdot\nu(y)<0<w\cdot\nu(y)\). The incoming ray to \(y\) is clear, since an earlier hit would give a strictly smaller objective by strict triangle inequality. The open segment to \(x\) is clear since moving a positive distance along it reduces the objective by that distance times \(1-d\cdot w>0\). It stays clear a little beyond \(x\).

At \(x+\rho w\) for small fixed \(\rho>0\) a neighborhood lies strictly above the supporting plane for both actual materials for large \(j\), so the total agrees there with that of \(A\). Its only possible momenta are \(d\) and the local reflected momentum of the fixed strictly illuminated cap, which tends to \(e(N)=d-2(d\cdot N)N\) as \(\rho\downarrow0\). More precisely on a small neighborhood at fixed \(\rho\) the expansion consists of the incident plane and a smooth reflected phase with classical amplitude, up to arbitrary-order errors, by the fixed-body stationary phase calculation in the appended half-space proof. If \(w\ne e(N)\), choose \(\rho\) and the neighborhood so both momenta stay separated from \(w\), also for the converging directions \(d_j\). This is impossible by Sections 1–2. Thus \(w=e(N)\).

All minimizers lie on the same line \(y=x-t e(N)\), and the cost is \(d\cdot x+2(d\cdot N)^2t\), strictly increasing with \(t\). The minimizer is unique. The minimum is differentiable along the patch with differential \(e(N)\cdot dx\), by bounding differences using each of the two minimizers and using their continuity by compactness and uniqueness. Therefore \(m(x)-d\cdot x\) is a strictly positive constant on each connected component of the strict set, since \(N\cdot dx=0\).

At a relative boundary point inside the open hemisphere, support equality puts \(x\) in \(\bar K\), giving zero cost difference by continuity and the elementary length inequality. Hence a nonempty such component would be the whole open hemisphere by connectedness. On approaching its equator the expression \(2(d\cdot N)^2t\) tends to zero since the distance \(t\) is uniformly bounded. This too is impossible. It proves (P1), including the equator by continuity. The earlier equality argument gives the actual illuminated patch on the limiting wall, even for nonconvex \(K\).

### 4. Cost of slope variation on one wavelength

The convergence gives the asserted local upper graphs in direction \(N_0\) near the top, with no further intersections above. Indeed the limit has the reference cap there and has a unique supporting point at \(N_0\), with a strict height gap off any neighborhood of that point. The normal to \(A\) at each cap point gives a strict upper support bound for \(B_j\) at the same horizontal coordinate, proving \(l=a-b_j>0\). The rays above \(a\) are in the unbounded common exterior. Thus the actual \(U_{B_j}\) realizes the zero Cauchy value and the true conormal of \(A\) on the cap. In particular that cap is analytic by the nonzero physical derivative and implicit function argument of the appendix.

Suppose (P2) fails on one disk, so after passage to a subsequence the supremum of the integrated squared differences is \(O(h)\). Use the first proof of the appendix, from “A reflected wave in a two-sided fixed collar” through its estimate (7), working on compactly smaller disks. All its inputs up to (7) hold here. They are the fixed reference expansion and positive curvature near normal incidence, the analytic cap, (2) of that proof for the strictly positive gap and \(C^1\) convergence, local volume and pressure bounds, and freedom above the graph. Its bound (3) on second derivatives is used only after (7). We replace that step.

Recall
\[
 Z(z)=m(z,b_j(z)) e^{i\theta(z)/h}-1,\qquad
 \theta(z)=(\psi-\phi)(z,b_j(z)),\qquad
                  w(z)=\chi(b_j(z)).
\]
The weight is nonnegative uniformly Lipschitz with support compactly in the disk. The amplitude is positive bounded away from zero with uniformly bounded first derivatives on the graph. The phases are smooth with uniformly bounded derivatives on the fixed collar and agree on the limiting graph, so \(\|\nabla\theta\|_\infty=o(1)\). By the chain rule and the slope assumption, for each fixed integer \(L\ge1\) we have on a disk with room around the support
\[
    \sup_{|u|\le Lh}
       \|\nabla\theta(\cdot+u)-\nabla\theta\|_2
                                 \le C_L h^{1/2}.                     \tag{P5}
\]
For \(|u|\le h\) use the Lipschitz bound on the smooth coefficients composed with the graph and the assumed \(L^2\) bound for the slopes. For larger translations telescope into \(L\) equal steps, staying in \(D\).

For either horizontal coordinate vector \(e\), set
\(\delta(z)=(\theta(z+Lhe)-\theta(z))/h\).
Then \(\|\delta-L\partial_e\theta\|_2\le C_L h^{1/2}\) by (P5), and \(\|\delta\|_\infty=o(1)\) for each fixed \(L\). Consequently
\[
   |\delta(z)|\le 2|e^{i\delta(z)}-1|
        \le C\big(|Z(z+Lhe)|+|Z(z)|+Lh\big)
\]
with \(C\) independent of \(L\) once \(j\) is large enough for that \(L\). The last inequality uses the amplitude lower and Lipschitz bounds. Multiplying the squared estimate by \(w\) and changing variables costs \(O_L(h)\) by boundedness of \(Z\) and the uniform Lipschitz bound on \(w\). Thus
\[
             \int w |h\nabla Z|^2
                   \le \frac{C'}{L^2}\int w |Z|^2+C_L h
\]
by summation and \(|h\nabla Z|\le C(|\nabla\theta|+h)\). Choose \(L\) once large enough to absorb the first term in (7) of that proof. This proves (8) there, with an \(O(h)\) bound on a smaller fixed disk.

The remaining two transported tests and the scaled analytic Cauchy estimate in the appendix now apply verbatim. They use (8) to give a point with \(0<l\le C_0 h\) and then exclude that point by continuation of the fixed physical solution to the lower graph along the free vertical segment. They need no uniform derivatives of the lower graph beyond those already used. This contradiction proves (P2). The uniform threshold assertion follows by taking a contrary sequence, a converging subsequence of directions and the indicated marked graph limit.

## Appendix. Fixed reference estimates, physical support exclusion, local gap proof and volume multiplier


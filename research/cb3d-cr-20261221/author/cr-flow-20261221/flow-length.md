# A lower bound for the total motion with recomputed paired normals

This author calculation addresses the difference between a fixed reference displacement and an actual normal displacement recomputed at every step. It uses L1–L2 of the exposed-face proof and the physical trace estimate (G1). It does not require nested cutoffs, a prescribed rate of error decay, shrinking radii, or uniformly bounded high derivatives on the intermediate states.

## H1. Result

Start with a legal smooth one-room mirror configuration at model frequency one. Assume the initial exposed open face is connected and real analytic, with no analyticity assumption at its edge. Keep a nonempty open patch of this face fixed. The smooth embedded surface of the starting material is denoted \(S\), with outward material normal \(N_0\). Near the edge use geodesic collars \(X_0^\pm(v,\theta)\) on this wall, with \(+\) the exposed side, \(-\) the buried side, \(v>0\) the distance into each side and \(\theta\) the edge arclength. Restrict the motions to a sufficiently small subcollar. The seam is fixed pointwise.

At step \(j\), in the **current** geodesic coordinates \((s,\varphi)\) on each side, displace the corresponding wall points by
\[
                          H_j^\pm(s,\varphi) N_j,
\]
where \(N_j\) is the current material-outward normal. Use smooth speeds supported inside the subcollar at positive distance from the edge for each individual step. They may be supported at arbitrarily small distances as the steps proceed. The other material is always the mirror of the updated one. The case \(H_j^+=H_j^-\) is exactly the sign and pairing rule of (B1), including the step factor there, with both the normals and the geodesic coordinates recomputed.

Track the actual successive maps of the material wall, starting with \(X_0=\mathrm{Id}_S\), so \(X_j:S\to\mathbb R^3\) parametrizes the current wall in a single fixed reference atlas. Define
\[
  L=\sum_j\|X_{j+1}-X_j\|_{C^3(S)},\qquad
  E=\sum_j\|H_j^--H_j^+\|_{C^1(ds\,d\varphi)} .
\]
The last norm means the coordinate sup norms through order one on the common geodesic parameter strip. All constants may use the starting geometry, a fixed collar margin and the starting impedance. The statement is also uniform on compact smooth starting families with nondegenerate geometry, chart and inverse bounds as in G7. It applies to a finite or infinite sequence with a smooth legal one-room endpoint and the indicated wall identification.

If the terminal material matches its mirror for the given single incident wave, and \(L\) is sufficiently small, then
\[
                         \sqrt{\Phi_{\rm start}}\le K(L^2+E).           \tag{H1}
\]
Here \(\Phi_{\rm start}\) uses the true starting envelope pressure. In particular for the paired rule \(E=0\), every successful path has
\[
                 L\ge\min\{L_*,c\,\Phi_{\rm start}^{1/4}\}              \tag{H2}
\]
for suitable \(L_*,c>0\). This concerns a common motion norm, so it also lower bounds stronger motion budgets controlling that norm. It does not say all such motion budgets diverge. If one seeks a near-linear budget \(L=O(\tau_{\rm start}^{\,1-o(1)})\), \(\tau_{\rm start}=\sqrt{\Phi_{\rm start}}\to0\), on a uniform starting family, then (H1) requires genuinely unequal controls of accumulated size \(E\ge c'\tau_{\rm start}\).

## H2. Tracking the two coordinates

Only the small length case needs proof. For all \(j\), \(\|X_j-X_0\|_{C^3}\le L\), and in the infinite case the parametrizations converge in \(C^3\) by summability. In each fixed collar let \(X_j^\pm\) denote the corresponding parametrization on the original coordinates. The normals pulled back by these parametrizations differ from \(N_0^\pm\) by \(O(L)\) in \(C^2\). For small \(L\) all parametrizations are embeddings, by the fixed tubular projection and the \(C^1\) closeness to the base.

Let \(p_j^\pm(v,\theta)\) denote the current geodesic coordinates of \(X_j^\pm(v,\theta)\). On a fixed collar containing the support region with a positive margin,
\[
            \|p_j^\pm-\mathrm{Id}\|_{C^1}
             +\|(p_j^\pm)^{-1}-\mathrm{Id}\|_{C^1}\le K L .             \tag{H3}
\]
We detail this estimate to track the reparametrization cost. Pull back the current metric to the original coordinates. It is \(C^2\)-close to the starting metric with difference at most \(K L\), so its Christoffel symbols are \(C^1\)-close by the same bound. The geodesics start from the fixed seam with the inward perpendicular unit tangent in the corresponding half of the surface. Their initial coordinate data are \(C^1\)-close by \(K L\), in fact unchanged for any finite sequence of motions supported off the seam. The first-order geodesic system on the position and velocity variables has a uniform Lipschitz bound in a slightly larger chart. Comparing it with the starting smooth system and using Gronwall gives \(O(L)\) differences uniformly on a common interval. For the derivative with respect to the initial edge parameter, compare the two linearized systems. Their coefficient matrices differ by \(O(L)\) because the vector fields are \(C^1\)-close and the derivative of the fixed smooth starting vector field is locally Lipschitz. Gronwall again gives \(O(L)\), and the derivative in distance is already the velocity component. Thus the map from current geodesic parameters to reference coordinates is \(C^1\)-close to identity on a common strip. Its inverse has the same estimate on slightly smaller strips by the inverse derivative formula and the collar margin. This is (H3). One may use finitely many angular coordinate patches or periodic lifts. Choose the original support subcollar with space in all these strips, so that the comparison maps and the zero extensions of the speeds are defined wherever used.

Write \(d_j=\|X_{j+1}-X_j\|_{C^3(S)}\) and \(F_j=H_j^+\circ p_j^+\). In the fixed coordinates
\[
                 F_j=(X_{j+1}^+-X_j^+)\cdot (N_j\circ X_j^+),
 \qquad \|F_j\|_{C^2}\le Kd_j.
\]
Since the common \(+\) speed evaluated in the negative chart is \(F_j\circ(p_j^+)^{-1}\circ p_j^-\), equation (H3) gives
\[
       \|H_j^-\circ p_j^--F_j\|_{C^1}
         \le K Ld_j+K\|H_j^--H_j^+\|_{C^1} .                            \tag{H4}
\]
This uses the \(C^2\) bound on \(F_j\) once to compare first derivatives after composition. It avoids any derivative bound on a change of coordinates of order above one. Multiplying by the actual normals and recalling their \(O(L)\) difference from the initial normals gives
\[
 X_{\rm end}^\pm-X_0^\pm=F N_0^\pm+R_\pm,\qquad
 F=\sum_j F_j,\qquad
      \|R_+\|_{C^1}\le K L^2,\quad
      \|R_-\|_{C^1}\le K(L^2+E).                                        \tag{H5}
\]
The same scalar \(F\) occurs on both arms. These are parametrized identities, before any change to terminal normal graphs.

## H3. The endpoint and the physical size of the correction

A matched endpoint has real analytic open exposed face by the analytic graph lemma L1, even at zeros of its pressure. Since the starting face is analytic and a nonempty patch has remained fixed, the identity on connected faces with the same boundary edge in L2 forces the **entire** exposed face to return to the starting one as a set. The endpoint envelope and \(\Sigma\) are therefore the initial ones, regardless of the envelope changes in between.

Let \(d_0\) be the signed distance to \(S\), positive out of the starting material, in a fixed smooth tubular neighborhood. The true terminal \(+\) parametrization takes values in \(S\). Taylor expansion with the integral remainder gives
\[
   0=d_0(X_{\rm end}^+)
          = N_0^+\cdot (X_{\rm end}^+-X_0^+)+O_{C^1}(L^2).
\]
Indeed after differentiating the quadratic remainder, each term still contains either two factors of the displacement or one displacement and one first derivative of it. By (H5), \(\|F\|_{C^1}\le K L^2\). Consequently
\[
                         \|X_{\rm end}-X_0\|_{C^1}\le K(L^2+E).
\]
Outside the chosen support collar there is no displacement. Convert to the actual terminal normal graph over \(S\) by the fixed tubular projection. Its restriction to the terminal embedding is a diffeomorphism to \(S\) with uniformly bounded inverse first derivative since \(L\) is small. For example it is \(C^1\)-close to identity, hence locally invertible and globally injective by the finite chart lower bounds on small pairs and compact separation on the other pairs. The image is open and closed on the connected compact wall. Composition with this inverse yields a scalar height \(w\) of \(C^1\) norm at most \(K(L^2+E)\), supported on the buried side, zero throughout the exposed side and at the seam. The smallness of \(L\) alone also gives a uniform \(O(L)\) bound for this \(C^1\) norm.

A taper proportional to edge distance extends this height to an ambient graph change of \(W^{1,\infty}\) norm at most \(K\|w\|_{C^1}\), disjoint from the opposite exposed face and leaving \(\Sigma\) fixed. For a smooth endpoint the zero extension of the height across the seam is smooth, hence flat there. The taper is therefore smooth at the seam as well. This is the fixed-envelope chart of the Robin proof, applied just to the two endpoints. Pulling back the true exterior Dirichlet equation with the incident sphere condition unchanged, the difference of the bulk forms is \(O(\|w\|_{C^1})\) in operator norm. Bounded inversion for small changes and the fixed trace operator on \(\Sigma\) give
\[
        \|U_{\rm start}|_\Sigma-U_{\rm end}|_\Sigma\|_2
                                                   \le K\|w\|_{C^1}.
\]
The final trace is zero by physical matching. Equation (G1) on the starting geometry now proves (H1). For a fixed starting impedance the same conclusion follows directly by comparing the endpoint room inverses and using the same starting impedance on the terminal room, whose actual zero is independent of the auxiliary impedance. These are comparisons between endpoints, not a false application of a fixed-envelope formula to the intervening moving states.

The entire argument also permits parametrizations of a smooth continuous path tracked by the same material-normal velocities, with \(L,E\) defined by integration of their indicated norms. Indeed (H3) uses only the current displacement bound, and (H4) applies at each time to the velocities. Integrating (H5) yields the same proof. For the discrete version there was no need to assume a path of vanishing error or any signed derivative condition.

## H4. Consequence for a sequence of proposed near-optimal starts

Suppose a sequence of analytic-open-face initial states has \(\tau_{\rm start}>0\) tending to zero in a common nondegenerate compact smooth family. Suppose one attempted infinitely many paired corrections (B1) from each of them, with global upper rate \(\tau_{j+1}\le\rho\tau_j\), \(\rho<1\), preserving the compact smooth geometry and charts and with all estimates of B2 uniform as \(\tau_j\to0\). Suppose also an open exposed patch is untouched on each trajectory.

The ambient increments for those steps have \(C^3\) norm at most \(\tau_j^{1-o(1)}\). Their compositions have uniformly bounded \(C^3\) norms, by the derivative product and lower-derivative induction for a summable sequence of increments, as in T2 of the trajectory proof. In detail the first derivative is bounded by \(\prod_j(1+\|D V_j\|_\infty)\), and at each higher order the remaining chain-rule terms are bounded by the summable \(C^3\) increment norms times products of already bounded lower derivatives. Thus in the material tracking convention \(L\le K\sum_j\tau_j^{3/4}\le K'\tau_{\rm start}^{3/4}\) for sufficiently small starts. The same argument at every fixed order gives a smooth limit with the geometric margins, and continuity of the weak problems gives physical matching if the objective tends to zero. But \(E=0\) in (H1), and
\[
               \tau_{\rm start}\le K''\tau_{\rm start}^{3/2}
\]
is impossible for arbitrarily small positive starts with these uniform bounds. This restriction includes nonmonotone or revisited radial supports and arbitrary cutoffs. It does not assume (T1)–(T4) of the trajectory proof.

For a single fixed starting shape the quantitative lower bound is (H2), with its actual constants. One cannot infer a failure for every finite positive initial error just because an asymptotic family would be impossible. Nor can the argument be restarted at every intermediate state without checking real analyticity of its open exposed face. Smooth localized changes generally do not preserve that property. Possible ways to avoid the conclusion include a physical change of the entire exposed face with no common open patch, a genuinely unequal displacement of sufficient total size, or larger geometric travel. None is shown here to produce an exact match.

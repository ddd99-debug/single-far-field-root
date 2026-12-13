# A prescribed positive scalar reaction across a complete analytic wall and an obstruction at a second closed wall

## Statement

Let \(D\) be a bounded original sound-soft obstacle, \(k>0\), \(d\in S^2\), and \(U=e^{ikd\cdot x}+s\) its genuine outgoing total in the exterior. Let \(\Gamma=\partial D\) and \(q=\partial_\nu U\) for the material-outward normal. A scalar reaction means the real equation \((\Delta+k^2)W=VW\) with \(V\ge0\). It models a change of the interior medium.

**Complete collar.** Suppose \(\Gamma\) is real analytic. In the material collar write \(t\ge0\) for the inward distance. Prescribe any nonnegative smooth \(V(y,t)\) flat at \(t=0\), with uniformly holomorphic tangential extensions in local analytic charts, continuous in \(t\) on a fixed complex neighborhood there. For a smooth-up-to-the-wall result assume the same on smaller neighborhoods for all its finite \(t\)-derivatives. In particular any smooth positive function of \(t>0\) flat at zero qualifies. There is a collar of positive uniform width on the *entire* wall in which the actual two exterior quadratures continue smoothly, with their exterior values and all jets unchanged, under that same prescribed reaction. This includes zeros and critical points of the conormal and arbitrary periodic phase trajectories.

**Phase obstruction at a second wall.** Let \(C\Subset D\) be a proposed second smooth solid and put \(\Omega=D\setminus\bar C\), assumed connected. Suppose the genuine exterior has a free continuation \(Z\) through \(\Gamma\) into a neighborhood of \(\bar\Omega\). Consider a smooth \(W\) in this shell with the true exterior Cauchy data on \(\Gamma\), zero on both complete walls, and a continuous nonnegative real reaction \(V\).

1. A construction \(W=fZ\) with a real \(C^1(\bar\Omega)\) multiplier can only give \(f=1,\ V=0\), and \(Z=0\) on the second wall. There are no restrictions on the zeros, phase critical points or phase orbits of \(Z\).
2. More generally let the interior zero set of \(Z\) be locally of zero Newtonian capacity. If
   \[
           |\nabla\arg W|\ \ge\ |\nabla\arg Z|
             \quad\text{where both fields are nonzero in }\Omega,      \tag{1}
   \]
   then \(V=0\) and \(W=Z\). Here \(\nabla\arg h=\Im(\nabla h/h)\) needs no global argument. In particular pointwise phase-line agreement \(\Im(W\bar Z)=0\) throughout the shell meets (1), even if \(W/Z\) is not initially known to be bounded near the vortex set. Conversely a nonzero positive reaction and two zero walls require a nonempty open set, away from the zeros of both fields, on which the continued physical phase speed is strictly reduced.

Thus the multiplication by a positive function of a first integral used in a local wall chart cannot by itself place a second complete zero wall in an available free branch. The second assertion quantifies the phase change required of a construction that also modifies that branch's phase. The complete-collar statement imposes no such phase constraint.


## Proof

## Construction on the whole analytic wall

Analytic elliptic boundary regularity for the homogeneous analytic Dirichlet condition gives real-analytic conormal \(q\) on \(\Gamma\). Compactness supplies finitely many analytic charts with positive complex widths. In analytic normal coordinates the Euclidean equation has the form
\[
 W_{tt}=-a(y,t)W_t-\Delta_{g_t}W+(V-k^2)W,\qquad
                     W(y,0)=0,\quad W_t(y,0)=-q(y).
\]
The metric coefficients are analytic on uniform smaller chart neighborhoods. Introduce \(W,W_t,W_{y_1},W_{y_2}\). Their system has the form \(\partial_t Y=\mathcal A(t)Y\), with \(\mathcal A(t)\) of first tangential order, and bounded holomorphic matrix coefficients on a fixed complex neighborhood. Starting from analytic data, the time-ordered integral series converges on a smaller neighborhood for a positive time. Explicitly, for the term of order \(n\), divide a spare complex width \(\eta\) into \(n\) equal losses. Cauchy estimates bound the operator product by \((M(1+n/\eta))^n\), while the ordered simplex has volume \(t^n/n!\). This is summable for \(t\) sufficiently small with a bound independent of the point in the smaller chart. The same iteration applied to the difference proves local uniqueness in this tangentially analytic class. Spatial differentiation on a smaller neighborhood and the system give all real time derivatives. The last two components equal the derivatives of \(W\) since their time evolution is that of \(\partial_y W\) and their initial data agree.

The scalar local solutions agree on interior chart overlaps by that uniqueness after coordinate change. A finite cover gives one positive collar width. Flatness of \(V\) and the normal equation determine the same full Taylor jet as the exterior free solution at each wall point, inductively in the normal order. Gluing it to the true exterior therefore gives a smooth solution with the prescribed zero exterior reaction. This construction solves the linear Cauchy equation directly on the analytic wall. For a merely smooth wall the dense-open local construction has different hypotheses. [Local two-quadrature continuation](both-quadratures-continue-through-any-active-wall-patch-with-a-positive-smooth-potential.md)

## Energy identity on a bounded two-wall shell

For any smooth real \(f\), integration by parts against the free equation gives
\[
 \int_\Omega (|\nabla(fZ)|^2-k^2 f^2|Z|^2)
  =\int_\Omega |Z|^2|\nabla f|^2
       +\int_{\partial\Omega}f^2\Re(\bar Z\partial_\nu Z).
\]
The same equality holds for \(C^1\) multipliers by approximation. The surface term is zero if \(fZ=0\) on both walls. The left side for \(W=fZ\) is \(-\int_\Omega V|W|^2\le0\). Thus \(\nabla f=0\) on the dense open set \(Z\ne0\), and then on all of \(\Omega\). True Cauchy data determine the constant as one, since \(q\) cannot vanish on an open wall patch. Continuity of \(V\) and unique continuation give \(V=0\).

For the second assertion put \(\rho=|Z|,\ b=|\psi|\), where \(\psi=\chi W\) for a smooth nonnegative cutoff compactly supported in the shell off the zeros of \(Z\). There \(\Delta\rho+k^2\rho=\rho|\nabla\arg Z|^2\). Testing this scalar equation by \(b^2/\rho\), with the Lipschitz absolute values interpreted in \(H^1\), yields
\[
 \int_\Omega(|\nabla\psi|^2-k^2|\psi|^2)
 =\int_\Omega \rho^2|\nabla(b/\rho)|^2
  +\int_{\{\psi\ne0\}} b^2
                (|\nabla\arg W|^2-|\nabla\arg Z|^2).                  \tag{2}
\]
The polar decomposition of the Dirichlet energy holds almost everywhere, also when \(W\) has further zeros. By (1), (2) is nonnegative. There are cutoffs of this kind with \(\chi W\to W\) in \(H^1\). First discard shrinking boundary strips, using the smooth zero trace of \(W\). On each remaining compact set remove the zeros of \(Z\) by cutoffs of vanishing \(H^1\) cost, possible by local polarity. The boundedness of \(W\) there controls the gradient of the cutoff times \(W\). Passing to the limit gives \(-\int_\Omega V|W|^2\ge0\). A positive value of continuous \(V\) would force \(W\) to vanish on a nonempty open set, inconsistent with the nonzero exterior Cauchy data by unique continuation. Therefore \(V=0\). The free solutions then agree by their common Cauchy data. If \(W\bar Z\) is real, the real ratio has a locally constant sign wherever it is nonzero, proving (1) there.

For example the known free interior continuation of the physical sphere branch has only a locally finite union of real-analytic curves and points as zeros away from the centre and the original wall. In any closed shell excluding the centre, the interior zeros are locally Newtonian polar, by the logarithmic cutoff for a smooth compact curve and finite local analytic stratification. The phase obstruction therefore applies to every proposed smooth inner solid containing the centre, without imposing symmetry on it or on \(V\). [Interior zero set for the sphere column](sphere-data-isolation-at-arbitrary-frequency.md)

A positive collar stopping at a finite depth does not supply a second Dirichlet wall. An unrestricted scalar construction changing the phase and inserting such a wall, and its replacement by one exact homogeneous-fluid sound-soft obstacle, remain **OPEN / NOT_LEAN_FORMALIZED**.

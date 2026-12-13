# Local uniform wall exclusion for any exact single-plane pair with disappearing comparison regions

## Statement

Take any sequence of **distinct** original three-dimensional smooth sound-soft CB pairs with equal full complex far fields for their respective individual coefficient-one planes. The wavenumbers \(k_j\to k>0\) and the directions \(d_j\to d\) may vary. On \(G_{ij}\) let \(U_{ij}\) be the true total fields, use zero extensions on each actual material, let \(E_j\) be the unbounded joint fluid, and set \(W_{ij}=G_{ij}\setminus\bar E_j\). The two fields are allowed to differ in bounded joint-fluid components.

On an open set \(V\), suppose for each side that \(U_{ij}\to U_i\) in \(L^2_{\rm loc}(V)\), where \(U_i\) solves free Helmholtz at \(k\) on \(V\). If \(\mathbf1_{W_{ij}}U_{ij}\to0\) in \(L^2_{\rm loc}(V)\) for both sides, then
\[
        U_{ij}\longrightarrow U_i\qquad\hbox{locally uniformly on }V.   \tag{1}
\]
Consequently every compact subset of \(V\cap\{|U_i|>0\}\) eventually misses the **whole closed** changing material on side \(i\), even if its protrusions could have arbitrarily small capacity, volume and thickness. Strong local \(L^2\) convergence and \(|W_{ij}\cap L|\to0\) for compact \(L\Subset V\) suffice for the second hypothesis. No condition is needed on gradients or wall charts there. An explicit estimate for the local sup norm is given below.

In particular this conclusion holds in the open exterior of the compact core neighborhood \(K_0\) in [the verified hidden-volume theorem](hidden-common-fluid-volume-and-core-field-recovery.md) under its hypotheses. It also gives a reconnection obstruction for finite configurations of smooth solids \(D_{10},D_{20}\) in a fixed housing, each with connected own exterior but possibly disconnected material. Suppose each changing body \(C_{ij}\) is one original connected CB body, and
\[
 |L\setminus C_{ij}|\to0\quad (L\Subset D_{i0}),\qquad
 \operatorname{cap}_N(L\cap\bar C_{ij})\to0\quad (L\Subset G_{i0})
                                                               \tag{2}
\]
for every indicated compact \(L\), where \(G_{i0}\) is the complete own fluid. Then on the unbounded component \(E_0\) of \(G_{10}\cap G_{20}\) both zero-extended true fields converge locally uniformly to their common limiting physical total \(U_0\). Any Hausdorff limit \(K_i\) of the corresponding compact connected bodies is connected, contains \(\bar D_{i0}\), and obeys
\[
                   K_i\cap E_0\subset\{U_0=0\}\cap E_0.              \tag{3}
\]
For example, if a compact separator in \(E_0\) has nonzero common total everywhere and two material components of either limiting configuration lie in different components of its complement, then no such sequence of distinct exact connected pairs exists. This requires neither a shared exposed wall patch nor any upper bound on the relative sizes or shapes of the connections. The limit configurations can already have identical original columns. The general CB conjecture remains open.

## Proof

**The local estimate.** Fix one actual pair at \(t>0\), writing \(u_i\) for any fixed real projection of its zero-extended physical totals, \(w_i=\mathbf1_{W_i}u_i\), and \(L_t=\Delta+t^2\). All these functions are continuous on real space. For \(w_i\) this follows because its boundary in the own fluid is on the unbounded common exterior where the other physical wall carries the zero trace, and its remaining boundary is on the own sound-soft wall. The exposed simultaneous edges have the same zero by continuity. Use the exact full-wall measure bound
\[
 |L_t u_i|\ \le\ L_t f_i,\qquad f_i=2|w_i|+|w_{3-i}| .               \tag{4}
\]
For clarity, write \(\mathbf1_Eu_E=v\) on the unbounded common fluid, extended by zero. The [visible flux inequality](visible-flux-capacitary-reconnection.md) gives \(|L_t v|\le L_t|w_1|+L_t|w_2|\). On each retained Dirichlet region the convex truncations of the two real signs give \(L_t(w_i)_\pm\ge0\) in distributions after zero extension, so \(|L_t w_i|\le L_t|w_i|\). Add the bounds since \(u_i=v+w_i\) almost everywhere. This proves (4) for the actual complete individual source. It also proves \(L_tf_i\ge0\). No equality in hidden common fluid or choice of a single-valued branch across both materials was used.

Let \(u\) be any real free solution at wavenumber \(k\) on \(B_{2r}(x_0)\Subset V\), and take \(t=k_j\). Put
\[
     b=\frac{|t^2-k^2|}{t^2}\|u\|_{L^\infty(B_{2r}(x_0))},\qquad
                   g_\pm=f_i+b\ \pm (u_i-u).
\]
By (4) one has \(L_tg_\pm\ge0\) in distributions. Therefore \(e^{t s}g_\pm(x)\) are continuous subharmonic functions of \((x,s)\) in the four-dimensional product. Apply the ordinary ball mean inequality at \((x,0)\) with radius \(r/2\) for \(x\in B_r(x_0)\), bounding the integral by its absolute value and integrating the fourth coordinate. This gives the quantitative estimate
\[
 \|u_i-u\|_{L^\infty(B_r)}
 \le C e^{tr} \left[
     r^{-3/2}\big(\|u_i-u\|_{L^2(B_{2r})}+
                     2\|w_i\|_{L^2(B_{2r})}+\|w_{3-i}\|_{L^2(B_{2r})}\big)
          + b\right].                                                 \tag{5}
\]
Indeed both \(g_\pm(x)\) are bounded above by the right-hand side, and their maximum dominates \(|u_i(x)-u(x)|\) since \(f_i+b\ge0\). The constant is numerical. The proof controls both signs, not just a subharmonic upper bound on the modulus of an individual scattering field. Were only an isolated physical body approximated, its zero-valued tiny hard protrusions could have escaped a mere \(L^2\) estimate.

Applying (5) separately to the two real quadratures on finitely many balls gives (1). If the volumes of \(W_{ij}\) go to zero locally, write \(\|U_{ij}\|_{L^2(W_{ij}\cap L)}\le \|U_{ij}-U_i\|_{L^2(L)}+\|U_i\|_{L^2(W_{ij}\cap L)}\), which tends to zero. A compact set with nonzero \(U_i\) has a strictly positive minimum modulus. Uniform convergence ensures the zero extension of the actual field cannot vanish there. This excludes the whole changing closed material, including its boundary. The verified hidden-volume theorem supplies exactly the required volume/L2 convergence on its exterior core region, where its limiting core fields solve free Helmholtz.

**Application to disconnected limits.** We give the compactness and access details for (2), including why conditions on microscopic topology can be omitted. For each side choose a sphere strictly enclosing the housing and use the exact outgoing Dirichlet-to-Neumann operator on it. On its ball the zero-extended Dirichlet spaces converge in the sense of Mosco to the energy space with zero values on the limiting solids. For the weak condition, uniform \(H^1\) and hence \(L^6\) bounds, combined with \(|L\setminus C_{ij}|\to0\), give zero limit throughout the interior of each limiting component. Conversely smooth tests vanishing in a neighborhood of these finitely many separated smooth closed solids are dense in that space, by the usual smooth-wall Dirichlet density. On a fixed inner ball their supports are compact in the limiting own fluid. By (2) multiply them by one minus truncated energy-small capacitary cutoffs for the intersections of those supports with the changing material, localizing the cutoffs inside a slightly larger ball if needed. The Sobolev inequality gives convergence in \(L^2\) on bounded sets and the gradients tend to zero. A diagonal proves strong recovery, with unchanged outer traces if cutoffs are taken away from the sphere.

The variational Dirichlet problem in this common ball gives \(H^1\) norms bounded by a constant times one plus the \(L^2\) norms. This follows from the real part of the spherical outgoing boundary form, which is nonpositive, and its bounded incident forcing for \(k_j,d_j\) in a compact parameter set (one may extract \(d_j\to d\)). If a side's norms diverged, normalizing them and passing to the weak equation with the just described strong tests would produce an outgoing, source-free Dirichlet solution on the connected limiting own fluid. It is zero by uniqueness. Compact \(L^2\) convergence combined with the energy estimate contradicts normalization. The identical argument without normalization identifies the strong local \(L^2\) limits as the true fields of the respective configurations for the limiting plane. They agree in \(E_0\) by equality outside the housing and continuation. For statements referring to one \(U_0\) take convergent incident directions; with variable directions the same statements hold subsequentially for each directional limit.

For each compact subset \(L\Subset E_0\), the portion outside \(E_j\) tends to zero in volume. One direct argument, also in the verified visible flux theorem, covers \(L\) by finitely many smooth solid tubes of positive fixed transverse thickness contained compactly in \(E_0\), each running from outside the housing through the part of \(L\) it covers. Parametrize the tube by an interval times a transverse disk with bounded Jacobian and inverse Jacobian. The intersection of the two changing materials with that fixed closed tube has capacity tending to zero by (2) and subadditivity. On each transverse parameter whose longitudinal fiber hits either material, a smooth capacitary test has supremum at least one on the fiber. The one-dimensional \(H^1\) supremum estimate integrated over these parameters bounds their area by \(C\int|\nabla\phi|^2\), the tube \(L^2\) term being bounded by the whole-space Sobolev inequality for \(\phi\). Taking the capacitary infimum gives area tending to zero. Other fibers connect entirely through actual common fluid to outside the housing, hence their interior is in \(E_j\). The tube Jacobian bounds the volume of all excluded fibers. Finite covering proves the assertion, in particular \(|W_{ij}\cap L|\to0\). Apply (1) on \(E_0\).

A Hausdorff limit of nonempty connected compact sets in a fixed compact housing is connected. It contains each limiting component closure: an interior ball missing all sufficiently late materials would violate the first part of (2), and then use closedness. If \(y\in E_0\) has \(U_0(y)\ne0\), choose a small closed ball about it in the same nonzero region. By (1) neither changing material meets this ball for large \(j\), so \(y\notin K_i\). This proves (3). A connected set containing points on two different sides of a compact separator must meet the separator. Equation (3) forbids this if the separator is contained in \(E_0\) where \(U_0\ne0\).

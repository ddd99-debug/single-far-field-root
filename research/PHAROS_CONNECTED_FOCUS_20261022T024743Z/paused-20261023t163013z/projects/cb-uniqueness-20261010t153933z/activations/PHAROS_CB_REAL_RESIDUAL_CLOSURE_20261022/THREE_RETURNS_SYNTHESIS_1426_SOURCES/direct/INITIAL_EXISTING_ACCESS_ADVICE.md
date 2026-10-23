**Joint-INITIAL access through an unchanged existing source row — sub74, 2026-10-23 UTC.**

ADVICE_ONLY. **Neither native16b nor deepR7 already supplies the requested witness. A new shallow joint-initial construction can supply it using an ordinary existing grid row, with no added channel and no alteration of that row or its linked source. For a deepR7 design the same routing construction works after an explicit entry-direction test; its present proof does not establish that test.** No statement below identifies the new design with frozen ac6. The [direct read/hash ledger](INITIAL_EXISTING_ACCESS_READ_LEDGER.md) distinguishes new reasoning, accepted inputs, and author material.

Write \(r(x)=\sqrt{(\sqrt{x_1^2+x_2^2}-32/k)^2+x_3^2}\), \(B=C_{8/k}\), \(x_0=(32/k)e_1\), \(K_0=B_{z_1/k}(x_0)\), and \(K_*=B_{4/k}(x_0)\). Native16b proves \(4<z_1<3\pi/2<5\). Throughout, \(z_1/k<b<8/k\), the housing is \(C_b\), and the original three cavity modes and six real controls are retained. Rows are denoted \(a_p\in\mathbb R^3\setminus\{0\}\); their actual directions are \(\xi_p=a_p/|a_p|\), never replaced by a favorable unit vector.

**The exact reusable material and the missing part.**

| Object | What its text actually supplies | Why it does not already answer this question |
|---|---|---|
| Accepted 16b7be00bddb7233, S items 1–2 | The stationary \(W_3\) on \(G_{C_{3/k}}\), and the complete bare-trace obstruction when \(K_*\subset G_D\) and the exterior component of \(G_D\cap\{r>3/k\}\) meets \(K_*\). | This conditional theorem is directly reusable. Its continuation, reflection and gluing proof need not be rebuilt. |
| Same fact, S item 3; P6.2 lines 434–501 | An accurate finite source **followed by adding** \(a_*=\lambda_*e_1\) at a reserved radial mouth. | It adds one row and channel. Its small error does not make that action admissible under the present restriction. |
| Same fact, P6.3–P6.5 | Literal circular calibration, all I1–I6, six-control protection, identity on \(K_*\), same-root transfer, and preservation of a fluid centreline by smoothing. | Reuse this mechanism after supplying a route for an existing row. The printed radial centreline has the added row's direction. |
| deepR7 S, P4–P5, P7; AUTHOR only | Exactly \(n^2\) nonzero rows, their true directions, normal-ended disjoint routes with actual lengths, complete passive normalization, I1–I6 and a final joint \(n,h\) choice. | P5 routes in \(C_b\setminus\overline K_0\), not its \(r>3/k\) portion. It specifies neither a qualifying inlet nor a cutoff that is identity on \(K_*\). The nonzero phase/outer-angle tests do not supply either geometric predicate. |

The new work needed is a direction-sensitive routing argument and an initial occupancy check. It is not another stationary continuation theorem. Exact source copies are [native16b S](INITIAL_EXISTING_ACCESS_SOURCES/native/16b.S.md), [native16b P](INITIAL_EXISTING_ACCESS_SOURCES/native/16b.P.md), [native428 S](INITIAL_EXISTING_ACCESS_SOURCES/native/428.S.md), and [deepR7 P](INITIAL_EXISTING_ACCESS_SOURCES/deepR7/P.md). DeepR7 is used below for comparison with its literal formulas, not as an accepted predecessor.

**1. An unchanged-row criterion, with an actual route.**

For a fixed nonzero row define its dimensionless inlet radius

\[
\mathcal R(\xi)=\left[(\sqrt{(32+z_1\xi_1)^2+z_1^2\xi_2^2}-32)^2+z_1^2\xi_3^2\right]^{1/2}.
\tag{1}
\]

It is exactly \(k r(x_0+z_1\xi/k)\). The sufficient entry test is

\[
\mathcal R(\xi_{p_*})>3. \tag{2}
\]

Only the route and initial protected supports are selected; \(a_{p_*}\), its sign in every component, its endpoint \(y_{p_*}\), and its direction stay fixed. Here is a construction valid for either a shallow or deep housing.

Use dimensionless torus coordinates

\[
Y_t(\theta,\phi)=((32+t\cos\theta)\cos\phi,(32+t\cos\theta)\sin\phi,t\sin\theta),\qquad \bar b=kb.
\]

In this dimensionless discussion, \(kr\) means \(k r(z/k)\) and the cavity is \(kK_0\). For \(d_0(z)=|z-32e_1|\), one has the exact identity

\[
d_0(Y_t(\theta,\phi))^2=t^2+64(32+t\cos\theta)(1-\cos\phi). \tag{3}
\]

Take a short straight normal segment through the actual inlet \(z_e=32e_1+z_1\xi_{p_*}\). Its inner and outer ends \(z_-,z_+\) have distances \(z_1-\varepsilon,z_1+\varepsilon\) from \(32e_1\). Choose \(\varepsilon>0\) so small that this entire segment has \(kr>3\), \(z_1+\varepsilon<5\), and its outer end remains below the torus radius

\[
t_c=(z_1+\bar b)/2\in(z_1,\bar b).
\]

Write \(z_+=Y_{t_+}(\theta_+,\phi_+)\). Its distance from \(32e_1\) is below 5 and \(t_+>3\). Since \(32+t_+\cos\theta_+\ge24\), (3) implies

\[
32(1-\cos\phi_+)\le25/48.
\]

Along the outward toroidal normal ray at these fixed angles,

\[
\tfrac12\partial_t d_0(Y_t)^2=t+32\cos\theta_+(1-\cos\phi_+)\ge t-25/48>0
\]

for \(t_+\le t\le t_c\). Thus that ray remains outside the cavity and above \(r=3/k\). At \(t=t_c\), travel on the connected torus \(Y_{t_c}(\mathbb T^2)\) to the angles of the **unchanged** outer endpoint \(y_{p_*}\), then follow its toroidal normal to \(t=\bar b\). This torus is outside \(K_0\), because \(d_0\ge t_c>z_1\). The route has positive housing/cavity clearance away from its normal end collars. Small perturbations and smoothing inside these open margins make it embedded and smooth while keeping both prescribed straight normal ends and \(r>3/k\).

There is also an actual cavity-side connection to \(K_*\). At \(z_-\), keep its toroidal radius \(t_->3\) fixed and decrease the principal \(|\phi|\) to zero. Formula (3) decreases its distance to \(32e_1\), so this path stays in \(kK_0\cap\{kr>3\}\). At \(\phi=0\), change \(t\) to \(7/2\), keeping \(\theta\) fixed. The distance to \(32e_1\) there equals \(t\); the path remains in the cavity and ends in \(kK_*\). Choose \(\varepsilon<z_1-7/2\). Its non-normal portion stays at distance at most \(z_1-\varepsilon\) from the cavity centre.

Beyond the housing mouth, extend its outward toroidal normal to some \(8<t<9\). That entire exterior leg is fluid and has \(kr>3\). We have constructed a finite path from \(K_*\) to \(G_B\), with a strict \(r-3/k\) margin, through the one existing inlet and its original outer endpoint. Choose its connector and perturbations to miss the other finitely many prescribed endpoints, then take their normal end collars sufficiently short. The other finitely many routes can then be drawn by native16b P6.3/be009 §3's three-dimensional disjoint-arc construction, avoiding this selected curve. They need not themselves stay above \(3/k\). All lengths and clearances are recorded after smoothing. This changes the initial geometric selection, not any signed row.

**2. A qualifying row really exists in a new shallow initial design.**

This is an unconditional existence argument within the accepted ac6/affc initial source recipe, not an assertion about its frozen instance. Before freezing its initial gap, add

\[
\|g_\delta\|_{C^0}\le1/4. \tag{4}
\]

The actual matched field is zero on \(\partial B\), so \(g_\delta=W|_{\Gamma_\delta}\to0\) uniformly as \(\delta\downarrow0\). Native ac6 P4 explicitly permits selecting this smaller initial gap while retaining its previously selected \(\theta_*,f\), phase conditions and positive source/response pairing. Its original source constants are then evaluated at this one gap; no uniform bound as \(\delta\to0\) is asserted.

For every sufficiently large even \(n\ge8\), the existing grid has rows at \(\phi=s/2\), where \(s=2\pi/n\) and \(\cos(s/2)\ge3/4\). Choose precisely \(p_*=(1,0)\), with \(\theta_i=\theta_*+3s/2\). It is distinct from affc's \(p_+=(0,0)\), \(p_-=(-1,0)\), \(w=(n/2-2,n/2-1)\), and the far-corner \(p_0\) replaced by feedback. Its prescribed row is already

\[
a_p=s^2J_\delta(\theta_i)(\Re g_\delta(\theta_i),\Im g_\delta(\theta_i),\cos(s/2))+e_p,
\qquad |e_p|\le s^8. \tag{5}
\]

No perturbation is made for access: (5) is the original allowed generic perturbation, whatever its selected value. Put \(J_{\min}=b(32/k-b)>0\) and require, before the final \(n\) choice,

\[
s^6/J_{\min}\le1/12. \tag{6}
\]

After division by the positive \(s^2J_\delta(\theta_i)\), the horizontal part of (5) has norm at most \(1/3\), and its third component is at least \(2/3\). Consequently its **actual** direction satisfies

\[
\xi_{p,3}\ge2/\sqrt5,\qquad
\mathcal R(\xi_p)\ge z_1|\xi_{p,3}|>8/\sqrt5>3. \tag{7}
\]

This also supplies the particularly simple cavity segment \(x_0+t\xi_p/k\), \(7/2\le t\le z_1\), on which \(kr\ge7/\sqrt5>3\). The original genericity excludes the exact polar direction, so a sufficiently small protected polar chart still misses the inlet. Its size may depend on this finite design.

There are arbitrarily large even \(n\) satisfying (6), the original source/Gram/feedback predicates, and all original ac6 §8.1 inequalities. The construction policy is specified before this final selection: take such an \(n\), retain its complete original row list, designate the row above, and route it by paragraph 1 before selecting any \(h\) or roots. The route cannot be a fixed numerical curve before its \(n\)-dependent entry is known; the rule and its feasibility hold for every sufficiently large candidate \(n\), so no post-freeze adjustment is involved.

Thus this is a source-preserving way to strengthen a **new common shallow initial design**. It does not require choosing the tiny feedback row to point radially, changing a signed coefficient, adding a channel, or rotating the cavity basis.

**3. All six controls and the whole core ball survive the actual tuning.**

Select the original six-control angular patch away from all actual mouths and the protected polar charts. Near the selected inlet exclude its direction from the support, as already required for every mouth. Choose the radial cutoff to equal one near \(z_1/k\), with support in a sufficiently thin collar whose inner edge is greater than \(4/k\). More specifically, in paragraph 1 it may be supported between \((z_1-\varepsilon/2)/k\) and \((z_1+\varepsilon/2)/k\), decreasing \(\varepsilon\) further so its inner edge exceeds \(4/k\). Then it misses the non-normal parts of both constructed connections; on the remaining normal segment the angular cutoff is zero.

The six profiles remain \(\chi(\omega)Y(\omega)^TT_\alpha Y(\omega)\), for the original basis of symmetric \(3\times3\) matrices. Their Gram is strictly positive on any nonempty open support patch: a quadratic restriction vanishing there vanishes on the sphere and hence has zero matrix. The cutoff equals one radially on the cavity wall, so this protection does not remove any tuning equation. Its derivative costs are finite initial data.

The full ambient map \(T_u\) is therefore identity on a neighborhood of \(\overline K_*\) and on the constructed access path. These are identities for the original six-parameter map, not estimates inferred from \(u_h=O(h^3)\). Native428 supplies the small real root on its original branch after its own diffeomorphism threshold is imposed. A global diffeomorphism fixing \(\overline K_*\) cannot send another point into that ball, by injectivity. Since the untuned smoothed-min material excludes \(K_0\), the **entire** \(K_*\) stays fluid at the actual tuned root.

The same even smoothed minimum is no greater than the ordinary minimum. Its value on a tube centreline is strictly negative; the original normal-mouth extensions remove artificial end caps. Thus rounding cannot delete the selected path. Tuning fixes it. At the selected positive \(h\), its compact portion lies in the open physical fluid and therefore has positive distance from the full material; its \(r-3/k\) margin is also positive. This pays actual access, including the mouths and rounding, not merely a formal curve in unperforated material.

**4. Lengths, circular calibration, full source, and I1–I6.**

After drawing all routes let \(\ell_p\) be their actual dimensionless arclengths. Use exactly the native complete cell constant \(\gamma_{\rm cell}>0\) and disk ground exponent \(\mu>0\), and set

\[
\beta_p=\mu^{-1}\log\frac{|a_p|}{\gamma_{\rm cell}\sqrt{3/(4\pi)}\ell_p^3},\qquad
R_p(h)=\ell_p h(1+h\beta_p),\qquad t_h=h^3e^{-\mu/h}. \tag{8}
\]

The physical radius is \(R_p(h)/k\). In particular

\[
\gamma_{\rm cell}\sqrt{3/(4\pi)}\ell_p^3 e^{\mu\beta_p}\xi_p=a_p. \tag{9}
\]

Equation (9) preserves the full signed row, not just its norm or one column. A different initial route length is paid by its calibrated \(\beta_p\), not by changing \(a_p\). Use the literal circular distance-tube function and width \(h^2/100\) rounding. No transported elliptical tube or altered cell constant enters.

| Native428 input | Qualification for this construction |
|---|---|
| I1 | The same sealed torus \(C_b\), with actual positive \(b-z_1/k\) cavity clearance, reach and margin inside \(44/k\). The thin control collar is strictly internal. Deep and shallow clearances are not interchanged. |
| I2 | Exactly the original finite nonzero rows and their directions/endpoints. The selected route satisfies (2); all routes have actual finite lengths, straight normal ends, positive endpoint/mutual/wall/control separation, nonlocal self-separation and tubular radii. Each finite derivative bound is supplied. The parameter path used here is constant. |
| I3 | The original signed functions, extensions, literal circular tubes, independent wall/tube gradient margins at mouths, and even smoothed-min rounding. All fixed bounds are recomputed for the selected routes. |
| I4 | The complete sealed-housing Poisson kernel, first source derivatives, conormal and required off-diagonal bounds in the unchanged observer. The housing is unchanged by routing, so no missing thin-channel derivative is being assumed. |
| I5 | Exactly \(H=\sum P_y a_p^T\), full \(F=H^\infty\), \(G=F^*F\ge g_*I\), original \(b_{\rm load}=4\pi F(-d)\), the original real symmetric \(A\), and \(c=(A-ikG)^{-1}b_{\rm load}\). These data do not change when a route is drawn. All three coefficients and every cross term remain. |
| I6 | The stationary original \(B\), gap \(8/k-b>0\), original unit plane and full FF4. No moving-outer continuation is inferred. |

All six real equations \(\Re Z=t_h^2A\), the complete three-moment complement and the full original-plane background are retained. Apply native428 only after this entire constant family is supplied. Its finite constants and admissible \(h_0\) can change with the new routing and support. The new choice of \(h>0\) must satisfy all its root/complement/geometry tests, \(h\max_p|\beta_p|<1/2\), tube/rounding sizes below the selected clearances, the full \(\Delta G\le g_*/2\) test and the desired full source and conormal tolerances. Each has a positive eventual threshold at this fixed design, so one common positive \(h\) exists.

For precision, source preservation in (9) is the exact prescribed finite-row datum of the native realization. The actual positive-\(h\) aperture masses are its same-root approximations with the full native error; they are not asserted to equal the limiting row exactly or the masses of a different routing. The reconstruction is

\[
\widehat H_h=t_h^{-1}w_h^{\rm phys},\quad
\widehat G_h=(\widehat H_h^\infty)^*\widehat H_h^\infty,\quad
\widehat b_h=4\pi\widehat H_h^\infty(-d),\quad
\widehat c_h=(A-ik\widehat G_h)^{-1}\widehat b_h,\quad
U_{D_h}=v_h^{\rm phys}+\widehat H_h\widehat c_h. \tag{10}
\]

The full transfer bound is the native \(E_+(h)=C_{\rm bg}K_0h^3+e_HC_c+(H_*+e_H)e_c\to0\), not a one-row approximation. All old fixed-order source-chart tests are imposed at these same roots. Retaining original polar charts uses the protected-patch argument of native16b P6.4; retaining affc's exposed charts uses its full same-root conormal modulus. Routes change their constants, not their positive eventual tolerances.

This retains legal connected material, connected full boundary and own fluid, genus \(n^2\), radius at least \(\ell_{\min}h/(2k)\), reach at least \(c_{\rm geo}h^2/k\), and the whole inverse bound \(C_{\rm data}[1+2/(kg_*t_h^2)]\). Their possibly severe design dependence is part of the qualification. No affordable renewed step or all-order summability follows.

**5. What remains to be checked for deepR7, and the real obstruction.**

DeepR7 P5 supplies \(\xi_p=a_p/|a_p|\), but neither \(\max_p\mathcal R(\xi_p)>3\) nor another access certificate. Its finite exceptional-radius argument proves nonvanishing of analytic phase/response functions; it cannot transport a strict inequality such as (2) from a shallow interval to the deep interval. Nor may (4) be imposed at a deep housing by invoking the shallow small-gap estimate. Its tiny \(p_0\) row also cannot be silently reoriented after its linked source has been selected.

For a new deep grid, an exact sufficient continuum check is: at some interior deep radius \(b_0\) and angles \((\theta_0,\phi_0)\), the actual

\[
a_{b_0}=(\Re g_{b_0}(\theta_0),\Im g_{b_0}(\theta_0),\cos\phi_0)\ne0,\qquad
\mathcal R(a_{b_0}/|a_{b_0}|)>3. \tag{11}
\]

This strict test persists in an open radius/angular neighborhood. Conditional on deepR7's author nonvanishing argument, a radius can then be chosen there outside its finite exceptional set; for large \(n\), an ordinary grid node away from \(p_0\) lies in that neighborhood. Its unaltered row and the original \(O(s^8)\) generic perturbation preserve (2). Paragraphs 1, 3 and 4 finish the geometric qualification. **No proof of (11) for the actual deep field is supplied by the inspected sources or by this note.** This is a precise remaining actual-direction test, not a declaration that the deep design fails.

There is a genuine opposite possibility for a specified list. If every actual inlet obeys

\[
\mathcal R(\xi_p)\le3-\sigma\quad\text{for some }\sigma>0, \tag{12}
\]

then, for sufficiently small \(h\), each channel has a full transverse cut just outside its cavity mouth lying in \(r<3/k\). Choose these cuts within the unchanged normal collars, away from the cavity, other tubes and junction rounding; make their positive radii smaller than the strict margin in (12). Controls are identity there. The only exits from the cavity are these finitely many handles, and every such exit crosses one of the cuts. Removing \(r\le3/k\) disconnects the cavity from the housing exterior. No rerouting of the remote channel middles repairs that inlet obstruction while these actual directions are retained. Equality at 3 is a separate finite-radius mouth question; no centreline-only verdict is claimed there.

Thus there is no additional topology obstruction to a new route once one actual inlet passes (2). Whether deepR7 already has such an inlet is not settled by its current selection record. The shallow construction above does settle existence for a new common initial source without any source edit.

**Exact consumer boundary.** At the newly qualified stationary pair, accepted native16b item 2 can be invoked directly to conclude the stated bare-trace nonrange and no continuation of the original stationary \(U_B\) to all \(G_D\). That is conditional use of an accepted theorem after the new advice construction is checked; this note is not a new native fact. It gives no stationary exclusion for \(U_{B^+}\), no actual common-adjoint source value, no affine cancellation exclusion for the complete outer lane, no sub78 propagation price, and no repair of frozen ac6. Only the two requested new documents and their provenance were written; Goals, original packets and physical designs remain unchanged.

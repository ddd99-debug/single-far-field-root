# One-sided moving observation surfaces, including the radial terms

This is the parameter extension of **sp3-fold.md**, **sp3-cross.md**, **sp3-kelvin.md**, and **sp3-inverse.md**. We use an integer \(M\ge12\) for the low regularity index, to distinguish it from the number of axes. Put \(r=M+\alpha,\ b=r+3/2,\ 0<\alpha<1/2\). As in those notes the real controls are in \(\mathcal X=\prod h^r\) and the observation outputs are in \(\mathcal Y=\prod h^b\) with two real components. The circles of parameters are fixed. The geometric parameter is \(\epsilon\ge0\), in a sufficiently small closed interval with zero as one endpoint. All conclusions allow additional smooth finite parameters on an open ball under the same uniform assumptions.

## 1. Hypotheses and statement

Assume the following smooth one-sided arrangements on compact patches, with the indicated margins uniform. These are local hypotheses to be checked in the chosen geometry.

1. Smooth baseline bodies \(D_\epsilon\) are compactly supported smooth deformations of a fixed legal body. The central ball, when used, has smoothly moving center and positive radius. All actual incident waves are the prescribed plane, with a fixed exterior radiation condition. Smooth rigid coordinate changes may instead be absorbed into the incident direction. Each observed sheet is identified by its own smooth parameterization on a fixed circle in \(s\), with a transverse angular parameter. For a designated sheet and its active arc the coordinate \(s\) is this **same output parameter** at every \(\epsilon\). It need be arclength only at the reference shape.
2. Use mutually disjoint physical active collars as in **sp3-cross.md** with smooth moving coordinates
\[
     \mathcal X_\epsilon(s,z,y)=X_\epsilon(s,z)+y n_\epsilon(s,z),
     \qquad y=-z^2 A_\epsilon(s,z)\text{ on the old wall},\quad A_\epsilon\ge c>0 .
\]
Here \(y=0\) is the designated physical sheet. For a designated inverse endpoint use its **actual inverse** \(X_\epsilon=O_\epsilon+R_\epsilon^2(Y_\epsilon-O_\epsilon)/|Y_\epsilon-O_\epsilon|^2\) in physical space, computed at the moving center and radius from the target. The angular coordinate \(z\) is measured relative to the smooth moving contact angle. In each arc use (F2) with \(\gamma(s)\) multiplying the real heat control after smoothing. The heat multiplier acts on the fixed circle of \(s\). The rest of the moving geometry is smooth and has no rough control. In particular an inactive mirror partner can be moved strictly inward by a finite smooth displacement (including one linear in \(\epsilon\)) while retaining contact at zero.
3. At all other endpoint observations meeting the active set at zero, the secondary angle may still be exchanged with the designated \(s\) at fixed output coordinate \(v\), uniformly in the parameters. In the moving physical collar the resulting chart is
\[
                    (s,z(s,v,\epsilon),g(s,v,\epsilon)),
                  \qquad g(s,v,\epsilon)\ge0.                    \tag{M1}
\]
The functions are smooth on the one-sided parameter range. In particular **\(g_\epsilon\) need not vanish at \(g=0\)**. A mixed pair of surfaces with initially zero gap and \(g=\epsilon c(s,v)+O(\epsilon^2)\), \(c\) strictly positive on the patch, satisfies the sign condition. The sign refers to the physical fluid normal. Exact coincidence is also allowed.
4. Include reflection terms only as in the true formula (R7). The radial path from an inverse endpoint as in (K1) is clear in the required sense of **sp3-kelvin.md** §3. Its variable \(\ell\) is logarithmic distance from the inverse endpoint toward the sphere. At a designated inverse endpoint the physical normal speed is strictly positive, uniformly. At a secondary radial term near an active set require (M1) with smooth dependence on small \(\ell\ge0\) and \(g\ge0\) also there. This follows, for example, from (M1) at the endpoint and a strictly positive outward speed in that chart. All localized active inverse endpoints have logarithmic distance from the sphere bounded below by a positive constant. Parts away from the indicated interactions are in the closure of the exterior on smooth fixed or smoothly moving patches disjoint from the active supports. The continuous transition at the sphere is on clear spherical patches. These conditions include the strict interior projection of open radial image segments used in **sp3-kelvin.md**.
5. The small real controls preserve the indicated observation paths and wall conditions; in active charts this follows from their positive quadratic gaps and the nonnegative secondary heights. As before choose the changing supports inside the margins. Compactness and a sufficiently small parameter interval allow a fixed finite partition: near the designated active arcs use direct charts, near other preimages of those arcs use the transverse ones, and elsewhere stay away from the rough supports. Cutoffs may depend smoothly on the parameters.

Under these hypotheses the whole physical vector of continued observations
\[
                  (\epsilon,a)\longmapsto F_\epsilon(a)          \tag{M2}
\]
is \(C^2\) into \(\mathcal Y\) up to \(\epsilon=0\), with bounded first and second derivatives in a small neighborhood. This means the values and derivatives on the open side have continuous extensions and the right derivatives agree with them. The cross terms near the active collars are jointly \(C^2\) into \(\prod C^{2M-8}\). The designated inverse radial terms are jointly \(C^2\) into \(\prod h^{b+1}\). At **each fixed** small \(\epsilon\), high-regularity bootstrapping of the cross and radial terms and translation conjugacy of the direct block are as in (I3)–(I6). Thus if the low-space inverse conditions of those arguments are met, smooth data and smooth finite parameters still yield smooth controls. The estimates give no bound uniform under degeneration of the geometric margins.

## 2. Moving the rough shape in a fixed chart

Identify the reference exterior with the moving baseline exterior by a smooth diffeomorphism equal to the following in smaller active collars:
\[
 \mathcal X_0(s,z,y_0)\longmapsto
             \mathcal X_\epsilon(s,z,y_0 A_\epsilon(s,z)/A_0(s,z)). \tag{M3}
\]
This sends the old reference wall to the moving baseline wall and preserves \(y_0=0\) as the designated sheet in its own chart. To realize the prescribed identification, start with any smooth family of ambient diffeomorphisms mapping the reference body to its baseline, equal to identity at zero. Compose its local inverse with (M3); the result near a reference active arc preserves the reference wall. In coordinates \((s,z,t_0)\), \(t_0=y_0+z^2 A_0\), it maps \(t_0=0\) to itself. Interpolate this near-identity map to the identity by multiplying its displacement in these coordinates by a compact cutoff equal to one on smaller collars. The third displacement vanishes at \(t_0=0\), so the interpolation still preserves that wall. Use charts with a margin (or the small periodic displacement lift for a whole circle). The interpolation is a small \(C^1\) perturbation of identity and is a diffeomorphism for small parameters. These adjustments are disjoint. Following with the original baseline map proves (M3).

In moving coordinates apply (F5), using \(A_\epsilon\) in place of \(A\) and the prescribed support cutoffs. Denote the scalar lift by \(H_{\epsilon,a}\). The combined map from the reference collar sends \(y_0\) first to \(y=y_0 A_\epsilon/A_0\), then to \(y+H_{\epsilon,a}(s,z,y)\). Let \(V_{\epsilon,a}\) be the total solution pulled back by this combined diffeomorphism. Every fixed number of parameter derivatives of the displacement has the same dyadic estimates as in (F6)–(F7) and (C6) in the reference coordinates. Indeed the rescaled heat time on a band \(L\) is a smooth positive combination of \(L^2 y_0^2\) and \(L^2 z^4\); differentiation in the finite parameters costs only polynomials of these rescaled variables. The leading factor \(y\) of the lift and its finite-parameter derivatives are \(O(y_0)\). The argument using \(t_0=y_0+z^2 A_0\) for angular derivatives is unchanged. In Cartesian physical coordinates the moving chart is affine in its last argument, so this construction involves no evaluation of a rough control at a shifted \(s\).

The fixed outgoing inverse and differentiation of the transformed equation now give the bounds of (F8), (C5), including all derivatives in \((\epsilon,a)\) of total order at most three in bounded unit directions. Specifically, for \(0\le h\le2M-2\), \(n_h=M+1-\lceil h/2\rceil\), and \(Z=\partial_z|_{s,t_0}\), the \(Z^h\) derivatives of \(V_{\epsilon,a}\) and of these parameter derivatives are bounded in \(C^{n_h,\alpha}\). Higher spatial derivatives of order \(l>n_h\) have bound \(C_l d^{n_h+\alpha-l}\) at \(t_0\asymp d=t_0+z^2>0\). To see the extension to finite parameters explicitly, the coefficients pulled back by (M3) obey (C7) for their parameter derivatives by the same dyadic bound and smooth Jacobians. In the flow induction in **sp3-cross.md** §2, any source term with a parameter derivative on a coefficient either has fewer \(Z\) derivatives on the field or the same number and lower total parameter order. The same rescaled interior induction applies with this ordering. All chart constants are uniform on the compact family. The direct observation integrals use \(y_0=0\) exactly; (F9) holds with the same additional derivatives and the moving smooth weights. Uniform third derivative estimates give joint \(C^2\) in the stated norm by segment integration, first on smooth controls and then by density.

## 3. Crossing a gap which opens at nonzero first speed

In (M1) hold \(s\) fixed as the integration variable. For a secondary radial integral also hold \(\ell\) fixed for the moment. Solve as in (C8)
\[
 \eta+H_{\epsilon,a}(s,z,\eta)=g,\qquad
 t_0=\eta A_0(s,z)/A_\epsilon(s,z)+z^2 A_0(s,z),\qquad
 \delta=g+z^2 .
\]
Both \(\eta\asymp g\ge0\) and \(t_0\asymp\delta\) hold. The physical integrand is precisely \(V_{\epsilon,a}(s,z,t_0)\) in the flattened reference coordinates. The pullback to the reference chart and the implicit inverse are needed for points with \(g>0\).

Let \(j\) count \(v\)-derivatives, \(p\) derivatives in the smooth finite parameters (including \(\epsilon\)), and \(h_a\) derivatives in the heat controls, with \(p+h_a\le3\). In this section use the cost
\[
              d_* = j/2+p,\qquad j+2p\le 2M-2 .
\]
A finite-parameter derivative here is allowed to cost a full spatial derivative. In particular no two-sided nonnegativity argument in \(\epsilon\) is made. The required inverse-graph estimate is
\[
         |\partial_v^j\partial_{\rm fin}^p\partial_a^{h_a} t_0|
                        \le C\delta^{(1-d_*)_+}.                 \tag{M4}
\]
For \(p=0\) this is (C9) with the harmless smooth scale ratio in (M3). The estimate \(|g_v|\le C\sqrt g\) is uniform since nonnegativity and bounded second derivatives hold in an open \(v\) interval at each fixed nonnegative \(\epsilon\). For \(p>0\), boundedness alone suffices. Here are the details of the extension. At fixed physical \(y=\eta\), a partial derivative of \(H_{\epsilon,a}\) of spatial orders \(h\) in \(z\) and \(l\) in \(y\), also with the permitted parameter derivatives, is bounded by
\[
              C\big(1+\delta^{M+1+\alpha-h/2-l}\big).
\]
This is (C6) in unflattened coordinates; parameter derivatives at fixed coordinates cost no frequency power. In the implicit equation move the highest differentiated \(\eta\) multiplied by \(H_y\) to the left with the identity, then induct in total order. A term with \(h\) differentiated \(z\) factors consumes at least \(h/2\) of the cost since \(z\) is independent of the rough controls. The \(l\) lower differentiated \(\eta\) factors therefore give a weight of at least \((l-d_*+h/2)_+\) in the exponent of \(\delta\). The possible loss above is absorbed because \(M+1+\alpha-d_*>0\). For \(d_*<1\) only the cases \(p=0\) already treated arise. The smooth scale factor and the \(z^2 A_0\) term obey the same count. This proves (M4).

In the composed field, after the same differentiations, a field factor \(\partial_{t_0}^l Z^h\partial_{\rm par}^{\,q}V_{\epsilon,a}\), with the indicated derivatives at fixed reference coordinates, has \(h\le 2d_*\). The differentiated \(t_0\) factors gain the same exponent \((l-d_*+h/2)_+\). For \(l>n_h\) the total exponent is at least
\[
               n_h+\alpha-d_*+h/2
                    \ge M+1/2+\alpha-d_*>0 .
\]
For \(l\le n_h\) the field derivative is bounded. This yields uniform estimates through \(j=2M-8\) simultaneously for all derivatives of parameter order at most three. At \(\delta=0\) use the smooth-control limits from the closed fluid side. Equivalently there the smooth-control field has a local smooth extension from the reference half chart, so the same chain-rule bounds hold, with the zero weights in (M4). Integration in \(s\) and the optional short \(\ell\) interval, with smooth partitions and weights, proves the joint \(C^2\) assertion into \(C^{2M-8}\), by smooth density and integration along line segments of controls and finite parameters on the nonnegative side. Since \(2M-8>b\), this is stronger than required for the low inverse. Holding \(\epsilon\) fixed recovers the full \(C^{2M-2}\) estimate of (C4), and its analogue at higher levels.

## 4. The moving designated Volterra term

In the designated inverse chart write for the physical radial evaluation at parameter \(\ell\)
\[
 s_1=s+\ell\beta_1,\qquad z_1=z+\ell\beta_2,\qquad g=\ell\beta_3,
                 \qquad\beta_3\ge c>0,\qquad d=z^2+\ell .
\]
All coefficients are smooth in \(s,z,\ell\) and the finite parameters with uniform bounds. This uses that the inverse endpoint in the **moving** chart is exactly \((s,z,0)\) at every parameter. In particular every positive finite-parameter derivative of \(s_1,z_1,g\) is \(O(\ell)\) at fixed \(s,z,\ell\). A frozen inverse center would not have this property. Use
\[
       \eta+H_{\epsilon,a}(s_1,z_1,\eta)=g,\qquad
       y_0=\eta A_0(s_1,z_1)/A_\epsilon(s_1,z_1).
\]
Then \(y_0\asymp\ell,\ y_0+z_1^2\asymp d\). Use \(V_{\epsilon,a}\) now in the unflattened reference coordinates.

We claim for \(0\le j\le M+3\) and any parameter derivative of order \(p\le3\), including mixed differentiations, that
\[
   |\partial_s^j\partial_{\rm par}^p V_{\epsilon,a}(s_1,z_1,y_0)|
                       \le C(1+d^{M+1+\alpha-j}).               \tag{M5}
\]
The partial spatial bounds on \(H,V\) with fixed-coordinate parameter derivatives follow from §2. Put \(a_*=M+1+\alpha\). In the implicit equation all pure positive-order parameter derivatives of \(\eta\) are \(O(d)\): the pure derivatives of \(s_1,z_1,g\) have that bound, the lift with parameters differentiated at fixed coordinates is \(O(\eta)\), and the first three partial spatial derivatives are bounded. Then for \(j\ge1\) induct in total order after moving the top differentiated \(\eta\) term to the left. In each chain rule product let \(l\) be the total number of differentiated coordinate factors, with their \(s\)-orders \(j_i\), \(\sum j_i\le j\). Each factor with \(j_i=0\) is \(O(d)\). The factors with \(j_i>0\) cost at most \((j_i-a_*)_+\) in negative powers of \(d\). The outer partial derivative costs \((l-a_*)_+\). If \(N\) factors have positive \(s\)-order, the resulting loss is bounded by
\[
                (N-a_*)_++\sum_{j_i>0}(j_i-a_*)_+
                                      \le(j-a_*)_+ ,
\]
as in the product count of (K3). This proves the estimates for \(\eta\) and hence \(y_0\), and the identical count gives (M5).

Integrate (M5) exactly as in **sp3-kelvin.md** §4, using measure density \(2\sqrt d\) for \(z^2+\ell\) on the half strip near its zero. The \(M+2\) derivative of the angular and radial integral is Hölder of exponent \(\alpha+1/2\), uniformly also with the first three parameter differentiations. All the moving weights, including \(K(\sigma,\sigma-\ell)\) and the angular partition, are smooth at these endpoints. Smoothness of \(K\) in the radius or wave number follows by the same Volterra series as for (R6): on fixed compact rectangles differentiation in finitely many smooth parameters costs at most a polynomial in the iterate number times an exponential, still divided by the two factorials, and the one-sided spatial derivative recursions remain valid. The active endpoint interval in \(\ell\) is cut off with fixed short length inside the actual range so no moving upper limit meets a rough contact. Thus the localized designated radial integral is \(C^2\) into \(h^{b+1}\), as claimed. At fixed finite parameters the no-high-norm-smallness bound follows as in (K3).

## 5. Inactive partners, transitions and the one-sided inverse

A smooth inactive arc can touch an observation at \(\epsilon=0\) and then open a positive gap. On a neighborhood of such a patch the only chart changes are smooth finite-parameter changes, disjoint from the rough controls. On that fixed reference neighborhood the pulled-back equation has smooth coefficients with uniform bounds of every finite order locally and homogeneous boundary data. The low-norm full exterior bound and local boundary and interior estimates give uniform bounds through any given number of spatial derivatives there, also after the needed parameter derivatives. Indeed differentiating the local transformed equation yields the same local elliptic operator applied to the differentiated field with smooth coefficient derivatives on fields of lower parameter order. One first uses the low bound on a larger neighborhood and then nested local estimates. Thus evaluations up to the wall in moving smooth coordinates are smooth in the finite parameters from the allowed side, and \(C^2\) in the full parameter tuple into all required finite spatial norms. For evaluation at the boundary one can extend off the fixed half chart at any chosen finite order \(J\): at a negative normal coordinate \(t\) take a linear combination of values at \(-j t\), \(1\le j\le J+1\), with coefficients solving \(\sum c_j(-j)^l=1\) for \(0\le l\le J\). This Vandermonde system gives a bounded local extension after shrinking the patch. It is only used to justify the ordinary chain rule up to the boundary. There is no use of a positive lower bound on the inactive gap.

Where the observation passes from the true exterior through the moving sphere on a clear spherical patch, use the radial coordinate \(|Y-O_\epsilon|/R_\epsilon\) with fixed threshold one. The exterior branch is smooth up to the patch with the bounds just described. Formula (R7) on the interior branch is smooth up to the same threshold in these coordinates, by the short smooth integral and the smooth kernel. The two values and first radial derivatives agree. The common local homogeneous equation determines all higher radial derivatives recursively from these data and tangential derivatives. These matching identities hold in the whole parameter family, so they also match after the allowed parameter differentiations. Consequently the **combined field** has the needed smoothness across the moving threshold. This argument does not extend an isolated abruptly restricted Kelvin term across that threshold. The rest of the separated contribution uses only the smooth estimates of the preceding paragraph and smooth integration intervals.

The estimates prove (M2) up to the one-sided endpoint. If an open parameter neighborhood is desired for a Banach implicit-function argument, an explicit \(C^2\) extension to small negative \(\epsilon\), as an abstract output map, is
\[
   6F_{-\epsilon}(a)-8F_{-2\epsilon}(a)+3F_{-3\epsilon}(a).
\]
Indeed the three coefficients have moments one at powers \(0,1,2\) of \(-1,-2,-3\), respectively. The extension is not used as a physical field on the negative side. Alternatively \(\epsilon=\eta^2\) gives an ordinary \(C^2\) map for real \(\eta\) on a neighborhood of zero. For the extra low jet equations use their regular pressure expressions (J5), (J8) of **sp4-jets.md** directly. Their pressure evaluations at the moving marked spherical patches are smooth in the present sense, since those patches are away from the changing rough supports. No division of an arbitrary \(C^2\) map by \(\eta^2\) is justified or needed.

Finally at each fixed small \(\epsilon\) the active chart data fit the conjugacy (I4) with that fixed moving surface and its smooth weights. The term \(D_\epsilon'(a)P\) for the fixed reference right parametrix remains Fredholm of index zero if it was so at the base by (I2), since the low-norm change is small by (M2) for the direct terms. The remaining terms at fixed parameters have the high estimates of (C4) and **sp3-kelvin.md** §4. Hence the low-space translation bootstrap (I5)–(I6) applies to any solution on the stated inverse slice with smooth free data. Finitely many extra smooth controls can be held fixed at their solution values for this argument. More generally, if the slice uses \(P\) plus finite-rank changes with smooth control ranges, their values may be absorbed into the fixed smooth \(u_*\) in (I5). The moving-surface results are conditional on the geometric hypotheses and on separate global rank and compatibility calculations.

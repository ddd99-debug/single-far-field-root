# Finitely many smooth obstacles on the data line of any compact spatial filament system

## Statement

Fix the originally prescribed \(k>0\), \(d\in S^2\), and unit plane \(p(x)=e^{ikd\cdot x}\). Let \(K\) be any finite disjoint system of compact embedded smooth regular curves in \(\mathbb R^3\), with or without endpoints, and let \(f\) be any smooth complex arclength density on them. Define the outgoing field and its FF4 by
\[
 s(x)=\int_K \Phi_k(x-y)f(y)\,d\ell(y),\quad
 F(\theta)=\int_K e^{-ik\theta\cdot y} f(y)\,d\ell(y),\quad
 \Phi_k(z)=e^{ik|z|}/(4\pi|z|).
\]
There are only finitely many pairs \((\gamma,D)\) with \(\gamma\ne0\) and \(D\) an original smooth sound-soft CB material having complete one-plane pattern \(\gamma F\). Choose the open straight half-line described below from the known charge and parameters. A real analytic equation on this half-line has a finite set of positive distance roots. Every realizable complex scalar is one of the numbers \(-p(y_0+rv)/s(y_0+rv)\) obtained from those roots \(r\) for which the denominator is nonzero. In the vacuous case \(F(d)=0\) the list is empty. The full smooth compact wall, material and own exterior of each candidate are connected. Its topology, size and position are unrestricted. The curves in this particular data test may be spatial and skew, the illumination may point in any direction, and the density can change phase and sign.

## Proof

The original forward problem is uniquely solvable. The complete far field of a sound-soft body is nonzero for a coefficient-one plane, by Rellich and the boundary condition, since \(p\) never vanishes. In the stated normalization the optical identity reads
\[
 \Im F_D(d)= c_k\|F_D\|_{L^2(S^2)}^2,\qquad c_k=k/(16\pi^2)
\]
for standard solid angle. Thus \(F(d)=0\) is impossible for a realizer of any nonzero scalar multiple. Assume \(F(d)\ne0\). For \(g=s/p\), the same identity gives at every exteriorly accessible wall point \(x\notin K\) of a realizer,
\[
 \gamma=-1/g(x),\qquad L(x):=\Im[-F(d)\overline{g(x)}]=c_k\|F\|^2=:L_0>0.       \tag{1}
\]
Here accessibility from that body's own infinity holds throughout its fluid off the curves. Indeed removing finitely many compact smooth curves from a connected open three-dimensional fluid preserves path connectivity, by small generic perturbations of a polygonal path staying a positive distance from the complement of the open set. The cone of segments from a fixed endpoint off the curves meeting a curve has volume zero, as follows by radial parametrization and countable smooth local images of dimension at most two. Rellich and unique continuation therefore give \(U_D=p+\gamma s\) in the whole own fluid off \(K\). The curves have volume zero and the potential is locally integrable, so the distributional equation excludes \(\mathrm{supp}(f\,d\ell)\) from the open fluid.

A point \(y_0\) with \(f(y_0)\ne0\), including an endpoint with nonzero one-sided value, belongs to the open material of every realizer. To see this it suffices to rule out its lying on the wall. A transverse exterior ray at \(y_0\) exists in the open outgoing normal hemisphere, with positive segment in the fluid. On that ray the leading singularity of \(s\) at distance \(\epsilon\) is \(f(y_0)(2\pi)^{-1}\log(1/\epsilon)+O(1)\) at an interior curve point, and half that coefficient at an endpoint. In local arclength \(y(t)=y_0+t\tau+O(t^2)\) transversality bounds the distance below by \(c(\epsilon+|t|)\); replacing the curve by its tangent and the density by its value costs \(O(1)\), and the Helmholtz minus Newtonian kernel is bounded. The remaining tangent integral has the indicated logarithm. This contradicts the smooth physical field up to the wall.

For any such \(y_0\) and any transverse unit \(v\) whose open half-line \(y_0+rv,\ r>0\), avoids \(K\), a last point on the closed material exists for every realizer, with \(r>0\), and it is on the wall. The equality (1) holds there. The admissible escape directions have full spherical area: on each punctured compact annular piece around \(y_0\) the radial projection of a finite smooth curve system has zero area. On the open half-line \(L\) is real analytic, by the analytic kernel away from the compact source, and \(L\to0\) at infinity. Thus it suffices to select \(y_0,v\) for which \(L-L_0\) has no zero at sufficiently small \(r>0\). A compact subinterval then contains all its roots, in finite number, and each root fixes the scalar by (1).

If \(\Im[-F(d)\overline{p(y_0)^{-1}f(y_0)}]\ne0\) somewhere, the logarithm just computed yields this assertion along any transverse escape ray there. The bounded error remains bounded after division by \(p\) near \(y_0\). In the remaining case write everywhere \(f(y)=p(y)F(d)\rho(y)\) for a smooth real signed density \(\rho\), with \(\int\rho\,d\ell=1\) by the forward entry. Then \(L/|F(d)|^2=I\), where for \(z=x-y\)
\[
 I(x)=\int_K \frac{\sin(k(|z|-d\cdot z))}{4\pi |z|}\rho(y)\,d\ell(y).
\]
In these variables the target is \(I_0=L_0/|F(d)|^2>0\). Put \(W(x)=\int_K |x-y|\rho(y)\,d\ell(y)\). Since the measure has no atoms, \(W_d=\partial_dW=\int d\cdot\widehat{x-y}\rho(y)\,d\ell(y)\) exists and is continuous everywhere (dominated convergence). On every bounded housing,
\[
 I(x)=\frac{k}{4\pi}(1-W_d(x))+S(x),\qquad S\in C^{1,1}_{\rm loc}(\mathbb R^3).       \tag{2}
\]
Indeed the kernel of \(S\) is \([\sin(k(|z|-d\cdot z))-k(|z|-d\cdot z)]/(4\pi|z|)\). In polar coordinates it is \(r^2\) times a smooth function of \(r\) and direction, with bounded derivatives on compact sets. Its gradient is \(O(r)\), its Hessian bounded off zero near zero, and the gradient extends Lipschitz across zero. Integration against a finite signed measure preserves these bounds.

First suppose a charged interior point has unit tangent \(\tau\) not parallel to \(d\). Choose a transverse escape direction with \(d\cdot P_{\tau^\perp}v\ne0\), possible on a full-area set. For this point
\[
 W_d(y_0+rv)-W_d(y_0)=2\rho(y_0)\, d\cdot P_{\tau^\perp}v\, r\log(1/r)+O(r).       \tag{3}
\]
In a local arclength chart the contribution from \(|t|\le C r\) to the difference is \(O(r)\) by boundedness. On \(Cr<|t|<\delta\) the first variation of \(d\cdot\widehat{y_0-y(t)}\) in \(rv\) is \(r(d\cdot P_{\tau^\perp}v)/|t|+O(r)\), since \(D^2|z|=P_{\hat z^\perp}/|z|\) and the curve differs from its tangent by \(O(t^2)\). The Taylor remainder is \(O(r^2/t^2)\), integrable with total \(O(r)\). Replacing \(\rho(t)\) by its central value costs \(O(r)\). The remote charge is smooth. Formula (2) with (3) gives a strict one-sided difference from \(I(y_0)\) near zero; if \(I(y_0)\ne I_0\), continuity alone suffices.

It remains that at every charged interior point the tangent is parallel to \(d\). The relatively open charged arcs are locally straight lines; orient a local axial coordinate \(t=d\cdot(y-y_0)\) so that \(y=y_0+td\). If some charged point has \(\rho'(0)\ne0\) in this coordinate, multiply by a smooth compact local cutoff equal to one near zero, obtaining a density \(h\). Remote terms are smooth. Integration by parts gives \(W_d(x)=\int |x-y_0-td|h'(t)\,dt+\text{smooth}\) near \(y_0\). On a transverse escape ray put \(v_\perp=P_{d^\perp}v\ne0\). For some linear coefficient \(a_v\),
\[
 W_d(y_0+rv)=W_d(y_0)+r a_v+\rho'(0)|v_\perp|^2r^2\log(1/r)+O(r^2).                 \tag{4}
\]
For \(|t|>Cr\) use
\[
 |rv-td|=|t|-r\,\mathrm{sgn}(t)\,v\cdot d+
       r^2|v_\perp|^2/(2|t|)+O(r^3/t^2).
\]
The integrated remainder is \(O(r^2)\), and replacing \(h'(t)\) by \(h'(0)\) in the logarithmic term also costs \(O(r^2)\). For \(|t|\le Cr\), after subtracting the constant and first variations the cost is \(O(r^2)\). Now \(S(y_0+rv)\) in (2) has a constant and linear expansion with \(O(r^2)\) error. If the constant is the target, the first nonvanishing term of the difference is linear or the nonzero quadratic logarithm. Consequently there are no small roots.

Finally suppose the real density is locally constant on every charged interior arc. By continuity each connected component of the nonzero set has constant nonzero value throughout and cannot have a relative endpoint of zero density. Thus a nonzero component is a whole compact connected curve. Its tangent is axial throughout, so it is a straight segment with two endpoints. At an endpoint \(y_0\), integration in the axial coordinate on that entire segment gives \(W_d(x)=b|x-y_0|+H(x)\) near \(y_0\), with \(b\ne0\) and \(H\) smooth there, since all other components are disjoint and compact. On unit escape directions one therefore has \(I(y_0+rv)-I(y_0)=r(c+\ell\cdot v)+O(r^2)\) with \(c\ne0\). Choose a transverse escape direction with \(c+\ell\cdot v\ne0\); the excluded zero set has area zero. This finishes the finite scalar test.

For each possible scalar the exact fixed-column finiteness theorem for original smooth CB obstacles applies. One can use the full spectral count \(3(m-1)\le N_H(<k^2)\) for every finite subfamily in any common smooth housing \(H\), together with a common housing supplied here directly: \(s(x)=O(|x|^{-1})\) and every candidate wall outside \(K\) has \(|s(x)|=|\gamma|^{-1}\); a ball containing \(K\) and the bounded superlevel \(|s|\ge|\gamma|^{-1}\) contains its entire wall and hence all the bounded material. The spectral count uses both quadratures of each exposed chamber and allows hidden common fluid. Alternatively this is the previously proved fixed-column finiteness C023. These arguments cover each scalar in the finite list. The theorem imposes a condition on the tested pattern, not on the topology of a realizer.

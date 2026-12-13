# A zero-free imaginary translate of every regular plane and a necessary conormal growth bound

## Statement

Let each physical body be a nonempty bounded path-connected open subset of three-space with one-sided compact connected smooth boundary and connected own exterior. Impose the **homogeneous Dirichlet condition on its whole boundary**, so that the physical Helmholtz total field is zero everywhere there and its scattered part is outgoing. Use its full complex far field. Fix the coefficient-one incident wave at the preassigned \(k>0,d\in S^2\). Use coordinates \(x=(X,z)\) with \(X\in d^\perp=\mathbb R^2\), \(z=d\cdot x\), and fix any real \(z_0\). Write \(c=e^{ikz_0}\). Consider the Cauchy data \(f,g\) obtained from the measured exterior total \(U=p+s\) on the plane outside a disk, with \(f=U,\ g=-i\partial_z U\) there. Extend them across the disk by **any** bounded data with \(f\in W^{1,\infty}(\mathbb R^2),\ g\in L^\infty(\mathbb R^2)\). Let \(V\) solve
\[
 V_{yy}-\Delta_X V-k^2 V=0,\qquad (V,V_y)|_{y=0}=(f,g).
\]
Then \(e^{-ky}V(\cdot,y)\to c\) uniformly on the entire transverse plane as \(y\to+\infty\) (in essential supremum for weak data). If the measured germ extends as a single Helmholtz solution to a neighborhood of the whole real plane matching its far exterior there, take its actual data. This \(V\) is real analytic globally for real \((X,y)\), agrees as a germ with \(U(X,z_0-iy)\), and has no real-transverse zeros at all once \(y\) is large.

A geometric consequence holds without any rotational symmetry. Suppose an original obstacle has a real-analytic wall germ at \(b=(X_b,z_0)\) reachable from infinity along the plane through its own fluid, with that component accumulating at \(b\). Suppose a real-analytic path \(X:[0,\infty)\to\mathbb R^2\) starts at \(X_b\) and the complex path \((X(y),z_0-iy)\) belongs to the complexification of that wall for all sufficiently small \(y\). Then **every** compactly supported distribution generating this physical scattered far field has support meeting the plane \(z=z_0\). In particular every matching original wall intersects that plane. One can use any known accessible analytic subarc of a wall with this property; no analytic continuation assumption on the rest of that wall is required.

There is a quantitative version when the plane extension requires sources. Let \(W\) solve the same hyperbolic equation with a complex space-time Radon measure on the right, written \(L W=\mu\), and the Cauchy data just specified. Assume finite total variation in each finite time strip and no source atom on the initial time slice. The prescribed Cauchy data are exactly as above, including their agreement with the physical data outside a disk. Set
\[
  J(T)=\int_{\mathbb R^2\times(0,T]}e^{-k\tau}\,d|\mu|(\xi,\tau).
\]
If for every sufficiently large \(y\) the field vanishes on a disk of fixed radius \(b>0\), whose center can move arbitrarily, then \(J(T)\ge C T/\log(2+T)\) for all sufficiently large \(T\). It suffices to have such a disk at almost every time, with zero understood almost everywhere. At any sufficiently large regular time \(T\), vanishing on a measurable set of finite area \(M(T)\) gives \(J(T)\ge C M(T)\). For weak measure data the latter holds at almost every time, or at a specified time where the retarded trace formula holds. Constants can depend on the data, \(k\) and the fixed disk radius.

In particular if a one-sided regular continuation from the physical plane is zero on a smooth moving closed curve \(\partial H_y\) and is extended by zero in \(H_y\), these statements bound the absolute conormal of the continuation whenever its initial extensions have the stated regularity. If \(n\) points from \(H_y\) to its exterior, \(v\) is the normal velocity in that direction, and the continued exterior field is \(u\), the measure is \((v^2-1)\partial_n u\,d\ell\,dy\). These conclusions apply to any original obstacle under the corresponding explicit continuation hypotheses.

## Proof

On the plane at infinity \(f-c,\ g-kc,\ \nabla_X f\) tend uniformly to zero. This follows from the actual incident plane and the outgoing compact-obstacle potential representation: on large spheres the scattered field and its first derivatives are \(O(|x|^{-1})\). The outgoing layer can equivalently be taken on an artificial enclosing sphere. The full measured far field determines that exterior germ by Rellich. No second illumination is involved.

The retarded velocity kernel in two transverse dimensions is the nonnegative function
\[
 K_y(H)=\frac{\mathbf 1_{\{|H|<y\}}}{2\pi}
 \frac{\cosh(k\sqrt{y^2-|H|^2})}{\sqrt{y^2-|H|^2}},\qquad
 \int K_y=\frac{\sinh(ky)}{k}.
\]
Indeed apply the three-space-dimensional wave Kirchhoff formula to velocity data \(e^{kt}h(X)\) at the auxiliary spatial coordinate \(t=0\), with displacement zero. Factoring \(e^{kt}\) out of the solution yields precisely \(L=\partial_y^2-\Delta_X-k^2\); projection of the two hemispheres gives the displayed kernel. Differentiating in \(y\) gives the displacement propagator. Convolution with this retarded fundamental solution likewise gives the source term, by approximation or distributional Duhamel and uniqueness of the whole-space wave Cauchy problem. All operations are local on finite cones.

Here are details of the uniform free asymptotic, including the displacement derivative. Write \(s=(1-|\omega|^2)^{1/2}\) in the unit transverse disk. The velocity solution is
\[
 (K_y*h)(X)=\frac{y}{2\pi}\int_{|\omega|<1}\frac{\cosh(kys)}s\,h(X-y\omega)\,d\omega .
\]
The derivative has integrands \(\cosh(kys)/(2\pi s)\) and \(ky\sinh(kys)/(2\pi)\) times \(h(X-y\omega)\), and minus \(y\cosh(kys)/(2\pi s)\) times \(\omega\cdot\nabla h(X-y\omega)\). These formulas hold weakly for bounded Lipschitz data. The first two nonnegative weight masses sum to \(\cosh(ky)\); the last weight without \(\omega\) has mass \(\sinh(ky)/k\). All normalized masses after multiplication by \(e^{-ky}\) are bounded. On \(|\omega|\ge1/2\) the normalized masses tend to zero exponentially, up to polynomial factors, since \(s\le\sqrt3/2\) and \(1/s\) is integrable. On \(|\omega|\le1/2\) use \(H=y\omega\). For \(y\ge1\) each of the normalized weights has planar density bounded by \(C_k/y\) in \(H\); this includes the velocity and derivative weights. Hence for every fixed disk of radius \(R\) *anywhere*, its normalized mass there is at most \(C_k\pi R^2/y+o(1)\). For bounded data tending to zero at infinity, split its absolute value into a bounded function on a fixed disk and an arbitrarily small bound off that disk. This proves uniform decay after normalization for each of the three error functions \(f-c,\nabla_X f,g-kc\). The constant data \((c,kc)\) give exactly \(c e^{ky}\).

For true analytic Cauchy data on the entire plane, the same unit-disk formula and its differentiated version are real analytic near any finite \((X_*,y_*)\). The real arguments swept out in the integrals stay in a compact planar set, so the initial analytic functions have compatible holomorphic extensions in a common complex neighborhood of that compact set. The elementary integrands there have an integrable \(1/s\) majorant locally uniformly in the complexified parameters. Near \(y=0\), substitution into the original complexified spatial Helmholtz solution gives the same PDE and Cauchy data and thus the same germ. This proves the analytic continuation conclusion.

If a compact source for the data were disjoint from the plane, its outgoing potential would give just such a globally regular planar germ after adding \(p\). It agrees with the true physical solution near the planar infinity. In the exterior planar component of the hypothesis agreement propagates to \(b\) by real analytic uniqueness along paths, locally thickening each compact path in the source-free three-dimensional fluid. The actual analytic Dirichlet wall permits analytic extension across it locally (analytic boundary regularity and the noncharacteristic Cauchy problem). Hence the germ of the potential total vanishes on the local complexification of that wall. Equivalently use identity on a real-analytic graph followed by holomorphic graph parametrization. The scalar function \(V(X(y),y)\) vanishes initially, hence on the whole connected analytic path, against the proved uniform limit of modulus one. The zero-extended physical total minus \(p\) is an outgoing distribution with a compact source on the complete wall. Applying the source result to each matching realization proves the wall assertion.

For the inhomogeneous estimates write \(W=V+K*\mu\) with the retarded kernel in space-time. At large \(y\), \(|V|\ge e^{ky}/2\) uniformly (essentially for weak data). Write \(d\nu(\tau)=\int_{\mathbb R^2}e^{-k\tau}d|\mu|(\xi,\tau)\) for the projected positive measure; thus \(\nu((0,T])=J(T)\). For each spatial disk \(B\) of the fixed radius \(b\), any center \(\xi\), and \(l>0\),
\[
 e^{-kl}\int_B K_l(X-\xi)\,dX\ \le\ C_{k,b}/(1+l).
\]
For \(l\le1\) use total mass. For \(l\ge1\), on the disk \(|X-\xi|<l/2\) the normalized density is bounded by \(C/l\); on its complement the normalized mass is at most \(l\exp[-kl(1-\sqrt3/2)]\) by integrating the denominator over the full wave cone. If \(W=0\) on a disk at time \(y\), integrate the pointwise triangle inequality on that disk and use Tonelli to obtain
\[
 \pi b^2/2\le C_{k,b}\int_{(0,y]}\frac{d\nu(\tau)}{1+y-\tau}.
\]
This estimate is independent of the center, so no measurable choice of centers is needed. Integrating over all sufficiently large \(y\le T\) gives the logarithmic bound, since the inner time integral is at most \(\log(1+T)\). For a zero set of finite area \(M(T)\), use instead the total normalized kernel mass \(e^{-kl}\sinh(kl)/k\le1/(2k)\); it gives \(M(T)/2\le J(T)/(2k)\). Singular sources are admissible since the positive kernel is locally integrable in space-time and the inequalities hold for its a.e. slices.

Finally the zero-extension formula follows by differentiating the indicator of the exterior once after each first derivative of \(u\); the first derivatives themselves carry no boundary measure since the trace is zero. The spatial divergence contributes \(-\partial_n u\) and the time derivative contributes \(-v u_y\). Differentiation of the zero trace along the moving wall yields \(u_y=-v\partial_n u\). This gives the stated source density, including its sign.


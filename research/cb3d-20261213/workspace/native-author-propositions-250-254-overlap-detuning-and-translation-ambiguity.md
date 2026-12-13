# Proposition 250. A single real scalar test for overlapping physical continuations

## statement

Fix a realizable full column. Write \(Y_W\) for the eight real entries of the value and first derivatives of a total \(W\). Use a single rule
\[
 f_W(x)=|W(x)|^2\left(p_0(x)+\sum_{i=1}^8 p_i(x)Y_{W,i}(x)\right)
\]
with real spatial polynomials of degree at most four. For Lebesgue almost every choice of the coefficients the following holds simultaneously for every pair of physical realizers of that column, including the case of identical realizers. Take compactly supported real \(L^1\) weights on the two closed fluids, with values on the walls immaterial. Then
\[
 \sum_{j=1}^2\int_{G_j} \rho_j e^{-ik(\omega+\theta)\cdot x}
        (\Delta f_{U_j}-2ik\omega\cdot\nabla f_{U_j})\,dx=0
\]
for two independently varying plane tests on any two open angular patches if and only if on each connected nonzero component the sum of the weights of copies of that same component with that same field is constant almost everywhere. At infinity the constant is zero. This compresses the joint polynomial family in local source 1688, reviewed at 1690, for a pair. These volume tests use the true continuations. They are not additional measured data.

## proof

Put \(V=\sum\rho_j\nabla f_{U_j}\), \(T=\sum\rho_j\Delta f_{U_j}\), using zero extensions of the products. As in 1688 the test is equivalent to
\[
                  \operatorname{curl}V=0,\qquad \operatorname{div}V=T.
\]
Indeed the compact supports allow real analytic continuation in both directions, and at \(\xi=k(\omega+\theta)\) the test says \(\widehat T=2ik\omega\cdot\widehat V\). For \(0<|\xi|<2k\) the differences of the choices of \(\omega\) span \(\xi^\perp\) and their mean around the circle is \(\xi/(2k)\). Continue the resulting Fourier identities on all space. The converse follows on the ball then by continuity.

All the analytic interior germs under consideration are covered by countably many charts independent of the pair. Start with the common analytic exterior germ given by exterior uniqueness and continue along paths in each connected own fluid. Cover each compact path by a finite chain of overlapping balls with rational data contained in that fluid, starting in a ball of the known germ. Two analytic continuations on the same chain agree by uniqueness on the balls. There are countably many chains. If two nonzero components share the same germ on any open overlap, continue along paths inside the first. A first exit from the second is impossible since its value tends to zero at a finite boundary, while the first stays nonzero. Interchanging the components gives equality of both components and fields.

We establish the generic differential conditions. In a chart with \(W\ne0\), the coefficient map onto spatial four-jets of \(f_W\) at a point is surjective by multiplication by the nonzero factor. For two charts put \(f=f_W,\ g=f_{\widetilde W}\). Wherever both values are nonzero and the two first jets \(Y\) differ, the joint map onto the two four-jets is surjective. Use the coefficient of 1 and that of a separating coordinate. The resulting two by two matrix of smooth functions is invertible near the point, so its inverse applied to prescribed jets followed by Taylor truncation gives the required coefficient polynomials. Where the germs are distinct, the locus of equal \(Y\) is covered by countably many smooth curves and points. Indeed at each such point a nontrivial real component of the difference has finite order \(m\ge2\), with nonzero harmonic initial polynomial. Its derivatives of order \(m-1\) have at least two independent gradients, since otherwise that polynomial would be a power of one linear form, impossible for a real harmonic polynomial. Apply the implicit function theorem on each order stratum.

For a pair of independent gradients set
\[
 Z=\nabla f\times\nabla g,\qquad A=(|\nabla f|^2,2\nabla f\cdot\nabla g,|\nabla g|^2).
\]
Use \(Z\) also for differentiation by this vector. The map of joint jets to the matrix with rows \(A,ZA,Z^2A,Z^3A\) is a submersion. The first row varies freely by the rank of the two gradients. In row \(r+1\), for \(1\le r\le3\), the top derivatives occur through the two covectors
\[
 D^{r+1}f(Z,\ldots,Z,\cdot),\qquad D^{r+1}g(Z,\ldots,Z,\cdot)
\]
in precisely the linearized first row. Derivatives falling on a \(Z\) have order at most \(r\) on the underlying functions. Each covector is free by symmetric tensor extension in a basis starting with \(Z\), and the preceding rows are unaffected.

For almost every coefficient tuple the single gradient vanishes only on a discrete set in each nonzero chart. In each distinct nonzero pair, outside the equal-jet locus, gradient dependence and failure of full matrix rank on the independent locus occur only on sets covered by countably many smooth curves and points. Indeed the rank strata of \(2\)-by-\(3\) matrices of rank below two and of \(4\)-by-\(3\) matrices below three have codimension at least two, by solving for the complementary block at a nonzero maximal minor (rank zero separately). Zero single gradients have codimension three. The submersions just proved give these same codimensions in the product of the spatial and coefficient spaces. Apply Sard's theorem to projection from each smooth preimage stratum to coefficients. For almost every tuple the spatial fiber is empty or smooth of dimension three minus the codimension. Countably many charts and strata suffice.

On the good open set of a distinct nonzero pair, use coordinates \(f,g,t\) with \(Zt\ne0\). The curl equation is
\[
 d\rho_1\wedge df+d\rho_2\wedge dg=0.
\]
In distributions it gives \(\partial_t\rho_j=0\) and \(\partial_g\rho_1=\partial_f\rho_2\). The divergence equation gives
\[
 A\cdot(\partial_f\rho_1,\partial_g\rho_1,\partial_g\rho_2)=0.
\]
These are scalar distributional derivatives in the indicated coordinates, by change of variables or smooth approximation. Each entry in the unknown vector is independent of \(t\). Applying \(Z=(Zt)\partial_t\) up to three times thus acts only on the row, so full rank forces both weights locally constant. The exceptional union is relatively closed on the distinct nonzero overlap and cannot disconnect a connected open subset of three-space. In a ball two good points can be joined via an intermediate point avoiding the two null cones of segments meeting the countably many curves and points. Chain balls along paths. The union is also volume null. Hence each weight is constant almost everywhere on each connected open overlap component.

It remains to cross the other fluid's zero frontier. Fix a nonzero component \(C\) of the first field without an identical copy. Inside \(C\) the second term alone satisfies both Fourier-derived differential identities wherever the second field is present and nonzero, by the preceding constancy. The identities extend over the remaining part of \(C\). To see this, test after cutting off below \(|U_2|=\epsilon\), with transition up to \(2\epsilon\) and slope \(O(1/\epsilon)\), extending the cutoff by zero outside the second fluid. On compact sets \(|\nabla f_{U_2}|=O(|U_2|)\) up to its wall, so the error is bounded by a constant times the integral of \(|\rho_2|\) over the shrinking transition layer. The interior analytic zero set has volume zero. Subtraction now gives the two identities for the first term alone throughout \(C\). Where \(\nabla f\ne0\), both cross and dot products of the distributional gradient of \(\rho_1\) with that real vector vanish, forcing a zero gradient. Removing the discrete exceptional set again leaves \(C\) connected. If there is an identical copy, the same single-function argument applies immediately to the sum. This proves necessity for both fluids.

Conversely each bounded nonzero component with constant summed weight satisfies both identities by the same cutoff estimate. The nonzero groups are at most countable and the integrals are absolutely summable on the compact supports, so one may add them. The common group at infinity has zero sum by compact support. No matching or removal of a bounded group is forced by this argument.

# Proposition 251. Independent interior solutions for the two complete comparison regions

## statement

Take any two original bodies. Denote their own fluids by \(G_1,G_2\), and the unbounded common fluid by \(E\). Extend by zero when embedding Dirichlet spaces. Put
\[
 X_j=H^1_0(G_j)/H^1_0(E),\qquad
 L_j=\{v\in H^1_0(G_j):v=0\ {\rm a.e.\ on}\ E\}.
\]
The latter is an isometric subspace of \(X_j\) for the ordinary \(H^1\) norm. Use the form, linear in the first variable,
\[
 a_{\lambda,j}(x,v)=\int_{G_j}(\nabla x\cdot\nabla\bar v-\lambda x\bar v),
 \qquad x\in X_j,\quad v\in L_j .
\]
Here a representative of \(x\) is understood. For \(\lambda=k^2>0\) let
\[
 {\cal R}_j(\lambda)=\{x\in X_j:a_{\lambda,j}(x,L_j)=0\}.
\]
Write \(R_j h=[\chi U_j^h]\), where \(h\) is a mathematical Herglotz density on any fixed nonempty open aperture, \(U_j^h\) its total in \(G_j\), and the smooth compact cutoff is one on a neighborhood of \(\mathbb R^3\setminus E\). Then
\[
   \overline{\{(R_1h,R_2h):h\in C_c^\infty(\text{aperture})\}}
                 ={\cal R}_1(\lambda)\oplus{\cal R}_2(\lambda).
\]
This is an independent prescription even where both own regions project onto the same hidden fluid. One may prescribe simultaneously in \(H^1(B)\) any Helmholtz solution on a neighborhood of a closed ball \(\bar B\subset E\), as a limit of the incidents or, alternatively, of the totals of the first body. There is no angular norm bound.

## proof

The \(H^1\) orthogonality of \(L_j\) to \(H^1_0(E)\) and independence of cutoff follow directly from supports. The spaces \(L_j\) are supported in a fixed compact set. Testing the weak own-fluid equation with their members gives the inclusion into the indicated product.

We will use two facts about \(E\). If fields \(v_j\in H^1_{\mathrm{loc}}\) up to the own walls with zero own traces agree on \(E\), then the common field lies locally in \(H^1_0(E)\) after compact cutoffs. On \(E\), distance to its complement is the minimum of distances to the two closed solids. For each own field the square divided by the squared own distance is locally integrable by the one-dimensional Hardy inequality on smooth normal collars. The sum bounds the corresponding expression for the common field. Cutting off below distance \(\epsilon\) and passing to the limit in \(H^1\) proves the assertion by dominated convergence and interior smoothing. Also, an outgoing homogeneous field in \(E\) with this zero trace is zero. Use the field times radial cutoffs as weak tests and take the imaginary part to get zero flux through a large sphere, then use the outgoing expansion, Rellich and continuation. No joint boundary regularity is required.

For the dual calculation use complex linear functionals and bilinear Green identities. A continuous functional \(\ell_j\) on \(X_j\) lifts to a compactly supported \(H^{-1}(G_j)\) source \(f_j\) annihilating \(H^1_0(E)\). In particular \(\ell_j(R_jh)=f_j(U_j^h)\) with the cutoff understood. Include a functional on the ball given by \(b\in(H^1(B))^*\), acting by restriction, so its extended source is supported in \(\bar B\). For the incident option let \(w\) be its free outgoing potential for \(-\Delta-k^2\), and \(v_j\) the outgoing zero-Dirichlet solutions on \(G_j\) for \(f_j\). For the total option add \(b\) to the first own source instead and take \(w=0\).

These compact dual sources give locally \(H^1\) solutions including at the smooth own walls. For example, extend a cut-off functional by Hahn–Banach from zero-extended \(H^1_0(G_j)\) to \(H^1(\mathbb R^3)\), localize again outside a large ball by multiplying by a cutoff equal to one on the source region, apply the outgoing fundamental solution and subtract the homogeneous outgoing Dirichlet lift of its own trace. The free field has local \(H^1\) regularity by the order two elliptic gain from \(H^{-1}\), or by comparing locally with the Yukawa potential. The far field of a forced solution in direction \(-\omega\) is the forcing applied to the respective unit-plane total of direction \(\omega\), with the free plane for \(w\). Indeed integrate the bilinear Green identity with the total, using the two zero traces on an own wall. The two outgoing terms give zero Wronskian at infinity and the plane term is the FF4 representation. The identity extends to dual sources by weak testing with cutoffs.

If the functional on the product of the two quotient spaces and the ball annihilates the outputs, the far field of \(v_1+v_2+w\) vanishes on the reflected aperture, hence everywhere. By Rellich this sum vanishes on \(E\setminus\bar B\), which is connected by detouring around the ball in a slightly larger ball. In the incident option \(w\) there equals \(-v_1-v_2\), so extends through \(\bar B\) as a free outgoing homogeneous solution on all space. That extension is zero. Thus the original \(w\) is supported on \(\bar B\) and \(b=(-\Delta-k^2)w\) annihilates all solutions on a neighborhood of the ball. Now \(v_1=-v_2\) on all of \(E\). In the total option, replace \(v_1\) on a neighborhood of \(\bar B\) by \(-v_2\). The subtracted field is supported on \(\bar B\), has forcing \(b\), and gives the same annihilation. After replacement \(v_1\) has just the original forcing \(f_1\).

In both cases the common field \(v_1=-v_2\) in \(E\) vanishes by the two facts above. Thus \(v_j\in L_j\) and the functional on \(X_j\) is \(x\mapsto a_{\lambda,j}(x,\bar v_j)\), zero on \({\cal R}_j(\lambda)\). Hahn–Banach proves all the assertions. The optional ball term may be omitted. This uses the outgoing duality of the type in local source 04, with different spaces and both actual fluids retained.

# Proposition 252. Exact cost of detuning all comparison regions with their amplitudes fixed

## statement

Use Proposition 251 and fix \(\lambda_0=k^2\). In the direct sums \(X,L\) write \(a_\lambda=\sum_j a_{\lambda,j}\). Define the joint trace space \(Y=X/L\), quotient \(\gamma:X\to Y\), and
\[
 Z=\{z\in L:a_{\lambda_0}(z,L)=0\}.
\]
Let \(P:X\to Z\) be orthogonal projection in the \(L^2\) pairing with these compactly supported modes, taking this pairing on representatives. Define \(C:Y\to Z\) by
\[
          (C\gamma x,z)_{L^2}=a_{\lambda_0}(x,z)\quad (z\in Z).
\]
Then \(C\) is onto, \(Z\) is finite dimensional, and the minimum norm right inverse \(C^\dagger\) exists. For all real \(\lambda>0\) sufficiently near \(\lambda_0\), including \(\lambda_0\), the joint closure of the trace and mode amplitudes of the two totals for common mathematical incident densities at wavenumber \(\sqrt\lambda\) is exactly
\[
                    \{(y,b)\in Y\times Z: Cy=(\lambda-\lambda_0)b\}.
\]
For any prescribed \(b\in Z\), the infimum of the trace norm subject to **exact** amplitudes \(P R_\lambda h=b\) is
\[
                   |\lambda-\lambda_0|\,\|C^\dagger b\|_Y.
\]
One may use smooth densities in any open aperture. One may simultaneously require approach to a prescribed free incident or first total on the ball of Proposition 251.

At an actual distinct pure match let \(x=R_{\lambda_0}\delta_d\), using the pair of actual totals. Then \(0\ne x\in Z\) and
\[
 \inf_h\left\|\left.\partial_\lambda\gamma R_\lambda\delta_d\right|_{\lambda_0}
                  +\gamma R_{\lambda_0}h\right\|_Y
             =\|C^\dagger x\|_Y>0.
\]
There is no cancellation between opposite sides of a crossing. The norm here is a quotient trace norm, not a far-field norm.

## proof

The \(L^2\) pairing against \(L\) is independent of representatives. On \(L\) the addition of the \(L^2\) form to the gradient form gives the \(H^1\) inner product. The \(L^2\) term is compact relative to it by compact support and Rellich compactness. Thus the operator of \(a_{\lambda_0}\) on \(L\) is identity minus compact self-adjoint, with finite kernel \(Z\), range the annihilator of \(Z\) in the form dual, and invertible restriction between the complementary spaces. For nearby unequal \(\lambda\) the form operator is invertible on \(L\), by isolation of nonzero compact eigenvalues. The definition of \(C\) descends to \(Y\) by symmetry on \(L\). A mode orthogonal to its range solves the Helmholtz equation weakly on each complete \(G_j\) by testing with all own compact tests. It vanishes in \(E\) and thus in both connected own fluids. Hence \(C\) is onto and its restriction off its kernel gives the minimum norm inverse.

For \(x'\in{\cal R}_1(\lambda)\oplus{\cal R}_2(\lambda)\) the joint trace and amplitudes satisfy the displayed equation directly. Conversely, lift \(y\) to any \(x_0\in X\) and correct by \(v\in L\) solving
\[
           a_\lambda(v,\cdot)=-a_\lambda(x_0,\cdot)\quad\text{on }L.
\]
Away from \(\lambda_0\) this is solvable, and testing against \(Z\) gives \(P(x_0+v)=b\) by the displayed equation. At \(\lambda_0\) that equation is precisely compatibility, and the free summand in \(Z\) gives any prescribed \(b\). Apply Proposition 251 to the resulting \(x'\). The amplitude range on smooth densities is a dense linear subspace of \(Z\), thus all of \(Z\). Correct each approaching sequence to exact amplitudes with a fixed finite-dimensional right inverse for that \(\lambda\). This tends to zero in both the trace and optional ball norms. Taking the minimum norm lift of \((\lambda-\lambda_0)b\) proves the infimum assertion.

At a match the two totals agree in \(E\). The Hardy argument in Proposition 251 applied to their common restriction times the cutoff shows that its zero extension belongs to \(H^1_0(E)\). Subtracting it puts their classes in \(L\), and testing gives \(x\in Z\). A nonempty open difference region on at least one side exists for distinct smooth solids, and the corresponding total cannot vanish on that open set by connectedness and its incident term. Thus \(x\ne0\). The identity \(C\gamma R_\lambda\delta_d=(\lambda-\lambda_0)P R_\lambda\delta_d\) holds at all nearby frequencies by the weak equations. Differentiate using smooth dependence of the own outgoing problems, as in Proposition 65. The derivative trace is sent to \(x\). The available fixed-frequency correction traces are dense in \(\ker C\) by the closure already proved. Their best possible norm residual is exactly as claimed.

For clarity, vanishing of the pair of quotient traces at any one frequency is equivalent to equality of the full columns for the same common incoming wave. In one direction use the Hardy argument as above. In the other each restriction to \(E\) has zero Dirichlet trace in the cutoff sense by the definition of \(Y\). The outgoing difference is zero there by the uniqueness proof of Proposition 251. This equivalence does not give continuity of the inverse from a far field to \(Y\).

# Proposition 253. The exact incident field ambiguity at an exposed crossing

## statement

Use the two possible geometries of a distinct physical match in local sources 17 and 27. In the nested case one closed solid lies strictly inside the other. In the crossing case the exposed common edge \(\Sigma=\partial E\cap\partial G_1\cap\partial G_2\) is a nonempty finite union of smooth closed transverse curves. Put \(\Sigma=\varnothing\) for nesting. Set \(C=\mathbb R^3\setminus\bar E\), the open filled solid. At the edge \(E\) is a wedge of opening strictly between zero and \(\pi\). Thus \(E,C\) are Lipschitz, and \(C\) is connected in these cases. Indeed the materials intersect in the crossing case and the interior of every filled pocket meets a smooth wall face or joins the interior of the union through a buried wall. Equivalently each interior point can be joined inside \(C\) to a material by following a segment up to its first contact with the union and entering that material locally. At a hidden joint-fluid component this last contact can be chosen away from \(\partial E\), since locally at \(\partial E\) the entire common fluid is in \(E\).

Write \(H_h\) for the incident Herglotz field and \(R h=(R_1h,R_2h)\) as in Proposition 251. Define
\[
 {\cal S}\sigma(x)=\left\langle\sigma(y),\frac{e^{ik|x-y|}}{4\pi |x-y|}\right\rangle_\Sigma,\qquad
 {\cal N}=\{{\cal S}\sigma|_C:\sigma\in H^{-1}(\Sigma)\}.
\]
These local \(L^2\) potentials are taken distributionally. In the nested case \({\cal N}=0\). With arbitrary smooth mathematical densities in any one open aperture,
\[
 \{H:(0,H)\in\overline{\{(Rh,H_h|_C)\}}^{\,X\times L^2(C)}\}={\cal N}.
\]
Moreover
\[
 \operatorname{dist}_{L^2(C)}(H_h,{\cal N})\le K\|Rh\|_X,\qquad
 \|{\cal S}\sigma\|_{L^2(C)}\asymp\|\sigma\|_{H^{-1}(\Sigma)},\qquad
 {\cal N}\cap H^1(C)=0 .
\]
In particular no line source is admitted in the physical smooth problem. The ambiguity concerns closure with no bound on the angular effort. No joint fluid component has been removed from the own-fluid problems.

## proof

We give the functional estimates used below. The restriction \(H^2(\mathbb R^3)\to H^1(\Sigma)\) is bounded and has a bounded right inverse. In a straightened chart integrate the Fourier transform in the two normal frequencies \(\eta\), using
\(\int_{\mathbb R^2}(1+\xi^2+|\eta|^2)^{-2}d\eta=\pi/(1+\xi^2)\)
at tangential frequency \(\xi\). Taking the extension with Fourier factor proportional to \((1+\xi^2)(1+\xi^2+|\eta|^2)^{-2}\), normalized to give the trace, gives the reverse map. Smooth localizations and a finite partition suffice. The adjoint line source \(\sigma\delta_\Sigma\) therefore has \(H^{-2}\) norm equivalent to \(\|\sigma\|_{H^{-1}}\). The outgoing free inverse of \(-\Delta-k^2\) on sources supported in a fixed compact set maps \(H^{-2}\) boundedly to local \(L^2\). For example truncate the fundamental solution by a smooth cutoff equal to one on all relevant differences. Applying \(-\Delta-k^2\) gives the point mass plus a smooth compact error, proving the needed Fourier decay at infinity. In particular the upper bound in the second estimate holds.

Two further bounded maps will be used. For a smooth incoming Helmholtz field \(H\), its scattered wave \(s_j\) is bounded in \(L^2(G_j\cap B_R)\) by a constant times \(\|H\|_{L^2(C)}\), for each fixed enclosing ball. Indeed the trace of \(H\) on the own wall is bounded in \(H^{-1/2}\) by its interior \(L^2\) norm. To test the trace, use Green's identity in the solid with a zero-value \(H^2\) lift of the \(H^{1/2}\) test normal derivative. Such lifts in smooth charts follow from the half-space extension with tangential Fourier factor \(t e^{-t\sqrt{1+|\xi|^2}}\) and a cutoff. For the exterior estimate test against compact \(L^2\) loads in the ball, solve the outgoing zero-Dirichlet equation on the smooth own fluid and use the \(H^{1/2}\) normal derivative bound from local \(H^2\) regularity. Bilinear Green's identity cancels the two outgoing terms. This proves the claimed transposition estimate.

Also \(s_1-s_2\) is bounded in \(H^1(E\cap B_R)\) by \(K_R\|Rh\|_X\). Representatives of \(Rh\) lift its boundary trace by subtraction on \(E\). Use the outgoing exterior Dirichlet bound there. For the latter one can truncate on a sphere with the outgoing Dirichlet-to-Neumann map. Its real part is bounded above on the \(L^2\) trace scale by the spherical harmonic eigenvalues \(k h_\ell^{(1)\prime}(kR)/h_\ell^{(1)}(kR)=-(\ell+1)/R+O(1)\) at fixed \(kR\). The variational form on zero inner traces is coercive after a compact perturbation by the volume and outer trace embeddings. Uniqueness as in Proposition 251 gives the estimate by Fredholm inversion. The same bound applies to a single field on \(E\) after subtraction of the filled Dirichlet total. Representatives restricted to \(C\), extended by zero through their own material, bound the \(H^1(C)\) norms of the corresponding zero-extended totals there.

**Estimate modulo the curve.** Form the outgoing, locally square-integrable function \(v=H_h\) in \(C\), \(v=-s_1\) in \(E\), and let \(f=(-\Delta-k^2)v\), supported on \(\partial E\). We claim
\[
 |f(\phi)|\le K\|Rh\|_X\|\phi\|_{H^2},\qquad \phi|_\Sigma=0.                \tag{1}
\]
A fixed cutoff near \(\partial E\) is understood. Off the curve cover by sets lying in \(C,E\), or in one of the own fluids across the opposite exposed face. Near the curve use normal polar coordinates \((s,r,\alpha)\) with arclength \(s\). These same four types of sets admit a smooth partition away from \(r=0\) with derivatives of orders \(j\le2\) bounded by \(K r^{-j}\). Indeed on the circle of tangent rays their open angular sectors cover the circle, since each boundary ray of the exterior wedge is interior to the opposite own fluid. Use smaller sectors and local arclength intervals, then shrink the tube for the curved faces. On a piece in \(G_j\), subtract \(-s_j\) from \(v\) in testing \(f\). The difference is the total in \(C\cap G_j\) and zero or a scattered difference in \(E\). Its \(L^6\) norm is at most \(K\|Rh\|_X\) by the preceding estimates and the Sobolev inequality. On pieces solely in \(C,E\) the source vanishes.

For \(\phi\in H^2\) with zero curve trace, \(|\phi|\le K r^{1/2}\|\phi\|_{H^2}\) by the Sobolev Hölder estimate and \(\nabla\phi\in L^6\). Thus the \(L^{6/5}\) norms of \(r^{-2}\phi,r^{-1}\nabla\phi,D^2\phi\) in this tube are bounded by \(K\|\phi\|_{H^2}\), using the volume element comparable with \(r\,dr\,d\alpha\,ds\). This gives (1) after cutting off at \(r=\epsilon\) and letting \(\epsilon\) decrease to zero. For the discarded part one may test directly against \(v\), which for each fixed smooth incident is bounded near the curve on both sides. The same product estimates on \(r<2\epsilon\) tend to zero in \(L^1\). No uniform bound on that particular sup norm is used.

By extending the bounded restriction (1) by Hahn–Banach and using the trace right inverse, write \(f=f_0+\sigma\delta_\Sigma\), with \(\|f_0\|_{H^{-2}}\le K\|Rh\|_X\). Localize the extension by a compact cutoff equal to one near \(\partial E\). Since \(v\) is outgoing, it is the free potential of \(f\). This proves the distance estimate and gives a choice satisfying
\[
 \|\sigma\|_{H^{-1}}\le K(\|H_h\|_{L^2(C)}+\|Rh\|_X)
\]
by the transposition estimate for \(s_1\). In particular any strong limit with \(Rh\to0\) belongs to \({\cal N}\), by weak compactness of the chosen densities.

**Every line potential occurs.** Suppose a continuous linear functional on \(X\times L^2(C)\), with last term given bilinearly by \(b\in L^2(C)\), annihilates all pairs. Use the two outgoing fields \(v_j\) of the dual construction in Proposition 251. The free potential \(w\) of \(1_C b\) is locally \(H^2\). Reciprocity and Rellich yield \(w=-v_1-v_2\) in \(E\). On the exterior wedge \(r^{-1}v_j\) is locally square integrable by the smooth own-wall Hardy inequality, since distance to that wall is at most \(r\). Thus \(r^{-1}w\) is square integrable there. By continuity and the positive wedge angle this forces \(w|_\Sigma=0\). Consequently \(\int_C b\,{\cal S}\sigma=0\) by the symmetric free kernel and trace duality, first for smooth volume sources supported in \(C\) in the pairing identity, then by \(L^2\) approximation. Separation proves the reverse inclusion.

If \({\cal S}\sigma\) is known on \(C\), it determines \(\sigma\), since the complement of the finite smooth curves is connected, continuation determines the potential there, and its local \(L^2\) values determine its distributional source. Apply the density just proved and the bound for the chosen line densities in (1) to a sequence approaching \((0,{\cal S}\sigma|_C)\). Every weak limit of the densities must be \(\sigma\), which proves the reverse norm estimate.

Finally if \(H={\cal S}\sigma|_C\) belongs to \(H^1(C)\), use the same approaching sequence. By transposition the scattered waves converge locally in \(L^2\) up to the own walls to the outgoing solutions with boundary values \(-H|_{\partial G_j}\), now in \(H^{1/2}\) by restriction from the material. These solutions are locally \(H^1\) up to the walls. In the proof of (1), \(v\) for this sequence converges locally in \(L^2\) to \({\cal S}\sigma\), by the small source error and weak identification, or by the transposition convergence on \(E\) and uniqueness of the weak limit. Thus the potential has finite \(H^1\) energy on both sides of \(\partial E\). The two traces coincide off \(\Sigma\) by interior smoothness there, hence almost everywhere, and it belongs to \(H^1_{\rm loc}\) globally. Its source would be in \(H^{-1}\) and supported on the curves. Such a source vanishes, since tests can be approximated in \(H^1\) by tests avoiding the curves using a radial logarithmic cutoff from \(\epsilon^2\) to \(\epsilon\) in the normal tubes, of squared gradient integral \(O(1/|\log\epsilon|)\). This proves the last claim.

# Proposition 254. The three first translations remove the entire curve ambiguity

## statement

In the geometries of Proposition 253 put \(D_\pm=\nabla\pm ikd\), \(p=e^{ikd\cdot x}\). For every Helmholtz solution \(H\in H^1(C)\),
\[
 \inf_{c\in\mathbb C}\|H-cp\|_{H^1(C)}
       \le K\,\operatorname{dist}_{L^2(C)^3}(D_-H,{\cal N}^3).
                                                               \tag{1}
\]
Consequently on the actual pair of own-fluid maps,
\[
 \inf_c\|H_h-cp\|_{H^1(C)}
       \le K'\sum_{\ell=1}^3\|R((\theta_\ell-d_\ell)h)\|_X.    \tag{2}
\]
The right hand side uses mathematical incoming tests, not additional experimental data. These estimates are uniform in the field for the fixed geometry. They apply to the pair before assuming any particular plane is matched.

## proof

Suppose (1) fails. Subtract a multiple of \(p\), scale, and take \(H_m\perp p\) in \(H^1(C)\) of unit norm, weakly convergent to \(H_*\) and strongly convergent in \(L^2(C)\). Write \(V_m=D_- H_m\). By Proposition 253 choose three-vector densities \(\sigma_m\) bounded in \(H^{-1}(\Sigma)^3\) such that
\[
    V_m-F_m\to0\ \text{in }L^2(C)^3,\qquad F_m={\cal S}\sigma_m.
\]
Pass to a weak limit \(\sigma_*\). On \(C\), \(F_*={\cal S}\sigma_*=D_- H_*\), so \(D_-\times F_*=0,\ D_+\cdot F_*=0\). Both equations continue off the curves, then hold distributionally everywhere because the residuals belong locally to \(H^{-1}\) and a curve carries no such nonzero source. Using
\[
 D_+\times(D_-\times F_*)=D_-(D_+\cdot F_*)-(\Delta+k^2)F_*
\]
gives \(\sigma_*=0\). Hence \(H_*=0\) by connectedness and orthogonality. The \(F_m\) and all their derivatives now tend uniformly to zero on compact sets off the curves. For \(\Sigma=\varnothing\) the contradiction follows immediately.

To exclude concentration near \(\Sigma\), use smooth tubular coordinates
\[
 x=\gamma(s)+r n(s,\alpha),\qquad n(s,\alpha)=n_1(s)\cos\alpha+n_2(s)\sin\alpha
\]
in an orthonormal normal frame along an arclength arc. Take the angular mean \(A_m(s,r)\) of the Cartesian components of \(F_m\) over the full circle, including directions outside \(C\). On each smaller tube
\[
                \|F_m-A_m\|_{L^2}\longrightarrow0.             \tag{3}
\]
Indeed angular differentiation of the kernel gives a compact operator from \(H^{-1}(\Sigma)\) to local \(L^2\) of the tube. Near \(s=t\), put \(R=(r^2+|s-t|^2)^{1/2}\). The actual distance to \(\gamma(t)\) is comparable with \(R\). In differentiating the distance kernel, the numerator
\(r\partial_\alpha n\cdot(\gamma(s)-\gamma(t))\)
is \(O(r|s-t|^2)\), with \(t\)-derivative \(O(r|s-t|)\). Thus the angularly differentiated fundamental solution is bounded and its \(t\)-derivative is \(O(1/R)\). Both are square integrable jointly in \(ds\,r\,dr\,d\alpha\,dt\), also away from this diagonal. The kernel belongs to \(L^2_x H^1_t\), so the operator is compact by finite tensor approximation. This proves (3) by angular Poincaré. This use of the potential around a full tube concerns only the mathematical line source.

On a shorter arc take a fixed open angular interval contained strictly inside the \(C\) sector, with its closure still there on a slightly larger arc. Use an inner tube radius so this holds uniformly. On a slightly smaller such sector
\[
                  \|r\nabla(V_m-A_m)\|_{L^2}\longrightarrow0.  \tag{4}
\]
Here are details of the derivative estimate. Interior Helmholtz estimates on dyadic annuli of radius \(\rho\) bound the \(L^2\) norms of \(\rho\nabla V_m,\rho^2 D^2 V_m\) there by a constant times the \(L^2\) norm on enlarged annuli in the larger sector. Use balls of radius \(c\rho\) with bounded overlap and rescale. The same holds for \(F_m\) on full annuli in the tube, since the whole potential is locally \(L^2\) bounded and homogeneous off the curve. It gives the same bounds for \(A_m\) by averaging, as \(s,r\) derivatives commute with the angular mean and the second Cartesian derivatives of \(s,r\) are \(O(1/r)\). Summing squares gives bounded weighted second derivative norms. Now \(V_m-A_m\to0\) in \(L^2\) on the larger sector by (3). Integrate by parts with squared weight \(r^2\) and interior cutoffs whose derivatives are \(O(1/r)\), first excluding \(r<\epsilon\). The weighted gradient norm squared is bounded by the small \(L^2\) norm times the bounded weighted first and second derivative norms, uniformly in the inner cutoff. Letting \(\epsilon\downarrow0\) proves (4).

The curl and divergence of \(V_m\) are \(ikd\times V_m\) and \(-ikd\cdot V_m\), respectively. Multiplication by \(r\) sends these residuals to zero in \(L^2\), since \(V_m\) is bounded in \(L^2\) and tends to zero off every fixed inner tube by comparison with \(F_m\). Thus the skew part and trace of \(r\nabla A_m\) tend to zero on the sector. This matrix, with rows the gradients of components, is
\[
   a_m\otimes\gamma'(s)+b_m\otimes n(s,\alpha)+O(r)|a_m|,
   \quad a_m=r\partial_s A_m,\quad b_m=r\partial_r A_m.
\]
Indeed \(\nabla r=n\) and \(\nabla s=\gamma'(s)+O(r)\). The error goes to zero in \(L^2\) by the weighted derivative bounds and smooth convergence away from the curve.

On any fixed open angular interval the squared norms of the skew part and trace of
\(a\otimes\gamma'+b\otimes n(s,\alpha)\), integrated in \(\alpha\), dominate \(c(|a|^2+|b|^2)\). To see injectivity, separate \(1,\cos\alpha,\sin\alpha\). For any real unit \(u\), a symmetric traceless tensor \(v\otimes u\) must be zero. Finite dimensionality and orthonormal frames give a uniform bound. Thus \(r\partial_r A_m\to0\) in \(L^2(ds\,r\,dr)\). The means tend to zero at any fixed outer radius. Integrating \(\partial_r(r^2 |A_m|^2)\) from a positive inner radius to that outer radius and dropping the inner endpoint gives
\[
 2\int |A_m|^2 r\,dr\,ds
   \le o(1)+2\|A_m\|_{L^2(r\,dr\,ds)}
                        \|r\partial_r A_m\|_{L^2(r\,dr\,ds)} .
\]
Let the inner radius tend to zero. This proves vanishing of the means on the entire short tube, since the mean is independent of angle. A finite cover, (3), and convergence away from the curves give \(F_m\to0\) in \(L^2(C)\). Then \(D_-H_m\to0\) there, contradicting the unit norm and \(H_m\to0\) in \(L^2\). Finally (2) follows from (1), Proposition 253 and \((D_-H_h)_\ell=ikH_{(\theta_\ell-d_\ell)h}\).

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.

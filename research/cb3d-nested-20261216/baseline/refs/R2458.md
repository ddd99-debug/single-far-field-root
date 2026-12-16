# Arbitrarily short translations reverse both lifted energy orders

## Statement

Fix \(k>0\), a real unit vector \(d\), and the coefficient-one incident field \(p(x)=e^{ikd\cdot x}\). For each of two bounded nonempty connected open solids \(D=A,B\) in \(\mathbb R^3\), assume a compact connected smooth embedded one-sided complete wall \(\Gamma_D\) and connected own exterior. Let \(U_D=p+s_D\) be the sound-soft Helmholtz total in its own exterior with \(s_D\) outgoing. Write \(U_D^0\) for extension by zero across the material. Choose real orthonormal coordinates with third axis \(d\). For \(X=(a,b)\in\mathbb C^2=\mathbb R^4\) write
\[
 H(X)=(\Re(a\bar b),\Im(a\bar b),(|a|^2-|b|^2)/2),
 \qquad r=|H(X)|=|X|^2/2 .
\]
With \(c\in\mathbb R^3\) off the walls and \(v\) any unit vector in the real two-plane of \(a\), use
\[
 g_{D,c}=\partial_v\left(e^{-ikr}U_D^0(c+H(X))\right)
              \ \in L^2(\mathbb R^4).
\]
Only the original single incident field is used.

Suppose the walls are disjoint and neither is a sphere. There are an open nonempty set of directions \(V\subset S^2\) and \(R_0<\infty\) with the following property for almost every center \(c\) with \(c/|c|\in V,\ |c|>R_0\). For either choice \((D,E)=(A,B),(B,A)\), **every** \(M>0\), and every open ball \(I\subset\mathbb R^4\), however small, the form
\[
             \|h*g_{D,c}\|_2^2-M\|h*g_{E,c}\|_2^2                    \tag{1}
\]
is positive definite on subspaces of arbitrarily large finite dimension in \(C_c^\infty(I;\mathbb C)\) with \(\int h=0\). The same holds for finite linear combinations of point masses in \(I\) of total mass zero. The statements hold for every such \(v\). The center and cone do not have to change with \(M\), \(I\) or \(v\).

The same result allows arbitrary wall intersections and hidden fluid under this local hypothesis on each wall. Off the other wall there is a positive-curvature patch (outward shape operator \(dn>0\)) where, in local inverse normal coordinates \(y=y(n)\), the radius tensor \(Q=dy\) on \(S^2\) has \(\nabla Q\ne0\) somewhere. Here \(\nabla\) is the sphere connection.

This is an obstruction to an energy comparison strategy for the single-plane problem. In strict nesting \(\bar A\subset B\) with equal full complex far fields, \(\|g_{A,c}\|_2^2>\|g_{B,c}\|_2^2\) at all the distant centers. Nevertheless, subject to the stated nonsphericity hypothesis, even translations confined well within the lifted clearance give unbounded ratios in both directions. The reversal itself needs no equality of far fields and does not decide whether a matched pair exists.

## Proof

### The jump seen by small translations

The incident part after multiplication by \(e^{-ikr}\) is \(e^{ikd\cdot c-ik|b|^2}\), killed by \(\partial_v\). The outgoing part after multiplication is \(O_c(|X|^{-2})\) with each derivative gaining a power at infinity. Indeed the exterior Green representation over a fixed enclosing sphere, with the outgoing factor removed, is smooth in inverse physical radius and direction after factoring out inverse radius. In the lift, \(|c+H(X)|-r\) is smooth in \(r^{-1}\) and \(X/|X|\) near lifted infinity. The full trace is zero on the lifted wall
\(\Sigma_D=\{X:c+H(X)\in\Gamma_D\}\). It follows that \(g_{D,c}\) is a piecewise smooth \(L^2\) function with exterior ordinary gradient in \(L^2\), zero on the material side, and only a jump on this compact smooth wall. We use centers outside a ball containing both closed solids.

For a real unit vector \(n\) put
\[
 M_n=\begin{pmatrix} n_3 & n_1+i n_2\\n_1-i n_2&-n_3\end{pmatrix},
 \qquad R_n=2nn^T-\mathrm{Id}.
\]
With the real Euclidean metric, \(\nabla_X(n\cdot H)=M_n X\). At \(y=c+H(X)\in\Gamma_D\) let \(n=\nu_D(y)\) point from the material into its own fluid, and put \(q_D=\partial_n U_D\). The unit lifted normal and exterior trace of the derivative are
\[
 N=\frac{M_nX}{|X|},\qquad [g]=e^{-ikr}q_D(y)|X|(v\cdot N).
\]
The angular map \(\Theta(X)=H(X)/r\) satisfies
\[
                 \Theta(N)=\psi_{D,c}(y):=R_n\frac{y-c}{|y-c|}.       \tag{2}
\]
Indeed \(M_n^2=\mathrm{Id}\) and \(M_n M_u M_n=M_{R_n u}\) by multiplication, using the linear formula for all real \(u\). These identities also give the three orthogonal rows of length \(|X|\) for \(dH\). The fibers over \(y\) are common phase circles of length \(2\pi |X|\). The restricted two-dimensional Jacobian on \(\Sigma_D\) is \(|X|^2\), since the two horizontal lifts of orthonormal tangent directions have dilation \(|X|\). The average of \((v\cdot N)^2\) on a fiber is \((1+d\cdot\Theta(N))/4\), by averaging the squared projection of its rotating first component. Thus the measure
\[
 \mu_{D,c}=(\Theta(N))_*\big(|[g]|^2\,dS_{\Sigma_D}\big)
   =(\psi_{D,c})_*
   \left(\frac{\pi}{2}\sqrt{2|y-c|}\,
   (1+d\cdot\psi_{D,c}(y))\,|q_D(y)|^2\,dS_y\right)                   \tag{3}
\]
does not depend on \(v\). The measure keeps contributions from all wall points with the indicated normal image.

For a smooth compactly supported \(P\) in \(\mathbb R^4\) of integral zero, put \(P_t(X)=t^{-4}P(X/t)\). For fixed \(c,D\),
\[
 \lim_{t\downarrow0} t^{-1}\|P_t*g_{D,c}\|_2^2
   =\int_{\Sigma_D}|[g]|^2\,K_P(N)\,dS,\qquad
 K_P(N)=\frac1{2\pi}\int_{\mathbb R}\frac{|\widehat P(\lambda N)|^2}{\lambda^2}\,d\lambda .
                                                                    \tag{4}
\]
The Fourier convention is the negative exponential with no prefactor. To prove (4) let \(\operatorname{supp}P\subset B_L\). Outside the \(Lt\)-tube, subtract the value at the center in the convolution and integrate the gradient on segments staying on the same side. The \(L^2\) norm there is \(O(t)\) by translation and the gradient bound. In the tube use \(X=Y+t u N(Y)\), \(|u|\le L\). The convolution tends to
\([g](Y)\int_{Z\cdot N(Y)<u}P(Z)dZ\),
by the one-sided limits and dominated convergence, with uniform boundedness in these coordinates. The Jacobian is \(t(1+O(t))\). The one-dimensional derivative of the primitive in \(u\) has Fourier transform \(\widehat P(\lambda N)\), and the primitive vanishes outside \([-L,L]\). This proves (4) by Plancherel. The proof also shows \(t^{-1/2}P_t*g_{D,c}\rightharpoonup0\) in \(L^2\), since all but a vanishing norm is on a shrinking tube.

Consequently to get (1) it suffices to show that \(\mu_{D,c}\) is not bounded above by \(M\mu_{E,c}\). Indeed in that case some smooth \(\chi\) on \(S^2\) has strictly positive integral of \(|\chi|^2\) against \(\mu_{D,c}-M\mu_{E,c}\) by regularity and smooth approximation. Take initially \(\widehat P(\xi)=b_0(|\xi|)\chi(\Theta(\xi))\) with a nonzero smooth radial cutoff supported away from zero and infinity. Then \(K_P(N)\) is a positive constant times \(|\chi(\Theta(N))|^2\) since \(\Theta(-N)=\Theta(N)\). Approximate this Schwartz \(P\) in Schwartz topology by compactly supported smooth functions of integral zero, truncating and removing any remaining mass by a fixed bump. Their \(K_P\)'s converge uniformly by rapid decay and the first derivative bound at zero. A fixed compact choice therefore gives a strictly positive limiting difference in (4). For the arbitrarily large subspaces take filters \(t^{-1/2}P_t\) translated to the center of \(I\). The diagonal values of (1) have a strictly positive limit and the pairings with every previously selected filter tend to zero by weak convergence for both outputs. Thus any finite number can be chosen successively at small scales with positive definite Gram difference, for instance by strict diagonal dominance. Replacing the filters by finite atomic sums with the same mass and support in \(I\) preserves each strict matrix inequality for fine enough approximations. For each small cell use the integral over the cell as its weight at a sample point. Translation in \(L^2\) is continuous for each of the two functions.

### Finding persistent critical values at distant centers

On an elliptic patch invert the normal map. Then \(Q=dy=S^{-1}\) on the tangent plane with \(S=dn\). The tensor \(\nabla Q\) is totally symmetric after using the metric. Indeed \(Q\) is symmetric and equality of mixed ambient derivatives of \(y\), projected to the sphere tangent planes, gives symmetry between the differentiating and input indices. When \(\nabla Q\ne0\) there is a smaller open patch with \(\nabla Q\ne0\) and \(Q\) nonscalar. If \(Q=f\,\mathrm{Id}\) throughout an open patch, total symmetry forces \(df=0\). Also \(q_D\ne0\) on a further open patch, since vanishing on an open wall portion together with Dirichlet data would extend the field by zero as a Helmholtz solution across that portion and force the impossible zero incident total by connectedness and the behavior at infinity.

For a nonspherical complete connected wall an elliptic patch with \(\nabla Q\ne0\) somewhere always exists. There is a point of positive \(S\) by tangency inside an enclosing sphere. If \(\nabla Q=0\) everywhere on the connected elliptic component containing it, its eigenvalues are constant there by parallel transport. They are positive finite constants, so that component is also closed in the wall by continuity and local connectedness at elliptic points. A parallel symmetric tensor on an open sphere patch is scalar, since it commutes with the curvature endomorphism on the tangent plane, a nonzero multiple of a right-angle rotation. Thus \(Q\) is a fixed positive scalar times the identity and \(y-Q_{11} n\), using that scalar in any orthonormal frame, is constant on the whole wall. This gives the excluded sphere. This argument verifies the patch assumption in the case of disjoint nonspherical walls.

We choose a common direction \(l\) and normals in the respective patches perpendicular to \(l\), with
\[
 e\perp l,n,\quad |e|=1,\qquad
           (\nabla_e Q)(e,e)\ne0,\qquad Q(e,l)\ne0 .                  \tag{5}
\]
Here and below bilinear notation for \(Q\) uses the metric. At each normal only finitely many tangent directions fail (5), by the nonzero homogeneous cubic and the two distinct eigenvalues. Choose a nonparallel pair \(n_A,n_B\) in the open normal patches and let \(l\) be their normalized cross product. With either normal fixed, variation of the other in an open patch varies \(l\) submersively along the perpendicular great circle. Hence each good condition is open dense on the space of such pairs, so both can be met simultaneously, also avoiding \(l=-d\).

For one such wall put \(c=R l,\ \epsilon=1/R\), and write \(n(t)\) for the unit speed great circle through the chosen normal in \(l^\perp\), with tangent \(e(t)\). Use moving normals
\[
                 n_\epsilon(t,s)=\sqrt{1-\epsilon^2s^2}\,n(t)+\epsilon s l .
\]
In a neighborhood of the corresponding point of the wall, parameterized for \(\epsilon>0\) by these normals, consider the two planar components of (2) scaled by \(R\), namely \(R\Pi_{l^\perp}\psi_{D,c}\). The map extends smoothly to \(\epsilon=0\) on bounded parameter boxes with limit
\[
 (t,s)\longmapsto -Y(t)+2\big(n(t)\cdot y(n(t))-s\big)n(t),\qquad
 Y(t)=\Pi_{l^\perp}y(n(t)).
                                                                    \tag{6}
\]
Indeed the unit vector being reflected is
\((-l+\epsilon y)/|-l+\epsilon y|=-l+\epsilon\Pi_{l^\perp}y+O(\epsilon^2)\).
The unscaled image tends to \(l\), near which the planar components are coordinates.

Change the second coordinate in (6) to \(u=2(n\cdot y-s)\). As \(Y'(t)=b(t)e(t)\) with \(b(t)=Q(e(t),e(t))\), the map \(-Y+u n\) has derivatives \((u-b)e\) and \(n\). At \(u=b(t)\) it has rank one with determinant vanishing simply **in the kernel direction** \(\partial_t\), because \(b'=(\nabla_e Q)(e,e)\ne0\) by (5). Hence this is a fold, meaning here just rank one and this transverse vanishing. This persists for all large finite \(R\) and all directions near \(l\) by the implicit function theorem, using a smooth moving frame for nearby directions. At the selected finite points \(q_D\ne0\), the foot is off the other wall, and the output \(\omega=\psi_{D,c}(y)\) differs from \(-d\). Moreover \(\omega_T=\omega-(\omega\cdot n)n\), now at the actual finite normal \(n\), is nonzero and is not a principal direction, by (5) and continuity. We can use the same cone and lower radius for both walls after shrinking and increasing respectively.

### Separating the two walls in the family of critical values

In \((c,\omega)\in\mathbb R^3\times S^2\) the chosen folds of \(D\) give local smooth embedded hypersurfaces \(\mathcal S\) of critical values. Indeed for fixed \(c\) the critical curve is smooth and its image is immersed because its tangent is transverse to the kernel. The same construction with \(c\) as three more independent coordinates gives a four-dimensional immersed family, locally embedded, submersive onto \(c\). Use countably many such charts covering the center cone by their projections. Keep all the strict open properties at the chosen feet.

For either wall the map \((y,c)\mapsto(c,\psi_{D,c}(y))\), with the appropriate label, has the equivalent parametrization
\[
          \mathcal L(y,s,\omega)=(y-sR_n\omega,\omega),\qquad s>0 .   \tag{7}
\]
This is a smooth change of domain coordinates since \(s=|y-c|\) and \(R_n^2=\mathrm{Id}\). Any nonzero real covector \((\eta,\lambda)\) annihilating the differential in (7), with the sphere covector identified with a tangent vector, satisfies
\[
 \eta\cdot R_n\omega=0,\qquad
 \lambda=s R_n\eta,\qquad
 \eta\cdot\big[\tau-2s((S\tau\cdot\omega)n+(n\cdot\omega)S\tau)\big]=0
       \quad(\tau\in T_y\Gamma).
                                                                    \tag{8}
\]
The second equality is exact since \(R_n\eta\perp\omega\). Thus \(\eta\ne0\) and \(s=|\lambda|/|\eta|\).

At the chosen fold the conormal of \(\mathcal S\) annihilates the whole differential (rank four, with image tangent to the critical value hypersurface). Here \(\eta\cdot n\ne0\). Otherwise (8) gives \(\eta\perp\omega_T\) with \(\eta\) tangent and \((\mathrm{Id}-2s(n\cdot\omega)S)\eta=0\), which would make \(\omega_T\) principal. Consequently the conormal recovers the normal line through
\[
                  \eta+\lambda/s=2(n\cdot\eta)n\ne0.
\]
It recovers the foot \(y=c+sR_n\omega\) as well, without choosing the sign of the recovered normal. In particular the other wall's map \(\mathcal L_E\) is transverse to \(\mathcal S\) at every preimage. Failure of transversality would give this same conormal in (8) and hence the same foot, excluded by construction.

The preimage \(\mathcal L_E^{-1}(\mathcal S)\) is therefore a smooth four-manifold locally. Where \(\mathcal L_E\) has rank below five its restriction to this preimage has rank below four by transversality. By Sard's theorem the corresponding values are null in \(\mathcal S\). In the coordinates on \(\mathcal S\) given by \(c\) and the remaining curve parameter, Fubini shows that for almost every \(c\) in its projection we can take a chosen critical value \(\omega_*\) that is a regular value for \(\psi_{E,c}\), allowing empty preimage. Indeed criticality at fixed \(c\) is precisely failure of full rank for the joint map. Countability and the two choices of label give the simultaneous assertion on the cone.

### Local ratios and the single norm

At this center, (3) for \(E\) has bounded density on a neighborhood of \(\omega_*\) by the inverse function theorem and compactness of its wall. On the \(D\) side choose coordinates at the fold with differential killing the second variable. A rectangle of side lengths \(\delta,\sqrt\delta\) centered there maps into a ball of radius \(C\delta\) by Taylor's formula. Its measure before pushforward in (3) is at least \(c_1\delta^{3/2}\) for some \(c_1>0\) since the weight is positive there. The \(E\) measure of that same ball is \(O(\delta^2)\). This rules out domination by every finite \(M\), proving (1).

Finally in a strictly nested match the fields agree throughout the outer exterior by radiation uniqueness and continuation. The lifted norms thus differ by the integral of the squared inner derivative on the lifted shell. This is positive. If the derivative vanished there, common phase rotations preserving the lift and the multiplier would give vanishing for both real directions of \(a\). Equivalently the lift of \(e^{-ikd\cdot x}U_A(x)\) is constant along local \(a\)-slices, since the incident phase after gauging is independent of \(a\). By real analyticity the derivatives vanish on the whole lifted own exterior. To justify connectedness, away from \(X=0\) the lift is a locally trivial circle fibration over the own exterior minus \(c\), which is path connected, and the origin is in its closure. Equivalently one may work on that punctured lift only. Each fixed \(b\) slice in the far part \(|a|\) large then has constant normalized value one by the outgoing asymptotic. This would force the plane alone on a physical open set, hence throughout the exterior, impossible on the wall. The single-norm assertion follows.

# Far phase level sets and the information in their physical positions

**Independent audit, 2 December 2026.** For every original three-dimensional body and every given plane experiment, all sufficiently remote phase level surfaces can be straightened simultaneously by one diffeomorphism. The phase on each sufficiently remote sphere has exactly one minimum and one maximum. Distinct nonaxisymmetric sound-soft solids can have identical labeled phase topology and identical projections onto almost all azimuthal indices at every remote radius. In contrast, the physical positions of just one real quadrature's distant zero surfaces in an open cone determine the entire complex far field.

## 1. A global straightening at infinity

Fix \(k>0,\ d\in S^2\) and let \(U=e^{ikd\cdot x}+s\) be the genuine total of any bounded original sound-soft body. In the FF4 convention the outgoing expansion and its derivatives give
\[
 s(R\omega)=\frac{e^{ikR}}{4\pi R}\bigl(F(\omega)+O(R^{-1})\bigr).
 \tag{1}
\]
The remainder is uniform with any fixed finite number of angular derivatives. The ordinary spatial gradients of \(s\) are \(O(R^{-1})\). These statements follow by expanding the kernel of the physical compact layer in the far exterior. They also hold uniformly on bounded families of its smooth Cauchy data on a common remote sphere.

For all sufficiently large \(|x|\), \(\zeta(x)=e^{-ikd\cdot x}s(x)\) has modulus less than \(1/2\). There is a canonical real lift
\[
 \Theta(x)=kd\cdot x+\delta(x),\qquad
 \delta(x)=\operatorname{Im}\log(1+\zeta(x)),\qquad
 e^{i\Theta}=U/|U|.
\]
Here \(|\delta|+|\nabla\delta|\le C/|x|\). Choose a radial cutoff \(\chi\) equal to zero on \(B_R\) and one outside \(B_{2R}\), with \(|\nabla\chi|\le C/R\). Extend \(\chi\delta\) by zero inside. For large \(R\) the map
\[
                X(x)=x+k^{-1}\chi(x)\delta(x)d \tag{2}
\]
is a smooth ambient diffeomorphism. It fixes the transverse coordinate and its longitudinal derivative on each line parallel to \(d\) is strictly positive. Each such line map is proper with both infinite ends preserved. Its inverse is smooth by the inverse function theorem. Scaling the correction by \(t\in[0,1]\) gives an isotopy from the identity. In the whole far exterior it satisfies \(kd\cdot X(x)=\Theta(x)\). Thus the entire lifted phase foliation there is carried into the parallel incident foliation, including the physical labeling of the phase values.

On each sufficiently large sphere \(S_R\), the canonical lift \(\Theta_R(\omega)=\Theta(R\omega)\) is Morse with exactly two critical points. Their angular distances from \(d\) and \(-d\) are \(O(R^{-2})\). To check the scales put \(\mu=d\cdot\omega\) and \(s(R\omega)e^{-ikR\mu}=e^{ikR(1-\mu)}A_R(\omega)/R\) with the \(C^2\)-norm of \(A_R\) bounded by (1). Differentiation of the logarithm on \(S^2\) gives
\[
 |\nabla\delta_R|\le C\bigl(\sqrt{1-\mu^2}+R^{-1}\bigr),\qquad
 |\nabla^2\delta_R|\le C\bigl(1+R(1-\mu^2)\bigr).
\]
At a critical point \(kR\sqrt{1-\mu^2}\le C(\sqrt{1-\mu^2}+R^{-1})\). All critical points thus lie in caps of radius \(O(R^{-2})\). On fixed sufficiently small polar caps the Hessian of \(kR\mu\) is \(-kR\mu\) times the spherical metric, dominating the perturbation and giving strict concavity and convexity, respectively. There is one maximum and one minimum by compactness and the cap signs, and at most one per geodesically convex cap. Every ordinary lifted level strictly between these extrema is one embedded circle, by the Morse lemma near an extremum and the regular gradient flow between consecutive levels.

The values at the extrema retain quantitative data. From (1) and their displacements,
\[
 \max\Theta_R=kR+\frac{\operatorname{Im}F(d)}{4\pi R}+O(R^{-2}),\qquad
 \min\Theta_R=-kR+\frac{\operatorname{Im}(e^{2ikR}F(-d))}{4\pi R}
                      +O(R^{-2}).
\]
The critical point counts and indices alone are the same for every original body. The straightening map is constructed only in the far region and its harmless smooth extension inside a ball makes no claim about the actual interior phase. In particular zeros and phase vortices deeper in the fluid may exist.

## 2. Exact indistinguishability of specified angular projections

Fix the experiment and an integer \(n\ge3\), and take \(d=e_3\) after a real rotation. In a ball of any prescribed radius \(a\), use the analytic radial perturbation of its boundary
\[
          r_\epsilon(\omega)=a+\epsilon h(\omega),\qquad
          h(\omega)=\operatorname{Re}(\omega_1+i\omega_2)^n .
\]
For small \(|\epsilon|>0\) the resulting \(D_\epsilon\) is a strictly convex analytic original body. The rotation \(L\) about \(d\) through \(\pi/n\) maps \(D_\epsilon\) to \(D_{-\epsilon}\), while \(L^2\) preserves each. The walls have no continuous Euclidean symmetry. Their centers of mass lie at the origin by \(L^2\)-invariance and reflection in \(x_3=0\). About that origin the directions of maximum radius are exactly the vertices of one regular equatorial \(n\)-gon. A connected symmetry group must fix all its vertices pointwise and hence be trivial.

At every physical radius enclosing both objects, the spherical traces of the two fields are transforms of one another by \(L\). Every spherical coefficient with azimuthal index \(m\notin n\mathbb Z\) vanishes by \(L^2\)-invariance. A coefficient with \(m=jn\) changes by the factor \((-1)^j\) between the objects. Thus all spherical harmonic coefficients coincide for
\[
                         m\not\equiv n\pmod {2n},                \tag{3}
\]
with every allowed degree \(\ell\) and every such radius. They also have equal squared coefficient moduli for *every* \(\ell,m\). This applies to \(U,s,F\), to rotation-equivariant scalar functions of the spherical trace, and on far spheres to the normalized phase and the canonical real phase lift. It continues to apply to their radius derivatives wherever defined. Every prescribed fixed band \(|m|\le M\) is included on choosing \(n>M\). The missing arithmetic class has natural density \(1/(2n)\). The labeled level arrangements, their areas, and their critical values are related by the single rotation and hence identical as intrinsic sphere data.

The complete complex far fields of this pair differ for every sufficiently small \(|\epsilon|>0\), at every fixed \(a,k,d\) as above. To verify this using the genuine sphere solution \(U_0\), differentiate the exterior Dirichlet problem in that smooth radial family. The derivative \(w\) is the outgoing free exterior solution with wall trace \(-h\,\partial_r U_0\), by differentiating the zero wall trace. Differentiability follows by straightening the moving annulus with an identity map off a collar and differentiating its invertible exterior Dirichlet problem, truncated by the exact outgoing Dirichlet-to-Neumann condition on a common sphere. The product is nonzero because \(h\) is nonzero on an open set and vanishing conormal there would give zero Cauchy data for the physical plane total. Hence \(w\) has a nonzero complete far field by Rellich. It lives in azimuthal modes \(\pm n\), since the base sphere total is axially invariant. Consequently \(F_\epsilon-F_{-\epsilon}=2\epsilon F'_0+o(\epsilon)\) is nonzero. The two actual solids intersect along their opposite normal graphs. Equality of (3) and their labeled phase topology is an exact countertest for those observables, without equality of their complete columns.

**A finite list of continuous measurements can agree for noncongruent bodies.** For any \(N\ge1\) real continuous observables of the fixed experiment, there are noncongruent real analytic strictly convex bodies with trivial rigid symmetry which give exactly the same \(N\) values and different full far fields. The observables may use arbitrary fixed finite projections of the full complex data, remote Cauchy traces, their phase and magnitude at radii where the phase is defined, or any other continuous real functions of the shape near the family in use.

First select an analytic strictly convex reference with distinct principal inertia axes and nonzero central third moments along each axis. This can be done arbitrarily close to a triaxial ellipsoid \(K\) centered at the origin. Let \(e_i\) be its coordinate principal axes, put \(\mu_i=|K|^{-1}\int_K x_i^2\,dx\) and normally perturb its analytic wall with velocity \(\sum_i (x_i^3-3\mu_i x_i)\). The first variation of the \(i\)-th central third moment is the integral of \(x_i^3-3\mu_i x_i\) against this velocity on the original boundary. The centroid derivative gives the linear term here. The motion of the eigenaxes contributes zero at first order because the entire original third moment tensor vanishes. Reflection in the coordinate planes makes all cross terms zero, leaving the strictly positive integral of a square. The principal axes remain simple under a small perturbation. Any isometry preserving the new solid fixes its centroid and all three labeled axes as lines. The nonzero individual third moments fix their signs, so the isometry is the identity. These two strict moment conditions persist for nearby shapes. Scale the reference into a ball \(B\) with \(\lambda_1(B)>k^2\) and retain a positive buffer to its boundary.

On the reference choose an \((N+1)\)-dimensional space of real analytic normal velocities \(h\) of surface integral zero, \(L^2\)-orthogonal to all normal velocities of infinitesimal rigid motions. Such a space exists among restrictions of polynomials by finite codimension. Choose a basis and write \(h_\theta\) for its linear combination with \(\theta\in S^N\). Each \(h_\theta\) changes sign. At a common small size \(\epsilon>0\) form the normal graphs \(M_{\epsilon,\theta}\) of \(\epsilon h_\theta\). They are analytic, strictly convex, and have trivial symmetry by the retained moment conditions.

For all sufficiently small \(\epsilon>0\) every antipodal pair of these graphs is noncongruent. Otherwise a sequence \(\epsilon_j\downarrow0\) would have isometries identifying antipodal graphs. By boundedness of their translations and compactness of the orthogonal group, a subsequence tends to a symmetry of the reference and thus to the identity. Write the small isometries by their six local rotation-translation parameters \(\xi_j\). The normal graph of their action on the reference has first variation \(L\xi_j\) equal to the corresponding rigid normal velocity. The linear map \(L\) is injective, since an infinitesimal rigid motion tangent everywhere to the compact wall integrates to symmetries. Normal graph coordinates vary smoothly for these finite dimensional families. The equality of the graphs therefore gives in \(L^2\)
\[
         2\epsilon_j h_{\theta_j}
              =L\xi_j+O(|\xi_j|^2+\epsilon_j|\xi_j|+\epsilon_j^2)
\]
after selecting the direction of the identifying isometry. Injectivity in finite dimension gives \(|\xi_j|=O(\epsilon_j)\). Projecting orthogonally off \(\operatorname{ran}L\) would then give \(\|h_{\theta_j}\|_2=O(\epsilon_j)\), contradicting the positive minimum on the coefficient sphere.

The \(N\) measurement values give a continuous map from \(S^N\) to \(\mathbb R^N\). The Borsuk–Ulam theorem identifies some antipodal values. The two graphs are noncongruent and cross since \(h_\theta\) changes sign. They cannot have the same complete complex column. Otherwise a bounded nonempty comparison chamber would lie inside \(B\) and carry a nonzero Dirichlet eigenfunction at \(k^2\), contradicting \(\lambda_1(B)>k^2\) by domain monotonicity. The chamber argument is valid for intersecting walls as well. [Dirichlet comparison chamber proof](./absolute-capacity-singleton.md) [Borsuk's antipodal theorem](https://doi.org/10.4064/fm-20-1-177-190)

**Complete harmonic tails at two centers recover the column stably.** Let \(\mathcal H_{\le L}\) denote the span of spherical harmonics of degrees at most \(L\). For two distinct fixed centers \(c_i\) and finite cutoffs \(L_i\), define \(V_i=e^{-ikc_i\cdot\omega}\mathcal H_{\le L_i}\) in \(L^2(S^2)\). The pair of tail projections onto \(V_i^\perp\) determines any far field \(F\), with a bounded linear inverse on its range. To prove this, a member of \(V_1\cap V_2\) is the far field of a finite outgoing multipole at each of two distinct centers. Equality of far fields identifies those two outgoing waves outside a large ball and throughout \(\mathbb R^3\setminus\{c_1,c_2\}\) by continuation. Each individual singularity is then removable using the other representation. An entire outgoing wave is zero, so \(V_1\cap V_2=\{0\}\). The sum of the squared distances to \(V_1,V_2\) has a positive minimum on the unit sphere of the finite-dimensional \(V_1+V_2\). On its orthogonal complement that sum is twice the squared norm. This yields the asserted stability, with constant depending on the centers, cutoffs and \(k\). If one truncation center is known to lie in the unbounded common fluid of two actual candidates, equality of just its single tail already implies equality of their complete columns. In that case the possible missing finite multipole equals the difference of the two physical scattered waves near the center and its singularity is removable. These statements concern recovery of the full data from infinite projections.

## 3. The positions of a single quadrature's remote zero sheets recover the column

Choose a nonempty open cap on which \(\mu=d\cdot\omega>0\) and \(\sin(\pi/\mu)\ne0\). Write
\[
      R_j(\omega)=\frac{(j+1/2)\pi}{k\mu},\qquad j=1,2,\ldots .
\]
Along the ray \(r\omega\), denote by \(r_j(\omega)\) the actual zero of \(\Re U\) nearest \(R_j(\omega)\). For all sufficiently large \(j\) it is unique and
\[
 r_j-R_j=\frac{(-1)^j}{4\pi k\mu R_j}
                      \operatorname{Re}(e^{ikR_j}F(\omega))+O(R_j^{-2}).
 \tag{4}
\]
The estimates are uniform on compact subcaps. Indeed \(\Re U(r\omega)=\cos(k\mu r)+(4\pi r)^{-1}\Re(e^{ikr}F(\omega))+O(r^{-2})\). Its derivative is \(-k\mu\sin(k\mu r)+O(r^{-1})\). There is exactly one zero in a fixed small neighborhood of the unperturbed simple root for large \(j\), within \(C/R_j\) by the derivative bound and the two endpoint signs there for large enough \(C\). Every zero outside that fixed neighborhood is farther away. Taylor expansion at \(R_j\) gives (4).

Set \(b_j=4\pi k\mu\,(-1)^j R_j(r_j-R_j)\) and \(\alpha=\pi/\mu\). At every direction of the cap the exact complex amplitude follows from the embedded positions alone by
\[
 F(\omega)=\lim_{j\to\infty}e^{-ikR_j}
       \left(b_j+i\,\frac{\cos\alpha\,b_j-b_{j+1}}{\sin\alpha}\right).
 \tag{5}
\]
In fact (4) gives \(b_j=\Re Z+O(1/R_j)\) and \(b_{j+1}=\Re(e^{i\alpha} Z)+O(1/R_j)\), where \(Z=e^{ikR_j}F(\omega)\). Inverting the two real equations gives (5), uniformly where \(\mu\) and \(|\sin\alpha|\) have positive lower bounds. The complex far field of a compact obstacle is real analytic on the connected observation sphere, so its values on that cap determine the whole column. In particular two original bodies whose corresponding nodal positions differ by \(o(1/R_j)\) at every direction of the cap have identical complete complex far fields. If their far fields differ at a direction in the cap, at least one of each sufficiently distant consecutive pair of levels has displacement difference bounded below by a positive constant times \(1/R_j\) there.

## Consequence for the proposed outermost-wall argument

The measured germ has a canonical branch on the unbounded component reached while its value stays nonzero. Its full frontier and the possibility of an analytic extension were studied previously for arbitrary topology. A common analytic continuation beyond a zero into a hidden component requires additional evidence. Even for strict nesting, where the smaller body provides one genuine continuation all the way through the outer wall, the outer wall and the inner wall would have the same column by hypothesis. An outermost selection rule, even if it picked a canonical maximal wall, would still have to exclude all inner realizers. The results above show which remote observables lose enough information to produce exact original countermodels and which positions recover precisely the original inverse data. They yield neither a different pair with the same full column nor a general exclusion of such a pair. [Canonical continuation and its singular frontier](./canonical-nonzero-exterior-singular-frontier-and-unrestricted-fiber.md)

Status: AUDIT_FINDING_ONLY / NOT_LEAN_FORMALIZED.

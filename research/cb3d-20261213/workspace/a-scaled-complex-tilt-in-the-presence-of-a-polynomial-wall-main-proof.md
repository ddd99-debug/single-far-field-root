# A high rotational order on an arbitrary rival of a regular algebraic wall, uniformly to arbitrarily small nonzero tilts

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a compact positive frequency band. Let \(\mathcal B\) be a compact family of pairs \((B,P)\), where \(B\) is any original solid, \(P\) a real irreducible polynomial of a fixed degree \(D\), and
\[
                 P=0,\qquad \nabla P\ne0\quad\text{on }\partial B .
\]
Use coefficient convergence and smooth convergence of the marked boundaries as embedded walls. There is no condition on the rest of the algebraic set or on hyperbolicity. In particular one may use compact patches in coefficient space with a continued compact regular component and with the stated irreducibility and degree. There exists \(N\) such that for **any** \((B,P)\in\mathcal B\), at any one prescribed experiment in the band, the following holds.

If another original solid \(C\) is invariant by a rotation of order \(n>N\) about **any** affine line not parallel to \(d\), then equality of the full complex columns implies \(B=C\). In fact the proof precludes a matching sequence with \(n\to\infty\) and distinct members. There is **no positive lower bound on the tilt required**. There is no convexity, common chart, energy, analyticity, topology or housing assumption on \(C\). The axes need not be known in advance. The roles in the statement can of course be exchanged.

The conclusion is about exact equality. A high-order symmetry assumption on a member and a polynomial assumption on the other remain. The proof does not settle the unrestricted problem or include parallel incidence.

## Proof

### A sequence and two exclusions for a moving common zero

Suppose there is a sequence of unequal matches with \(n_j\to\infty\). There is a common housing ball. Indeed the fields of the \(B_j\)'s are uniformly nonzero beyond a fixed radius, by the smooth convergence after extraction, continuous Dirichlet scattering and the uniform outgoing estimate there. A farthest point of any \(C_j\) beyond that radius is accessible from infinity in the common exterior and gives a contradiction. Each axis meets the convex hull of the corresponding \(C_j\), by averaging an orbit. Thus one can make bounded translations and rotations, taking subsequences of the motions, to use the third axis throughout. Divide by the constant incident phase after translation and use that same coordinate change for the whole experiment. Take
\[
 d_j=(\delta_j,0,c_j),\qquad \delta_j>0,\quad
 d_j\to (\delta,0,c),\quad k_j\to k>0,\qquad (B_j,P_j)\to(B,P)
\]
in these frames. Write \(R_\theta\) for positive rotation by \(\theta\), \(w=x_1+i x_2\). A weight \(m\) is multiplied by \(e^{im\theta}\) under composition with \(R_\theta\). For the two signs use the physical total and its conjugate on real points, outgoing at signed frequencies \(k,-k\), respectively. On complexification the same parameter is used for both signs, including when it is no longer real.

We specify two facts about moving zeros that will be used. The spatial charts in question are complex neighborhoods along paths from the real end, carrying both signs holomorphically for the entire indicated parameter surface. We exclude a common hypersurface that projects with full rank onto spatial coordinates at some regular point.

* For \(t\in\mathbb C\), let \(p(t)=p_0+t v\), with \(v\ne0,\ p(t)^2=k^2\) using the bilinear square. Take the two incident fields \(\exp(\pm i p(t)\cdot x)\). Suppose the scattered amplitudes at \(x=\omega/z\), after division by \(z\exp(\pm ik/z)\), are holomorphic through \(z=0\) on a fixed disk times the parameter plane with local complex angle charts, bounded there on smaller charts by \(C\exp(C|t|)\). Then there is no such common hypersurface. This is precisely the constant-frequency dominant-hypersurface argument in the appended wavevector proof. For clarity, use \(M=\mathbb C\), multipliers 1, puncture infinity with orders \(m=1,q=0\), and real observation directions with \(v\cdot\omega\ne0\). The product (V2) is bounded away from zero at \(t=0\) for small \(z\). The counts use only the stated upper bound and this fixed-parameter lower bound. The forbidden ray uses the two opposite exponents in (V1) and the same bound. The fiber sums and spatial propagation then apply without change. No real arc of this particular affine line is needed: the fixed parameter replaces the physical point in the lower bound, there are no multiplier zeros, and we use the proof up to the exclusion, before parameter counting or comparison of physical bodies.
* For constant \(p_0\) real of length \(k\), allow a **finite Laurent polynomial** in \(t\in\mathbb C^*\) for each scattered part, with the same free-end amplitude regularity at \(z=0\) coefficient by coefficient. Again there is no such common hypersurface. Indeed the two totals are Laurent polynomials. A dominant common component gives a common root over the algebraic closure of the spatial meromorphic germ field by the resultant. Remove both lowest monomials with identically vanishing coefficients stripped away. The vanishing resultant continues through the chain of spatial charts, using the same extreme exponents throughout. The case of a nonzero degree-zero polynomial after stripping is immediately impossible. Thus on a generic real end direction the two polynomials have a common nonzero root at generic \(z\), since each nonzero extreme coefficient stays nonidentically zero there (choose direction by analytic identity). Choose also \(k-p_0\cdot\omega\ne0\). The roots satisfy
\[
                       1-z^2 a_+(z,t)a_-(z,t)=0
\]
in the notation for the amplitudes above. This nonzero Laurent polynomial has coefficients holomorphic at \(z=0\). After removal of a monomial its nonzero roots on a small punctured disk are a finite list of convergent meromorphic Puiseux germs, or there are no such roots. On a sector at least one must satisfy both original equations identically, since discrete sets cannot cover an open set. Dividing the plus equation by the outgoing exponential would equate \(\exp(i(p_0\cdot\omega-k)/z)\) to a meromorphic Puiseux germ. This is impossible.

In either argument it suffices to find simultaneous roots with spatial projection containing a real open subset in a chart. Indeed if there is no dominant common hypersurface, stratify the common analytic zero set locally by complex rank of the projection. There are no open product components. By the holomorphic rank theorem the projection is covered by countably many complex submanifold pieces of dimension at most two, whose intersections with real space are null by analytic identity in local defining charts. The argument also works on restricting the parameter to any open part where the roots are found.

### The limit wall is rotational

Use a fixed large ball in our frames and rescale the estimates of the appendix to that ball. The high-character estimate proved there, on inserting the tilt explicitly, gives for each sign and all \(M\le |m|<n_j/2\) a bound
\[
                 C_1\,\frac{L^{|m|}\delta_j^{|m|}}{|m|!}             \tag{E1}
\]
for the scattered cyclic projection of \(C_j\) in \(H^1\) on a larger ball, with zero extension of the total. Indeed expand only the factor \(\exp(\pm ik_j\delta_j x_1)\) in the plane, leaving the axial factor unchanged. Terms through degree \(|m|-1\) drop out, and the first spatial derivatives of the remainder obey the same bound with enlarged \(L\). Coercivity in the character costs a fixed factor. By taking the trace and projecting also to the individual ordinary weight \(m\), this estimate applies on the free end to that part of the matched scattered field of \(B_j\). In particular its amplitude after the above division obeys (E1) on a fixed small \(z\)-disk including zero and on fixed small complex angle charts, with enlarged constants. One can use Green representation on a still larger sphere: interior estimates there from the trace and the outgoing radial propagation, or the outgoing Dirichlet-to-Neumann bound and the two layer kernels, give this assertion directly. The divided kernels are holomorphic and uniformly bounded there with every fixed source derivative, since the source sphere is fixed and the frequencies stay in a compact positive band. There is no estimate for a low character of \(C_j\) in the interior being presumed.

If \(\delta>0\), the limiting column of \(B\) has the infinite angular estimate (R1) of the first appendix by the identical trace and Hankel calculation there. The proof there shows that almost every angular circle with a fluid section is completely fluid. This forces rotational symmetry of the smooth solid \(B\): a circle with an interior material point and a fluid point would give an open family of such circles, and regular closedness then gives invariance.

If \(\delta=0\), (E1) implies finite angular support of the limiting scattered wave at the end. The axial plane is invariant. To see that \(B\) is again rotational, let \(L_3\) generate rotations. The product of the operators \(L_3-im\) over the finitely many scattered weights annihilates the scattered field on the end, hence throughout the connected fluid. Polynomial interpolation in \(L_3\) gives the individual analytic components on that whole fluid. They rotate locally with their corresponding weights. Use the resulting Laurent polynomial in \(t\) for the two signs, including the plane as the constant contribution. If the rotation vector field is transverse to the wall at some point, over an open set of nearby real fluid points a short arc hits the wall while staying in the fluid before contact. By continuity the Laurent families then have simultaneous roots \(t=e^{i\theta}\) over a real open set. This contradicts the constant-plane exclusion. Tangency everywhere preserves the compact wall by the flow and therefore preserves the solid.

Consequently \(P\) is invariant under all such rotations. Indeed any polynomial vanishing on the marked wall is divisible by \(P\). In a chart with one nonzero partial derivative use the resultant in that coordinate: it vanishes on an open set of the two real remaining coordinates, hence identically. Irreducibility and Gauss's lemma give divisibility, taking real and imaginary parts for complex coefficients. Applying this to rotations of \(P\) gives real scalar multiples by degree. Their compact connected multiplicative group is trivial.

### Local dependence through the regular polynomial wall

We record the analytic dependence used below, since the spatial point in a continuation must not be differentiated as a fixed point on a moving boundary. For coefficients \(Q\) close to \(P\) the selected component is given by a normal graph on \(\partial B\) by the analytic implicit function theorem with parameters. It includes all the selected walls for large \(j\) by smooth convergence. At nearby real parameters (coefficients, direction and frequency), the exterior fields of the selected component have a **joint** real analytic continuation through the wall on a uniform collar, locally in space on the union with the exterior. Thus, on each compact subset of this region, they have holomorphic extensions for parameters sufficiently close to the base ones, including nonreal coefficients. For these extensions the totals vanish at nearby complex points of \(Q=0\) on the continued wall charts. The two signs are extended separately. Directions can be taken in the unit quadric.

Here are details giving the asserted uniformity. Use a compactly supported change of variables from the old wall to its normal graph, by extending the small normal displacements with a smooth cutoff. On a ball with outgoing sphere condition as in the appendix (conjugated for the negative sign), pull the Helmholtz form back to the fixed fluid with zero wall trace. Its coefficients are analytic in the parameters in each fixed finite smooth norm by the analytic graphs and fixed cutoff. The sphere map is analytic locally in frequency in operator norm by the uniform large-order Hankel estimates on complex neighborhoods in the appendix and the absence of real zeros. The incident forcing at the outer sphere is analytic. The base form is invertible: after a positive mass shift and a finite rank trace correction it is coercive in real part by the large-order sign, and its kernel is zero by exterior uniqueness. Compactness of the mass embedding gives Fredholm invertibility. Local inversion by a norm-convergent series now gives holomorphic dependence in \(H^1\). On smaller charts this applies also in every fixed finite spatial Sobolev norm by ordinary local elliptic estimates to the smooth pulled-back equation with zero boundary condition. More explicitly the small complex perturbations remain strongly elliptic and the estimates of each fixed order are locally uniform by absorption of the leading perturbation and lower order induction. Holomorphy in the stronger norm follows from local bounds and the Cauchy formula, or by pairing first with the dense smooth tests. In interior charts kept fixed this already gives joint analyticity by interior analytic estimates for the constant-coefficient Helmholtz equation.

In boundary coordinates use analytic normal charts \(X_Q(u,s)\), two tangential coordinates \(u\), exterior coordinate \(s>0\), analytic in \(Q,u,s\). These charts may be taken to be the original normal coordinates with \(s\) shifted by the graph height. In the pullback one may additionally replace \(u\) by \(u+h\) on a smaller patch, interpolating to the identity by a fixed smooth cutoff in the original chart. This family preserves the reference boundary before the graph map, and depends analytically on the translation \(h\) in each fixed finite smooth norm (the translated part of the chart is analytic). Thus the first \(s\)-derivative at \(s=0\), evaluated at a fixed chart center, depends analytically on \(h\) and the parameters by the same argument and Sobolev embedding. For real parameters this derivative is the actual derivative at the translated tangential point by uniqueness. We have joint analytic Cauchy data with value zero. The analytic Cauchy theorem with parameters for the noncharacteristic equation in \(s\) gives the asserted joint continuation. Agreement on the real fluid side follows by zero Cauchy uniqueness, for example extension by zero of the difference and elliptic uniqueness in physical coordinates. A finite cover gives the collar and the continued identities. This proof also gives convergence on compact fluid sets in the preceding uses of continuity, without any assertion of analytic dependence for \(C_j\).

### Blowing up the tilt and the positive angular weights together

Suppose first \(\delta=0\). Decompose the polynomials as \(P_j=\sum_{\ell=-D}^D P_{j,\ell}\) by weight (in \(w,\bar w,x_3\), with \(\bar w=x_1-i x_2\) in complex coordinates). For any fixed coefficient norm put
\[
       \eta_j=\max\big\{\delta_j,\ \max_{1\le\ell\le D}
                                  \|P_{j,\ell}\|^{1/\ell}\big\}.
\]
Then \(0<\eta_j\to0\). Pass to limits
\[
       \delta_j/\eta_j\to a,\qquad
       \eta_j^{-\ell}P_{j,\ell}\to H_\ell\quad(1\le\ell\le D).
\]
At least one limiting coefficient has norm one or \(a=1\).

Complexify rotations by setting \(e^{i\theta}=\xi\), then use \(t=\eta_j\xi\). On the physical rotation circle the rotated solution as a function of \(x\) solves the problem for the wall \(P_j(R_\theta x)=0\) and the correspondingly pulled-back plane. On inserting \(t\), the coefficient polynomial and the incident phase vector contracted with \(x\) are
\[
 \sum_{\ell=-D}^D (t/\eta_j)^\ell P_{j,\ell}(x),\qquad
 k_j\left[c_j x_3+\frac{\delta_j}{2}
                      \left((t/\eta_j)w+(\eta_j/t)\bar w\right)\right].
\]
For any fixed compact spatial sets in the above exterior and collar, on \(\eta_j\le |t|\le r\) with \(r>0\) sufficiently small these are in the joint parameter neighborhood for all large \(j\). For negative weights this uses the reality of \(P_j\). The dependence extends a little past both boundary circles. On \(|t|=r\) the data converge to
\[
        Q_t=P+\sum_{\ell=1}^D t^\ell H_\ell,\qquad
                  p(t)\cdot x=k(c x_3+a t w/2).                    \tag{E2}
\]
The limiting fields \(W_\pm(t,x)\) are holomorphic through \(t=0\) there. In particular, for each fixed \(m\ge0\), on these spatial sets
\[
      \eta_j^{-m} [U_{B_j,\pm}]_m\ \longrightarrow\
                       [t^m]W_\pm(t,x) .                            \tag{E3}
\]
Square brackets with a subscript mean the ordinary angular projection by real rotations of the spatial point. For this formula enlarge the compact sets by their rotations, using a rotational collar of \(B\). In the collar take the continued fields. The rotated continuation agrees with that for the rotated polynomial, by agreement on the exterior and then identity. Formula (E3) is Laurent coefficient extraction starting at \(|t|=\eta_j\) and moving to \(|t|=r\); it holds in every fixed finite spatial derivative norm on smaller compact sets. On the end it applies also to the divided scattered amplitudes through \(z=0\), by the sphere representation. There is no evaluation of an exterior field at a distant complex-rotated point in this argument.

In fact the germ of the limiting family on the end is entire in \(t\). Its scattered amplitudes for \(m\ge M\) have Taylor coefficients bounded by \(C_1 L^m a^m/m!\) by (E1). The finitely many lower coefficients are holomorphic on a common small disk in \(z\) and angle charts. The entire sum is of exponential type there. If \(a=0\) the amplitudes are polynomials of degree less than \(M\). The incident vector in (E2) has bilinear square \(k^2\), and the opposite signs carry opposite phases, even at complex parameters.

The joint families continue for **all** \(t\) along spatial paths from the end to the collar charts just used. Indeed for any one such path through the exterior and the collar, every sufficiently small \(t\) has continuation along that fixed path by the joint construction. The path lemma in the appendix with parameter plane \(\mathbb C\) supplies joint continuation for all \(t\), since a disk is nonpolar. It agrees for small \(t\) with the constructed family by uniqueness. If \(a=0\), polynomial dependence persists by identity on spatial overlaps or by vanishing of the higher parameter derivatives. Thus the moving common zero exclusions apply also on the collar charts.

If some \(H_\ell\ne0\), it cannot vanish on the entire real marked wall: divisibility by \(P\) and the degree bound would make it a constant multiple of \(P\), impossible for positive weight. Choose \(y\) there with one such nonzero value. The polynomial \(Q_t(y)\) has an isolated zero at \(t=0\). For every real \(x\) in an open neighborhood of \(y\) there is a root in a fixed small parameter disk, by the argument principle. Restrict to \(P(x)\ne0\) so the root is nonzero. All these roots lie on the local complex graph of the deformed wall by shrinking, so both \(W_\pm\) vanish there. This gives exactly the forbidden dominant projection, using the affine-line exclusion for \(a>0\) and the finite-polynomial exclusion for \(a=0\). We conclude
\[
                            H_\ell=0\quad(\ell>0),\qquad a=1.        \tag{E4}
\]

### A high character with a genuine limiting field up to and through the wall

Fix an integer \(m\ge M\) so large that \(m/R_0>\sup_j k_j\), with \(R_0\) a radius strictly housing all solids and the small collars in the centered coordinates. If \(\delta=0\), take on the \(B_j\) side the projection to the cyclic character \(m\bmod n_j\), divided by \(\eta_j^m\), of the plus total. If \(\delta>0\), use the same projection without division. Denote these functions by \(V_j\) on rotational compact subsets of the exterior of \(B\) and its open collar, for large \(j\). They are defined there using the actual fields or their marked continuations. They converge with their first derivatives on every such compact set to a total \(V\) of weight \(m\) on \(B\), with zero trace and a nonzero entire incident field.

In fact, when \(\delta=0\), (E3) and (E4) give for ordinary index \(m\) the true exterior solution with incident
\[
                     e^{ik c x_3}(ik w/2)^m/m! .
\]
The parameter polynomial in (E2) is now fixed, so this follows by linearity and uniqueness, and it holds on the collar by continuation. For the alias terms, the same Laurent estimate on \(|t|=r\) bounds ordinary positive index \(l\) by \(C(\eta_j/r)^l\) **for all** \(l\ge1\) in each of the compact-set norms. Reversing the azimuth parameter gives the identical estimate for negative indices using the conjugate coefficients of the polynomials and the other transverse coordinate of the incident vector. The sum over \(l=m+h n_j,\ h\ne0\), after division by \(\eta_j^m\), tends to zero. When \(\delta>0\), uniform smooth convergence and Riemann sums suffice, giving the ordinary weight \(m\) total at the limiting nonparallel plane. Its incident projection is nonzero by expansion at the axis in the transverse coordinates. In both cases rotation invariance of \(B\) preserves the weight. Nontriviality follows also for the total since a nonzero entire incident field cannot be outgoing everywhere.

On the \(C_j\) side use the identically normalized cyclic projection \(T_j\) of its true total, zero extended on \(C_j\). It vanishes there because of the exact symmetry. The two projected fields agree at the end. On any domain where \(V_j\) has the continued equation and \(T_j\) is in its actual fluid one may transport that agreement along paths from the end in the domain. The following arguments justify the accesses needed without assumptions on any hidden region.

### No protrusion

Consider the nonzero set of \(V\) in \(G_B\). Any component trapped entirely inside the closed housing ball of radius \(R_0\) would support \(V\) as a Dirichlet eigenfunction by truncation at small modulus as in the appendix. The component is rotationally invariant since the rotations give continuous paths in the nonzero set. Its zero extension retains weight \(m\), so in the ball of radius \(R_0\) its Dirichlet energy is at least \(m^2/R_0^2\) times its mass, impossible at \(k^2\). More precisely, what we use is just that **every nonzero point inside radius \(R_0\) can be joined in the nonzero set to a point beyond \(R_0\)**. A component not meeting that open exterior is bounded and the preceding argument applies, including if its closure touches the sphere. No connectivity property of the nonzero set farther out is necessary or assumed.

Let \(E_j\) be the unbounded joint fluid component of \(B_j,C_j\). If \(C_j\) protrudes outside \(\bar B_j\), then \(G_{B_j}\setminus\bar E_j\) has a nonempty open component \(Q_j\) and is in the housing. The true \(B_j\) total vanishes on the boundary of \(Q_j\), by its own wall and agreement on \(E_j\) up to the other wall. Restriction gives a nontrivial Dirichlet eigenfunction as in the appended proof, hence the volume of \(Q_j\) is bounded below by a fixed positive number by Faber–Krahn. Take such a subsequence.

For each fixed \(x\in G_B\) within the housing with \(V(x)\ne0\), choose a compact path as just proved from a point beyond \(R_0\) to \(x\) with \(V\) nonzero throughout. Its rotational saturation has positive distance from \(\bar B\), hence also misses all \(\bar B_j\) for large \(j\). Then \(V_j\) is nonzero all along the path by uniform convergence. Starting at the outer end, the path cannot first hit \(\bar C_j\): until then \(V_j=T_j\) by continuation from the joint free end, and \(T_j\) would be zero at contact. Thus \(x\in E_j\) eventually. Points inside \(B\) are in \(B_j\) eventually, the wall is null, and so is the analytic zero set of \(V\) in \(G_B\). Dominated convergence in the housing gives \(|Q_j|\to0\), impossible.

### No nested sequence

We are left with \(C_j\subset B_j\). The exposed-contact theorem in the appendix gives \(\bar C_j\subset B_j\) since the bodies differ: a contact would be co-oriented and accessible from the exterior of \(B_j\). We need only a single fixed patch of uniform clearance. Choose a point of \(\partial B\) with nonzero normal derivative of the limiting ordinary physical total of \(B\), now for the actual limiting plane, by zero Cauchy uniqueness. On a smaller graph patch a real quadrature has nonzero, fixed-sign derivative in one fixed transverse direction. By the joint continuations proved above the same is true in a fixed open box for the \(B_j\) totals, with their continued zero on the graph. The box may be chosen over a common smaller base with the graph strictly between its upper and lower faces. The entire box, after shrinking, is free of \(\bar C_j\) for large \(j\). Indeed from the exterior move along each segment down through that graph. The first point of \(\bar C_j\), if any, would be strictly below the graph and would give a second zero of that quadrature by continuation from the exterior, contradicting the derivative sign. It is the **unprojected** field that gives this clearance. In a smaller box the projected \(T_j\) therefore agrees with \(V_j\), by continuation from above through this box in the \(C_j\) fluid. The rotated spatial charts for \(V_j\) are available on the whole thin collar by its construction. Choose an open ball \(D_*\) with closure in the box inside \(B\). We have
\[
                         \lim_j\|T_j\|_{L^2(D_*)}=\|V\|_{L^2(D_*)}>0
\]
by analytic uniqueness across the collar.

For any fixed sufficiently small \(s>0\) take the outward parallel enlargement \(B^{s}\) of \(B\), inside radius \(R_0\). It is rotational, smooth and contains \(\bar B_j\) for large \(j\). Its exterior is connected by tubular deformation. Thus near its entire boundary the true projected \(T_j\) equals \(V_j\). On \(B^{s}\) the zero extension of \(T_j\) is in \(H^1\) with character \(m\bmod n_j\). Integration by parts in \(B^{s}\setminus\bar C_j\) and the azimuthal inequality (all indices have modulus at least \(m\) eventually) give
\[
 \left(m^2/R_0^2-k_j^2\right)\int_{B^{s}} |T_j|^2
 \ \le\ \int_{B^{s}} (|\nabla T_j|^2-k_j^2|T_j|^2)
 \ =\ \Re\int_{\partial B^{s}}\bar V_j\,\partial_\nu V_j .
\]
For fixed \(s\) the last expression tends to the corresponding flux of \(V\). It tends to zero as \(s\downarrow0\) since \(V\) is smooth up to \(\partial B\) and zero there. The positive mass on \(D_*\) contradicts this. This completes the proof for arbitrary \(C_j\) under the stated symmetry assumption.

### Appended proofs

The finite angular window proof below supplies the high-character estimate, the angular rigidity at the nonparallel limit, and the indicated exposed comparison result. Its wavevector and path appendices supply the dominant-projection argument and the continuation lemma used above.


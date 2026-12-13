# A point convex support and one algebraic wall patch force a ball, in all degrees

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Write \(C_F\) for the convex scattering support, the intersection of the closed convex hulls of the supports of all compactly supported distribution sources whose outgoing Helmholtz waves have this scattered FF4. Work in dimension three. Suppose some relatively open nonempty portion of the wall lies in the regular real locus of an irreducible complex polynomial surface defined over the reals. There is no degree bound.

If the body is not a ball, **each** real centre \(o\) admits a positive radius \(\epsilon(H,o)\) depending on the geometry only, so that no compact distribution supported in \(B(o,\epsilon(H,o))\) can generate the measured scattered pattern, simultaneously for every \(k>0,d\in S^2\). In particular
\[
                         \inf_{k>0,\ d\in S^2}\operatorname{diam} C_F >0 .
\]
If \(C_F\) is a point, the body is the ball centred there. Conversely for a ball the support is its centre. In that case there is uniqueness against **all** original bodies at the one prescribed plane and frequency. No algebraic patch is imposed on a rival of the ball.

These conclusions are conditional on the stated patch or ball hypotheses. This is not general uniqueness.

## Proof

We include the source arguments below as modules with local notation. The only parts used from Modules I and II are their arbitrary-degree necessary tests and from Module III the quadratic-factorial characterization. Statements in the modules about the range of an individual test are local to that test.

Translate to the trial centre, so the incident plane has the constant prefactor \(p_c=e^{ikd\cdot o}\), \(|p_c|=1\). A smaller open patch avoiding the centre remains available. Suppose first that the body is not a ball. Modules I and II supply the leading-form, lower-weight and rational-square tests of Module IV for any degree. Module III supplies its angular type test. By IV, either there is already the asserted geometric forbidden ball, or we have a real lifted equation
\[
           F(z,r)=r^n+\sum r^p B_{ph}(z)=0,\qquad r^2=z\cdot z,
\]
on the positive lift of a patch. Here each \(B_{ph}\) present is a nonzero homogeneous harmonic of degree \(h\), \(m=\max h\ge1\), \(B_{0m}\ne0,\ B_{pm}=0\) for \(p>0\), and \(p+h\ge m,\ p+2h<n\). The factor in IV is prime on the cone. Indeed pullback to the vector pairs takes it to an irreducible polynomial, and its divisor has irreducible image closure. The order is one by the étale cover and the original smooth patch. In particular the lifted surface is reduced and irreducible, and has a regular point on the positive real patch, shrinking the patch if necessary. The lift of the defining polynomial factors into this factor and its distinct sign reversal. Over the regular locus off the branch set they cannot meet since the pulled back equation is regular there.

Use now the positive geometry-only radius of Module VI, including its growth estimate, for this lift. If there is an equivalent source inside this radius, then \(n=2m+1\), and the exterior scattered wave has single-valued continuation across all real points except possibly the centre. If \(m=1\), \(n=3\), the only lower terms possible are \(a r+b' r^2+L\cdot z\) with \(L\ne0\) real. On writing \(z=r\omega,\ e=-L/|L|\), division by \(r>0\) yields
\[
                e\cdot\omega=(r^2+b'r+a)/|L|.
\]
Module V directly excludes sources in a possibly smaller positive ball independent of the experiment.

For \(m\ge2\) check the analytic input to Modules VII and VIII. Take \(\gamma=n=2m+1\). The estimate in VI uses \(\beta=m/(n-2m)=m\), hence has exactly this \(\gamma=1+2\beta\). With \(H_\ell\) the scattered harmonic polynomials, the null disk norm in that proof obeys
\[
                         N_\ell R^\ell\le \exp(C R^\gamma)
\]
for all sufficiently large \(R\). For \(R=\ell^{1/\gamma}\), the reverse estimate on each compact set gives
\[
                 |H_\ell(z)|\le(C_K/\ell^{1/\gamma})^\ell,\qquad z\in K,\quad\ell\ge1 .
\]
Reflection in the real coordinates gives the same estimate with \(K\) replaced by its conjugate. The continuation from the patch in VI gives both actual equations (2) of the directional estimates on **every** punctured point of this lift. Reality of \(F\) and conjugation before evaluation are essential here. The symbols \(H=B_{0m}\) and \(H_\ell^\sigma\) in those estimates refer to different objects. The remaining hypotheses there are exactly the displayed weight and degree conditions. Module VII forces the polar alternative and Module VIII excludes that alternative. This contradiction requires no further decrease of the source radius. Thus for every centre we have the claimed radius, taking the minimum of the finitely many geometric restrictions actually used.

The true boundary layer provides a compact distributional source, so \(C_F\subset\operatorname{conv}\bar H\). The scattered FF4 is nonzero by Rellich and the plane trace. We recall why \(C_F\ne\varnothing\) and every open neighborhood of it admits an equivalent compact source. This is also the convex support property of Kusiak and Sylvester, *The Scattering Support*, Theorem 5, https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf. The two waves of any two compact convex supporting sets agree outside their union. That exterior is connected in three dimensions, since from any exterior point there is a ray avoiding both sets by strict separation from each and choosing a direction perpendicular to both separating normals. Rellich and continuation apply. Thus the waves glue to a Helmholtz wave outside the intersection. A smooth cutoff zero near the intersection and one off a prescribed neighborhood gives the source by application of the Helmholtz operator with the corresponding sign. An empty intersection would give an entire outgoing wave and hence zero pattern. Iterate for finitely many compact convex sets, using arbitrarily small closed convex neighborhoods of intermediate intersections. This suffices because a prescribed open neighborhood of a finite intersection contains the intersections of all sufficiently small closed enlargements of the sets, by compactness. Equivalently at each induction step first shrink the enlargement of the preceding intersection to make its intersection with the last set lie in the desired open set, then use the two-set argument. The finite intersection property inside the first compact set proves nonemptiness and the same compactness reduces any neighborhood of \(C_F\) to the finite case.

Cover \(\operatorname{conv}\bar H\) by finitely many balls of one quarter their forbidden radii. A diameter below the smallest such quarter radius would place \(C_F\) strictly inside a forbidden ball, giving a contradiction. Finally for a ball of radius \(a\) centred at \(o\), the separated series in III continues to every positive real radius (fixed argument Hankel growth cancels one of the two factorials), and cutoff gives sources in every ball about \(o\). Thus \(C_F=\{o\}\). By III any rival must be a ball centred there with radius determined by \(L_o=(ka)^2/4\). This completes the proof.

## Included proofs

Module numbers in this document are separate from equation labels in each proof. The final two modules have identical directional appendices, included once at the end. References to earlier independent checks in the source proofs do not replace arguments.



## Module I

# Nonisotropic algebraic ends and a frequency-independent size obstruction for equivalent sources

## Statement

Let one open patch of the actual complete smooth wall of an original three-dimensional CB obstacle \(A\) lie in the smooth real locus of an irreducible complex affine algebraic hypersurface \(X=\{P=0\}\) defined over the reals. Write \(P_m\) for its highest homogeneous part and \(Q(z)=z_1^2+z_2^2+z_3^2\). Assume that the projective closure of \(X\) has some point at infinity with \(Q(Z)\ne0\). Equivalently \(P_m\) is not a nonzero scalar multiple of a power of \(Q\). There is no smoothness or transverse-intersection requirement at infinity.

For every compact \(L\subset\mathbb R^3\) with \(\mathcal H^1(L)=0\) there is an \(\epsilon>0\) depending only on \(L\) and the reference geometry such that **no compactly supported distribution in the \(\epsilon\)-neighborhood of \(L\)** can generate the complete far field of \(A\), simultaneously for all prescribed \(k>0,\ d\in S^2\), with the incident coefficient-one plane \(e^{ikd\cdot x}\). Consequently there exists \(b_A>0\), independent of both frequency and direction, such that the diameter of the measured convex scattering support \(C_F\) is at least \(b_A\). The remaining wall may be nonalgebraic; all original connectivity conditions and arbitrary topology are retained. The conclusion also constrains the full wall carrier of any true competing body.

The project’s prior zero-\(\mathcal H^1\) incidence lemma (algebraic-wall-source-size.md) used an odd loop near a transverse intersection with the absolute conic. Here a meromorphic end with a nonisotropic projective direction forces a different obstruction. Root signs are allowed to be nonuniform across the source, and no physical field is replaced by its value on a different sheet.

## Proof

Use \(\Phi^+(x)=e^{ik|x|}/(4\pi|x|)\). The empty \(L\) case is immediate. In \(M=X_{\rm reg}\) delete the compact-parameter incidence locus
\[
 Z_L=\{z\in M:\ (z-y)\cdot(z-y)=0\ \hbox{for some }y\in L\}.
\]
It is closed in \(M\) and has vanishing \(\mathcal H^3\). Here are the details used from the previous incidence lemma. The full relation with real \(y\) is semialgebraic. For fixed \(y\) its fiber in \(M\) has complex dimension at most one: otherwise irreducibility would give \(Q(z-y)\equiv0\) on \(X\), impossible on a real surface patch. Stratify the relation semialgebraically into charts of constant projection rank to \(y\). On each such chart at most two real coordinates parameterize the fibers. The coordinate transformation on a relatively compact patch and the local inverse coordinates on the \(y\)-image are Lipschitz on a countable cover. A zero-\(\mathcal H^1\) set of base points times a bounded box of fiber dimension at most two has zero \(\mathcal H^3\): cover by base balls with summably small sum of radii and subdivide the box at the respective scales. Projecting to \(z\) preserves this nullity. The connected complex manifold \(M\) (irreducibility) remains path connected after deletion: within a coordinate ball, directions from any point off a closed zero-\(\mathcal H^3\) set to that set have three-dimensional spherical measure zero, by radial projection on countably many annuli. Connect two points by a broken line through a generic third point, then use chains of such balls.

At a chosen nonisotropic projective point of \(\bar X\) at infinity there exists a nonconstant algebraic curve germ approaching it through the affine regular locus. One construction is to intersect with a general projective hyperplane through the point. The finitely many curve components of the hyperplane-at-infinity section and of the projective singular locus can all be avoided as contained components by choosing a general hyperplane through that point. A hypersurface section through the point has an incident curve component there by dimension, no such component is confined to infinity or the singular locus; use one local branch and its normalized Puiseux parameter. Equivalently use algebraic curve selection in the dense smooth affine locus. In a projective chart its affine coordinates \(z=z(t)\) are meromorphic for \(0<|t|\ll1\); each is \(O(t^{-m_0})\) where \(m_0\ge1\) and \(t^{m_0}z(t)\to v\ne0,\ v\cdot v\ne0\). Choose the meromorphic square root \(r(t)=\sqrt{Q(z(t))}\) near the puncture by factoring out \(t^{-2m_0}\) and taking the holomorphic root of a unit. Then \(r(t)\) has a pole of order \(m_0\), \(w(t)=z(t)/r(t)\) is holomorphic and bounded up to zero and \(w\cdot w=1\).

For all \(y\) in a fixed bounded neighborhood of \(L\),
\[
 Q(z(t)-y)=r(t)^2[1-2w(t)\cdot y/r(t)+Q(y)/r(t)^2].
\]
On a small punctured disk the bracket lies uniformly near one. The natural root there is \(R_y(t)=r(t)-w(t)\cdot y+O(1/r(t))\), with \(R_y-r\) holomorphic to zero in \(t\), smoothly (indeed holomorphically locally) in bounded \(y\), and \(R_y^{-1}=r^{-1}(1+O(1/r))\). The whole end is free of the incidence \(Z_L\).

Choose a real smooth patch point \(x_*\) off \(L\), a small wall chart disjoint from \(L\), and a path in \(M\setminus Z_L\) from \(x_*\) to one point \(z(t_*)\) on the end. The true exterior side at \(x_*\) can also be joined to the far exterior through \(G_A\setminus L\); removing a closed zero-\(\mathcal H^2\) set from a connected open three-dimensional space preserves path connectivity by the same broken-line argument. Compact portions of these paths and the starting chart have positive real or incidence clearance. Hence one \(\epsilon>0\) can be chosen so all the continuations remain valid for all sources supported in the indicated neighborhood of \(L\); shrink it also for the uniform end expansion. This choice is independent of \(k,d\).

Suppose \(\sigma\) is such an equivalent compact distribution. Its outgoing potential agrees with the physical scattered wave on the exterior part of the initial chart by Rellich and the real path. Thus \(p+\Phi^+*\sigma\) vanishes on the open real wall patch there. Holomorphic restriction makes it zero as a germ on \(M\), because the real smooth algebraic patch is maximally totally real. Continue this germ along the chosen path by transporting all the characteristic square roots in the kernel. This applies to compact distributions of any finite order: locally away from the incidence one chooses analytic roots in \(z\) smooth in all real \(y\) near the support. Compactness of the path and the source permits finitely many such continuations and smooth cutoffs. Once at the end, the transported root at each \(y\) is either \(R_y\) or \(-R_y\). The sign is locally constant in \(y\); the two closed subsets of the compact support with opposite signs are disjoint compact sets, so a smooth partition supported near them is available. Both signs extend without monodromy in the small punctured \(t\)-disk, by the displayed meromorphic formulas. The continued vanishing identity there therefore reads
\[
 e^{ikd\cdot z(t)}+ r(t)^{-1} A_+(t)e^{ik r(t)}
                      +r(t)^{-1} A_-(t)e^{-ik r(t)}=0.                 \tag{1}
\]
Here \(A_\pm\) are holomorphic at zero: factor \(e^{\pm ikr}\) and \(1/r\) from the source kernels, including the sign of the denominator, and pair the remaining holomorphic functions of \(t\), smooth in \(y\) with locally uniform derivative bounds of every needed order, with the two source distributions. The exact factors \(4\pi\) are absorbed in \(A_\pm\). This argument allows one source part to be empty.

For any finite list of meromorphic phases at the puncture, exponentials of their distinct principal parts are linearly independent over the field of meromorphic scalar germs at zero. For a proof, on a ray of generic argument the real part of the leading polar coefficient of *each pairwise difference* times the corresponding power of the ray direction is nonzero. On that ray the real parts are strictly ordered near zero, each strict gap growing as a positive power of \(1/|t|\). Among nonzero meromorphic coefficients the largest exponential cannot cancel: its ratios with the smaller exponentials dominate every such quotient of meromorphic coefficients, which has at most power growth. Collect equal principal parts first, absorbing exponentials of holomorphic remainders in the coefficients. In (1) the grouped coefficient of the incident phase is nonzero at the puncture after this absorption, because the incident coefficient is one and each other coefficient carries \(1/r\), which vanishes there. The independence gives a contradiction. Nothing relies on the closure of one sign branch or on axial incidence.

For the diameter conclusion, \(C_F\) is a nonempty compact subset of \(K_A=\operatorname{conv}\bar A\); every neighborhood of \(C_F\) contains a compact smooth volume source with these data (Kusiak--Sylvester; an exterior continuation and cutoff proof is given in exact-convex-source-faces-nonanalytic-wall.md). For each \(c\in K_A\) use \(L=\{c\}\) to produce a forbidden source ball \(B(c,\epsilon_c)\) for all \(k,d\). Select a finite cover of \(K_A\) by \(B(c_i,\epsilon_i/4)\). If \(\operatorname{diam}C_F<\min_i\epsilon_i/4\), choose a point of \(C_F\), one of those smaller balls containing it, and deduce that \(C_F\) has a neighborhood inside the corresponding forbidden ball. The resulting exact compact source is impossible. The equivalence concerning \(P_m\) follows because the infinity section is \(P_m(Z)=0\) in the projective plane, and \(Q\) is irreducible over \(\mathbb C\) in three variables. A nonzero positive-degree homogeneous polynomial whose projective zero set lies in that conic must be a scalar power of it, by irreducible factorization and the dimension of each plane-curve component.


## Module II

# A single-point convex scattering support for a wall with an algebraic patch of degree at most five

## Statement (only the arbitrary degree tests used and proved here)

Let \(A\) be an original three-dimensional CB sound-soft obstacle. Every experiment keeps its prescribed \(k>0\), unit direction \(d\), coefficient-one plane \(p=e^{ikd\cdot x}\), and complete complex far field \(F\). Suppose an open real wall patch lies in the regular locus of an irreducible complex algebraic hypersurface defined over the reals. The defining polynomial has degree \(m\).

For arbitrary \(m\) there are two necessary algebraic conditions at a possible point \(c\). Translate \(c\) to zero and put \(Q=z\cdot z\), with bilinear dot. Write \(X=\{P=0\}\). After scalar normalization the leading form must be \(Q^\ell\), \(m=2\ell\). In the Fischer decomposition
\[
       P=Q^\ell+\sum_{2j+h<2\ell}Q^j H_{j,h}(z)
\]
into homogeneous harmonic \(H_{j,h}\) of degree \(h\), **each nonzero summand must have \(j+h<\ell\)**. Also \(Q|_X\) must be a square in the rational function field \(\mathbb C(X)\). Failure of either condition, including nonradial leading form, forbids **every equivalent compact distribution supported in a fixed ball about \(c\)** for every \(k,d\); the source need not be a finite multipole.

## Proof

The exact convex source support is contained in \(\operatorname{conv}\bar A\), is nonempty, and each open neighborhood of it contains a smooth compactly supported source of the measured scattered far field. We use the Kusiak–Sylvester convex scattering support theorem (The Scattering Support, Theorem 5, https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf), also derived for the present convention in exact-convex-source-faces-nonanalytic-wall.md. The nonisotropic-end theorem in nonisotropic-algebraic-ends-source-obstruction.md, independently checked in run 20261129T064535Z_e24c1c13c36e, forbids a source ball about every \(c\) when the leading form is not a scalar power of \(Q\). Translation preserves the leading form. Assume below it is \(Q^\ell\) and use coordinates centered at the trial \(c\). The translated incident plane has an extra constant phase of unit modulus, harmless in every argument. The homogeneous Fischer decomposition is unique (Axler–Ramey, Corollary 1.8, https://www.axler.net/HarmonicPolynomials.pdf, followed by complexification). In particular a nonzero homogeneous harmonic polynomial does not vanish identically on the irreducible conic \(Q=0\); by the Nullstellensatz vanishing would give divisibility by \(Q\), contrary to that decomposition.

**A branch of the wall at the isotropic conic.** Work near a generic point \([v]\) of the conic at infinity in \(\mathbb P^3\). In an affine projective chart normalize one coordinate of \(Z\in\mathbb C^3\) to one and let \(t\) be the homogenizing coordinate. Near \(v\) take \(u=Q(Z)\) and a linear tangential coordinate \(s\) along the conic as holomorphic coordinates of the \(Z\)-plane, with \(s\) nonconstant on the conic. Fix \(s=s(v)\); then \(Z=Z(u)\), \(Z(0)=v\). The plane section near infinity is
\[
               f(u,t)=t^{2\ell}P(Z(u)/t)=0,\qquad f(u,0)=u^\ell.
\]
For generic \(s(v)\) none of its branches lies in the affine singular locus. Indeed that locus has complex dimension at most one, its closure has only finitely many curve components, and each component either lies in one level of \(s\) or meets each level in finitely many points in this chart. The conic contains infinitely many nonexceptional values. Weierstrass preparation and the convergent Puiseux theorem factor \(f\) as a holomorphic unit, equal to one at the origin, times the product \(\prod_{i=1}^{\ell}(u-u_i(t))\), with multiplicities after a finite root substitution in \(t\). Each \(u_i\) tends to zero. If all of them are \(o(t)\) (including identically zero branches), then for each fixed \(\lambda\in\mathbb C\)
\[
                      t^{-\ell}f(\lambda t,t)\longrightarrow\lambda^\ell.
\]
On the other hand the exact left side is
\[
       \lambda^\ell+\sum_{2j+h<2\ell}
             t^{\ell-j-h}\lambda^j H_{j,h}(Z(\lambda t)).
\]
If the largest weight \(S=j+h\) of the nonleading terms exceeds \(\ell\), multiply by \(t^{S-\ell}\) and send \(t\to0\). The limit \(\sum_{j+h=S}\lambda^j H_{j,h}(v)\) cannot vanish identically in \(\lambda\) at a generic \(v\); distinct \(j\)'s give distinct powers and any nonzero listed harmonic is nonzero at a generic conic point. If \(S=\ell\), the same polynomial alters the predicted limit. Thus an offending weight produces, at every such generic \(v\), a regular affine end with \(u(t)\sim a t^\alpha\), \(a\ne0,\ 0<\alpha\le1\). Here and below the finite Puiseux reparametrization is understood.

On the end \(z(t)=Z(u(t))/t\), the Hermitian Euclidean norm satisfies \(|z|\asymp1/|t|\), and
\[
       |Q(z)|\asymp |t|^{-2+\alpha},\qquad
       |Q(z)|\gtrsim |z|,\qquad |Q(z)|=o(|z|^2).
\]
The leading moduli are bounded above and below uniformly in the argument of the Puiseux parameter near zero. For \(y\) in a fixed sufficiently small ball about zero, \(Q_y(z)=Q(z)-2y\cdot z+Q(y)\) is comparable in modulus to \(Q(z)\). This follows by taking the ball small compared with the positive lower bound for \(|Q(z)|/|z|\). Every determination of its square root then has size \(o(|z|)\) uniformly in \(y\) and has size bounded below by a constant times \(\sqrt{|z|}\).

Choose two such generic projective points \(v\) for which the two real lines orthogonal to \(\operatorname{span}_\mathbb R(\Re v,\Im v)\) are distinct. This is possible since an isotropic projective point specifies an oriented real two-plane (orthogonal real and imaginary parts of equal norm); a fixed unoriented two-plane gives only two projective points. At least one of the two choices has \(d\cdot v\ne0\) for any given real \(d\in S^2\). On its end take a ray of the Puiseux parameter for which \(-\Im(d\cdot z(t))\ge c_d |z(t)|\) for a positive \(c_d\) near zero: the first term is \(d\cdot v/t\), and all directions of the principal phase can be attained. The incident plane has modulus at least \(\exp(kc_d|z|)\) there.

To connect this calculation to the physical boundary, choose a regular real patch point \(x_*\ne0\). The manifold \(M=X_{\rm reg}\setminus\{Q=0\}\) is path connected: deleting a proper complex algebraic subset from the smooth locus of an irreducible variety leaves a connected smooth complex variety, also path connected in its complex topology. One can equivalently connect paths off that subset by its real codimension at least two. Each of the two ends can be reached from \(x_*\) by a compact path in \(M\). Also a fluid point adjacent to \(x_*\) can be joined to the far exterior within the original connected exterior with the single point \(0\) removed. Choose a source radius \(\epsilon>0\) so small that the real path, initial chart, both complex paths, and both punctured ends have clearance from the source and its characteristic cones as applicable. Compactness gives clearance on the paths and the explicit end estimates give clearance on the whole ends. These choices precede \(k,d\). A compact distribution \(\sigma\) in this ball with the physical scattered far field gives \(p+\Phi^+*\sigma=0\) on the real patch by Rellich, real continuation and the boundary condition. Here \(\Phi^+=e^{ikr}/(4\pi r)\). Its holomorphic germ on \(X\) vanishes by maximal total reality. Transport roots jointly on the chosen paths, and then on a circle and radial segment of the punctured end as necessary to reach the selected ray. On any continuation through these paths square roots vary smoothly in the source variables. All derivatives through the finite order of \(\sigma\) of the continued kernel on this ray are bounded by a polynomial in \(|z|\) times \(\exp(o(k|z|))\), for each fixed \(k\): differentiating \(Q_y\) costs at most \(O(1+|z|)\), division by its square root is controlled, and \(|\exp(\pm ik\sqrt{Q_y})|\le \exp(k|\sqrt{Q_y}|)\). Use a fixed smooth cutoff equal to one near the support. The incident growth contradicts the continued zero identity. This proves the weight requirement with a \(k,d\)-independent forbidden ball, without any requirement on source strength or order.

**Parity.** If \(Q\) is not a square in \(\mathbb C(X)\), the cover of \(M\) with coordinate \(r\) given by \(r^2=Q\) is irreducible by the generic-fiber quadratic and is smooth étale of degree two. Indeed its coordinate algebra on each affine open of \(M\) embeds in the quadratic function-field extension by monic division. The irreducible smooth cover is connected and path connected in the complex topology. A based loop in \(M\) therefore interchanges the two roots at \(x_*\), by projecting a path between its two lifts. For all \(y\) in a sufficiently small ball about zero the loop of \(Q_y\) has the same odd winding by homotopy through that ball with uniform clearance. The real fluid connector above can again be kept clear. The zero wall germ would return with the reverse square root for the **entire source**. Write \(\Phi^-=e^{-ikr}/(4\pi r)\) at the real chart. The two returned total fields are \(p+\Phi^+*\sigma\) and \(p-\Phi^-*\sigma\). Their sum is \(2p+(\Phi^+-\Phi^-)*\sigma\), an entire one-plane Herglotz field with a smooth angular density added to the plane. Indeed \(\Phi^+-\Phi^-=i\sin(kr)/(2\pi r)\), a constant times the sphere integral of plane waves, and the Fourier transform of a compact distribution is smooth on the real frequency sphere. Its vanishing on the same open real patch is impossible by the smooth-density one-atom trace lemma proved in physical-root-parity.md (the corresponding algebraic-patch assertion also follows from algebraic-wall-atomic-reflections.md). Thus a radius depending only on the loop and geometry is forbidden for all \(k,d\).




## Module III

# Proposition 224. The ball is characterized among all original walls by finite centered quadratic-factorial angular type

## Statement

Center the single measured FF4 at any real point \(c\), meaning use coordinates \(x=c+y\) and incident normalization \(p(c)^{-1}\). Let \(f_\ell\) be the degree-\(\ell\) spherical harmonic projection of the resulting pattern, and set
\[
 L_c=\limsup_{\ell\to\infty}
          \big((\ell!)^2\|f_\ell\|_{L^\infty(S^2)}\big)^{1/\ell}.
\]
For every original body, \(L_c<\infty\) if and only if that body is a ball centered at \(c\). For that ball of radius \(a\), \(L_c=(ka)^2/4\). Thus this condition, if satisfied by the data, identifies the entire original body against arbitrary smooth competitors. A general physical match is not known to satisfy it at any center.

## Proof

Translate and normalize to \(c=0\). Suppose \(L_c<\infty\), so \(\|f_\ell\|_\infty\le M B^\ell/(\ell!)^2\) for some finite \(M,B>0\). Write \(\mathcal Q=\{n\in\mathbb C^3:n\cdot n=1\}\). Using the genuine outgoing Hankel series, the radial/angular representation of the total and its reflected conjugate on \(\mathbb C^*\times\mathcal Q\) is
\[
 V_+(r,n)=e^{ikr d\cdot n}+\frac{e^{ikr}}{r}A_+(1/r,n),\qquad
 V_-(r,n)=e^{-ikr d\cdot n}+\frac{e^{-ikr}}{r}A_-(1/r,n).
\]
Here \(A_-(z,n)=\overline{A_+(\bar z,\bar n)}\) and
\[
 A_+(z,n)=\frac1{4\pi}\sum_{\ell\ge0} f_\ell(n)
 \sum_{j=0}^{\ell}\frac{(\ell+j)!}{(\ell-j)!\,j!}
                     \left(\frac{iz}{2k}\right)^j .
\]
Both sums are holomorphic on the entire inverse radial plane times \(\mathcal Q\). In fact for \(E=1+|n|\), with constants depending on \(M,B,k\), both functions satisfy
\[
 \log^+|A_\pm(z,n)|\le C(1+\sqrt E+E|z|).
 \tag{224.1}
\]
The sphere reproducing kernel gives \(|f_\ell(n)|\le(2\ell+1)(C E)^\ell\|f_\ell\|_\infty\). The inner Hankel polynomial is bounded by \((1+\ell |z|/k)^\ell\), since its absolute coefficients are bounded by \(\binom{\ell}{j}(\ell/k)^j\). Split the resulting bound using \((1+s)^\ell\le 2^\ell(1+s^\ell)\). The first series grows at most as \(\exp(C\sqrt E)\) by \((2\ell)!/(\ell!)^2\le4^\ell\); for the second use \(\ell^\ell/\ell!\le e^\ell\) and sum an exponential in \(E|z|\). Constants absorb the factors polynomial in \(\ell\). For real \(r>0,n\in S^2\) the expansion agrees with the true outgoing solution in the remote exterior, hence on the complete own exterior with at most the center deleted, by connectedness and unique continuation. Thus \(V_+\) and \(V_-\) vanish on every true real wall patch away from the center. Both signed fields have been retained.

Fix an affine complex null ruling \(n(t)=b+t v\) of \(\mathcal Q\), with \(v\cdot v=b\cdot v=0,\ b\cdot b=1\), and \(\alpha=d\cdot v\ne0\). Shift its affine parameter so \(d\cdot n(t)-1=\alpha t\). At any simultaneous root \(r\ne0\) of the two fields put \(g=\alpha t r\). The exact equations \(e^{\pm i k g}=-A_\pm(1/r,n(t))/r\) give
\[
 k|\Im g|+\log|r|
       \le C_0(1+\sqrt{1+|t|}+(1+|t|)/|r|).
 \tag{224.2}
\]
Here the constant can depend on the fixed line. Also \(|r|\) at any simultaneous root is bounded on every compact \(t\)-disk, since \(r^2=A_+(1/r,n(t))A_-(1/r,n(t))\) there. In particular a fiber cannot be an entire radial component.

There is a fixed \(K>0\) for this line such that for \(T\ge1,\ |t|\le T\), the common-root values \(g\) miss the two imaginary rays \(i[KT,\infty)\) and \(-i[KT,\infty)\). Indeed on either ray \(|r|\ge K/|\alpha|\). Take \(K>|\alpha|\) first. The right side of (224.2) is then at most \(C_0(1+\sqrt{1+T}+(1+T)|\alpha|/K)\), and it is smaller than \(kKT\) for all \(T\ge1\) once \(K\) is increased.

Take any positive-dimensional irreducible component \(Y\) of the simultaneous zero set in \(\mathbb C_t\times\mathbb C^*_r\). These curves are closed in this space, since they are components of the common zero set of two holomorphic functions. No such component is vertical. The holomorphic disk map
\[
 \Phi(w)=\frac{w}{1+\sqrt{1+w^2}},\qquad \Phi(0)=0,\quad\Phi'(0)=1/2
\]
uses the square root positive at zero on the plane slit along \(i[1,\infty)\) and \(-i[1,\infty)\). Its modulus is less than one there, as follows also from \(|\Phi(w)|^2=|(\sqrt{1+w^2}-1)/(\sqrt{1+w^2}+1)|\). On \(Y\) over \(|t|\le T\), apply the maximum principle to \(\Phi(g/(KT))/t\), with the removable value at \(t=0\). It has modulus at most \(1/T\) at \(|t|=T\), and tends to zero at every missing radial end \(r\to0\), uniformly even as \(t\to0\), by the factor \(g/t=\alpha r\). No end with \(|r|\to\infty\) exists over this compact disk. Thus its modulus is at most \(1/T\) throughout. For clarity, a value exceeding \(1/T\) would give a positive interior maximum on the curve by compactness away from \(r=0\) and \(|t|=T\). The maximum principle on a local normalized branch and analytic continuation give a constant on the corresponding connected part. Such a superlevel component cannot be a compact complex curve in this affine space, since its nonconstant projection \(t\) has no interior modulus maximum. This also handles ramification. At each fixed point of \(Y\), let \(T\to\infty\); the expansion of \(\Phi\) at zero gives
\[
                      |\alpha r|\le 2K .
 \tag{224.3}
\]

This uniform bound holds on the whole component with no radial-valence assumption. Set \(m(t)=\sup\{|r|:(t,r)\in Y\}\), taking zero at empty fibers. Positive suprema are attained, and \(m\) is upper semicontinuous: a sequence of near-maximizing radii with positive limiting modulus has a nonzero convergent subsequence by (224.3) and closedness of \(Y\). The function is subharmonic. At a positive maximum in a fiber, a local normalized branch is finite over a small \(t\)-disk and can be parametrized by \(t=t_0+w^j\). The submean inequality for its \(|r(w)|\), then averaging the upper bound \(m(t_0+w^j)\), gives the submean inequality for \(m\) at \(t_0\). At a zero of \(m\) this inequality follows from nonnegativity. The bounded-above subharmonic function on the entire plane is constant. Its positive value is attained at a point of \(Y\); hence \(|r|\) attains its global maximum there and the holomorphic \(r\) is constant on the irreducible curve. Every carried common-root curve on the chosen ruling is therefore horizontal.

We transfer this statement to a real original wall without any assumption that the wall itself is analytic. At a wall point \(x_0=r_0n_0\) with \(r_0>0\), with nonradial tangent plane in the sense that the radial projection has rank two, and with \(n_0\ne\pm d\), a real open angular patch has a smooth positive radial root near \(r_0\). In a small complex radial disk about \(r_0\) take Weierstrass polynomials for both fields over a complex angular bidisk. Neither radial function vanishes identically; the same follows directly from their form at \(1/r=0\). Their resultant vanishes on a relatively open totally real angular patch and hence identically. A local common analytic hypersurface through \((n_0,r_0)\) follows: the monic polynomials have a common irreducible factor over the field of meromorphic angular germs, and a common monic holomorphic factor by Weierstrass factorization (equivalently the factoriality of the convergent power-series ring). The disk may be taken to contain only \(r_0\) as a root at the base point. This hypersurface is locally finite and surjective over the angular bidisk. Its restriction to either angular ruling through the point contains a nonvertical curve through that point; the global simultaneous zero set on the ruling contains this germ in a curve of the kind just proved horizontal.

Both transverse complex ruling directions at \(n_0\) have nonzero pairing with \(d\): up to scalars they are \(e_1\pm i e_2\) for a real orthonormal tangent frame, and \(n_0\ne\pm d\). Along a short arc of the first ruling the common hypersurface thus contains the constant radius \(r_0\). Through each point of that arc use the second ruling, whose pairing remains nonzero on a smaller arc. Its common curve also has radius \(r_0\). Consequently \(V_+(r_0,n)=0\) for \(n\) in a complex angular open set, and on all of \(\mathcal Q\) by analytic continuation. One may equivalently use local coordinates given by the two rulings and apply the one-variable identity theorem successively in these coordinates.

The transverse wall points used above are dense. The incident axis and center have no relative interior in a smooth wall. If the radial vector were tangent throughout any other open patch, its real integral curves would put a radial segment in the wall; the radial analytic total would then vanish on a whole positive ray, contrary to the unit plane plus \(O(1/r)\) there. Fix any one real direction. Its radial total is nonzero at sufficiently large real radii and has discrete positive zeros. By density, the continuous radial image of the whole connected wall lies in that discrete set together with its possible accumulation at zero. Its image is connected and must therefore be a single positive radius. A compact embedded surface of the same dimension contained in this sphere is open and closed in it, hence is the entire sphere. The bounded material with this complete one-sided boundary is its interior ball.

Finally, for a centered ball of radius \(a\) separation on the sphere gives a degree-\(\ell\) FF4 proportional, in modulus, to \((2\ell+1)|j_\ell(ka)/h_\ell^{(1)}(ka)|\), with the same nonzero proportionality constant for all degrees and the zonal polynomial normalized to have supremum one. The fixed-argument asymptotics are \(j_\ell(z)=z^\ell/(2\ell+1)!!\,(1+O_z(1/\ell))\) and \(h_\ell^{(1)}(z)=-i(2\ell-1)!!/z^{\ell+1}\,(1+O_z(1/\ell))\). The power series for \(j_\ell\) gives the first estimate; the recurrence for spherical Neumann functions, or their power series of negative half-integer order, gives the second. Substitution and \(\lim_\ell\binom{2\ell}{\ell}^{1/\ell}=4\) yield \(L_c=(ka)^2/4\). This includes the high-degree nonvanishing needed to distinguish any two radii.


## Module IV

# Bounded radial branches at infinity and an algebraic normal form at an isolated source

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the one prescribed experiment at \(k>0,d\in S^2\). In coordinates centred at \(o\), suppose an open real wall patch lies on the regular real locus of an irreducible polynomial \(P(z)\) over \(\mathbb C\) with real coefficients. Put \(Q=z\cdot z\) bilinear and lift by \(r^2=Q\), with the positive real root on the patch off the centre. In the coordinate ring of this lift write polynomials uniquely as
\[
        F(z,r)=\sum_{p,h\ge0} r^p H_{ph}(z)
\]
with homogeneous harmonic \(H_{ph}\) of degree \(h\); only nonzero coefficients are counted. This is the Fischer decomposition after separating even and odd powers of \(r\).

Except in the following cases, a ball about \(o\) of positive radius, uniform over **all** the experiments \(k,d\), contains no compact distribution representing the outgoing scattered FF4 of the body:
* the body is a ball centred at \(o\);
* the degree is \(2n\), and there is a real equation \(F(z,r)=0\) of the lifted patch, away from the vertex, with \(F\) having leading term \(r^n\), and every other term satisfying \(p+2h<n\). Up to a nonzero scalar \(P=F(z,r)F(z,-r)\) reduced by \(r^2=Q\). In addition with \(m=\max h\), one has
\[
     m\ge1,\qquad H_{0m}\ne0,\qquad
     H_{pm}=0\ (p>0),\qquad p+h\ge m\ \hbox{on every term}.              \tag{A}
\]
In particular \(2m<n\). The equation is taken on a nonempty open subpatch if necessary.

This places restrictions on walls compatible with an isolated continuation centre and even with sources in arbitrarily small balls when frequency and direction vary. The second alternative is a necessary form, not a realization statement. In degree six it reduces to
\[
               r^3-c r^2+b r-B e\cdot z=0,\qquad B>0,\quad |e|=1.
\]
No claim of original general uniqueness follows here.

## Proof

We use two previous results as lemmas. Their hypotheses and the precise conclusions used here are as follows.

1. The weighted-degree and parity restrictions of “A single-point convex scattering support for a wall with an algebraic patch of degree at most five” (point-core-algebraic-wall-degree-five.md, independent review 20261129T065427Z_02fdc08368b5) apply in **arbitrary** degree. Under exactly the actual wall-patch and original data hypotheses above, failure of any of the following gives a forbidden ball about the trial centre independent of \(k,d\). The leading form must be, after scaling, \(Q^n\) in degree \(2n\). In the lower Fischer terms \(Q^j H_h(z)\) one must have \(j+h<n\). Finally \(Q\) must be a square in the rational function field of \(P=0\).
2. The centred angular criterion (centred quadratic factorial type, Proposition 224, independent review 20261210T194748Z_486c0c48fb06): if the centred degree-\(\ell\) harmonic of the one physical FF4, divided by the incident phase at the centre, has sup norm at most \(C^{\ell+1}/(\ell!)^2\) for some finite \(C\), the body is a round ball centred there. This uses only the original smooth class.

We prove the remaining steps, in particular (A).

### The equation on the positive lift

Assume the three necessary tests of lemma 1. On the cone \(r^2=Q(z)\) use the matrix
\[
 X=\begin{pmatrix}r+z_3&z_1-i z_2\\z_1+i z_2&r-z_3\end{pmatrix}=u v^t
\]
with \(u,v\in\mathbb C^2\). Off zero this is a locally trivial \(\mathbb C^*\)-bundle from pairs with both vectors nonzero to rank-one matrices: choose any nonzero entry to fix a factorization. The fibres scale by \((u,v)\mapsto(su,s^{-1}v)\). Real \(z,r\) correspond to Hermitian \(X\), with involution \((u,v)\mapsto(\bar v,\bar u)\).

On the nonempty open subset \(Q\ne0\) of \(P=0\) the cover with \(r^2=Q\) splits generically into two irreducible components by the square condition. Both have multiplicity one, since at a smooth point off \(Q=0\) the cover is étale. Neither \(P=0\) nor either component is supported in the branch set. There are no further divisorial components: the finite map to \(z\) has dimension at most one over \(P=Q=0\). Here \(P\) is not proportional to \(Q\), since there is a real wall patch. Lifting further to the pairs of vectors preserves irreducibility on each component by local triviality and irreducibility of the fibre. The omitted vector axes have complex codimension two. Consequently the polynomial \(P(z(uv^t))\) in four variables has exactly two distinct irreducible factors to power one, up to constants. The positive lifted wall patch determines one factor, say \(f\), after restricting off any exceptional locus. Its divisor is preserved by the Hermitian involution, by maximal total reality of the smooth real patch downstairs and the entire fibres above. The two factors are exchanged by the linear lift of \(X\mapsto-\operatorname{adj}X\), that is \(r\mapsto-r\) with \(z\) fixed. Indeed the latter sends \(uv^t\) to \(-(Jv)(Ju)^t\) for the standard two-dimensional skew matrix \(J\).

Scaling the fibre preserves the divisor of \(f\), hence multiplies \(f\) by a scalar depending on \(s\), so every monomial has the same degree difference in \(u,v\). The Hermitian involution reverses this difference and preserves the factor up to a scalar, so the difference is zero. It follows by pairing individual variables in each monomial that \(f\) is a polynomial in entries of \(X\), and thus gives \(F(z,r)\) on the cone. This representation is injective at the level of the cone's coordinate ring by surjectivity onto the rank-one cone. The two factors have the same ordinary top degree in \(u,v\), namely \(2n\), since the product has top degree \(4n\). Their leading forms multiply to a constant times \(r^{2n}\). Here \(r=(u_1v_1+u_2v_2)/2\) is irreducible by bilinear rank two. Thus scale the selected factor to have leading form \(r^n\). The Hermitian involution fixes the normalized factor, so it is real in \(r,z\) by uniqueness of the Fischer presentation. These arguments give the claimed factorization of \(P\), and \(F\) is not divisible by \(r\) since its factor in the four variables cannot equal \(r\).

Give \(r\) weight 1 and \(z\) weight 2. In the coordinate ring of the cone, reducing the trace \(Q(z)\) to \(r^2\) lowers weight. The highest-weight multiplication of harmonic representatives is therefore taken modulo \(Q(z)\), in the domain \(\mathbb C[z,r]/(Q(z))\). In detail, restrictions to \(Q(z)=0\) of the highest-weight terms do not vanish as polynomials in the independent \(r\), since each nonzero harmonic restricts nontrivially and each fixed \(p\) at that weight determines \(h\). Their product is nonzero there, so the weights add. On \(P\), lemma 1 leaves only \(r^{2n}\) at the highest weight. Thus \(F\) has weight \(n\) and its top-weight part \(F_*\) restricts to a polynomial with \(F_*(z,r)F_*(z,-r)=(-1)^n r^{2n}\) on \(Q(z)=0\). Over the fraction field of the null cone's ring this monic polynomial in \(r\) must equal \(r^n\). This proves the strict lower weight bounds. If \(m=0\), irreducibility in the four variables and the existence of a real patch force \(F=r-R\), \(R>0\). A sufficiently small equivalent-source ball then avoids the entire real sphere and a connector from an outside-fluid chart to infinity, as in the expansion argument below. Vanishing on the patch implies vanishing on the whole sphere by real analyticity. Exterior uniqueness gives the measured pattern of the sound-soft ball. Its centred coefficients obey the criterion in lemma 2 (equivalently use the ball direction of that lemma, or separation with \(j_\ell(kR)/h_\ell^{(1)}(kR)\)). Thus the body is that ball.

Suppose \(m>0\), and set
\[
           p_*=\max\{p:H_{pm}\ne0\},\qquad \nu=\min(p+h).
\]
One has \(\nu\le m+p_*\). Equality implies that every term has \(p\ge p_*\), so \(p_*=0\) by nondivisibility by \(r\), which gives (A). We will rule out \(\nu<m+p_*\) for all sufficiently small source balls.

**Expansion.** Use \(o=0\) in the coordinates and keep the incident factor \(p_c=e^{ikd\cdot o}\). The outgoing wave of a source supported in a ball of radius \(\epsilon\) is smooth outside its closure. With the same FF4, Rellich gives agreement there near infinity with the physical scattered wave. The separated expansion on spheres \(R>\epsilon\) is
\(\sum_{\ell,m} a_{\ell m} h_\ell^{(1)}(kR)Y_{\ell m}(\omega)\)
with area-orthonormal spherical harmonics. Set
\[
 H_\ell(z)=\frac{-i(2\ell-1)!!}{k^{\ell+1}}\sum_m a_{\ell m}\mathcal Y_{\ell m}(z),
 \quad
 Z_\ell(b)=\frac{i b^{\ell+1}h_\ell^{(1)}(b)}{(2\ell-1)!!},
\]
using their solid harmonic extensions and \((-1)!!=1\). The finite Hankel formula gives
\[
 Z_\ell(b)=e^{ib}\sum_{j=0}^{\ell}
            \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-ib)^j}{j!},
\]
with falling factorials and the empty product one. Thus \(Z_\ell(0)=1\) and \(Z_\ell\to1\) locally uniformly on \(\mathbb C\), by domination by the exponential series. Parseval at every \(R>\epsilon\) gives
\[
                  \limsup_\ell\|H_\ell\|_{L^2(S^2)}^{1/\ell}\le\epsilon.       \tag{1}
\]
On the lift \(r^2=Q(z)\), the product of \(r\) and the total field has expansion
\[
 D(z,r)= r p_c e^{ikd\cdot z}
          +\sum_{\ell=0}^\infty Z_\ell(kr)\,r^{-2\ell}H_\ell(z).             \tag{2}
\]
On any fixed compact in \(r\ne0\), this is normally convergent on a neighborhood for all sufficiently small \(\epsilon\) depending only on the compact. In fact, on \(|z|\le M\), harmonic polynomial evaluation costs at most \(C_M^{\ell+1}\) in sphere \(L^2\) norm. The real unit ball bound follows by homogeneity and the addition formula. Polarizing the real homogeneous polynomial costs at most \(\ell^\ell/\ell!\) for mixed unit vectors by the signed polarization formula, and complexification then costs at most \((2M)^\ell\) on the indicated ball. This suffices with (1). The series agrees with the real expansion at positive real radii in its domain, by homogeneity. 

**Controlling a harmonic polynomial from a disk of null directions.** Choose a nonzero null vector \(z_0\) where every nonzero \(H_{ph}\) is nonzero, possible by irreducibility of the null cone and nondivisibility of harmonics. Identify the complex cone using
\[
              V(a,b)= (a^2-b^2,\ i(a^2+b^2),\ 2ab).
\]
One has \(V(p)\cdot V(q)=-2\det(p,q)^2\). This parametrizes the whole cone, as follows by taking square roots of the first two suitable linear combinations and using the third coordinate to choose the signs. Choose a fixed basis \(p_0,p_1\) of \(\mathbb C^2\) with \(V(p_0)=z_0\).

For a small fixed \(R>0\) and \(|s|<R\), put
\[
 h(s)=1-|s|^2/R^2,\quad p_s=h(s)(p_0+s p_1),\quad v_s=V(p_s),\quad
 N_\ell=\max_{|s|\le R}|H_\ell(v_s)|.
\]
The norm is definite: vanishing on an open null disk means vanishing on the cone by homogeneity, hence divisibility by \(Q\). A homogeneous harmonic polynomial divisible by \(Q\) is zero, by applying the Laplacian to \(Q^a B\) with \(a\ge1\) maximal (the coefficient of \(Q^{a-1}B\) is \(2a(2\deg B+2a+1)\)). By the evaluation estimate
\[
                       \limsup_\ell N_\ell^{1/\ell}\le C_0\epsilon            \tag{3}
\]
with a geometry-only constant. Moreover **all** these maxima may be taken on \(|s|\le bR\), with \(b<1\) independent of degree and polynomial. Indeed \(f(s)=H_\ell(V(p_0+s p_1))\) has degree at most \(2\ell\). Its maximum up to \(R\) is at most \(2^{2\ell}\) times its maximum up to \(R/2\), by the exterior maximum principle applied after dividing by \(s^{2\ell}\). On the smaller disk \(h\ge3/4\). Take \(2(1-b^2)<3/4\) and \(b>1/2\), since the weight in \(N_\ell\) is \(h^{2\ell}\).

For each \(|s|\le bR\) choose an independent spinor \(q_s\) so that, writing
\[
 p_s+tq_s=a(t)(p_0+\sigma(t)p_1),\qquad
 \log\frac{|a(t)|}{h(\sigma(t))}=O(|t|^2),                                 \tag{4}
\]
the estimate holds uniformly near zero. Explicitly let \(B=2\partial_s\log h(s)\) with the Wirtinger derivative, and take
\[
                       q_s=h(s)\{B(p_0+s p_1)+p_1\}.
\]
Then \(a(t)=h(s)(1+Bt)\), \(\sigma(t)=s+t/(1+Bt)\), and the linear terms cancel. There is a common positive disk for (4) with \(|\sigma(t)|<R\). Define \(u_s=\lambda_s V(q_s)\), where \(\lambda_s\) makes \(2v_s\cdot u_s=1\). It and all the frames are bounded on the smaller closed disk, since the determinants stay away from zero.

Write
\[
          H_\ell(v_s+y u_s)=\sum_{j=0}^\ell C_{\ell j}(s)y^j.
\]
We claim the uniform estimate
\[
                    |C_{\ell j}(s)|\le C_1^j N_\ell .                        \tag{5}
\]
For this, harmonicity gives the identity
\[
 C_{\ell j}(s)=\lambda_s^j
    \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
                  [t^{2j}]H_\ell(V(p_s+t q_s)).
\]
Indeed it holds for powers \((V(a,b)\cdot z)^\ell\) by the determinant formula. These span the harmonic space: restriction to the cone is injective as proved above, and the resulting powers of binary linear forms of degree \(2\ell\) span all binary forms of that degree by Vandermonde. By (4) the modulus inside the coefficient extraction is at most \(N_\ell\exp(C\ell |t|^2)\). For \(j\ge1\) use a Cauchy circle of radius \(\delta\sqrt{j/\ell}\) with fixed small \(\delta>0\). Its estimate costs at most \((C'\ell/j)^j\), cancelled to within a fixed exponential in \(j\) by \(\binom{2\ell}{2j}\ge\binom{\ell}{j}^2\) and \(\binom{\ell}{j}\ge(\ell/j)^j\). At \(j=0\) the claim is just the definition. This proves (5). The choice of the second null vector in (4) is what permits the use of one small disk instead of control at every projective null direction.

We will also need the reverse estimate
\[
                   \|H_\ell\|_{L^\infty(S^2)}\le C^{\ell+1}N_\ell .        \tag{6}
\]
Indeed the binary form \(H_\ell(V(p))\) is bounded on the chart \(p=p_0+s p_1\), \(|s|\le R/2\), by \((4/3)^{2\ell}N_\ell\), so Cauchy bounds and homogeneity give the required exponential bound for every bounded spinor \(p\). Every bounded vector in \(\mathbb C^3\) is a sum \(V(p)+V(q)\) of two null vectors with uniformly bounded spinors. For real unit vectors, which suffice, just take half the unit vector plus or minus \(i/2\) times a perpendicular real unit vector, and use the explicit quadratic parametrization. The coefficient identity used for (5), now for arbitrary \(p,q\) and with \(\lambda=1\), on the unit \(t\)-circle gives the same exponential bound for the sum evaluation after summing the \(\ell+1\) terms. This proves (6).

### A cluster of lifted intersections

Shrink \(R\) before fixing the disk estimate so that all the required \(H_{ph}(v_s)\) stay nonzero for \(|s|\le bR\). This is possible since \(v_s=h(s)^2 V(p_0+s p_1)\) and \(h\) is bounded below there. From now on all constants in (3)–(6) are fixed. Use
\[
         z=\frac{r^2}{w}v_s+w u_s,\qquad
                 Q(z)=r^2,\quad w\ne0.                                \tag{7}
\]
We claim there are roots of \(F=0\) with \(r\) **bounded** and \(|r/w|\) uniformly large as \(w\to0\), for every frame of this disk. More precisely there are constants \(D_0,D_1>0\) with \(D_0\) arbitrarily large after the other frame estimates have been fixed, such that on the punctured disk \(0<|w|\le2a\) for small enough \(a>0\) the number of roots counted with multiplicity in
\[
                             D_0 |w|<|r|<D_1                            \tag{8}
\]
is constant positive and none are on the circles. At fixed \(r\), multiply the equation by \(w^m\) and let \(w\to0\). The limiting polynomial
\[
                         \sum_p r^{2m+p}H_{pm}(v_s)
\]
has degree \(2m+p_*\) with leading coefficient bounded away from zero on the smaller closed disk. Thus a sufficiently large common circle of radius \(D_1\) contains that many roots for all small \(w\), by uniform convergence and Rouché. For \(r=w y\), divide by \(w^\nu\). The limit is
\[
                 \sum_{p+h=\nu} y^p H_{ph}(y^2 v_s+u_s).
\]
Its degree is \(\nu+h_0\) where \(h_0\) is the largest such \(h\). The top coefficient is nonzero uniformly, since the term with that \(h\) is unique. The same argument gives exactly \(\nu+h_0\le\nu+m<2m+p_*\) roots inside the smaller circle by taking \(D_0\) sufficiently large and then \(a\) small. In (8) we also have \(w/r\to0\) uniformly: the inner limiting polynomial has all roots strictly inside \(|y|<D_0\), so uniform convergence on bounded \(y\)-sets excludes even a bounded subsequence outside this circle, by compactness in the frame parameter.

Use averages over the roots in (8) with multiplicity. For fixed \(s\) they are holomorphic functions on the punctured disk for holomorphic integrands in \(w,r\) near this cluster. Indeed locally take fixed contours encircling the selected roots, integrate with the logarithmic derivative of the \(r\)-polynomial and divide by the count. This works at collisions too. We apply (2) at all selected roots on the circle \(|w|=a\). The targets form a compact subset on the irreducible positive lift \(F=0,\ r\ne0\) by (7) and (8). Irreducibility follows from the irreducible factor on the pairs of vectors and surjectivity onto the cone. Take the finite normalization of this punctured lifted surface. It is connected and locally irreducible, and the inverse image of the compact set is compact. These are the standard finiteness and connectedness facts for the normalization of an irreducible complex algebraic variety. Take a connected relatively compact open neighborhood there covering that inverse image and a small smooth starting patch on the positive lift, using finitely many relatively compact neighborhoods joined along paths. Its closed image from the compact closure stays in \(r\ne0\). Choose the ball radius \(\epsilon\) sufficiently small that (2) converges normally on a neighborhood of this image by (1). Also take it small enough to avoid the starting real chart and a fixed compact connector from its fluid side to the end in the actual exterior. Such a connector avoiding one point exists by open connectedness in three real dimensions. By real continuation and the actual trace, (2) then vanishes on the patch, hence on the complexification by maximal total reality, and throughout the indicated connected neighborhood in the normalization by holomorphic identity. In particular it vanishes at all the targets. These choices of \(\epsilon\) are independent of \(k,d\).

### The incident pole forces factorial decay

With brackets denoting the cluster average, homogeneity gives the identity on \(|w|=a\)
\[
        \sum_{\ell\ge0} w^{-\ell} E_\ell(s,w)=B(s,w),\qquad
        E_\ell=\left\langle Z_\ell(kr)
                    H_\ell(v_s+(w/r)^2 u_s)\right\rangle,
 \quad B=\left\langle-r p_c e^{ikd\cdot z}\right\rangle.                 \tag{9}
\]
Take \(C_1 D_0^{-2}\le1/2\). By (5) and boundedness of \(r\), the \(E_\ell\) extend holomorphically at zero, and for all sufficiently large \(\ell\) are bounded on the disk by \(4N_\ell\). More importantly,
\[
           |E_\ell(s,0)-H_\ell(v_s)|\le o_{\ell\to\infty}(1)N_\ell
\]
uniformly. Indeed \((w/r)^2\to0\) for the cluster and \(Z_\ell\) converges to 1 uniformly on the full bounded \(k r\)-disk. The incident term may have an essential singularity at zero. But (7) with bounded \(r\) gives \(|B(s,w)|\le C e^{C/|w|}\), uniformly in \(s\) for each experiment. Its coefficient of \(w^{-j}\), computed on radius \(1/j\) for large \(j\), is at most \(C^{j+1}/j!\) after enlargement of \(C\).

Take negative Laurent coefficients of (9), valid by the established convergence, and take the supremum on \(|s|\le bR\). The small error in \(E_j(s,0)\) is absorbed by the left side. For sufficiently large \(j\) we obtain
\[
              N_j\le C^{j+1}/j!+8\sum_{\ell>j} a^{j-\ell}N_\ell.       \tag{10}
\]
Choose \(\rho>0\) with \(8\sum_{u\ge1}(\rho/a)^u<1/2\), and shrink the geometric \(\epsilon\) to have \(C_0\epsilon<\rho\). For large \(j\), take the supremum of (10) with indices \(i\ge j\) after division by \(\rho^i\). It is finite by (3), and the supremum of the forcing is attained at \(i=j\) once \(j>C/\rho\). Thus \(N_j\le2 C^{j+1}/j!\). By (6) the physical centred harmonic of the outgoing FF4 has sup norm at most \(C'^{\,\ell+1}/(\ell!)^2\), since its coefficients are \(4\pi(-i)^{\ell+1}a_{\ell m}/k\), and \((2\ell-1)!!\ge\ell!\). Lemma 2 gives exactly the centred ball. This contradicts \(m>0\), because a polynomial vanishing on a sphere patch is divisible by the irreducible sphere equation by complexification, and then the lifted prime is \(r-R\). This proves the normal form. Finally in degree six \(n=3\), so \(m=1\), the constant term is absent and the weight bounds leave just the displayed linear, radial and leading terms.


## Module V

# The two complex ends of a quadratic latitude

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use coordinates centred at an arbitrary fixed point \(o\), with unit polar axis \(e\). Suppose a real open patch of the physical wall off this centre is on the surface
\[
             e\cdot(x-o)/t=w(t)=(t^2-ct+b)/B,\qquad t=|x-o|,
                 \qquad b,c\in\mathbb R,\quad B>0.                    \tag{1}
\]
For **every** actual body with this patch, a single ball about \(o\) of positive radius, chosen independently of the prescribed \(k,d\), cannot support any compact distribution whose outgoing field has the same complete complex scattered far field. There is no rotational assumption on the rest of the body, on the recovered column or on the illumination. In particular this excludes a single isolated centre of continuation at \(o\), even with an essential singularity. The conclusion concerns these source representations. It does not classify all possible comparison walls.

## Proof

Translate the centre to zero and divide the fields by the fixed incident phase there. Write \(a=d\cdot e\), \(D=\sqrt{1-a^2}\). At a fixed complex radius \(t\) the average of the plane on latitude \(w\) is
\[
          e^{ika t w} J_0(k D t\sqrt{1-w^2}).
\]
The square root is harmless by evenness. Use the abbreviation
\[
             p(t)=t e^{ika t w(t)} I_0(kD t\sqrt{w(t)^2-1}),           \tag{2}
\]
where \(I_0(\zeta)=J_0(i\zeta)\). This is entire in \(t\).

### From the actual wall to an entire generating function

Suppose a scattered field produced by an equivalent source in the ball of radius \(\epsilon\) exists. It agrees with the true scattered wave at the end by Rellich. Fix a real patch chart off the axis, where \(-1<w<1\). Such a chart exists since the axis cannot contain a surface patch. Here (1) has coordinates \(t\) and azimuth, since latitude on each sphere is a regular coordinate off the axis. A compact connector to the end in the true fluid avoiding the centre, starting just outside this chart, exists by connectedness with a point removed. Take \(\epsilon\) sufficiently small to miss the chart and connector. The total continued by the source is zero on the chart by continuation and the true Dirichlet trace. Real analyticity on each full latitude outside the ball gives zero average on an interval of \(t\).

The outgoing azimuthal mean has a series in \(h_\ell^{(1)}(kt)P_\ell(w)\), by spherical separation, with \(P_\ell(1)=1\). On multiplying by \(t\) and absorbing the nonzero constants, the identity reads
\[
        \sum_{\ell\ge0} d_\ell\,t^{-\ell} Z_\ell(kt) P_\ell(w(t))=-p(t),
        \qquad
        Z_\ell(u)=\frac{i u^{\ell+1}h_\ell^{(1)}(u)}{(2\ell-1)!!}.        \tag{3}
\]
The terminating spherical Hankel formula gives
\[
 Z_\ell(u)=e^{iu}\sum_{j=0}^{\ell}
          \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-iu)^j}{j!},
\]
with falling factorials and empty product one. Hence \(|Z_\ell(u)|\le e^{2|u|}\), and \(Z_\ell\to1\) locally uniformly by the exponential series. Parseval on each real sphere of radius \(t>\epsilon\), with the norm of \(P_\ell\) equal to \(\sqrt{4\pi/(2\ell+1)}\), gives \(\limsup |d_\ell|^{1/\ell}\le\epsilon\). In particular (3) continues analytically across any preassigned bounded closed annulus of positive radii containing the initial interval, for sufficiently small geometric \(\epsilon\). Indeed the Legendre generating function gives at most an exponential in \(\ell\) on compact \(w\)-sets. This choice is independent of \(k,d\).

Put
\[
 b_j=4^{-j}\binom{2j}{j},\quad A(x)=\sum_{\ell\ge0} A_\ell x^\ell,
 \qquad A_\ell=b_\ell d_\ell .
\]
Near \(t=\infty\) take the large root \(\lambda\) of \(\lambda+\lambda^{-1}=2w(t)\), and set \(x=\lambda/t\). This has an ordinary inverse \(T(x)\) near infinity, with \(T=Bx/2+c+O(1/x)\). More precisely \(T\) is the large root of
\[
                T^3-(c+Bx/2)T^2+bT-B/(2x)=0 .                       \tag{4}
\]
Indeed \(w(T)=(xT+1/(xT))/2\). Take a fixed sufficiently large \(R_0\) such that throughout \(|x|>R_0\), all these branches are analytic, \(T\ne0\), \(|xT|>2\). Choose the annulus for (3) to include the image of \(2R_0\le |x|\le 3R_0\), and choose \(\epsilon\) also with \(1/\epsilon>4R_0\). Then on that open annulus in \(x\),
\[
  \sum_{\ell\ge0} A_\ell x^\ell M_\ell(x)=-p(T(x)),\qquad
  M_\ell(x)= Z_\ell(kT)\sum_{j=0}^\ell
             b_j\frac{b_{\ell-j}}{b_\ell}(xT)^{-2j}.                  \tag{5}
\]
This is the factorization of the Legendre generating function into two square roots. Locally uniformly on the whole exterior disk,
\[
                       M_\ell(x)\longrightarrow
                    M(x)=(1-(xT)^{-2})^{-1/2}.
\]
For instance \(b_{\ell-j}/b_\ell\le C\sqrt{j+1}\) by the central binomial estimates. The limit is invertible there.

We prove that \(A\) is entire. If its radius \(R_*\) were finite, let \(E_\ell=M_\ell/M-1\). Divide (5) by \(M\) and take Laurent coefficients indexed by \(n\ge L\) to get
\[
                A_n+\sum_{\ell\ge L} [x^{n-\ell}]E_\ell\, A_\ell=f_n ,
\]
where \(f_n\) comes from a function holomorphic on the full exterior disk, including the finitely many terms moved to the right. Termwise extraction on the starting annulus is valid. Take radii \(R_0<r_1<r_2<R_*<r_3<r_4\). On the sequence space with norm \(\sup_{n\ge L}|A_n|r^n\) for \(r=r_2,r_3\), the sum operator has norm \(o(1)\) as \(L\to\infty\). Cauchy estimates on \(r_1,r_4\) bound its weighted entries by a uniformly vanishing factor times \((r_1/r)^{\ell-n}\) for \(\ell>n\), or \((r/r_4)^{n-\ell}\) otherwise. The right side belongs to both spaces. For large \(L\) the solutions coincide by uniqueness on the weaker space. This contradicts \(R_*<r_3\). As \(b_\ell^{1/\ell}\to1\), (3) now holds throughout \(t\ne0\) by normal convergence and identity. No small-source assumption is used below.

### Large radii and control on a ray

We give quantitative estimates, including the angular accuracy needed when two leading phases agree. Put
\[
                       K=k B^2/8 .
\]
For a large real scale \(R\), set \(N=\lfloor R^{29/10}\rfloor\), \(A^{[N]}(x)=\sum_{\ell\ge N}A_\ell x^\ell\), and
\[
              U_N(x)=\sup_{0<s\le1} s^{-N}|A^{[N]}(s x)|.
\]
For a sequence multiplier \(m_\ell\) on this tail, its norm on a ray refers to the same supremum applied after multiplying the coefficients. The multiplier \(1/(\ell-h)\) has norm at most \(1/(N-h)\) for real \(h<N\), by integrating \(A^{[N]}(u x)u^{-h-1}\) from zero to one, also at every subpoint. Products are bounded by the products of these norms. Parameters in multipliers are frozen at the evaluation point, not varied in the integrations.

Here are two approximations used below. All their constants may depend on the fixed experiment. For \(|u|\le C R\), \(\ell\ge N\), replace \(Z_\ell(u)\) by
\[
             Z^0_\ell(u)=\sum_{j=0}^{\lfloor N/4\rfloor}
             \frac{u^{2j}}{2^j j!\prod_{h=1}^j(2\ell-2h+1)} .           \tag{6}
\]
This has ray norm \(1+O(R^2/N)\) as an upper bound and differs from the identity by \(O(R^2/N)\) in norm. The pointwise error in each multiplier is at most \(\exp(-c_0 N\log R)\) for some \(c_0>0\). In fact the Taylor coefficients to this order are those in (6): the spherical equation gives \(Z''-2\ell Z'/u+Z=0\), \(Z(0)=1\), with the first possible free odd coefficient at \(2\ell+1\). The bound \(e^{2|u|}\) on the circle of radius \(N\) proves the error by Taylor estimation. Secondly, for \(R/2\le |y|\le R\) truncate the sum in (5), evaluated at \(y\), at the same \(j=\lfloor N/4\rfloor\). It differs from the identity by \(O(R^{-4})\) in ray norm since
\[
              \frac{b_{\ell-j}}{b_\ell}
             =\prod_{h=0}^{j-1}\left(1+\frac{1/2}{\ell-h-1/2}\right)
\]
has uniformly bounded norm there and \(|yT(y)|\gtrsim R^2\). The omitted terms are again \(O(\exp(-c_0 N\log R))\) uniformly by the binomial estimate after decreasing \(c_0\). The product approximates \(M_\ell\) to this accuracy and has distance \(O(R^2/N)\) from the identity in ray norm. The factor \(e^{O(R)}\) is harmless.

For the pointwise errors to be summed over infinitely many \(\ell\), one needs summability or room in the radius. We provide this first at the full circle using a bound that decreases with \(\ell\). In these two truncations replace the cutoff by \(\lfloor\ell/4\rfloor\) for estimating the remainder at a single index. The preceding Taylor argument on the circle of radius \(\ell\) and the geometric bound give error \(O(e^{-c_0\ell\log R})\). Between the two cutoffs the omitted terms in (6) and the angular factor are bounded respectively by
\[
        \sum_{j>N/4}\frac{(C R^2/\ell)^j}{j!},
        \qquad
        C\sum_{j>N/4} (C/R^4)^j .
\]
The second bound does not decay in \(\ell\). Instead, in the large-radius angular factor separate its limiting scalar \(M(y)\). For \(j\le\ell/4\),
\[
                 \left|\frac{b_{\ell-j}}{b_\ell}-1\right|
                           \le C j/\ell .
\]
Keep, in addition to the angular truncation, the scalar tail \(\sum_{j>N/4} b_j(yT(y))^{-2j}\) as a multiple of the identity. This costs \(O(e^{-c_0N\log R})\) in ray norm. The remaining angular error is bounded by \(C e^{-c_0 N\log R}/\ell\) after decreasing \(c_0\), using the geometric estimate also beyond \(\ell/4\). The same bound holds for (6) by the first sum, extracting a factor \(1/\ell\). All exact and approximate multipliers here are uniformly bounded on \(\ell\ge N\). Thus, by Parseval and Cauchy–Schwarz with \(1/\ell\), the resulting total pointwise error at \(y\) is at most
\[
          C e^{-c_0 N\log R}
              \max_{|z|=|y|}|A^{[N]}(z)|.                             \tag{7}
\]

At all the radii under consideration the terms with \(\ell<N\) cost at most \(e^{C N\log R}\) by entireness of \(A\), the finite formula in (5) and the bound for \(Z_\ell\). On \(|x|=R\), the maximum of \(U_N(x)\) is precisely \(\max_{|z|=R}|A^{[N]}(z)|\), by the maximum principle after division by \(x^N\). Equation (5) therefore bounds this maximum by the maximum of \(|p(T)|\) plus the low terms and a vanishing fraction of itself. Since \(T w(T)=B^2 x^3/8+O(R^2)\), and \(T\sqrt{w(T)^2-1}\) with the large determination has the same leading term, (2) and the integral representation of \(I_0\) give
\[
                    \max_{|x|=R}|A(x)|\le e^{K R^3+C R^2}.           \tag{8}
\]
Indeed the two coefficients \(ia\pm D\) have modulus one.

For \(|x|=R\) put
\[
        P_*(x)=\sup_{1/2\le s\le1} s^{-N}|p(T(sx))|,\qquad
        L(R)=\exp(K R^3-c_1 R^{29/10}\log R)
\]
with sufficiently small fixed \(c_1>0\). Uniformly on this circle,
\[
 \begin{split}
 U_N(x)&\le 2P_*(x)+L(R),\\
 |A(x)+p(T(x))|&\le C(R^2/N)P_*(x)+L(R).                              \tag{9}
 \end{split}
\]
Indeed (8) at \(R/2\) controls \(s\le1/2\) by the maximum principle on the smaller disk with division by the power and factor \(2^N\). On \(1/2\le s\le1\), multiply (5) by \(s^{-N}\). The multiplier errors in ray norm cost \(O(R^2/N)U_N(x)\). The other errors in (7) are absorbed using (8), even with \(2^N\), and the finite part costs \(2^N e^{C N\log R}\). This proves (9) by absorption, decreasing \(c_1\) to allow fixed constants. The same argument works with \(N\) fixed at any integer between \(R^{29/10}/2\) and \(2R^{29/10}\), with uniform constants.

Let
\[
 S(x)=B^2 x^3/8+cB x^2/2+(c^2-2b)x/2,\qquad
             \mathcal A=\{ia+D,ia-D\}
\]
with repetitions removed. Dividing (4) by \(T^2\) gives \(T=Bx/2+c-b/T+B/(2xT^2)\). The last term is \(O(x^{-3})\). Substitution yields, with \(h=B/2\),
\[
 T=h x+c-b/(h x)+bc/(h^2 x^2)+O(x^{-3}),\qquad
 T w(T)=xT^2/2+1/(2x)=S(x)+O(1/x).
\]
Also \(T\sqrt{w(T)^2-1}=xT^2/2-1/(2x)=S(x)+O(1/x)\) with the indicated determination. We record two consequences of (9).
* If \(\max_{\gamma\in\mathcal A}\Re(\gamma e^{3i\arg x})\le1-\delta\) for fixed \(\delta>0\), then \(P_*(x)\le \exp((1-\delta')K R^3)\) for some \(\delta'>0\). This follows from the integral for \(I_0\), the cubic term at \(sx\), and \(2^N=\exp(o(R^3))\).
* Suppose \(\arg x\) is within \(O(R^{-1/10})\) of a maximizing direction \(\gamma e^{3i\phi}=1\) for some \(\gamma\in\mathcal A\). Then \(\gamma\) is unique at this direction. Write \(\gamma=ia+\sigma D\) with \(\sigma=\pm1\) when \(D>0\). Uniformly in these sectors
\[
 p(T(x))=(1+o(1))\,h x\, e^{k\gamma S(x)}
 \begin{cases}
  1,&D=0,\\
  (2\pi k\sigma D S(x))^{-1/2},& D>0 .
 \end{cases}                                                        \tag{10}
\]
The square root has positive real part. For \(D>0\) the argument of \(\sigma D S\) stays in a closed sector of the open right half-plane, since \(\sigma\cos(3\phi)=D>0\). The asymptotic \(I_0(z)\sim e^z/\sqrt{2\pi z}\) there follows from \(\pi^{-1}\int_0^\pi e^{z\cos u}du\) by scaling \(u\) by \(|z|^{-1/2}\) and the Gaussian integral, with domination by a fixed Gaussian after removing \(e^z\). Use evenness for the negative sign. The same estimates hold down to \(s=1/2\). The increasing real phase along this interval has derivative in \(s\) bounded below by a positive multiple of \(R^3\), dominating the \(s^{-N}\) factor. Thus \(P_*(x)\le C |p(T(x))|\), and
\[
       |p(T(x))|\ge\exp(K R^3-C R^{28/10}),\qquad
                      A(x)=-(1+o(1))p(T(x)).                         \tag{11}
\]
These estimates keep the lower terms in the phase rather than replacing the incident wave by its cubic rate.

### The two evaluations at the small end

Take now \(t\to0\) in (3). Put \(\lambda_\pm=w(t)\pm\sqrt{w(t)^2-1}\), \(x_\pm=\lambda_\pm/t\), \(R_j=|x_j|\) for \(j=+,-\), and \(R=\max R_j\). Both roots have nonzero finite limits along the branches considered below. First take \(|b|<B\), so \(b/B=\cos\theta\), \(0<\theta<\pi\), and label by \(\lambda_\pm(0)=e^{\pm i\theta}\). Also allow \(|b|=B\), taking paths for which
\[
 |1-\lambda_j^{-2}|\asymp |t|^\beta,\qquad
 |1-u\lambda_j^2|\ge C^{-1}|t|^\beta \quad(0\le u\le1),               \tag{12}
\]
where \(\beta=1/2\) if \(c\ne0\) and \(\beta=1\) if \(c=0\). For the interior case take \(\beta=0\) and (12) holds automatically. In the endpoint case we will also allow a loss of \(R^{1/10}\) in the lower bound in (12). These paths have \(\lambda_+/\lambda_-\notin[0,\infty)\). In all these cases \(R_j/R\to1\).

Use the following exact identity for Legendre polynomials.

\[
       P_\ell(w)=\sum_{j=+,-}\lambda_j^\ell
        \frac{1}{\pi}\int_0^1
               \frac{u^\ell C_j(u)}{\sqrt{1-u}}\,du,\qquad
        C_j(u)=\frac{\sqrt{1-\lambda_j^{-2}}^{-1}
                            \sqrt{1-\lambda_j^2}}{\sqrt{1-\lambda_j^2 u}}.
                                                                         \tag{13}
\]
The notation \(\sqrt{1-\lambda_j^{-2}}^{-1}\) means the reciprocal of the square root. All roots in (13) are principal. For a direct proof, integrate the binomial generating function, equivalently use
\[
        P_\ell(w)=\frac1\pi\int_{\lambda_-}^{\lambda_+}
               \frac{v^\ell\,dv}{\sqrt{(\lambda_+-v)(v-\lambda_-)}} .
\]
On the straight segment this is the arcsine average, with the branch giving total mass one. The formula follows by summing the geometric series in its generating function. Deform the segment to the two segments via zero, using the branch in the triangle, with integrable endpoint singularities. The coefficient of \(du/\sqrt{1-u}\) in the contribution at \(\lambda_j\), setting \(v=\lambda_j u\), has square \((1-\lambda_j^{-2})^{-1}(1-\lambda_j^2)/(1-\lambda_j^2u)\). At \(w=0\), \(\lambda_\pm=\pm i\), both contributions have the positive determination \(1/\sqrt{1+u}\). The formula continues from there for \(\lambda_+\) in either open half-plane with inverse \(\lambda_-\), by holomorphy (or continuity through opposite collinear rays). This proves (13).

Write \(C_j=C_j(1)=(1-\lambda_j^{-2})^{-1/2}\). For the \(\ell\)-th coefficient, the integral for the comparison amplitude \(C_j u^{-1/2}\), divided by \(b_\ell\), equals \(C_j\) by the beta integral. We show that replacing the normalized integral by \(C_j\) incurs ray norm error at most \(O(R^{(3/2)(\beta+1/10)}/N)\) for \(\ell\ge N=\lfloor R^{29/10}\rfloor\). For the difference integral set
\[
               G(u)=(1-u)^{-1/2}(C_j(u)-u^{-1/2}C_j).
\]
The prefactor of \(1/\sqrt{1-\lambda_j^2u}\) in (13) has bounded modulus. By (12) and the allowed loss,
\[
 |G(u)|+|uG'(u)|\le C R^{(3/2)(\beta+1/10)}u^{-1/2}(1-u)^{-1/2},\quad G(1)=0.
\]
Use \(1/b_\ell=(\ell+1/2)\int_0^1 v^\ell (1-v)^{-1/2}dv\), and integrate by parts in \(u\) to replace \((\ell+1/2)u^\ell G(u)\) under the integral by \(u^\ell[-uG'(u)-G(u)/2]\). Boundary terms vanish. The two integrals are now a multiplier with norm bounded by the absolute integrals weighted by \((uv)^N\). Each beta factor costs \(O(N^{-1/2})\), proving the assertion. This is \(o(1)\) even in the coalescing case.

The factor \(Z_\ell(kt)\) is treated by (6) and (7), now with \(|kt|=O(R^{-1})\). The norm cost of its difference from the identity after truncation is \(O(R^{-2}/N)\), harmless multiplied by \(O(R^{\beta/2})\). Its summable Taylor error is still bounded by \(C e^{-c_0N\log R}/\ell\), and the normalized integrals in (13) cost at most \(C R^{(\beta+1/10)/2}\) pointwise. Thus at each of the two evaluations the tail in (3) equals
\[
                C_j A(x_j)+o(1) U_N(x_j)+O(L(R_j))                   \tag{14}
\]
where the error notation denotes a bound in modulus, and \(c_1\) in \(L\) can be decreased. This uses (8), including subtraction of the finite part, and \(N\asymp R_j^{29/10}\) with ratio tending to one. All low terms, including those added back to form \(A\), cost at most \(e^{C N\log R}\) and are included in the indicated \(O(L)\) errors. In particular the right side \(-p(t)\) in (3) stays bounded.

### Incompatibility at zero

First dispose of \(|b|>B\). Take the analytic root \(\lambda\) of modulus greater than one near zero. The variable \(y=t/\lambda(t)\) is a local coordinate and
\[
 \sum_{\ell\ge0} A_\ell y^{-\ell}
       Z_\ell(kt)\sum_{j=0}^\ell b_j (b_{\ell-j}/b_\ell)\lambda^{-2j}=-p(t).
\]
On a small closed \(y\)-disk the multipliers here are uniformly bounded, by the binomial estimate. Their values at zero are at least 1, since \(\lambda(0)\) is real and the term at \(j=0\) is 1. At a circle of small fixed radius \(r_0\) the negative Laurent coefficients therefore imply
\[
            |A_n|\le C\sum_{\ell>n} r_0^{n-\ell}|A_\ell|,\qquad n\ge1.
\]
For sufficiently small \(\rho>0\) the finite supremum of \(|A_n|/\rho^n\) over \(n\ge1\) is bounded by a strict fraction of itself. Thus only the constant remains, which is zero by \(p(0)=0\). This contradicts \(p'(0)=1\).

For \(|b|\le B\), choose \(\arg t=\psi+|t|^{1/10}\) as \(t\to0\), where \(\psi\) makes \(x_+\) approach a maximizing direction in (10). There is such a \(\psi\) since \(\lambda_+(0)\) is a fixed unit number. If \(|b|=B\) the roots split by a nonzero multiple of \(t^\beta\) with higher Puiseux terms, using a local sector. The imaginary part of that leading term has magnitude at least a constant times \(|t|^{\beta+1/10}\), even when it would be real on the unperturbed ray. Thus (12) with the allowed loss holds: for \(u\) close to one use the imaginary part of \(u\lambda_j^2\), and away from one use the real limit. More generally on this chosen path the real part of any nonzero leading polar Puiseux term \(C t^{-q}\), \(q\ge1/2\) and denominator at most two, diverges in magnitude. If its unperturbed real part is zero the perturbation costs only the factor \(|t|^{1/10}\), dominating terms lower by at least half a power.

If the limiting direction for \(x_-\) is not maximizing, the two limits of \(\lambda_j\) are different, so \(|b|<B\), \(R_-=R_++O(1)\). The first consequence of (9), then (9) itself and (14), show that the minus contribution is negligible compared with the plus one. In fact the loss in its principal bound is of cubic order, while \(L(R_-)\) loses order \(R_-^{29/10}\log R_-\) from the radial maximum and (11) loses only \(O(R_+^{28/10})\). The plus contribution is asymptotic to \(-C_+ p(T(x_+))\) in the sense of ratio one, by (9)–(11) and (14). This contradicts boundedness of the sum.

There remain two maximizing directions, with coefficients \(\gamma_+,\gamma_-\) selected as in (10). Each contribution separately is asymptotic to \(-C_j p(T(x_j))\), also for the endpoints since \(|C_j|\asymp R^{\beta/2}\). Neither is bounded. A necessary condition for cancellation is that
\[
                       \gamma_+ S(x_+)-\gamma_- S(x_-)                 \tag{15}
\]
have no polar part at zero. Otherwise the path just chosen and (10) make one exponentially larger in modulus than the other, even after any polynomial factors. The expansions here are ordinary Laurent series, or Puiseux series with denominator two.

For the endpoints the coefficients are the same and
\[
           S(x_+)-S(x_-)=(\lambda_+-\lambda_-)
                    \left(\frac{b^2-B^2/4}{2t^3}+\frac t2\right).     \tag{16}
\]
This follows by using \(\lambda_++\lambda_-=2w(t)\) and \(\lambda_+\lambda_-=1\). The polar term is nonzero. For the interior case the same formula when \(\gamma_+=\gamma_-\) leaves only \(\cos\theta=\pm1/2\), and then \(S(x_+)-S(x_-)\to0\).

Suppose instead that \(|b|<B\) and the two coefficients differ. This requires \(D>0\). For no pole in (15), the leading cubic terms must agree, so the nonzero leading coefficients of \(S(x_\pm)\) are in a fixed ratio, and the ratios of the second to the leading coefficients must coincide. With \(\lambda=\lambda_\pm(0)\), this latter ratio is
\[
           3\frac{\lambda_\pm'(0)}{\lambda}+\frac{4c}{B\lambda}
           =-\frac{6c}{B(\lambda-\lambda^{-1})}+\frac{4c}{B\lambda}.
\]
If \(c\ne0\), equality requires \((\lambda-\lambda^{-1})^2=-3\), hence \(\cos\theta=\pm1/2\). But then the leading cubes are identical and the two \(\gamma\)'s must agree. If \(c=0\), use instead the ratios of the coefficients of \(t^{-1}\) to the leading coefficients, which are
\[
                 \frac{6}{B(\lambda-\lambda^{-1})}
                         -\frac{8b}{B^2\lambda^2}.
\]
Equality now requires
\[
      12/B+ (8b/B^2)(\lambda-\lambda^{-1})^2(\lambda+\lambda^{-1})=0,
                   \qquad 16\cos^2\theta\sin^2\theta=3 .
\]
To see the first equality, subtract the inverse-root ratio and multiply by \(\lambda-\lambda^{-1}\). Thus \(\cos^2\theta=1/4\) or \(3/4\). The former again requires equal \(\gamma\)'s. In the latter case the leading cubes are opposite, so \(\gamma_-=-\gamma_+\), \(a=0\), and \(D=1\). Directly, for \(c=0\),
\[
           S(x_+)+S(x_-)=(b^2-3B^2/4)\,w(t)/t^3+t w(t),
\]
which tends to zero in this last case.

Finally in all remaining cases (15) tends to zero. The square-root factors in (10) have ratio tending to 1 when present: the arguments are asymptotically equal in the same right half-plane sector, using the reversed sign of \(\sigma\) when the cubic terms are opposite. Thus the ratio of the plus and minus contributions tends to
\[
       \frac{e^{i\theta}}{e^{-i\theta}}\,
       \frac{(1-e^{-2i\theta})^{-1/2}}{(1-e^{2i\theta})^{-1/2}}
                            =e^{i(3\theta-\pi/2)} .
\]
For \(\theta=\pi/3,2\pi/3\) this is \(i\) or \(-i\). For \(\theta=\pi/6,5\pi/6\) it is 1. In no case is it \(-1\), contradicting the bounded sum. This finishes the proof of the geometric forbidden ball.

An isolated punctured continuation would give equivalent sources in every such ball by multiplying the scattered wave by a smooth cutoff equal to zero near the centre and one outside the ball, then applying \(-\Delta-k^2\). Outgoing uniqueness gives the same column. This establishes the last assertion as well.


## Module VI

# Only one large root for both phases of one plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the notation and assumptions on a lifted real wall patch in the estimate proved below in the Appendix, with the equation \(F\) real in \(z,r\) and reduced. Then the conclusion at a sufficiently small equivalent-source ball is stronger:
\[
                              n=2m+1.                               \tag{1}
\]
In fact suppose the one measured outgoing germ admits a single-valued continuation to all real points off \(o\), and consider **all** original realizers of that datum. Among the irreducible lifted surfaces of the type in the Appendix carrying such a patch of any of the realizers, there is at most one distinct surface. Here the patch must be on the positive lift. This includes patches on two different parts of the same boundary. We do not conclude that a fixed algebraic surface can have only one bounding real component.

The Appendix gives the full proof of the growth estimate used. The argument below uses two signs of the incident exponent, obtained by conjugating the actual field, without prescribing a second illumination.

## Proof

### Uniform estimates away from the roots

Fix first one surface in the statement, or two in the common continuation assertion. In the first case use the geometric radius in the Appendix, giving punctured real continuation and convergence of (2) there in the notation of the Appendix. In the second case the same convergence follows by expansion at all radii (set the bound in (1) of the Appendix equal to zero). In this case the data are the same at the end and therefore the total obtained by continuation in punctured space agrees on each true fluid off the centre by connectedness after removing a point. Thus in both cases the lifted total in the Appendix vanishes on the real patch of every surface considered. Holomorphic identity on the punctured irreducible lifts gives zero on every such surface for \(r\ne0\).

Use the field itself and the holomorphic reflection of its complex conjugate, meaning the functions \(U(z,r)\) and \(\overline{U(\bar z,\bar r)}\), respectively. Both vanish on those same surfaces. In their expansions for the product by \(r\), the incident terms are \(r p_\sigma e^{\sigma ikd\cdot z}\), \(\sigma=\pm1\), with \(p_+=p_c,p_-=\bar p_c\). Denote the scattered product at \(z=x r^2 v_s+x^{-1}u\) by \(S_\sigma(r)\), keeping the frame and \(x\) fixed. Thus
\[
 S_\sigma(r)=\sum_{\ell\ge0} x^\ell Z_\ell^\sigma(kr)
                       H_\ell^\sigma(v_s+x^{-2}r^{-2}u).
\]
Here \(H_\ell^+=H_\ell,\ H_\ell^-(z)=\overline{H_\ell(\bar z)}\),
\(Z_\ell^+(b)=Z_\ell(b),\ Z_\ell^-(b)=Z_\ell(-b)\), the last identity by the finite Hankel formula. All the estimates in the Appendix for the positive sign apply to the negative sign separately: the signs of \(k\) in the plane and in \(Z_\ell\) change, all coefficients still have zero root growth, and only the unit modulus of the constant incident factor, the possibility of selecting the exponential ray, and bounds using \(|k|\) enter the estimates. In particular no outgoing condition on the conjugate is needed in those estimates.

Use any sufficiently small weighted disk about an eligible null vector, excluding zeros of all finitely many required coefficients for both surfaces and \(d\cdot v=0\). On this same disk the exponential powers \(\gamma=1+2\beta\) in (8) of the Appendix must coincide if there are two surfaces, by the two-sided growth estimate for the same \(M_+(R)\). Thus \(\beta\) is common and a positive integer. The two signs have their own functions \(A_s^\sigma,M_\sigma(R)\) defined just before that estimate. We use \(R=|x|\) and, for each sign, the following estimates on any fixed scale annulus \(c R^\beta\le |r|\le C R^\beta\) with \(0<c<C\):
\[
  \begin{split}
        S_\sigma(r)-A_s^\sigma(x)&=o(M_\sigma(R)),\\
        \partial_r S_\sigma(r)&=o(M_\sigma(R)R^{-\beta}),\\
        S_\sigma(r)-S_\sigma(-r)&=O(M_\sigma(R)R^{-a})
                                      \quad\text{for every }a>0.       \tag{2}
  \end{split}
\]
All are uniform on the smaller disk and for bounded complementary null vectors, with \(2v_s\cdot u=1\). The first follows from the band comparison proving (10) of the Appendix, **before** replacing the scattered sum by minus the plane. Only the scale bounds were used for this comparison with \(A_s\), and the lower growth bound absorbs the low degrees. The second is Cauchy estimation in \(r\) on a slightly enlarged scale annulus, since \(A_s^\sigma\) is independent of \(r\). For the third, the angular argument is even. In the same bands \(N\le\ell\le L\), approximation (9) of the Appendix to the radial factor is even, and its pointwise error costs \(O(e^{-c' N\log R})\) times the band length times \(M_\sigma(R)+e^{o(R^\gamma)}\) by the band bounds. The low degrees are bounded by \(e^{O(N\log R+R^\beta)}\), the high tail by \(O(e^{-R^\gamma})\). These estimates give the last assertion of (2) since \(N=\lfloor R^{\gamma-1/2}\rfloor\) and \(M_\sigma(R)\ge e^{c'' R^\gamma}\).

### Algebraic labels and maximal directions

We give the algebraic details needed to compare even very close roots. Take the finite list of surfaces without repetitions, here of length one or two. For each surface its equation, as a function on the cone, may be taken to define the reduced hypersurface in the application below. As assumed in the statement we count reduced equations.

Over generic frames and \(x\), on \(r\ne0\), all the roots of reduced equations for these distinct surfaces are simple and disjoint. Indeed the map
\[
      (v,u,x,r)\longmapsto (xr^2 v+x^{-1}u,r)
\]
on the null frame variety times \((\mathbb C^*)^2\) is a submersion onto the cone off \(r=0\). At fixed \(r,x\) the complex orthogonal group of determinant one moves the resulting nonisotropic vector through its full two-dimensional quadric, and \(r\) supplies the remaining dimension. The frame variety is smooth irreducible, identified with the complex special orthogonal group by fixing a reference frame and completing using the cross product. Pullbacks of the reduced divisors are generically reduced by the submersion and distinct divisors have no common component. In detail, the inverse images of the singular and pairwise intersection loci have codimension at least two, and locally at every other point of the pullback the defining equation is a coordinate times a unit. Equivalently over the frame function field with \(x\) also generic, the polynomials in \(r\) stripped of powers of \(r\) are squarefree and mutually coprime, by localization and characteristic zero. This also applies to the distinct zero sets alone after taking reduction.

On a generic open set of frames the large roots can be written locally as convergent Laurent series in \(x^{-1/q}\), with \(q\) a common positive integer and with holomorphic coefficients in the frames. To see this directly, exclude zeros of the leading coefficients in \(x\) of the nonzero discriminants and resultants after reduction. On a small simply connected frame neighborhood the roots are then distinct on a full common exterior \(x\)-disk. On its power cover of degree the factorial of the total polynomial degree in \(r\), continuation around the puncture fixes all labels. Polynomial growth and the removable singularity theorem yield the Laurent expansions with locally uniform convergence. The finitely many powers of \(r=0\) do not enter the large labels. The exact change \((v,u)\mapsto(a v,a^{-1}u)\), \(a>0\), substitutes \(ax\) for \(x\), so label neighborhoods may be used all along the compact segment (11) of the Appendix by rescaling, allowing permutations of labels. Leading coefficients nonzero at the central frame remain so uniformly on this segment. We work locally at generic frames and may shrink to avoid zeros of finitely many nonidentically zero leading coefficients.

At a given sign choose the maximizing path in the last part of the Appendix, using the first surface to select the frame and \(x\) on each circle. At those parameters (8) there gives
\[
      |S_\sigma(r_j)|\asymp M_\sigma(R),\qquad
      \frac{r_i}{r_j}
          \exp\{\sigma ik\, d\cdot v_s\,x(r_i^2-r_j^2)\}\longrightarrow1   \tag{3}
\]
for every two large labels on the full list. This uses the common scale and the same \(A_s^\sigma\) for every root. One can include the other surface in the semialgebraic ordering of roots on the path without changing the maximization. The continuity and logarithm argument following (12) of the Appendix thus gives bounded \(x(r_i^2-r_j^2)\) on that path, including pairs from different surfaces.

In fact \(x(r_i^2-r_j^2)\) is bounded on the generic frame neighborhoods as \(x\to\infty\). If some Laurent expansion has a nonzero polar term generically, choose a central frame where its leading coefficient is nonzero. This persists uniformly near its rescaling segment, since the new function is \(a^{-1}\) times the old one at \(ax\). Use a sufficiently small weighted disk and the complement choice in the Appendix, so every smaller-disk frame pair is near that segment. Then for all large \(R\) at least one of the finitely many pairs has diverging modulus along the maximizing path, contrary to simultaneous boundedness. This proves the claim, and all ratios \(r_i/r_j\) approach \(1\) or \(-1\). If distinct labels are identically opposite then (3) already fails at the maximizing choice on such a disk. Identical labels have been excluded by reduction and the submersion argument. Hence for any remaining distinct labels the function
\[
                             D_{ij}=r_i^2/r_j^2-1
\]
is nonzero as a germ and tends to zero. Around a generic frame its absolute value is bounded below by a fixed inverse power of \(|x|\), uniformly when the leading coefficient stays nonzero. These observations about labels apply simultaneously after avoiding the zeros of the finitely many nonzero difference coefficients. A local label that is identically opposite to another remains so in a frame neighborhood by identity, enough for the same contradiction.

### The comparison at relative precision

At the maximizing parameters for sign \(\sigma\), define
\[
             T^\sigma_{ij}=\frac{r_i}{r_j}
                  \exp\{\sigma ik\,d\cdot v_s\,x(r_i^2-r_j^2)\}.
\]
Choose \(\varepsilon=1\) or \(-1\) so \(r_i/(\varepsilon r_j)\to1\). The segment from \(r_i\) to \(\varepsilon r_j\) stays in a fixed enlarged scale annulus for large \(R\), and has length \(O(R^\beta |D_{ij}|)\). By the last two estimates of (2),
\[
   |S_\sigma(r_i)-S_\sigma(r_j)|
              \le o(M_\sigma(R))\,|D_{ij}|+O_a(M_\sigma(R)R^{-a})
\]
for every fixed \(a>0\). Dividing by the second scattered value in modulus, using the exact zeros and (3), gives
\[
                       (T^\sigma_{ij}-1)/D_{ij}\longrightarrow0       \tag{4}
\]
at these maximizing parameters, since \(a\) can be taken larger than the inverse-power exponent for \(D_{ij}\).

The parameters maximizing the two signs need not agree. Nevertheless (4) holds on generic frame neighborhoods, in every argument of \(x\), for each sign. Indeed the exponent is bounded and holomorphic on the local power cover across its puncture by the preceding comparison. The quotient in (4) is meromorphic there. Any nonzero leading term of nonpositive degree in the small parameter, at generic frames, persists on a sufficiently small neighborhood of a rescaling segment: the quotient for the rescaled frame is exactly the quotient at \(ax\), since \(d\cdot v\) scales by \(a\). On a weighted disk sufficiently small for that segment the modulus for at least one pair then stays away from zero on the whole smaller disk at all large radii. This contradicts (4) along the corresponding maximizing path. This argument uses all the labels on the finite cover, so no prescribed choice of an argument for a fractional power is needed. It can be applied on a common neighborhood for the two signs: the finitely many holomorphic coefficients to be tested either vanish identically or are nonzero on a dense open subset. It follows that on a common generic frame the relation (4) holds for both signs along the **same** lifted ray and for the **same** pair of labels.

But then
\[
                   1+D_{ij}=T^+_{ij}T^-_{ij}
                              =(1+o(D_{ij}))(1+o(D_{ij}))
                              =1+o(D_{ij}),
\]
which is impossible. There is at most one distinct large label on the whole list. Each surface contributes at least one, and for a reduced equation contributes \(n-2m\) by the counts and simplicity. This proves the assertions.

## Appendix. Full growth and maximizing estimates

# Integral growth and phase comparison of the large complex roots of a wall

### Estimate

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use one full complex scattered FF4, in coordinates about a proposed centre \(o\). Write \(Q(z)=z\cdot z\) bilinear. Suppose an open part of the real wall off the centre, lifted by the positive root \(r^2=Q(z)\), is a smooth real patch on an irreducible complex algebraic surface in this threefold, given by the following equation in its coordinate ring:
\[
             F(z,r)=r^n+\sum r^p B_{ph}(z)=0.
\]
Here the \(B_{ph}\) are nonzero homogeneous harmonics of degrees \(h\), the indices are nonnegative, \(p+2h<n\), the largest \(h=m\) is positive and occurs only with \(p=0\), and every \(p+h\ge m\). Assume the real patch contains a point regular on the lifted surface. No rotational symmetry is imposed. For null \(v,u\) with \(2v\cdot u=1\) use the monic polynomial in \(r\)
\[
                    F(xr^2 v+x^{-1}u,r),\qquad |x|\to\infty .         \tag{I}
\]
Put \(d_0=n-2m\), \(\beta=m/d_0\).

There is a positive radius depending only on this geometry such that if a compact distribution inside that radius about \(o\) represents the scattered FF4 by its outgoing field, the following statements hold.
1. The outgoing field continues to all of real space off \(o\). One has
\[
      \beta\in\mathbb Z_{>0},\qquad h\le \beta(n-p-2h)
                         \quad\hbox{for every lower term}.             \tag{II}
\]
2. For a generic complex null frame in (I), exactly \(2m\) roots are \(O(|x|^{-1})\). For the others, after division by \(x^\beta\), the limiting roots are contained in one pair \(\{\lambda,-\lambda\}\), \(\lambda\ne0\). Moreover for any two large roots \(r_i,r_j\),
\[
                           r_i^2-r_j^2=O(1/|x|).                      \tag{III}
\]
The scaled offsets \(x(r_j^2-\overline{r^2})\), where the bar here means the arithmetic mean over **all large roots**, have limiting multisets within the two respective sign classes. If \(c_i,c_j\) are any two such limits at that frame and \(s_i,s_j\in\{1,-1\}\) are the respective signs relative to \(\lambda\), then
\[
                      \exp(ik\,d\cdot v\,(c_i-c_j))=s_i s_j.           \tag{IV}
\]
Generic here allows removal of proper algebraic subsets of the frame variety, in particular \(d\cdot v=0\). Limits are multiset limits over all complex directions to infinity.

These are necessary conditions, not a general solution of the inverse problem. The proof uses a local norm on binary forms and compares the actual incident phases at all roots of (I), including the two signs of a lifted radius. No availability of artificial incident columns is required.

### Proof of estimate

### Expansion and local norms

Assume an equivalent source in a ball of radius \(\epsilon\). The notation \(H_\ell\) below is for scattered harmonic coefficients, unrelated to \(B_{ph}\). We give the details of the local harmonic estimate used here.

**Expansion.** Use \(o=0\) in the coordinates and keep the incident factor \(p_c=e^{ikd\cdot o}\). The outgoing wave of a source supported in a ball of radius \(\epsilon\) is smooth outside its closure. With the same FF4, Rellich gives agreement there near infinity with the physical scattered wave. The separated expansion on spheres \(R>\epsilon\) is
\(\sum_{\ell,m} a_{\ell m} h_\ell^{(1)}(kR)Y_{\ell m}(\omega)\)
with area-orthonormal spherical harmonics. Set
\[
 H_\ell(z)=\frac{-i(2\ell-1)!!}{k^{\ell+1}}\sum_m a_{\ell m}\mathcal Y_{\ell m}(z),
 \quad
 Z_\ell(b)=\frac{i b^{\ell+1}h_\ell^{(1)}(b)}{(2\ell-1)!!},
\]
using their solid harmonic extensions and \((-1)!!=1\). The finite Hankel formula gives
\[
 Z_\ell(b)=e^{ib}\sum_{j=0}^{\ell}
            \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-ib)^j}{j!},
\]
with falling factorials and the empty product one. Thus \(Z_\ell(0)=1\) and \(Z_\ell\to1\) locally uniformly on \(\mathbb C\), by domination by the exponential series. Parseval at every \(R>\epsilon\) gives
\[
                  \limsup_\ell\|H_\ell\|_{L^2(S^2)}^{1/\ell}\le\epsilon.       \tag{1}
\]
On the lift \(r^2=Q(z)\), the product of \(r\) and the total field has expansion
\[
 D(z,r)= r p_c e^{ikd\cdot z}
          +\sum_{\ell=0}^\infty Z_\ell(kr)\,r^{-2\ell}H_\ell(z).             \tag{2}
\]
On any fixed compact in \(r\ne0\), this is normally convergent on a neighborhood for all sufficiently small \(\epsilon\) depending only on the compact. In fact, on \(|z|\le M\), harmonic polynomial evaluation costs at most \(C_M^{\ell+1}\) in sphere \(L^2\) norm. The real unit ball bound follows by homogeneity and the addition formula. Polarizing the real homogeneous polynomial costs at most \(\ell^\ell/\ell!\) for mixed unit vectors by the signed polarization formula, and complexification then costs at most \((2M)^\ell\) on the indicated ball. This suffices with (1). The series agrees with the real expansion at positive real radii in its domain, by homogeneity. 

**Controlling a harmonic polynomial from a disk of null directions.** Choose a nonzero null vector \(z_0\) where every nonzero \(B_{ph}\) is nonzero, possible by irreducibility of the null cone and nondivisibility of harmonics. Identify the complex cone using
\[
              V(a,b)= (a^2-b^2,\ i(a^2+b^2),\ 2ab).
\]
One has \(V(p)\cdot V(q)=-2\det(p,q)^2\). This parametrizes the whole cone, as follows by taking square roots of the first two suitable linear combinations and using the third coordinate to choose the signs. Choose a fixed basis \(p_0,p_1\) of \(\mathbb C^2\) with \(V(p_0)=z_0\).

For a small fixed \(R>0\) and \(|s|<R\), put
\[
 h(s)=1-|s|^2/R^2,\quad p_s=h(s)(p_0+s p_1),\quad v_s=V(p_s),\quad
 N_\ell=\max_{|s|\le R}|H_\ell(v_s)|.
\]
The norm is definite: vanishing on an open null disk means vanishing on the cone by homogeneity, hence divisibility by \(Q\). A homogeneous harmonic polynomial divisible by \(Q\) is zero, by applying the Laplacian to \(Q^a B\) with \(a\ge1\) maximal (the coefficient of \(Q^{a-1}B\) is \(2a(2\deg B+2a+1)\)). By the evaluation estimate
\[
                       \limsup_\ell N_\ell^{1/\ell}\le C_0\epsilon            \tag{3}
\]
with a geometry-only constant. Moreover **all** these maxima may be taken on \(|s|\le bR\), with \(b<1\) independent of degree and polynomial. Indeed \(f(s)=H_\ell(V(p_0+s p_1))\) has degree at most \(2\ell\). Its maximum up to \(R\) is at most \(2^{2\ell}\) times its maximum up to \(R/2\), by the exterior maximum principle applied after dividing by \(s^{2\ell}\). On the smaller disk \(h\ge3/4\). Take \(2(1-b^2)<3/4\) and \(b>1/2\), since the weight in \(N_\ell\) is \(h^{2\ell}\).

For each \(|s|\le bR\) choose an independent spinor \(q_s\) so that, writing
\[
 p_s+tq_s=a(t)(p_0+\sigma(t)p_1),\qquad
 \log\frac{|a(t)|}{h(\sigma(t))}=O(|t|^2),                                 \tag{4}
\]
the estimate holds uniformly near zero. Explicitly let \(B=2\partial_s\log h(s)\) with the Wirtinger derivative, and take
\[
                       q_s=h(s)\{B(p_0+s p_1)+p_1\}.
\]
Then \(a(t)=h(s)(1+Bt)\), \(\sigma(t)=s+t/(1+Bt)\), and the linear terms cancel. There is a common positive disk for (4) with \(|\sigma(t)|<R\). Define \(u_s=\lambda_s V(q_s)\), where \(\lambda_s\) makes \(2v_s\cdot u_s=1\). It and all the frames are bounded on the smaller closed disk, since the determinants stay away from zero.

Write
\[
          H_\ell(v_s+y u_s)=\sum_{j=0}^\ell C_{\ell j}(s)y^j.
\]
We claim the uniform estimate
\[
                    |C_{\ell j}(s)|\le C_1^j N_\ell .                        \tag{5}
\]
For this, harmonicity gives the identity
\[
 C_{\ell j}(s)=\lambda_s^j
    \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
                  [t^{2j}]H_\ell(V(p_s+t q_s)).
\]
Indeed it holds for powers \((V(a,b)\cdot z)^\ell\) by the determinant formula. These span the harmonic space: restriction to the cone is injective as proved above, and the resulting powers of binary linear forms of degree \(2\ell\) span all binary forms of that degree by Vandermonde. By (4) the modulus inside the coefficient extraction is at most \(N_\ell\exp(C\ell |t|^2)\). For \(j\ge1\) use a Cauchy circle of radius \(\delta\sqrt{j/\ell}\) with fixed small \(\delta>0\). Its estimate costs at most \((C'\ell/j)^j\), cancelled to within a fixed exponential in \(j\) by \(\binom{2\ell}{2j}\ge\binom{\ell}{j}^2\) and \(\binom{\ell}{j}\ge(\ell/j)^j\). At \(j=0\) the claim is just the definition. This proves (5). The choice of the second null vector in (4) is what permits the use of one small disk instead of control at every projective null direction.

The same proof shows that outside the smaller disk, \(|H_\ell(v_s)|\le q^\ell N_\ell\) for some \(q<1\). We need also \(\|H_\ell\|_{L^\infty(S^2)}\le C^{\ell+1}N_\ell\). Cauchy bounds on \(|s|\le R/2\), where \(h\ge3/4\), bound the coefficients of the binary form in the basis \(p_0,p_1\) by \(C^{\ell+1}N_\ell\). Every real unit vector is the sum of two bounded null vectors, obtained by taking half the vector plus or minus \(i/2\) times a perpendicular real unit vector. These are \(V(p),V(q')\) for bounded spinors by the explicit parametrization. The coefficient identity in (5) for arbitrary \(p,q'\) with multiplier \(\lambda=1\), applied on the unit \(t\)-circle and summed over \(j\), proves the claimed estimate.

Hereafter fix this disk small enough that \(B_{ph}(v_s)\ne0\) for all \(|s|\le bR\). For this choose \(z_0\) with all these evaluations nonzero, using the irreducible cone and nondivisibility by \(Q\). The scalar \(h(s)\) is bounded below on the smaller disk. The letter \(R\) for the fixed disk radius will from now on be replaced by \(R_{\rm disk}\). Below \(R\) tends to infinity and denotes the modulus of \(x\). We first obtain continuation using just one disk. When continuing has been proved we will be free to use arbitrarily small such disks and to require also \(d\cdot v_s\ne0\) on their smaller disks.

### The scales and the access annulus

In (I), use the frames \(v_s,u_s\) just constructed. At \(r=y/x\), multiplication by \(x^m\) gives the limiting polynomial
\[
                     \sum_{p+h=m} y^p B_{ph}(y^2 v_s+u_s)
\]
of degree \(2m\) with leading coefficient \(B_{0m}(v_s)\). Thus there are exactly \(2m\) roots in a disk of sufficiently large fixed radius times \(1/|x|\) by Rouché. The other roots have positive scales \(r\asymp |x|^\alpha\) in the following sense, always using moduli in scale estimates. Form the upper envelope of the lines
\[
                   h+\alpha(p+2h),\qquad n\alpha,\quad \alpha\ge0.
\]
At zero the winning line has slope \(2m\) and is unique, while eventually \(n\alpha\) wins. At each positive break \(\alpha\), if the extreme winning slopes there are \(a_1<a_2\), there are \(a_2-a_1\) roots of that scale. Indeed substitute \(r=x^\alpha y\), choosing any determination, and divide by \(x\) to the power of the envelope value. On bounded annuli of \(y\) the limit is the sum of the winning monomials \(B_{ph}(v_s)y^{p+2h}\), with \(y^n\) if applicable. The other terms from \(x^{-1}u_s\) are smaller by at least a factor \(O(|x|^{-2-2\alpha})\) there. Each winning slope occurs only once. Small and large circles in \(y\), by Rouché, give the count, and the total count exhausts \(n\). All statements are uniform on the smaller closed disk, by the nonvanishing of the extreme coefficients. They remain so for any bounded family of complementary null vectors satisfying \(2v_s\cdot u=1\).

Fix one positive scale \(\alpha\). In what follows use the entire group of that scale, specified by
\[
                     c|x|^\alpha<|r|<C |x|^\alpha
\]
with bounds strictly separated from its limiting roots and all others. An average over this group counting multiplicity of an integrand holomorphic around the individual roots is holomorphic in \(x\) on the large exterior disk if the integrand is, by locally integrating against the logarithmic derivative of (I) on fixed small contours around the selected clusters. Denote the average by brackets. Define
\[
 E_\ell(s,x)=\big\langle Z_\ell(kr) H_\ell(v_s+x^{-2}r^{-2}u_s)\big\rangle,\quad
 B(s,x)=\big\langle-r p_c e^{ikd\cdot (xr^2 v_s+x^{-1}u_s)}\big\rangle .
\]
By homogeneity (2) gives the desired relation
\[
                  \sum_{\ell\ge0} x^\ell E_\ell(s,x)=B(s,x).         \tag{6}
\]
Initially use this only on a fixed large circle and its immediate neighborhood. To justify it, take the targets on a closed annulus \(R_0\le|x|\le 2R_0\), for all the selected roots and frames of the smaller disk, with \(R_0\) sufficiently large in terms of geometry. They form a compact subset on the lifted irreducible surface with \(r\ne0\). In the finite normalization of that punctured algebraic surface take a connected relatively compact open neighborhood of the inverse image and a regular starting patch on the physical positive lift. This is possible by finiteness, connectedness and local irreducibility of the normalization, by joining finitely many relatively compact neighborhoods along paths. Its closure has compact image with \(r\ne0\). Take \(\epsilon\) small enough for normal convergence on a neighborhood of that image by (1). A fixed connector from the fluid side of a small true starting chart to the end avoiding the centre exists by open connectedness with one point removed. Also choose \(\epsilon\) to miss the chart and connector. The source continuation agrees with the physical scatter near the chart, by Rellich and real continuation. The trace of (2) there vanishes and so it vanishes on the complex chart by maximal total reality. Holomorphic identity on the connected normal neighborhood gives its vanishing on the targets. This proves (6) there. The annulus and radius constraints so far depend only on geometry.

### Infinite radius from the finite annulus

For each \(\ell\) with \(N_\ell>0\) put \(h_\ell(s)=H_\ell(v_s)/N_\ell\) and \(e_\ell(s,x)=E_\ell(s,x)/N_\ell-h_\ell(s)\). For zero norm set \(h_\ell=1,e_\ell=0\). On every fixed closed annulus sufficiently far out, uniformly in \(|s|\le bR_{\rm disk}\),
\[
             |e_\ell(s,x)|\le C |x|^{-2-2\alpha}+o(1)
                               \qquad(\ell\to\infty).                 \tag{7}
\]
This follows by (5) and \(Z_\ell\to1\) on compact disks. The constant on the power term can be taken independent of the annulus and experiment, and the tail index for the small error can depend on both. Write \(\mathcal R=1/\limsup N_\ell^{1/\ell}\). By (3) take \(\epsilon\) small enough that \(\mathcal R>8R_0\). Then (6) extends to \(R_0<|x|<\mathcal R\) by (7). Increase the original choice of \(R_0\), before fixing \(\epsilon\), so the first term of (7) on this exterior is below \(1/100\).

Suppose \(\mathcal R<\infty\). For each \(j\) choose \(s_j\) attaining \(|h_j(s_j)|=1\). On taking coefficient \(j\ge L\) in (6) with that frame and dividing by \(h_j(s_j)\), the unknown tail \(N_\ell\), \(\ell\ge L\), solves the linear system with matrix
\[
               I+\left(\frac{[x^{j-\ell}]e_\ell(s_j,x)}{h_j(s_j)}
                                                          \right)_{j,\ell\ge L}.
\]
Here these functions are now held fixed. The forcing consists of the coefficients of \(B\) and finitely many subtracted terms, uniformly bounded on any fixed circle in the exterior. On either space with norm \(\sup_{j\ge L} r^j|N_j|\), \(r=3\mathcal R/4,5\mathcal R/4\), the perturbation has norm below \(1/2\) for large \(L\). Indeed take Cauchy circles of radii \(\mathcal R/4,4\mathcal R\) in (7). After weighting, the entries are bounded by \(1/50\) times \((1/3)^{|j-\ell|}\). The forcing belongs to both spaces. The inverses there give the same tail by uniqueness on the weaker space, contradicting the finite radius. Thus \(N_\ell^{1/\ell}\to0\). By the reverse estimate and (2) the real continuation and the holomorphic continuation on all \(r\ne0\) follow. In particular (2) now vanishes on the entire punctured lifted surface by identity on the normalization, including **every** root under study. The initial \(\epsilon\) is now fixed and no further choice involving \(k,d\) affects it.


### Approximation on a whole circle for every complement

Use a disk as above with \(d\cdot v_s\ne0\) on its smaller disk. Recompute \(N_\ell\) using this disk, so still \(\limsup N_\ell^{1/\ell}=0\). Set
\[
       A_s(x)=\sum_{\ell\ge0} H_\ell(v_s)x^\ell,\qquad
       M(R)=\max_{s,\ |x|=R}|A_s(x)| ,
\]
where the maximum uses the full closed disk. For each positive scale \(\alpha\), put \(\gamma=1+2\alpha\). We prove
\[
 \begin{split}
                    &\exp(cR^\gamma)\le M(R)\le\exp(CR^\gamma),\\
       &A_s(x)+ r p_c e^{ikd\cdot(xr^2 v_s+x^{-1}u)}
                              =o(M(R))                               \tag{8}
 \end{split}
\]
uniformly on the smaller disk, \(|x|=R\), for every root of that scale and **any** bounded complementary null vectors \(u\) with the stated normalization. The constants here and below can depend on the experiment, disk and bound for the complementary vectors. The use of arbitrary \(u\) will be important at multiple roots.

We give estimates for this assertion. Use
\[
                 N=\lfloor R^{\gamma-1/2}\rfloor .
\]
For \(\ell\ge N\), \(|b'|\le C R^\alpha\), we have \(Z_\ell(b')=1+O(R^{2\alpha}/N)\) uniformly. More precisely the multiplier on Taylor coefficients of degrees \(\ell\ge N\) can be replaced by
\[
      \sum_{j=0}^{\lfloor N/4\rfloor}
         \frac{(b')^{2j}}{2^j j!\prod_{a=1}^j(2\ell-2a+1)}
                                                                    \tag{9}
\]
up to a pointwise error at most \(e^{-cN\log R}\). This is Taylor expansion, since \(Z''-2\ell Z'/b'+Z=0\) with \(Z(0)=1\) fixes all coefficients below order \(2\ell+1\), and the exponential bound on the circle of radius \(N\) controls the remainder. On polynomials supported in degrees \(\ge N\) with the sup norm for \(|x|\le R\), the multiplier \(1/(\ell-a)\), \(a<N\) real, has norm at most \(1/(N-a)\). Integrate the polynomial at \(t x\) against \(t^{-a-1}\) from 0 to 1 using the bound \(t^N\) times the norm by the maximum principle. Thus (9) differs from the identity in operator norm by \(O(R^{2\alpha}/N)=o(1)\). Parameters in multipliers are frozen while the operator is applied.

First, in the averaged identity (6) with the special \(u_s\), for \(R/2\le |x|\le 2R\), (5) and (9) give \(|e_\ell|\le C R^{-1/2}\) on the tail. The same Laurent coefficient comparison as in (7) with weight \(R\) therefore absorbs the tail perturbation, using the geometric factors \(2^{-|j-\ell|}\). Since the sequence is already entire, the weighted sup norm is finite. The forcing on \(|x|=R\) is bounded by \(e^{C R^\gamma}\), by the incident exponent and the estimate \(e^{O(N\log R+R^\alpha)}\) for the low degrees from (5), the bound on \(Z_\ell\), and boundedness of \(N_\ell\). It follows that
\[
                   \sup_\ell N_\ell R^\ell\le e^{C R^\gamma}.
\]
Use this also at \(2R\). Summation gives the upper bound in (8), and after choosing \(L=\lceil C_* R^\gamma\rceil\) sufficiently large we may discard \(\ell>L\) with error \(O(e^{-R^\gamma})\) in \(A_s\) and in the exact scattered sum of (2). For the latter with arbitrary \(u=V(q')\) bounded, a bound for the angular factor is needed. Cauchy estimation in the binary identity of (5) gives
\[
 \left|[y^j]H_\ell(v_s+y u)\right|
                  \le (C\ell/j)^j N_\ell\quad (1\le j\le\ell).
\]
Indeed \(|H_\ell(V(p_s+t q'))|\le e^{C\ell |t|}N_\ell\) for \(|t|\) small by the same coordinate chart as in (4), now just using the bounded first derivative of the logarithmic weight on a slightly bigger compact subdisk. Use \(|t|=\delta j/\ell\) and \(\binom{\ell}{j}/\binom{2\ell}{2j}\le (j/\ell)^j\). Take bounded spinors \(q'\) from the quadratic parametrization. Thus the angular factor is at most \(N_\ell e^{C\ell |y|}\), after enlarging constants, where \(y=x^{-2}/r^2=O(R^{-\gamma-1})\). This and the \(Z_\ell\) bound justify the discard using \(2R\), and the same low-degree estimate also holds for arbitrary \(u\).

We next compare the middle band \(N\le\ell\le L\) with its unperturbed polynomial, simultaneously in angle and radial multiplier. Put \(K_R=M(R)+e^{C(N\log R+R^\alpha)}\), taking \(C\) sufficiently large. For fixed \(s\) and a bounded \(q'\), the polynomial
\[
             \sum_{\ell=N}^L H_\ell(V(p_s+t q')) X^\ell
\]
has norm on \(|X|\le R\) at most \(K_R e^{C L|t|}\) for small \(|t|\). Indeed write \(p_s+t q'=a p_{s'}\), with \(|a|\le e^{C|t|}\), \(s'\) in the full disk. At \(s'\) the truncated polynomial has norm at most \(K_R\) by the low and high bounds. Replacing \(X\) by \(a^2 X\) costs at most \(\max(1,|a|^{2L})\) by the exterior polynomial bound. Cauchy's estimate on \(|t|=\delta j/L\) bounds the polynomial coefficient of \(t^{2j}\) by \(K_R(C L/j)^{2j}\). For \(1\le j\le N/2\), pass to the coefficient of \(y^j\) of the angular evaluation by the multiplier
\[
          \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
         =\frac{(2j)!}{4^j j!}
                   \prod_{a=0}^{j-1}\frac{1}{\ell-a-1/2}.
\]
Its norm is bounded by \((Cj/N)^j\). Multiplying by \(|y|^j\) costs in total at most
\[
                  K_R (C L^2 |y|/(Nj))^j .
\]
These terms sum to \(o(K_R)\) since \(L^2 |y|/N=O(R^{-1/2})\). For \(j>N/2\) the single-degree angular estimate suffices, using \(N_\ell R^\ell\le M(R)\) by Cauchy estimation of \(A_s\). The sum is bounded by \(L^2 M(R)\max_{N/2<j\le L}(C L|y|/j)^j=o(M(R))\). For each fixed \(y\), (9) may now be applied to the resulting band polynomial. Its difference from the identity costs \(o(K_R)\), and the pointwise residual coefficients cost at most \(O(L e^{-cN\log R}K_R)\) by Cauchy estimation of that polynomial. Evaluate at \(X=x\) with the true \(y,r\). By the zeros in (2), uniformly on the stated set,
\[
       |A_s(x)+ r p_c e^{ikd\cdot(xr^2 v_s+x^{-1}u)}|
                     \le o(1) M(R)+e^{C(N\log R+R^\alpha)} .          \tag{10}
\]
At any fixed frame one can choose a ray and roots so the real part of the plane exponent is at least \(c R^\gamma\): take a nonzero limiting root \(\lambda\) of the winning polynomial and choose the lifted argument of \(x\) so \(ik\, d\cdot v_s\, \lambda^2 x^\gamma\) is positive real. The rescaled root approximation holds along this determination. Since \(N\log R+R^\alpha=o(R^\gamma)\), (10) proves the lower bound and hence (8). The maximum \(M(R)\) itself is attained on the smaller disk for large \(R\). Indeed outside it the low terms are negligible and the tail is bounded by \(M(R)\sum_{\ell\ge N} q^\ell\) by the strict weight margin.

There cannot be two distinct positive scales by (8) applied to both with the same \(M(R)\). Thus there is only one break, necessarily at \(\alpha=m/(n-2m)=\beta\). The envelope condition is exactly the inequalities of (II). Set \(\gamma=1+2\beta\) from now on.

### A continuous choice at maximum growth

Fix a null frame \(v_0,u_0\) with \(d\cdot v_0\) and all \(B_{ph}(v_0)\) nonzero. Use \(z_0=v_0\) for the weighted disk and choose, in (8), the arbitrary complement
\[
                            u(s)=u_0/(2v_s\cdot u_0).
\]
It is bounded on the smaller disk for small enough disk radius. As the disk radius shrinks to zero, **all** these frame pairs approach the compact set
\[
                 (a v_0,a^{-1}u_0),\qquad (1-b^2)^2\le a\le1 .        \tag{11}
\]
Here \(b\) is the fixed smaller-disk fraction. This use of arbitrary complements avoids differentiating a shrinking weight when comparing limiting directions.

On the smaller disk and \(|x|=R\), maximize the real part of the incident exponent among all large roots for this family of frames. The feasible set is compact, using closed radial inequalities at the fixed scale bounds strictly separated from the roots. All conditions and this real objective are semialgebraic in real and imaginary parts, including the rational powers of \(R\). Choose maximizing \(s(R),x(R),r_1(R)\) continuously for all sufficiently large \(R\), and list all other large roots \(r_j(R)\) at that frame and \(x\), with multiplicities, also continuously there. Indeed use all the polynomial roots as variables with elementary symmetric coefficient equations, fixing which are large and small by the uniform scale bounds. Lexicographic selection on the compact maximizing fibres is semialgebraic by quantifier elimination over the reals. A semialgebraic function of one real variable is piecewise continuous with finitely many pieces, and the bounded coordinates \(s(R),x(R)/R,r_j(R)/R^\beta\) have limits by monotonicity on a final interval. These are the usual Tarski–Seidenberg and one-variable monotonicity theorems (see e.g. Theorem 2.12 at https://www.math.ens.psl.eu/~odegaay/Freiburg.pdf for the latter).

At this maximizer the first incident term in (8) has modulus comparable to \(M(R)\). Indeed at an attaining point of \(M(R)\) all large roots give that modulus to relative error \(o(1)\), the exponential modulus was maximized, and the moduli of the prefactors are uniformly comparable on the one scale. The reverse bound follows directly from (8). Therefore (8) implies at the maximizing choice
\[
       \frac{r_j(R)}{r_1(R)}
              \exp\{ik\,d\cdot v_{s(R)}\,x(R)(r_j(R)^2-r_1(R)^2)\}
                          \longrightarrow 1.                           \tag{12}
\]
The prefactor has a finite nonzero limit. The exponent in braces must have a finite limit too: its exponential is eventually in a small disk avoiding zero and converges there, and a continuous logarithm differs from the exponent by a constant integral multiple of \(2\pi i\) on that final interval. Thus at these maximizing parameters each difference of squared radii is \(O(1/R)\), and every prefactor ratio tends to \(1\) or \(-1\). This last inference uses \(|r_j|\asymp R^\beta\).

### Passing from maximizing parameters to every generic frame

For clarity we give details of this passage. With a common denominator \(q\) for \(\beta\), let \(t=x^{-1/q}\), \(Y=t^{q\beta}r\). After multiplication by \(t^{q\beta n}\), (I) is monic in \(Y\) with coefficients polynomial in \(t,v,u\), by the envelope inequalities. Its polynomial at zero is
\[
                             Y^{2m} P_v(Y),
\]
where \(P_v\) is monic of degree \(d_0\) with nonzero constant \(B_{0m}(v)\). The nonzero root multiset varies continuously near any frame here. The frame change \((v,u)\mapsto(a v,a^{-1}u)\) is exactly \(x\mapsto ax\) in (I), so scales all nonzero limiting \(Y\)'s by \(a^\beta\) for \(a>0\), for compatible determinations.

All roots of \(P_v\) have the same square. If this fails at any eligible frame, the failure persists in a neighborhood of the compact set (11) by continuity and scaling. Use a disk small enough for all the selected frame pairs to be in this neighborhood, with a uniform separation of some two squared limiting roots by compactness. Take a converging subsequence of the maximizing frames and determinations of \(x/R\). The polynomial at \(t=0\) describes the whole limit multiset, contradicting (12). This proves the assertion. The winding \(t\mapsto e^{2\pi i/q}t\) rotates that limiting multiset by \(e^{2\pi i\beta}\), since \(x\) is unchanged. Hence \(2\beta\) is an integer. Denote the common nonzero square by \(\Lambda(v)\), a polynomial in the coefficients by Newton's identity for the sum of squares divided by \(d_0\). Locally choose \(\lambda=\sqrt{\Lambda(v)}\). The two groups near \(\lambda,-\lambda\) are separated from zero and each other, with constant counts locally, allowing one empty group.

Consider now
\[
   c_j(t)=t^{-q\gamma}(Y_j^2-\mu(t)),\qquad
              \mu(t)=d_0^{-1}\sum_{\text{large}} Y_j^2 .
\]
These numbers are precisely \(x(r_j^2-\overline{r^2})\). Their elementary symmetric functions over all large roots are meromorphic in \(t\) at zero with uniformly bounded possible pole orders, and with coefficients holomorphic locally in the frames. Indeed the symmetric functions in the unscaled roots of the separated group, here meaning the \(Y_j\)'s before division by the power of \(t\), are holomorphic by power-sum contour integrals with the logarithmic derivative. Subtracting the mean and dividing by the displayed powers gives the assertion. The same statements hold inside either sign group with the chosen local square root.

No symmetric function over the whole large group has a pole. Otherwise choose the highest pole order for that function over the eligible frames, at a frame where the corresponding coefficient does not vanish. Its nonvanishing persists along (11) by the exact change \(x\mapsto ax\): the offsets are then multiplied by \(a^{-1}\) after that substitution. It persists uniformly in a small neighborhood of (11), with all higher polar coefficients identically zero. Thus that function would diverge at every frame in the associated sufficiently small disk as \(t\to0\), contradicting bounded offsets at the maximizing choices by (12). The argument is uniform because the lower coefficients and analytic remainder are bounded near this compact set by the same fixed separating contours locally and a finite cover. Consequently all offsets are bounded locally uniformly by the monic root bound. This proves (III) and removes the possible poles inside either sign group as well. The two limiting multisets of offsets are therefore continuous in frames with the local labeling, since their monic polynomials have continuous limiting coefficients.

For each fixed determination of the limiting sign labels, (IV) must hold for every pair of limiting offsets. In fact the maximum absolute discrepancy in (IV) over the finite multiset is continuous locally, is unchanged by simultaneously switching the group labels, and is invariant under (11) by the inverse scaling of offsets. If it is positive at some eligible frame, it stays bounded below on a sufficiently small associated disk. Along the maximizing choices pass to a converging subsequence of frames and the finitely many labeled offsets. By (12) and division for two indices, all pairs in that limit satisfy (IV). Multiset continuity includes every pair, giving a contradiction.

Finally, if \(\beta\) is a nonintegral half-integer choose \(q=2\). Replacing \(t\) by \(-t\) leaves \(x\) fixed and sends \(Y\) to \(-Y\) for the identical physical roots. The offsets are unchanged, so the two limiting sign groups are both nonempty and have identical offset multisets. Taking an identical offset from each in (IV) gives \(1=-1\). This proves integrality. Now \(q=1\) suffices and all asserted multiset limits hold without any fractional cover. The proof is complete.


## Module VII

# Only the polar case can survive two stationary phases at the vertex of a wall

## Statement

Use the hypotheses, notation and two signs in the Appendix. Assume also that the \(B_{ph}\) are real. In particular \(H=B_{0m}\) is nonzero, \(\gamma=2m+1\), \(P(v)=(d\cdot v)H(v)^2\), and the two analytic sums meet their actual incident plane conditions on the lift. Consider the first angular equation of the lift at \(r=0\), namely
\[
        f_0(\omega)=\sum_{p+h=m} B_{ph}(\omega),\qquad
            \omega\cdot\omega=1 .
\]
Only the second of the following alternatives can hold as polynomial identities on this complex unit quadric:
\[
 \begin{array}{ll}
   f_0(\omega)=C\displaystyle\prod_{j=1}^m (e_j\cdot\omega),
         &e_j\in S^2,\ e_j\perp d,\\[4pt]
   f_0(\omega)=C (d\cdot\omega-1)^j(d\cdot\omega+1)^{m-j},
         &0\le j\le m .
 \end{array}                                                         \tag{1}
\]
Here \(C\) is nonzero real. In the first alternative the multiset of complex projective null zeros of \(P\) is preserved by reflection in each of the indicated real meridian planes. The second requires \(H(v)\) proportional to \((d\cdot v)^m\) on the null cone. In particular this is a condition on a homogeneous term of a lifted equation and does not assume the actual real wall contains planar patches.

## Proof

Use the directional and angular mean estimates in the Appendix. We give details of the angular geometry and the degenerate stationary case. Work in an orthonormal real frame with \(d=e_3\). The first angular equation is nonconstant because its degree-\(m\) spherical harmonic is nonzero. Consider any irreducible complex curve of its zeros on the smooth affine quadric. At each point \(\omega\) there is a convergent Puiseux arc \(\omega(t)\) with \(\omega(0)=\omega,\ F(t\omega(t),t)=0\). Indeed divide by \(t^m\) and restrict to a complex disk through \(\omega\) in the quadric on which \(f_0\) has an isolated zero there. Weierstrass preparation and the convergent plane curve parametrization theorem give the claim. One can choose bounded Puiseux lifts \(p(t),q(t)\) with \(\omega(t)=V(p(t))+V(q(t))\): decompose the unit vector into halves plus and minus \(i/2\) times a locally holomorphic perpendicular unit vector, then lift the two nonzero null vectors by local square roots. We reserve \(s\) for the projective coordinate on the spinor line.

### The angular rational function

Write
\[
       v(s)=V(1,s),\qquad A(s)=d\cdot v(s)=2s,\quad
       G(s)=A(s)H(v(s))^2,\qquad D(s)=2v(s)\cdot\omega.
\]
They stand for binary forms of degrees \(2,2\gamma,2\) for \(A,G,D\), respectively. At \(t=0\) in the angular integral use \(y=e^{2i\theta}\). The direction of the spinor \(p(0)\cos\theta+q(0)\sin\theta\) gives a Möbius map from \(y\) to \(s\), since \(p(0),q(0)\) are independent. If \(v_0(\theta)\) is the null vector in the Appendix, \(v_0(\theta)\cdot\omega=1/2\), so
\[
                v_0(\theta)=v(s)/D(s),\qquad
                f(y)=P(v_0(\theta))=G(s)/D(s)^\gamma .               \tag{2}
\]
The two zeros of \(D\) are distinct and correspond to zero and infinity of \(y\), as is also seen by taking the square of the first component of the spinor, equal to \(1/D(s)\) on the finite chart. Differentiating the projective coordinate gives \(ds/d\theta=c_0 D(s)\) with \(c_0\ne0\) fixed for a given frame.

Reality of the coefficients means that the zeros of the binary form \(G\) occur in equal-multiplicity pairs under \(s\mapsto-1/\bar s\), since these parameters describe conjugate projective null vectors. There is no fixed point. Thus each has multiplicity at most \(\gamma\), and equality implies \(G\) is proportional to \(A^\gamma\) because both polar roots occur. Hence \(f\) has poles at both ends in \(y\) except possibly when \(G\propto A^\gamma\) and \(D\) has a polar root. The latter condition is \(d\cdot\omega=\pm1\), by the unit equation.

Work temporarily on a nonconstant analytic arc of the angular curve on which there are two poles. At generic points, the nonzero finite critical values and their critical points can be labeled holomorphically with fixed multiplicities and fixed coincidences of values. One can take a local parameter on the regular locus of the algebraic curve, remove identically repeated factors of the rational derivative over its function field, and avoid zeros of the discriminants and relevant nonidentically zero differences on smaller charts. Only local arcs are needed. For a group with the same critical value choose a common \(\gamma\)-th root of that value and multiply \(D\) by it to obtain a quadratic \(Q_0(s)\). At each critical point choose the branch of \(g=G^{1/\gamma}\) agreeing with \(Q_0\) there. These points are finite nonzero \(s\), since \(A\) has its zeros at zero and infinity and neither can give a finite nonzero value in the two-pole case. If the critical order is \(j\), using order 2 for an ordinary stationary point, then \(g-Q_0\) has order \(j\) there. Differentiating with respect to the parameter of the arc, the quadratic \(\dot Q_0\) vanishes at this point to order at least \(j-1\). It is not identically zero for a regular parametrization, since \(\dot\omega\) cannot be proportional to \(\omega\) for a nonsingular parametrization on the unit quadric. The sum of the \(j-1\) in a group is therefore at most two. This leaves a single simple point, two simple points or a single cubic point.

### A separating contour

The rational function \(f\) with two poles has a positive finite level \(M\) at which the components about the two poles first join as the modulus level is lowered. In detail, every component of \(\{|f|>h\}\) on the projective sphere contains a pole by the maximum principle. At large positive \(h\) there are two components, at small \(h>0\) only one (join the poles by a path missing the zeros). Joinability is monotone in \(h\) and open at each finite value, by compactness of a joining path. At the threshold \(M\) the open superlevel still has two components and their closures intersect. Indeed \(\{|f|\ge M\}\) is connected by nested compact intersections from below and is the closure of the open superlevel by the open mapping theorem. A meeting point must be critical, since at a regular level point the high side is locally connected. Near a critical point at level \(M\), use an analytic coordinate \(u\) with
\[
                           f=f_j \exp(u^j)
\]
by taking a root of a local logarithm; here \(f_j\) is the value at the point. There are \(j=2\) or \(3\) high sectors, labeled by the component they belong to, and \(j\) intervening low sectors.

There is an oriented cycle homologous to the positive circle in \(\mathbb C^*\) lying in \(|f|<M\) except at the meeting points, with exactly one passage through each such point. We explain the construction to fix the local multiplicities. Start with the oriented boundary of the component about zero. Away from the finitely many critical points it consists of regular arcs and circles. There are finitely many by the local models and compactness after removing small coordinate disks about the critical points. Its oriented class is the positive circle: truncate the region about zero by deleting a little disk at zero and cut off the sectors in the small critical disks using the corresponding boundary arcs, then use the boundary of that region. Push the regular level curves slightly into the low side. In each critical disk there are two oriented ends per high sector of the chosen color. Join the ends bounding a low sector between two high sectors of this same color directly in that low sector. If all colors agree this uses all ends, or there were no such ends. If both colors occur there are exactly two color transitions because \(j\le3\). This leaves two ends, one in each of two distinct low sectors. Join them through the critical point along the two central descending rays there. These pairings respect orientation by the boundary orientation of the high sectors. They change no homology class, since the replacements with the same boundary are inside disks away from either pole. The construction permits a finite sum of closed contours; all the angular integral identities apply to that cycle by linearity and its homology. Regular joining arcs may be kept a positive distance below the threshold off any prescribed small neighborhoods of the meeting points.

Choose a meeting value \(f_j\) and rotate \(ik e^{i\gamma\phi} f_j\) to be positive real. On this contour the real maximum for the positive sign occurs exactly at the passages with this value. If these are simple, the straight descending rays give the regular strictly quadratic maximum required by the Appendix. The single simple case is excluded there, and a pair obeys (5) of the Appendix. We next exclude a cubic passage, for which there is only one passage with this value.

### A cubic passage

We supply the needed deformation argument since a splitting cubic need not have uniformly separated ordinary saddles. All integrals here are of the exact angular function, and the analytic relative estimates from the Appendix are used only where the leading real exponent is strictly positive. Outside the neighborhood of the selected point the upper bound (3) of the Appendix gives a strictly smaller exponential rate, also for small fixed perturbations of \(\phi\). For the negative sign use \(\phi+\pi/\gamma\) in place of \(\phi\), leaving the limiting exponent unchanged.

At the central direction write the holomorphic phase, with \(t=1/x\), as
\[
          h_t(\theta)=ik e^{i\gamma\phi} t^\gamma
                           \Psi(v_t(\theta),1/t).
\]
It depends holomorphically on a small Puiseux parameter and has a cubic stationary point at the limit with positive real value. In an analytic coordinate \(w\) depending holomorphically on that parameter it is
\[
                        h_t=C(t)+w^3/3-\nu(t)w,\qquad \nu(0)=0.       \tag{3}
\]
For justification first reduce the initial germ to \(C(0)+w^3/3\) by a local cube root. On a small closed coordinate disk use the Banach algebra of functions continuous there and holomorphic inside. The map taking a scalar constant, a scalar linear parameter, and a varying coordinate function to the right side of (3) has invertible differential at the initial values: the linearization sends \((c,a,b)\) to \(c-aw+w^2 b(w)\). Its inverse is bounded by Cauchy estimates at zero and the maximum principle after division by \(w^2\). The analytic implicit function theorem gives the assertion, shrinking the disk to keep a nonsingular coordinate. By cube-root rotation and choice of orientation arrange the two descent rays to have arguments \(-\pi/3,\pi/3\). At \(t=0\) the logarithmic coordinate construction of the contour gives these straight rays also in the new coordinate near zero, since the value difference there is real negative. At small \(t\) use those same rays in the moving coordinate and connect the outer ends by small arcs in the strict-loss region.

At \(\arg x=\phi\) for the positive sign or \(\arg x=\phi+\pi/\gamma\) for the negative sign, the exponential is \(e^{R^\gamma h_t}\). The local multiplier after taking out \(p_\sigma x^m R^{\gamma/2}\), including the angular differential in the coordinate \(w\), is holomorphic, uniformly bounded and tends locally uniformly to a function nonzero at zero. This follows from (4) of the Appendix, since \(P\ne0\) and \(H\ne0\) there. Use \(\lambda=R^\gamma\) and \(z=\lambda^{2/3}\nu(t)\).

If \(z\) is bounded, on scaling \(u=\lambda^{1/3}w\) the integral after removing \(e^{\lambda C(t)}\), the indicated prefactor and \(\lambda^{-1/3}\), tends to a fixed nonzero factor times
\[
             I(z_*)=\int_{\infty e^{-i\pi/3}}^{\infty e^{i\pi/3}}
                             e^{u^3/3-z_* u}\,du,
                  \qquad z_*=\lim z .
\]
Use the two rays via zero, dominated after scaling by \(C e^{-|u|^3/3+C|u|}\). Existence of the limit follows from the Puiseux expansion on the fixed ray. For the opposite sign the limit is either also zero argument or \(e^{-2\pi i/3}z_*\), since a nonzero limit requires the leading term of \(\nu\) to have power \(2\gamma/3\) in \(t\). Continue the same Puiseux parameter through this change of argument. These two integrals cannot both vanish. Indeed \(I''=z I\) by integration by parts, and \(I(0),I'(0)\) are nonzero by direct integration on the rays (the multipliers of the positive real integrals are \(2i\sin(\pi/3),-2i\sin(2\pi/3)\)). Thus \(I(z)\) and \(I(e^{-2\pi i/3}z)\) solve the same equation with nonzero constant Wronskian. For one sign there is an exponentially growing integral, contradicting the bounded exact right side in (11) of the Appendix.

If \(|z|\to\infty\), perturb \(\arg x=\phi+\delta\) by an arbitrarily small fixed amount for the positive sign. The phase in (3) gains the factor \(e^{i\gamma\delta}\); rotate \(w\) by \(e^{i\gamma\delta/3}\) to restore the cubic normalization. The effective \(\nu\) becomes \(e^{2i\gamma\delta/3}\nu(t)\) with \(t=R^{-1}e^{-i(\phi+\delta)}\). Its limiting argument has nonzero slope in \(\delta\), because the leading power of \(\nu\) is less than \(2\gamma/3\). Choose the perturbation so the effective \(\nu\) avoids the negative real ray by a fixed angle. Retain the same notation after this rotation, with the constant also rotated. Use \(b=\sqrt{\nu}\) of positive real part, so \(\Re b\gtrsim|b|\), \(\lambda |b|^3\to\infty\), \(b\to0\). Use the line \(w=b+i y\) for \(|y|\le r\), with \(r\) fixed small. The polynomial relative to its value at \(b\) there is exactly
\[
                              -b y^2-i y^3/3 .
\]
Here the two ends can be connected to the original outer descent rays keeping the real part below that saddle value by at least \(c|b| r^2\), with \(c>0\) fixed for small \(t\). Explicitly start at \(b\pm i r\) and turn on its circle toward the ray of angle \(\pm\pi/3\). At the start the angle lies inside the corresponding descent sector by at least \(c'|b|/r\); the real cubic is negative with magnitude at least \(c''|b| r^2\) throughout this turn. The linear term is \(O(|b|^2 r)\) and the saddle correction \(O(|b|^3)\). Join by short radial segments on the rays and in a fixed strictly descending sector at their outer ends, allowing for the small rotation. These deformations are in the holomorphic coordinate disk and can be made in the region where the leading real phase is positive. All connecting pieces are negligible since \(\lambda|b|r^2\) grows at least as fast as a fixed multiple of \(\lambda^{2/3}\) eventually. On the line scale \(y=(\lambda |b|)^{-1/2}Y\). The cubic term in the exponential tends to zero on bounded intervals, and the complex Gaussian, with coefficient \(b/|b|\) tending to a point of the open right half-plane, has a nonzero integral by Gaussian domination. The multiplier tends to a nonzero value on this scale. Thus the saddle contributes an exponential of strictly positive leading rate times a nonzero factor on this scale. All parts outside the chart have a fixed exponential loss. This contradicts (11) again, proving exclusion of a cubic passage.

### The paired critical points

On the generic parameter arc considered above we now have, at every angular point, a pair of distinct simple critical points \(s,t\) of the same value satisfying (5) of the Appendix. In the next computation \(t\) denotes a **second projective coordinate**, not the small radius. On a smaller arc choose one pair for which those identities hold identically. This is possible because there are finitely many holomorphic label pairs locally, and a finite union of discrete zero sets cannot cover an open parameter disk. Write \(g_1,g_2\) for the two branches of \(G^{1/\gamma}\) at \(s,t\) chosen above and \(Q_0\) for their common tangent quadratic. The second derivative relation of (5) becomes
\[
          A(s)(g_1''(s)-Q_0'')=A(t)(g_2''(t)-Q_0'').                  \tag{4}
\]
Indeed at either point the projective second derivative of \((g/D)^\gamma\) is \(\gamma (Q_0/D)^{\gamma-1}(g''-Q_0'')/D\). To change to \(\theta\) multiply by \(c_0^2 D^2\), since the first derivative vanishes. Also \(d\cdot v_0=A/D\). The remaining factors are common and nonzero.

The exact integral identity for a quadratic derivative gives
\[
              2(g_2(t)-g_1(s))=(t-s)(g_1'(s)+g_2'(t)).
\]
Since \((g_2'(t)-g_1'(s))/(t-s)=Q_0''\), differentiation along the parameter arc gives
\[
               (g_1''(s)-Q_0'')\,ds+(g_2''(t)-Q_0'')\,dt=0 .
\]
The coefficients are nonzero by simplicity. Using (4) gives \(ds/s+dt/t=0\), hence \(st=C_0\ne0\). Neither point can be constant, since then both would be and the two tangencies would fix \(Q_0\), contrary to variation of \(\omega\). Use \(s\) as parameter after shrinking. Set
\[
                   W(s)=g_1(s)-s^2 g_2(C_0/s)/C_0 .
\]
The quadratic identity just given yields \(W'=2sW/(s^2-C_0)\), so \(W=K(s^2-C_0)\) with a constant \(K\). We show \(K=0\). Otherwise continue the additive identity on paths avoiding the zeros and poles of both radicands. If either branch changes on a based loop, it changes by a constant root of unity. Subtracting the identities forces both changes nontrivial and forces the two summands to be proportional. The original nonzero polynomial difference then makes both single valued, a contradiction. Thus \(G\) is the \(\gamma\)-th power of a polynomial up to a constant: every zero multiplicity is divisible by \(\gamma\) by small loops, with the same true at infinity in the binary form. The two polar zeros then give \(G\propto A^\gamma\). Each branch is proportional to \(s\) in its own argument, so \(W\) is proportional to \(s\) and cannot equal the proposed nonzero quadratic. This proves \(K=0\).

Consequently the quadratic \(Q_0\) is itself invariant under \(Q_0(s)\mapsto s^2 Q_0(C_0/s)/C_0\): the two quadratics have identical values and first derivatives at the two points by the branch identity. In particular \(D\) has this same symmetry. The relation between its constant and quadratic coefficients reads
\[
                    \omega_1+i\omega_2=-C_0(\omega_1-i\omega_2).       \tag{5}
\]
The entire irreducible angular component is in this plane by identity. Raising the relation between the \(g_i\)'s to the power \(\gamma\) shows that the projective roots of \(G\) are preserved with multiplicities by \(s\mapsto C_0/s\).

If \(G\propto A^\gamma\), the equality \(W=0\) requires the two linear branches \(g_i\) to have identical coefficients. A quadratic tangent to this same linear polynomial at two distinct points coincides with it, which is impossible for a simple stationary pair. Thus this case admits no arc with two poles. Otherwise the zero multiset of \(G\) has a nonempty finite set of nonpolar roots. Composing the symmetry \(s\mapsto C_0/s\) with its conjugate by \(s\mapsto-1/\bar s\) gives a dilation with modulus \(|C_0|^2\) or its inverse, preserving that set. Hence \(|C_0|=1\). With \(C_0=-e^{2i\alpha}\) for real \(\alpha\), (5) is the complexification of the real meridian through the horizontal direction \((\cos\alpha,\sin\alpha)\). Reflection in this meridian acts on projective null directions by exactly \(s\mapsto C_0/s\), as is seen from \(v_1+i v_2=-2s^2,\ v_1-i v_2=2,\ v_3=2s\) for \(v=v(s)\).

### Factorization of the first angular equation

When \(G\) is not proportional to \(A^\gamma\) every component has the two-pole property. Each therefore lies in one of the real meridian planes just proved, and equals its intersection with the complex unit quadric since that intersection is an irreducible conic. The linear form of such a plane divides \(f_0\) in the quadric coordinate ring, as the plane ideal there is prime. Divide by these forms repeatedly. When \(G\propto A^\gamma\), necessarily \(H\) is proportional to \((d\cdot v)^m\) on the cone. Each component must lie on one of the two exceptional polar latitudes. Each latitude consists of two complex lines interchanged by real conjugation. Since \(f_0\) is real, presence of either forces both, so the latitude equation divides \(f_0\) in the coordinate ring: its quotient ring is reduced, given by \(\omega_1^2+\omega_2^2=0\) in the two remaining variables. Division by this real form leaves a real quotient.

For completeness the intrinsic polynomial degree on the affine quadric is additive on products because the leading relation is the irreducible quadratic \(Q\): reduce a top term divisible by \(Q\) using \(Q=1\), until the highest class is nonzero modulo \(Q\); those classes multiply in a domain. Hence the only units are constants. Any nonconstant remainder has zeros by the Nullstellensatz and has a curve of zeros by the hypersurface dimension theorem on the smooth affine quadric. Thus the divisions continue to a constant, removing exactly \(m\) linear factors since the top nonzero harmonic of \(f_0\) has degree \(m\). This proves the preliminary alternatives in (1).


### Removing the meridian alternative

Assume (1) of the meridian or polar proof in its meridian case with all its hypotheses, and retain the paired simple critical branches and polar agreement established in its proof and Appendix. Then this alternative is impossible.

Choose coordinates \(d=e_3\) and one of the meridians \(\omega_1=0\). On an open arc \(\omega=(0,b,c)\), \(b^2+c^2=1\), \(bc\ne0\), the two stationary directions are related by reflection across the meridian, as proved by the reciprocal relation \(st=C_0\). Use the open arc with the same two holomorphically labeled saddles at which polar agreement holds, or the infinite set with an interior accumulation of angular points for a fixed pair. In the latter case all meromorphic identities below follow by that accumulation. To select the small-radius germ at each such point use
\[
 \omega(w,b)=(w,b,c(w,b)),\qquad c(w,b)^2=1-b^2-w^2,\qquad c(0,b)=c,
 \quad f(t,\omega)=t^{-m}F(t\omega,t).
\]
The latitude coordinate here is \(c\). Weierstrass preparation gives a Puiseux root \(w(t)\to0\) of \(f(t,\omega(w,b))=0\), keeping \(b\) fixed: the first coefficient has a finite positive order along this transverse disk, even for a repeated meridian. The paired saddles and their phase match can be taken using these very arcs in the contour proof.

On the null cone \(H\) equals a nonzero constant times the product of the horizontal meridian factors, by retaining the highest spherical degree in (1) (a top difference vanishing on the unit quadric is divisible by \(Q\) at highest degree). Use projective vectors \(v_\pm=(\pm X,Y,1)\), \(X^2=-1-Y^2\), at the two directions. They have nonzero last coordinate since \(P\ne0\), and \(X\ne0\) since they are distinct. By reflection symmetry
\[
                g(Y)=P(v_+)=P(v_-)
\]
is a polynomial of degree \(2m\) with nonzero leading coefficient. Indeed the horizontal product squared is unchanged by reflection (the multiset is invariant by (1) and the null-zero reflection law), and no real horizontal factor vanishes at \((\pm i,1)\). The normalized leading phase is
\[
           \frac{g(Y)}{[2(\pm Xw+Y b+c(w,b))]^\gamma}.
\]
At \(w=0\) stationarity implies
\[
                   \frac cb=T(Y)=\gamma\, g(Y)/g'(Y)-Y .
\]
This is nonconstant with \(T(Y)\sim Y/(2m)\) at infinity. The chosen parameters therefore lie on a nonconstant algebraic curve finite over a generic \(Y\), using \(b^2=(1+T^2)^{-1},\ c=b T\) and the equation for \(X\). Pass to an irreducible component containing an accumulating set and use its smooth projective model. It has a point over \(Y=\infty\). At such a point \(b\to0,\ c\to\pm1,\ bY\to 2m c,\ b X\to\pm i\,2m c\).

Continue the full stationary values of the two phases
\[
         t^\gamma\Psi\left(\frac{v_\pm}{2(\pm Xw+Y b+c(w,b))},1/t\right)
\]
by solving the critical equations in the variable \(Y\) at fixed \(w,b,t\), one branch at each of the starting directions. At generic parameters the two Hessians are nonzero. Denote the difference of their stationary values by \(J(w,b,t)\). This is a local analytic function at \(w=t=0\) with algebraic Taylor coefficients meromorphic on the curve (use the implicit recurrence with nonzero Hessian and the rational recursion for the simple large root). In particular no choice of a varying contour is required for the algebraic continuation of each coefficient. The derivative \(J_w(0,b,0)\ne0\) because the two denominator derivatives are \(2X,-2X\), the stationary values are nonzero and the stationarity removes derivatives of \(Y\). The unique analytic root \(w_*(b,t)\) with zero constant term has meromorphic coefficients as well. Equality of polar parts on the chosen Puiseux arc gives \(J(w(t),b,t)=O(t^\gamma)\). Thus \(w(t)-w_*(b,t)=O(t^\gamma)\) by simple division. Consequently the coefficients of degrees less than \(\gamma\) in \(f(t,\omega(w_*(b,t),b))\) vanish identically on this curve, first by the accumulating set and then meromorphic identity. All these steps can start in an open arc of simple labels, with an accumulation point away from the poles of the fixed finite recurrences.

We evaluate this last identity at a point over \(Y=\infty\). Change the local stationary variables to \(y=bY,\ x'=bX\) with \(x'^2=-b^2-y^2\), and \(w=b u\). The normalized null vector is
\[
                  v=\frac{(\pm x',y,b)}{2b(\pm x'u+y+c(bu,b))}.
\]
Write \(\hat v=bv\), holomorphic near the limiting parameters and with \(H(\hat v)\ne0\) there. Its last coordinate vanishes to first order in \(b\), and \(d\cdot v\) stays finite nonzero. The phase multiplied by \(b^{2m}\) is holomorphic at \(b=0\). In detail, to compute \(t^\gamma\Psi\), put \(r=t^{-m}L\) on the outer branch and omit the complement in \(F\) as it affects no polynomial part. The determining equation, after multiplication by \(t^{m\gamma}\), is
\[
             L^\gamma+\sum t^{a_{ph}} L^{p+2h} B_{ph}(v)=0,
             \qquad a_{ph}=m(\gamma-p-2h)-h\ge0 .
\]
Writing \(L=b^{-m}\hat L\) and multiplying by \(b^{m\gamma}\) replaces \(v\) by \(\hat v\) and \(t\) by \(tb\) exactly. The nonzero root at \(tb=0\) is \(-H(\hat v)\) and is simple. The scaled phase is the Taylor truncation through degree \(\gamma\) in \(t\) of \(d\cdot v\,\hat L^2\); this proves holomorphy. At \(b=u=t=0\) the dependence on \(y\) is a nonzero constant times \(y^{2m}/(y+c)^\gamma\). It has a simple stationary point at \(y=2m c\). Both limiting values coincide there and the derivative of their difference in \(u\) is nonzero by the opposite nonzero \(x'\)'s. The two implicit recurrences are therefore regular in these coordinates through \(b=0\). By local uniqueness on the punctured overlap \(w_*(b,t)=b u_*(b,t)\) with \(u_*\) holomorphic near the limiting parameters. All its coefficients in \(w_*\) tend to zero.

It follows that \(f(t,(0,0,\pm1))\) has its coefficients of orders below \(\gamma\) all zero for the limiting sign. But \(f\) has coefficient one at \(t^{m+1}\), since \(p+h\le 2m\) for every lower term. As \(m+1<2m+1\), this is impossible. This concludes the meridian exclusion.





## Module VIII

# Excluding polar vertices by the first angular perturbation

## Statement

Assume the analytic hypotheses (1) and (2) of the directional estimates in the Appendix, with \(m\ge2\), the polynomial \(F\) real and all its terms as specified there. The polar alternative
\[
 f_0(\omega)=C (d\cdot\omega-1)^{J_+}(d\cdot\omega+1)^{J_-},
 \quad J_++J_-=m,\qquad C\ne0                                      \tag{1}
\]
on the unit quadric is impossible. Here \(f_0\) is the constant term in \(t\) of \(f(t,\omega)=t^{-m}F(t\omega,t)\). Thus the analytic hypotheses cannot hold in this polar case. The result uses the two signs of a fixed plane. No claim is made here about general walls with no such polynomial or point continuation.

## Proof

Take \(d=e_3\); write \(z=\omega_3\), \(\eta=(\omega_1,\omega_2)\), \(\eta\cdot\eta=1-z^2\). All angular polynomials are restricted to the complex unit quadric. The hypotheses give
\[
                f(t,\omega)=\sum_{j=0}^{m} t^j f_j(\omega)+t^{m+1},
        \qquad \deg f_j\le m-j ,
\]
because \(p+h=m+j,\ p+2h\le2m\) for each term contributing to \(f_j\). For each \(j\) there is at most one term in any harmonic degree, so \(f_j=0\) identically means that all those \(B_{ph}\) vanish. The top harmonics give \(H(v)=C(d\cdot v)^m\) on the null cone, by taking leading forms modulo \(Q\). In this proof we use the estimates (3), (4) and exact angular integral (11) of the Appendix.

### Small arcs at a pole

Write \(j_0\ge1\) for the first nonzero index after the constant term, counting the monic term as \(f_{m+1}=1\). Uniformly for \(H(v)\ne0\) on compact sets,
\[
   t^\gamma\Psi(v,1/t)=P(v)+O(t^{j_0}),\qquad
                P(v)=C^2(d\cdot v)^\gamma,\quad \gamma=2m+1.          \tag{2}
\]
Indeed put \(r=t^{-m}L\) in the large-root computation in the Appendix and ignore the complement to compute the polynomial part. The exponent for a lower term \(B_{ph}\) in the normalized equation is \(a=m(\gamma-p-2h)-h\). With \(j=p+h-m\), one has
\[
                    a-j=(m+1)(2m-p-2h)\ge0 .
\]
Thus for \(j=0\) the nonleading terms have exponent at least \(m+1\); the nonzero leading root is \(-H(v)\), simple. In particular if \(j_0=1\), the coefficient of \(t\) in (2) is exactly \(2(d\cdot v)H(v) B_{2,m-1}(v)\), interpreting a missing term as zero. This follows by dividing the equation at leading order by \(L^{2m}\), since the term with \(a=1\) must have \(p+2h=2m\).

Let \(\varepsilon=\pm1\) with \(J=J_\varepsilon>0\) and take the local branch \(z=\varepsilon\sqrt{1-\eta\cdot\eta}\). In the angular mean at \(\omega=(\eta,z)\) choose an analytic frame so that
\[
    v_\eta(\theta)|_{\eta=0}=(i e(\theta),\varepsilon)/2,
      \qquad d\cdot v_\eta(\theta)
           =\frac{\varepsilon}{2}(1-i\eta\cdot e(\theta))+O(|\eta|^2).
                                                                         \tag{3}
\]
Here \(e(\theta)\) runs around the horizontal unit circle once as \(\theta\) runs through a period \(\pi\). The notation \(v_\eta\) denotes the null vector in the integral, unrelated to a unit tangent on the real wall. To check the choice, at the pole decompose \(\omega\) as the sum of \((\pm i e_1,\varepsilon)/2\) and lift each by \(V\). The cross term in \(V(p\cos\theta+q\sin\theta)\) is perpendicular to both and has the required imaginary length by nullity. Changing a spinor sign chooses the orientation. Transport an orthonormal frame by an analytic complex orthogonal transformation taking the pole to \(\omega\), for instance by orthogonalization, and lift the two transformed null vectors continuously by local roots. This gives the same transported angular parametrization by the cross-term identity. The derivative of its vertical coordinate follows directly from \(2v_\eta\cdot\omega=1\) and \(z=\varepsilon+O(|\eta|^2)\). We use \(y=e^{2i\theta}\) with an orientation for which \(e=( (y+y^{-1})/2,(y-y^{-1})/(2i))\). All expansions hold on compact subsets of \(0<|y|<\infty\).

There cannot be a Puiseux solution of \(f=0\) at this pole with
\[
        \eta(t)=t^\alpha u+o(t^\alpha),\qquad
                  0<\alpha<j_0,\quad u\cdot u\ne0.                     \tag{4}
\]
Indeed the limiting phase in (2) is the nonzero real constant \(P_0=C^2(\varepsilon/2)^\gamma\). Its first variation is \(t^\alpha(-i\gamma P_0 u\cdot e(\theta))\). The Laurent polynomial in parentheses is \(a y+b/y\) with \(ab\ne0\). On the circle \(|y|=\sqrt{|b/a|}\) it is a nonzero complex constant times a real cosine. Select a fixed ray \(x=1/t=R e^{i\phi}\) and the positive sign such that \(\Re(ik e^{i\gamma\phi}P_0)>0\) and the real part of the rotating coefficient of the cosine after multiplication by \(ik e^{i(\gamma-\alpha)\phi}\) is nonzero. This is possible on every open interval of admissible angles, choosing a continuous Puiseux determination. After removing the common exponential \(\exp(ik P_0 x^\gamma)\), the integral has a single ordinary stationary maximum at scale \(R^{\gamma-\alpha}\). For precision, the normalized nonconstant phase
\[
       t^{-\alpha}\big(t^\gamma\Psi(v_\eta,1/t)-P_0\big)
\]
is holomorphic in a Puiseux parameter near the fixed circle and converges with derivatives to the indicated cosine. The maximum continues by the implicit function theorem. Move its short contour segment to the nearby saddle, keeping endpoints joined in the strict-loss region. The strict negative real second derivative persists; scale the real parameter by \(R^{-(\gamma-\alpha)/2}\) to get the nonzero Gaussian contribution as in (12) of the Appendix. After extracting \(p_\sigma x^m R^{\gamma/2}\), the multiplier in (4) of the Appendix tends to a nonzero **constant** over the circle and the nearby deformations, by (3) above. The full leading real exponent stays uniformly positive so the relative estimate applies on all these pieces. Outside the maximum chart one loses a fixed positive multiple of \(R^{\gamma-\alpha}\) in the real exponent, after extracting the common factor. This contradicts the \(O(|t|)\) right side of (11) in the Appendix.

At the pole the order of \(f_j\), for each \(1\le j\le m+1\), must consequently satisfy
\[
              \operatorname{ord}_{\eta=0} f_j\ \ge\
                             2J-j/j_0.                                \tag{5}
\]
Indeed restrict to \(\eta=s u\) on a generic line with \(u\cdot u\ne0\), preserving the orders of all nonzero coefficients. The equation has order \(2J\) in \(s\) at \(t=0\), hence by preparation a unit times the product of \(2J\) factors \(s-s_i(t)\), with convergent Puiseux roots. Each root has order at least \(j_0\) by (4), allowing identically zero roots. The coefficient of \(s^i\), \(i<2J\), therefore has order in \(t\) at least \(j_0(2J-i)\), also after multiplication by the unit. This proves (5). For \(J=0\) the inequality holds without an argument.

In particular \(f_{j_0}\) has orders at least \(2J_\varepsilon-1\) at the two poles. If \(j_0=m+1\) this is impossible at either pole of positive multiplicity. For the other indices, a polynomial \(f_j\) of degree at most \(m-j\) decomposes on the quadric into terms
\[
         (\omega_1\pm i\omega_2)^h p_h^\pm(z),
                   \qquad \deg p_h^\pm\le m-j-h,\qquad h\ge0,
\]
using \((\omega_1+i\omega_2)(\omega_1-i\omega_2)=1-z^2\) and counting \(h=0\) once. Distinct azimuths cannot cancel the lowest Taylor order at a pole by rotation of the horizontal coordinates. For any nonzero term at \(j=j_0\) the sum of the two orders is
\[
       2h+2\operatorname{ord}_{1}p_h^\pm
                   +2\operatorname{ord}_{-1}p_h^\pm\le 2(m-j_0).
\]
Its lower bound is \(2m-2\), even if one pole has multiplicity zero (in that case the true bound is stricter). Therefore \(j_0=1\), both multiplicities are positive, and equality is necessary. Each \(h\) occurring in \(f_1\) is odd and the polynomials \(p_h^\pm\) are constants times
\[
             (z-1)^{J_+-(h+1)/2}(z+1)^{J_--(h+1)/2}.                  \tag{6}
\]
Only nonnegative powers occur, and the constants for opposite azimuths are conjugate by reality.

### The first simultaneous perturbation

At either pole set \(\eta=t u\). By (5),
\[
                    Q_\varepsilon(u)=
            \left.t^{-2J} f(t,(tu,\varepsilon\sqrt{1-t^2u\cdot u}))
                                               \right|_{t=0}
\]
is a polynomial of degree \(2J\) in the two complex coordinates, with leading part a nonzero constant times \((u\cdot u)^J\). Every zero \(u\) of this polynomial is reached by a bounded Puiseux arc \(u(t)\to u\) giving an actual lifted zero for \(t\ne0\). Restrict the displayed holomorphic divided equation to a transverse disk on which \(Q_\varepsilon\) has an isolated zero there, and use preparation. Along any such arc
\[
           t^\gamma\Psi(v_{\eta(t)}(\theta),1/t)
                          =P_0+t\, L_u(y)+o(t),                       \tag{7}
\]
where the error is holomorphic in a Puiseux parameter after division by \(t\), and
\[
       \frac{L_u(y)}{P_0}=-i\gamma u\cdot e(\theta)
                +2 B_{2,m-1}(v_0(\theta))/H(v_0(\theta)).             \tag{8}
\]
In (8) \(v_0\) is the polar vector of (3). The last quotient is a Laurent polynomial with exactly the azimuths of \(f_1\). In fact \(B_{2,m-1}\) on the null cone is the homogeneous part of degree \(m-1\) obtained from (6) with the transverse factors, since subtracting traces does not change cone values. At \(v_0\) those factors give nonzero constants times \(y^{\pm h}\) and the vertical coordinate is nonzero.

We prove that no \(h\ge3\) can occur. Otherwise let \(h\) be the largest one. For all \(u\), \(L_u\) has poles at both ends of the cylinder of order \(h\), and has the form
\[
                       L_u(y)=a y+b/y+L_0^*(y),                     \tag{9}
\]
where \(a,b\) are invertible affine coordinates on the \(u\)-plane and \(L_0^*\) is fixed. Consider any irreducible component of \(Q_\varepsilon=0\) in these coordinates. We show it must be a line of finite nonzero slope, incompatible with the highest homogeneous part, proportional in these coordinates to \((ab)^J\).

### The critical values of (9)

On an open regular arc of the component label all critical points, orders and coincidences of critical values holomorphically, omitting exceptional parameter values. This is possible since we are factoring polynomial equations over an algebraic curve, using squarefree parts and local analytic branches. For each group with the same critical value \(c\), differentiate \(L_u-c\) with respect to a regular parameter of the component. At a critical point of order \(j\) the derivative has a zero of order at least \(j-1\). After multiplication by \(y\) this derivative is
\[
                        \dot a y^2-\dot c y+\dot b .
\]
It is nonzero as a polynomial because the parameter is regular. Thus each group contains only one ordinary stationary point, a pair of such points, or one cubic point. Orders are orders of vanishing of \(L_u-c\). Only critical points in \(\mathbb C^*\) are counted here.

There is a cycle homologous to the positive unit circle on which \(|L_u|\le M\) for some \(M>0\), with equality at one or more critical points. Each equality point is visited exactly once, via two distinct central descent rays in the local coordinate \(\log(L_u/c)=v^j\). Here is the construction. Lower the modulus threshold from infinity until the two superlevel components about zero and infinity first join. All components of the open superlevel have poles by the maximum principle, and for small positive levels a path between the poles misses the finitely many zeros. Thus the joining threshold \(M\) is positive and finite. At \(M\) the open superlevel still has two components by openness of joinability. Their closures meet since the closed superlevel is connected by nested intersection of connected compact superlevels from below and is the closure of the open one. Any such meeting is critical by the regular level theorem. Use the oriented boundary of the high component about zero, truncating the point zero and the sectors in small critical disks if necessary; its class about zero is one. Away from critical points push the finitely many regular level arcs slightly toward lower modulus. At a critical point the high sectors alternate with low sectors in the displayed logarithmic coordinate. Color a high sector by its high component. Join adjacent ends of the boundary of the zero component directly in the low sector between two high sectors of its own color. At a meeting of both colors there are exactly two transitions since \(j\le3\), hence two remaining ends, entering distinct low sectors. Join those once through the stationary point by the central descending rays there. At a nonmeeting all ends have already been joined. These replacements respect the boundary orientation and preserve homology since the disks contain no pole. The level graph off the small disks has finitely many arcs and circles by compactness and regularity. The resulting finite sum of contours has the stated properties, in particular single traversal of every maximum.

Pick a meeting value \(c\). Let \(N=2m=\gamma-1\). Choose \(\phi\) so that \(ik e^{iN\phi}c\) is positive real. Consider the following rays of \(x=R e^{i\phi_l}\) and signs:
\[
                 \phi_l=\phi+l\pi/N,\qquad \sigma_l=(-1)^l .
\]
Then \(\sigma_l e^{iN\phi_l}=e^{iN\phi}\), and
\(\sigma_l e^{i\gamma\phi_l}=e^{i\gamma\phi} e^{il\pi/N}\).
There are two consecutive \(l\)'s with \(\Re(\sigma_l ik e^{i\gamma\phi_l} P_0)>0\), since every open semicircle contains at least \(N-1\ge3\) consecutive grid points. For each of them (4) of the Appendix applies uniformly on the entire fixed contour and small deformations. After extracting
\[
         p_{\sigma_l} x^m R^{\gamma/2}
                         \exp(\sigma_l ik x^\gamma P_0),
\]
the remaining integrand, with angular differential \(d\theta=dy/(2iy)\), is
\[
                         D_l(t,y)\exp(R^N h_t(y)),
       \qquad h_t(y)=ik e^{iN\phi}
              \frac{t^\gamma\Psi(v_{\eta(t)}(\theta),1/t)-P_0}{t}.
\]
Here the subscript on \(D_l\) indexes the ray. This holomorphic multiplier tends uniformly on compact contour neighborhoods to a nonzero constant depending on the ray, independent of \(y\), by (3) and (4) of the Appendix and the constancy of \(H(v_0)\) and \(P_0\). The phase family \(h_t\) is holomorphic in a chosen Puiseux parameter at zero by (7), and has limit \(ik e^{iN\phi}L_u(y)\). Use the same Puiseux continuation for the two rays. The exact angular identity (11) of the Appendix requires this normalized integral to be exponentially small of order at most \(e^{-c' R^\gamma}\) for some \(c'>0\), since the original right side is \(O(|t|)\).

For ordinary stationary passages, the local Gaussian estimate is particularly simple. The stationary point moves holomorphically in the Puiseux parameter, so translate a small contour segment with it, joining in the strict-loss region. The strict quadratic maximum gives Gaussian domination on scale \(R^{-N/2}\), as in the proof of (12) of the Appendix. It contributes
\[
    (D_l^* K_j+o(1)) R^{-N/2}
                 \exp(R^N h_t(y_j(t))),\qquad
    K_j=\frac{\tau_j\sqrt{2\pi}}
                  {\sqrt{-ik e^{iN\phi} (L_u)''_{\theta,j}\tau_j^2}} ,   \tag{10}
\]
where \(D_l^*\ne0\) is common to the passages on the ray (including any normalization of the mean), \(\tau_j\) is the oriented tangent in \(\theta\) coordinates and the root is principal. The rest loses a fixed fraction in the real exponent at scale \(R^N\). Thus one simple passage with value \(c\) is impossible. For two simple passages the polar parts of the two stationary values of
\[
                    \Psi(v_{\eta(t)}(\theta),1/t)-P_0 t^{-\gamma}
\]
must agree. Otherwise perturb the ray by a small fixed angle to make the first differing polar term have nonzero real part after including the sign and \(ik\). This keeps positivity of the leading real constant and the strict quadratic maxima of the first modulation at the two passages. One exponentially dominates the other, which is impossible. The difference of the two constant terms is independent of continuation of the Puiseux parameter. The two consecutive rays therefore require \(K_1 e^{\sigma_l ik B}+K_2=0\) for both signs, where \(B\) is that constant difference. The tangents and the phases in (10) are identical on the two rays. Hence \(K_1^2=K_2^2\), giving
\[
                             (L_u)''_{\theta,1}=(L_u)''_{\theta,2}.   \tag{11}
\]

For clarity we exclude the cubic case in detail. At a cubic passage reduce \(h_t\) locally to
\[
                         C(t)+w^3/3-\nu(t)w,\qquad \nu(0)=0
\]
in an analytic coordinate depending holomorphically on the Puiseux parameter. First use the local cube root at zero parameter. On a small closed disk in this coordinate use the Banach space of continuous functions holomorphic inside, with sup norm. The map from the constant, the linear parameter and the coordinate function to this cubic expression has derivative \((c,a,b)\mapsto c-aw+w^2b(w)\) at the starting data. This is invertible with bounded inverse by Cauchy estimates and division after subtracting the first two Taylor coefficients. The analytic implicit function theorem and a smaller disk give the claim. Choose the cube-root rotation and orientation so the two descending rays are \(-\pi/3,\pi/3\), and in the moving coordinate use those rays with short outer connectors in the strict-loss region. The multiplier including the coordinate derivative is bounded on the chart with nonzero limiting value at zero.

Put \(\lambda=R^N,\ z_*=\lambda^{2/3}\nu(t)\). If bounded, \(z_*\) converges on each fixed ray. After scaling \(w=\lambda^{-1/3}v\) and extracting \(e^{\lambda C(t)}\lambda^{-1/3}\), the integral tends to a nonzero multiple of
\[
                 I(\lim z_*)=\int_{\infty e^{-i\pi/3}}^{\infty e^{i\pi/3}}
                                      e^{v^3/3-(\lim z_*)v}\,dv.
\]
Domination on the two rays through zero is by \(e^{-|v|^3/3+C|v|}\) times a constant. The two limits of \(z_*\) are related by the factor \(e^{-2\pi i/3}\), because a nonzero finite limit requires leading Puiseux power \(2N/3\) and the change in \(\arg t\) is \(-\pi/N\). But \(I(z)\) and \(I(e^{-2\pi i/3}z)\) have no common zero: integration by parts gives the equation \(I''=z I\) for both functions, and their constant Wronskian is nonzero by direct integration of \(I(0)\) and \(I'(0)\) on the two rays. Those integrals are positive real moments times \(2i\sin(\pi/3)\) and \(-2i\sin(2\pi/3)\), respectively. This contradicts the required smallness on at least one ray.

If \(|z_*|\to\infty\), perturb the selected argument by a small fixed angle \(\delta\). Rotate the cubic coordinate by \(e^{iN\delta/3}\), so the effective linear parameter is \(e^{2iN\delta/3}\nu(t)\) with the new \(t\). Its limiting argument changes with nonzero slope since the initial power is less than \(2N/3\). Avoid the negative real ray by a fixed angle. For the principal square root \(b_*\) of the effective parameter one has \(\Re b_*\gtrsim |b_*|,\ b_*\to0,\ \lambda |b_*|^3\to\infty\). Use the line \(w=b_*+i s,\ |s|\le r\) for fixed small \(r>0\), in the rotated coordinate. Relative to the stationary value the exact phase is \(-b_*s^2-is^3/3\). At both ends turn along the circle of the endpoint radius to the corresponding descending ray: the starting angle is inside that descent sector by at least \(c|b_*|/r\). The negative real cubic along the turn has magnitude at least \(c' |b_*|r^2\), the linear term is \(O(|b_*|^2r)\) and the stationary correction \(O(|b_*|^3)\). The outer ends can thus be rejoined within strict loss, including the small ray rotation. Connectors are negligible since \(\lambda |b_*| r^2\) grows faster than \(\lambda^{2/3}\) up to a fixed constant. Scaling the line by \(s=(\lambda |b_*|)^{-1/2}Y\) yields Gaussian domination and a nonzero complex Gaussian integral, since \(b_*/|b_*|\) tends to a point in the open right half-plane and the cubic tends to zero on bounded intervals. This gives a nonzero contribution with strictly positive limiting real exponent at scale \(\lambda\), again impossible.

We have proved (11) for some identically tied pair on a parameter subarc. Indeed there are only finitely many possible labeled pairs, and their critical equalities and (11) are holomorphic conditions. A finite union of discrete sets cannot cover an arc. Restrict to such a pair \(y_1,y_2\). Differentiate the equality of critical values:
\[
                    \dot a(y_1-y_2)+\dot b(1/y_1-1/y_2)=0 .
\]
Thus both derivatives are nonzero and \(y_1 y_2=\dot b/\dot a\). Differentiating stationarity in the logarithmic variable gives
\[
     \big((y\partial_y)^2 L_u\big)(y_j)\,\frac{\dot y_j}{y_j}
                         +\dot a y_j-\dot b/y_j=0 .
\]
The leading coefficients here are equal and nonzero by (11) since \(\partial_\theta=2i y\partial_y\). Adding the two equations yields \((y_1y_2)'=0\). Thus \(\dot b/\dot a\) is a nonzero constant, and the component is a line of finite nonzero slope. This is impossible since the highest homogeneous part of \(Q_\varepsilon\) in \(a,b\) is proportional to \((ab)^J\). This contradiction disposes of every \(h\ge3\) in (6).

### The linear shift

Only \(h=1\) remains. There is a nonzero real horizontal vector \(A\) with
\[
            f_1=C(A\cdot\eta)(z-1)^{J_+-1}(z+1)^{J_--1}.
\]
On the null cone \(B_{2,m-1}(v)=C(A\cdot v_\perp)(d\cdot v)^{m-2}\). Thus (8) becomes
\[
                  L_u(y)/P_0=-i(\gamma u-4A)\cdot e(\theta).
\]
If \((u-4A/\gamma)\cdot(u-4A/\gamma)\ne0\) this is a nondegenerate cosine on an appropriate circle. Exactly the single ordinary maximum argument for (4), now with \(\alpha=1\), gives a contradiction for each such zero of \(Q_\varepsilon\). Hence every zero is on the two isotropic lines centred at \(4A/\gamma\). Factorization over \(\mathbb C\) and the top part of \(Q_\varepsilon\) imply it is a nonzero constant times
\[
                    ((u-4A/\gamma)\cdot(u-4A/\gamma))^J .
\]
Indeed any irreducible factor must define one of those lines, and each multiplicity is \(J\) by the top term.

The term of degree \(2J-1\) of \(Q_\varepsilon\) can come only from \(f_1\). Relative to the top term, the ratio is \(-A\cdot u/(u\cdot u)\), by the exact identity \(f_1/f_0=(A\cdot\eta)/(z^2-1)\) at \(\eta=t u\). The translated power instead has ratio \(-8J A\cdot u/(\gamma\,u\cdot u)\). Since \(A\ne0\), this requires \(\gamma=8J\), impossible for the odd integer \(2m+1\). This concludes the proof.

## Appendix. Directional estimates and the exact angular integral

# Directional null asymptotics and a two-sign test at the vertex of a wall

### Estimates

Use the following analytic hypotheses. They are written to isolate the asymptotic step from any inverse-problem reduction. Use the bilinear dot product and put \(Q(z)=z\cdot z\),
\[
                      V(a,b)=(a^2-b^2,i(a^2+b^2),2ab).
\]
Let \(m\ge1,\ \gamma=2m+1,\ k>0,\ d\in S^2\). Let the lifted equation on \(r^2=Q(z)\) be
\[
           F(z,r)=r^\gamma+\sum_{p,h}r^p B_{ph}(z)=0,
\]
where \(B_{ph}\) are nonzero homogeneous harmonic polynomials of degrees \(h\), \(p+2h<\gamma,\ p+h\ge m\), \(h\le m\), with \(H=B_{0m}\ne0\). The index \(p\) in this sum is a nonnegative integer; below \(p\in\mathbb C^2\) outside sums denotes a spinor. Put
\[
                  P(v)=(d\cdot v)H(v)^2 .
\]
For \(\sigma=\pm1\) suppose harmonic homogeneous polynomials \(H_\ell^\sigma\) of degrees \(\ell\) satisfy on each compact set
\[
             |H_\ell^\sigma(z)|\le (C/\ell^{1/\gamma})^\ell
                          \quad(\ell\ge1)                              \tag{1}
\]
and for every \(F(z,r)=0,\ Q(z)=r^2\ne0\),
\[
 \sum_{\ell\ge0} Z_\ell^\sigma(kr) H_\ell^\sigma(z/r^2)
             =-p_\sigma r e^{\sigma ikd\cdot z},\qquad |p_\sigma|=1,
 \quad Z_\ell^\sigma(y)= e^{\sigma i y}\sum_{j=0}^{\ell}
       \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-\sigma i y)^j}{j!}.         \tag{2}
\]
Use falling factorials and empty product one. In the application these signs come from an actual scattered wave and reflection of its conjugate, with the incident plane of coefficient one. They require no second illumination.

For \(v=V(p)\), \(H(v)\ne0\), take any local bounded holomorphic null \(u\) with \(2v\cdot u=1\), and let \(r_*(p,x)\) be the large branch of
\[
                 F(xr^2 v+x^{-1}u,r)=0,\qquad
                        r_*=-x^m H(v)(1+O(1/x)).
\]
Define \(\Psi(v,x)\) to be the polynomial part at infinity, including the constant term, of \(d\cdot v\, x r_*^2\). It is independent of the choice of \(u\) and has leading term \(P(v)x^\gamma\). Set \(b_\ell=4^{-\ell}\binom{2\ell}{\ell}\). Define two sums for \(x\ne0\), holomorphic in \(p,x\) there, by
\[
 \begin{split}
 A_\sigma(p,x)&=\sum_{\ell\ge0} H_\ell^\sigma(v)x^\ell,\\
 L_\sigma(p,x)&=\sum_{\ell\ge0} b_\ell^{-1}
                     Z_\ell^\sigma(k/x) H_\ell^\sigma(v)x^\ell.
 \end{split}
\]
For \(R=|x|\to\infty\), locally uniformly in the spinor, these satisfy
\[
 \begin{split}
 \log(1+|A_\sigma|+|L_\sigma|)
            &\le \max(0,\Re(\sigma ikP(v)x^\gamma))+o(R^\gamma),        \tag{3}\\
 A_\sigma(p,x)&\sim p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)},\\
 L_\sigma(p,x)&\sim
   \sqrt{\pi\gamma\,\sigma ikP(v)x^\gamma}\,
                      p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)} .          \tag{4}
 \end{split}
\]
The ratios in (4) tend to one uniformly on compacts with \(\Re(\sigma ikP(v)x^\gamma)\ge\epsilon_0 R^\gamma\) for fixed \(\epsilon_0>0\), using the principal root.

Here is a consequence for complex directions at small radius. Let \(\omega(t)=V(p(t))+V(q(t))\), \(Q(\omega)=1\), with bounded convergent Puiseux germs in \(t\) and
\[
                         F(t\omega(t),t)=0 .
\]
Let \(v_t(\theta)=V(p(t)\cos\theta+q(t)\sin\theta)\), with \(\theta\) on the cylinder of period \(\pi\). On a closed piecewise smooth contour (or a finite sum of such contours of total class homologous to the real circle), with total homology class that of the positively oriented real circle, suppose that, for some real \(\phi\), the function
\[
              \Re\{ik e^{i\gamma\phi}P(v_0(\theta))\}
\]
has positive maximum attained at only one or two distinct points. Assume each maximizing point is traversed exactly once in the whole cycle, with precisely one parameter preimage counting parameters modulo their respective periods, in the interior of a smooth regular arc. Assume each is a critical point of the complex polynomial composition \(P(v_0(\theta))\), has nonzero complex second derivative there and lies on a smooth regular contour arc with strictly negative second derivative of that real part in a regular real parameter. Then there must be two. At the two points \(\theta_j\), write \(v_j=v_0(\theta_j)\), \(P''_j=(d/d\theta)^2 P(v_0(\theta_j))\). One has
\[
       P(v_1)=P(v_2),\qquad
              (d\cdot v_1)P''_1=(d\cdot v_2)P''_2.                      \tag{5}
\]
Moreover the two stationary values of \(\Psi(v_t(\theta),1/t)\) continued from these points have identical polar parts in the Puiseux parameter. This is a necessary test. No saddle configuration is assumed to exist in the general inverse problem.

### Proof of estimates

### The large lifted branch

The map \(V\) parametrizes the null cone and \(V(p)\cdot V(q)=-2\det(p,q)^2\). Thus bounded holomorphic complements exist locally at every nonzero \(p\). In the branch equation put \(r=x^m y\) and divide by \(x^{m\gamma}\). The leading equation is \(y^{2m}(y+H(v))=0\). Indeed \(m(p+2h)+h\le m(2m)+m\) in the sum, with equality only at \(p=0,h=m\). The terms from the complement occur with an extra factor \(x^{-2m-2}=x^{-\gamma-1}\) or smaller near the nonzero root. Holomorphic implicit solution in \(1/x\) gives the claimed large branch with locally uniform estimates. Complement changes alter \(y\) by \(O(R^{-\gamma-1})\), proving independence of \(\Psi\). Substituting in the plane also gives
\[
       d\cdot(xr_*^2v+x^{-1}u)=\Psi(v,x)+O(1/R).
\]
The construction applies with \(v\) as variable on the nonzero null cone, so \(\Psi\) is holomorphic in \(v\) there wherever \(H(v)\ne0\).

### A weighted estimate on a segment

Fix a compact set of target spinors with \(H(V(p))\ne0\), and use closed spinor balls of common small radius \(a>0\) about each target \(p_0\), retaining this nonvanishing and uniform constants on slightly larger balls. We omit the sign in sums and write
\[
                  \Phi(p,x)=\sigma ik\Psi(V(p),x),\qquad
             W(p)=R^m\exp\{\max(\Re\Phi(p,x),\epsilon R^\gamma)
                                  +K|p-p_0|^2 R^\gamma\}.             \tag{6}
\]
Here \(0<\epsilon<1\) is arbitrary but fixed. Choose \(K\) large as specified below. The logarithm of \(W\) is Lipschitz on these balls with constant \(O(R^\gamma)\).

From (1), on any such fixed larger compact set, sums with factors \(x^\ell\) cost at most \(e^{C R^\gamma}\) for \(R\ge1\): maximize \(\ell\log(CR/\ell^{1/\gamma})\) and sum the geometric tail beyond a sufficiently large constant times \(R^\gamma\). The same holds with fixed polynomial factors in degree. Truncate at
\[
                    N=\lfloor c R^\gamma\rfloor,\qquad
                    J=\lceil C_1 R^\gamma\rceil
\]
keeping \(N\le\ell\le J\) in a sum denoted by a subscript \(B\). Use small \(c>0\), large \(C_1\). We detail the choices. First take \(0<s_0<1/2\) so small that the global estimate at \(|s_0 x|\) costs at most \(e^{\epsilon R^\gamma/8}\) on the larger compact sets. Then take \(c\) small so \(s_0^{-N}\le e^{\epsilon R^\gamma/8}\) and the absolute sums below \(N\) at radius \(R\) are bounded by \(e^{\epsilon R^\gamma/8}\) for large \(R\), using \(c\log(C/c^{1/\gamma})\to0\). Shrink \(c\) further as needed for the phase comparison below. Choose \(C_1\) so tails beyond \(J\) are bounded by \(e^{-2 R^\gamma}\), uniformly on the enlarged compact sets, and \(c\) with \(c\log(1/s_0)<1/2\). Bounds with a slightly enlarged exponent allow any fixed polynomial factors and \(e^{O(R^m)}\). In particular they permit factors \(Z_\ell^\sigma(kr_*)\) for \(s_0\le s\le1\) on the branch at \(s x\), since the defining sum gives \(|Z_\ell^\sigma(y)|\le e^{2|y|}\). They permit the change of evaluation to \(v+u/((sx)^2 r_*^2)\), using (1) on the corresponding fixed compact set of \(z\)'s. For \(s\le s_0\) the normalized segment bound for the band follows directly from absolute values at \(s_0\), since \(s^{-N}s^\ell\) increases there.

Use the finite norm
\[
      M=\max_{|p-p_0|\le a,\ 0\le s\le1}
                  \frac{|A_B(p,sx)|}{s^N W(p)}
\]
with the removable value at zero. The portion \(s\le s_0\) is \(o(1)\), and the portion \(|p-p_0|\ge a/2\) is \(o(1)\) by taking \(K\) large enough using the global bound. Constants for the following estimates may depend on these fixed choices.

On a band polynomial in \(X\) at a fixed \(p\), use the norm \(\sup_{0<s\le1}s^{-N}|f(sx)|\). A coefficient multiplier \(1/(\ell-h)\) with real \(h<N\) has norm at most \(1/(N-h)\) by integrating \(f(uX)u^{-h-1}\) for \(0<u<1\). For \(|y|\le C R^m\), the multiplier \(Z_\ell^\sigma(y)\) equals
\[
             \sum_{j=0}^{\lfloor N/4\rfloor}
                  \frac{y^{2j}}{2^j j!\prod_{h=1}^j(2\ell-2h+1)}        \tag{7}
\]
up to pointwise errors \(O(e^{-c_2 N\log R})\), with \(c_2>0\). Indeed its equation \(Z''-2\ell Z'/y+Z=0\), obtained from the finite formula or spherical Hankel equation, fixes the Taylor coefficients below degree \(2\ell+1\). Use the exponential bound on \(|y|=N\) for the remainder. The displayed multiplier differs from identity by \(O(R^{2m}/N)=O(R^{-1})\) in segment norm. In what follows, pointwise multiplier errors of this size \(O(e^{-c_2 N\log R})\) before summation are negligible even against the global \(e^{O(R^\gamma)}\) and the factor \(s_0^{-N}\).

For \(|p-p_0|\le a/2\) and \(s\ge s_0\), set \(v=V(p)\), \(r=r_*(p,sx)\), \(u=V(q)\) a bounded complement, and \(y=(s x r)^{-2}=O(R^{-\gamma-1})\). We freeze these parameters in multipliers. For homogeneous harmonic polynomials the exact angular identity is
\[
 [y^j]H_\ell^\sigma(v+yu)=
 \frac{\binom{\ell}j}{\binom{2\ell}{2j}}
                   [t^{2j}]H_\ell^\sigma(V(p+tq)).                    \tag{8}
\]
For proof it suffices to test \((V(w)\cdot z)^\ell\) by the determinant identity. These powers span: the restriction of homogeneous harmonics to the null cone is injective by Fischer decomposition, and the powers of the binary linear forms after restriction span all homogeneous binary forms of degree \(2\ell\) by Vandermonde. For \(1\le j\le N/2\), the prefactor in (8) is the multiplier
\[
          \frac{(2j)!}{4^j j!}\prod_{h=0}^{j-1}\frac1{\ell-h-1/2}
\]
of norm at most \((Cj/N)^j\). On the circle \(|t|=\delta j/R^\gamma\) with a fixed sufficiently small \(\delta>0\), \(W(p+tq)\le e^{Cj} W(p)\) by (6). Cauchy on that circle in (8) gives segment norm, after multiplying by \(y^j\), at most
\[
          M W(p)\left(\frac{C R^{2\gamma}|y|}{Nj}\right)^j .
\]
The sum over positive \(j\le N/2\) costs \(O(R^{-1}) M W(p)\). For \(j>N/2\), Cauchy in the \(y\)-variable itself on a fixed circle using (1) gives a bound \(e^{C R^\gamma}\sum_{j>N/2} (C|y|)^j\) for the summed evaluations in segment norm, since \(s^{\ell-N}\le1\). This is negligible. Applying (7) next to the modified band polynomial and evaluating at \(sx\) gives
\[
 \frac{\left|A_B(p,sx)+p_\sigma r
           \exp\{\sigma ikd\cdot(sx r^2 v+(sx)^{-1}u)\}\right|}
                  {s^N W(p)}
                 \le C R^{-1}M+o(1).                                  \tag{9}
\]
All finite-part and tail errors here decrease exponentially in \(R^\gamma\).

The second term in the numerator divided by \(s^N W(p)\) is uniformly bounded. To see this, if the leading real exponent \(\Re(\sigma ik P(v)x^\gamma)\) is below \(\epsilon R^\gamma/2\), its value at \(sx\) is at most \(\epsilon R^\gamma/2\) and \(O(R^{\gamma-1})\) corrections and \(s_0^{-N}\) fit within the cutoff. Otherwise the derivative of \(\Re\Phi(p,sx)\) in \(s\in[s_0,1]\) is at least \(c_3 R^\gamma\) for fixed \(c_3>0\), using the leading power. Take \(c\) so small that \(N/s_0<c_3R^\gamma\); division by \(s^N\) still leaves the maximum at 1. This proves the bound. By (9) and the outer portions of the supremum, \(M\le C\) for large \(R\). Now use \(p=p_0,s=1\), so the spatial penalty is zero. This proves (3) for \(A\) on the nonvanishing charts, with an arbitrarily small cutoff, and proves (4) there for \(A\) on strictly positive sectors by choosing \(\epsilon<\epsilon_0/2\). In fact its relative error is \(O(R^{-1})\).

### Circle weights and the upper bound near zeros

To pass to \(L_\sigma\), use the exact multiplier
\[
      b_\ell^{-1}=(\ell+1/2)\int_0^1 u^\ell(1-u)^{-1/2}\,du.           \tag{10}
\]
First discard \(Z_\ell^\sigma(k/x)\) from the band, temporarily. Thus the band sum with multiplier (10) is the integral of
\((X\partial_X+1/2)A_B(p_0,X)\) at \(X=u x\) against \((1-u)^{-1/2}du\). Its norm on the segment \(X=s x\), with the normalization \(s^{-N}\), is bounded by \(C R^\gamma W(p_0)/\sqrt N\). Indeed the weighted band estimate just proved applies also with base point \(x'\) satisfying \(|x'/x-1|\le R^{-\gamma}\), with the **same** band limits. All the choices of small and large cutoffs can be made with strict margins, so the estimates are uniform for this relative change of radius. The weights at the target differ by at most a fixed factor by the polynomial derivative bound. Thus on the circle \(X=s u x'\) the sum is bounded by \(C(su)^N W(p_0)\); Cauchy differentiation in \(X\) costs \(C R^\gamma\) for the Euler derivative, and \(\int_0^1 u^N(1-u)^{-1/2}du=O(N^{-1/2})\). Reinsert \(Z_\ell^\sigma(k/x)\) with (7), using its distance \(O(R^{-2}/N)\) to identity in norm and the negligible Taylor error. This proves the upper estimate for \(L\) on these charts. Low degrees and the high tail also cost negligibly by (1), since \(b_\ell^{-1}=O(\sqrt{1+\ell})\).

On the positive sectors the leading term of (10) can be found more precisely. Use \(p=p_0\) and \(\phi_0=\sigma ik P(v)x^\gamma\). The integrated part with \(u\le1-\eta\), for any fixed small \(\eta>0\), is negligible by the \(u^N\) bound, with cutoff chosen below \(\epsilon_0/2\). For \(u\ge1-\eta\) the estimate (4) for \(A\) applies at \(X=u x\) with a slightly smaller positive constant. Differentiating the relative asymptotic by Cauchy on a relative circle of radius \(R^{-\gamma}\), with the exponential varying by at most a constant factor and the omitted bands still negligible, gives
\[
 (X\partial_X+1/2)A_B(p,X)
   =(1+O(R^{-1}))\,\gamma u^\gamma \phi_0\,
                    p_\sigma (ux)^m H(v)e^{\Phi(p,ux)} .
\]
After factoring off \(e^{\Phi(p,x)}\), the exponent has real part bounded above by \(-c_4(1-u)R^\gamma\) for a fixed \(c_4>0\). With \(s=R^\gamma(1-u)\) the exponent difference is \(-s\gamma\phi_0/R^\gamma+o(1)\) uniformly for bounded \(s\). The dominating kernel is \(s^{-1/2}e^{-c_4 s}\). Its complex Laplace counterpart has integral \(\sqrt\pi(\gamma\phi_0/R^\gamma)^{-1/2}\) on the positive half-line, with principal root. This yields exactly the factor \(\sqrt{\pi\gamma\phi_0}\) in (4) with uniform relative error tending to zero. The reinstatement of \(Z_\ell^\sigma(k/x)\) above is negligible at this scale.

For \(H(V(p))=0\) the upper estimate with an arbitrarily small positive cutoff follows by the maximum principle in a complex line of spinors. At each such point choose a line on which the polynomial is not identically zero, and a small circle around the point avoiding its zeros and with \(|kP(V(p))|\) arbitrarily small. The same holds in a compact thin family of parallel translated circles. The upper bounds already proved on that family imply the same bound near the point. A finite cover of a compact spinor set using these neighborhoods and the nonvanishing charts proves (3). Normal convergence throughout the domains of the sums follows from (1).

### Exact angular mean and stationary values

For any homogeneous harmonic \(H_\ell^\sigma\) one has
\[
     \frac1\pi\int_0^\pi H_\ell^\sigma(V(p\cos\theta+q\sin\theta))\,d\theta
                       = b_\ell H_\ell^\sigma(V(p)+V(q)).
\]
For a power of a null form this is the elementary moment of \((A\cos\theta+B\sin\theta)^{2\ell}\), by the determinant identity; use the same spanning argument as in (8). By holomorphy and periodicity any indicated contour can be used. Put \(x=1/t\). Applying (2) at \(r=t\), \(z=t\omega(t)\), yields
\[
 \frac1\pi\int L_\sigma(p(t)\cos\theta+q(t)\sin\theta,x)\,d\theta
                         =-p_\sigma t e^{\sigma ik t d\cdot\omega(t)}. \tag{11}
\]
The right side is \(O(|t|)\) in modulus.

For \(\sigma=+1\), first use \(\arg x=\phi\). Near the indicated maxima (4) holds with a uniform sector constant. Away from small neighborhoods of the maxima (3) gives a strict exponential loss relative to the maximal leading real exponent, since that exponent is strictly positive. The stationary points of
\[
               x^{-\gamma}\Psi(v_t(\theta),x),\qquad x=1/t,
\]
continue as convergent Puiseux series \(\theta_j(t)\) by the implicit function theorem at the nondegenerate critical points. In taking these series fix an arbitrary local determination of the Puiseux parameter, continuing it when changing the argument of \(t\). The limiting polynomial composition and the limiting contour are the same on all determinations. Write \(\Psi_j(t)=\Psi(v_t(\theta_j(t)),1/t)\).

We detail the local asymptotic in (11). Move each small contour segment to the translated segment through its continued saddle, joining endpoints by small arcs in the strict-loss region. The exponent is holomorphic near the segment and the amplitude before approximation is holomorphic as well. For a regular real parametrization with tangent \(\tau_j\) at the limiting point, the real part of the exponent relative to the continued value is bounded by \(-c R^\gamma s^2\) in a fixed small interval of the centered real parameter \(s\). This follows by Taylor expansion and the strict negative second derivative, also after a small change of \(\arg x\). On scaling \(s=R^{-\gamma/2}y\), the exponential quotient tends on bounded intervals to the Gaussian with exponent \(\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2 y^2/2\); here the argument is fixed. The rest is dominated by a fixed Gaussian times a bounded factor after removing the common powers of \(R,x\). Formula (4) is uniform on this segment; hence its relative error contributes \(o(1)\) on that scale. Consequently the contribution, including the factor \(1/\pi\), is
\[
      (D_{j,\sigma}+o(1))\,p_\sigma x^m e^{\sigma ik\Psi_j(t)},
\qquad
 D_{j,\sigma}
   =\frac{\tau_j H(v_j)}{\pi}\,
       \frac{\sqrt{\pi\gamma\,\sigma ik e^{i\gamma\arg x}P(v_j)}
                          \sqrt{2\pi}}
            {\sqrt{-\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2}}.        \tag{12}
\]
Both square roots of complex numbers use the right half-plane determination. The coefficient is nonzero and its square is
\[
                          -2\gamma H(v_j)^2 P(v_j)/P''_j.            \tag{13}
\]

A single maximum is impossible by (11). If two complex values of \(P\) differ at the two maxima, rotate the argument of \(x\) slightly to make one real maximum strictly dominant. Both leading critical points stay stationary, the curvature inequalities persist and the rest of the contour stays strictly lower by compactness away from their neighborhoods. This is again impossible. When the two leading values agree, any nonzero polar term in \(\Psi_1-\Psi_2\) would also produce exponential dominance, by choosing the nearby fixed ray so the highest polar coefficient after multiplication by \(ik\) has nonzero real part there. A power \(t^{-a}\), \(a>0\) rational, permits such a choice on every open interval of angles. This proves equality of polar parts.

Let \(B\) be the constant term of \(\Psi_1-\Psi_2\) on this cover. To use \(\sigma=-1\) change \(\arg x\) to \(\phi+\pi/\gamma\). The leading real parts, curvature inequalities and constants in (12) are then identical to those for \(\sigma=+1,\arg x=\phi\), since \(\sigma e^{i\gamma\arg x}\) is unchanged. Both constant terms of the Puiseux expansions are unchanged by continuation, and the polar equality persists. Formula (11), divided by either diverging stationary contribution, implies for both signs
\[
                          D_{1,+} e^{\sigma ik B}+D_{2,+}=0 .
\]
Thus \(D_{1,+}^2=D_{2,+}^2\). By (13), \(P(v_1)=P(v_2)\ne0\), and \(P(v_j)=(d\cdot v_j)H(v_j)^2\), this is precisely (5). This proves the test.

# Plane traces of one scattered field and countability with unknown incidence

## Statement

Fix \(k>0\). Let \(A\) be a nonempty bounded connected open sound-soft solid with compact connected smooth embedded one-sided boundary and connected exterior \(G\). Illuminate it by the single prescribed unit plane \(p_d=e^{ikd\cdot x}\), \(d\in S^2\). Write \(s\) for the physical outgoing scattered field and \(F\) for its full complex coefficient in \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\).

1. For all sufficiently small \(\rho>0\), the level \(\{|s|=\rho\}\) in \(G\) is a finite union of smooth compact real analytic surfaces. Exactly one component reaches outside a fixed ball. This component surrounds \(A\); its inside is adjacent to the superlevel component containing the material collar, and its outside is adjacent to the unbounded sublevel component. All other components stay in that ball as \(\rho\downarrow0\). On no open part of that outer surface can \(s=a e^{ik\omega\cdot x}\), for any \(\omega\in S^2\), \(a\in\mathbb C\). There is thus a single ball outside which **no surface patch at all**, including a patch of a nonclosed surface, has that trace for any \((\omega,a)\). This last assertion includes \(a=0\).

2. There is a proper real analytic zero set in \(G\), given by a differential expression in this one complex \(s\), containing every open smooth two-dimensional patch with \(s=a e^{ik\omega\cdot x}\), \(a\ne0\). A compact subset of \(G\) can meet such patches for only finitely many distinct pairs \((\omega,a)\). For the whole fluid the list is at most countable, and it is finite if the complete reference boundary is real analytic.

3. More generally, given any nonzero angular pattern \(F_0\), the set of triples
\[
 (D,\omega,\gamma),\qquad F_D(\,\cdot\,;\omega)=\gamma F_0,\qquad
       \omega\in S^2,\quad 0\ne\gamma\in\mathbb C
\]
is at most countable. Here \(D\) satisfies the full smooth connected three-dimensional CB assumptions, with arbitrary topology and with no bounds on size or derivatives. Neither the incidence direction nor the complex gain is prescribed in this assertion. Relative to any one realizing \(A\) there are only finitely many triples whose closed solid reaches distance at least a prescribed \(\delta>0\) from \(\bar A\). If \(A\) has real analytic boundary there are only finitely many triples with \(D\not\subset\bar A\), without a distance margin. All of these conclusions allow bounded components of joint fluids. The fixed-direction, fixed-gain singleton question of the original problem is still open.

## Proof

**Small scattered amplitudes.** The scattered trace has modulus one everywhere on the genuine wall. Extend its amplitude continuously by one throughout \(\bar A\); denote the result by \(h\). Near the sphere at radial infinity, \(t=1/r\), write \(s=e^{ikr}t b(t,\theta)\). The compact-source Green formula gives a complex real analytic \(b\) across \(t=0\), with \(b(0,\theta)=F(\theta)/(4\pi)\); expand the kernel on a fixed enclosing sphere using the square root equal to one at \(t=0\). Thus \(h^2=t^2|b|^2\) is analytic there, with value zero on the added sphere. On any compact portion of the open fluid it is real analytic as well. Its small values stay clear of a whole collar of the true wall.

Small strictly positive values are all regular. Indeed near infinity the physical critical set for \(t>0\) is the real analytic differential test \(d(t^2|b|^2)=0\) in the local radial and angular variables. On finitely many relatively compact analytic boxes covering the low-amplitude compactified region, the critical set has a finite stratification into connected real analytic strata. The squared amplitude is constant on each critical stratum. This proves the assertion about values, including when the boxes meet the added sphere. Only fluid boxes and compactified boxes are needed, since \(h=1\) on the material and is bounded below in its collar. The compact zero set in the compactification has finitely many connected, path-connected components by the same local semianalytic structure. One component contains the entire sphere at infinity. The finite-chart facts used here are given by Bierstone and Milman, §§2–3. [Semianalytic and subanalytic sets](https://www.numdam.org/articles/10.1007/BF02699126/)

Separate those finitely many compact zero components by disjoint open neighborhoods in the compactification, taking all but the neighborhood of the infinity component in a fixed physical ball. For all sufficiently small \(\rho>0\), \(\{h<\rho\}\) is contained in their union by compactness. Any bounded physical component of this sublevel contains a zero. Its minimum is attained, strictly below \(\rho\), and a strictly positive minimum would be a forbidden positive critical value. A zero on the infinity component can be joined within that component to the added sphere. Up to its first encounter with that sphere this path is a physical path of zeros reaching arbitrarily large radii. A bounded sublevel component therefore cannot contain that zero. We have proved a single radius bound for every bounded sublevel component for all these \(\rho\).

For the superlevels we use the included proof of the physical scattered-wave end theorem. There is one nonzero component in the fluid containing a full wall collar and every sufficiently distant nonzero point. Every other nonzero component is contained in a fixed ball. After filling the material with \(h=1\) denote the collar component by \(V\). Choose a small regular \(b_0>0\) below all strictly positive critical values under discussion, with \(b_0<1\). The compact set \(\{h\ge b_0\}\) has finitely many components, since it is a compact manifold with smooth boundary, with the filled material in its interior. For each of its components in \(V\) join a point of it to \(A\) in \(V\). These finitely many compact paths have positive minimum amplitude. For \(\rho\) less than their minima and \(b_0\), every component of \(\{h>\rho\}\) in \(V\) belongs to the component containing \(A\). Indeed a superlevel component not already hitting \(A\) attains its maximum above \(\rho\); if it missed \(\{h\ge b_0\}\), this would give a critical value in \((0,b_0)\). All superlevel components other than the main one thus stay in a fixed ball.

Each regular level is a compact smooth analytic embedded hypersurface with finitely many components. On the two sides of each connected component the positive and negative collars respectively belong to single components of \(\{h>\rho\}\) and \(\{h<\rho\}\). If the surface reaches outside the bounds just proved, these are necessarily the main high component and the unbounded low component. By Jordan separation the high component is inside the surface and the unbounded low component is outside. Two disjoint surfaces with those same two adjacent components are impossible: both enclose \(A\), hence they would be nested, and the common high component inside the smaller one could not adjoin the larger one. For existence, choose a point of \(V\) outside a ball containing all the bounded alternatives and \(A\); such points exist in a fixed cone with \(F\ne0\). For all still smaller positive \(\rho\) it is in the main superlevel. The outer boundary of that bounded smooth connected superlevel encloses that point. For clarity, the boundary is a finite family of disjoint connected separating hypersurfaces. The unbounded complement of the closure adjoins one outer hypersurface, whose inside contains the superlevel; two outer hypersurfaces would be nested as above. Its low-side collar belongs to the unbounded sublevel: the unbounded complement could include other superlevel islands, but a bounded low component outside the chosen ball has already been excluded. In particular this outer surface reaches outside the chosen ball, since otherwise its entire inside would lie in the ball. This proves the level geometry.

A plane trace on an open patch of the outer component \(\Sigma\) extends to its entirety by real analyticity. If \(s=a p_\omega\) there, then \(|a|=\rho\). The bounded inside of this connected surface is a genuine smooth solid containing \(A\); \(p_\omega-s/a\) solves its actual exterior Dirichlet problem. The measured FF4 for this new experiment is \(-F/a\). In FF4 the optical theorem yields
\[
 -\Im\bigl(\bar a F(\omega)\bigr)
     ={k\over16\pi^2}\|F\|_{L^2(S^2)}^2,\qquad
 |a|\ \ge\ {k\|F\|_2^2\over16\pi^2\|F\|_\infty}>0 .
\]
The original \(F\) is nonzero by Rellich and the nonzero incident trace. This is incompatible with sufficiently small \(\rho\), uniformly over \(\omega\). Since \(h\to0\) at infinity and all other small regular level components stay in a fixed ball, this also excludes every nonclosed nonzero plane trace patch there. Two-dimensional zero patches of \(s\) itself are already bounded by the included scattered-wave end theorem.

**Differential test in the full true exterior.** Set \(f=|s|^2\); off the zeros write \(q=\Im(\bar s\nabla s)/f\). Locally \(q=\nabla\phi\) for a phase of \(s\). At regular points of \(f\), let \(P\) be orthogonal projection onto the plane perpendicular to \(\nabla f\), and set
\[
 B=P(D^2f)P,\quad C=P(Dq)P,\quad
 \eta={\langle C,B\rangle_{\rm F}\over|B|_{\rm F}^2},\qquad
 v=q-\eta\nabla f.
\]
Here the quotients are used only where their denominators are nonzero. On an open plane-trace patch where these tests are defined, the patch is open in the level of \(f\). The restriction of \(\phi-k\omega\cdot x\) is locally constant there. Its gradient equals \(\eta_0\nabla f\) along that patch. Tangential differentiation and projection give \(C=\eta_0 B\), so \(v=k\omega\) throughout. Consequently
\[
 |v|^2=k^2,\qquad (Dv)P=0.                                             \tag{1}
\]
All the expressions are rational in real analytic interior jets of \(s\). For instance take
\[
 P_0=|\nabla f|^2I-\nabla f\otimes\nabla f,\qquad
 D=f|\nabla f|^2\,|P_0(D^2 f)P_0|_{\rm F}^2 .
\]
A sufficiently high power of \(D\) clears all denominators in
\((|v|^2-k^2)^2+|(Dv)P|_{\rm F}^2\); multiply by one further \(D^2\) to enforce zero on the exceptional locus. This gives a single real analytic function of the jets on \(G\).

It is not identically zero. Take one small forbidden outer surface from the first part. It has nonzero second fundamental form on a nonempty open patch, since a connected compact smooth embedded hypersurface everywhere flat would be contained in a plane. There \(f>0,\nabla f\ne0,B\ne0\). If (1) held identically, then \(v=k\omega\) would be constant for one unit \(\omega\) on a connected subpatch, by the tangential derivative identity. As \(q-v\) is normal, \(s=a p_\omega\) there for one nonzero constant \(a\). This contradicts the optical bound. The real analytic zero set of the differential expression therefore has dimension at most two on connected \(G\).

Near any given compact subset of \(G\) take a relatively compact finite union of analytic boxes covering it by their interiors and stratify the analytic zero set into finitely many connected real analytic strata there. Every open smooth plane-trace patch that meets the compact contains a subpatch open in a two-dimensional stratum in this neighborhood. Lower-dimensional strata cannot cover an open patch, and the frontier condition gives the local subpatch assertion. A given trace identity then propagates over that whole connected stratum. If two different pairs work on it, \(e^{ik(\omega_1-\omega_2)\cdot x}\) is constant on the stratum. Distinct directions force it into one affine plane. On a plane the tangential wave vector and complex trace determine at most two real unit directions, and the scalar is fixed for each. On a nonplanar stratum there is at most one pair. This proves the finite assertion on compact subsets. Applying it to a countable compact exhaustion proves the local-to-global countability in the true fluid. For an analytic complete wall the exterior Dirichlet field has a coherent analytic extension through a uniform collar: analytic elliptic boundary regularity gives local extensions and uniqueness glues their overlapping fluid-side collars, after taking a smaller thickness. The differential expression extends there and is still proper. Use compact boxes across the wall and part 1 at large radii to obtain the finite list for the whole fluid. [Morrey and Nirenberg, analytic elliptic regularity](https://doi.org/10.1002/cpa.3160100204)

**Unknown plane and unknown gain.** If no triple exists the assertion is empty. Given one reference triple \((A,d,\gamma_A)\), use its actual \(s\) and \(F=\gamma_A F_0\). If \(D\not\subset\bar A\) for another triple, its exposed wall has an open patch in \(G\). Indeed join a material point of \(D\) in \(G\) to infinity through \(G\), using a path transverse to the smooth wall at its last exit (or take a point on the boundary of the unbounded exterior relative to this open region). A small fluid-side collar at the exit belongs to the unbounded joint fluid. Rellich and continuation on that component give \(s_D=(\gamma/\gamma_A)s\); on the exposed patch,
\[
                        s=-{\gamma_A\over\gamma}p_\omega .
\]
The free patch list gives countably many parameter pairs, finitely many if \(A\) is analytic. For each fixed direction and gain the included C023 finite-fiber theorem gives only finitely many actual original obstacles. This uses the theorem for full complex data including possibly bounded components of the common fluid.

For a prescribed positive protrusion \(\delta\), choose \(0<\epsilon<\delta/3\) below the smooth tubular radius of \(\partial A\). The exterior of the closed \(\epsilon\)-offset of the material is connected by the collar diffeomorphism. A closed solid reaching distance at least \(\delta\) contains a material point at distance \(>2\epsilon\); take the path in this offset exterior. The resulting exposed patch meets \(\{\operatorname{dist}(x,\bar A)\ge\epsilon\}\) inside the universal ball of part 1. This is a compact fluid set. Only finitely many triples can give such a protrusion.

For a fixed material two different parameter pairs cannot work: the normalized scattered fields agree throughout its own exterior, so two nonzero plane traces agree on its complete compact wall. The wall is not contained in an affine plane, forcing both the directions and the gains to agree. Finally take members of the family with volumes tending to the infimum of the positive realized volumes. A triple of volume above that infimum is not contained in the closure of at least one chosen smaller member. Hence all such triples are covered by countably many of the countable lists above. If the infimum is attained choose one minimizer as well. A different smooth regular open material of equal volume cannot be contained in its closure: inclusion in the interior follows from openness, and a strict difference of regular open smooth solids leaves an open ball of positive volume. Thus every other minimizer is on that chosen member's list. This proves countability of the full family.

C023 already treats the known direction and known normalization, the archived projective chain treats varying gain at one prescribed direction, and C015 treats continuous rotational symmetries. The assertion here allows both incidence parameters to vary at once and uses surface traces in the actual graph of a single scattered field; it gives the stated restrictions without making any of those results a uniqueness theorem.


# Included complete dependency positive-outgoing-flux-of-every-end-and-bounded-scattered-zero-sheets.md

# Positive outgoing flux on every unbounded nodal end, and boundedness of all scattered zero sheets

## Statement

Let \(s\) be any nonzero three-dimensional outgoing Helmholtz field of real wavenumber \(k>0\) outside a ball, generated by compact sources (equivalently use its smooth Green Cauchy data on one enclosing sphere). For any sufficiently large \(R_0\), consider a connected component \(O\) of \(\{|x|>R_0:s(x)\ne0\}\) which is unbounded. On this single end the outgoing flux
\[
                  \int_{O\cap\partial B_r}\Im(\bar s\,\partial_r s)\,dS
\]
is a strictly positive constant for almost every \(r>R_0\). Moreover \(O\) contains all sufficiently distant points of an open solid cone on which the far-field amplitude is bounded away from zero. In particular a compact-source radiating field cannot have a separate unbounded Dirichlet region of zero net flux, even if its angular opening narrows toward one direction. No geometric regularity or expansion assumption on the zero walls of that region is required.

For any original smooth sound-soft CB body illuminated by the prescribed single unit plane, all the two-dimensional real common zero sheets of its **scattered** field are contained in a bounded set. Outside a sufficiently large ball the zero set has local real dimension at most one, and the nonzero set there is connected. In the entire own fluid there is just one unbounded component of the nonzero set, containing the full boundary collar; all remaining components together lie in a bounded set. No fluid open patch of any connected unbounded real analytic regular surface in \(\mathbb R^3\) can be a zero patch of that scattered field. Radii can depend on the experiment. This excludes also the isolated angular ends left open by the previous Hermite splitting at ordinary angular zero arcs. The result imposes no genus, star-shapedness or connected-common-fluid restriction.

## Proof

On the compactified exterior put \(t=1/r\) and write
\[
                         s(r\theta)=e^{ikr}w(t,\theta)/r .
\]
The complex amplitude \(w\) is real analytic on a neighborhood of \([0,t_0]\times S^2\) for small \(t_0>0\), with \(w(0,\theta)=F(\theta)/(4\pi)\) in FF4 units. Indeed in the outgoing Green representation from a fixed compact sphere use the branch of \((1-2t\theta\cdot y+t^2|y|^2)^{1/2}\) equal to one at zero. Subtracting one and dividing by \(t\) is analytic; the source normal derivative has the same property. Integration is uniform in compact complexified angular patches. In particular \(w,\partial_t w,\nabla_\theta w\) are uniformly bounded. We use real global subanalyticity only on finite compact charts, where these analytic functions and the normalization \(w/|w|\) off its zeros are definable in the restricted analytic structure.

We first prove a pointwise estimate for the phase differential, using no radial interval free of zeros. Write \(q=w/|w|=(\cos\phi,\sin\phi)\) off the zero set; the differential of \(\phi\) is intrinsically defined without a global phase choice. There are \(C>0,\delta>0\) with
\[
          |\partial_t\phi|\le C t^{-1+\delta}
                       \bigl(1+|\nabla_{S^2}\phi|\bigr)                 \tag{1}
\]
at every such point for small \(t>0\). Consider the bounded smooth globally subanalytic graph \(M=\{(t,\theta,q(t,\theta)):0<t<t_0,\ w\ne0\}\), with the product Euclidean and sphere metrics. It has a submersion to \(t\). At a point let \(m\) be the least norm of a tangent lift of \(dt=1\); it is finite, attained and definable (equivalently the inverse norm of the tangential gradient of \(t\)). Its supremum \(m_*(t)\) over the nonempty fiber is definable with possible value infinity. These fibers are nonempty near zero because \(F\not\equiv0\).

Here are details of the bound on \(m_*\). If it were infinite for arbitrarily small \(t\), definability would make it infinite on a whole sufficiently small interval, and definable choice would give a section of the graph with \(m\ge t^{-2}\). A bounded one-variable globally subanalytic section has convergent Puiseux parametrizations in \(t\) near zero; on shrinking the interval it is differentiable and its derivative is bounded by \(C t^{-1+\eta}\) for some \(\eta>0\). This follows also by real analytic curve parametrization of its bounded graph and inversion of the first nonzero power in the \(t\) coordinate. Constant coordinates cause no difficulty. Its derivative has \(dt=1\), contradicting the chosen \(m\). Therefore \(m_*(t)\) is finite for all small \(t\). Now use definable choice with \(m\ge m_*(t)/2\). The same Puiseux derivative argument for this new bounded section gives \(m_*(t)\le C t^{-1+\delta}\); one may take \(0<\delta\le1\). These are the elementary one-variable curve selection and parametrization properties of globally subanalytic sets. For related gradient inequalities see K. Kurdyka, *On gradients of functions definable in o-minimal structures*, Ann. Inst. Fourier 48 (1998), https://www.numdam.org/article/AIF_1998__48_3_769_0.pdf .

Take the minimizing tangent vector at any point, with \(t\)-component 1, angular component \(\xi\), and \(S^1\) component of norm \(|\partial_t\phi+d_\theta\phi(\xi)|\). Both the latter and \(|\xi|\) are bounded by \(m_*(t)\), which proves (1). Since the true spatial tangential phase-gradient norm equals \(t|\nabla_{S^2}\phi|\), the physical current \(J=\Im(\bar s\nabla s)\) satisfies
\[
 |J_r-k|s|^2|
 \le C\left(r^{-1-\delta}|s|^2+r^{-\delta}|s|\,|\nabla s|\right) .       \tag{2}
\]
At \(s=0\) both sides vanish. The nonzero angular factor may have arbitrarily close zeros, across which a raw unweighted angular phase derivative need not be bounded.

For a connected exterior component \(O\) as in the statement, \(s\) vanishes on its boundary lying strictly outside \(B_{R_0}\). Its restriction by zero to the other components belongs locally to \(H^1\) in the open exterior, with weak gradient \(\mathbf1_O\nabla s\) a.e. For example multiply by cutoffs of \(|s|/\epsilon\) vanishing up to \(\epsilon\), with derivative of the product controlled by \(C|\nabla s|\) on the shrinking transition region. The zero extension off \(O\) is legitimate at that stage because it vanishes near the local separating zeros. Tests with the restricted conjugate times a smooth radial cutoff show from the true Helmholtz equation that the radial flux through \(O\cap\partial B_r\) is a constant \(Q\) a.e. for \(r>R_0\). The ordinary uniform radiation expansion gives
\[
 Q= k\int_{O_r}|F(\theta)/(4\pi)|^2\,d\theta+O(1/r),\qquad
                       O_r=\{\theta:r\theta\in O\}.                     \tag{3}
\]
In particular \(Q\ge0\).

Suppose \(Q=0\). In the exact flux formula the real derivative of \(1/r\) gives no imaginary contribution, so
\[
    k\int_{O_r}|w|^2\,d\theta
            =r^{-2}\Im\int_{O_r}\bar w\,\partial_t w\,d\theta .
\]
Cauchy–Schwarz and the uniform bound on \(\partial_t w\) give \(\int_{O_r}|w|^2d\theta\le C r^{-4}\). Consequently \(H(R)=\int_{O,\ |x|>R}|s|^2dx<\infty\). A Caccioppoli estimate across the same zero extension gives
\[
            \int_{O,\ |x|>R+1}|\nabla s|^2\,dx\le C_k H(R)              \tag{4}
\]
for large \(R\). Indeed use a radial cutoff zero below \(R\), one above \(R+1\), with a second uniformly Lipschitz cutoff at a large upper radius, and test the restricted Helmholtz equation; the cross term is absorbed by half the gradient norm. Take the upper cutoff to infinity using the \(L^2\) tail bound and Fatou. Now integrate the zero radial flux over all spheres of radius \(>R+1\). By (2), Cauchy–Schwarz and (4),
\[
 (k-C R^{-1-\delta}) H(R+1)
            \le C R^{-\delta}H(R+1)^{1/2}H(R)^{1/2}.
\]
Thus \(H(R+1)\le C R^{-2\delta}H(R)\). Iteration makes \(H(R)\) decay faster than every inverse power; for example the factors eventually stay below a fixed number less than one, which already gives exponential decay in the integer radius.

An unbounded nonzero component cannot have such decay. The region \(\{0<t<t_0:w(t,\theta)\ne0\}\) has finitely many globally subanalytic connected components. The far tail of \(O\) is a union of these if \(R_0\) is enlarged for the compactification, since a connected component of the smaller exterior's nonzero set lies in a single component of the larger exterior domain; if \(R_0\) is already there this is immediate. The radial projection of the unbounded connected \(O\) contains all sufficiently large radii. Thus for small \(t\) its angular section \(A_t=O_{1/t}\) is a nonempty definable open set. Consider
\[
 b(t)=\sup_{\theta\in A_t}\min(1,\ |w(t,\theta)|,\
                 \operatorname{dist}(\theta,S^2\setminus A_t)).
\]
Use distance 1 if the complementary set is empty. This is a positive bounded globally subanalytic function, so \(b(t)\ge c t^M\) for some \(M\ge0\) and all small \(t\), again by one-variable parametrization. Near a point attaining at least half this bound, an angular disk of radius \(c' t^M\) lies in \(A_t\) and has \(|w|\ge c't^M\), using the uniform angular Lipschitz bound. Hence \(\int_{O_r}|w|^2d\theta\ge c''r^{-4M}\). Integration over one radial unit interval gives the same polynomial lower bound for the tail up to constants, a contradiction. This proves \(Q>0\). For the cone assertion choose in (3), along radii tending to infinity, directions in \(O_r\) with \(|F|\) bounded below uniformly. A subsequential limiting direction is a nonzero point of \(F\). A small connected angular sector about it stays entirely in \(\{s\ne0\}\) above a fixed radius, and meets \(O\) on the selected subsequence, so its entire tail lies in \(O\).

The same proof with a union of components applies to an open source-free region with zero Dirichlet boundary and no incoming net radial flux; the exterior nonzero part of its tail is a union of the finitely many indicated components. Equivalently each unbounded such part would make a strictly positive contribution and all exterior components have nonnegative constant flux.

For an original body \(D\), \(s=-e^{ikd\cdot x}\ne0\) on its entire connected wall. There is one connected fluid collar on which \(s\ne0\). Any global fluid component of \(\{s\ne0\}\) disjoint from that collar has zero radial flux: its zero extension is supported away from the wall, and the same imaginary identity can be tested through the origin with compact radial cutoffs, giving constant zero. On its far tail it is a union of entire nonzero exterior components. A bounded component of the exterior truncation has zero flux for large radii, while every unbounded one has strictly positive flux as just proved. Thus no disjoint global component can reach an unbounded end. Moreover all disjoint global components together are confined to one ball: there are only finitely many connected nonzero components of the compactified exterior region, and the bounded ones have a common radius bound. There must be an unbounded global component because the full \(F\) is nonzero. It is the component containing the collar.

Finally use the reduced real common divisor of the two physical real analytic quadratures of \(s\) in the fluid. We recall the sign construction proved in *Finiteness of all straight nodal lines of a physical scattered wave*, native run 20261130T082352Z_ebd6abbd2b6e. In real analytic neighborhoods of joint zeros take the squarefree generator of the codimension-one common complexified factors, real on real points by Weierstrass preparation and conjugation invariance. The residual cofactors have common complex zero set of codimension at least two; this persists on shrinking representatives. The singular set of a reduced hypersurface also has ambient complex codimension at least two, so these reduced generators agree up to real analytic units on overlaps. Near the material take the unit generator, available because the full trace is nonzero. The real transition line bundle over \(\mathbb R^3\) is trivial. Its local equations therefore define a globally consistent sign off the divisor, positive on the collar, and the sign changes across any regular real common hypersurface counted without multiplicity. A real common zero locus of local dimension two has nearby ordinary real hypersurface points where such a sign change occurs: real loci of the residual complex codimension-two parts, of intersections of distinct factors, or of the singular loci of the reduced factors have real dimension at most one, by complexification of real analytic strata. In particular the negative side has open points where \(s\ne0\). Such points cannot belong to the positive collar component, so all negative sides are bounded together by the preceding argument. This confines all local-dimension-two points to a ball. Beyond a larger ball the real analytic zero locus has dimension at most one and its removal from the connected open exterior of that ball leaves it connected, by locally finite stratification and perturbation of compact paths.

If \(s\) vanishes on a fluid open patch of a connected unbounded real analytic regular surface, analytic continuation along that surface cannot terminate against \(\bar D\): along a surface path the first wall hit would have limiting \(s=0\) whereas its trace is \(-p\). Path connectedness and the identity theorem therefore put the entire surface in the own fluid with zero trace there. Its two-dimensional points would be unbounded, already excluded. No second illumination enters any of these arguments.


# Included complete dependency 25_C023_complete_finitedata_theorem.md

# Finiteness of the complete actual fixed-plane obstacle fiber

Fix k>0 and d in S^2, and the coefficient-one incident field p(x)=exp(ik d dot x). An admissible obstacle D is a bounded open one-sided C-infinity subset of R^3 whose exterior G_D=R^3 minus closure(D) is connected. Neither D nor its boundary is assumed connected. No convexity, analyticity, symmetry, nesting, size, multiplicity or finite-parameter restriction is imposed. Let U_D=p+s_D be its actual sound-soft total field, zero on the whole boundary, with s_D outgoing.

For every prescribed full complex far-field function F, the class of all admissible D having far field F is FINITE.

A carrying geometric conclusion is the following. In any family of at least three distinct such same-data obstacles for which ONE set E is the unbounded component of G_i intersect G_j for every distinct pair, set K=R^3 minus E and O_i=boundary(K) intersect G_i. For each j different from i, O_i is a union of connected components of the compact smooth surface boundary(D_j). All nonempty O_i are pairwise disjoint. At most one O_i is empty. Consequently no infinite family with that fixed pairwise filled hull exists.

This is unconditional fiber finiteness for the entire stated physical class, not original alternative A: the finite fiber has not been proved to contain at most one member. It constructs no exact same-plane counterpair. No normalization of the physical incidence or deletion of boundary sources is used. No fixed-nonzero-parameter entire-incidence claim about the canonical dipole constructions is made.


# Included complete dependency 26_C023_full_bound_proof.md

# Complete standalone finiteness proof

# Finite outer-region coding for an actual single-plane scattering fiber

Fix k>0, d in S^2, and the coefficient-one incidence p(x)=exp(ik d dot x). An admissible obstacle is a nonempty bounded open one-sided C-infinity subset of R^3 with connected exterior G_D=R^3 minus closure(D). Neither obstacle nor boundary connectedness, convexity, nesting, symmetry or a size bound is assumed. Its total field U_D=p+s_D has zero trace on the whole boundary and s_D is outgoing. Fix one admissible D_* and its actual field U_*=p+s_*. Let H be the complete class of admissible D with the same full complex far field as D_*.

Choose R so that closure(D_*) is contained in B_R and |s_*(x)|<1 for all |x|>=R. Such an R exists. Put

 v_2(k)=12 pi^2 (3/5)^(3/2) k^(-3),
 N_*=floor(volume(B_R minus closure(D_*))/v_2(k)).

(1) The open set O_*={x in G_*: U_*(x)!=0} has exactly one unbounded connected component C_infinity and finitely many bounded connected components C_1,...,C_M, with M<=N_*. Each bounded component C_i supports TWO linearly independent real functions in H_0^1(C_i) solving -Delta u=k^2 u weakly; in particular volume(C_i)>=v_2(k). No smoothness or noncriticality of the nodal boundary is assumed.

(2) For D in H, let E_D be the UNBOUNDED connected component of G_* intersect G_D. Then closure(D) is contained in B_R, and boundary(E_D) intersect G_* is contained in {U_*=0}. Each C_i, including C_infinity, is wholly inside or wholly outside E_D; C_infinity is inside. The binary code

 I(D)={i in {1,...,M}: C_i is outside E_D}

determines E_D exactly. Consequently the number of distinct unbounded common-exterior regions E_D over the COMPLETE fiber H is at most 2^M, hence at most 2^N_*.

This counts filled-union exterior regions, NOT necessarily distinct obstacles. Bounded common-exterior cavities are retained. There is no assertion that fields coincide on those cavities.

(3) The actual upper fiber H_+={D in H: D_* is a subset of D} has cardinality at most 2^M. Its members are exactly the admissible supersets whose entire new boundary in G_* lies in {U_*=0}; necessity and sufficiency use the same physical U_* and its outgoing part. If any finite list of actual members A_1,...,A_J of H is contained cofinally below H (each D in H contains at least one A_j), then H is finite, with the sum of their corresponding upper-fiber bounds as an upper bound. Existence of such a finite list is NOT asserted.

(4) The finite exterior-menu bound can be made UNIFORM over all anchors in H: the same R just chosen works for every anchor, so each has at most K=2^floor(|B_R|/v_2(k)) distinct common-exterior regions with other members of H. If H is infinite, it contains a countably infinite subfamily of DISTINCT obstacles D_1,D_2,... and ONE fixed unbounded open set E such that, for every i!=j, E is the unbounded component of G_(D_i) intersect G_(D_j). Thus every pair in this subfamily has exactly the same filled-union exterior, and all its actual fields equal the same field on E. This is a necessary structure for an infinite physical fiber, not proof that such a subfamily exists or is impossible. No equality of fields in its bounded common-exterior cavities is asserted.

These are standalone physical statements for the fixed coefficient-one plane and the original admissible class. They do not prove full-fiber finiteness, full-class uniqueness, or an exact counterpair. They do not supply entire incidence for the affine or exponential-gap dipole constructions. The original goal remains UNRESOLVED.


# Primary grounding and exact dependency boundary

Primary paper LZ: Hongyu Liu and Jun Zou, "Uniqueness in an inverse acoustic obstacle scattering problem for both sound-hard and sound-soft polyhedral scatterers," Inverse Problems 22 (2006), 515--524, DOI 10.1088/0266-5611/22/2/008. Author PDF https://www.math.cuhk.edu.hk/~zou/publication/inverseliu06.pdf is saved as LZ.pdf with pdftotext extraction LZ.txt. The definitions, Section 2 carrying reflection construction, and complete Section 3 proof were read.

Its Theorem 2 states: a compact polyhedral scatterer in R^N, N>=2, with connected complement and boundary composed of finitely many cells (closures of open subsets of affine hyperplanes, permitting solid polyhedra and screens), is uniquely determined by a single full complex far-field pattern for one plane exp(ik x dot d), with k>0,d fixed. In its terminology the Dirichlet set consists of points admitting a local ZERO HYPERPLANE, not the whole complex zero set. Lemma 4 continues each flat patch in its hyperplane. The proof reflects by Euclidean isometries, transports zero planes along a path in the exterior, and uses a uniform positive path clearance to force a contradiction. Curved reflection does not preserve Delta+k^2, so this uniqueness theorem is NOT applied to our arbitrary smooth obstacles. The present proof uses neither a reflected field nor a nodal-plane ordering. Its components are those of {U!=0} for the full complex field. Source statements about several sound-hard waves likewise do not apply.

Primary spectral provenance LY: Peter Li and Shing-Tung Yau, "On the Schrodinger equation and the eigenvalue problem," Communications in Mathematical Physics 88 (1983), 309--318, DOI 10.1007/BF01213210, no arXiv id. Its classical Dirichlet sum bound is sum_(j<=q) lambda_j >=[n/(n+2)](2pi)^2 |B_1|^(-2/n) q^(1+2/n) |Omega|^(-2/n) for a bounded domain in R^n. The Euclid PDF retrieval actually failed with SSL EOF; its web endpoint returned a challenge and the publisher endpoint supplied only a preview. These failures are recorded in src0.json. We have NOT claimed to read its inaccessible original proof, and do NOT invoke that theorem from an abstract. Section 1 below proves the exact, slightly more directly phrased phase-space estimate needed here from Fourier Plancherel and Bessel; it works for q arbitrary orthonormal H_0^1 eigenfunctions, without relying on the first-q hypothesis. The classical origin of that Fourier argument is acknowledged; it is not counted as a new spectral inequality.

Native theorem searches were actually run for the fiber and Fourier subgoals. The returned torus, elastic-medium and multi-incidence results were not applicable and were not imported. Relevant exact outputs are in search.json and tool records. C015's supplied f018 statement is used only for a statement-level scope comparison; no absent carrying proof is a premise.

All local PDE/Fourier ingredients required by the new proof are stated and justified below. No canonical dipole coefficient, source-tail bound, old verifier result, or source hash is a mathematical assumption. The full original uniqueness target is not submitted as proved.


# Proof of finite outer-region coding

## 0. Scope, conventions and basic dependencies

All functions and domains below are the ACTUAL fields and obstacles in S.md. No freely prescribed boundary residual, truncated incident wave, auxiliary standing wave, or complex continuation across an unproved domain is used. Lebesgue volume is denoted |A|. Complex Sobolev spaces mean two real Sobolev components. Fourier transform is unitary: fhat(xi)=(2pi)^(-3/2) integral exp(-i xi dot x) f(x) dx. H_0^1(Omega) is the closure of C_c^infinity(Omega) in H^1, also for nonsmooth open sets.

We use basic Fourier Plancherel/Bessel identities, smooth-boundary Dirichlet regularity for the stated physical solution, and the elementary local analyticity/unique continuation of constant-coefficient Helmholtz solutions. Brief local justifications sufficient here are as follows. On any sufficiently small ball compactly contained in a Helmholtz solution domain, Green representation on a slightly larger concentric sphere writes the field as layer kernels with sources separated from the ball. The kernel exp(ik|x-y|)/(4pi|x-y|) is real analytic in x away from y, with convergent Taylor expansions on smaller balls, also after normal differentiation in y. Thus the field is real analytic locally. A real analytic function zero on a nonempty open set is zero on a connected domain, by propagation of its vanishing Taylor series through overlapping balls. A nonzero real analytic function on a connected domain has a measure-zero zero set: cover by small boxes in rotated coordinates where a finite derivative in the final coordinate is bounded away from zero; on each line the restricted function then has finitely many zeros by Rolle's theorem. Such boxes exist at each point, since otherwise all derivatives vanish there. Fubini and a countable subcover prove the assertion.

For clarity, the far-field uniqueness fact used here can be seen directly from outgoing spherical harmonics. Outside a ball containing both obstacles, each outgoing difference has expansion sum a_lm h_l^(1)(kr) Y_lm(theta), obtained by projecting the PDE and selecting the outgoing radial solution. Its far-field harmonic coefficient is a_lm (-i)^(l+1)/k. Zero far field implies every coefficient zero, hence zero on that exterior ball; local analyticity then propagates equality precisely throughout the UNBOUNDED common-exterior component. We make no assertion on other overlap components. The corresponding expansion and smooth Dirichlet solutions are classical physical PDE facts, not a premise about inverse uniqueness. The radial equation follows by projection using Delta_S Y_lm=-l(l+1)Y_lm; its two solutions are j_l and y_l, and Sommerfeld selects h_l^(1)=j_l+i y_l. Equivalently one can obtain this expansion from Green representation on a sphere, where the smooth trace coefficients give normal convergence outside any larger sphere. This also justifies projection of the far field without interchanging a nonuniform high-degree asymptotic.

No old certificate or old PASS is a proof dependency. The phase-space estimate below is proved in full and only uses Plancherel and Bessel. Its connection with Li--Yau is literature provenance, not a missing black box.

## 1. Two-field volume estimate on arbitrary bounded open sets

Let Omega be a bounded open set of volume V, and let f_1,...,f_q be real L^2(Omega)-orthonormal members of H_0^1(Omega) satisfying -Delta f_j=k^2 f_j weakly. Their zero extensions lie in H^1(R^3). Testing with f_j and applying Plancherel gives

 integral F(xi) dxi=q,  integral |xi|^2 F(xi) dxi=q k^2,
 F(xi)=sum_j |fhat_j(xi)|^2.

Bessel's inequality in L^2(Omega), applied to the function (2pi)^(-3/2) exp(i xi dot x), gives 0<=F(xi)<=V/(2pi)^3=:B. This cap does NOT contain an extra factor q. Put L=(6pi^2 q/V)^(1/3), so B |B_L|=q. For |xi|<L both factors in

 (|xi|^2-L^2) [F(xi)-B 1_(|xi|<L)]

are nonpositive, and for |xi|>L both are nonnegative. Integrate. The mass difference is zero. Therefore

 q k^2 >= B integral_(|xi|<L) |xi|^2 dxi
          = (3/5) q L^2.

It follows that

 V >= 6pi^2 q (3/5)^(3/2) k^(-3).                 (1)

In particular q=2 gives v_2(k). This proof does not require boundary regularity of Omega, a full eigenbasis, or that k^2 be its first eigenvalue.

## 2. Actual plane asymptotics force two independent real restrictions

Write U_*=u+i v. Both u and v are real analytic Helmholtz solutions on the connected G_*. They are linearly independent on EVERY nonempty open subset of G_*. Indeed, a real relation alpha u+beta v=0 on such a set propagates to G_*. At infinity it would imply

 alpha cos(k d dot x)+beta sin(k d dot x)+O(1/|x|)=0.

For any nonzero (alpha,beta), choose c with alpha cos(kc)+beta sin(kc)!=0 and a unit e perpendicular to d. Along x=c d+n e the first expression is a fixed nonzero number whereas its error tends to zero. Contradiction. This is where the exact plane and the actual outgoing decay are used. A constant-phase auxiliary field would not satisfy this step.

The real analytic zero set Z_*={U_*=0} has measure zero in G_* (it is contained, for example, in the zero set of the nontrivial u). Its critical points are NOT discarded.

## 3. Full H_0^1 restriction to a bounded complex nodal component

Choose R as in the statement. Since |p|=1, U_* has no zeros for |x|>=R. The connected exterior of the ball is contained in one component C_infinity of O_*. Every unbounded component must meet that exterior, so it is the unique unbounded one; all other components are contained in B_R minus closure(D_*).

Let C be any bounded component of O_*. Extend U_* by zero inside closure(D_*), calling the extension w, and multiply by a smooth compact cutoff equal to one on a neighborhood of closure(B_R). This is a continuous compactly supported H^1(R^3;C) function: smooth-boundary zero Dirichlet trace gives its H^1 zero extension. On a bounded neighborhood of B_R it is also Lipschitz, because the physical field is smooth up to the compact C-infinity boundary and vanishes there. The component C is a component of {w!=0} in this neighborhood, and w vanishes on its whole boundary, including boundary points on D_*.

Here is an explicit restriction argument, avoiding any regularity assumption on boundary(C). For epsilon>0 define on C

 w_epsilon=(1-epsilon/|w|)_+ w,

and set it to zero elsewhere. Its support is a compact subset of C: any limit point from C with |w|>=epsilon remains in the same nonzero component by continuity and a connected small ball. The map z -> (1-epsilon/|z|)_+ z is Lipschitz. Cutting its value to zero outside C creates no jump because it vanishes in a neighborhood of boundary(C); equivalently it is locally the composition or zero. Thus w_epsilon is H^1 with compact support in C and can be mollified within C, so belongs to H_0^1(C).

As epsilon decreases to zero, these functions converge in H^1(R^3) to w 1_C. For values use domination by |w|. For gradients on C, the error tends to zero almost everywhere and is bounded by a fixed multiple of |grad w|: outside {|w|<=epsilon} its additional term has factor at most epsilon/|w|, and inside that set both derivatives are uniformly bounded by |grad w|. On the complement the gradients are zero. The dominated-convergence argument may first be applied to differences of two cutoffs to avoid presupposing that the limit has a weak derivative. Consequently w 1_C is an H^1 limit, and U_*|C lies in H_0^1(C). Its real and imaginary parts belong to the real H_0^1(C).

The Helmholtz equation holds weakly on C by restriction; density of C_c^infinity(C) extends the weak identity to H_0^1(C) tests. By Section 2 its two real parts are independent there. Gram--Schmidt gives q=2 orthonormal real eigenfunctions and (1) gives |C|>=v_2(k).

Distinct components are disjoint open sets. Applying this bound to any finite selection gives M v_2(k)<=|B_R minus closure(D_*)|. Hence there are finitely many, with M<=N_*. This proves part (1), including all critical nodal points and nonsmooth component boundaries.

## 4. Competitor radius and boundary of the unbounded common exterior

Fix any D in H, with no inclusion assumption, and let E be the unbounded component of G_* intersect G_D. Far-field equality and Section 0 give U_D=U_* on E.

First D cannot reach radius R. If r_max=max_closure(D) |x|>=R, let x_0 be a maximizing boundary point. Its outward radial ray {(1+s)x_0:s>0} is outside closure(D), outside closure(D_*), and connected to infinity in their common exterior. Thus it lies in E. The equality there and continuity up to x_0 give U_*(x_0)=U_D(x_0)=0, contradicting |U_*|>=1-|s_*|>0 for radius>=R. Hence closure(D) is contained in B_R. This proof uses only the component reaching infinity.

If x belongs to boundary(E) intersect G_*, then x belongs to boundary(D). To see this, it cannot be in D, since a neighborhood would be disjoint from E. If it were in G_D, a small ball around x would lie in G_* intersect G_D; that connected ball meets E and must lie in the same component, contradicting x in boundary(E). Thus x in boundary(D). Approach x through E. Continuity of U_* in G_* and the whole zero trace of U_D give U_*(x)=0. Therefore

 boundary(E) intersect G_* is a subset of Z_*.             (2)

Every connected component of O_* is wholly inside or wholly outside E, since (2) prevents any crossing of boundary(E) within that component. The component C_infinity is inside E, since they both contain the exterior of B_R.

## 5. Codes determine the exact open exterior, not only its measure

We need a small geometric fact to handle possible cavities and contacts. E is regular open, meaning E=int(closure(E)). Let K=closure(D_*) union closure(D). Each closure is regular closed because the obstacle is one-sided C-infinity, and their finite union is regular closed: K=closure(D_* union D). The set H_0=R^3 minus K is open, and E is one of its components. If x is in int(closure(E)) and in K, the regular-closed property gives a point of D_* union D inside an arbitrarily small ball about x; an open neighborhood of that point is disjoint from closure(E), contradiction. Thus x in H_0. A small connected ball in H_0 about x meets E, so belongs to E and x in E. The reverse inclusion E subset int(closure(E)) is automatic. This proves regular openness even when union boundaries touch or meet nonsmoothly.

Two competitors with the same I(D) have identical intersection with O_* by Section 4. Their exteriors differ, if at all, only in Z_* inside G_*, and neither exterior meets closure(D_*). Thus their symmetric difference has measure zero. Two regular open sets that agree almost everywhere are equal: if x lies in E_1 but not in closure(E_2), a small ball in E_1 minus closure(E_2) has positive measure; otherwise E_1 subset closure(E_2), hence E_1 subset int(closure(E_2))=E_2. Interchange indices. This proves injectivity of the code into possible exteriors, and the bound 2^M in part (2).

The proof has NOT replaced E by all of G_* intersect G_D. Bounded components of that intersection can lie outside E, including inside cells coded as removed. No equality of U_* and U_D there was used or obtained.

## 6. Exact upper-fiber application and the finite-anchor conditional

If D_* subset D, then G_D subset G_*. Connectedness of G_D implies E_D=G_D. Its code therefore determines G_D, hence closure(D), hence D by one-sided regular openness. Part (2) proves |H_+|<=2^M, covering nonnested supersets as well as inclusion chains.

Here is also the claimed exact physical characterization. Necessity follows from equality of fields on G_D and continuity on its boundary. Conversely, take any admissible superset D of D_* whose boundary points in G_* all satisfy U_*=0. A boundary point of D in closure(D_*) must lie on boundary(D_*): no point of the open D_* can be on boundary(D). Thus U_* has zero trace there as well. The restriction of the ACTUAL U_* to G_D solves (Delta+k^2)U=0, has zero trace on the ENTIRE boundary of D, and is p plus the restriction of the same outgoing s_*. Exterior Dirichlet uniqueness identifies it with U_D. One may justify that standard uniqueness by Green's identity, whose imaginary part on a large sphere gives zero outgoing far-field norm for a homogeneous-incident zero-trace difference, followed by Section 0. Therefore its far field is exactly the given F. This is a genuine admissible physical test, with no incidence substitution.

Finally, if actual same-data obstacles A_1,...,A_J are such that each D in H contains at least one A_j, then H is a subset of the union of their upper fibers. Each upper fiber is finite by what was just proved, so the sum of their respective bounds bounds |H|. This proves the stated conditional and nothing about existence of these anchors.

## 7. Uniform menu and the actual infinite-fiber reduction

Section 4 showed that EVERY obstacle of H is contained in B_R. Each of its fields equals U_* outside B_R, so the very same R has |s_D|<1 there. The bounded-component estimate applied with D as anchor has at most floor(|B_R|/v_2(k)) components, regardless of D. Hence each anchor has at most K=2^floor(|B_R|/v_2(k)) distinct unbounded common-exterior regions with other members of H.

Suppose H is infinite, and take a countably infinite set of distinct members. Color the unordered pair {D,D'} by its actual unbounded common-exterior open set E_(D,D'). This is a symmetric color; there need not be finitely many colors globally. At each vertex at most K colors occur by the uniform menu estimate.

Here is the elementary selection argument, including the part for a merely locally finite set of colors. Choose a vertex v_1, and among its finitely many colors choose one, L_1, attained on an infinite remaining set T_1. Choose v_2 in T_1, and an infinite T_2 subset T_1 minus {v_2} on which edges from v_2 have one color L_2. Continue, using the finite pigeonhole principle at every step. Then for m>n, the edge from v_n to v_m has color L_n. There can be no more than K distinct colors among the L_n: if K+1 distinct ones occurred by some finite stage, any later v_m would have K+1 distinct colors incident to it. One of the finitely many colors L_n therefore occurs infinitely often. Restrict to those v_n. Every edge in this infinite subfamily has that one color, a single ACTUAL open set E.

All obstacles of this subfamily avoid E and all fields equal the initial field there by the physical equality already proved. The compact regular closed set R^3 minus E is the filled union of every pair, with its bounded common-exterior cavities included. Nothing in the color argument identifies the fields in these cavities, removes them, or gives a common admissible inner anchor. This proves exactly part (4), which is a full-fiber necessary condition useful for the downstream attack.

## 8. Final scoped theorem and first unproved implication

Sections 1--7 prove precisely parts (1)--(4) of S1.md under its physical assumptions. The exact scope retains every component of the obstacles and the same fixed coefficient-one plane. The elementary phase-space bound, phase independence, radius existence, and pairwise filled-difference ideas are background. The consequence proved here is a finite menu of actual unbounded common exteriors for the complete fiber, finite actual upper fibers (not only chains), and the uniform-menu reduction of any hypothetical infinite fiber to one fixed pairwise filled hull.

No statement of full-class uniqueness follows. Distinct obstacles can have the same code unless inclusion is known. No actual counterexample to uniqueness or to full-fiber finiteness has been produced. The first missing implication of this new route is control of all actual same-data competitors within one fixed filled-hull class, sufficient to exclude an infinite such class; finite physical inner anchors would suffice but are not constructed. Even full-fiber finiteness would still require excluding a distinct pair.

The older affine/exponential-gap entire-incidence arrow remains unresolved and unexcluded. This proof makes no application of their canonical F/core construction and needs no replay of it. It is a separate structural attack with the original plane throughout.


# New carrying argument: exclusion of accessible tangent openings

## Dependencies and source status

The exact phase008 finite-menu statement and its full proof appear earlier in this submission. They are reconstructed mathematics, not a historical verdict premise. Only their finite-menu/homogeneous-family conclusions and elementary physical PDE facts are needed. The compactness/cavity-volume theorem and its normalization are NOT used. The phase008 author-only EDGE proof is not imported: all geometry needed below is proved directly, and no nonzero normal derivative is assumed at an edge.

Primary grounding is Agnid Banerjee and Nicola Garofalo, "Quantitative uniqueness for elliptic equations at the boundary of C^{1,Dini} domains," arXiv:1605.02363v1, paper_id BG1605.02363, Theorem 1.1. Its precise assertion is: on a bounded connected C^{1,Dini} domain Omega, with uniformly elliptic Lipschitz matrix A (ellipticity constant lambda and Lipschitz bound K), real potential V in W^{1,infinity} bounded there by M, and a bounded real weak W^{1,2} solution of div(A Du)=V u, suppose u is continuous and zero on an open boundary portion Gamma containing boundary(Omega) intersect B_2(x0), x0 in Gamma, with sup_(Omega intersect B_1(x0)) |u|>=1 and ||u||_infinity<=C0. Then for sufficiently small r, sup_(Omega intersect B_r(x0)) |u|>=B r^{C(1+sqrt(M))}, with positive B,C and the small radius depending on dimension, ellipticity, Lipschitz bound, C0 and the Dini character. Dini means the modulus of continuity of the boundary normal has finite integral against dr/r. Smooth boundaries satisfy this locally. The paper's Sections 3--7 carry the shifted-center frequency proof; its first variations (4.13), (4.16), (4.21), and the dyadic iteration (7.1)--(7.9) were read along with their supporting argument.

We do NOT apply that general theorem as an unproved black box, nor claim a uniform frequency bound across obstacles. The exact qualitative constant-coefficient smooth-boundary fact needed here is proved in full in Lemma 1 below. The proof specializes the same classical frequency mechanism: a harmonic lift removes the potential, identity principal coefficients remove all matrix changes, and C^2 geometry permits an O(r^2) center displacement. All actual boundary terms are kept. BG.pdf and BG.txt are the downloaded primary paper and its text inside phase009. The related Kenig--Zhao arXiv:2102.07281 was downloaded but its singular-set theorem is not a proof dependency. The native theorem searches returned no applicable full-fiber finiteness result; off-target Maxwell, elastic and polyhedral results are not imported.

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.

## Lemma 2: an accessible tangent secondary zero sheet is impossible

Let u be as in Lemma 1 near 0, with domain z>f(s), s in R^2, f(0)=0, Df(0)=0. Let g be another smooth graph, g(0)=0, Dg(0)=0. Suppose an open set A in the s-plane contains a truncated open cone with vertex 0 and nonempty angular interior, and for all s in A sufficiently near 0,

 g(s)>f(s),  u(s,g(s))=0.

Then these assumptions are incompatible with nonzero u.

To prove this, let m>=1 be the least nonzero derivative order of u at 0, which exists by Lemma 1, and P_m its nonzero homogeneous Taylor polynomial. Smooth one-sided Taylor expansion is legitimate in a smooth graph chart, or using a local smooth extension. Since (Delta+k^2)u=0 on the side, continuity of its differentiated equations to the boundary gives Delta P_m=0. The zero trace and f(s)=O(|s|^2) give P_m(s,0)=0.

Put delta(s)=g(s)-f(s)>0 on A. The ENTIRE short vertical segment from f(s) to g(s) belongs to the closure of the true solution side. The fundamental theorem of calculus gives the exact identity

 0=[u(s,g(s))-u(s,f(s))]/delta(s)
   =integral_0^1 partial_z u(s,f(s)+tau delta(s)) d tau.       (6)

This division is by the strictly positive geometric gap ONLY at s in A, not by a normal derivative or by a positive lower bound on that gap. Uniform Taylor expansion of partial_z u, together with f,g=O(|s|^2), turns (6) into

 0=partial_z P_m(s,0)+o(|s|^{m-1}).                         (7)

For m=1 the error is o(1); for m>=2 the change in the homogeneous polynomial derivative due to a vertical O(|s|^2) displacement is O(|s|^m). Evaluating on rays s=r omega in the cone and dividing by r^{m-1} shows partial_z P_m(omega,0)=0 on an open set of directions. The homogeneous polynomial partial_z P_m(s,0) therefore vanishes identically on R^2. A harmonic polynomial with P(s,0)=partial_z P(s,0)=0 is zero: expand P=sum z^a p_a(s), with p0=p1=0, and use (a+2)(a+1)p_(a+2)=-Delta_s p_a. This contradicts P_m!=0 and proves the lemma, including infinitely flat geometric gaps.

## Lemma 3: three actual members force common tangency at an opening edge

Consider a family of at least three members with one fixed pairwise E as in S. Set K=R^3 minus E. We first give all elementary geometric and physical facts used below, independently of the old EDGE derivation.

Every closure(D_i) lies in K. If x is on boundary(K) and in G_i, then for every j!=i it lies on boundary(D_j): otherwise a small common-exterior ball meeting E would put x in E, or an obstacle interior would separate it from E. In a boundary chart of D_j contained in G_i, its connected exterior half-chart meets E and so is in E. Thus boundary(K) agrees there with boundary(D_j), and its exterior is the actual D_j exterior side. In particular O_i is open relative to boundary(D_j), and U_i=0 there by equality with U_j on E and its whole Dirichlet trace.

The O_i are pairwise disjoint: a point in O_i intersect O_j would have a connected common-exterior ball meeting E, which again would put the point in E. They are relatively open in boundary(K). A point y in the boundary of O_i relative to boundary(D_j), j!=i, lies on boundary(K) by closedness, but in none of the O_h. Indeed membership in O_h would give a relatively open neighborhood in boundary(K) disjoint from O_i if h!=i; if h=i it would be an interior point of O_i in boundary(D_j). Thus y belongs to every closure(D_h), and to no interior D_h since E approaches it. Hence y belongs to every boundary(D_h).

Choose l distinct from i,j. Along O_i, the smooth boundaries of D_j and D_l both agree with boundary(K), with the same outward normal pointing to E. By their continuity, their outward normals at y coincide. Use Euclidean coordinates with y=0 and that normal e_3. Near 0, D_j and D_l are the subgraphs z<f_j(s), z<f_l(s), with f_j(0)=f_l(0)=0 and Df_j(0)=Df_l(0)=0.

In a sufficiently small cylinder, the open epigraph z>max(f_j(s),f_l(s)) is connected: raise points vertically to a common height above both graphs, connect horizontally and descend. It is exactly the local common exterior of j,l, meets E (since E approaches 0), and therefore lies in E. In particular it contains every sufficiently small ray segment epsilon v with v_3>0, because both graphs are O(|s|^2).

Since D_i is disjoint from E and 0 is on its smooth boundary, its interior tangent halfspace {v:nu_i(0) dot v<0} cannot meet {v:v_3>0}. Otherwise for a vector in both, small positive multiples belong simultaneously to D_i and to that epigraph E. The only unit normal with this property is nu_i(0)=e_3. Thus all three walls have the same oriented tangent plane at y, and D_i is locally a subgraph z<f_i(s) with Df_i(0)=0. On O_i in this chart, f_j(s)>f_i(s) and the actual U_i is zero on the upper graph. This is actual exterior geometry, not equality of fields in bounded common-exterior cavities.

## Lemma 4: every opening is clopen on each other obstacle boundary

Fix j!=i. We proved that O_i is relatively open in the compact smooth surface Gamma_j=boundary(D_j). Suppose it has a nonempty relative boundary. There is an accessible boundary point obtained as follows. In a surface chart about any such boundary point, choose a point q of O_i sufficiently close to the complement. The Euclidean distance in chart coordinates from q to the closed complement of O_i is a positive number r, smaller than the distance to the edge of the chart. The disk B_r(q) is contained in O_i and touches its complement at a point y in the chart. Near y this disk contains a truncated open cone. A smooth change to tangent-plane graph coordinates at y preserves the existence of a smaller such cone.

By Lemma 3 all relevant walls are tangent at this y. In common coordinates, the image of O_i in the s-plane contains the just-constructed cone, lies strictly above the graph of D_i, and carries zero actual U_i. Take u=Re U_i. This real field is nonzero on every open subset of the connected G_i: otherwise analytic continuation and its cosine-plus-O(1/|x|) plane asymptotics give a contradiction, exactly as in the carrying finite-menu proof. It is smooth up to the whole boundary and zero there. Lemma 2 therefore applies and gives a contradiction. Thus O_i has empty relative boundary in Gamma_j; it is both open and closed, hence a union of its connected components. No assumption that every opening initially has an edge has been made: the conclusion includes openings that were clopen from the start.

## Lemma 5: exclusion of an infinite fixed-hull physical family

For completeness, all but at most one O_i are nonempty. Write Omega=int(K). The regular openness of E proved in the carrying finite-menu argument implies K=closure(Omega). If D_i!=Omega, then G_i intersects Omega. Otherwise Omega subset closure(D_i), hence K subset closure(D_i), and D_i=Omega by regular openness of D_i. Choose a point of G_i intersect Omega and a path in the connected open G_i to a point outside a ball containing K. The path crosses boundary(K) at a point of G_i, giving a point of O_i. Conversely if D_i=Omega, then closure(D_i)=K and O_i is empty. There is at most one such distinct obstacle.

Fix any index j in an infinite family. For all other indices i except the possible one just discarded, O_i is nonempty. Lemma 4 makes them pairwise disjoint nonempty unions of connected components of Gamma_j. A compact smooth surface has only finitely many connected components: its components are open because it is locally connected, and the open cover by components has a finite subcover. Thus only finitely many such O_i can occur, a contradiction. This proves the exclusion using one fixed actual smooth boundary, with no uniform geometric regularity assumption across different obstacles and no estimates on the actual inner amplitudes.

## Final theorem: unconditional finiteness, with the original remaining obligation

Suppose the full same-plane far-field fiber were infinite. Discard an empty obstacle if that convention is allowed; this leaves an infinite class of nonempty admissible obstacles. The exact finite-menu/homogeneous-family theorem and complete proof reproduced earlier then provide an infinite subfamily with one fixed pairwise E. Lemma 5 excludes it. Therefore the entire original fiber is finite.

The argument respects fixed k,d and coefficient one throughout, whole boundary zero traces, outgoing scattered fields, and all allowed obstacle/boundary components. It never normalizes away the exterior field, deletes a boundary surface source, assigns arbitrary Cauchy data, assumes equality in disconnected bounded overlaps, or assumes analytic boundary Taylor convergence. Only finite Taylor order at one accessible contact is used, and that was proved directly.

No assertion of original alternative A follows: a finite fiber can still have two or more distinct actual members. No admissible counterpair was constructed. The first remaining original physical arrow is to exclude or exactly realize a distinct pair in such a finite same-plane fiber. In particular the third-member geometry used in Lemma 3 is not present for an arbitrary isolated pair; it cannot be silently reused there.

Reproducibility: p.py writes the exact UTF-8 S.md, the carrying C.md, this N.md, complete P.md and req1.json with write_bytes. No floating-point certificate is needed or claimed. The statements and proofs are submitted as one complete standalone physical finiteness theorem; all local carrying lemmas precede its final theorem. The frozen phase008 files remain unchanged.

# Global bounds for collisions between arbitrary similarities of convex templates

## Statement

Fix any two bounded smooth three-dimensional strictly convex templates \(T_1,T_2\) with positive principal curvatures. One may take them equal. Center each at its volume centroid. For every preassigned \(k>0,d\in S^2\) use only \(p=e^{ikd\cdot x}\) and the full complex FF4 of the ordinary sound-soft exterior. Consider \(D_j=a_j+s_j R_j T_j\) with completely independent \(s_j>0,\ R_j\in O(3),\ a_j\in\mathbb R^3\). There are constants \(0<c<C<\infty\) depending only on the two templates such that any **distinct** equal-data pair must have
\[
             c\le k s_1,\ k s_2\le C .
\]
Here both dimensionless scales lie in \([c,C]\). Thus sufficiently large dimensionless size of even one template gives exact uniqueness in this full two-template comparison, uniformly in both orientations, both sizes, relative translation, and the prescribed direction. No finite-frequency approximation is used in declaring data equal.

After common translation, rotation of the incidence to \(e_3\), and dilation to wave number 1, set the first centroid to zero. The parameter set of all these distinct equal-data pairs in \((s_1,s_2,R_1,R_2,a_2)\) at normalized \(k=1\) is compact and subanalytic, with finitely many connected components. In particular limiting identical bodies cannot be used to create a sequence of exact distinct collisions in this normalized set. Emptiness in the intermediate range, and unrestricted CB uniqueness, remain open.

## Proof

The covariance used here follows by substituting \(x=a+sR y\) in the forward problem and its outgoing expansion: the FF4 is
\[
 s\,e^{ik(d-\theta)\cdot a}F_T(R^T\theta;R^Td,ks).
\]
This retains precisely the coefficient-one original plane. In the normalized coordinates \(k=1\), the sizes are the original \(ks_j\); a common translation and rotation preserve equality.

**Convex intersection and the difference eigenfield.** The fluid outside the union of two convex compact bodies is connected. From each point outside both one can choose strict separating support inequalities for it against each body, followed by an unbounded ray whose direction has nonnegative inner product with both separating normals. Such a nonzero direction always exists in three-space. The ray stays outside both and joins the exterior of a housing ball. Equal far fields therefore give the identical total field throughout the common open fluid. If the closures are disjoint, the scattered germs on their own exteriors glue to an entire outgoing solution, hence zero, impossible on a sound-soft wall with a nonvanishing incident wave. If the closures meet but their interiors are disjoint, a separating tangent plane has opposite normals at a contact; the plane off the contact lies in their common fluid locally by strict convexity. Such exposed opposite tangency is ruled out by claim 1 of the historical exposed-contact theorem whose full proof is attached. Thus exact equal-data pairs have overlapping interiors.

If the two materials are distinct, at least one of the open sets \(Q=D_j\setminus\overline{D_i}\) is nonempty. The true field of \(D_i\) in \(Q\) vanishes on all of \(\partial Q\), on its own wall by Dirichlet data, and on the other wall in its own fluid by the accessible common-fluid equality. Boundary limits give the same assertion at intersections. It is nonzero in \(Q\) by unique continuation in the connected own fluid. It belongs to \(H^1_0(Q)\): the field extends locally Lipschitz up to and across its own smooth wall by a smooth one-sided extension, its bounded-domain gradient is bounded, and its modulus in \(Q\) is bounded by a constant times distance to \(\partial Q\). Cut off at distance \(\epsilon\) from the boundary and use the layer-volume limit and this bound for the cutoff derivative, then approximate inside. Testing the Helmholtz equation gives Rayleigh quotient \(k^2\).

**Two uniform high-frequency inputs on fixed templates.** For a fixed template \(T\) and all incident unit directions \(v\), write \(q=\partial_\nu U=e^{ihv\cdot y}b(y,v,h)\) at wave number \(h\). The corrected Kirchhoff theorem gives a global \(O(h)\) bound for \(b\), \(b/h\to2i\,v\cdot\nu\) on compact strictly illuminated sets, and \(b/h\to0\) on compact strictly shadowed sets. The bounds are local-uniform in \(v\). In fact the divided current differs in sup norm from \(i(v\cdot\nu-|v\cdot\nu|)\) by \(O(h^{-1/3})\). We use the original Melrose–Taylor parametrix and its incident-direction symbol formulation in Gell-Redman and Ingremeau, Theorem 3.1. The compact direction parameter is part of their symbol domain \(S^2\times\partial T\). Differentiated bounds for the uncut smooth symbol and the full expansions away from glancing are the corrected Kirchhoff estimates in the appended upstream proof; there the illuminated leading sign is for the **total** conormal. Only a finite set of fixed templates is used, with rotations equivalent to variation of \(v\). [Melrose and Taylor](https://www.sciencedirect.com/science/article/pii/0001870885900933) [Gell-Redman and Ingremeau](https://arxiv.org/pdf/1704.00966) [Anand et al.](https://web.njit.edu/~boubendi/highfreq1.pdf)

First, for any such normalized sequence of rotated, translated, and scaled templates \(K_n\to K\) with scales tending to a strictly positive finite limit and translations bounded, take a common fixed \(d\), \(h_n\to\infty\), and fixed \(\eta\in d^\perp\). For large \(n\) put \(\theta_n=\sqrt{1-|\eta|^2/h_n^2}\,d+\eta/h_n\). The single-layer far formula gives
\[
 \lim_n h_n^{-1}F_{K_n}(\theta_n;d,h_n)
 =2i\int_{\pi_d K} e^{-i\eta\cdot y'}\,dy' ,
 \qquad\pi_d y=y-(y\cdot d)d .
\]
Indeed \(h_n(d-\theta_n)\to-\eta\), while \(b_{K_n}/h_n\) has the divided-current limit above after pullback to the template, since \(s h_n\to\infty\). Projection of the illuminated graph has area Jacobian \(-d\cdot\nu\) and covers the interior of the shadow exactly once. Applied on a single fixed template with variable \(v\), the forward limit \(h^{-1}F_T(v;v,h)=2i|\pi_v T|+o(1)\) is uniform in \(v\); the positive projected areas are bounded above and away from zero.

Second, fix \(\delta>0\). For any one fixed template and any orientation of the incidence, for all sufficiently large \(h\) depending on \(T,\delta\), every **distinct** original CB competitor leaves all wall points with \(v\cdot\nu\le-\delta\) in its own open fluid. This is the uniformly illuminated-cap consequence of the full attached upstream-escape proof. For clarity about uniformity, its supporting point is \(\nu^{-1}(-v)\), a smooth function of \(v\) by positive curvature. Along convergent \(v_n\) use smoothly varying orthonormal frames locally, positive upper and lower curvature bounds and the same finite chart radii. Its stationary and nonstationary phase lower bounds away from the supporting-point cap persist by compactness in the added parameter, also at the compactified large-distance endpoint. The near-boundary change of variable in that proof has a common positive derivative, and the positive-curvature coefficient giving a strict first derivative of the leading modulus has a uniform positive lower bound near distance zero. Bounds on the symbol in that cap hold with all specified finite spatial derivatives locally uniformly in \(v\) by the same fixed-obstacle parametrix off glancing. This gives the strict nonzero upstream ray for all such \(v_n\) from one threshold. The derivative collar reaching the remainder of the cap needs no uniform thickness in \(h\): the cap of normals \(v\cdot\nu\le-\delta\) is connected to \(-v\) within \(v\cdot\nu<-\delta/2\); there \(|q|\ge c_\delta h\). For each fixed problem its exterior wall collar is zero-free and joins the upstream ray. The path and same-normal contact argument in the attachment then put every point of this cap in the distinct competitor's fluid. Compactness of \(S^2\) gives the asserted uniformity. Dilation replaces \(h\) by \(s h\). No uniform estimate over freely varying unknown smooth templates is assumed.

**Exclusion of unbounded scales.** Suppose normalized distinct equal-data pairs have \(M_n=\max(s_{1n},s_{2n})\to\infty\). The forward covariance and forward-area limit force both \(s_{jn}\to\infty\) and the ratio to remain bounded above and away from zero. Indeed on bounded size intervals inclusive of zero the fixed-template far fields are uniformly bounded in the directions, by continuous forward dependence (at zero the three-dimensional Laplace single layer is invertible). For unbounded size the forward value at wave number one grows like \(2i s^2|\pi_{R^Td}T|\) uniformly. Translate the first centroid to zero and divide spatial coordinates by \(M_n\). The resulting experiment has wave number \(h_n=M_n\). Both scaled sizes are bounded above and away from zero; the relative translations are bounded by interior intersection. Extract limits \(K_1,K_2\) of the two similarity sequences, including the orientations and translations. These are nondegenerate smooth positively curved solids. Their closures intersect. Equality at the single incident \(d=e_3\), evaluated at the observation directions \(\theta_n\), gives equality of the Fourier transforms of their two projected indicators. Fourier uniqueness and convex regularity of the planar projections yield the same closed convex shadow \(P\), with nonempty interior, for both limits.

There exist interior intersection points \(x_n\) of the two normalized bodies, after a subsequence, whose projections converge to a point in \(\operatorname{int}P\). If the limiting interiors overlap, fix a point there; it persists in both bodies by convergence of the similarities. Otherwise take interior intersection points of the sequence and a convergent subsequence with limit \(x\). The limit closures touch, have disjoint interiors, and have opposite normals at \(x\) by convex separation and smoothness. If \(\pi_dx\in\partial P\), a planar supporting vector \(w\perp d\) for \(P\) there supplies a common outward supporting normal at \(x\) for **both** solids. Their smooth normals would be equal, a contradiction. Thus \(\pi_dx\) is interior in this case as well.

On the line \(\pi_dx_n+\mathbb R d\) let \(y_{jn}\) be the frontmost wall point of each body. Each such ray through an interior projection of a strictly convex smooth body has a strictly illuminated front, since a horizontal supporting normal would project to a supporting normal of the shadow. Every subsequential limit of \(y_{jn}\) is this front point for the corresponding limiting body: the limiting ray is strictly transverse there, so the two intersections with the limiting wall persist and the front branch is continuous under the similarities. Thus \(d\cdot\nu(y_{jn})\le-\delta\) for a fixed \(\delta>0\) and large \(n\). The two open intervals of the bodies on this line overlap at \(x_n\). The later of their two front endpoints belongs to the **closure** of the other material, including when the front endpoints coincide. Yet the uniformly illuminated-cap result applied to each actual body puts each of these endpoints in the other's open fluid. This is impossible. It excludes the unbounded-scale sequence using only the single physical plane per experiment.

**Small size and compactness.** If both normalized sizes tend to zero, interior intersection puts the solids and \(Q\) in a ball of radius tending to zero. By the Dirichlet energy lower bound on a ball, the Rayleigh quotient of the zero-extended field from \(Q\) tends to infinity, contradicting \(k=1\). If just one size tends to zero and the other stays bounded above and below, the uniformly bounded low-frequency template far field multiplied by the shrinking size gives vanishing full data. Take a subsequential similarity limit of the other shape, using the centroid normalization and interior intersection. Its far field would vanish identically, impossible by Rellich and the nonzero incident Dirichlet trace. The high-size exclusion already handles unbounded other sizes. This proves both asserted scale bounds. Relative translations are now bounded as well.

Finally no normalized distinct-equality sequence can converge to an identical shape \(K\). In that event both smooth similarity sequences approach \(K\) in Hausdorff and smooth boundary charts. Inner cores of \(K\) lie inside both, and the exterior beyond an outer tubular collar misses both. The difference set \(Q\) is contained in a two-sided tube about \(\partial K\) of width tending to zero. Extending its \(H^1_0(Q)\) eigenfield by zero into the tube and applying the one-dimensional interval Poincaré inequality on the tubular normals gives a Rayleigh lower bound tending to infinity. Jacobians are uniformly bounded above and below on these tubes. This contradicts \(k=1\).

In the resulting compact box of normalized parameters the real scalar function \(\int_{S^2}|F_{D_1}-F_{D_2}|^2\,d\theta\) is real analytic in local group charts and the positive sizes and translations. Indeed the fixed-template boundary equations are holomorphic locally in frequency about every positive real frequency and analytic in incident and observation directions; rotations enter only their arguments, and translations enter the explicit phase. Local complexification and compact angular integration preserve real analyticity. Its zero set is exactly the full-data equality set. Within it, the distinct-body points form a relatively closed subset by the preceding thin-tube argument and an open subset by continuity of the materials. Locally at each surrounding parameter the distinct collision set therefore is either empty or the whole analytic zero germ: an identical limit cannot be approached by distinct collisions, and unequal bodies remain unequal locally. With the compact bounds this gives a compact subanalytic set. Compact subanalytic sets have finitely many connected components by finite local triangulation or subanalytic stratification with local finiteness. This is a restriction on similarity families and gives no claim that all other CB competitors have any of these templates.

## Attached upstream physical proof and complete exposed-contact proof

# Upstream escape for the true scattered field of a strictly convex body

## Statement

Let \(K\) be a bounded \(C^\infty\) strictly convex material in \(\mathbb R^3\) with positive principal curvatures. Fix \(d\in S^2\), \(p=e^{ikd\cdot x}\), \(U=p+s\) its true exterior Dirichlet total field. Write \(n=-d\), \(y_0=\nu^{-1}(n)\). For all sufficiently large \(k\) (depending on \(K,d\)),
\[
                  |s(y_0+tn)|<1\qquad(0<t<\infty).                 \tag{1}
\]
In particular no distinct enclosing original CB material has the same single full complex far field. More strongly, take any fixed \(y_1\in\partial K\) with \(d\cdot\nu(y_1)<0\). For all sufficiently large \(k\) depending also on \(y_1\), a distinct matching CB material \(B\), of *any* shape and topology, leaves a neighborhood of \(y_1\) in its own fluid. Its analytic field across \(y_1\) has the wall of \(K\) as a regular real-analytic zero graph for a real quadrature. Thus if \(\partial K\) is not real analytic as an embedded surface germ at this **one** strictly illuminated point, this \(K\) has a singleton original CB fiber at every sufficiently large prescribed frequency. Only the one unit plane is used at the frequency in question. This is a shape and frequency restricted theorem for the open general conjecture.

## Proof

Translate and take the constant incident phase out, so \(y_0=0,\ n=e_3,\ d=-n\). Translation followed by multiplying the field by the unit scalar restores coefficient one in these coordinates and preserves absolute values. All of \(K\) lies in \(\{n\cdot y\le0\}\). Put \(q=\partial_\nu U=e^{ikd\cdot y}b(y,k)\). We use the following standard consequences of the positive-curvature single-obstacle Dirichlet corrected Kirchhoff theorem. In every fixed wall coordinate chart, \(|\partial_y^\alpha b|\le C_\alpha k^{1+|\alpha|/3}\). On a compact strictly illuminated set,
\(b=2ik\,d\cdot\nu+O_{C^j}(1)\) for every fixed \(j\). On a compact strictly shadowed subset \(b=O_{C^j}(k^{-N})\) for all \(j,N\). These are for \(k\ge1\). The illuminated sign follows from the reflected Dirichlet plane or the principal symbol of the outgoing Dirichlet-to-Neumann map applied to \(-p\); in shadow the derivative of the total field is the current. For the global symbol see [Melrose and Taylor, §§2–5](https://www.sciencedirect.com/science/article/pii/0001870885900933) and [Taylor, §5, Theorem 5.3](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf). For the expansion of the *total* normal derivative, the derivative remainders and the two sign regions see [Anand, Boubendir, Ecevit and Reitich, (2.8)–(2.13)](https://web.njit.edu/~boubendi/highfreq1.pdf). On compact sign regions the positive-argument expansion in descending powers by threes and negative-argument rapid decay of the profile give these fixed-derivative consequences.

The representation of the outgoing field is
\[
 s(tn)=-\frac{e^{ikt}}{4\pi}\int_{\partial K}
           e^{ik\psi(y,t)}\,\frac{b(y,k)}{|tn-y|}\,dS_y,\quad
 \psi=d\cdot y+|tn-y|-t.                                           \tag{2}
\]
This follows by extending \(U\) by zero through \(K\), so \((\Delta+k^2)U=\partial_\nu U\,\delta_{\partial K}\), and using the outgoing fundamental solution with right side \(-\delta\). The formula has its continuous trace at \(t=0\).

Away from \(0\) there are no stationary points on the illuminated closed hemisphere (including glancing) for \(0\le t<\infty\). Indeed \(e=(tn-y)/|tn-y|\) has positive \(n\)-component off 0 since the supporting point is unique. At a stationary point \(e=d\) or \(d-e=2(d\cdot\nu)\nu\), by equal unit lengths. The first is impossible. In the second case a strictly illuminated stationary point is a global minimum of the convex function \(d\cdot y+|tn-y|\) on the closed convex body: its gradient is a negative multiple of \(\nu\), with nonnegative dot product against every inward displacement. Its global minimum is unique since \(d\cdot y+|tn-y|\ge t-2n\cdot y>t\) off 0, and the value is \(t\) at 0. At glancing the equation forces \(e=d\). These statements hold also at \(t=0\) for the part of the wall off 0. At \(t=\infty\) the compactified phase is \((d-n)\cdot y\), whose illuminated stationary point is exactly 0.

Here and below uniform nonstationary remainders follow on compact parameter sets. On a compact piece avoiding 0 and avoiding deep shadow stationary points the tangential phase gradient is bounded below. A smooth partition into a compact strictly shadowed piece and nonstationary pieces exists by compactness (a cutoff in \(d\cdot\nu\) near zero suffices once a small cap of 0 is removed). Iterated integration by parts gains \(k^{-1}\) at each step with at most a \(k^{1/3}\) loss for each derivative of \(b\); the starting order is one. Thus arbitrary inverse powers hold after sufficiently many steps. On fixed \(0\le t\le t_0\), a \(t\)-derivative at distance away from 0 costs at most one additional power, also absorbed. On the deep shadow piece the symbol itself is rapidly decaying.

We now calculate (2) up to the wall. Near 0 parameterize the surface by \(y=(s e_\varphi,-h(s e_\varphi))\) with \(e_\varphi=(\cos\varphi,\sin\varphi)\), \(h(0)=Dh(0)=0\). The Hessian of \(h\) has eigenvalues \(\kappa_1,\kappa_2>0\). Write \(h=s^2 H(s,\varphi)\), with \(H\) smooth on the signed polar cylinder. At \(s=0\), \(h_s/s=\kappa_\varphi=e_\varphi^T D^2h(0)e_\varphi\). Set \(r=\sqrt{s^2+(t+h)^2}\) and \(\delta=h+r-t\). The exact identities for \(s>0\) are
\[
 s^2=(\delta-2h)(\delta+2t),\qquad
 \frac{s\,ds}{r}=\frac{d\delta}{1+(\delta+2t)h_s/s}.
\]
For \(T=\delta+2t,\ X^2=\delta(\delta+2t)\) the signed equation \(s\sqrt{1+2T H(s,\varphi)}=X\) has a smooth solution \(s=s(X,T,\varphi)\) at small \(X,T\), uniformly in \(\varphi\). Choose \(t_0>0\) and a common small cap so this holds on the support of a smooth cutoff in \(\delta\), identically one near zero. This cutoff is local: the uniqueness and strict inequality for the minimum stated above bound \(\delta\) below off any chosen cap uniformly for \(0\le t\le t_0\). Its complement falls under the previous estimates, including the transition annulus.

After changing the radial variable, the integral on the cap, before the factor \(-e^{ikt}/(4\pi)\), is \(\int_0^\infty e^{ik\delta} L(\delta,t,k)\,d\delta\). The integrand \(L\) includes the cutoff and is the angular integral of
\[
 b(y,k)\sqrt{1+|\nabla h|^2}\,[1+T h_s/s]^{-1}.
\]
The angular integral before substituting \(X=\sqrt{\delta T}\) is smooth and even in signed \(X\). Indeed \(H(-s,\varphi)=H(s,\varphi+\pi)\), and \(y(-s,\varphi)=y(s,\varphi+\pi)\). It is therefore smooth, with all the required one-sided derivatives, in \(X^2\) down to zero. For each finite number of derivatives the bounds follow from finitely many derivatives in \(X,T\) by Taylor's integral formula for smooth even functions. On this illuminated cap those bounds are \(O(k)\). Substitution of \(X^2=\delta(\delta+2t)\) gives uniform \(O(k)\) bounds for the fixed derivatives in \((\delta,t)\) including \(\delta=t=0\). At \(\delta=0\),
\[
 L(0,t,k)=b(0,k)\int_0^{2\pi}\frac{d\varphi}{1+2t\kappa_\varphi}
      =\frac{2\pi b(0,k)}{\sqrt{(1+2t\kappa_1)(1+2t\kappa_2)}}.
\]
The last equality follows by diagonalizing the Hessian and setting \(u=\tan\varphi\) on a quadrant. Put \(a(t)=[(1+2t\kappa_1)(1+2t\kappa_2)]^{-1/2}\). Twice integrating by parts in \(\delta\), also for \(\partial_t L\), gives
\[
 e^{-ikt}s(tn)= L(0,t,k)/(4\pi i k)+O_{C^1_t}(k^{-1})
              =-a(t)+E(t,k),\quad \|E\|_{C^1([0,t_0])}\le C/k.
\]
Here \(b(0,k)=-2ik+O(1)\). The exact Dirichlet condition gives \(E(0,k)=0\). Hence \(|s(tn)|\le a(t)+Ct/k<1\) for \(0<t\le t_0\) and \(k\) large, since \(1-a(t)\ge c t\) there. Merely using the pointwise remainder without its derivative would miss this conclusion arbitrarily close to the wall.

For \(t\ge t_0\), compactify using \(\tau=1/(1+t)\). Both \(\psi\) and \((1+t)/r\) are smooth on the wall times this compact interval through \(\tau=0\); rationalizing \(r-t\) gives the extension. On a cap of 0 the stationary point is nondegenerate and at \(t<\infty\) its Hessian in tangent-plane coordinates is \(t^{-1}I+2D^2h(0)\). It has signature 2, uniformly positive to \(\tau=0\). The derivatives of the normalized amplitude \(b/k\) are uniformly bounded in this cap. Uniform two-dimensional stationary phase, with the factor \(1/(1+t)\) restored and the already proved bounds on the rest of the wall, gives
\[
 e^{-ikt}s(tn)=-\frac{1}{4\pi}\frac{2\pi i}{k}\,
 \frac{b(0,k)}{t\sqrt{\det(t^{-1}I+2D^2h(0))}}
 +O\big(1/(k(1+t))\big)=-a(t)+O\big(1/(k(1+t))\big).
\]
The constant term remainder in \(b(0,k)\) has the same bound since \(a(t)=O((1+t)^{-1})\). Since \(a(t)\le a(t_0)<1\), this proves (1) on the full open ray.

For the geometric consequences, let \(N\) denote the unbounded component of \(\{x\in G_K:U(x)\ne0\}\), where \(G_K=\mathbb R^3\setminus\bar K\). It contains a neighborhood of infinity because \(s=O(1/|x|)\) there for each fixed \(k\). For any same-data CB body \(B\), \(N\subset G_B\): if a point of \(N\) were in \(\bar B\), a path in the open connected set \(N\) to the outside of a housing ball would have a last point of \(\bar B\). The rest of the path belongs to the unbounded common exterior. At the last point, Rellich equality and continuity up to the true \(B\) wall force \(U=0\), a contradiction. In particular the whole upstream ray with \(t>0\) is in \(G_B\). This excludes strict enclosure of \(\bar K\); proper enclosure with a common exposed tangent is addressed below.

Join \(0\) to \(y_1\) by a smooth wall path in the strictly illuminated hemisphere, using the inverse Gauss map. A compact connected closed surface strip in that hemisphere contains the path in its relative interior. The lit conormal estimate gives \(|q|\ge c k\) on the strip for all sufficiently large \(k\). For each such fixed \(k\), the exterior Taylor formula \(U(y+\epsilon\nu(y))=\epsilon(q(y)+O_k(\epsilon))\) is uniform on this strip by smooth Dirichlet regularity. An open connected outer collar of some width over the path and a neighborhood of \(y_1\) lies in \(N\): it joins the nonzero upstream ray and has no zeros. Thus \(B\) avoids the whole open outer collar. If it touches \(y_1\), its smooth one-sided wall there lies on the \(K\)-material side of this collar and is tangent with the same outward orientation; an interior point of \(B\) there is impossible. The collar supplies exposure to the unbounded common exterior. By the historical exposed-contact theorem (exact full proof git blob ea6128eca8aca5a3e794922fabfc5f129869ebbc, assertions 1 and 2), such contact gives a shared complete oriented boundary component, hence equality for connected complete boundaries and the stipulated material sides. The identical argument at \(0\) excludes proper enclosure with contact there. In particular if \(B\ne K\), \(y_1\in G_B\). In a small ball there the analytic solution \(U_B\) agrees with \(U\) on the accessible outer collar, vanishes on the \(K\)-wall and has nonzero normal derivative at \(y_1\). Take a constant real quadrature with nonzero normal derivative. The analytic implicit function theorem and the smooth embedded surface charts identify its unique zero graph with \(\partial K\) near \(y_1\). This proves all assertions. No conditions on the geometry of \(B\) beyond original CB have been used.

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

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


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.


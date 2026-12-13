# Escape of common hypersurfaces is confined to grazing the outline of a convex solid

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Consider a prescribed attainable column. Let \(C\) be a smooth **convex** original solid to whose exterior the end total continues as a single-valued Helmholtz solution smooth to the boundary. The solid need not itself be a realizer. In particular one may take an arbitrary convex realizer with the given experiment. No symmetry of the field or of any wall is imposed.

For a complex point \(Z=X+iY\), \(X,Y\) real, use
\[
 {\cal C}_Z=\{q\in\mathbb R^3:(Z-q)^2=0\}
           =\{X+v:v\cdot Y=0,\ |v|=|Y|\}
\]
with the bilinear square. A real target gives just one point. On the open set where this circle misses \(\bar C\) take the pair of the continued total and its real-space conjugate on the two possible kernel determinations, using the same square root for both. Equivalently use the compact smooth source in \(\bar C\) as in the appendix and any continuous square root on \(\bar C\). The two signs give all such roots by connectedness and contractibility, and they extend holomorphically locally in the target. The statements concern only the hypersurface part of the common zero locus. At every target considered there must be a local complex analytic hypersurface of zeros of both entries on the selected determination.

Along **any** sequence of such targets with \(|Z|\to\infty\),
\[
     |Y|\to\infty,\qquad
             {\rm dist}({\cal C}_Z,\bar C)\longrightarrow0.          \tag{V1}
\]
If the principal curvatures of the wall of \(C\) are strictly positive everywhere, more holds. Choose a nearest pair \(x\in{\cal C}_Z,\ y\in\bar C\) and a unit tangent \(e\) of the circle at \(x\). Uniformly over those choices,
\[
   {\rm dist}({\cal C}_Z,\bar C)=
        O\left(\frac{(\log |Y|)^2}{|Y|}\right),\qquad
   |e\cdot d|\to1,\qquad |\nu_C(y)\cdot d|\to0.                       \tag{V2}
\]
Thus only the silhouette relative to the given incident direction can occur as a limiting contact in this latter class. These statements concern the full three-complex-dimensional target, allowing the planes associated with different targets to vary. They neither exclude every sequence at grazing nor settle uniqueness for arbitrary original pairs.

## Proof

We use the plane-projection arguments in the appended proof, including its determinant argument, with the uniformity and the changes for a small complex family of sections proved below. All sources are fixed for \(C\), by smooth extension as in Section 1 of the appendix. We use \(p_\pm=e^{\pm ikd\cdot Z}\) and the corresponding scattered terms \(s_\pm\). A translation of the origin by a real vector includes a harmless constant phase normalization.

### 1. The large parameter

On any escaping simultaneous zeros \(|Y|\to\infty\). In fact \(\big||X|-|Y|\big|=o(|X|+|Y|)\) and \(X\cdot Y=o((|X|+|Y|)^2)\). Otherwise along a subsequence \(|Z^2|\) is bounded below by a positive multiple of \(|Z|^2\). All square roots in one determination are a single \(\sqrt{Z^2}\) plus \(O(1)\), uniformly in the source, by expansion and connectedness. Opposite signs in the exponential kernels give \(|s_+s_-|=O(|Z|^{-2})\), impossible since \(p_+p_-=1\). This works also after any translations in a fixed compact set. It gives
\[
          D={\rm dist}({\cal C}_Z,\bar C)=o(|Y|)
\]
because the projection of \(X\) on \(Y^\perp\) has length asymptotic to \(|Y|\) and the remaining component is \(o(|Y|)\).

For now assume a closed ball of radius \(B>0\) centered at the origin contains \(\bar C\), and the circle is disjoint from this ball. We allow real translations through a compact set for the ball center and arbitrary real rotations, with \(B\) fixed. For an escaping point span a plane by \(X,Y\), independent by the preceding paragraph. Choose orthonormal vectors \(e_1,e_2\) in this plane, with orientation so that
\[
     v_0=(e_1+i e_2)/2,\quad w=(e_1-i e_2)/2,\qquad Z=a v_0+b w,
                         \qquad |a|\ge|b| .
\]
The planar endpoints \(a,\bar b\) of a diameter of the real characteristic circle are expressed in the complex coordinate along \(e_1,e_2\). By orthogonality of the other diameter, the distance of the circle from the center is \(|b|\). In particular \(|a|\asymp |Y|\to\infty,\ |b|/|a|\to0,\ |b|>B\). These statements can also be read from \(Z^2=ab,\ |Z|^2=(|a|^2+|b|^2)/2\).

### 2. Uniform exclusion if the plane sees a definite incident phase

For any fixed \(\kappa_0>0\), all such escaping points with \(k|\operatorname{proj}_{\operatorname{span}(e_1,e_2)}d|\ge\kappa_0\) are impossible. We verify uniformity with respect to the moving planes, ball centers and sheets. Restrict the common hypersurface to the fixed plane associated with each point. In the two complex plane variables this gives a common curve through that point, since a local defining equation for the hypersurface restricts to one equation and the pair cannot vanish on the whole plane product germ. The latter follows by continuation out to comparable large moduli. A resulting component can be continued as part of the full common curve locus on the product end. In the plane orient coordinates with projected incidence along the second coordinate and first coordinate chosen to keep the larger modulus first.

For clarity, take a contrary sequence and apply Sections 1–4 of the appendix to the plane products, with the same \(K=\{|u|\le B\}\) in each. All of the following constants there are uniform:
* In (U1), \(C_0=2B\) works. In (U2) use the same bounds on the fixed flat density and the same inverse-distance bounds after rigid changes of coordinates. The exponent does not depend on derivative order. The comparison at comparable moduli is uniform, and the angular concentration toward the imaginary semiaxes is uniform because \(\kappa\ge\kappa_0\).
* Hence (T3)–(T5) there are uniform, by the same annular mean bounds, sector and strip comparisons and disk maximal estimate. The constants on a fixed inner circle of those comparisons use just (T3). No lower bound on the conormal or on the coefficients entering the elimination is used.
* From each sufficiently large endpoint of modulus \(A=|a|\) follow the path of Section 4 there. Use \(R=A/2\) and the portion down to the first projected height \(R/2\). The estimates (T6) hold uniformly, with \(b_0\) chosen **for each member** to be the radial projection of its initial \(b\) onto the circle of radius \(B\). Indeed the entire portion lies in the union of the dyadic shells starting at \(R/2\), and the angle sweeps a connected set with length at most the sum of the uniform shadow bounds. The path starts above height \(3R/2\) for large \(R\).


Use now the monic polynomials of degree \(m\) and their resultant \(G_a(X',Y')\) as in Section 7 of the appendix. The variables \(X',Y'\) here refer to the two values, not to spatial coordinates. The Taylor estimate (U4) is uniform, so the same \(m\) works throughout. On the disks used in Section 6 there all coefficients have upper bound \(\exp(C_m\sqrt R)\). Small coefficients may depend arbitrarily on the choice of plane. The following modification of the rectangle selection handles this issue.

In scaling the two value coordinates by \(c_R,c_R^{-1}\) there, both moduli are \(\le e^{C_4\sqrt R}\) by (T6). The degree in the value coordinates is at most \(2m\) by the Sylvester determinant. The coefficient of \((Y')^m\) in \(G_a\) has constant modulus one by the monic product formula over the roots of \(P_+(a,\cdot)-X'\). Thus the maximum coefficient norm of the scaled polynomial is at least \(e^{-mC_4\sqrt R}\) at every starting point. Discard from **the derivative selection only** those coefficients with supremum less than \(e^{-L\sqrt R}\) on the closed disk of radius \(R/16\) about the central height \(i\tau R\), with \(L>3mC_4+1\), \(\tau\) the sign of the escaping height. These terms divided by the final normalizing coefficient norm will be uniformly negligible before and after moving along the stopped path in that disk.

For each remaining coefficient take a point in the disk with log modulus at least \(-L\sqrt R\). Jensen and the Blaschke estimate of Section 6 of the appendix apply centered there using radius \(R/2\), with the inner estimate on radius \(R/10\). These disks are on the continued sheet, with the required uniform upper bound. The inner disks contain the proposed rectangles, whose central height varies by at most \(R/100\) and whose half-width is a fixed multiple of \(\sqrt R\). For large \(R\) the rectangles are also in the discard-test disk. This gives simultaneous logarithmic derivatives \(o(1)\) for retained coefficients on one such rectangle, with its height \(2\pi/\kappa\) bounded above and below by positive constants. This substitutes for the fixed-function circular lower bound in Section 6.

Consequently the full scaled and normalized resultants converge after passage to a subsequence at the starting points to a nonzero polynomial, and uniformly coefficientwise to the same polynomial along the stopped paths. Indeed the retained coefficients vary relatively by \(o(1)\), and the others contribute \(o(1)\) absolutely. The polynomial image argument of Sections 5 and 7 now applies exactly, taking also a subsequence of projected frequencies with positive limit. The displacement continua still reach a uniformly positive distance. Their exponentials give a subset with accumulation of the hyperbola \(X'Y'=1\) in the limiting zero set, impossible by Section 5. This proves the uniform exclusion.

### 3. Control near a perpendicular plane by varying a complex frame

We prove the following ball estimate, uniformly also when the projected incidence is small:
\[
                         |b|-B\le C\frac{\log^2 |a|}{|a|}.           \tag{V3}
\]
Use the same real frame as in Section 1, completed by \(e_3\), and the one-complex-parameter family
\[
 v(\zeta)=\tfrac12\big((1-\zeta^2)e_1+i(1+\zeta^2)e_2+2\zeta e_3\big),
             \qquad Z(a,b,\zeta)=a v(\zeta)+b w .
\]
We have \(v^2=w^2=0,\ 2v\cdot w=1,\ 2|v|^2=(1+|\zeta|^2)^2\). Consequently for real sources \(q\) in the ball,
\[
     |2v\cdot q|\le (1+|\zeta|^2)|q|,\qquad
     (Z-q)^2=(a-2w\cdot q)(b-b_p),\quad
              b_p=\frac{2a v\cdot q-|q|^2}{a-2w\cdot q}.
\]
Fix a small \(\zeta_*>0\). For \(|\zeta|\le\zeta_*\) and \(|a|\ge A_0\) sufficiently large,
\[
                      |b_p|\le (1+|\zeta|^2)|q|+C_5/|a|.            \tag{V4}
\]
Take \(C_5>0\) with slack. In particular for fixed \(\zeta\), in
\[
     |a|>A_0,\qquad |b|>B'=(1+|\zeta|^2)B+2C_5/A_0
\]
the pair is defined on the double cover with \(\xi^2=ab\). Its roots use both corrections close to one at infinity as in the appendix. In the second factor use \(\sqrt{1-b_p/b}\) where \(|b_p/b|<1\). On compact bounded \(b\)-ranges we have (U2) for order zero uniformly even as \(A_0\to\infty\): the difference \(|b|-|b_p|\) is bounded below by \(B-|q|\), the kernel denominator is controlled by the square root of that depth and the density is uniformly bounded. The resulting integral is uniformly finite, including at tangency. At comparable large moduli the product estimate is also uniform, since \(Z^2=ab\) and \(|Z|=O(|a|+|b|)\).

Use only the pullback of the **ambient common hypersurface part** on the sheets. This is a locally closed-by-equations analytic set of pure codimension one where nonempty: the hypersurface union in the open free region is locally defined by one reduced factor, by the local irreducible decomposition. In a fixed frame section this equation cannot vanish identically because of the comparable-moduli exclusion. Thus its nonempty zero set in that section consists of curves, each included in the common curve locus. The same restriction fact holds in variables \((\zeta,b)\) for fixed large \(a\), and no vertical \(b\) fiber occurs over \(\zeta\), by continuation to comparable moduli in the exterior \(b\)-variable. One can use the closed union on both sheets or simply the product of their local defining equations.

We describe a maximum principle used twice. Take \(a\) fixed and large, \(0<r\le\zeta_*\), and
\[
                  B_r=(1+r^2)B+2C_5/A_0,\qquad A_0<|a|.
\]
For \(|\zeta|\le r\), on the pullback take over \(B_r<|b|<|a|\) the supremum of \(\log(|b|/B_r)\), with baseline zero. This function is subharmonic with upper semicontinuity up to the boundary. Indeed a positive maximum is attained by compactness away from the inner boundary and the uniform absence near the outer cut. Through it passes a local analytic branch with nonconstant \(\zeta\), so the circle mean inequality follows in a local power coordinate on its normalization, since \(\log |b|\) is harmonic there. At zero the inequality is automatic. Closedness and the cutoff bounds give upper semicontinuity. Thus the supremum is bounded by its boundary values. This use of the ambient hypersurface prevents a spurious contribution from isolated zeros in plane sections.


By Section 2 we can restrict to \(|d\cdot v_0|\) as small as a fixed positive constant of our choice, say \(\le\zeta_*/10\). Then \(|d\cdot e_3|\) is close to one. On \(|\zeta|=\zeta_*\), \(|d\cdot v(\zeta)|\) is bounded below by a fixed positive constant. In these fixed complex frames use first a fixed large \(A_0\) and \(B_{\zeta_*}\). Section 2 of the appendix applies to the restricted common curves in these products, for large \(a\). More explicitly its estimate (T3) holds by taking the circular Jensen mean of the product over both sheets of \(1-s_+s_-\) in the exterior disk coordinate \(b/B_{\zeta_*}\). The same upper bound \(C\sqrt{|a|}\) holds by the preceding estimates, including uniformly on the circles just outside the edge. The absence at comparable moduli puts all common points with \(|b|<|a|\) below the outer Jensen level. Neither fixed-coordinate fiber is a whole common curve: use comparison at comparable moduli for fixed \(a\), and a ray on which a plane grows for fixed \(b\). The subharmonic truncated sums used there are therefore available.

For these complex frames, at common zeros with \(|b|<|a|\), the uniform inequality \(|b|=o(|a|)\) follows by comparability as before. For large \(|b|\) the potentials have size at most \(C e^{C\sqrt{|ab|}}\) by the direct expansion. For bounded \(|b|\) use the bound from (V4). The larger plane now gives
\[
            |\Re(ik(d\cdot v(\zeta))a)|
                  \le C\big(1+|b|+\sqrt{|a|(1+|b|)}\big).            \tag{V5}
\]
Thus after rotation of \(a\) by the phase of \(ik(d\cdot v(\zeta))\) the same narrow sectors and then strip in Section 2 of the appendix apply. In particular the sum of \(\log(|b|/B_{\zeta_*})\) on the indicated curves is \(O(e^{-c\sqrt{|a|}})\), uniformly. Apply the preceding maximum principle on \(|\zeta|\le\zeta_*\). We get a fixed bound \(B_1\) for \(|b|\) throughout this smaller-coordinate range of the ambient hypersurface, uniformly for all large \(a\) and all \(|\zeta|\le\zeta_*\). Points below \(B_{\zeta_*}\), when defined, are already bounded. Only boundedness is used from this first application.

Now set \(\rho=L\log |a|/\sqrt{|a|}\) for a large fixed \(L\), to be chosen last. There is a choice \(r=\rho\) or \(4\rho\) for which
\[
                     |d\cdot v(\zeta)|\ge c_6\rho
                                   \quad (|\zeta|=r).
\]
In fact if \(|d\cdot v_0|\ge 2\rho\) use the smaller radius, and otherwise use the larger, by the linear term \(d\cdot e_3\) and the \(O(r^2)\) remainder. Take \(A_0=\rho^{-2}\), with \(\rho\) small, and use the product for \(|a'|>A_0,\ |b|>B_r\), now using \(a'\) as a variable with the choices frozen at the target \(a\).

The same Jensen argument gives \(P(a')\le C\sqrt{|a'|}\) for the sum of log heights above \(B_r\) for \(|b|<|a'|\) on the restricted hypersurface curves for each \(|\zeta|=r\). Its constants are independent of small \(\rho\). The first bound \(B_1\) applies to all these points: above the first fixed test radius the determinations on the overlap give the same unordered pair of kernel choices, and below it no such comparison is needed. Thus (V5) gives, after unit phase rotation \(a'\mapsto a''\),
\[
                      |\Re a''|\le C\sqrt{|a''|}/\rho .
\]
In the variables \(\eta=\sqrt{\mp i a''}\) with positive real part, for \(\Re\eta\ge C_7/\rho\) the support is in \(|\Im\eta|\le C_8/\rho\). Indeed \(2\Re\eta\,|\Im\eta|\le C|\eta|/\rho\), so increase \(C_7\) first. At the target with \(|a|\gg\rho^{-2}\) on the support one of the signs gives \(\Re\eta\ge\sqrt{|a|/2}\). On the strip with sides at \(\pm 2C_8/\rho\), compare the same subharmonic truncations with
\[
        (C_9\rho^{-1}e^{-\gamma\rho\Re\eta}
                    +\epsilon e^{\gamma\rho\Re\eta})\cos(\gamma\rho\Im\eta).
\]
Use fixed small \(\gamma>0\) making the cosine at least \(1/2\). The Jensen bound on the initial vertical segment is \(O(1/\rho)\). At the distant end for each fixed \(\rho\) use the same polynomial bound, then take that end to infinity, \(\epsilon\downarrow0\), and increase the truncations. This gives
\[
           P(a)\le C\rho^{-1}\exp(-c\rho\sqrt{|a|})\le |a|^{-2}
\]
on the chosen \(\zeta\)-circle for \(L\) sufficiently large. The maximum principle in \(\zeta\) now gives \(\log(|b|/B_r)\le |a|^{-2}\) for \(\zeta=0\) whenever \(|b|>B_r\). Since \(B_r-B=O(\rho^2)\), this proves (V3) also for the remaining targets.

### 4. Returning to the solid

Let \(x,y\) be a nearest pair and \(n=(x-y)/D\). By convexity \(n=\nu_C(y)\), with \(n\cdot(q-y)\le0\) for all \(q\in\bar C\). It is perpendicular to the circle tangent at \(x\). For any fixed \(\epsilon>0\) there is a fixed \(B>\epsilon\) so that the ball centered at \(c=y-(B-\epsilon)n\) of radius \(B\) contains \(\bar C\), simultaneously for every such pair. Indeed use \(|q-y|^2\le{\rm diam}(C)^2\) and the supporting inequality, choosing \(2B\epsilon-\epsilon^2\) larger than that diameter squared. In the strictly positively curved case we can use \(\epsilon=0\) with fixed \(B\): then
\[
                       n\cdot(q-y)\le -c_0|q-y|^2
\]
uniformly by the local graph inequality and compactness away from the diagonal and strict convexity. It suffices to prove this on the wall and then use convexity of the enclosing ball.

For \(q\) on the circle, the projection of \(q-x\) perpendicular to the tangent has length \(|q-x|^2/(2|Y|)\), by elementary circle geometry. Consequently
\[
       |q-c|^2\ge (D+B-\epsilon)^2+
                          (1-(D+B-\epsilon)/|Y|)|q-x|^2.
\]
By Section 1 the last coefficient is positive eventually. Thus if \(D>\epsilon\) the circle misses this ball and its distance to the center is \(B+D-\epsilon\), attained at \(x\). The total pair on the original free region agrees up to the choice of sheet by the common fixed source representation. The local common hypersurface remains such on this open ball-exterior chart. Apply the uniform (V3) after translating by \(c\). For each fixed \(\epsilon>0\) this gives \(\limsup D\le\epsilon\), proving (V1). With \(\epsilon=0\) it gives the first bound in (V2).

Finally \(X-c\) and \(Y\) span the plane perpendicular to the circle tangent at \(x\) since \(x\) is the unique closest point to the center and the projected \(X-c\) in \(Y^\perp\) is nonzero. By Section 2 the projection of \(d\) on that plane tends to zero, proving the other two limits for every choice of nearest pair. All constants in the positive curvature case were uniform, so this completes the proof.

## Appendix. Plane projection estimates and polynomial image limits



# Boundedness at a projected edge without rotational symmetry

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take any attainable one-column datum at the prescribed \(k,d\), and a bounded original smooth solid \(C\) to whose exterior the total from infinity has single-valued Helmholtz continuation, smooth to the boundary. No Dirichlet condition is required on this auxiliary solid. In particular one may take any realizer itself.

Fix any real affine plane on which the incident phase is nonconstant. Use real coordinates \((r,z,h)\) with \(h=0\) the plane, \(z\) along the projected incident velocity, and normalize the constant plane phase at the origin. In the complex plane section use independent coordinates \(a=r+iz,\ b=r-iz\). For a real source point write \(u=r+iz\). Let \(K\) be a smooth closed Jordan disk in the \(u\) plane containing the origin in its interior. Suppose for all points of \(\bar C\)
\[
             u\in K,\qquad h^2\le C_0\,{\rm dist}(u,\partial K).     \tag{U1}
\]
Any disk strictly enclosing the orthogonal projection is allowed. A ball enclosing the solid with center in the plane also allows its exact closed equatorial disk, including tangencies. Write \(E=\mathbb C\setminus K\).

For some finite \(R\) consider the product ends
\[
        a\in E,\quad b\in\bar E,\qquad \max(|a|,|b|)>R,\qquad
                                  \xi^2=ab ,
\]
where \(\bar E\) denotes the conjugated open set. The pair of total and real spatial conjugate continues there from the physical diagonal, using both square-root determinations described below. For \(R\) sufficiently large **all simultaneous zeros there are isolated**. In other words no point on any common analytic curve branch can escape along this product, including when the other coordinate approaches its edge. Neither the physical field nor its restriction to the plane need have any symmetry.

Consequently for any fixed such plane and any sequence of common curve points with one coordinate tending to infinity on these end determinations, the opposite planar endpoint, when defined outside the filled projection, must approach the filled orthogonal projection of \(\bar C\). Here the endpoints are \(a,\bar b\), and filling adds the bounded complementary components. More precisely, for any compact portion of the exterior of that filled projection one can use a disk \(K\) strictly enclosing the projection and avoiding that portion whenever the portion can be so separated, or use finitely many such tests on a cover of the portion. The conclusion concerns the determinations obtained from the exterior by these product ends. This is a necessary condition using the original incident plane, and is not an identification theorem for all solids.

## Proof

### 1. The continued pair on the product ends

Extend the continued scattered field smoothly across the solid, keeping the entire exterior unchanged. This uses smooth extension in boundary charts and a partition of unity. The negative of its Helmholtz operator is a compact smooth density \(\rho\) supported in \(\bar C\), flat at the boundary. By the free outgoing kernel and whole-space outgoing uniqueness the extension is its outgoing potential on real space. Use the reflected density and incoming kernel for the real spatial conjugate. Thus on the plane we subtract from the two components
\[
               p_\pm=\exp(\pm\kappa(a-b)/2),\qquad
               \kappa=k|\operatorname{proj}_{\rm plane}d|>0,
\]
using the linear projection onto the direction space. The two remaining terms \(s_+,s_-\) are the potentials with kernel
\[
          \frac{\exp(\pm ik\sqrt Q)}{4\pi\sqrt Q},\qquad
                      Q=(a-u)(b-\bar u)+h^2 .
\]
The conjugation of \(u\) here concerns only the real source.

Consider first \(|a|\) large. For an interior source,
\[
              Q=(a-u)(b-b_p),\qquad b_p=\bar u-h^2/(a-u).
\]
If \(\delta_u={\rm dist}(u,\partial K)\), then \(|b_p-\bar u|\le\delta_u/2\) by (U1) for all sufficiently large \(|a|\), and \(\delta_u\ge{\rm dist}((r,z,h),\partial C)\) since a ball in the material projects to a disk in \(K\). Thus \(b_p\) is inside the conjugated disk. The choice of square root is
\[
                     \xi\sqrt{1-u/a}\sqrt{1-b_p/b}.
\]
The first correction factor tends to one at infinity, and the second is normalized there in \(b\), with a single-valued square root since numerator and denominator have equal winding on the exterior (equivalently use the simply connected exterior including infinity). These determinations vary continuously with the source and large \(a\), as seen from paths in \(b\) from infinity. For the other large-coordinate region interchange roles. On the overlap both prescriptions are the small correction to \(\xi\). Thus we have a holomorphic continuation on the product ends on the stated cover. It agrees with the physical potentials at real points of large radius on the positive sheet; a turn of one coordinate gives the other sheet. All estimates and zero assertions concern both sheets.

For \(|a|\) large and \(b\) in a fixed bounded range up to the edge,
\[
                  |\partial_b^m s_\pm(a,b)|
                      \le C_m e^{C_1\sqrt{|a|}}\qquad(m\ge0) .       \tag{U2}
\]
In this estimate \(C_1\) is **independent of \(m\)**. Indeed \(|Q|\le C|a|\) and \(|Q|\ge c |a|\delta_u\). Each fixed number of kernel differentiations costs at most a polynomial in \(|a|\) and the inverse distance of the source to the wall, besides the unchanged exponential bound. Flatness gives integrability for all those powers. Each polynomial in \(|a|\) can be absorbed with the same extra unit in the exponential coefficient, changing the prefactor. This proves smooth one-sided limits with the displayed estimates, holomorphic in \(a\) on the cover even for the edge jets. The same estimates hold with the roles reversed.

When \(|a|,|b|\) are large, \(\sqrt Q=\xi+O(|\xi|/\min(|a|,|b|))\), by direct expansion. Thus at comparable large moduli \(|s_+s_-|=O(1/|ab|)\) since the two signs have opposite exponents on the same determination. Along simultaneous zeros with \(|a|\to\infty,\ |b|\le |a|\) it follows uniformly that \(|b|=o(|a|)\). Also \(|\Re a|=o(|a|)\): when both are large the two potentials are bounded by \(C\exp(C\sqrt{|ab|})\), and when \(b\) stays bounded use (U2). Compare with the larger plane. For bounded \(b\) this gives \(|\Re a|\le C\sqrt{|a|}\).

Work on the normalization \(\mathcal S\) of the reduced common curve components for large \(|a|\), with locally proper finite normalization map. Neither projection is constant, since a fixed large \(a\) permits continuation in \(b\) to comparable moduli, and a fixed \(b\) permits continuation to the large positive real \(a\) ray where one plane dominates. The same holds after interchanging coordinates and signs. At regular projection values count distinct inverse points on this surface and otherwise use the local projection degree.

### 2. Projecting to the large coordinate

Use the exterior conformal map \(\Phi:E\to\{|w|>1\}\) fixing infinity with positive real leading Laurent coefficient there. It exists by the Riemann mapping theorem applied after inversion. Put
\[
   \widehat\Phi(b)=\overline{\Phi(\bar b)},\qquad
           g(a)=\log|\Phi(a)|,\qquad
           g(\bar b)=\log|\widehat\Phi(b)|.
\]
Thus \(\widehat\Phi\) is a conformal bijection of \(\bar E\) onto \(\{|w|>1\}\) with the same normalization at infinity, in particular \(|\widehat\Phi(b)|\asymp |b|\) there. The function \(g\) is the positive harmonic exterior Green function with logarithmic pole at infinity and continuous zero boundary values by Jordan boundary correspondence. On a collar of the smooth edge the maps and inverses extend smoothly up to the edge with nonvanishing derivatives. Indeed boundary regularity for the harmonic function \(g\) and Hopf's lemma give smoothness and nonzero normal derivative there, and the local harmonic conjugate gives the angular coordinate with the same regularity. In particular the inverse coordinate on a closed thin collar is Lipschitz in log radius and circular angle.

For \(|a|\) sufficiently large define
\[
                         P(a)=\sum_{|b|<|a|}g(\bar b)
\]
on the fiber of \(\mathcal S\). On this portion the cut separating the two coordinates stays in a region with no zeros. We claim that \(P\) is nonnegative with the bound
\[
                              P(a)\le C\sqrt{|a|}.                   \tag{T3}
\]
To see summability take, for fixed \(a\), the holomorphic function of \(b\)
\[
                        D_a(b)=\prod_{\rm sheets}(1-s_+s_-)
\]
on the exterior. This is single valued by taking both determinations. On the circle \(|\widehat\Phi(b)|=|a|\) and an annulus of fixed relative width about it the function differs from one by \(O(|a|^{-2})\). Its log modulus there has constant circular mean in the conformal variable, by a single-valued logarithm and its Laurent expansion. At \(0<\log|\widehat\Phi(b)|<1\) the upper bound for the log modulus is \(C\sqrt{|a|}\) by (U2). The circular mean as a function of log radius is convex and its distributional second derivative counts zeros by their log radii with multiplicity, by the one-variable Jensen formula on annuli. Hence for small \(t>0\) the sum of \(g(\bar b)-t\) at zeros between levels \(t\) and \(\log|a|\) is at most \(C\sqrt{|a|}+O(1)\), by integrating from the outer constant mean. Every common branch in our sum is below this upper level by the comparability exclusion. It costs at least its projection multiplicity in the divisor of \(D_a\): on a sheet its reduced defining equation divides \(1-s_+s_-\) by analytic divisibility, and intersection with the fixed fiber counts that branch degree. Equivalently use Weierstrass factorization and count nearby regular inverse points. Letting \(t\) decrease gives the upper bound.

For fixed \(t>0\) replace the summands by \((g(\bar b)-t)_+\). Locally only finitely many charts are needed, since the relevant \(b\)'s are confined to a compact part of their exterior and the fixed fiber is discrete. Each sum over a local finite map is continuous subharmonic, by subharmonicity off the branch values and continuity with multiplicities there. Denote these continuous subharmonic truncations by \(P_t\), bounded above by the same right side as (T3). No continuity of their increasing limit is needed.

For every \(n>0\) we have \(P(a)=O_n(|a|^{-n})\). Indeed sufficiently far out the support of \(P_t\) lies within two arbitrarily narrow sectors about the imaginary semiaxes, independently of \(t\). On a sector with central argument \(\theta_0\) and small half-angle \(\delta\), put \(\rho=|a|,\ \theta=\arg a-\theta_0\). For \(l>\max(n,1)\) take \(\delta\) small enough that \(\cos(l\theta)\ge 1/2\) on the sector and take its boundary rays strictly outside the support. Compare on truncated sectors with the positive harmonic function
\[
                         (C_l\rho^{-l}+\epsilon\rho^l)\cos(l\theta).
\]
The first term dominates at a fixed sufficiently large inner radius by (T3), the second at arbitrarily large outer radii. Let the outer radius increase, then let \(\epsilon\downarrow0\), and take the increasing limit of \(P_t\). This proves the claim.

In particular all the \(b\)'s in the sum are now bounded and approach their edge uniformly. Thus \(|\Re a|\le C\sqrt{|a|}\) there. In each of the two sectors change variables to \(\zeta=\sqrt{\mp i a}\) with positive real part, choosing the sign according to the semiaxis. The support for \(\Re\zeta\) large lies in \(|\Im\zeta|<C_1\). On the strip of width \(2(C_1+1)\) compare \(P_t(\pm i\zeta^2)\) with
\[
                 (C_2 e^{-\gamma\Re\zeta}
                      +\epsilon e^{\gamma\Re\zeta})\cos(\gamma\Im\zeta)
\]
with small enough fixed \(\gamma>0\) that the cosine is at least \(1/2\). The same comparison gives constants \(c,C>0\) with
\[
             g(\bar b)\le P(a)\le C e^{-c\sqrt{|a|}}\qquad
                       (|a|\ \text{large},\ |b|<|a|) .                \tag{T4}
\]
This proof used only the two estimates of Section 1.

### 3. The angular size of the opposite projection

In fact the set of angles \(\psi=\arg\widehat\Phi(b)\) occurring on these points with \(R\le |a|\le2R\) has length at most \(C e^{-c'\sqrt R}\) for some \(c'>0\). A narrow collar alone would not give this assertion.

Choose a smooth nonnegative cutoff \(\chi(a/R)\), equal to one on \(R\le |a|\le 2R\), supported in \(R/2<|a|<4R\). Project in the **opposite** direction now, using the disk variable \(\xi=1/\widehat\Phi(b)\). Sum this cutoff on the fiber of \(\mathcal S\) with \(|b|<|a|\) to get \(F(\xi)\). This is a continuous nonnegative function, zero off \(1-|\xi|\le\eta=C e^{-c_0\sqrt R}\) by (T4). Continuity inside the disk uses the finite local projection on the compact cutoff, with branch multiplicities and no terms near the separating cut. In particular \(F\) is defined as zero about the disk center. Its distributional Laplacian is a signed measure satisfying
\[
           \int_{|\xi|<1}(1-|\xi|)\,d|\Delta F|(\xi)
              \le \frac{C}{R^2}\int_{R/2<|a|<4R} P(a)\,dA(a)
              \le C\eta ,                                            \tag{T5}
\]
adjusting constants and decreasing \(c_0\) as needed. Indeed the Laplacian is the pushforward of the Laplacian on the normalization applied to the cutoff. Pair against a compactly supported smooth test in the disk, pull back by \(\xi\), integrate by parts on the surface and then project in \(a\). The region used is compact after intersecting the two supports and \(1-|\xi|\le g(\bar b)\). The argument is conformally invariant also at critical points by the area formula and smooth pullback. This avoids assuming any bound on the unweighted number of \(b\)'s.

We explain the weak maximal estimate needed for (T5). On any subdisk of radius \(\rho\) close to one, say \(3/4<\rho<1\), the circle mean of \(F\) on its boundary is at most \(C\eta\) by Jensen applied to the signed Laplacian with \(F(0)=0\), since \(\log(\rho/|\xi|)\le C(1-|\xi|)\) on the relevant support. Rescale the subdisk to the unit disk and use its boundary Poisson integral plus the positive Green potential of the absolute Laplacian, with the usual \(1/(2\pi)\) factor. This bounds the rescaled \(F\) above. One can carry this out first for smooth convolutions on a neighborhood of the closed subdisk. Their weighted bounds on the subdisk, with weight \(1-|\xi|/\rho\), have upper limit at most \(C\eta\), by (T5) and continuity of the weight extended by zero. They vanish near the center for small convolution radii and converge uniformly there and on the whole closed subdisk.

For any nonnegative boundary measure of mass \(m\) the angular measure where its Poisson integral ever exceeds a fixed positive constant along a radius is \(O(m)\), by the Hardy–Littlewood maximal inequality on the circle (sum the kernel on doubling arcs). The analogous bound holds for the positive Green potential of a measure \(\nu\), with \(m=\int (1-|w|)\,d\nu(w)\) when the source is confined to \(|w|\ge1/2\). To see this, write \(z=r e^{i\theta},\ w=t e^{i\phi},\ s=1-r,\ u=1-t\) and \(l\) for the circular angle distance. The kernel is
\[
                 \tfrac12\log\!\left(1+
                    \frac{(1-r^2)(1-t^2)}{|z-w|^2}\right).
\]
For \(r<1/4\) it is \(O(u)\). For \(r\ge1/4\), except when \(s/2<u<2s,\ l<u\), it is bounded by \(C u s/(s^2+l^2)\) by the distance formula. The corresponding integrals are controlled by the angular maximal function of the projection of \(u\,d\nu\). The exceptional part is at most \(C{\bf1}_{l<u}\log(Cu/l)\), independent of \(r\) and of angular integral \(O(u)\). Integrate in \(w\) and use Markov's inequality. This proves the stated bound for the supremum of the Green potential.

The estimates applied to the convolutions, with a threshold smaller than one, show that the angular measure on which \(F\) reaches one inside the subdisk is \(O(\eta)\), uniformly in \(\rho\). Increase \(\rho\) to one. Since every point under consideration gives a value at least one and the disk coordinate merely reverses the angle, the claimed angular estimate follows.

### 4. A common limiting boundary trace on very long paths

Suppose there are common curve points with arbitrarily large maximum modulus. By interchanging the two entries and conjugating and interchanging coordinates if needed, take points with \(|a|\to\infty,\ |b|<|a|\). Fix \(R_0\) sufficiently large. Each such point is joined in \(\mathcal S\) to \(|a|<2R_0\) by a path in \(|a|>R_0,\ |b|<|a|\). Otherwise the positive harmonic \(g(\bar b)\) on its open connected component would attain a positive maximum in the interior. Indeed any positive superlevel is compact there by (T4), local properness, the gap at the separating cut and the presumed distance from the inner boundary. The function cannot be constant, since the projection is nonconstant. Open connected components of the Riemann surface are path connected.

After a subsequence the large endpoints have \(a\) tending up a fixed imaginary semiaxis \(i\tau\mathbb R^+\) with \(\tau=\pm1\), and \(b\to b_0\) on the edge. Write \(t=\tau\Im a\) on the paths. For each fixed large \(R\), on the portion from the large endpoint down to the first \(t=R/2\), we have
\[
       |\Re a|\le C\sqrt t,\qquad
                         |b-b_0|\le C e^{-c_3\sqrt R}                \tag{T6}
\]
for all sufficiently far members of the subsequence, depending on \(R\). Indeed the first bound follows from Section 2. On the whole portion \(|a|\ge R/2\); the angles of the \(b\)'s range over a connected set, hence its diameter is bounded by the sum of the Section 3 bounds on all dyadic shells starting with \(R/2\), at most \(C e^{-c_3\sqrt R}\) after adjustment. Use also (T4), smoothness of the inverse conformal map to the edge, and convergence of the endpoint to within that tolerance for each fixed \(R\). The sign of the determination in the product of a narrow sector at large \(a\) and a small edge chart about \(b_0\) can be taken fixed by subsequence: these sets are simply connected and all the indicated path portions lie there once \(R\) is sufficiently large. No convergence of the paths is required.


### 5. Limiting polynomial images

We record two elementary facts. For polynomials \(P,Q\) of the same fixed positive degree \(m\) in one variable with nonzero leading coefficients, define
\[
                G(X,Y)=\operatorname{Res}_v(P(v)-X,Q(v)-Y).
\]
Its degree is bounded in terms of \(m\) by the Sylvester determinant and its zero set is exactly the image of \((P,Q)\): the leading coefficients are fixed and nonzero, so vanishing is equivalent to a common finite root. It is nonzero as a polynomial, since for example a fixed first coordinate allows only finitely many second coordinates.

For any sequence of such polynomials \(G_j\) normalized by nonzero scalars, if the coefficients converge to those of a **nonzero** \(G_*\), then the curve \(XY=1\) cannot be contained in the zero set of \(G_*\). Suppose otherwise. Factor out all powers of \(XY-1\) and pick a point \(q\) on that hyperbola avoiding the zeros of the remaining factor, possible by the Laurent parametrization. Then \(q\) is approached by zeros \(q_j\) of \(G_j\), by restricting to a transverse complex line and using continuity of one-variable zeros. Choose parameter values \(v_j\) mapping to \(q_j\). Write the vector map centered at \(v_j\) as
\[
                  q_j+\sum_{l=1}^m A_{jl}(v-v_j)^l .
\]
Set \(v-v_j=c_j t\), where \(c_j>0\) gives \(\max_l |A_{jl}|c_j^l=1\). Along a subsequence the rescaled maps converge to a nonconstant polynomial map passing through \(q\) and contained in \(G_*=0\). Near \(q\) the image must be in \(XY=1\), hence everywhere by identity. Two polynomials whose product is one are constant, a contradiction. The proof allows arbitrary degenerations of coefficients.

### 6. A fixed-height rectangle on which the coefficients change slowly

We will use the following observation for any **fixed finite list** of holomorphic functions on \(\xi_0^2=a\) for \(|a|\) large, each nonidentically zero with size at most \(C e^{C\sqrt{|a|}}\) on both sheets. Here \(\xi_0\) is only a coordinate on the exterior double cover in \(a\). In the sector of (T6) use one fixed sheet. For large \(R\) there exists \(t_0\in[R-R/100,R+R/100]\) such that on the rectangle
\[
                 |\Re a|\le C_2\sqrt R,\qquad
                  t_0\le \tau\Im a\le t_0+2\pi/\kappa                 \tag{U3}
\]
each function is nonzero and has logarithmic derivative in \(a\) of modulus \(o(1)\), uniformly. Here \(C_2\) is any fixed positive constant.

Indeed the circular mean of \(\log |F|\) on the full \(\xi_0\) circle of radius \(\sqrt R\) is bounded below by \(-C(1+\log R)\) by convexity in log radius, since it is finite on each large circle. Together with the upper bound this supplies for each function a center \(a_c\) of modulus \(R\) on the indicated sheet, with \(|a_c-i\tau R|<R/100\) and \(\log|F(a_c)|\ge-C'\sqrt R\). Use a fixed small arc of positive angular length within this window. On the disk of radius \(R/2\) about that center use the continued sheet. Jensen bounds the number of zeros within radius \(R/3\) by \(O(\sqrt R)\). Divide out the disk Blaschke factors on a circle of intermediate radius between \(R/4\) and \(R/3\) avoiding zeros, for the zeros inside that circle. The logarithm of the quotient modulus is harmonic, bounded above by \(C''\sqrt R\) and bounded below at the center by \(-C'\sqrt R\). Harnack on its deficit and the derivative estimate for harmonic functions give, within radius \(R/10\),
\[
                    |F'/F|\le C R^{-1/2}+\sum_j |a-a_j|^{-1},
\]
where the points are the removed zeros counted with orders. Each Blaschke factor contributed at most its displayed inverse distance plus \(O(1/R)\). The disk contains all the proposed rectangles for large \(R\). Combine all lists of zeros. Remove the values of \(t_0\) within \(2\pi/\kappa+2\) of their projected heights. This costs \(O(\sqrt R)\) in length. For the remaining set the average of the sum of inverse distances, each maximized over the rectangle, is \(O(R^{-1/2}\log R)\) by integration in the height variable. This proves the observation.

### 7. Elimination at a crossing

With \(b_0\) and the determination from (T6), put
\[
          V_\pm(a,b)=-e^{\pm\kappa(b-b_0)/2}s_\pm(a,b).
\]
On the curve these are \(\exp(\pm\kappa(a-b_0)/2)\). For each integer \(m\ge1\) set
\[
       P_\pm(a,v)=v^m+\sum_{l=0}^{m-1}
                    \frac{\partial_b^l V_\pm(a,b_0)}{l!}\,v^l .
\]
Adding the top monomial makes the degree exact. The coefficients are holomorphic functions on the double cover \(\xi_0^2=a\) by the formula in Section 1, with the choice of \(\sqrt{b_0}\) and sheet fixed to match (T6). On the paths in (T6) in the height range of (U3), Taylor expansion gives
\[
 |P_\pm(a,b-b_0)-V_\pm(a,b)|
             \le C_m\exp((C_3-mc_3)\sqrt R),                         \tag{U4}
\]
where \(C_3\) does not depend on \(m\). Use (U2), and integrate the Taylor remainder on a path in the closed side of length at most a fixed multiple of \(|b-b_0|\), available in a smooth boundary chart. Holomorphic derivatives on the open side extend continuously, so the same integral formula from the endpoint follows by approximation. At these points the moduli of the two opposite exponentials and their reciprocals are bounded by \(\exp(C_4\sqrt R)\) by (T6), with \(C_4\) independent of \(m\). Fix \(m\) so large that \(mc_3>C_3+C_4+1\).


Apply Section 6 to all the nonidentically zero coefficients in \(X,Y\) of
\[
 G_a(X,Y)=\operatorname{Res}_v(P_+(a,v)-X,P_-(a,v)-Y).
\]
These are a fixed finite list with the required growth by (U2) and the determinant. Take \(C_2\) sufficiently large for (T6). On the path of Section 4 for each sufficiently large \(R\), take a continuous subpath crossing the rectangle of Section 6 from height \(t_0\) to \(t_0+2\pi/\kappa\), remaining in that rectangle throughout. This is possible by first and last passages, reversing orientation if necessary. Denote its initial point in the first coordinate by \(a_R\). Stop at the first point where \(|a-a_R|=1\), or at the other end if sooner. Along the stopped path the displacement \(a-a_R\) stays in the closed unit disk, starts at zero and reaches modulus at least \(\min(1,2\pi/\kappa)>0\).

Write \(c_R=\exp(\kappa(a_R-b_0)/2)\). Divide \(G_a(c_R X,c_R^{-1}Y)\) by the maximum modulus of the coefficients of \(G_{a_R}(c_R X,c_R^{-1}Y)\), positive by Section 5. At \(a_R\) these normalized polynomials have a subsequence converging coefficientwise to a nonzero \(G_*\). The scaled images are still polynomial images as in Section 5 (the two nonzero constants multiplying the equations change only an overall scalar in the resultant). Along the stopped paths **all** the normalized polynomials converge to that same \(G_*\), uniformly coefficientwise. Indeed the unscaled nonzero coefficients vary by relative \(o(1)\) by integrating their logarithmic derivatives on straight segments inside (U3) of length at most one, and each individual scaling factor is constant along the path. There is no condition on the relative sizes of the coefficients, nor any lower bound required on the resultant norm.

At every path point the normalized polynomial has the zero
\[
             (c_R^{-1}P_+(a,b-b_0),\, c_R P_-(a,b-b_0))
                      =
             (e^{\kappa(a-a_R)/2}, e^{-\kappa(a-a_R)/2})+o(1)
\]
uniformly by (U4). The compact connected sets of displacements have after subselection a Hausdorff limit in the closed unit disk, containing zero and a point at positive distance from it. This uses compactness of the nonempty closed subsets in a compact metric space and preservation of connectedness under such limits. Thus \(G_*(e^{\kappa w/2}, e^{-\kappa w/2})\) vanishes for \(w\) in a nontrivial continuum, hence identically. This contradicts Section 5. We have proved the uniform bound on the large coordinate of all common curve points. Since the pair is holomorphic and the total is not identically zero on the product ends, this leaves only isolated common zeros there.

Finally the filled projection of the closed core is compact connected with connected complement in the plane. Each exterior point has a neighborhood avoided by some smooth closed Jordan disk containing the projection strictly. For example connect the point to infinity by a path with positive clearance, take a sufficiently small smooth thickening of the compact connected set disjoint from the path, and fill holes. One can take a regular positive level of a smooth compact bump equal to one near the set, retain the component containing it and take its outer boundary. The coordinate origin can be chosen inside the projection initially, or changed by a fixed in-plane translation, which also just translates both endpoints and normalizes a constant incident phase. Strict containment gives (U1) for a finite constant. The determinations at common available targets agree as unordered pairs: two continuous square roots on the connected source body can differ only by a constant sign there. A finite cover handles compact exterior sets, and a single large disk handles the unbounded part. This proves the final assertion.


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


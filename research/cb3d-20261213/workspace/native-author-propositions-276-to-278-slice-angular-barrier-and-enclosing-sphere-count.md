# Proposition 276. A compact angular barrier for every plane through an interior center

## statement

Let \(A\) be an original body. Take **any** \(c\in A\), a real oriented two-plane \(P\) through \(c\) with oriented unit normal \(u\), and an oriented orthonormal basis \(n,v\) of its direction space. Assume \(u\ne\pm d\) and that some unit direction in \(P\) has a unique supporting point of \(A\) with definite strictly curved support there. These planes have full measure for each \(c\).

On the complexification of the plane put
\[
 w=n+iv,\quad a=w\cdot(Z-c),\quad b=\bar w\cdot(Z-c),\qquad
           Z=c+\tfrac12(bw+a\bar w).
\]
Consider nonreal targets whose characteristic circles miss \(\overline A\), with a continuous square root over the material on a physical lift, at which the two actual signed fields have a common holomorphic hypersurface germ. There are \(T,C<\infty\) such that on **every connected path** of these targets with \(|b/a|>T\), the change of a continuous argument of \(b/a\) from its starting value has absolute value at most \(C\). Uniform constants are possible for centers and frames in small compact neighborhoods. This is a bound on the lifted argument even if the family has no size bound in those neighborhoods. The same assertion holds with the two plane variables interchanged.

## proof

In the plane convention where the point \(c+xn+yv\) has coordinate \(x+iy\), the real characteristic circle passes through \(a,\bar b\) as endpoints of a diameter. Its plane contains the direction \(u\): writing \(Z=X+iV\), the two endpoints are obtained from \(X\) by rotating \(V\) through the two right angles in \(P\). Thus at every permitted target, including a real degenerate one,
\[
 r:=\operatorname{dist}(c,\partial A)\le\min(|a|,|b|),\qquad
                    Q_c(Z)=ab.
\]
In fact the distance from \(c\) to the circle is this minimum, since the component along \(u\) of its center relative to \(c\) is zero. When \(|b/a|\to\infty\), \(|b|\to\infty\) and \(|a|\) is bounded by Proposition 256 applied with translated center \(c\) (equivalently subtract \(2c\cdot Z-c^2\) from \(Z^2\)). The same holds uniformly on compact ranges. Moreover
\[
             |\Im(b\,d\cdot w)|=O(\sqrt{|b|}).
\]
Since \(d\cdot w\ne0\), for large \(T\) the argument of \(b\) lies in two disjoint small arcs on the circle. On every path it stays on a single one. If \(a\) tends to \(a_0\) on an escaping sequence, the limiting real line in Proposition 256 is the perpendicular to \(P\) through the planar point of coordinate \(a_0\), by the formula for \(Z\). In particular \(a_0\) belongs to the planar projection of the convex hull. The line cannot contain any point of the open material. Indeed on bounded portions about the endpoint \(a\), the real circles approach that line as sets, since the diameter tends to infinity and the circle tangent there is \(u\). This argument works also for converging frames and centers.

Let \(p_*\) be a strictly curved unique support as in the statement, with normal \(n_*\) in the plane. Join \(c\) to \(p_*\) by a continuous compact path all of whose points except the last belong to \(A\), using an inner normal segment at the end. Project the path to \(P\), then append the outward ray along \(n_*\) from the projected endpoint. No point of this planar connected set from zero to infinity can be an accumulation value of the bounded \(a\) at infinity. On the first part this follows from the open material exclusion, and on the last, except at the join, from the convex hull exclusion. At the join use Proposition 260: the line parallel to \(u\) through \(p_*\) has only this contact, is quadratically tangent there, and an arbitrarily small outward shift misses the convex hull. In particular the exclusion at the join concerns true common hypersurfaces, not arbitrary simultaneous scalar zeros.

Choose a closed disk larger than the eventual uniform bound on \(|a|\), and truncate the projected set well beyond that disk. Its compact truncation has a fixed open neighborhood avoided by \(a\) on all targets with \(|b/a|\) sufficiently large. Otherwise a sequence contradicts one of the preceding exclusions. The same fixed neighborhood in planar coordinates works for centers and frames sufficiently close to the initial ones, by the same sequential argument with the initial limiting line. To see the bounded argument conclusion explicitly, approximate the truncated path and ray by a polygonal path in this neighborhood, starting at zero, ending outside the disk, then extend to infinity outside the disk. All eventual \(a\)'s belong to a compact subset of its complement. Each loop there has winding zero about zero since its winding is constant along the path to infinity. Thus continuous arguments exist on the complementary components, for example by integrating \(dz/z\). A finite cover of the allowed compact set by small disks in that complement gives a uniform bound on the oscillation of the chosen arguments there, with one determination per component meeting the finite cover. Together with the two-arc assertion for \(b\) this proves the result. Reversing \(v\) interchanges the coordinates.

For the measure assertion, almost every direction on the real sphere has a unique supporting point, by almost-everywhere differentiability of the convex support function (the supporting points are subgradients). Almost every direction is a regular value of the smooth Gauss map as well. At a support the second fundamental form is semidefinite, hence definite at a regular value. These standard measure conclusions can also be seen directly: in a local affine chart of directions, the two coordinate partial derivatives of the convex support function exist almost everywhere by one-dimensional monotonicity and Fubini. Their existence fixes both transverse coordinates of every supporting point, and the support value fixes the third. The critical image of a smooth two-dimensional Gauss chart has area zero by covering critical points by squares of side \(\epsilon\); images there fit in \(O(\epsilon)\) by \(o(\epsilon)\) rectangles by uniform first-order approximation at a critical point. Summing and using countably many compact subcharts suffices. Finally rotation invariance and Fubini give the assertion on great circles of directions in almost every plane. A strict nondegenerate unique support persists on a neighborhood by compactness and the inverse function theorem.

# Proposition 277. A physical contact over every transverse radial observation of a zero wall

## statement

In the setting of Proposition 276 suppose \(x=c+\rho n,\ \rho>0\), is on a regular real zero surface of \(U_A\) in its own fluid, and \(n\cdot\nabla U_A(x)\ne0\). The unit \(v\perp n\) is any tangent to the **direction sphere** for which \(P=c+\operatorname{span}(n,v)\) is admissible in Proposition 276. For a real angle \(\gamma\) write
\[
    n_\gamma=\cos\gamma\,n+\sin\gamma\,v,\qquad
    v_\gamma=-\sin\gamma\,n+\cos\gamma\,v .
\]
Fix any \(t_0\ge0\) and \(\omega\ne0\), and put \(\gamma(t)=\omega(t-t_0)_+\). There is a finite \(t>0\) and a complex scalar \(l\ne0\) such that
\[
          Z=c+l\,\eta,\qquad
     \eta=\cosh t\,n_{\gamma(t)}+i\sinh t\,v_{\gamma(t)}             \tag{1}
\]
is a limiting true physical contact, reached on a common hypersurface from the real germ at \(x\). More explicitly:

* The real characteristic circle avoids \(A\) and touches \(\partial A\). The target is nonreal, with \(|\Im Z|\ge r\sinh t\) for \(r=\operatorname{dist}(c,\partial A)\).
* The two actual fields with source signs reached by continuation vanish, and their formal ambient jets have a common regular graph if one of their first derivatives is nonzero. The sign at the interior source \(c\) is \(r_c=l\), continued from \(r_c=\rho\). No fresh choice of a principal kernel at the contact is involved.
* The starting ordered frame \(n,v\) can be recovered uniquely from the marked target \((Z,l)\) with \(c,t_0,\omega\) fixed. The lift from \(x\) has (1) with increasing parameter up to its first obstruction, allowing subsequential limits there.

Over compact patches of such transverse starting data, with regularity and the admissible plane condition persisting locally, one has uniform upper bounds on \(t,|Z|\) and a positive lower bound on \(t\). Thus the family of contacts recovers all three real frame parameters on an open set whenever there is an open real zero surface. This holds for any topology and in particular for any exposed rival patch of a distinct equal pair. In the conclusion about open sets one may choose \(c\) in the whole open material away from the tangent plane at a fixed regular point.

## proof

On the complex plane use the cover on which \(l^2=Q_c=ab\), with \(l>0\) at the real start. On the connected portion accessible through circles missing the material closure the roots \(r_y\) for all \(y\in\overline A\) are determined by \(l\). Indeed the nonvanishing squared distances can be continued along every such path and simultaneous choices differ only by one sign by connectedness. The two fields are locally holomorphic including in the ambient target variables. On this cover take the nonzero holomorphic projection
\[
                             p=b/l=l/a.
\]
For fixed \(p,l\ne0\) we have \(Z=c+l(pw+p^{-1}\bar w)/2\). Thus \(l\) is a regular radial coordinate and \(p=1\) at \(x\).

The real surface germ is analytic by applying the real implicit function theorem to a regular quadrature, and complexifies to a common zero hypersurface. Its intersection with our complex plane gives a regular curve, a graph in \(l\) over \(p\) near 1 by the radial derivative. Continue this curve on the lift. One precise procedure is to take the irreducible component of the first field's plane zero set through the initial germ. The first plane field is not identically zero, by its radial derivative. The second field vanishes on this curve by analytic identity. Moreover the local **ambient** common hypersurface property persists: in the accessible ambient cover the union of the common hypersurface components is a relatively closed analytic set, by local factorization of the two holomorphic germs and local finiteness of the irreducible components. Its pullback to the plane contains the starting curve germ and hence that irreducible curve. Equivalently all the cleared implicit graph jet identities of Proposition 269 propagate. The ambient property is important for using Proposition 276.

Follow on the curve the projection path
\[
                        p(t)=\exp(t-i\gamma(t)),\quad t\ge0 .
\]
On any segment of compact continuation, this path lifts through branch values. For example on a local parametrization of an irreducible curve branch, the nonconstant projection has the form \(p-p_*=s^j\) in a uniformizing variable. No branch is constant since that would give a constant projection on the irreducible curve. Local lifts after a branch value may be chosen on any continuing branch. More explicitly one can use the normalization, follow a maximal lift by extension of initial segments, and note that a compact interior cluster point at a finite parameter would allow continuation. Take a small parameter disk at that point with no point of its boundary projecting to the limiting value. Once the lift is inside and the remaining projected segment is sufficiently small it cannot leave. It then converges to that point and continues by the power description. This also rules out a finite breakdown merely from infinitely many steps in compact regular charts.

On this path \(b/a=p^2\) and \(Z\) has exactly (1). After \(t>\max(t_0,\tfrac12\log T)\) the lifted argument of \(b/a\) has constant nonzero slope \(-2\omega\). Proposition 276 therefore bounds the remaining parameter length by a fixed constant, so the lift stops at finite \(t\). The scalar stays bounded away from zero since \(|a|=|l|e^{-t}\ge r\). It stays bounded above on this finite range, since otherwise \(|Q_c|=|l|^2\) would grow quadratically in \(|Z|\) on common hypersurface points, contrary to Proposition 256. Every subsequential terminal limit must then have a circle touching the wall. Indeed a circle missing the closure has a neighborhood with a regular lift for all material roots on either available determination, by compactness and the near-point root ratios. The limiting ambient point would be interior to the accessible cover and local properness of normalization would give the already excluded interior cluster. No limiting circle enters the open material.

All field jets have continuous limits on this marked closure. Use the flat residual volume representations of Proposition 269, continuing the kernel from the start. For any interior source connect it to \(c\) by a fixed compact path in \(A\). The squared distance is nonzero all along this path at the limit, so the terminal roots on it are determined by \(l\). The inequality \(|Q_y|\ge\operatorname{dist}(y,\partial A)^2\) absorbs all fixed derivative costs against the flat density on the bounded target set. The formal graph assertion follows by taking the limits of the cleared polynomial identities at each order. This does not require smooth variation of contact points or exclusion of multiple minima. Also
\[
        |\Im Z|^2=(\Im l)^2\cosh^2 t+(\Re l)^2\sinh^2 t
                         \ge |l|^2\sinh^2 t,
\]
as claimed.

The recovery formula is immediate from \(\eta=(Z-c)/l\): \(t=\operatorname{arsinh}|\Im\eta|\), then the two normalized real and imaginary vectors give \(n_\gamma,v_\gamma\). Rotate back by the prescribed angle. The upper bounds are uniform by Proposition 276 and the sequential estimate in Proposition 256. A local uniform positive lower bound for the lift duration follows from the regular starting graph, with a smaller compact neighborhood contained in the source-free region. These bounds make the recovery smooth or locally Lipschitz on compact patches, also when \(\gamma\) has its stated corner. Forgetting the marking gives at most two possible recovered frames per target. The radial projection of a transverse real patch is open, and almost every plane choice is admissible by Proposition 276 and rotation invariance. This supplies the open set assertion. On any exposed rival patch equal-data agreement follows from Rellich in the end fluid and continuation to the patch; regular points of that patch exist since vanishing of the conormal on an open subset would give zero Cauchy data.

This argument works with no artificial inner spherical analytic boundary. The whole plane of the projection may vary. The result fixes a direction on the complex unit quadric over the center, which need not fix the foot or the oriented tangent of the touched source.

# Proposition 278. An exact directional counting law on all enclosing spheres

## statement

Take any center \(c\) in real space, \(R_0=\max_{\bar A}|x-c|\), and a real oriented plane through \(c\), with \(a,b,w\) as in Proposition 276. No admissibility condition on this plane is needed here. Use \(|a|,|b|>R_0\) on the two-sheeted cover \(l^2=ab\) carrying the two simultaneous source determinations. Take the **reduced** curves in this plane arising from the ambient common hypersurfaces of the true fields. Count on their normalization, using both lifts. For almost every \(R>R_0\), let
\[
       N_R(\alpha)=\#\{a=R e^{i\alpha},\ |b|>R\}
\]
on these curves. Projection is regular at the points counted for almost every \(\alpha\). An ordinary ruling point is precisely \(Z=y+\lambda(n'+iv')\) with \(y=c+R n'\), \(n'=\cos\alpha\,n+\sin\alpha\,v,\ v'=-\sin\alpha\,n+\cos\alpha\,v\), and \(|R+2\lambda|>R\). The entire ordinary range, including negative real parts of \(\lambda\) where allowed, enters the count.

On the same curves take the aligned set \(|a|=|b|>R\). Its points are
\[
    p=b/l=e^{-i\theta},\qquad Z=c+l n_\theta,\qquad
                l=r_1e^{i h},\quad r_1>R,
\]
with \(n_\theta=\cos\theta\,n+\sin\theta\,v\). Orient its regular arcs by increasing \(\theta\); the finitely many exceptional points in the compact range may be omitted. For every continuous \(2\pi\)-periodic function \(f\),
\[
 \int_0^{2\pi} f(\alpha)N_R(\alpha)\,d\alpha
       = \int_{\rm aligned} f(\theta+h)\,(d\theta+dh).              \tag{1}
\]
The right side is the **signed** pushforward by the shifted direction. In particular
\[
        \int N_R\,d\alpha
           =\int_{\rm aligned} d\theta
           =\int_0^{2\pi}\#\{p=e^{-i\theta},\ |l|>R\}\,d\theta.      \tag{2}
\]
Each real regular zero wall transverse to its radial rays, on the physical lift, contributes its unshifted angular multiplicity. At a regular value the only negative contributions in (1) are nonreal arcs with \(1+dh/d\theta<0\). Isolated simultaneous scalar zeros unaccompanied by a common ambient hypersurface are not counted.

## proof

The diameter identity in Proposition 276 gives \(\operatorname{dist}(c,\mathcal C_Z)=\min(|a|,|b|)\). Thus over this plane product the closed ball of radius \(R_0\) misses every characteristic circle, and the root at \(c\) selects the roots throughout that ball by simple connectivity. Both lifts are attained from real points: the plane product is connected and a loop of winding one in \(a\) alone changes the sign. In particular on the real diagonal \(b=\bar a\) the choice \(l=|a|\) is the actual physical field. The plane first component is not identically zero by its value at large real points. Restricting the ambient common hypersurfaces and reducing therefore gives a locally finite analytic curve set. A plane zero of the restriction of a hypersurface equation is on a curve unless that equation vanishes on the entire plane component, which has just been excluded. Its normalization is locally proper with finite fibers, as follows also by taking the finite local branch parametrizations.

For every \(R_1>R_0\), the portion with \(|a|,|b|\ge R_1\) is compact. Otherwise along an escaping sequence the smaller of the two moduli stays bounded by Proposition 256, using \(Q_c=ab\); for the larger \(b\) the limiting \(a\) belongs to the projected convex hull, of radius at most \(R_0\). For the larger \(a\) interchange the coordinates. This contradiction proves compactness. It uses the ambient divisor conclusion of Proposition 256, which is why the choice of curves matters.

None of \(a,b,p\) can be constant on a normalized component. In fact fixing one coordinate gives a complex fiber all of whose interior components reach infinity in the closed range for some \(R_1>R_0\). For \(a\) or \(b\) use the other variable and its square-root lift, and for \(p\) use \(l\) outside a disk. A curve contained in such a fiber contains its connected component by analytic identity and relative closedness, contrary to compactness.

Write \(t=\log|p|\). On the normalization \(|a|=|b|\) is \(t=0\). In compact subranges its critical points are finite since \(p\) is nonconstant. Near any such point it is a finite union of regular real analytic arcs through that point by taking a local power coordinate for \(\log p\). Choose \(R>R_0\) a regular value of \(|a|\) on the normalization and on these arcs, avoiding the values at the critical points of \(p\) on the aligned set. This excludes a null set by countable exhaustion, including any constant values on the arcs. The compact domain with interior \(t>0,\ |a|>R\) now has piecewise smooth boundary on the curves, with possible sector junctions at critical points of \(p\). All integrations below are over their normalization. Small circles omitted around junctions contribute zero in the limit since the forms are smooth; finitely many local analytic arcs have finite length on compact portions. On the face \(|a|=R\) the formula for \(\lambda\) follows by rotating the plane basis, giving the new coordinates \(R,\ R+2\lambda\).

For smooth \(f\) apply Stokes' formula to the closed real one-form \(f(\arg a)\,d\arg a\). It has a well-defined global meaning because \(a\ne0\). On \(|a|=R,\ t>0\) the induced orientation is decreasing argument of \(a\), by holomorphicity and the inequality \(|a|>R\) on the inside. This boundary contributes exactly the negative of the left side of (1). On \(t=0\) a holomorphic coordinate is \(i\log p=\theta+it\) where the projection is regular, so the orientation is increasing \(\theta\). There \(a=l/p\), giving the right side. Approximation by smooth periodic functions proves (1). The real conjugation of targets induces \((a,b,l)\mapsto(\bar b,\bar a,\bar l)\), interchanging the field components after conjugation. It preserves the aligned set with its \(\theta\)-orientation, fixes \(\theta\) and reverses \(dh\). This proves (2). The usual change of variables on the regular real analytic arcs yields the signed counting interpretation; arcs of constant output angle contribute zero. A real physical radial crossing belongs to such a curve by the implicit function theorem as in Proposition 277. Its \(l\) is positive real on the arc, giving exactly the stated contribution.

One can also prescribe the initial \(\theta\) without integrating. Every real transverse start above \(R\) continues on these curves with \(p=\exp(t-i\theta)\) to \(|a|=R,\ |b|>R\). The argument of Proposition 277 applies without any turn, as compactness now prevents \(t\to\infty\). At an exceptional start where a vertical projection branch is encountered, one still lifts by the local power model. Except for a null set of angles the radial projection paths avoid all critical values on the compact part and distinct starting branches end at distinct normalized points. The terminal **foot** angle can differ from \(\theta\), by precisely the terminal phase of \(l\). This explains the need for the signed terms in (1).

Reference 1736, Sections 4 and 5, uses Green flux and a radial passage to a natural meridian core. The present identity is at every regular enclosing level, for ambient common divisors, with a localized angular weight. No passage of the count through a nonsmooth inner continuation or through a joint limiting face is asserted.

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

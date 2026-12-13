# Proposition 290. A common contact weight and a full spherical area charge on each physical cone

## statement

Use \(r>0\) sufficiently small that the closed material is the union of the closed balls of radius \(r\) centered on its inner core \(K_r\), as in Proposition 282, with \(r\) strictly inside the normal collar range. Write \(Z=X+iV\) and \(R=|V|\). On the genuine circle-avoiding domain put
\[
             u(Z)=\max_{c\in K_r}
                   \log\frac{2rR}{|Q_c(Z)-r^2|}.                     \tag{1}
\]
Use the value \(-\infty\) at real targets. This is negative in the open domain and tends to zero at every finite nonreal terminal.

For any real \(x\in G_A\) consider the normalization \(C_x\) of any reduced union of curve components cut on the continued common surface by \(Q_x=0\). Use relatively closed components on the open physical cover. For \(Z\ne x\), the projective direction \([Z-x]\) records the oriented unit tangent \(a\) at \(x\) of the real circle, up to a fixed orientation convention. This map to the round two-sphere extends on the normalization at \(Z=x\). Denote the unsigned pulled back spherical area by \(d\omega_a\). With \(d^c f=-df\circ i\), for every smooth nonnegative \(\psi\) of compact support in \((-\infty,0)\), of integral one, set \(\Psi(t)=\int_t^0\psi\). Then
\[
  \int_{C_x}\psi(u)\,du\wedge d^c u
      \ \ge\ 2\pi\sum_{Z=x}\operatorname{ord}(Z-x)
                     +\int_{C_x}\Psi(u)\,d\omega_a.                    \tag{2}
\]
Orders are the common vanishing orders of the vector coordinates on the normalization. Thus the lower limit of the left side as the tests shrink to zero is at least \(4\pi+\int d\omega_a\) at **each** regular real zero sheet point when both starting branches are included.

At a terminal with a unique strict quadratic contact \(y\), write \(Z=y+\lambda_y(\nu_y+i v_y)\) with \(v_y\) real unit tangent to the source wall. The boundary one-form pulled back by a smooth arrival chart is
\[
                    d^c u=-\left(\frac1r+\Re\frac1{\lambda_y}\right)
                                       v_y\cdot dy .                    \tag{3}
\]
This is the same for **every** real starting point \(x\) on that circle. Formula (2) requires neither ordinary contact nor absence of escape to infinity. It does not assert that the full left-hand limit comes from the smooth charts of (3).

## proof

For any center \(c\) put \(L=|X-c|\) and let \(p\) be the length of the projection of \(X-c\) to \(V^\perp\). If \(R>0\),
\[
    |Q_c-r^2|^2-4r^2R^2
       =(L^2+R^2-r^2)^2-4R^2p^2 .
\]
The factors on the right are the minimum and maximum squared distances from \(c\) to the circle, each minus \(r^2\). This proves the sign and terminal claims, using compactness and the ball covering.

There is also an inversion interpretation. At a chosen circle point \(x\), write \(Z=x+\lambda m\) with \(m=e_1+i e_2\) for an orthonormal frame and \(a=e_1\times e_2\). Thus \(R=|\lambda|\). Invert the real space by \(b=(y-x)/|y-x|^2\). The circle becomes the line \(2\lambda m\cdot b=1\), with direction \(a\) and closest point to the origin equal to half its original curvature vector \(\Re(1/\lambda)e_1+\Im(1/\lambda)e_2\). The ball about \(c\) becomes the ball of center \((c-x)/D\) and radius \(r/D\), \(D=|x-c|^2-r^2>0\). The distance from its center to the line divided by its radius is
\[
                  |D-2\lambda m\cdot(c-x)|/(2rR)
                          =|Q_c(Z)-r^2|/(2rR).
\]
In particular the dependence on the selected point \(x\) drops out.

On the normalized cone curve, \(\log R=\log|Z-x|-\tfrac12\log 2\). Locally away from a chart pole write
\[
       Z-x=b(1-t^2,i(1+t^2),2t)
\]
with \(t\) a holomorphic projective coordinate and \(b\) holomorphic, removing the common zero of the vector first when necessary. Then \(R=|b|(1+|t|^2)\). The cross product of the real and imaginary parts after normalization gives the usual inverse stereographic parametrization up to an isometry. In particular its area density is \(4\,d\Re t\,d\Im t/(1+|t|^2)^2\), exactly \(dd^c\log(1+|t|^2)\). The logarithm of the modulus of \(b\) contributes \(2\pi\) times its zero divisor. Each subtracted logarithm in (1) is harmonic on the curve. The maximum of the negatives of those logarithms is continuous subharmonic by the sub-mean inequality at a maximizing center. Hence
\[
                dd^c u\ \ge\ d\omega_a+
                    2\pi\sum_{Z=x}\operatorname{ord}(Z-x)\,\delta_Z .
\]
Here individual preimages are counted on the normalization.

For the global integration put \(f(t)=\int_t^0\Psi(s)\,ds\), extended by zero on the right. This is nonnegative, vanishes near zero and is affine of slope \(-1\) far to the left. As distributions on the curve,
\[
                  dd^cf(u)=\psi(u)du\wedge d^cu-\Psi(u)dd^c u .
\]
This follows by ordinary smooth convolution on each curve chart away from \(Z=x\), with convergence of the first derivatives in local \(L^2\) by local Lipschitz regularity, and by the affine identity at the poles. Fix an interior material point \(c_0\) and take a positive number \(b_0<\operatorname{dist}(c_0,\partial A)^2\). The harmonic function \(L_0=\log(|Q_{c_0}|/b_0)>0\) tends uniformly to infinity with \(|Z|\) by the distance product bound. Use a smooth convex nonincreasing cutoff \(\chi(L_0/M)\) equal to one at argument zero and zero above one. It is subharmonic, and its product support with \(f(u)\) stays compact for each \(M\): bounded nonreal contacts have \(u\to0\), real contacts on this cone are impossible, and the normalization is locally proper with the marking retained. The same holds for the terms being integrated after restricting to \(u\) below the upper end of the test support. Integration by parts gives
\[
             \int\chi(L_0/M)dd^c f(u)
                     =\int f(u)dd^c\chi(L_0/M)\ge0 .
\]
All logarithmic poles are locally integrable. Monotone convergence separately on the two positive terms proves (2). At a regular real sheet the two distinct tangent null lines give two smooth branches of order one by Proposition 289, including in the totally umbilic case.

At a unique nondegenerate contact the maximizing center on the boundary is \(c=y-r\nu_y\), by the inner collar. To compute the differential there, vary the target. The minimum distance of the circle to this fixed center has differential \(ds=\Re((\nu_y+i v_y)\cdot dZ)\) at contact; the nearest point is unique and nondegenerate. Indeed differentiating the incidence null equation gives the normal component at \(y\), and the second derivative of distance to the ball is \(1/r+\Re(1/\lambda_y)>0\) by the strict collar choice and nonnegative clearance to the solid. The maximum squared distance minus \(r^2\) in the product identity equals
\[
                    4R^2(1+r\Re(1/\lambda_y))
\]
there, since \(X-y\) is the inward circle radius and \(\nu_y\cdot(X-y)=\Re\lambda_y\). Differentiating the product at its zero and using \(u_c=\log(2rR/|Q_c-r^2|)\) gives
\[
                     du_c=-(1/r+\Re(1/\lambda_y))\,ds .
\]
The maximum has the same differential by uniqueness and continuity of the maximizing center at this point (take upper and lower difference bounds at the moving and fixed maximizers). The null equation along the contact family gives \((\nu_y+i v_y)\cdot dZ=i v_y\cdot dy\), yielding (3). Near a unique strict contact this computation on the edge can also be made by taking the one-sided limit of the smooth extrema: the closest point of a nearby circle to the solid is unique with a uniform quadratic minimum, and for the maximization in (1) one uses the squared minimum gap to a rolling ball times a strictly positive smooth factor. In local center coordinates on the inner parallel surface, its minimum at contact is nondegenerate: the squared distance from a circle point to that surface has a strict quadratic minimum in the center coordinates at fixed circle point by the normal collar, and after minimizing in those coordinates it is \((r+s_{\rm signed})^2\) along the circle, with a strict quadratic minimum. The full Hessian is therefore positive definite by completing the square. This completes the proof.

# Proposition 291. Exact conversion of cone flux to a source angle derivative

## statement

Take a smooth patch of actual arrivals on the common surface as in Proposition 290, at single nondegenerate contacts with the source, simple in the source ruling. Use source parameters
\[
     Z=y+\lambda m,\quad m=\nu+i v,\quad
     \sigma=\partial_\theta v,\quad \alpha=v\cdot dy,\quad
     a=1/\lambda,\quad \kappa=\mathrm{II}_A(\sigma,\sigma).
\]
Here the sign of \(\mathrm{II}\) is as in Proposition 289. Assume \(N=\nabla U^+(Z)\) has \(N\cdot m\ne0\) and the arrival is a smooth edge of the true graph. Given a regular real sheet \(B_0\), take any smooth local selection of a point \(x\in B_0\) of the arriving circle with transverse intersection there, and denote the circle's unit tangent there by \(a_x\). Then the absolute contact flux from (3) of Proposition 290, integrated in surface area of \(x\), has density
\[
 \boxed{\quad
   \big|d^c u\wedge x^*dS_{B_0}\big|=
   (1/r+\Re a)(\Re a-\kappa)
   \frac{|(x-y)\cdot(\sigma-Cm)|^2}{|\nu_{B_0}(x)\cdot a_x|}
                 \,dS_y\,d\theta,\qquad
         C=\frac{N\cdot\sigma}{N\cdot m}=i\frac{\lambda_\theta}{\lambda}.
           \quad}                                                     \tag{1}
\]
In this formula \(dS_{B_0}\) inside the pullback denotes a locally oriented area form. On charts where the cone cuts the edge transversely and regularly, (1) is the edge contribution of (2) of Proposition 290 in the thin-level limit, with integration over starting points. It is local and additive over distinct transverse selections. It makes no upper-bound assertion at singular edges.

## proof

With \(Y\) the horizontal lift of \(\sigma\) using the surface connection and \(X=\partial_\theta\), the two vectors span \(\ker\alpha\). Differentiating the target gives
\[
    Z_X=\lambda_X m+i\lambda\sigma,\qquad
    Z_Y=(Y\lambda+i\lambda\,\mathrm{II}_A(\sigma,v))m+
                       (1-\lambda\kappa)\sigma .
\]
Their dot products with \(N\) vanish on the true graph, so for \(L=\sigma-Cm\),
\[
                  Z_X=i\lambda L,\qquad Z_Y=(1-\lambda\kappa)L .
\]
In particular the real area factor in the complex coefficient of \(L\) is
\(\left|\Im((1-\bar\lambda\kappa)i\lambda)\right|=|\lambda|^2(\Re a-\kappa)\)
by the strict second variation. These identities also give the source transport formula of native branch 37-current:
\((Y+i(a-\kappa)X)a=i a\,\mathrm{II}_A(\sigma,v)\).

The differential of the incidence equation is
\[
                  (Z-x)\cdot dx=(Z-x)\cdot dZ .
\]
The real map on the tangent plane of \(B_0\) on the left has absolute determinant \(R^2|\nu_{B_0}(x)\cdot a_x|\), since the real and imaginary coefficient vectors are orthogonal of length \(R\), with cross product parallel to \(a_x\). This proves local smooth selection as well. On \(Y,X\) the determinant on the right is \(|\lambda|^2(\Re a-\kappa)|(Z-x)\cdot L|^2\). Now \(|\lambda|=R\) and \(m\cdot L=0\), so this ratio gives exactly the last factors of (1). Wedge with (3) of Proposition 290, using that \(\alpha\) on the horizontal lift of \(v\) is one, to obtain (1).

At a regular transverse cone edge, \(u\) is a smooth transverse parameter on the open side with nonzero derivative on the cone. In coarea coordinates integration of \(\psi(u)du\wedge d^cu\) on the cone against a continuous test supported in the chart converges to integration of the absolute edge form, by continuity. Including \(x\) by ordinary change of variables gives the stated interpretation. In particular omission of the angular derivative of the root would change the integrand. At an approaching quadratic tangency with \(x\to y\), bounded \(C\), fixed positive curvature margin and incidence cosine comparable to \(|x-y|\), the numerator divided by that cosine even tends to zero. This prevents interpreting these closely spaced transverse selections as an unweighted source count.

# Proposition 292. A bounded plurisubharmonic angle charging the whole real sheet

## statement

In Proposition 290 put
\[
      F=\arcsin(e^u),\qquad 0\le F<\pi/2 .
\]
It is continuous plurisubharmonic on the whole circle-avoiding domain including real points, and tends to \(\pi/2\) at finite nonreal contacts. For an individual center \(c\) the smooth angle off the real set has Levi rank two. Use the regular common surface \(\mathcal S\) of Proposition 282. For every smooth nonnegative \(\psi\) supported compactly in \((0,\pi/2)\) of integral one,
\[
 \int_{\mathcal S}\psi(F)\,dF\wedge d^cF\wedge dd^c F
       \ \ge\ 2\pi\int_{B_0}
                \left(\frac{2r}{s(x)(s(x)+2r)}\right)^2dS_x,            \tag{1}
\]
where \(B_0\) is any regular real common sheet on this surface and \(s(x)=\operatorname{dist}(x,\bar A)\). One may sum over disjoint sheets. In particular no cosine loss occurs even at tangent real projections.

## proof

For a fixed center write \(u_c=\log(2rR/|D|)\), \(D=Q_c-r^2\), \(v=V/R\). In the ambient complex three-space, at \(R>0\),
\[
     4R^2\partial\bar\partial u_c=I-2vv^t,\qquad
     G=2R\partial u_c=-iv-2R(Z-c)/D
\]
in matrix and gradient notation. Thus \(v\cdot G=-i(|X-c|^2+R^2-r^2)/D\) and its perpendicular component is \(-2R(X-c)_\perp/D\). By the distance identity of Proposition 290,
\[
             |v\cdot G|^2-|G_\perp|^2=1-e^{2u_c}>0 .
\]
For \(f(t)=\arcsin(e^t)\) we have \(f'>0,\ f''/f'=1/(1-e^{2t})\). Hence up to a positive scalar the Levi matrix of \(f(u_c)\) is \(I-2vv^t+G G^*/(1-e^{2u_c})\). Its perpendicular block is positive definite and its Schur complement is zero by the displayed difference, proving the rank assertion. At real points \(F_c=f(u_c)\) is continuous and zero, so the sub-mean inequality holds directly there. Taking the compact maximum preserves the inequality by a maximizing center on each disk. The functions are locally Lipschitz, uniformly over the centers on compact subsets including the real points.

The positive current calculation and exhaustion of Proposition 282 apply to \(F-\pi/2\) away from possible **real** terminal points. We detail this qualification, since on a real approach to \(\partial A\) the limit of \(F\) need not be \(\pi/2\). In formula (5) of that proposition take the upper endpoint to be \(\pi/2\), with \(F\) as potential; the local smooth plurisubharmonic approximations required there are available by convolution. For exhaustion use its cutoffs
\[
 \chi=\chi_0\!\left(\frac{L_0}{M}+
                        \epsilon\log(C_M/|D_0|)\right),\qquad
               D_0=(e\cdot\nabla U^+)\,E ,
\]
where \(E\) is the entire defect for the positive field of Proposition 30, the sum of its opposite determinations, and \(e\) is a generic real constant vector. On bounded marked targets all factors are bounded by the flat volume argument of Proposition 269, so \(C_M\) can be chosen uniformly on \(L_0<2M\). Near zeros of \(D_0\) set the weight equal to zero, as in Proposition 282. Nonreal contacts are excluded from the product support by the value \(\pi/2\) of \(F\) there. At a real terminal on the negative determination, \(E\) vanishes by the Dirichlet value on the positive determination and the limiting zero on the arriving one. On the positive determination the nonzero first derivative required by the cutoff prevents a real terminal by the Taylor argument of Proposition 269. Thus all products have compact support as required, even in this angle version. Applying (5), exhausting and retaining only the real sheet on the right gives a lower bound by the mass of \((dd^cF)^2\) on \(B_0\cap\{D_0\ne0\}\). The omitted part has zero real area by Fubini for \(e\) and real analyticity on the regular sheet for \(E\), using the exclusion of an open real defect patch in Proposition 29.

To check the mass bound even when the nearest point is not unique, first take a finite set of centers and their maximum angle. On each open real patch of strict nearest center \(c\) the maximum in a neighborhood, including nearby nonreal points, is the angle for \(c\), by comparison of the denominators. In holomorphic graph coordinates whose real restriction is \(x=x(b)\), the angle at parameter \(b+i t\) is
\[
              \frac{2r}{|x-c|^2-r^2}|dx_b t|+O(|t|^2)
\]
with smooth polar error. The tube calculation of Proposition 282 (integrating \(d^c F_c\wedge dd^c F_c\) around \(t=0\)) gives \(2\pi(2r/(|x-c|^2-r^2))^2dS_x\) there: the linear map in the norm has area Jacobian equal to the surface Jacobian of \(x\). Choose increasing finite nets dense in \(K_r\) with each bisector plane intersecting \(B_0\) in area zero. This is possible since the core is the closure of its interior for small \(r\), and given a previous center, almost every next center has that property by Fubini over \(x\). The finite maxima converge locally uniformly, so the mixed measure continuity of Proposition 282 gives the lower bound as measures by testing with compactly supported nonnegative continuous functions and passing to the limit on the real part. Finally \(\operatorname{dist}(x,K_r)=s(x)+r\) by the rolling-ball description, proving (1).

For instance, on a regular open sheet approaching a smooth transverse rim along an entire one-sided strip, \(s(x)\) is at most a constant times distance along the strip to the rim. The right side then diverges, hence so does the flux for **every** intermediate test. This need not mean infinitely many roots over individual frames. The weight of small contacts is uncontrolled.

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

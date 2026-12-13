# Proposition 283. Variable real tests for the whole contact flux

## statement

Let \(H\) be a smooth real function in \(G_A\), with continuous zero boundary values and \(H<0\) in the fluid. For \(n\) parallel to the gradient and \(v\) any real unit tangent to the level, assume
\[
               D^2H(n,n)+D^2H(v,v)\ \ge\ 0                         \tag{1}
\]
using unit \(n\), and require the inequality for all orthonormal pairs at critical points. Then
\[
                          u(Z)=\max_{p\in\mathcal C_Z} H(p)
\]
is plurisubharmonic on the physical circle-avoiding domain. It satisfies (1) of Proposition 282 on the whole regular common hypersurface set \(\mathcal S\).

Write \(g=|\nabla H|\), \(n=-\nabla H/g\) at regular points. The real-sheet cost at a transverse point of a real regular zero wall \(B\) is
\[
            d\mu|_B=2\pi g^2|\nu_B\cdot n|\,dS_B .                  \tag{2}
\]
At a nonreal target with unique nondegenerate maximizing point \(p\), \(g(p)>0\), write \(Z=p+\lambda(n+iv)\). Use \(t=H(p),dS_t\) the real level area and \(\theta\) the tangent angle of \(v\). The ordinary measures have formulas
\[
 \begin{split}
 d\mathcal J &=g^2 |dt\,dS_t\,d\theta|,\\
 d\mu&=2\frac{D^2H(n,n)+D^2H(v,v)}{g^2}\,d\mathcal J .              \tag{3}
 \end{split}
\]
Again use absolute pullbacks in the first formula. Thus the nonnegative regular contribution on the right of the flux bound can also be retained. These results hold locally for the potentials without the boundary or sign conditions, which are used in the global exhaustion.

## proof

At any nonreal \(Z\) take even a single maximizing \(p\). The plane perpendicular to the tangent of the radius circle at \(p\) contains \(\nabla H(p)\) and is spanned by the orthogonal real and imaginary vectors of \(Z-p\). Choose a real orthonormal frame \(n,v,e\) with \(n\) in the gradient direction up to sign if noncritical, and \(Z-p=\lambda(n+iv)\). In this fixed frame consider an arbitrary complex line through \(Z\), with components of the varied target relative to \(p\) denoted by \((X,Y,C)\). Put \(a=X+iY,\ b=X-iY\), so \(a,C\) are linear and zero at the origin of the complex line parameter \(\zeta\), and \(b=2\lambda+O(\zeta)\).

On each varied circle select a real point in the fixed plane \(p+\operatorname{span}(n,v)\), by solving for its complex planar displacement \(z\) near zero:
\[
 (a-z)(b-\bar z)+C^2=0,\qquad
           z=a+\frac{C^2}{b-\bar z}=a+\frac{C^2}{2\lambda}
                                                +O(|\zeta|^3).
\]
The real implicit theorem applies at zero and the null equation asserts exactly membership in the circle. Thus the selection is holomorphic through second order as a planar coordinate. The Laplacian at the origin of \(H(p+n\Re z+v\Im z)\) on the complex parameter line equals \(|a'|^2\) times the left side of (1). This smooth lower support equals \(u\) at zero. Its circular averages are at least \(u(Z)+o(|\zeta|^2)\). This proof includes ties with other maximizers.

At a real target \(x\) let the displacement be \(\epsilon(X(\theta)+iV(\theta))=\epsilon e^{i\theta}h\) for a fixed complex vector \(h\). At a noncritical point the maximum of the linear term of \(H\) on the circle contributes, besides \(\epsilon\nabla H\cdot X\) of average zero, the nonnegative term
\(\epsilon g|\operatorname{proj}_{n^\perp} V|\).
If its average vanishes identically then \(h\) is a complex multiple of \(n\). Choose the radius vector in a fixed tangent direction \(v\) with signed length \(\epsilon V\cdot n\). The averaged quadratic term is then nonnegative by (1). At a critical point choose any measurable unit radius direction \(v\perp V\) where \(V\ne0\) and average the two endpoints of the diameter. Up to the common quadratic factor the result is
\(D^2H(X,X)+|V|^2D^2H(v,v)\).
The average of the first term equals the average of \(D^2H(V,V)\) by a quarter turn of the parameter, proving the required inequality. Continuous dependence of the compact circle gives continuity of \(u\). The local circular inequalities with lower error \(o(\epsilon^2)\) imply subharmonicity on each line by harmonic comparison: adding a small positive multiple of the squared parameter modulus rules out a positive interior maximum against a harmonic majorant with the boundary inequality, and the multiple can tend to zero.

The preceding proof gives smooth local plurisubharmonic approximations by ambient convolution. On any compact region one may use the same convolution on a slightly larger neighborhood and restrict to each sheet. Use the cutoff argument of Proposition 282. For \(L_0\) bounded, all relevant targets are bounded. If \(u\) stays below a fixed negative number, the circles then stay a uniform distance from \(\bar A\), by compactness and the continuous boundary values of \(H\). This supplies exactly the needed supports in (5) there. No behavior of \(H\) at spatial infinity is required.

In the real tube calculation of Proposition 282 the expansion is now
\[
          u(Z(x+i\tau))=H(Z(x))+g|\operatorname{proj}_{n^\perp}dZ_x\tau|
                                                +O(|\tau|^2).
\]
Under transversality and nonzero gradient the same linear maximum is nondegenerate, so the argument proves (2). At an ordinary nonreal maximum the null identity gives
\[
      (n+iv)\cdot dZ=-dt/g+i\alpha,\qquad
                    \alpha=v\cdot dp,\qquad d^cu=-g\alpha .
\]
This proves the first line of (3). To compute the second use coordinates on the level bundle propagated by \(p_t=-n/g\). Carry the orthonormal tangent frame with no tangential rotation along these curves, keeping the angle fixed. Thus \(\alpha(\partial_t)=0\). With \(S=D_{\rm tan} n\) the real shape operator (positive for a sphere with outward normal), on each level
\[
         \partial_t g= D^2H(n,n)/g,\qquad
         \partial_t\alpha=-g^{-1}(S v)\cdot dp,\qquad
                       D^2H(v,v)=-g\langle S v,v\rangle .
\]
Writing \(\gamma=-g\alpha\) and \(d_0\) for the level derivative, one gets
\[
 (d\gamma)^2=2\,dt\wedge\partial_t\gamma\wedge d_0\gamma,\qquad
                  \mathcal J=dt\wedge\gamma\wedge d_0\gamma .
\]
The formulas are for pullbacks of the forms; the level space has three real dimensions. In the numerator the horizontal one-form \(\partial_t\gamma\) wedges only with the angular derivative part of \(d_0\gamma\). Its coefficient in the \(v\) direction relative to \(\gamma\) is \((D^2H(n,n)+D^2H(v,v))/g^2\). This proves (3) without division by a projection Jacobian, including its possible zeros.

In particular for the smooth nearest sheet of Proposition 282 the second density is \(2(1/(\delta+s)-\langle S_s v,v\rangle)\) relative to \(\mathcal J\), with \(S_s\) the parallel shape operator. Smooth single-branch calculations need not include all of the flux at changes of sheet.

# Proposition 284. Curvature scale through arbitrarily small gaps and the exact two-branch terms

## statement

Let \(K>0\) be the maximum principal curvature of the original wall \(A\), using \(D_{\rm tan}\nu\) for the shape operator. In Proposition 282 one can use **every** \(0<\delta\le1/K\), whether or not the corresponding inner balls fit through the gaps in the material. This includes all parts of the flux inequality. The smooth-part densities use the new parameter as written.

On any regular complex surface chart on which a potential from Proposition 282 or 283 is the maximum of two smooth plurisubharmonic branches \(u_1,u_2\), put \(f=u_1-u_2\). Suppose \(df\ne0\) on the tie \(T=\{f=0\}\) in the chart. In addition to the ordinary open-side measures using the larger branch, the measures on \(T\) are exactly
\[
 \begin{split}
  \mu_T&=\delta_0(f)\,df\wedge d^cf\wedge(dd^c u_1+dd^c u_2),\\
  \mathcal J_T&=\delta_0(f)\,df\wedge d^cf\wedge du_2\wedge d^c u_2 .
 \end{split}                                                        \tag{1}
\]
Here \(\delta_0(f)df\) integrates the remaining form on the tie in the orientation of increasing \(f\) first. Thus the second term on this tie is positive wherever the two complex gradients on the surface are independent. Even a tie of zero four-dimensional volume cannot generally be removed from the flux calculation.

## proof

The curvature maximum is positive by contact with a containing sphere. Take first \(\delta<1/K\). At any target with circle avoiding \(\bar A\), take a nearest pair \(p\) on its circle and \(y\in\partial A\). Then \(p=y+s\nu(y)\) with \(s>0\). The sphere of center \(c=y-\delta\nu(y)\) and radius \(\delta\) is on the material side **locally** at \(y\), and has strictly greater normal curvature there in every direction. In fact in coordinates tangent at \(y\), the upper graph of that ball has Hessian \(-I/\delta\), strictly below the wall Hessian. In a neighborhood of \(y\) the ball is contained in \(\bar A\), with only this common boundary point.

At the point \(p\) of the circle its nearest point on this ball is \(y\), uniquely. For nearby circle points the nearest ball points are near \(y\), so their distances to the ball are at least their distances to \(\bar A\), hence at least \(s\). Equality on this arc would require the nearest ball point to be \(y\): an interior material point cannot attain distance to the closed solid from the open exterior. The outward normal ray then forces the circle point to be \(p\) itself. Thus \(p\) is a strict local minimizer of distance to \(c\) if the circle is nondegenerate. Squared distance to a fixed point on a real circle is a constant plus a first angular harmonic. A strict local minimum is therefore its unique global minimum. This assertion is automatic for a singleton circle.

Consequently the circle misses \(c\), and for all sufficiently close targets every minimizing circle point for this particular center is close to \(p\), with nearest ball point in the locally included patch. This gives a lower support
\[
 -\log(1+s(Z')/\delta)
       \ \ge\ \log\delta+\log L(Z'-c)-\log|Q_c(Z')|
\]
with equality at the initial target. The right side is plurisubharmonic by the maximum-of-linear-forms representation in Proposition 282, since \(Q_c\ne0\) locally. Lower supports at every point give the sub-mean inequalities even at multiple contacts. For \(\delta=1/K\) pass to a locally uniform limit. The rest of Proposition 282 uses plurisubharmonic approximation, not the global containment of every generating ball: use convolution as in Proposition 283, and take the independent fixed center \(c_0\in A\) there for exhaustion. All local formulas persist.

For (1), on a relatively compact chart take smooth convex approximations \(\chi_\epsilon\) to the positive part, with derivative changing from zero to one on \((-\epsilon,\epsilon)\). Use \(u_\epsilon=u_2+\chi_\epsilon(f)\) and \(\tau=\chi_\epsilon'(f)\). Then
\[
       dd^c u_\epsilon=(1-\tau)dd^c u_2+\tau dd^c u_1+
                             \chi_\epsilon''(f)\,df\wedge d^c f .
\]
The last term has square zero. In the cross term for \(\mu\), use \(f\) as one real coordinate and \(d\tau=\chi_\epsilon''(f)\,df\). Integrating the two affine coefficients in \(\tau\) from 0 to 1 gives exactly the first line of (1). In the flux, \(du_\epsilon=du_2+\tau df\), so that after wedging with the last term one can discard both increments in \(du_\epsilon,d^cu_\epsilon\). This proves the second line, by the approximation independence of Proposition 282. For instance on a complex coordinate chart the maximum of the two real coordinate parts has a nonzero second term on its tie. Formula (1) concerns only a transverse tie of two smooth maximizing branches, not its possible higher-order degenerations.

# Proposition 285. The flux resolved by a projective derivative, without a transverse tie term

## statement

On the physical complex surface of Proposition 282, let \(f=\partial_e U^+\), \(g=\partial_e U^-\) for some fixed real direction \(e\), and \(\rho=g/f\) where \(f\ne0\). Let \(h\) be any smooth nonnegative function on the complex plane. Put
\[
                \Omega_h=i\,h(\rho)\,d\rho\wedge d\bar\rho .
\]
Use a circle potential \(u\) from Proposition 282 or 283. Work on the open surface where \(f\ne0\), optionally restricting to the nonzero locus of a further holomorphic scalar \(D\) made from continuous physical jets. Then
\[
 \int \psi(u)\,du\wedge d^c u\wedge\Omega_h
       \ge \int\left(\int_u^0\psi(t)\,dt\right)dd^c u\wedge\Omega_h           \tag{1}
\]
for the nonnegative tests of Proposition 282. Both are positive measures before testing. On the left the measure is locally a bounded density in the real four-dimensional surface volume wherever \(u\) is locally Lipschitz. In particular a transverse tie in a bounded smooth chart carries no singular part of this left measure. This does not mean there can be no concentration on taking a limit of levels.

At a real regular wall point where \(d\rho\ne0\) on the graph, \(h(\rho)>0\) and the conditions of (2) of Proposition 282 or 283 hold, the right-hand curvature measure \(dd^c u\wedge\Omega_h\) has positive mass in every neighborhood. One can impose compact truncations to force this contribution to be paid in a bounded target set while keeping uniform nonzero lower bounds on the specified regularity tests, as stated below.

## proof

The form \(\Omega_h\) is smooth, closed and positive on the indicated open surface. Closedness follows because the differential of \(h(\rho)\) is in the span of the two displayed differentials. The proofs of local convergence and (5) in Proposition 282 apply with the last \(dd^c u\) replaced by \(\Omega_h\). Concretely integration by parts gives the limit for \(dd^c u\wedge\Omega_h\), and the quadratic composition identity there gives the other measure. For locally Lipschitz potentials, convolution has uniformly bounded first derivatives in local coordinates and the limit of the products of first derivatives is their almost-everywhere product, by local \(L^2\) convergence of the gradients. Thus there is no additional first-derivative term on a transverse tie.

Use the cutoff in Proposition 282 with \(fD\) in place of its derivative test, \(D=1\) if omitted. The supported part is now in the regular common graph since \(f\ne0\). The compact integrations give
\[
 \int\chi\,\psi(u)\,du\wedge d^cu\wedge\Omega_h
      \ \ge\ \int\chi\left(\int_u^0\psi(t)\,dt\right)dd^cu\wedge\Omega_h .
\]
Letting the cutoffs exhaust the stated open surface proves (1). No assertion about integration through a pole of \(\rho\) is needed.

For the local strictness, in the tube coordinates \(x+i\tau\) of Proposition 282 the nonsmooth linear term of the potential is
\(c(x)|A_x\tau|\), \(c>0\), with \(A_x\) invertible. Its Hessian in \(\tau\ne0\) is positive rank one, with kernel spanned by \(\tau\) and positive eigenvalue comparable to \(1/|\tau|\) on smaller charts. This gives the leading Hermitian Levi matrix up to a positive constant, all mixed and \(x\) derivatives and the remaining second derivatives being bounded by the smooth polar expansion. Its wedge with \(i d\rho\wedge d\bar\rho\) has leading positive coefficient whenever \(d\rho(\tau/|\tau|)\ne0\) in the continued chart. There is an open angular set with this condition bounded away from zero by the nonzero differential. Integrating in a sufficiently small sector proves strictness.

If \(fD\ne0\) at this real patch and \(D\) is a polynomial expression in physical jets, one can fix \(N\) large and \(\epsilon>0\) small in the preceding cutoff, with a single \(C_N\) also for all levels approaching zero. Indeed the flat residual proof of Proposition 269 bounds every fixed jet on bounded targets even as the circles touch the wall, for both consistent signs. With \(\chi>0\) on a smaller sector, the weighted right side has a fixed positive lower bound for all unit mass tests supported sufficiently close to zero. The left mass is then required at \(L_0\le N\) and \(|fD|\ge C_N\exp(-1/\epsilon)\). One may in particular resolve this lower bound in arbitrarily small prescribed neighborhoods of the value of the true gradient ratio by choosing \(h\) supported there. The lower bound can depend on the neighborhood.

# Proposition 286. Exact holomorphic level sets must reach the physical wall at bounded radius

## statement

Let \(x\) be on a regular real common zero surface in the fluid of \(A\), and let \(\mathcal X\) be the irreducible ambient common hypersurface continued from it in the accessible circle-avoiding cover. Suppose a first derivative \(f\) of \(U^+\) and one of the entire defects \(E,E^\sharp\) of Proposition 30 are nonzero at \(x\). The following also holds starting at a nearby complex point \(x'\in\mathcal X\) with these nonvanishings. Use \(x'\) for either start.

Take any scalar holomorphic equation \(G(Z)=0\) on this cover through \(x'\) that has continuous limits on bounded marked closures. In particular one can use arbitrary polynomial expressions in the target, the actual continued jets and the roots at interior sources. For **every** \(c\in A\) there is a nonatomic probability on true nonreal contacts of the same continuation where
\[
          G=0,\qquad |Q_c(Z)|\le |Q_c(x')| .                       \tag{1}
\]
At almost every such contact a regular formal common graph persists, \(f\) and the chosen entire defect are nonzero, and one may preserve nonvanishing of any countable list of such holomorphic tests nonzero at the start. If \(Q_c\) is nonconstant on a chosen irreducible curve of the level through \(x'\), the displayed bound can be made **strict** with a uniform margin for that choice. The contact set in this bounded region can be taken to have positive logarithmic capacity in the sense of admitting a probability of finite logarithmic energy in the Euclidean target coordinates.

In particular for \(f=\partial_e U^+\) nonzero and \(g=\partial_e U^-\), **each** value of the true ratio \(g/f\) attained on the initial regular graph near \(x\) is attained on such a contact set. If the ratio is nonconstant there, these values include an open complex neighborhood of its real-wall value. One can retain a nonzero tangential derivative of the ratio by a cleared holomorphic jet test whenever it is nonzero at the start. No analytic extension across a contact is assumed.

## proof

At a real regular point the complexification follows from the implicit function theorem and analytic identity. The defect nonvanishing is available on a dense open part of such a real surface: vanishing of both entire defects on an open real patch would give a common complex hypersurface contrary to Proposition 29. The inequalities of the statement persist on a small complex chart.

Inside the two-dimensional irreducible component \(\mathcal X\), take an irreducible analytic curve \(S\) of \(G=0\) through the chosen point. If \(G\) vanishes identically use instead a nonconstant local cut by a global affine function through this point. The dimension assertion follows by a single holomorphic equation in the smooth two-dimensional chart and continuation of its irreducible component; the resulting curve is relatively closed in the open cover. Its interior points belong to the same ambient common hypersurface. As before \(r_c\) distinguishes the lifts, since the material is connected.

Let \(r=\operatorname{dist}(c,\partial A)\), \(R=|Q_c(x')|\). Throughout this cover the product of the largest and smallest distances of \(c\) to the circle is \(|Q_c|\), by Proposition 282. The smaller is at least \(r\), the larger at least \(|Z-c|\), and \(|Q_c|\ge r^2\). Thus \(|Q_c|\le R\) is a bounded target restriction even without a restriction on the angle. Marking by \(r_c\) gives compact closure in the target times the root coordinate. At every limiting target the circle still avoids the open material, and every interior source root still has its unique continuous limit from this marking. The two physical field jets extend continuously there by the flat volume representation and domination of Proposition 269.

First suppose \(Q_c\) is nonconstant on \(S\). By the open mapping theorem on a local branch at \(x'\), choose a nonempty component of \(S\cap\{|Q_c|<R\}\) joined to the germ at \(x'\). Take its closure \(K\) with the marking. Its boundary relative to its open curve consists of actual contacts and the possible artificial level \(|Q_c|=R\). In case the open curve has several local branches at singular points one can take a connected component in the normalization and use its image; local properness of normalization suffices for the same boundary description. Choose a regular point \(z_0\) there avoiding all the listed exceptional tests: a test nonzero at \(x'\) has at most discrete zeros on the irreducible curve, hence a countable union of these exceptional subsets cannot cover this open piece. When \(Q_c\) is constant, simply take the whole curve with compact closure, using no artificial boundary, and choose \(z_0\) in the same way.

On \(K\) there is a boundary probability \(\pi\) satisfying the sub-mean inequalities at \(z_0\) simultaneously for continuous subharmonic tests on the open curve branches. Indeed every finite nonnegative sum satisfies the maximum principle with supremum on the stated boundary. An interior maximum forces constancy on the connected normalized component, and such a component cannot be compact in the open cover by the maximum principle for the target coordinates and finite fibers. For each finite list the vector of evaluations at \(z_0\) lies in the convex hull of the boundary vectors minus the closed nonnegative orthant, by separation with nonnegative coefficients. The finite-intersection property on probabilities gives the simultaneous measure. Use both signs of the harmonic function \(\log|Q_c|\). In the nonconstant case its integral is \(\log|Q_c(z_0)|<\log R\); thus a positive part of \(\pi\) belongs to actual contacts with \(|Q_c|\le R-\eta\) for some \(\eta>0\). In the constant case the entire probability belongs to actual contacts.

For a listed test \(D\) use \(\log(|D|^2+\epsilon)\) and decrease \(\epsilon\) to zero. The logarithmic lower bound at \(z_0\) excludes zeros with positive probability. This applies to \(f\) and the chosen defect. At \(f\ne0\) the common implicit graph identities after clearing the derivative denominators hold by analytic continuation on \(\mathcal X\), hence on the closure by continuity, proving the formal assertion. At any real limiting wall point with positive marking the physical first jet would have nonzero conormal. Such an approach of the zero set is excluded by the real-wall Taylor and circle argument of Proposition 269. The same proof works here because \(r_c\) tends to the positive real root, fixing the near-positive choice on each connected inner parallel core. With negative marking the two values at the real limit would be the entire defects, since the original physical values are zero there and the opposite values sum with them to the defects. This contradicts the retained nonvanishing. The selected contacts are therefore nonreal almost surely.

For any target \(P\) in the selected boundary set, apply the same inequality to \(\log(|Z-P|^2+\epsilon)\), a subharmonic function by the holomorphic vector of target differences. In the constant case and in the selected nonconstant case the observing point \(z_0\) has a positive distance in target coordinates from **all** physical boundary contacts in \(K\): its circle is strictly free. Hence \(\int\log |Z-P|\,d\pi\) is bounded below uniformly in such \(P\). Since the targets are bounded, restriction to the indicated positive contact part and normalization preserve a uniform lower bound. Integrating in \(P\) proves finite logarithmic energy and in particular absence of atoms. This establishes (1). For the ratio apply the equation \(G=g-\rho_0 f\) at any chosen initial point of value \(\rho_0\); a nonconstant holomorphic function on the initial chart is open by restriction to complex lines. This proves the last assertion.

The chosen curve can vary with the imposed test, and the artificial cutoff measure need not be a representing measure at \(x'\) after restriction. This result imposes one exact holomorphic equation together with arbitrarily many nonvanishing tests, not two independent extra equations.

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

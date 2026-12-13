# Proposition 269. A simultaneous contact measure on every interior-centered radial slice

## statement

Let \(A\) be any original body, with its two actual fields \(Y=(U_A,\overline{U_A})\) on the own fluid. Suppose \(x\) is on a regular real surface of common zeros in that fluid, with \(\nabla U_A(x)\ne0\). This includes regular points of any exposed rival patch outside \(\overline A\). Take **any** \(c\in A\) off the normal line to that surface at \(x\), and set
\[
 R=|x-c|,\quad r=\operatorname{dist}(c,\partial A),\quad
 H=(R^2-r^2)/(2r),\qquad Q_y(Z)=(Z-y)\cdot(Z-y).
\]
For \(Z=X+iV\) let \(\mathcal C_Z\) be the real circle centered at \(X\) of radius \(|V|\) in the plane perpendicular to \(V\), a singleton for \(V=0\).

There is a probability measure \(\pi\) on a compact set of limiting contacts, almost surely with the following properties.
* \(Q_c(Z)=R^2,\ 0<|V|\le H\). The plane of the circle passes through \(c\). The circle avoids \(A\), touches \(\partial A\) at least once and is tangent at every touch. For each touch \(y\) its Kelvin mate \(c+R^2(y-c)/|y-c|^2\) is on that very circle and is outside \(A\).
* The same continuation of both fields vanishes there, and there is a common formal regular zero graph to every order. One may require almost surely the nonvanishing of any countable list of holomorphic jet expressions nonzero at \(x\) and continuous on the slice closure described below.
* With the **same** measure for all tests, every continuous function \(g\) on that closure holomorphic on the open curve satisfies
\[
 g(x)=\int g(Z)\,d\pi,\qquad
 \log|g(x)|\le\int\log|g(Z)|\,d\pi\quad(g(x)\ne0).
\]
This includes every derivative of either field, and all functions of the source roots \(r_y^2=Q_y,\ y\in A\), holomorphic near their compact ranges, with the continuation fixed by \(r_c=R\). In particular
\[
        \int\log|Q_y(Z)|\,d\pi=\log |x-y|^2,\qquad y\in A .
\]
* For every real \(e\),
\[
 \int X\,d\pi=x,\quad \int V\,d\pi=0,\qquad
 \int |e\cdot(X-x)|^2\,d\pi=\int |e\cdot V|^2\,d\pi.
\]
The total second moment of \(X-x\) is at most \(H^2\). In direction \(e=(x-c)/R\) both strict inequalities \(e\cdot(X-x)>0\) and \(<0\) have positive probability. The same is true of the two signs of \(e\cdot V\).

This uses genuine free circles, with no assumption that the filled disks avoid the material, and allows arbitrary embedded topology and hidden common fluid. The compact-slice idea comes from reference 1754, Sections 1–2. There the filled disk and strict convexity provide positivity of the ruling and a unique support. Neither of those conclusions is included here.

## proof

**The slice and its marking.** Work on \(Q_c=R^2\) and let \(D\) be the connected open component containing \(x\) of the set where \(\mathcal C_Z\cap\overline A=\varnothing\). The slice is a smooth complex quadric. The real identities
\[
       (X-c)\cdot V=0,\qquad |X-c|^2=R^2+|V|^2
\]
show that the distance from \(c\) to the circle is \(\sqrt{R^2+|V|^2}-|V|\ge r\). Thus \(|V|\le H\), and the closure of \(D\) is compact. Its boundary in the quadric comprises contacts since an interior point of the circle-avoiding region has a connected neighborhood there. No limiting circle enters the open material, by continuity of the circles as compact sets. This proves the tangency assertion. In the circle plane write points relative to \(c\) as \(w\). The equation is \(|w|^2-2(X-c)\cdot w+R^2=0\), preserved by \(w\mapsto R^2 w/|w|^2\).

For each \(Z\in D\) take the continuous roots of \(Q_y(Z)\) on \(\overline A\) marked by \(r_c=R\). They exist by continuing the initial positive family along any path in \(D\): the functions are nonzero on this whole compact source set and vary continuously. Their uniqueness by connectedness removes monodromy on this slice. Locally they are holomorphic germs in the three target coordinates. For \(Z\in\overline D\) and any interior source point \(y\in A\), \(Q_y(Z)\ne0\). Follow a fixed compact path in the open material from \(c\) to \(y\), taking the continued root from \(R\); this determines the continuous limit at the boundary independently of the approaching sequence. In particular there is no need to select signs separately on pieces of a multiply touched boundary.

**All actual jets at the closure.** Extend the two smooth exterior fields across the wall to smooth functions on real space, unchanged on the own fluid. This can be done in normal coordinates by extending the normal Taylor jets on the inner collar, multiplying the \(j\)-th Taylor term by a cutoff equal to one near zero supported so close to zero that all its derivatives through order \(j-1\) are bounded by \(2^{-j}\) there for \(j\ge1\), then cutting off farther inside. Their Helmholtz residuals are smooth, supported in \(\overline A\) and flat at the wall. Thus on the real end each field equals its plane plus the corresponding signed fundamental solution convolved with a flat density (the negative residual), by whole-space radiation uniqueness. These formulas continue on \(D\) with the marking just fixed, agreeing with the genuine layers because they agree initially. A different smooth extension gives the same continued jets.

To justify all the limits, for \(V\ne0\) write the displacement of a source from \(X\) with signed component \(l\) along \(V\) and perpendicular length \(s\). Then
\[
 |Q_y|^2=(l^2+(s-|V|)^2)(l^2+(s+|V|)^2),\qquad
 |Q_y|\ge \operatorname{dist}(y,\mathcal C_Z)^2
       \ge\operatorname{dist}(y,\partial A)^2 \quad(y\in A).
\]
The same lower bound holds for real targets. For each fixed order, the derivatives of the kernel on this bounded target set cost at most a fixed inverse power of the wall distance, absorbed by flatness. Dominated convergence gives continuous limits of all holomorphic jets even at focal or multiple contacts.

At a real limit \(y_0\in\partial A\) these limits are the original physical jets, since the roots at every interior source tend to the positive real ones. We need also the first-order approximation along an arbitrary approach in \(D\). Write \(h=|Z-y_0|\). On the source collar of wall distance \(<C h^{1/2}\), the preceding domination with arbitrarily many powers gives \(O(h^M)\) for any fixed \(M\), including the Taylor jets at the base. On its complement the branch is the one near the positive real root. Indeed the inner parallel core of a smooth connected solid is connected for all sufficiently small collar widths: the collar can be pushed to that level leaving the rest fixed. It contains \(c\), and everywhere on it \(Q_y(Z)/|y_0-y|^2\) is uniformly close to one. The same comparison holds along the straight Taylor segment, with uniformly integrable second derivatives against the flat densities. Thus the remainders are \(O(h^2)\), uniformly also when the real base point varies along the wall. For real derivatives at the base, the differentiated flat-density integrals give the true jets by exterior approach and the same domination.

**The curve.** The regular real surface is analytic locally by the implicit function theorem applied to a real quadrature. Its complexification is a common zero surface by real analytic uniqueness. Intersection with \(Q_c=R^2\) is transverse at \(x\), giving a smooth complex curve germ containing a genuine real curve. Take the irreducible analytic component \(S\) of the simultaneous zero set on \(D\) through this germ. It is relatively closed, of complex dimension one by the germ, and cannot be compact by the maximum principle. Put \(K=\overline S,\ E=K\setminus S\subset\partial D\). Thus \(E\) is compact and nonempty. The field germs on \(D\) admit local ambient extensions, and all formal common-graph identities hold along \(S\) wherever a chosen first derivative \(f=\partial_e U_A\) is nonzero, for a fixed real \(e\) with \(f(x)\ne0\). In detail, the coefficients of the implicit graph of the first germ can be solved recursively by division by \(f\); substitution into the second gives at each order analytic jet polynomials after clearing powers of \(f\). They vanish on the original curve germ and hence on the entire irreducible curve. By continuity they vanish on \(K\). At a limit where \(f\ne0\), this is a formal regular common graph. This argument does not replace actual continuation by convergence of the formal graph.

A real point \(y_0\in E\) must have zero conormal. Otherwise take \(Z_j=X_j+iV_j\) on the curve tending to it. Let \(x_j\) be the nearest real boundary point to \(X_j\), and \(s_j\) its signed clearance, positive in the fluid. Real \(Z_j\) close enough are impossible by the regular Dirichlet Taylor expansion. For the rest, the uniform expansion above gives
\[
       0=q_+(x_j)(s_j+i\nu(x_j)\cdot V_j)
                            +O\big((|s_j|+|V_j|)^2\big).
\]
It follows that \(s_j=O(|V_j|^2)\) and \(\nu(x_j)\cdot V_j=O(|V_j|^2)\). The circle contains the point obtained from \(X_j\) by moving \(|V_j|\) opposite the normalized projection of \(\nu(x_j)\) onto \(V_j^\perp\). Its signed clearance is then \(s_j-(1+o(1))|V_j|+O(|V_j|^2)<0\), a contradiction. Thus \(f=0\) on the real part of \(E\).

**One measure for all tests.** Choose a small embedded closed analytic parameter disk in \(S\) centered at \(x\), parametrized by \(\zeta\), with real analytic arc on the real diameter. Let \(m\) denote the probability average on its parameter circle. For every continuous function on \(K\) subharmonic on local curve branches, its maximum on \(K\) is attained on \(E\), by the maximum principle on the local parametrizations and irreducibility. In particular this holds for nonnegative sums of functions \(\log(|g|^2+\delta)\), \(\delta>0\), with \(g\) as in the statement, and for these sums plus arbitrary real parts of such holomorphic functions. Here “nonnegative sums” refers to the coefficients.

There is a probability measure \(\pi\) on \(E\) dominating \(m\) on all these tests. For a finite list the vector of the averages belongs to the convex hull of the boundary value vectors minus the closed nonnegative orthant. Otherwise a separating real linear functional, necessarily with nonnegative coefficients, would contradict the maximum principle for the weighted sum. This convex difference is closed by compactness of the hull. Compactness of probability measures on \(E\) and the finite intersection property give one measure for all lists. Testing by both signs of the real and imaginary parts gives reproduction, and letting \(\delta\downarrow0\) in the logarithmic tests gives the claimed inequalities by monotone convergence from above and the sub-mean inequality on the disk. In particular \(\pi\{f=0\}=0\); the real limits have zero mass. Applying the log inequality also to \(1/Q_y\) proves equality for every interior \(y\). All specified jet and root tests are therefore simultaneous.

Finally the first and second holomorphic moments of \(e\cdot(Z-x)\) give the real moment identities. Include \(|e\cdot(Z-x)|^2\) in the subharmonic test family above. For \(e=(x-c)/R\), the linear function is nonconstant on the initial disk: along the real curve on the sphere its second derivative at zero is \(-|Z'(0)|^2/R<0\). Thus the second absolute moment is positive. Both centered real and imaginary parts have positive variance and mean zero, proving the strict signs. This concludes the proof.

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

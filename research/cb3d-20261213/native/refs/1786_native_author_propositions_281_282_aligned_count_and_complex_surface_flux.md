# Proposition 281. Complete containment does not remove the negative angular terms

## statement

For any finite number of real walls one can make the geometric countertest of Proposition 279 with strictly nested connected analytic walls, all enclosing the **whole** closed test ball, with arbitrarily large intervening real distances, and with zero ruling count for all these walls together on one open patch of frames and levels about the specified test. Each wall can be chosen strictly convex and arbitrarily close to round in any fixed finite smooth norm after scaling. The exterior complex divisor remains compact away from any small fixed ball about \(D\), in the circle sense of Proposition 279.

## proof

With \(F,D\) as in that proposition and \(e=(1,0,0)\), take any sufficiently large \(M>0\) and
\[
                         F_M=F-M Q_e .
\]
In the selected complex plane \(Q_e=(a-1)(b-1)\), so the restricted polynomial at \(a=1\) is unchanged. Also \(Q_e-Q_D\) is affine. Thus for each fixed \(M\), on its zeros
\(
 |Q_D|^2\le C_M(1+|Z|+|Q_D|)
\),
which is sufficient for the identical circle-distance bound of Proposition 279.

For the real geometry, on a ray from \(e\) one has, for \(r>0\),
\[
 \frac{F(e+r\eta)}{r^2}
    =r^2+c(\eta)r+b(\eta)+a(\eta)/r-1/(4r^2)
\]
with smooth bounded coefficients. The expression tends uniformly to minus infinity at zero and is strictly increasing to infinity on a fixed tail. Its level \(M\) is therefore crossed exactly once for large \(M\), with positive derivative, and the radius is strictly increasing in \(M\). The sublevel contains any prescribed real compact set for large \(M\). Substitution \(r=\sqrt M\,s\) in the level equation after division by \(M\) gives at \(M^{-1/2}=0\) the simple solution \(s=1\), with nonvanishing derivative 2. Thus the scaled real wall converges smoothly to the round sphere by the ordinary implicit function theorem. In particular it is strictly convex for large \(M\) (the second fundamental forms stay definite, and the spherical graph has a unique support in each direction by the local strict quadratic estimate and separation elsewhere). Taking increasingly large \(M\)'s gives the desired gaps. Their product polynomial has zero ordinary count above the specified test frame since every factor does. The quadratic coefficients stay nonzero there and the roots strictly inside on a common neighborhood for any finite list. Each real enclosing wall contributes at least one crossing in every radial direction, so the angular defect does not even have a universal finite bound for geometric families.

This variation concerns only the geometry and signed Stokes formula. It is not a deformation of physical scattering fields with a preserved plane or with unchanged individual exterior Dirichlet data.

# Proposition 282. A positive flux law on the genuine exterior of any smooth solid

## statement

Use the physical lifts from the real end of \(A\) along targets \(Z=X+iV\) whose real characteristic circles \(\mathcal C_Z\) miss \(\bar A\). Let \(\mathcal S\) be the part of the ambient common zero hypersurfaces of the two actual fields where \(\nabla U^+\ne0\), with no multiplicities. Thus \(\mathcal S\) is a complex surface, possibly disconnected. Fix a sufficiently small positive inner rolling radius \(\delta\) of \(A\), and set
\[
   s(Z)=\operatorname{dist}(\mathcal C_Z,\bar A),\qquad
                    u(Z)=-\log(1+s(Z)/\delta).
\]
There are canonical nonnegative measures on \(\mathcal S\), in the convention \(d^c f=-df\circ i\),
\[
    \mu=(dd^c u)^2,\qquad
             \mathcal J=du\wedge d^cu\wedge dd^c u ,
\]
defined by continuous local approximation by smooth plurisubharmonic functions. For every continuous \(\psi\ge0\) of compact support in \((-\infty,0)\),
\[
     \int_{\mathcal S} \psi(u)\,d\mathcal J
        \ \ge\ \int_{\mathcal S}\left(\int_{u}^0\psi(t)\,dt\right)d\mu .       \tag{1}
\]
In particular the left side on any approach to the true wall, using unit mass \(\psi\) with support tending to zero, has lower limit at least \(\mu(\mathcal S)\). The inequalities permit infinite values.

Here are two physical density formulas.
* On a regular real common zero patch \(B\) on this surface, at points with a unique smoothly nondegenerate nearest point \(y\) of \(\bar A\) and with \(\nu_A(y)\cdot \nu_B\ne0\), the part of \(\mu\) supported on the real patch equals
\[
                    2\pi\,\frac{|\nu_A(y)\cdot\nu_B|}{(\delta+s)^2}
                                              \,dS_B .                        \tag{2}
\]
* On a nonreal chart with a unique nondegenerate minimizing circle point \(p\) and nearest wall point \(y\), in the smooth normal region \(p=y+s\nu_A(y)\), put
\[
          Z=p+\lambda(\nu_A(y)+iv),\qquad v\in T_y\partial A,\quad |v|=1 .
\]
Use \(dS_s\) on the regular real parallel surface of these \(p\)'s and \(d\theta\) for tangent-circle angle. The flux measure there is the absolute pullback
\[
                  d\mathcal J=(\delta+s)^{-3}
                                  |ds\,dS_s\,d\theta|.                       \tag{3}
\]
At ties the full measure in (1) is used. It is not asserted to be given just by (3). No convexity, closedness of the rival patch or smoothness of an artificial analytic core is assumed.

## proof

**A generating potential.** For a sufficiently small \(\delta\) let
\(K_\delta=\{c\in A:\operatorname{dist}(c,\partial A)\ge\delta\}\).
The solid closure is the closed \(\delta\)-neighborhood of this compact set. Indeed a smooth compact embedded one-sided boundary has a uniform normal collar, by local invertibility at distance zero and compactness excluding nonlocal coincidences at distances tending to zero. In that collar follow the inner normal to depth \(\delta\); points deeper in the material already belong to the set. Closed balls of radius \(\delta\) at those centers lie in \(\bar A\). Consequently, on the circle-avoiding domain,
\[
 \delta+s=\min_{c\in K_\delta}\operatorname{dist}(c,\mathcal C_Z).
\]
For \(L(W)^2=|W|^2+2|\Re W\times\Im W|\), the largest and smallest distances from \(c\) to the circle are \(L(Z-c)\) and \(|Q_c|/L(Z-c)\). The identity follows by maximizing and minimizing the scalar product with the radius vector in the circle plane; the product formula also follows from the two-factor expression in Proposition 269. It holds for the real degeneration as well. Thus
\[
 u=\max_{\substack{c\in K_\delta\\ n,v\ {\rm real\ orthonormal}}}
              \log\left|\frac{\delta(n+iv)\cdot(Z-c)}{Q_c(Z)}\right| .       \tag{4}
\]
Here \(L(W)=\max |(n+iv)\cdot W|\), by choosing the oriented real plane of the two parts of \(W\) and using the projected length and area bounds. The use of a Lie norm is motivated by the calculation of Sigurdsson and Snæbjarnarson, paper_id and arXiv id 1810.01326v3, Section 7, and the plane description of local reference 1782, Section 1. We give the measure proof directly, in particular for a varying maximizing center.

Formula (4) is continuous and plurisubharmonic, meaning subharmonic on complex lines, by the sub-mean inequality for a maximizing member. It admits smooth plurisubharmonic approximations uniformly on every compact set: take increasingly accurate finite nets in (4), including enough vectors for a fixed center to span, and replace the maximum of the absolute values by the \(2j\)-norm with \(j\) large compared with the log of the net size. The logs of these norms are plurisubharmonic by the scalar product inequality or direct differentiation. This procedure works equally on the complex surface by restriction.

**Measure convention and inequality.** We give details to avoid regularity assumptions on the minimizing set. On a relatively compact complex surface coordinate chart, the positive forms \(dd^c u_j\) of any such approximations have uniformly bounded local trace masses, by integrating against a compact cutoff times the constant Euclidean positive form and integrating by parts. Likewise the positive measures \(dd^c u_j\wedge dd^c v_j\) for locally uniformly convergent smooth plurisubharmonic approximations have uniformly bounded masses on smaller compact sets. Indeed move \(dd^c\) from the first factor onto the cutoff, bounding the result by the local sup norm of \(u_j\) times the trace mass of the other factor. For a fixed smooth test, differences of products converge to zero by telescoping the factors, integrating by parts in the difference and using the same bound with its vanishing uniform norm. This proves existence, uniqueness and weak convergence of the mixed measures, also against continuous compactly supported tests by uniform mass bounds. In particular this defines \(\mu\). For \(\mathcal J\) use
\[
 du_j\wedge d^c u_j\wedge dd^c u_j
   =dd^c(Cu_j+u_j^2/2)\wedge dd^c u_j-(C+u_j)(dd^c u_j)^2 .
\]
Choose \(C\) so that the quadratic is convex increasing on the local range. This proves the asserted convergence and positivity, and all the definitions agree on overlaps.

For a compactly supported nonnegative plurisubharmonic weight \(\chi\) on the portion in use, the local integration identity required below is
\[
 \int \chi\,\psi(u)\,d\mathcal J
    =\int \chi\,H(u)\,d\mu+
                         \int P(u)\,dd^c\chi\wedge dd^c u,\qquad
 H(s_0)=\int_{s_0}^0\psi(t)\,dt,\quad
 P(s_0)=\int_{s_0}^0(t-s_0)\psi(t)\,dt.                            \tag{5}
\]
Only the product with \(P(u)\) needs compact support in the regular surface, and the weight is needed only on a neighborhood of this support and of the other integrands. In fact \(P'=-H,\ P''=\psi\); for smooth approximations apply the chain rule to \(dd^c P(u_j)\wedge dd^c u_j\) and move \(dd^c\) onto the weight. Passing to the limit uses the measure convergence just proved. We may take smooth \(\psi,\chi\) in this computation and approximate continuous \(\psi\) on a fixed compact subinterval, before exhaustion.

To justify exhaustion choose a fixed \(c_0\in A\), \(r_0=\operatorname{dist}(c_0,\partial A)\). The pluriharmonic function
\(L_0=\log(|Q_{c_0}|/r_0^2)\) is nonnegative. The distance product shows it tends uniformly to infinity as \(|Z|\to\infty\) in the circle-avoiding domain, since the smaller distance is at least \(r_0\) and the larger at least \(|Z-c_0|\). In particular this step needs no nonparallel restriction at infinity. Choose a constant complex derivative \(D=e\cdot\nabla U^+\) nonidentically zero on each component of \(\mathcal S\). There are at most countably many components by second countability, and a generic real \(e\) avoids the proper real subspace at a chosen point of each. For \(N>1\) choose a smooth convex nonincreasing \(\chi_0\) on the line equal to 0 on \([1,\infty)\), with \(\chi_0(0)=1\). On \(L_0<2N\) and \(s\) larger than half the minimum distance required by the support of \(P(u)\), take
\[
                \chi=\chi_0(L_0/N+\epsilon\log(C_N/|D|)).
\]
Use \(C_N\ge1\) bounding \(|D|\) on this range by compactness of the bounded targets separated from source circles with at most two marked lifts. The expression is zero near \(D=0\) and near \(L_0=2N\), and extends there by zero. It is plurisubharmonic wherever needed, since away from the truncations the argument is pluriharmonic. These cutoffs give compact support for the products: at an interior lift limit with \(D\ne0\) an arriving common graph is still a common graph by the implicit function theorem and identity on the connected local zero graph. The lift itself persists near an avoiding circle by nonvanishing of all material squared distances. A cutoff in the unused small \(s\) region can be inserted for integration by parts, since \(P(u)\) and its first two derivatives vanish there. All supports remain in a common compact set at each fixed \(N,\epsilon\) for sufficiently close approximations of \(u\).

In (5) the last term is nonnegative. On the left \(0\le\chi\le1\) on the required range. Let \(\epsilon\) decrease to zero and then \(N\) tend to infinity. For the right side, points with \(D=0\) can be handled without any pluripolar measure theorem. In the **real** three-parameter choice of \(e\), almost every \(e\) gives \(\mu\{D=0\}=0\) by Fubini on a countable compact exhaustion, since each point has nonzero complex gradient. Choose such an \(e\) from the outset. Fatou's lemma gives (1), and a second application gives the stated lower limit.

**Real density.** Use local holomorphic parametrization \(Z=Z(x+it)\) of the regular surface with \(x,t\in\mathbb R^2\), \(Z(x)\) a real parametrization of the zero wall. The analytic parametrization exists by the real quadrature and implicit graph argument of Proposition 269. Write \(n(x)=\nu_A(y(x))\) for the smooth nearest normal. With \(t=\epsilon\theta,\ |\theta|=1\), Taylor expansion of the signed distance at \(Z(x)\) gives
\[
 s(Z(x+it))=s(Z(x))-
             |\operatorname{proj}_{n(x)^\perp}dZ_x t|+O(\epsilon^2).
\]
Indeed the circle center differs from \(Z(x)\) by \(O(\epsilon^2)\) and its imaginary vector is \(dZ_x t+O(\epsilon^3)\). The minimum of the linear form of gradient \(n(x)\) on its radius circle contributes exactly the displayed first-order term. The map \(A_x=\operatorname{proj}_{n(x)^\perp}dZ_x\), viewed in orthonormal two-coordinates, is invertible by the normal condition. Thus after division by \(\epsilon\) the linear minimum has a nondegenerate minimizing angle uniformly on smaller charts. Smooth minimization gives the expansion with a smooth polar remainder up to \(\epsilon=0\), by differentiating in the minimizing angle on local frames of the circle plane. Consequently
\[
   u=u_0(x)+\kappa(x)|A_x t|+O(\epsilon^2),\qquad
                         \kappa=(\delta+s(Z(x)))^{-1}.
\]
The restriction of \(d^c u\) to the small tube \(|t|=\epsilon\) equals
\(-\kappa\,p(\theta)\cdot dx+O(\epsilon)\) with one derivative in its parameters, where
\(p=A_x^T A_x\theta/|A_x\theta|\).
Integration of \(d^c u\wedge dd^c u\) on this tube with outward boundary orientation gives in the limit \(2\pi\kappa^2|\det A_x|\,dx_1dx_2\). In detail the complex volume orientation is \(-dx_1dx_2dt_1dt_2\), so the oriented coefficient is \(\kappa^2\det(p,\partial_{\arg\theta}p)\). The curve \(p\) goes once positively around the ellipse \(A_x^T S^1\), whose twice-area is \(2\pi|\det A_x|\).

Here the boundary integral indeed computes the part of \(\mu\) on the real chart. Locally \(u\) is Lipschitz. Use ordinary smooth convolutions in complex chart coordinates, which preserve plurisubharmonicity locally by averaging translates, with uniformly bounded first derivatives and smooth convergence away from \(t=0\). Stokes' formula with a smooth test supported within the chart on \(|t|\le\epsilon\) has one error with the derivative of the test times \(d^c u_j\wedge dd^c u_j\). It is \(O(\epsilon)\) uniformly in sufficiently close convolutions: the trace mass of \(dd^c u_j\) there is \(O(\epsilon)\) by integrating once by parts with a tube cutoff of gradient \(O(\epsilon^{-1})\) on volume \(O(\epsilon^2)\). Pass to the limit with \(\epsilon\) fixed (the tube boundary is smooth for \(u\) and has zero measure for \(\mu\)), and then let \(\epsilon\) decrease to zero. Since \(|\det A_x|\,dx_1dx_2=|n(x)\cdot\nu_B|\,dS_B\), this proves (2).

**Ordinary nonreal flux.** At a simple minimizing point \(p\), \(Z-p\) is complex null. The material normal at \(y\) is perpendicular to the tangent of the circle, so it lies in the span of the two real parts of this null vector. Rotating and scaling the null frame gives exactly the parametrization in the statement. Differentiating \((Z-p)^2=0\) yields
\[
        (\nu_A+iv)\cdot dZ=ds+i v\cdot dp,\qquad d^cs=v\cdot dp .
\]
This is an ambient calculation before restriction to \(\mathcal S\). On \(s\)-levels \(\alpha=v\cdot dp\) is the ordinary unit cotangent form; in an orthonormal frame on the real parallel surface \(v=(\cos\theta,\sin\theta)\), so \(|\alpha\wedge d\alpha|=|dS_s\,d\theta|\). Substituting \(du=-ds/(\delta+s)\) into the smooth formula for \(\mathcal J\) proves (3). In particular the formula needs no root derivative division when the projection is critical.

The proof concerns the whole smooth part of the common hypersurface in the physical covering. At multiple or focal minimizers it retains the weak positive measures. It neither suppresses their possible mass nor concludes that the flux has multiplicity at most one.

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

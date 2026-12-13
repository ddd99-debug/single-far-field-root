# Proposition 255. A closed alternative on the full paired comparison space

## statement

Use the nested or crossing geometry of Proposition 253 and the projections of Proposition 252. At the fixed \(k,d\) write
\[
 M h=(R((\theta_\ell-d_\ell)h))_{1\le\ell\le3},\qquad b_0=PR\delta_d .
\]
Take all smooth angular densities supported in any fixed open aperture. In the closed linear span of their triples
\[
                  (M h,\ \gamma Rh,\ PR h)\in X^3\times Y\times Z
\]
the subspace with first entry zero is precisely
\[
                    \mathbb C(0,\gamma R\delta_d,b_0).          \tag{1}
\]
In particular with the second entry also required zero it is nontrivial exactly at a prescribed pure match, and then has dimension one. In the absence of that match there is a constant \(K\) such that
\[
           \|H_h\|_{H^1(C)}+\|Rh\|_X
                 \le K(\|Mh\|_{X^3}+\|\gamma Rh\|_Y).           \tag{2}
\]
At a match (2) fails for any aperture. Equivalently, define the true room adjoint using the ordinary Hilbert adjoint of the compact map \(R:L^2(S^2)\to X\). At a match there are three bounded linear operators \(B_\ell:Y\to X\) satisfying
\[
       R^*\gamma^* y=\sum_{\ell=1}^3(\theta_\ell-d_\ell) R^* B_\ell y
                      \qquad(y\in Y).
                                                               \tag{3}
\]
Conversely (3) implies the prescribed match. This is a bounded simultaneous division within the true paired source spaces.

## proof

For any entire incident the map from \(H|_C\) in \(H^1(C)\) to the two \(R\) classes is bounded. Indeed take the trace on each own wall from the material side, then the bounded outgoing lift of its negative. On \(W_j=G_j\cap C\) this bounds the total in \(H^1\). To see the quotient bound directly, extend \(H|_C\) in \(H^1\) across the Lipschitz boundary. Its sum with that scattered lift, cut off as before, gives the correct class since the difference vanishes in \(C\) and is in \(H^1_0(E)\) after zero extension. Also \(R\delta_d\ne0\) by the nonempty open difference on at least one side and connectedness of the own fluid.

By Proposition 254 and this bound, for some \(c_h\) there holds
\[
         \|H_h-c_hp\|_{H^1(C)}+\|Rh-c_h R\delta_d\|_X
                                \le K\|Mh\| .
\]
The vector \((\gamma R\delta_d,b_0)\) is nonzero, since zero trace would give \(R\delta_d\in Z\). Thus convergence of the last two entries with \(Mh\to0\) forces \(c_h\) to converge and proves one inclusion in (1). Conversely the vector-valued angular kernels are real analytic. Any functional annihilating the aperture columns annihilates them on the sphere and in particular at \(d\), which proves (1). If \(\gamma R\delta_d\ne0\), the displayed bound controls \(|c_h|\) by \(K(\|\gamma Rh\|+\|Mh\|)\) giving (2). At a match use (1) to contradict (2).

Finally at a match the same bound gives \(\|\gamma Rh\|\le K\|Mh\|\) on the full sphere, so \(Mh\mapsto\gamma Rh\) is well defined and bounded on its range. Extend continuously to its closure and by zero on the orthogonal complement. Taking the adjoint gives (3). Conversely both sides of (3) have smooth angular representatives. Evaluation at \(d\) proves \(\gamma R\delta_d=0\). The last equivalence of Proposition 252 gives the result.

Without the coupled first entry, Proposition 252 permits *every* \(b\in Z\) with trace tending to zero. The estimate proves why an independently programmable room does not suffice. It does not determine whether the line in (1) can lie at zero trace for any distinct pair.

# Proposition 256. An angular annulus estimate for every common hypersurface at complex infinity

## statement

Use one actual complete wall \(\Gamma\) with its conormal \(q\), the prescribed unit plane, and both signed integral expressions of local source 45,
\[
 U^\pm(z)=e^{\pm ikd\cdot z}-
    \int_\Gamma q_\pm(y)\frac{e^{\pm ikr_y}}{4\pi r_y}\,dS_y,\qquad
 q_+=q,\quad q_-=\bar q,\quad r_y^2=(z-y)^2.
\]
Here \(v^2=v\cdot v\) is bilinear. At every point considered all squared distances are nonzero, with a common continuous choice of roots over \(\Gamma\). Allow either lift at each point independently. Suppose that at \(z_j\), \(|z_j|=R_j\to\infty\), the two holomorphic germs have a common nonunit divisor. Then
\[
        |z_j^2|=O(R_j),\qquad |d\cdot\Im z_j|=O(\sqrt{R_j}).
\]
For every converging subsequence \(z_j/R_j\to w,\ z_j^2/(2R_j)\to t\),
\[
            w^2=0,\quad |w|=1,\quad
            t\in\operatorname{conv}\{w\cdot y:y\in\Gamma\}.      \tag{1}
\]
There is no fixed characteristic plane and no exception at \(d\cdot w=0\). This is a hypersurface conclusion, not a bound of this strength for isolated simultaneous roots. Compare the fixed nonhorizontal plane result 72-U5AR4 in native memory, and the complete radial plane arguments of Propositions 224–225.

## proof

Fix a real center \(c\). Translate coordinates by it and divide the two fields by their respective plane factors at \(c\). Put \(Y=y-c\) and \(z_j-c=r_j n_j,\ n_j^2=1\) when \((z_j-c)^2\ne0\). Let \(N=|n_j|\) using the ordinary Hermitian norm. We prove that along any subsequence on which \(|r_j|\to\infty\), \(N\to\infty\), and \(n_j/N\to m\),
\[
                   \limsup |r_j|/N\ \le\ 2\max_\Gamma |m\cdot Y|.             \tag{2}
\]
When \(N\) is bounded, escape with \(|r_j|\to\infty\) is impossible. Indeed at such points \(r_y=\pm(r_j+O(1))\) with a uniform sign by connectedness. The product of the two integral bounds is \(O(|r_j|^{-2})\) whereas the plane product is one.

Suppose (2) fails. Choose \(B>2\max|m\cdot Y|\) and \(\delta>0\) so that \(|r_j|>(1+\delta)BN\) along a subsequence. Throughout the following disk of angular vectors \(n(\zeta)\) we arrange
\[
 |n|\le K N,\quad 2\max|n\cdot Y|<(B-\epsilon)N,\quad
 d\cdot n-1=A\zeta,\quad |\zeta|\le 1+\eta,\quad 0<\eta<\delta,               \tag{3}
\]
with \(n_j\) attained in the unit disk, \(\sqrt N\le |A|\le 2N\) for large \(j\). Choose the sign of \(r_j,n_j\) so the given lift agrees with
\[
 r_y=r(1-2n\cdot Y/r+Y^2/r^2)^{1/2}
\]
at \((r_j,n_j)\) using the root near one. This is possible by the strict margin at \(n_j\), and changing sign leaves (2) unchanged, taking a further subsequence if necessary. The formula is then holomorphic on the whole disk for \(|r|\ge BN\), with a neighborhood margin. There \(|r_y|\asymp |r|\) and \(|r_y-r|\le K N\).

For (3) take \(d=e_3\) and write \(u=n_1+i n_2,\ v=n_1-i n_2,\ l=n_3\), with \(uv=1-l^2\). Interchange \(u,v\) so \(|u_j|\ge |v_j|\). Then \(|u_j|\gtrsim N\), since \(|l_j|^2\le1+|u_j|^2\). If \(|l_j-1|\ge\sqrt N\), put \(A=l_j-1\) and take
\[
       u=\zeta u_j,\qquad v=-(2+A\zeta)A/u_j,\qquad l=1+A\zeta .
\]
This is \(n(\zeta)=\zeta n_j+O(1)\) uniformly on the disk. Choose \(\eta\) sufficiently small for the margin. If \(|l_j-1|<\sqrt N\), take \(u=u_j,\ l=1+\sqrt N\zeta,\ v=(1-l^2)/u_j\). This gives \(n=n_j+O(\sqrt N)\) there. Thus (3) holds also in this case.

At every simultaneous root on this radial cylinder, removing the two factors \(e^{\pm ikr}\) gives
\[
                    |\Im g|\le K_0 N,\qquad |r|\le e^{K_0 N},
                    \qquad g=r A\zeta .                                      \tag{4}
\]
Indeed \(k|\Im g|+\log |r|\le K N\) by the individual bounds and the two opposite signs. A fiber over fixed \(\zeta\) therefore contains no whole radial component. The common divisor at the marked point restricts to a common curve there. Its local defining function cannot pull back identically to zero on an open disk times a radial neighborhood, by the same bound and radial continuation. Use the union of the one-dimensional components of the simultaneous zero set on this cylinder. It is locally closed as an analytic set, including through branch points, and the point belongs to it.

Write \(L=1+\eta,\ a=\exp(-(K_0+3)N)\), and \(D=(2K_0+2)N\). On every such curve above \(a\le|\zeta|\le L,\ |r|\ge BN\), compare the two harmonic functions
\[
  2\Re\exp\big((LBN|A|\pm g)/D\big)
       \quad\text{with}\quad \frac{\log(L/|\zeta|)}{\log(L/a)} .
\]
The first functions are positive by (4), at least one in value **each** on \(|r|=BN\) and on \(|\zeta|=a\) by (4) and \(|A|\le2N\). At the outer circle the comparator is zero. Both differences are nonnegative by the minimum principle, applied on the local curve normalizations. More explicitly a negative minimum is attained by compactness using (4) and the neighborhood margin. Constancy would propagate on a branch until a boundary is reached, since a nonconstant coordinate cannot have compact boundaryless image there.

At \(|\zeta|=1\) the comparator is bounded below by \(c_1/N\). Hence
\[
  |\Re g|\le LBN|A|+O(N\log N),\qquad
  |r|\le LBN+O(N\log N/|A|)=LBN+o(N).
\]
By the maximum modulus principle applied to \(r\), the last bound holds throughout the curve over the unit disk in \(|r|\ge BN\). The only other boundary is \(|r|=BN\), and an interior constant-radius branch projects openly to the base and must reach the boundary. This contradicts the marked root and proves (2).

If \(|z_j^2|/R_j\) were unbounded, use \(c=0\) along a subsequence with this ratio tending to infinity. The ratio is \(|r_j|/N\), contradicting (2) or the bounded angular case. Thus \(|z_j^2|\le K R_j\). Now all \(|r_y|=O(\sqrt{R_j})\) and \(\int_\Gamma |r_y|^{-1}dS\le K R_j^{-1/2}\). For the latter estimate, pass to a limiting normalized null vector \(w\). Its real and imaginary parts are nonzero independent vectors, so one real component of \((z_j-y)^2/R_j\) has a wall coordinate derivative bounded away from zero on each of finitely many small charts. Integration of the inverse square root of its absolute value proves the bound as in source 45. The larger incident modulus gives the stated bound on \(d\cdot\Im z_j\).

Finally for every fixed \(c\) with \(t-w\cdot c\ne0\), both radial and angular moduli diverge and the left side of (2) tends to \(2|t-w\cdot c|\). The angular limit is \(w\) times a unit scalar after extraction. Thus
\[
            |t-w\cdot c|\le\max_{\Gamma}|w\cdot y-w\cdot c|.
\]
This also holds trivially when the left side is zero. The complex numbers \(w\cdot c\) cover the plane. Intersecting these closed disks gives the convex hull, since a strictly separating line gives a separating disk with center sufficiently far along its inward normal. This proves (1).

# Proposition 257. Propagation of the exclusion along real lines avoiding the wall

## statement

Use the common hypersurface germs and limits of Proposition 256. The limit defines the oriented real line
\[
           \ell(w,t)=\{y\in\mathbb R^3:w\cdot y=t\}
\]
with direction \(\Re w\times\Im w\). Simultaneous complex rescaling of \(w,t\) leaves this oriented line unchanged. Then
\[
                  t\in\widehat{\{w\cdot y:y\in\Gamma\}},
\]
where the hat fills bounded complementary components of the planar projection. If the line misses \(\Gamma\), all wall loops have even winding about it. Moreover, if the line is not parallel to \(d\), it cannot be moved continuously through lines avoiding \(\Gamma\) to any line missing the convex hull of the solid. The moving line is allowed to change its direction. The filled projection conclusion includes lines parallel to \(d\). The assertion applies to each available actual source representation separately.

More precisely, on each connected component of the open space of oriented wall-avoiding lines not parallel to \(d\) there is a dichotomy. Either there is a locally uniform upper bound on the sizes of common hypersurface points tending to those lines in the coordinates below, or **every fixed line parameter** in every such chart carries infinitely many common hypersurface points tending to infinity in its own radial fiber. The second possibility cannot hold on the component accessible from outside the convex hull.

## proof

The space of oriented lines has local complex coordinates from the projective null conic. Choose a fixed null \(b\) with \(b\cdot w\ne0\), write \(w(u)\) for a local holomorphic parametrization of null vectors normalized by \(b\cdot w(u)=1\), and use \(a\) for the offset after this normalization. Indeed the normalized complex null vector records an oriented real direction, since its real and imaginary parts are orthogonal and of the same length. Conversely an oriented orthonormal frame in the perpendicular plane gives such a vector up to complex scaling. In spatial coordinates put
\[
           z=s w(u)+a b,\qquad s=b\cdot z,\qquad a=z^2/(2s).
\]
For \(s\ne0\) this gives a holomorphic chart, since \((z-ab)/s\) is normalized and null. On changing charts while \(|s|\to\infty\) and \((u,a)\) converge, the limiting line changes only by renormalization, as follows from the last formulas. Thus absence of sequences escaping to a given line is intrinsic and is equivalent to a local bound at that parameter.

On an avoiding chart \(a-w(u)\cdot y\ne0\) everywhere on \(\Gamma\). At large \(s\),
\[
      (z-y)^2=2s(a-w(u)\cdot y)+(ab-y)^2.                          \tag{1}
\]
If a lifted sequence exists, the winding of the leading factor on every wall loop must be even by uniform comparison. This is the parity argument in 72-U5AR5. Conversely when these windings are even there is a continuous square root of that factor on the wall, by path lifting. It varies holomorphically in \((u,a)\) on a sufficiently small polydisk by uniform separation. The lift condition is locally constant. Use \(s=\tau^2\) to carry both choices simultaneously in the region \(|\tau|>T\). Formula (1) gives the chosen root of \(2(a-w\cdot y)\) times \(\tau\) times the square root near one of the correction factor. The two physical fields are holomorphic there. For a parameter with no lift there are no such escaping points.

**A local alternative.** First restrict to \(d\cdot w(u)\ne0\). On a sufficiently small parameter polydisk \(P\) with compact closure in this chart the source terms at \(|\tau|>T\) have modulus at most \(K e^{K|\tau|}/|\tau|\). At a common zero,
\[
              |\Im((d\cdot w(u))\tau^2)|\le K(1+|\tau|).           \tag{2}
\]
No entire radial fiber of the first field can vanish, since at suitable arguments of \(\tau\) its incident factor grows as the exponential of a positive multiple of \(|\tau|^2\). Choose a circle \(|\tau|=T_1>T\) free of first-field zeros over the center parameter and shrink \(P\) so it stays free over \(\bar P\). For each parameter, the number of first-field zeros with \(T_1<|\tau|<R\), counted with multiplicity, is \(O(1+R^2)\) uniformly. To see this, the circular mean of the logarithm of the modulus is convex piecewise affine in log radius on each finite annulus, with upward slope jumps equal to the zero multiplicities by the argument principle. The mean and initial slope at \(T_1\) are uniformly bounded, and the mean at \(2R\) is bounded above by \(K(1+R^2)\) by the growth estimate including the plane. This proves the count.

Take the reduced union of the common hypersurface components, ignoring components of smaller dimension. It is locally an analytic divisor and has locally finite branched projection in any compact radial subannulus whose bounding circles avoid the fiber in question, by Weierstrass preparation. Count fiber points with the multiplicities of this projection, bounded by the above first-field count. For every integer \(p\ge3\) the sums
\[
                 S_p(u,a)=\sum_{|\tau_j|>T_1} \tau_j^{-p}
\]
are holomorphic on \(P\). We give the tail justification. The preceding count gives locally uniform absolute tails for all exponents \(>2\), so these sums are continuous by finite projections on compact annuli. Put \(v=1/\tau\). For a bounded holomorphic multiplier \(h\) on a smaller base polydisk, \(2<p'<p\) and \(\epsilon>0\), the function \(\Re(h v^p)+\epsilon |v|^{p'}\) is plurisubharmonic and positive at sufficiently small nonzero \(|v|\). Subtract a small positive constant, and inside a fixed small circle there replace the result by its maximum with zero, choosing the constant small enough that the two formulas agree near that circle. This cutoff vanishes near zero. Its fiber sum is locally a finite sum of subharmonic traces on every complex base disk. Indeed the roots over a disk are locally holomorphic away from branch values, with continuous symmetric sums across them. Persistent multiple roots on a disk are counted with their multiplicities by factoring the restricted monic polynomial there. Pass to the limit as the constant decreases to zero, by the absolute tails, and then as \(\epsilon\) decreases to zero. Both signs give harmonicity of the real part of \(h S_p\) on every coordinate disk. Using also \(ih\) and taking the multipliers 1 and the disk coordinate gives holomorphy by \(\Delta(z S_p)=4\partial_{\bar z} S_p\) on such disks. This is the reciprocal-tail technique of Proposition 225 with only a local count.

If in any nonempty open subpolydisk the radial sizes are uniformly bounded, the number of roots there is bounded by a fixed \(m\). All minors of size \(m+1\) of the infinite Hankel matrix
\[
                         (S_{3+i+j})_{i,j\ge0}
\]
vanish there and hence on \(P\). At every parameter the generating function \(\sum_{j\ge0} S_{3+j} z^j\) is rational with at most \(m\) distinct poles, since linear dependence of the first \(m+1\) columns gives a constant-coefficient recurrence at that parameter (including the identically zero case). But its meromorphic continuation is
\[
                   \sum_\ell\frac{\tau_\ell^{-3}}{1-z/\tau_\ell}.
\]
The tails converge normally on compact subsets after removing the finite nearby poles. Every distinct radial point gives a pole because its repetitions all have the same nonzero residue. Thus every fiber has only finitely many points there.

Finiteness at even one parameter implies a uniform bound in a neighborhood of it. Choose a new, still larger, zero-free initial circle as above, beyond all common hypersurface points of that fiber. By (2) every term in
\[
                         (d\cdot w)^{-2} S_4
\]
with this new cutoff has strictly positive real part, since \((d\cdot w)\tau^2\) is within \(O(|\tau|)\) of the real axis and has modulus at least \(c|\tau|^2\). The sum vanishes at the chosen parameter, so the harmonic minimum principle makes it zero throughout a smaller polydisk. Hence there are no such high points there. In combination with the Hankel argument the local bound property is both open and closed on the stated line space. Its failure forces infinitely many points even over each fixed parameter. If the line misses the convex hull, strict separation in the transverse projection and Proposition 256 give the local bound.

A path in the wall-avoiding space whose endpoints are nonparallel to \(d\) may be perturbed to avoid the two parallel directions. In local direction and offset coordinates these directions cut out smooth sets of real codimension two. Subdivide the path in finitely many small coordinate balls within the open space, perturb the intermediate vertices and connect by polygonal segments missing those sets. An endpoint outside the convex hull may itself first be moved slightly there. This proves the path assertion. At fixed direction every point of the unbounded complementary component of the projected wall can be joined in that component to a point outside the projected convex hull. This proves the filled projection bound when \(d\cdot w\ne0\).

**The two remaining directions.** Suppose \(d\cdot w(u_0)=0\) and the limiting offset \(a_0\) lies in the unbounded complementary component. Connect \(a_0\) by a compact path of offsets avoiding the projected wall to an offset strictly outside the projected convex hull. Take a small connected bounded neighborhood of that path with compact closure still avoiding the projected wall. A small closed disk of directions about \(u_0\) works for the whole closure, by compactness. Its boundary has no parallel directions, and the terminal offset remains outside the projected convex hull throughout the disk. The bound already proved is uniform over this direction boundary times the compact offset closure. Proposition 256 gives a uniform bound over the full disk at the terminal offset.

Fix any sufficiently large complex \(s\). The common hypersurface set above this \(s\), allowing both lifts, is analytic locally in the direction and offset coordinates, closed relative to the chart. It avoids the direction boundary and the terminal offset. If nonempty, its projection onto the connected offset neighborhood is closed by compactness and is open as well. Indeed restriction of a local defining equation of a hypersurface to this \(s\)-slice gives at least a curve at every point. A full local direction fiber would propagate to the direction boundary, impossible. Thus an isolated direction root at fixed offset persists over nearby offsets by the argument principle. Local lift choices cause no loss, since both are included and (1) has no collision throughout. This contradicts absence at the terminal offset. Consequently the bound extends to \(u_0,a_0\), finishing the proof.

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

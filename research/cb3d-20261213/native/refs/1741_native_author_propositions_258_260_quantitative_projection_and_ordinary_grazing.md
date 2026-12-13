# Proposition 258. Quantitative approach to the projected convex hull

## statement

Use the literal common hypersurface points of Proposition 256. Write
\[
 z=s w+a b,\qquad w=n+i v,\quad |n|=|v|=1,\ n\cdot v=0,\quad
 b=\bar w/2 .
\]
At large \(|z|\) choose the coefficient \(s\) of larger null contribution, so \(|s|\asymp |z|\), and rotate the normal frame so \(a\) is horizontally separated from the projection of \(\Gamma\) when it lies outside the convex hull. More precisely put
\[
 \delta=\operatorname{dist}(a,\operatorname{conv}(w\cdot\Gamma)),\qquad
 \alpha=d\cdot w.
\]
Then, uniformly,
\[
               |s|\,\delta\,\max(\delta,|\alpha|)\le K .             \tag{1}
\]
No geometric nondegeneracy of the exposed support is required. In particular \(\delta=O(|z|^{-1/2})\) and it is \(O(|z|^{-1})\) away from the parallel line directions. This measures the projected line, not the distance between two real walls.

## proof

Take the oriented plane of \(\Re z,\Im z\) and its two normalized null generators, choosing the larger coefficient for \(s\). Proposition 256 implies the plane is well defined at large \(|z|\), \(|a|=|z^2/(2s)|\) is bounded, and any positive \(\delta\) tends to zero uniformly. Rotate \(w\) by a unit complex scalar, changing \(b,s,a\) accordingly. For \(\delta>0\) arrange
\[
                   \Re(a-w\cdot y)\ge\delta\qquad(y\in\Gamma).
\]
Let \(e=n\times v\). Use nearby holomorphic directions \(w(u)=w+u e-u^2 b/2\), still null with \(b\cdot w(u)=1\), and write \(\alpha(u)=d\cdot w(u)\). As in Proposition 257 these give full spatial coordinates with an offset and a nonzero radial coefficient. The following argument uses only charts with \(u\) uniformly small. The qualitative local bounds of Proposition 257 in the unbounded projection component are uniform over compact sets of such frames and parameters with \(|\alpha(u)|\) bounded below. This follows by subsequence extraction in Proposition 256 and the intrinsic chart change in Proposition 257.

**A disk estimate.** Vary \(u\) and the offset \(a'\) holomorphically in a scalar parameter on a disk. Suppose for a scale \(0<h\le1\) we have
\[
   \Re(a'-w(u)\cdot y)\ge c h,\qquad
   c h\le |\alpha(u)|\le K_1,\qquad |a'|\le K_1.
\]
All constants in this proof can depend on the fixed positive \(c\) and upper bounds. For \(|s|>K_2/h\), with \(K_2\) sufficiently large,
\[
        (s w(u)+a'b-y)^2=2s(a'-w(u)\cdot y)+(a'b-y)^2 .
\]
The correction is smaller than half the leading modulus. All roots have size between \(c_2\sqrt{h|s|}\) and \(K_3\sqrt{|s|}\). At any simultaneous zero this gives
\[
                  |\Im(\alpha(u)s)|\le K_4\sqrt{|s|},
\]
by the larger of the two incident moduli. Set \(m=|\alpha(u)s|^{1/2}\). When \(m\) exceeds \(D/\sqrt h\), for large fixed \(D\), the point is in the above radial region. One can choose the unique member \(g\) of the four rotations by powers of \(i\) of \(\sqrt{\alpha(u)s}\) in the sector \(|\arg g|<\pi/4\). Indeed the preceding bound gives \(|\Im(g^2)|\le K_4 m/\sqrt{ch}\). Thus \(|\Im g|\le K_5/\sqrt h\), and \(0\le m-\Re g\le K_5/\sqrt h\) after increasing \(K_5\). This choice is locally holomorphic along all these high branches.

Over the disk consider just points of the ambient common hypersurface locus, taking either lift. Above the threshold \(m>D/\sqrt h\) these points are locally bounded in \(s\) over the base by Proposition 257. Fibers in \(s\) are discrete there, since at fixed parameters one incident sign dominates the layers along a ray at infinity, and radial continuation is available throughout the outer annulus on the square-root cover. Locally the selected points therefore form finite multigraphs over the parameter disk, away from the cutoff. This follows by restricting local defining equations for the common hypersurfaces and applying Weierstrass preparation. They cannot restrict identically on a radial fiber. A local branch is counted only where it belongs to an ambient hypersurface.

For a large fixed \(L>2K_5+1\) let \(v_0\) be the minimum of 1 and all the values
\[
                2\Re\exp\big((D-\sqrt h\,g)/L\big)
\]
over those points. The minimum is positive and superharmonic. On local branches these functions are positive harmonic, above one at the cutoff, and finite minima satisfy the supermean inequality. At ramification points one can average the harmonic values over the local branches issuing from a minimizing point, or use their local parametrizations. Local boundedness in \(s\) ensures no missing endpoint at infinity. Writing \(M\) for the maximum of \(m\) above threshold, zero for the empty family, we have
\[
                  \big|\,M+(L/\sqrt h)\log v_0\,\big|\le K_6/\sqrt h .       \tag{2}
\]
Here use the bounded cosine loss and the comparison with \(\Re g\). By the disk mean inequality, given a starting parameter and a target subdisk occupying a fixed positive fraction of an available disk centered at the start, some point of the subdisk satisfies \(v_0\le K_7 v_0(\mathrm{start})\). Thus the starting maximum is at most the maximum there plus \(K_8/\sqrt h\). The constants are independent of scale.

**A simultaneous turn and shift.** First assume \(|\alpha|\ge c_0\delta\) for a fixed small \(c_0>0\). Starting at \(u=0,\ a'=a\), take the analytic path
\[
                       a'=a+t,\qquad u=\epsilon\lambda t
\]
for real \(0\le t\le1/2\) and complex disks about that interval. Here \(|\lambda|=1\) is chosen to make \((d\cdot e)\lambda\) a nonnegative real multiple of \(\alpha\), with arbitrary choice if \(d\cdot e=0\). Choose \(\epsilon>0\) small in terms of the source bound. On this interval the clearance is at least \(\delta+t/2\). Also \(|\alpha(u)|\ge c_3(\delta+t)\). Indeed when \(|\alpha|\le1/2\), \(|d\cdot e|\ge\sqrt3/2\) and the quadratic correction is \(O(\epsilon^2 t^2)\). Otherwise the initial value stays bounded below. Both lower bounds persist, with decreased constants, on disks \(|t-t_0|\le c_4(\delta+t_0)\) about real points \(t_0\) of the interval for a sufficiently small fixed \(c_4\).

Use real centers \(t_0=0,\ t_{j+1}=t_j+\eta(\delta+t_j)\) with \(0<\eta<c_4/10\), stopping when \(t_j\ge1/4\). At each step the actual parameter can lie in the disk of radius \(\eta(\delta+t_j)/10\) about the real center. A disk centered there of radius \(c_4(\delta+t_j)/2\) contains the next such disk with fixed positive area fraction. Apply (2) successively, choosing the next actual parameter by the mean inequality. A maximum excluded by the next cutoff costs at most \(D/\sqrt{\delta+t_{j+1}}\), which can be added to the estimate. At the last step the maximum is uniformly bounded by Proposition 257, since the limiting lines are separated from the convex hull with \(|\alpha(u)|\) bounded below. Summing the geometric series in \((\delta+t_j)^{-1/2}\) gives \(m\le K_9/\sqrt\delta\) at the original point. This proves (1) in this range with a constant depending on \(c_0\). The argument holds unchanged at a nearby starting \(u_*\) in place of 0: in the small-\(\alpha\) case align the linear term \(\alpha'(u_*)\lambda\) and use \(|\alpha'(u_*)|\ge1/2\).

**Near parallelism.** If \(|\alpha|<c_0\delta\), take a disk \(|u|\le\epsilon_1\delta\) with small fixed \(\epsilon_1\) so the clearance at offset \(a+t\) is at least \(\delta/2+t\) for \(0\le t\le1/2\). On its boundary \(|\alpha(u)|\ge c_5\delta\) by the derivative estimate and choice \(c_0\ll\epsilon_1\). The preceding argument starting there gives \(|s|\le K_{10}/\delta^2\) uniformly along the offset interval on the direction boundary. To apply it, one may use \(h\) initially \(\delta/2\) throughout, independently of \(t\), and allow a larger fixed bound for the offsets. At the terminal offset \(a+1/2\) there is a uniform bound on the full direction disk by Proposition 256. For a fixed larger \(|s|\), the directions admitting a common hypersurface point over the offset interval cannot appear or disappear there. The squared distances never vanish, the direction boundary is free of such points, and the projection in the fixed \(s\) slice is both closed and open as in the last paragraph of Proposition 257. Thus no such point exists at the initial offset. This proves \(|s|\delta^2\le K_{10}\), increasing the constant if needed.

# Proposition 259. Two opposite quadratic exponentials cannot follow a family of polynomials in one small variable

## statement

Fix \(k>0\), a sign \(\sigma=\pm1\), and constants \(C,c>0\). Suppose \(R\to\infty\) along a sequence. For each \(R\), let \(A_\pm(\tau,a)\) be holomorphic for \(|\tau-3R/2|<3R/4\) and \(a\) in an open angular sector at zero of fixed radius. Assume smooth one-sided jets in \(a\) up to zero, holomorphic in \(\tau\), with
\[
                  |\partial_a^j A_\pm|\le C_j e^{B R}
\]
there for each fixed \(j\), with \(B\) independent of \(j,R\) and the \(C_j\) independent of \(R\). Then there cannot be continuous paths in
\[
      R\le\Re\tau\le 2R,\quad |\Im\tau|\le C,\quad
      |a|\le e^{-cR}
\]
joining the two vertical sides, staying in the indicated sectors including their vertex, and satisfying both
\[
                     A_\pm(\tau,a)=e^{\pm i k\sigma\tau^2}.          \tag{1}
\]
The functions and the sectors may change along the sequence. No nonvanishing assumption on the Taylor coefficients is made.

## proof

Choose a fixed \(J\) with \(cJ>B+5kC+2\). Replace each function by its Taylor polynomial through degree \(J-1\) in \(a\) plus \(a^J\), denoting the resulting monic polynomials by \(P,Q\). Along a proposed path their errors are at most \(K_J e^{(B-cJ)R}\), by integration on the segment from zero. Both exponentials have moduli between \(e^{-4kCR}\) and \(e^{4kCR}\), so these errors are relatively \(o(1)\).

Form
\[
      T_\tau(X,Y)=\operatorname{Res}_a(P(\tau,a)-X,Q(\tau,a)-Y)
                       =\sum_{i,j} t_{ij}(\tau)X^i Y^j .
\]
The degrees are uniformly bounded. The coefficients are holomorphic and bounded by \(e^{K R}\) for some fixed \(K\) by the finite determinant. The pure powers \(X^J\) and \(Y^J\) have coefficients of modulus one: take the product over the roots of either monic polynomial of the value of the other. In particular both variables are retained. At every fixed \(\tau\) the zero set is exactly the image of \(a\mapsto(P,Q)\), since both polynomials remain monic after subtracting constants.

We need a uniform slow variation fact. Given any fixed \(K'>0\), there is an \(x_R\in[1.48R,1.52R]\) such that in
\[
             |\Re\tau-x_R|\le 2/R,\qquad |\Im\tau|\le C+1
\]
each coefficient is either bounded by \(e^{-K' R}\), or is nonvanishing with logarithmic derivative \(o(R)\), uniformly. Here is a proof. For each coefficient discard it as small if its modulus never exceeds \(e^{-K' R}\) in the disk of radius \(R/16\) about \(3R/2\). Otherwise center at a point of this disk where it exceeds that threshold. Jensen's formula with radius \(R/2\) about the new center counts \(O(R)\) zeros up to radius \(0.4R\). Use a zero-free circle of radius between \(0.3R\) and \(0.4R\), and divide by the disk Blaschke factors of all the zeros inside. The zero-free quotient has log modulus bounded above by \(KR\), with value of the log at the center at least \(-K'R\). On the concentric disk of radius \(0.18R\) the logarithmic derivative of the quotient is \(O(1)\) by the positive harmonic gradient estimate applied to \(1+KR-\log|\text{quotient}|\) (or the differentiated disk Poisson formula). Each removed factor contributes \(1/(\tau-z_j)+O(1/R)\). All the desired strips lie in this inner disk for large \(R\). Exclude real abscissas within \(R^{-1/2}\) of the real parts of the \(O(R)\) zeros for all the finitely many coefficients. This costs \(O(\sqrt R)\) in length. On the rest the integral of the sum of reciprocal horizontal distances is \(O(R\log R)\). Some remaining abscissa has sum \(O(\log R)\), and shifting it by \(2/R\) at most doubles the bound. This proves the fact.

Take \(K'\) larger than \(4kC\) times the largest total degree in the resultant plus 10. Let \(\tau_R\) be a path point over \(x_R\), and write \(E_R=\exp(ik\sigma\tau_R^2)\). Normalize by
\[
 L_R=\max_{i,j}|t_{ij}(\tau_R) E_R^{i-j}|\ge1.
\]
After taking a subsequence the polynomials \(T_{\tau_R}(E_R X,E_R^{-1}Y)/L_R\) converge coefficientwise to a nonzero polynomial \(T_*\). The same convergence holds uniformly with the subscript \(\tau_R\) of \(T\) replaced by \(\tau_R+z/R\), \(|z|\le1\), while leaving the normalization fixed. Indeed the small coefficients stay negligible after the weights and the others change relatively by \(o(1)\).

Follow the path from \(\tau_R\) toward its final vertical side until it first reaches distance \(1/R\) from \(\tau_R\). The rescaled \(\tau\) coordinates \(z=R(\tau-\tau_R)\) of the subpath form a connected compact subset of the closed unit disk meeting zero and the unit circle. A subsequential Hausdorff limit is again such a continuum. On it the limit polynomial must satisfy
\[
              T_*(e^{2ik\sigma \ell z},e^{-2ik\sigma \ell z})=0,
              \qquad \ell=\lim \tau_R/R>0.
\]
Indeed \(P/E_R,Q E_R\) converge to the indicated expressions on these moving subpaths by the relative error bound, and the corresponding normalized resultants vanish exactly there. The identity theorem implies that \(XY-1\) divides \(T_*\).

This is impossible for the limit in question. Choose a point \(p_*\) on \(XY=1\) not on any other irreducible component of \(T_*=0\). A short complex line through it transverse to this curve and the one-variable zero count give points \(p_R\to p_*\) on the normalized polynomial images at \(\tau_R\). Take parameters \(a_R\) giving \(p_R\). Write \(f_R(a)=(P(\tau_R,a)/E_R,Q(\tau_R,a) E_R)\). In \(f_R(a_R+\rho_R v)\), choose \(\rho_R>0\) to make the largest absolute nonconstant coefficient one. This is possible by continuity and nonconstancy. The degrees are fixed, so a subsequence converges to a nonconstant polynomial map through \(p_*\), lying in \(T_*=0\) by the polynomial identity. The product factorization in \(\mathbb C[v]\) forces its image into \(XY=1\), since no other irreducible factor vanishes at \(p_*\). Two polynomials with product one are constant. This contradiction proves the proposition.

# Proposition 260. No escape toward an isolated ordinary tangency accessible from the outside

## statement

Under Proposition 256 an escaping sequence cannot have the following limiting real line.

* The line is not parallel to \(d\). It meets the wall at exactly one point \(y_*\), tangentially, with nonzero normal curvature there in its line direction \(e_*\).
* A sufficiently small shift of this line in the material outward normal direction at \(y_*\) can be moved through wall-avoiding lines to a line missing the convex hull. Here it suffices that one such shift in the small exterior interval have this property.

In particular every isolated quadratically supporting line not parallel to \(d\) is excluded, regardless of curvature in the other tangent direction or of the rest of the body. No analytic regularity of the wall is used. This applies to the two literal signed physical layers before any added continuation terms.

## proof

**Position at a nearest source.** Let \(R_j=|z_j|\). Minimize the modulus of \(Q_y(z_j)=(z_j-y)^2\) over the wall at \(y_j\). By the limiting line equation of Proposition 256, \(y_j\to y_*\) and \(0<|Q_{y_j}(z_j)|=o(R_j)\). The limiting line apart from \(y_*\) is exterior, since an interior point would require another wall crossing on the way to infinity. Thus the signed graph over the tangent plane, with vertical axis the outward normal, has strictly negative second derivative along the line.

Put \(Z=z_j-y_j,\ Q=Z^2,\ \lambda=\bar Q/|Q|\), omitting \(j\) locally. Stationarity gives \(\Re(\lambda Z)\) parallel to the outward normal \(\nu\) at \(y_j\). Its length and that of \(\Im(\lambda Z)\) are comparable to \(R_j\), and the two vectors are asymptotically orthogonal by \(Q=o(R_j)\). The first vector points **outwards** for all sufficiently large \(j\). To verify this, on wall coordinates \(Y=y-y_j\) consider
\[
              f_j(Y)=\lambda(Q-2Z\cdot Y+Y^2)/R_j .
\]
At zero \(f_j\) is positive tending to zero, its real differential along the wall vanishes and its imaginary differential is uniformly nonzero. The zero-imaginary curve through zero has tangent tending to the line direction up to sign and admits uniform smooth graph charts by the implicit function theorem. In the inward case the second derivative of the real part on this curve is bounded above by a strictly negative constant at zero. Indeed the term from the normal second derivative of the wall is \(-2\Re(\lambda Z)\cdot Y''/R_j\), the tangential acceleration contributes zero and the quadratic correction is \(O(1/R_j)\). Uniform smooth bounds preserve this negativity on a fixed smaller interval. The real part must then have a zero on that interval, an impossible true collision.

Take \(v\) in the direction of the tangential projection of \(\Im(\lambda Z)\), \(w=\nu+i v,\ b=\bar w/2\). Decompose \(Z=s w+a b\). In the rotated vector \(\lambda Z\), the \(\nu\) component has positive real part of order \(R_j\), the \(v\) component is positive imaginary of comparable size, and the two lengths agree to relative \(o(1)\). Its imaginary normal component is \(o(R_j)\). Consequently \(\lambda s\) has argument tending to zero and modulus comparable to \(R_j\). Since \(2\lambda s a=|Q|\), we have \(a\to0\) with \(\arg a\to0\). After extraction the frames converge, with \(|d\cdot w|\ge c_0>0\) by the line direction assumption.

**Uniform profile estimates.** Keep each such frame fixed while varying \(s,a\). On a sector \(0<|a|\le a_0,\ |\arg a|\le\pi/3\), in the complete closed material in coordinates \(Y=y-y_j\),
\[
             |a-w\cdot Y|\ge c_1(|a|+|Y|^2).                        \tag{1}
\]
For small \(Y\) the smooth graph and its negative curvature along \(e=\nu\times v\) give \(\nu\cdot Y\le -c_2(e\cdot Y)^2+C_2(v\cdot Y)^2\). If (1) failed with \(Y,a\to0\), both \(v\cdot Y,\nu\cdot Y\) would be \(O(|a|+|Y|^2)\), while \(\nu\cdot Y\ge |a|/2-o(|a|+|Y|^2)\). Inserting these in the graph inequality gives a contradiction. Away from a small neighborhood, compactness and the unique line contact give (1) upon decreasing \(a_0\). These estimates hold for nearby contact frames as above. Thus throughout the indicated sector and \(|s|\ge S_0\) sufficiently large,
\[
 |2s(a-w\cdot Y)+(ab-Y)^2|\ge c_1 |s| (|a|+|Y|^2)
\]
after decreasing the constant, since the last term is bounded by \(C(|a|^2+|Y|^2)\). The avoiding lines in this sector belong to the component accessible from outside by the shift hypothesis, first at a small fixed positive offset by openness under perturbation, then by connectedness within the sector. Hence on every compact subregion away from \(a=0\), high common hypersurface points are bounded in \(s\) by Proposition 257. This bound is uniform for the converging frames, including at a fixed outer arc of the sector.

For \(\sigma=\pm1\) use \(s=\sigma\tau^2/(d\cdot w)\). The signed square roots can be chosen holomorphically in \(\tau\) on a full exterior disk and in \(a\) in the sector, with continuity over the closed material for \(a\ne0\). Indeed the nonzero leading factor \(a-w\cdot Y\) has zero winding on every material loop: the real avoiding line can be moved outside the convex hull, staying disjoint also from the material, and the projected winding there is zero. Use local frames along this path and the invariance of winding. The correction is a root near one by (1). Both signs are available, and on the connected wall any chosen lift is one of these. The common zero equations on each sign take the form
\[
              A_\pm(\tau,a)=\exp(\pm ik\sigma\tau^2),             \tag{2}
\]
where the two layer integrals have been divided by the factors \(e^{\pm ikd\cdot(y_j+ab)}\).

All fixed \(a\)-derivatives of \(A_\pm\) are bounded by \(C_l e^{B|\tau|}\), where \(B\) is independent of the derivative order \(l\) and the frames. To prove this without assuming analytic source data, smoothly extend the scattered field into the material and take \((\Delta+k^2)\) of that extension. This is a smooth compact volume density flat on the wall. It gives the same layer integral as \(q\,dS\) on the present lift. Indeed the distributional difference of the two sources is \((\Delta+k^2)\) of the compact difference between this extension and the total extended by zero minus the plane. The kernel with the chosen root is smooth and solves the homogeneous equation on a neighborhood of the closed material for every nonzero sector offset, so that difference pairs to zero. Use the conjugate construction for the second component. Flatness supplies \(O(|Y|^M)\) for every \(M\), uniformly for the moving real boundary origins. Fixed-order differentiation costs at most fixed powers of \(|\tau|\) and \(1/|Y|\) by (1), with the exponential bounded by \(e^{K|\tau|}\) from the upper distance bound. Absorb the polynomial factors into \(C_l e^{(K+1)|\tau|}\). These integrable estimates give smooth one-sided jets at \(a=0\), holomorphic in \(\tau\) by local uniform convergence. This use of flat sources is related to the technique of reference 1724, but no angular contour deformation occurs.

**Exponential proximity.** At roots (2), \(|\Im \tau^2|\le C(1+|\tau|)\). Thus large roots lie in fixed strips about the real or imaginary axes. We show uniformly at all high common hypersurface points in the smaller sector \(|\arg a|\le\pi/6\) that
\[
                  |\tau|\le K_1+K_2\log(a_0/|a|).               \tag{3}
\]
This uses the same mean argument as Proposition 258 with a fixed cutoff and cost. Over any small offset disk in the sector use the minimum of 1 and the values \(2\Re\exp((D-g)/L)\) at all common hypersurface points with \(|\tau|>D\). Here \(g\) is the rotation of \(\tau\) by a power of \(i\) into the positive real strip, \(L\) exceeds twice the uniform strip width plus one, and \(D\) is a sufficiently large fixed threshold. The functions are positive on the selected branches, with cutoff value above one. The radial bound on compact subregions, local analytic projection and the supermean proof in Proposition 258 apply. There is no vertical fiber by (2) and its exponential-type estimate. Up to a uniform bounded error the maximum of \(|\tau|\) above threshold, or zero for an empty family, equals \(-L\) times the logarithm of this minimum. Use disks of radius a small fixed fraction of \(|a|\) centered along the ray of the offset, with successive center moduli in ratio \(1+\eta\) for fixed small \(\eta>0\). As in Proposition 258 the next center may vary in a disk of radius \(\eta/10\) times its modulus; each such disk occupies a fixed positive fraction of the preceding available disk. The mean inequality costs a fixed additive constant per step. At a fixed outer subarc all radii are uniformly bounded, and \(O(1+\log(a_0/|a|))\) steps suffice. This proves (3).

**Continuation down from a high point.** If the initial sequence existed, choose \(\sigma\) and the sign of \(\tau\) so that \(\Re\tau\to+\infty\) in a fixed horizontal strip, and fix the corresponding kernel determinations. For each frame continue the common curve over the straight offset ray from its initial \(a\) to a fixed small outer modulus. Use the restriction of the common hypersurface to the two variables \((a,\tau)\) in this frame, as in Proposition 258. One may follow a continuous path until the radial size falls below a fixed large threshold or until the outer modulus is reached. In detail, over the compact segment for this frame the high points stay bounded by Proposition 257. Away from the lower radial boundary the analytic projection has finite local root charts and no vertical component. Branches lift the segment through a ramification value by local power parametrization. On any compact radial subannulus away from the cutoff finitely many charts suffice, with only finitely many ramification values there by local finiteness on the normalized curves. One may stop at a slightly higher fixed threshold, so no continuation at the omitted inner boundary is required. A chosen lift is retained along the path. The outer modulus has a uniform radial bound. Therefore the positive real strip contains subpaths joining \(\Re\tau=R\) to \(\Re\tau=2R\), staying between these lines, for a sequence \(R\to\infty\). By (3) these subpaths satisfy \(|a|\le e^{-cR}\) for a fixed positive \(c\). Equation (2) and the uniform derivative estimates contradict Proposition 259. This proves the exclusion.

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

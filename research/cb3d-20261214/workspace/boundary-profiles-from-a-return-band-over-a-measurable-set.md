# Boundary profiles from a return band over a measurable set

## Statement

We work at a possible frontier of continuation in the three-dimensional one-plane problem. The experiment has fixed \(k>0\), fixed real unit \(d\), just \(e^{ikd\cdot X}\) as incident wave, and full complex outgoing far term \(e^{ikr}F(\theta)/(4\pi r)\). The sound-soft solid is bounded nonempty open and connected with connected compact smooth embedded one-sided whole wall and connected own exterior, of arbitrary topology. No joint fluid is identified across its components. The local theorem below applies to continuations of either sign of the correction. It uses no a priori boundary bounds on these continuations.

Use a fixed center \(Y\) and a real orthonormal frame \(n,v,e\), with
\[
 B=(n-iv)/2,\qquad w(u)=n+iv+u e-u^2 B/2,\qquad
 X(s,a,u,c)=Y+s w(u)+a B+c w'(u).
\]
Use bilinear squares. The radial variable runs over the double cover of \(|s|>S_0\), with both turns included. Let \(H(p)\), \(p=(a,u)\in\mathbb C^2\), be a smooth real defining function with known side \(x=H>0\), and \(H_a\ne0\). Use a small chart where the real derivative in a fixed unit complex offset direction is strictly positive. Denote this real direction by the subscript \(1\) and the perpendicular direction by \(2\). Use
\[
       r=(a_2,u),\quad p=p(x,r),\qquad c_H=-H_u/H_a .
\]
When \(p(0,r)\) is used, take the boundary coordinate map and not a field value. Here complex subscripts are Wirtinger derivatives. On the patch assume the Levi form of \(H\) is nonzero on the complex tangent at \(x=0\). Take the displacement chart
\[
                X_H(s,p)=X(s,a,u,c_H(p)).
\]
Assume a scalar Helmholtz field \(A\) holomorphic on the one-sided collar of these points for \(0<x<x_0\), on the indicated radial marking. This means a compatible family of ambient holomorphic germs on that open set, using separate determinations on the cover if necessary. At sufficiently large \(|s|\) this is a coordinate chart in real variables, shrinking the initial patch. For the physical application one takes
\[
           A=e^{\epsilon ikd\cdot X}-U_\epsilon,
           \qquad U_+=U,\quad U_-=\bar U
\]
continued from real points, for \(\epsilon\) equal to either sign. In the theorem a return need only be a point where \(|\sqrt s\,A|\) is bounded by a fixed band-dependent constant. In particular a zero of \(U_\epsilon\) on a fixed compact band is such a point.

Let \(K\) be a compact set of positive three-dimensional Lebesgue measure in the interior of the boundary chart in \(r\). No relative interior or regularity is required of \(K\). For \(r_i\) write \((a_i,u_i)=p(0,r_i),\ c_i=c_H(p(0,r_i))\), and set
\[
 D(r_0,r_1)=|u_1-u_0|^2+|a_1-a_0-c_0(u_1-u_0)|,
 \qquad d_K(r)=\min_{r_0\in K}D(r_0,r).
\]
These \(a_i\)'s denote complex offsets when indexed by points in this formula.

There are constants \(C_*,S_*\) sufficiently large, fixed by the local geometry and equation (with \(S_*\) also above the initial radial threshold), for the following implication. Suppose that for some **fixed** \(S_*\le S<T<\infty\), for all sufficiently small \(x>0\), the following holds:
\[
 \begin{split}
 & d_K(r)\le C_*x,\qquad |c-c_H(p(x,r))|\le C_*\sqrt x\\
 &\hspace{12mm}\Longrightarrow\
   \text{at some marked }s,\ S\le |s|\le T,\quad
       |\sqrt s\,A(X(s,a,u,c))|\le C_{S,T},
       \quad (a,u)=p(x,r).                                         \tag{1}
 \end{split}
\]
All high points used here lie in the original chart for large enough thresholds. The heights, markings and points can vary without any regularity. There is no condition outside these approach regions. No bound is required for \(T/S\).

Then for almost every \(r_0\in K\) there is a finite holomorphic profile \(V_0(s)\) on the high radial cover \(|s|>S\). Write \(c_0=c_H(p(0,r_0))\) as above. For \(t\downarrow0\) use the base magnification
\[
        u=u_0+\sqrt t\,z,\qquad
        a=a_0+c_0\sqrt t\,z+t b.
\]
We have
\[
                  \sqrt s\,A(X_H(s,p))\ \longrightarrow\ V_0(s)     \tag{2}
\]
uniformly on compact sets of the marked \(s\)'s and the scaled variables where the limiting \(H(p)/t\) is positive. That limit is the linear normal term \(2\Re(H_a b)\) plus a real quadratic form in \(z\), with coefficients at the base point, with \(\Re\) applied to the full product in the linear term. In particular the same profile is obtained on free triples \((a,u,c)\) tending to \((a_0,u_0,c_0)\) in any strict ordinary inward cone
\[
     2\Re\{ H_a(p(0,r_0))(a-a_0-c_0(u-u_0))\}
                        >\gamma |(a-a_0,u-u_0,c-c_0)|,\quad\gamma>0, \tag{3}
\]
where \(\Re\) acts on the whole product on the left. The convergence is uniform for \(s\) on compact sets as above. One may apply the result to both physical signs, with separate choices of the bounded values in (1).

The claim supplies the unnormalized profiles without a boundary trace hypothesis. The argument localizes the high radial square estimate of the native record 75-HE1 to a closed set by varying the directions of the lines and adding a volume term. It does not assert that (1) follows from arbitrarily high selected roots on every individual interior line. No existence of such a continuation frontier for a general pair or resolution of the original problem is asserted.

## Proof

### The approach region

We work locally, using smaller patches about points of \(K\) and compact pieces of \(K\) if needed. Constants below can be uniform on compactly contained patches. A smaller \(K\) only narrows the requirement (1). Shrinking to coordinate boxes will always leave space for a lateral cutoff away from the chosen compact piece.

We use a smooth function \(\rho(r)>0\) off \(K\) comparable to \(d_K\), set to zero on \(K\). We give the details of the estimates needed for this function. At a center \(r_*\) on the whole boundary chart, use the two transverse real coordinates \(\Delta u\) and a third coordinate given by the imaginary part of
\[
              H_a(p_*)\big(a-a_*-c_H(p_*)(u-u_*)\big)
\]
on \(H=0\), with \(p_*=p(0,r_*)\). These are regular coordinates uniformly, by the nonzero normal derivative. Taylor expansion of \(H\) shows that \(D(r_*,r)\) is comparable to the sum of the absolute third coordinate and \(|\Delta u|^2\). Indeed the real part in this formula is quadratic in the full displacement, and a small square of the third coordinate is absorbed by its absolute value. Reversing endpoints and the triangle inequality both hold for \(D\) up to constant factors, by smooth variation of \(c_H\) and \(2ab\le a^2+b^2\) for real sizes. Boxes \(D<l\) have measure comparable to \(l^2\).

For the regularization, cover each region \(l/2<d_K\le l\) with \(l\) dyadic by boxes of size \(\eta l\) centered there, with \(\eta\) a sufficiently small fixed constant. Use separated centers at a fixed smaller comparable size, taken maximally, so that smaller cores cover and enlargements by a fixed factor have bounded overlap. Indeed small subboxes are disjoint by the triangle comparison, giving the packing bound by volume, and on the enlargements \(d_K\asymp l\), so only boundedly many scales meet. Take smooth bumps equal to one on the cores and supported on the enlargements in the rescaled coordinates with sizes \(\sqrt l,l\), and normalize their sum to form a partition of unity. The weighted sum of \(l\) times these partition functions gives \(\rho\). All fixed derivatives of \(\rho/l\) in those rescaled coordinates are bounded on such boxes. To check the change of center, the linear coupling of transverse displacement into the other's third coordinate changes by \(O(\sqrt l)\), with zeroth-order shifts \(O(l)\) in that coordinate. The second and higher Taylor remainders on rescaling are bounded with all fixed derivatives. This construction is needed only close to \(K\), with a smooth positive continuation farther away.

Use a smooth nonincreasing \(\chi\), equal to one up to 2 and zero from 3 on. Replace \(H\) by
\[
                 h=x-\rho\,\chi(x/\rho),\qquad c=-h_u/h_a .          \tag{4}
\]
At \(\rho=0,\ x>0\) put \(h=x\). This is smooth on \(h>0\), precisely \(x>\rho\). Its real normal derivative in direction 1 is bounded below by the old one. On \(\rho<x<4\rho\) put \(l\asymp\rho\). In ambient coordinates centered at \(p_*=p(0,r_*)\) from any covering box use
\[
       \zeta=(u-u_*)/\sqrt l,\qquad
       \xi=(a-a_*-c_H(p_*)(u-u_*))/l .
\]
Then \(h/l,x/l,\rho/l\) are uniformly smooth on these bounded rescaled sets. This follows from the same boundary coordinate bounds and projection to \(x=0\) along direction 1, which changes the unscaled offset by \(O(l)\) with the scaled bounds by the implicit function theorem. Consequently \(h_a\) is bounded and
\[
                 c=c_H(p_*)+O(\sqrt l)
\]
with the same bound on all fixed rescaled derivatives of the difference. Outside this transition \(c=c_H(p)\) when \(x\ge 4\rho\). Thus every new leaf near \(x=0\) is included in (1) for a sufficiently large geometric \(C_*\).

At fixed \(s\) the holomorphic transverse coordinates in space are
\[
           U'=u+c/s,\qquad A'=a+c^2/(2s),\qquad
           X=Y+s w(U')+A'B .
\]
Below denote them by \(U',A'\) also for the original chart, there using \(c_H\) in the change. For the original smooth chart the change is \(C^1\)-close to the identity at high radius. For an arbitrary displacement in (1) the original base \(\hat p\) of that point satisfies
\[
 \hat u-u=(c-c_H(\hat p))/s,\qquad
 \hat a-a=\tfrac12(c+c_H(\hat p))(\hat u-u).
\]
It follows first that \(\hat p-p=O(\sqrt x/|s|)\), then \(H(\hat p)=x+O(x/|s|)\) by cancellation of the tangential differential. These estimates are local, using a slightly larger patch. They give the asserted inclusion for both determinations at high radii.

For the new change the real Jacobian is uniformly comparable to one and the coordinates are locally invertible. In the transition, subtract the center translated by \(c_*=c_H(p_*)\) and use the same scaling. The transverse shift is \((c-c_*)/(s\sqrt l)\), and the shift of the second scaled coordinate \(\xi\) after subtracting \(c_*\) times the transverse change in unscaled units is \((c-c_*)^2/(2sl)\). Thus the rescaled change is \(C^j\)-close to identity by \(O_j(1/|s|)\). Outside the transition the old smooth calculation suffices. An exact identity throughout is
\[
                 dh=2\Re\{h_a(dA'-c\,dU')\}.                        \tag{5}
\]
In particular the level graphs have uniformly bounded slopes in either system.

Here and below restrict to a smaller common horizontal box as needed. There is a genuine graph at each level \(h=t>0\) in the primed system. Indeed in the original \(p\) variables solve for \(a_1\) on that level over a box in \(r\) with the compact piece of \(K\) strictly inside. The horizontal projection \((A'_2,U')\) on the level differs uniformly from \(r\) by \(O(1/|s|)\). Its Jacobian is positive and uniformly bounded above and below by the full Jacobian and the ratio of the two level derivatives in direction 1, by (5). Its degree at each point of an inner box is one by the straight homotopy on the boundary. This proves unique coverage there. The graphs at different levels are strictly ordered with derivative in the level bounded above and below by positive constants, again by (5). Their limit as \(t\downarrow0\) is Lipschitz. All statements use only a small upper level and local boxes. At lateral boundaries away from \(K\) one has a fixed positive lower bound on \(x\) within the region, and a fixed upper level lies away from \(x=0\) as well. Smooth cutoffs there produce bounded errors on every fixed compact radial band. We may integrate on a fixed \(r\)-box about the compact piece in the original parametrization, using a larger box for the graph argument. Local integration by parts in the primed coordinates holds on the parameter region by pullback, with its actual Jacobian.

### A compensating volume term

For brevity write \(\alpha=A',\ U=U'\) in the energy calculation only. All derivatives with subscripts \(\alpha,U\) use the primed coordinates at the given \(s\). Write
\[
     V=\sqrt s\,A,\qquad G=\partial_s V\ \text{at fixed }p,\qquad
     T_c=\partial_U+c\partial_\alpha .
\]
Here \(V\) evaluated on the new leaves is holomorphic in \(s\) at fixed \(p\). As a function in \((s,\alpha,U)\) before restricting to those leaves, it is holomorphic and satisfies
\[
               V_{s\alpha}=-\tfrac12(k^2 V+s^{-2}V_{UU}).
\]
Indeed the spatial metric is \(2\,ds\,d\alpha+s^2dU^2\), and multiplying the correction by the square root removes the term \(s^{-1}\partial_\alpha\) of the Laplacian. Differentiating on the leaves gives the identities
\[
 \begin{split}
 G&=V_s-s^{-2}(c V_U+c^2 V_\alpha/2),\\
 G_\alpha&=-k^2 V/2-(2s^2)^{-1}
       (T_c^2 V-(T_c c)V_\alpha+2 c_\alpha T_c V),\\
 \bar\partial_jG&=-s^{-2}(\bar\partial_j c)T_c V,\qquad j=\alpha,U .
 \end{split}                                                       \tag{6}
\]
In particular \(\bar T_c G=-s^{-2}(\bar T_c c)T_c V\). The coefficients on the leaves need not be holomorphic.

On \(h>0\) put
\[
        J=\rho^{-1}(4-x/\rho)_+^2,\qquad
        W=2-\tfrac1{32}(4-x/\rho)_+^3 ,
\]
using \(J=0,W=2\) over \(K\). The integral of \(J\) is uniformly finite, since at each \(r\) the strip has \(x\)-length at most \(3\rho\). We use the following bounds with uniform constants:
\[
 \begin{split}
  1\le W\le2,\quad &\partial_{\alpha_1} W\ge c_{\rm w} J,\qquad
       |\partial_\alpha W|\le C J,\quad |T_c W|\le C\sqrt J,\\
 & |c_\alpha|+|c_{\bar\alpha}|\le C(1+\sqrt J),\qquad
              |T_c c|+|\bar T_c c|\le C,\\
 & |\partial_\alpha T_c c|+|\partial_\alpha\bar T_c c|
   +|\partial_{\bar\alpha}\bar T_c c|+|\partial_{\bar\alpha} T_c c|
                              \le C(1+J).                            \tag{7}
 \end{split}
\]
Here and for the energy estimates a subscript 1 on \(\alpha\) refers to the same real direction used in \(a\). On the support of the ramp derivative, the unprimed derivative of \(x/\rho\) in direction 1 is \(H_1/\rho\) since \(r\) is held fixed. The change in this estimate at fixed primed horizontal variables is \(O(1/(|s|\rho))\) by the rescaled inverse estimate already proved. A derivative by \(T_c\) or \(\bar T_c\) costs \(O(l^{-1/2})\) on the rescaled chart, and by \(\partial_\alpha,\partial_{\bar\alpha}\) costs \(O(l^{-1})\). This proves the first line including the taper near \(x=4\rho\). For the last two lines use the rescaled \(\sqrt l\) bound on \(c-c_*\) where \(x<3\rho\) and uniform smoothness elsewhere. These arguments also give real first normal derivative bounds \(C(1+J)\) on bounded smooth expressions in \(h_\alpha,1/h_\alpha,T_c c,\bar T_c c\) and their conjugates.

Fix \(0<\delta<t_0\) with \(t_0\) a fixed upper level. At fixed \(s\) define
\[
  e_f(s,\delta)^2=
     \sup_{\delta\le t\le t_0}\int |f(s,p_h(t,r))|^2\,dr
            +\int_{\delta\le h\le t_0} J |f|^2\,dp.                    \tag{8}
\]
Here \(p_h(t,r)\) in the level term of (8) means the point with **new** height \(h=t\) and parameter \(r\), and \(dp\) is base Lebesgue measure. These are equivalent uniformly to the corresponding primed measures in the energy calculation. On a fixed full compact radial annulus put \(N_f(\delta)=\sup_s e_f(s,\delta)\), over both turns. Suppose \(N=N_V(\delta)\to\infty\) along a sequence \(\delta\downarrow0\). We prove uniformly there that
\[
                    e_G(s,\delta)\le (C |s|^{-2}+o(1)) N.           \tag{9}
\]
The constant is independent of the radial annulus above a fixed high threshold. Errors can depend on the fixed annulus. All computations below take place on slabs \(h\ge t\), \(t\ge\delta\), cut off laterally and at the fixed upper level. Integrals without a specified weight use primed Lebesgue measure and estimates include bounded collar errors. In particular, with \(N_G=N_G(\delta)\), the unweighted volume norms of \(V,G\) are \(o(N)\), \(o(N+N_G)\) respectively. Indeed the part of width \(\eta\) at the lower edge costs at most \(C\sqrt\eta\) times the corresponding supremum, and the rest has a fixed bound for every \(\eta>0\).

First
\[
                         \int |T_c V|^2\le C N^2+O(1).              \tag{10}
\]
In \(T_c V\,\bar T_c\bar V\) integrate \(\bar T_c\) by parts. It is tangent by (5). The divergence costs
\(C\int(1+\sqrt J)|V||T_c V|\), bounded by half of the left side and \(C N^2+O(1)\). The other differentiated term is \(\bar T_c T_c V=(\bar T_c c)V_\alpha\). We have
\[
 \bar T_c c=-\frac{h_{U\bar U}+c h_{\alpha\bar U}
               +\bar c h_{U\bar\alpha}+|c|^2 h_{\alpha\bar\alpha}}
                    {h_\alpha},
\]
with real bounded numerator. Thus after taking real parts this term is a bounded real multiple of \(2\Re(h_\alpha^{-1}\partial_\alpha)|V|^2\), up to a constant factor. Integrate in that real vector field. The boundary costs \(C N^2+O(1)\), and all coefficient derivatives cost \(C\int(1+J)|V|^2\) by (7). This proves (10), also with cutoffs by applying the calculation with a squared cutoff equal to one near the only potentially unbounded part.

For \(G\), integrate the derivative in the **constant real direction** \(\alpha_1\) of \(W|G|^2\). The lower boundary term and the derivative of \(W\) move to the same side of the estimate, giving control of
\[
                 \int_{h=t}|G|^2\,dr+\int_{h\ge t}J|G|^2
\]
by a fixed multiple of the absolute value of the remaining integral of \(2\Re(W\bar G\,\partial_{\alpha_1}G)\), plus a bounded collar error. Use both the second and third lines of (6). The mass term costs \(o((N+N_G)^2)\). Terms with \(c_\alpha,c_{\bar\alpha}\) are bounded by
\[
           C|s|^{-2}\int(1+\sqrt J)|G||T_c V|
                 \le C |s|^{-2} e_G(s,\delta) N+o((N+N_G)^2)
\]
by (8)–(10). In the term \(W\bar G T_c^2 V\) integrate \(T_c\) by parts. Divergence and derivative on \(W\) give this same estimate including the factor \(O(|s|^{-2})\). On \(\bar G\) use \(\bar T_c G\) from (6), costing \(C |s|^{-4} N^2+O(1)\). Finally integrate the term with \(V_\alpha\) by parts in \(\partial_\alpha\). Its boundary costs \(C|s|^{-2}e_G(s,\delta)N+O(1)\). Derivatives on coefficients cost
\(C |s|^{-2}\int (1+J)|G||V|\), with the same bound up to \(o((N+N_G)^2)\). On \(\bar G\) the last identity of (6) and (7) give \(C|s|^{-4}\int (1+\sqrt J)|V||T_c V|\), which is \(O(|s|^{-4}N^2)+O(1)\).

Take suprema, using \(t=\delta\) for the volume term. We obtain
\[
 e_G(s,\delta)^2\le C |s|^{-2} e_G(s,\delta)N+
                        C |s|^{-4}N^2+o((N+N_G)^2).
\]
Taking the supremum in \(s\) gives \(N_G=O(N)\) by absorption. Applying the pointwise quadratic inequality now proves (9). All estimates (9)–(10) use constants uniform for the regularized sets with the stated geometric bounds. In (10), without the divergence assumption on \(N\), the very same calculation gives \(C N^2+O(1)\).

### Using one bounded value per leaf

Take any fixed \(T_1\ge T\). Suppose \(N\) diverges on the full band \(S\le |s|\le T_1\). Use also the band \(S/2\le |s|\le2T_1\) with norm \(N'\). It too diverges. Integrate \(G\) on a radial segment and a circle of up to two turns, along each fixed \(p\), and use (9) on the larger band. Minkowski's inequality in (8) gives
\[
                     N'\le N+(C/S+o(1))N' .
\]
The integral of \(|s|^{-2}\) in path length is at most \(C/S\), using a rotation at \(S\). Thus \(N'\le2N\) for sufficiently large geometric threshold. In fact
\[
       e_{\sup_{S\le|s|\le T_1}|V(s,p)-V(S,p)|}(\delta)
                                      \le (C'/S+o(1)) N,             \tag{11}
\]
where on the left we apply the base norm (8) to the indicated function of \(p\). On each dyadic subannulus starting at \(r_1\ge S\) the supremum of \(G\) over the part in this band has base norm at most
\((C''/r_1^2+o(1))N'\). Indeed the holomorphic disk square-mean bound with radius a fixed fraction of \(r_1\) bounds its square by \(C/r_1^2\) times the area integral of \(|G|^2\) over a slightly enlarged dyadic annulus on the cover. Apply Fubini, (8) and (9). The paths in (11) use length at most \(C r_1\) there. Sum the geometric bounds, with fixed finitely many errors before the limit in \(\delta\).

By (1) the base function \(|V(S,p)|\) is at most a fixed constant plus the supremum on the left of (11). This holds close to \(x=0\) by the choice of the new leaves, and on the rest by compactness. Constants have bounded base norm by the integrability of \(J\). Applying (11) a second time gives \(N\le O(1)+(2C'/S+o(1))N\), a contradiction. Hence on every compact radial band above \(S\), (8) is uniformly bounded down to \(\delta=0\), and so is (10). No limit in the upper radial cutoff was used.

### Normal limits on the measurable set

We include details about the boundary convergence because the new boundary is in general only Lipschitz. For fixed \(s\), the graph \(h=0\) in the primed variables contains the original image of \(K\) under the smooth old change. Indeed for every \(r\in K\), \(p(x,r)\) has \(h=x\) with the unchanged slope, and the levels converge uniformly. The change from the boundary parameters \(r\in K\) to the new horizontal variables is the restriction of a smooth local diffeomorphism with Jacobian bounded away from zero, by the old smooth chart.

We use the following elementary consequence of the Cauchy integral theorem on Lipschitz graphs. In a planar box above a Lipschitz graph, suppose a holomorphic function has uniformly bounded square integrals in the horizontal parameter on a sequence of uniformly Lipschitz graphs decreasing to the bottom graph, with uniform convergence. Locally it has almost everywhere limits on the vertical segments and the vertical maximal function close to the bottom is square integrable. Bounds on a smaller box depend on the Lipschitz constant, the graph square bound and the area square integral in the larger box.

For detail apply the Cauchy formula with a smooth cutoff equal to one on a smaller box above the approximating graphs. The area term from the cutoff is bounded on the smaller box by the area norm and converges there, by separation of its support and area integrability. The complex line densities on the graphs, including their parametrization derivatives, have a weakly convergent subsequence in horizontal \(L^2\). At each interior point the limiting Cauchy kernel on the lower contour is the uniform limit of the kernels. Thus the function equals a Cauchy integral of an \(L^2\) density on the limiting Lipschitz graph, plus a continuous term. One may rotate the picture and extend the graph to the line with controlled Lipschitz constant.

We recall why the desired maximal estimate follows from the \(L^p\) Cauchy operator theorem of Coifman, McIntosh and Meyer on Lipschitz graphs, for instance [Müller and Penteker, Theorem 1.4](https://www.impan.pl/swiat-matematyki/notatki-z-wyklado~/script-sios_2.pdf#page=11). In horizontal parametrization \(\gamma(y)=y+i\varphi(y)\), absorb all measure factors into the density \(g(y)\). At distance \(l\) vertically above \(y\), the near part \(|v-y|\le C l\) is bounded by a constant times the ordinary maximal function \(Mg(y)\), since the kernel size there is \(O(1/l)\). For the rest compare to the boundary operator on that far part averaged over \(|y'-y|<l\). For sufficiently large fixed \(C\) the difference costs \(O(Mg(y))\) by the bound \(C' l/|v-y|^2\). The averaged full operator is bounded by \(M(\mathcal Cg)(y)\) in absolute value. For the averaged near boundary operator use its \(L^{3/2}\) bound, giving \(C'(M(|g|^{3/2})(y))^{2/3}\). All three majorants are bounded in \(L^2\) by \(C''\|g\|_2\) by the maximal theorem. Vertical limits exist for dense data \(g=f\gamma'\) with \(f\) smooth and compactly supported. Near the point subtract \(f(y)\), then use dominated convergence and the elementary integral of \(d\gamma/(\gamma-z)\) on the local arc. The latter has a limit by using the continuous logarithm along each half, as the real parts of \(\gamma(v)-z\) have opposite strict signs on the two halves and the value at \(v=y\) is negative imaginary. Density and the maximal estimate give almost everywhere limits for all the stated data. This proves the planar fact.

At fixed \(s\) slice by \(U'\). By (8) the area norms in the planar slices are square integrable in \(U'\) in the sense of integrating their squares. For almost every \(U'\) the lower limit of the squared graph norms on levels tending to zero is finite and has bounded integral by Fatou. Apply the planar fact on a realizing subsequence for that slice. Its constants are uniform since the Lipschitz bounds and box margins are uniform. After the horizontal change on \(K\) we obtain, with \(\eta_1\) the unit complex offset of direction 1, almost everywhere limits as \(t\downarrow0\) of
\[
      V^{\rm tr}_t(s,r_0)
        =\sqrt{s}\, A\big(X_H(s,p(0,r_0))+t\eta_1 B\big),             \tag{12}
\]
and a uniform bound on \(\int_K\sup_{0<t<t_*}|V^{\rm tr}_t(s,r_0)|^2\,dr_0\) on each compact radial band, for sufficiently small fixed \(t_*>0\). Use a finite cover if needed. The expression in (12) uses the position on the limiting leaf only as a coordinate, without evaluating the field on it.

At each \(r_0\) these paths are holomorphic in \(s\) for \(t>0\). Use a countable dense set of \(s\)'s for pointwise convergence, then integrate the maximal bound also in \(s\) on compact sets. By Fubini and the disk square-mean inequality the functions (12) are locally bounded in \(s\), uniformly for small \(t\), at almost every \(r_0\in K\). Thus normal families and uniqueness give convergence uniformly on compact sets to a holomorphic \(V_0(s)\). Countably many compact bands suffice.

### Constancy of the profiles across each magnified base

At almost every \(r_0\in K\), \(K\) has density one in the boxes \(D(r_0,r)<l\). We use the same differentiation theorem for integrable densities. For clarity, the triangle comparison and volume bounds above give the usual covering proof: from a finite family select disjoint boxes by decreasing size, whose fixed enlargements cover the family. Taking compact subsets of level sets gives the weak \(L^1\) maximal bound and continuous approximation gives differentiation. In particular on \(D(r_0,r)<C t\) for any fixed \(C\),
\[
                         \sup \rho(r)=o(t).                         \tag{13}
\]
A violation would give a box disjoint from \(K\) of size at least a fixed fraction of \(t\) inside a fixed enlargement about \(r_0\), contradicting density. On every compact subset of the magnified open side in (2), \(D(r_0,r)=O(t)\) and \(x\asymp t\). Thus the old and new charts and their slopes agree there for small \(t\).

On each compact radial band integrate \(|T_c V|^2\) also in \(s\) with area measure. By (10) this gives a finite volume measure on the parameter chart, using the uniform Jacobian bounds. Use only the part where \(x>4\rho\), on which this is the old smooth chart. For almost every \(r_0\) and every fixed \(C\), the mass on
\[
                  0<x<Ct,\qquad D(r_0,r)<Ct
\]
is \(o(t^2)\). Indeed project the mass with \(x<1/j\) to \(r\), obtaining decreasing integrable densities tending to zero almost everywhere. Apply differentiation for each \(j\), then let \(j\to\infty\). These conclusions hold simultaneously for countably many larger bands and integral \(C\)'s.

Use the old smooth chart in \((b,z)\) of (2). The volume scaling is \(t^3\) and the tangential derivative in scaled coordinates is \(\sqrt t\, T_c\). More explicitly, at fixed \(s\) use scaled holomorphic primed coordinates
\[
   Z=\frac{U'-u_0-c_0/s}{\sqrt t},\qquad
   P=\frac{A'-a_0-c_0^2/(2s)-c_0(U'-u_0-c_0/s)}{t}.
\]
In terms of \(z,b\) their displacements from \(z,b\) are \((c_H-c_0)/(s\sqrt t)\) and \((c_H-c_0)^2/(2st)\). They have smooth limits on compact sets, with invertible differentials, by the same rescaling as before. For the latter assertion one can also use the old real Jacobian bounded away from zero and the canceling volume scalings. In these variables set
\[
       \mathcal T=\sqrt t\,T_c=\partial_Z+\lambda\partial_P,\qquad
              \lambda=(c_H-c_0)/\sqrt t .
\]
The coefficients have uniformly bounded derivatives of any fixed finite order on the local compact sets. Moreover
\(\bar{\mathcal T}\lambda=\bar T_c c\) stays away from zero there. In the original old base at \(1/s=0\) this is the nonzero Levi form divided by \(-H_a\). The changes for large \(s\) are uniformly small in smooth coordinates on the old patch. We may fix the high threshold accordingly.

The mass estimate gives \(\|\mathcal T V\|_{L^2}=o(1)\) on every such compact set, **without rescaling the values**, including integration in \(s\). Take fixed small product neighborhoods in \((P,Z,s)\) inside these scaled images. This is possible locally by smooth convergence of the changes, the inverse function theorem and positive margin on the open side. The field in these coordinates is jointly holomorphic, since the primed coordinates were affine rescaled using holomorphic shifts in \(s\). We have
\[
                 \bar{\mathcal T}\mathcal T V
                         =(\bar{\mathcal T}\lambda)\partial_P V .
\]
Against a smooth compact test the right side after division by the nonzero coefficient gives \(\partial_P V=o(1)\) in distributions with bounds by a fixed first derivative test norm, by integrating by parts once. Use a translated smooth radial mean kernel supported in each product neighborhood to evaluate this holomorphic derivative on smaller compact sets. It follows uniformly that \(\partial_P V=o(1)\). Now \(\partial_Z V=o(1)\) as well by the equation for \(\mathcal T V\) and the same mean estimate. The bounded rescaled coordinate changes give vanishing of all base derivatives on smaller compact sets in the real scaled coordinates too.

The anchor (12) has \(Z=0,\ P=\eta_1\) and is on the interior scaled side with a fixed positive margin. Indeed in the old base it differs from \(p_0\) by \(O(t)\) and the first variation of \(H\) is \(2t\Re(H_a\eta_1)>0\) by (5). In \((b,z)\) it tends to \((\eta_1,0)\) since \(c_H-c_0=O(t)\) along it. The limiting base region, a real half-space inequality in \(b\) with a quadratic term in \(z\), is connected, and any compact subset can be joined to the anchor within a larger interior compact subset by paths of bounded length. Integration of the derivative estimates now proves (2).

Finally for a tuple of (3) take \(t\) to be its distance to the given triple. The equations for the original base \(\hat p\) give \(\hat p-p_0=O(t)\) and \(\hat a-a_0-c_0(\hat u-u_0)=a-a_0-c_0(u-u_0)+O(t^2)\) uniformly on compact high bands. This lies in the scaled interior with a positive margin, so (2) gives the final assertion.

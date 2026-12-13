# A nonzero radial enclosing layer separates the exact reference pair, including critical arrays of real hard balls

## Statement

Fix the unit incident plane \(p(x)=e^{ikd\cdot x}\), \(k>0\). Use the finite exact physical configurations \(A_0=A_c\cup C,\ B_0=B_c\cup C\) of [the two-mode reference](./resume-arbitrary-angular-functionals-23.md), with nested central walls and common exterior field \(U\). Here \(U\) also denotes the continuation into the central shell from the \(A_0\) problem. Its full shell eigenspace at \(k^2\) is \(\operatorname{span}_{\mathbb C}\{U,\overline U\}\). Choose the origin at the central window. At least one of the true common remote solid tori \(T\) misses the origin and has \(\lambda_1(T)>k^2\), as in [the subcritical-torus test](./resume-all-finite-modes-and-complete-defect-21.md).

Take \(0<a<b\) with all original material strictly inside \(B_a\). Around each of the two configurations add the same nonnegative radially symmetric potential supported on \(a\le r\le b\). The potential may be an arbitrary bounded measurable \(q(r)\ge0\), any finite number of spherical delta layers of strengths \(\lambda_j\ge0\), or their sum. Assume
\[
               \int_a^b q(r)\,dr+\sum_j\lambda_j>0.                   \tag{1}
\]
Then their two complete complex far fields for \(p\) are **different**, for every such layer, without a smallness restriction. We use \((-\Delta+q)u=k^2u\) in the fluid and \(\partial_r^{\rm ext}u-\partial_r^{\rm int}u=\lambda_j u\) at each delta surface.

There is also an angular version on a single enclosing sphere \(r=R\). Let \(\mathscr E\) consist of the functions \(f\) on \(S^2\) satisfying
\[
 \sum_{\ell\ge0} e^{L\ell}\|\Pi_\ell f\|_{L^\infty(S^2)}<\infty
                      \qquad\text{for every }L>0,                      \tag{2}
\]
where \(\Pi_\ell\) is the spherical harmonic projector. Any bounded real surface strength \(\lambda\) with \(1/\lambda\in\mathscr E\) and \(\inf|\lambda|>0\) separates the two exact far fields. For any bounded positive surface density \(\gamma\) with \(1/\gamma\in\mathscr E\) and \(\inf\gamma>0\), the complete first-order common-capacity response \(\mathcal T(\gamma\,dS)\) of [the enclosing-surface criterion](./resume-common-positive-feedback-source-25.md) is nonzero. For example these conclusions apply if the reciprocal is a positive spherical polynomial, or if the strength or density is \(e^P\) for any real spherical polynomial \(P\).

For constant \(q>0\) on \(a<r<b\), there are actual smooth strictly nested connected sound-soft materials \(\overline A_\epsilon\subset B_\epsilon\) made from the old central/remote bodies, a three-dimensional array of real hard balls, and positive-width connecting tubes. Their full far-field differences converge in \(C^\infty(S^2)\) to the **nonzero** difference for this radial potential. In particular the true full-angle differences have a fixed positive \(L^2\) lower bound for all sufficiently small \(\epsilon\). The balls have spacing \(\epsilon\) and radius \(q\epsilon^3/(4\pi)\) before outer smoothing. A fixed positive-radius gap ball from the central shell survives the reconnection. These are actual homogeneous-fluid Dirichlet problems. The mismatch lower bound depends on the chosen annulus, \(q\), and the reference. The unrestricted original uniqueness question remains open.

## Proof

**What equal coated fields would imply in the inner fluid.** If their complete far fields agree, Rellich gives equal totals outside \(B_b\). Across the radial shell the two equations and surface jumps agree. The radial ordinary differential equation in each spherical harmonic, or uniqueness of its Cauchy data through the finitely many prescribed jumps, propagates equality to the annulus inside \(r=a\) and outside the reference material. Free continuation gives equality throughout the common interior fluid \(B_a\setminus\overline B_0\). This fluid is connected since the reference is a finite separated configuration inside \(B_a\) with connected whole exterior: an exterior path can have portions outside an intermediate surrounding sphere replaced by paths in the free sphere collar. The same observation applies to \(A_0\).

The inner configuration's total therefore vanishes on \(\partial B_c\) as well as \(\partial A_c\). On the central shell it belongs to the two-dimensional eigenspace, so the actual coated solution on the whole \(B_a\setminus\overline A_0\) equals the restriction of
\[
                     V=\alpha U+\beta\overline U
                                                                  \tag{3}
\]
for constants \(\alpha,\beta\). In the free reference exterior write \(V=I+w\), where \(I=\alpha p+\beta I^\#\) is entire and \(w\) outgoing. Here \(I^\#\) is the time-reversed incident field of equation (4) in the linked surface criterion, a backward plane plus a smooth Herglotz density. The spherical expansion coefficients of its angular distribution, as well as those of \(p\), are bounded by a polynomial in \(\ell\), uniformly in \(m\), by the addition formula and boundedness of the smooth density. This is also true about the chosen translated origin, which multiplies the angular distributions by a smooth plane phase.

If \(w\) has a Helmholtz continuation to all of \(\mathbb R^3\setminus\{0\}\), the same is true of (3). This extension agrees with (3) throughout the connected punctured reference exterior by interior continuation. It then supplies a regular Dirichlet eigenfunction at energy \(k^2\) inside the complete remote torus \(T\). Since \(\lambda_1(T)>k^2\), it vanishes on \(T\), hence everywhere in the punctured space. Along the \(d\)-ray, \(V=\alpha p+\beta\bar p+O(1/r)\) then gives \(\alpha=\beta=0\), by the sequences \(kr=2\pi j\) and \(kr=2\pi j+\pi/2\). The coated field would vanish on an inner empty annulus. Propagation of zero Cauchy data through the layer would make its exterior total identically zero, impossible for \(p\) plus an outgoing field.

**High spherical orders across a positive radial layer.** Write \(j(r)=j_\ell(kr),\ y(r)=y_\ell(kr),\ h(r)=j(r)+iy(r)\). Set \(d\nu=q(r)\,dr+\sum_j\lambda_j\delta_{R_j}\). In each angular sector the radial equation is
\[
         (r^2f')'+(k^2r^2-\ell(\ell+1))f=r^2 f\,d\nu ,
\]
in the distributional convention, with the left side viewed as a measure. Let \(H(r)\) be the solution equal to \(h(r)\) beyond \(b\), continued inward through this equation. Below \(a\), write \(H=s_\ell j+t_\ell h\). For all sufficiently large \(\ell\) there are constants independent of \(\ell,m\) such that
\[
 |t_\ell-1|\le C/\ell,\qquad
 |s_\ell|\ge c_0\,\frac{((2\ell-1)!!)^2}{(kb)^{2\ell+2}} .           \tag{4}
\]

Here are details of the estimate. The fixed-argument power series, uniformly for \(r\in[a,b]\), gives
\[
 j_\ell(kr)=\frac{(kr)^\ell}{(2\ell+1)!!}(1+O(1/\ell)),\qquad
 y_\ell(kr)=-\frac{(2\ell-1)!!}{(kr)^{\ell+1}}(1+O(1/\ell)).
                                                                    \tag{5}
\]
For example the Bessel \(J_{\pm(\ell+1/2)}\) series after removal of the leading term has successive absolute ratios \((kr)^2/(4(j+1)|j+1\pm(\ell+1/2)|)\) at series index \(j\ge0\). For the minus sign the denominator without \(4\) is bounded below by \(c\ell\) uniformly in \(j\): for \(j+1<\ell/2\) use the second factor, and for \(j+1\ge\ell/2\) use the half-integer gap. This proves the uniform estimates, including the Neumann function via the negative half-integer order.

Variation of constants uses the backward Volterra kernel, up to its sign,
\(k[j(r)y(t)-y(r)j(t)]t^2\), \(a\le r\le t\le b\). It vanishes on its diagonal; integration against each atom implements the stated derivative jump. After dividing the unknown at \(r\) by \(h(r)\), the absolute value of this kernel multiplied by \(h(t)/h(r)\) is \(O(1/\ell)\) uniformly. Indeed the second term uses \(|j(t)h(t)|\le C/(\ell t)\), with \(|y(r)/h(r)|\le1\); the first term has the additional bounded factor \((r/t)^{2\ell+1}\) under (5). Since \(\nu\) has fixed finite mass, the integral operator on bounded functions has norm at most \(C\nu([a,b])/\ell\). The inverse by a convergent series yields
\[
                     H(r)/h(r)=1+O(1/\ell)
                     \quad (a\le r\le b).
\]
For \(W(f,g)=fg'-f'g\) one has \(r^2W(j,h)=i/k\). Integrating the Wronskian equation for the pairs \((j,H),(h,H)\) across all of \(\nu\) now gives
\[
 |t_\ell-1|\le k\int |j H|\,r^2\,d\nu,\qquad
 |s_\ell|=k\left|\int hH\,r^2\,d\nu\right|.
\]
Uniformly on the layer \(\Re(hH)\le-\tfrac12|h|^2\) for large \(\ell\), since \(h\) is asymptotically purely negative imaginary by (5). Positivity of \(\nu\), its nonzero mass, \(a>0\), and \(|h|\ge c(2\ell-1)!!/(kb)^{\ell+1}\) prove (4).

Expand the free field (3) as \(A_{\ell m}j+B_{\ell m}h\) in the annulus interior to \(a\) and exterior to all reference bodies. Write \(P_{\ell m}j+C_{\ell m}h\) for the actual exterior coated field beyond \(b\), where \(P_{\ell m}\) are the coefficients of the specified unit plane. The \(A_{\ell m}\) are those of \(I\). The radial Wronskian of this coated field with \(H\), multiplied by \(r^2\), is constant across the potential and the shared jumps. Thus
\[
                 P_{\ell m}=t_\ell A_{\ell m}-s_\ell B_{\ell m}.
\]
Equations (4) and the polynomial bounds for \(A_{\ell m},P_{\ell m}\) force
\[
  |B_{\ell m}|\le C(1+\ell)^M\,\frac{(kb)^{2\ell+2}}{((2\ell-1)!!)^2}.
                                                                    \tag{6}
\]
For every compact radial interval strictly inside \(0<r<\infty\), multiplying by \(h_\ell(kr)\) costs at most one double factorial times a fixed exponential in \(\ell\), by (5) on that interval. Hence the outgoing series for \(w\) converges locally in \(C^\infty\) on the punctured space. For radial derivatives use the Bessel recurrences; angular derivatives of fixed order cost only polynomial powers, including the multiplicity. This proves the required continuation and the first assertion. The real coated scattering problems used here have ordinary outgoing uniqueness: real Green flux gives zero far field for a homogeneous solution, and zero Cauchy data continue sector by sector through the layer into the connected inner fluid. Existence follows from a Gårding estimate on a surrounding ball with exact outgoing DtN and Fredholm alternative. The real bounded potential and finitely many surface terms are lower order there, using compact \(H^1\)-to-\(L^2\) traces on the fixed interior spheres.

**Angular profiles on one sphere.** The class \(\mathscr E\) is an algebra. Products of pure spherical harmonics of degrees \(\ell,j\) have degrees at most \(\ell+j\). Each individual projection of their product has \(L^\infty\) norm at most \(2s+1\) times the product norm for projection order \(s\), by the spherical addition formula. Summing \(s\le\ell+j\) costs at most a polynomial factor times \(e^{L(\ell+j)}\), absorbed by (2) at \(L+1\). Thus products obey (2). In particular \(e^P\) and \(e^{-P}\) belong to \(\mathscr E\) for a degree-\(j\) polynomial \(P\): each term \(P^n/n!\) has degree at most \(jn\), sup norm at most \(\|P\|_\infty^n/n!\), and the same projector bound sums the series for any \(L\).

For any incident distribution of polynomially bounded harmonic coefficients, \(J_\Sigma[I]=\partial_r I-T_\Sigma(I|_\Sigma)\) on the radius-\(R\) sphere has harmonic coefficients bounded by a polynomial times \(1/|h_\ell(kR)|\). This follows directly from \(r^2W(j,h)=i/k\) and the diagonal exterior DtN. Thus it belongs to \(\mathscr E\). The entire incident traces themselves belong to \(\mathscr E\) by (5). If the corresponding coated far fields coincided, equation (6) of the linked enclosing-surface criterion and \(1/\lambda\in\mathscr E\) would give \(V(R\cdot)\in\mathscr E\). The trace of \(w=V-I\) then has the same property. For any fixed \(r>0\), propagation of an outgoing \(\ell\)-mode from \(R\) to \(r\) multiplies it by \(h_\ell(kr)/h_\ell(kR)\), at most a fixed exponential on each compact positive radial interval. As above the field extends through the punctured space. The subcritical torus forces \(\alpha=\beta=0\), in which case the same boundary equation reads \(J_\Sigma[p]=0\). This is impossible because the exterior hard-sphere total for \(p\) would have both zero trace and zero conormal. For the linear surface response equation (5) of the same criterion gives \(U(R\cdot)\in\mathscr E\) after division by \(\gamma\). This time the contradiction applies directly to the original reference field \(U\).

**A realization by hard balls in the original homogeneous fluid.** For \(q>0\) constant put a ball of radius \(s_\epsilon=q\epsilon^3/(4\pi)\) at the center of each cube of the \(\epsilon\)-lattice whose closure lies in \(a<r<b\). For small \(\epsilon\), all balls are disjoint. Write \(E_\epsilon\) for their union and first impose hard conditions on \(X\cup E_\epsilon\), \(X=A_0,B_0\), without tubes. We verify convergence of the actual far fields to those of the corresponding \(q\)-layer directly.

In each chosen cube let the real corrector \(w_\epsilon\) vanish on its small ball, be radially harmonic from zero there to one at radius \(b_\epsilon=\epsilon/4\), and be one outside the radius-\(b_\epsilon\) sphere. Its energy in the cube and its total outward radial flux on the larger sphere both equal
\[
       c_\epsilon=\frac{4\pi}{s_\epsilon^{-1}-b_\epsilon^{-1}}
                    =q\epsilon^3(1+O(\epsilon^2)).
\]
The total energy is bounded. The explicit radial formula
\(1-w_\epsilon=(r^{-1}-b_\epsilon^{-1})/(s_\epsilon^{-1}-b_\epsilon^{-1})\) on the annulus, together with the volume of the deleted balls, gives \(w_\epsilon\to1\) in \(L^2\) and weakly in \(H^1\) on a fixed truncation ball containing the geometry. If \(v_\epsilon\) vanishes on each deleted ball and is bounded in \(H^1\), with \(v_\epsilon\to v\) strongly in \(L^2\), then for each fixed smooth \(\phi\)
\[
 \int \nabla v_\epsilon\cdot\nabla(w_\epsilon\phi)
       \longrightarrow \int\nabla v\cdot\nabla\phi
                         +q\int_{a<r<b}v\phi.                         \tag{7}
\]
Indeed \(w_\epsilon\nabla\phi\to\nabla\phi\) strongly, and the other term equals \(\int\nabla(w_\epsilon)\cdot\nabla(v_\epsilon\phi)-\int v_\epsilon\nabla w_\epsilon\cdot\nabla\phi\). The last integral tends to zero by strong \(L^2\) convergence and weak convergence of the corrector gradients. The first is \(c_\epsilon\) times the sum of the spherical averages of \(v_\epsilon\phi\) at radii \(b_\epsilon\), by harmonicity and the zero inner trace. Replacing those spherical averages by the corresponding cube averages costs \(O(\epsilon)\|\nabla(v_\epsilon\phi)\|_2\) in the sum with weights \(c_\epsilon\). Indeed the absolute difference of the two averages on one cube is bounded by \(C\epsilon^{-1/2}\|\nabla(v_\epsilon\phi)\|_{L^2(\text{cube})}\) by scaling the trace and Poincaré inequalities on a unit cube. Apply Cauchy–Schwarz over \(O(\epsilon^{-3})\) cubes. Their union misses only a vanishing-volume boundary band of the annulus, proving (7).

Use the exact outgoing DtN on the truncation sphere. The zero extensions of the obstacle solutions through the balls and through \(X\) lie in its \(H^1\) variational space. For any subsequence with bounded norms, take weak \(H^1\), strong volume and boundary \(L^2\) limits. Test with \(w_\epsilon\phi\) for smooth \(\phi\) vanishing near the fixed background \(X\). Such \(\phi\) are dense in its zero-trace space, allowing outer traces. The corrector is identically one near the outer sphere. Equation (7) passes the equations to the stated radial potential with the same incident plane, so its unique solution identifies the limit. To exclude unbounded norms, divide the fields by their diverging norms and apply the same argument with incident coefficients tending to zero. The limiting solution vanishes. The real energy identity for each normalized hard problem then forces its gradient norm to zero: the volume \(L^2\) terms and the outer \(L^2\) traces vanish, the real outgoing DtN form is bounded above by a constant times the squared outer \(L^2\) trace, and the normalized forcing tends to zero in the trace dual. This contradicts normalization. On a fixed annulus exterior to the entire design, interior regularity upgrades \(L^2\) convergence to smooth convergence on an intermediate sphere. Its outgoing representation proves convergence of the far fields in \(C^\infty(S^2)\).

For each individual \(\epsilon\) there are finitely many balls. Join the inner configuration by disjoint smoothly embedded arcs in a tree, using one transverse exit from \(B_c\), avoiding the fixed central gap ball. Give the arcs sufficiently small positive thickness and smooth the joins. Surround the whole connected inner body by a narrow outer collar united with \(B_c\), smoothing its single crossing. This is [the strict-nesting tube and collar construction](./resume-strict-nesting-near-walls-19.md), applied with all centers and radii fixed at this step. Its finite-tree topology gives smooth connected complete walls, connected own exteriors and strict inclusion, preserving the chosen gap ball. For each fixed finite array, the positive-width far fields tend in \(C^\infty\) to those of \(X\cup E_\epsilon\) as the widths vanish: the fixed arcs have zero three-dimensional Newtonian capacity and the collars shrink to the existing walls. The fixed-ball Mosco and outer-annulus argument in the linked proof gives this assertion for both bodies. Along, for example, \(\epsilon=1/n\), choose positive widths making the combined angular \(C^n\) error at most \(1/n\). The original connected strict pairs consequently converge in far field to their respective coated problems. Those limiting columns differ by the radial theorem, yielding the claimed positive eventual lower bound.

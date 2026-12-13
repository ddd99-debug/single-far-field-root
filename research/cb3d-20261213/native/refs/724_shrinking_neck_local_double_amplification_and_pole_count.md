# A vanishing connecting neck requires two exponentially large local quadratures and two exponentially close poles of any strictly inner matching obstacle

## Statement

Let \(D_n,C_n\) be original smooth three-dimensional sound-soft CB solids with \(\overline{C_n}\Subset D_n\), in a common fixed bounded housing. Their complete complex FF4 columns coincide for the single prescribed unit planes at \(k_n\to k>0,\ d_n\to d\). Materials, complete smooth walls and own exteriors are connected, with arbitrary topology. Let \(W_n=D_n\setminus\overline{C_n}\) and \(U_{D_n},U_{C_n}\) be the two physical totals, extended by zero through their own materials. Suppose \(O\) is a fixed bounded open set, \(K\Subset O\) is compact,
\[
      \bar D_n\cap K\ne\varnothing,\qquad
      0<\delta_n=|D_n\cap O|\longrightarrow0.
\]
Assume \(U_{D_n}\to U_0\) in \(L^2_{\rm loc}(O)\), where \(U_0\) is a free Helmholtz solution and no unit real phase \(\Re(e^{i\beta}U_0)\) vanishes identically on any component meeting \(K\). No estimate or convergence is assumed for the competitor field inside the outer material.

There is \(b>0\) such that for all sufficiently large \(n\)
\[
  \inf_{\beta\in\mathbb R}
     \big\|\Re(e^{i\beta}U_{C_n})\big\|_{L^2(W_n\cap O)}
                         \ge \exp\!\left({b\over\sqrt{\delta_n}}\right).       \tag{1}
\]
In particular both real singular values blow up *in this shrinking part* of the material of the known outer obstacle. The limiting physical field may have zeros on the entire candidate separator. If the intersection in \(O\) is contained in a bounded number of radius-\(a_n\) tubes of bounded total smooth length and a bounded number of endpoint balls of radius \(O(a_n)\), then (1) is at least \(e^{b'/a_n}\).

Suppose also the outer physical total has uniformly bounded smooth Cauchy data on one fixed enclosing sphere with a free neighborhood, as holds for the convergent outer configurations below. With some \(c,C>0\), at least two genuine scattering poles of the inner obstacle, counted with analytic multiplicity, are within \(C e^{-c/\sqrt{\delta_n}}\) of the actual \(k_n\). They need not be distinct as complex numbers. In the same FF4 convention the derivative in ordinary wavenumber of the measured-column difference of the two fixed shapes at their matching frequency satisfies
\[
 \|\partial_k(F_{C_n}-F_{D_n})(\cdot;d_n,k_n)\|_\infty
                                     \ge c e^{c/\sqrt{\delta_n}} .             \tag{2}
\]
Both estimates apply in particular to any such matching sequence in which \(D_n\) are connected thin reconnections tending in the local volume/capacity sense to separated smooth hard components with connected own exterior. Here \(O\) is a bounded gap region compactly inside their limiting fluid, and \(K\) meets all the reconnecting \(D_n\), for example a compact separator between two retained lobes inside the housing. In this application only the outer configurations are required to converge. The inner configurations may have arbitrary traps, genus and boundary scales. These are necessary conditions for exact matches, and do not assert their existence or universal exclusion.

## Proof

**The single real inequality that controls the outer wall.** Suppress \(n\) temporarily and let \(t=k_n\). At any fixed phase let \(v=\Re(e^{i\beta}U_D)\) extended through \(D\) by zero, and \(w=\mathbf1_W\Re(e^{i\beta}U_C)\) extended by zero on both sides of the shell. The inner physical field agrees with the outer one outside \(D\) by Rellich, so \(w\) has zero trace on both walls and its shell-side outer conormal equals the outer physical conormal for this phase. Set \(L_t=\Delta+t^2\). In all of \(\mathbb R^3\),
\[
               L_t|w|\ge |L_tv|,\qquad L_t|w|\ge0 .                        \tag{3}
\]
Indeed the zero extension of \(v\) has just its signed outer-wall conormal measure. The absolute value of a real homogeneous Dirichlet solution is a Helmholtz subsolution in the shell by convex regularization, and its zero extension has nonnegative boundary measures equal to the moduli of its normal derivatives. For an explicit weak argument, inside \(W\) use \(g_\epsilon(s)=\sqrt{s^2+\epsilon^2}-\epsilon\), equal to zero with derivative zero at \(s=0\). Then \(L_tg_\epsilon(w)\ge -t^2\epsilon\) inside, with no wall measure at this stage. The global limit is nonnegative. To identify the outer trace mass separately, take a smooth inward collar of either wall and integrate by parts on its inner parallel surfaces. The inward derivative of \(|w|\) converges a.e. to \(|\partial_{\nu}w|\) at the wall, with uniform bound from smoothness; where the derivative of \(w\) vanishes the same bound tends to zero pointwise. The value term tends uniformly to zero. Interior Kato positivity and nonnegative tests yield domination by this surface measure, and the other wall contributes with the same sign. The two walls are smooth and disjoint for each fixed \(n\). None of their regularity constants enter (3).

**Suppression between good spherical shells.** A nonnegative continuous \(h\) satisfying \(L_t h\ge0\) obeys, at scales \(tq\le1\),
\[
 h(x)\le C q^{-3}\int_{B_q(x)}h .
\]
This follows from the four-dimensional subharmonic ball mean of \(e^{ts}h(x)\). On a ball of radius \(R\) with \(tR<1\), \(\sup_{B_r} h\le 2\sup_{\partial B_r}h\) for \(r\le R\): divide by the smooth positive free radial solution \(\sin(t|x-x_0|)/(t|x-x_0|)\) and use the maximum principle for the resulting divergence-form subsolution.

Choose a fixed \(R>0\) with \(8R<\operatorname{dist}(K,\partial O)\), \(4R\sup k_n<1\) after ignoring finitely many indices. For every center at distance \(<R\) from \(K\) all necessary balls of radius \(3R\) lie in \(O\). Put \(h=|w|\), supported in \(\bar W\); its nonzero volume in all these balls is at most \(\delta=\delta_n\). At the outer scale the preceding ball mean and Cauchy–Schwarz give \(\sup_{B_R}h\le C_R\|w\|_{L^2(O)}\). Partition \(R/3<|x-x_0|<2R/3\) into \(N\) equal shells of width \(b_0\) comparable to \(L\sqrt{\delta/R}\), with a fixed large constant \(L\); for small \(\delta\) integer rounding changes this comparability by at most a factor two. Call a shell good if its intersection with \(\{h>0\}\) has volume at most \(\epsilon b_0^3\), for a fixed small numerical \(\epsilon>0\). At most \(\delta/(\epsilon b_0^3)\) shells fail. Since \(N=R/(3b_0)\), taking \(L\) large leaves at least \(N/2\) good shells. At any point of the middle sphere of a good shell the ball of radius \(b_0/3\) lies in that shell. The mean bound followed by the spherical maximum principle therefore gives
\[
            \sup_{B_{r-b_0/2}}h\le\tfrac12\sup_{B_{r+b_0/2}}h
\]
for its midpoint radius \(r\), on choosing \(\epsilon\) first sufficiently small. On other shells ordinary monotonicity of the nested suprema suffices. It follows that on an entire fixed neighborhood of \(K\),
\[
              |w|\le C_R e^{-c_R/\sqrt{\delta}}\|w\|_{L^2(O)},             \tag{4}
\]
uniformly in phase. This uses small three-dimensional volume alone, not regular tube cross-sections.

**Exact disappearance of a material with small \(w\) in the gap.** Suppose along some subsequence a phase \(\beta_n\) has norm in (1) at most \(e^{c_R/(2\sqrt{\delta_n})}\). Pass to convergent phases and points \(x_n\in\bar D_n\cap K\) converging to \(x_0\in K\). By (4) the corresponding \(|w_n|\) tend uniformly to zero in a fixed neighborhood of this point. The \(v_n\) converge locally in \(L^2\) to the nontrivial real analytic quadrature \(v_0\). Choose \(r>0\) so small that \(B_{5r}(x_0)\) is inside that neighborhood and \(5r\sup k_n<1\). Some directional derivative \(\partial_e^p v_0\), \(p\ge0\), has absolute value at least \(3c>0\) throughout \(B_{4r}\), after a further shrink: take a direction nonzero on its first nonzero Taylor polynomial. Larger \(R,c_R\) above were chosen independently of this shrink.

If \(H_s\) is the free \(L_t\)-harmonic replacement of \(v_n\) on \(B_s(x_0)\), \(s\le3r\), then
\[
              \|H_s-v_n\|_{\infty,B_s}\le C\sup_{\bar B_s}|w_n|.           \tag{5}
\]
Indeed let \(h_s\) have free solution data \(|w_n|\) on the sphere. Inequality (3) and the ball maximum principle applied to \(\pm(v_n-H_s)+|w_n|-h_s\) show \(|v_n-H_s|\le h_s-|w_n|\). Positivity and the radial comparison function bound \(h_s\) by \(C\sup_{\partial B_s}|w_n|\). The continuous traces are sufficient by approximation for the free low-frequency Dirichlet ball problem.

Here are the needed small-volume iterations so (5) is effective also at critical zeros. For concentric \(B_{s-h}\subset B_s\) in \(B_{4r}\), with \(|D_n\cap B_s|\le d_0\) sufficiently small and \(|w_n|\le1\) in \(B_{4r}\), the local ball mean with radius \(L_0d_0^{1/3}\) bounds the supremum one such step inside by at most half the preceding supremum, for fixed large \(L_0\). Hence
\[
             \sup_{B_{s-h}} |w_n|\le C\exp(-c'h/d_0^{1/3}).               \tag{6}
\]
At a fixed large \(n\) start with \(d_0=\delta_n\), \(R_0=2r\), \(s_{-1}=3r\). By (5) and (6) with a buffer \(r\), \(H_{s_{-1}}-v_n\) is bounded by \(E_{-1}=C e^{-c'r/d_0^{1/3}}\). Since \(H_{s_{-1}}\) converges to \(v_0\) in local \(L^2\), constant-coefficient interior regularity at \(k_n\to k\) gives convergence in \(C^p(B_{2r})\). Thus its selected derivative has absolute value at least \(2c\). Define \(d_j=d_0^{2^j}, h_j=d_j^{1/6},s_j=R_j-h_j/2,R_{j+1}=R_j-h_j\). For small \(d_0\) their total shrink is \(<r/2\). Inductively assume \(|D_n\cap B_{R_j}|\le d_j\). Equations (5),(6) give error \(E_j=C e^{-c'd_j^{-1/6}}\) in \(H_{s_j}-v_n\) on \(B_{s_j}\), adjusting fixed constants. The two consecutive replacements solve the same free equation, so their selected derivative differs on \(B_{R_{j+1}}\) by at most \(C_p h_j^{-p}(E_{j-1}+E_j)\). The sum of all such bounds tends to zero as \(d_0\to0\), since from \(j\ge1\), \(h_j=d_{j-1}^{1/3}\) and exponential decay dominates every stated power. The preceding free derivative bounds consequently stay \(\ge c\) for every step.

On the material \(D_n\) the function \(v_n\) is exactly zero. All of \(D_n\cap B_{R_{j+1}}\) therefore lies where \(|H_{s_j}|\le E_j\). For \(p\ge1\) this sublevel has volume at most \(C E_j^{1/p}\): slice along \(e\), select \(p+1\) points in any one-dimensional sublevel of measure \(\ell>0\) separated by \(\ge c_p\ell\), and compare their divided difference bound \(C_pE_j/\ell^p\) with \(|\partial_e^pH_{s_j}|/p!\ge c/p!\). Integrate over the transverse disk. For \(p=0\) the sublevel is empty when \(E_j<c\). Thus the material volume there is at most \(d_j^2=d_{j+1}\), closing the induction. On the fixed \(B_{3r/2}\) the volume vanishes for this very index \(n\), as \(j\to\infty\). Its open material, hence its closure on \(B_r\), is absent, contradicting \(x_n\to x_0\). This proves (1) with any suitably reduced \(b>0\). The tube rate uses the elementary bound \(C a_n^2\) for a bounded number of tubes with bounded total length (more generally the same volume bound suffices).

**Two poles, without assuming normality of the outgoing resolvent.** On a fixed free enclosing sphere \(\Gamma=\partial H\) let \(T_z\) be its exterior outgoing DtN. Put \(X_C=\{u\in H^1(H):u=0\ {\rm q.e.}\text{ on }\bar C\}\), \(Y=L^2(H)\oplus L^2(\Gamma)\), \(Ju=(u,\gamma u)\). For the uniform coercive form \(a_*(u,h)=\int_H(\nabla u\cdot\nabla\bar h+u\bar h)-\langle T_i\gamma u,\gamma h\rangle\) on \(X_C\), set \(Q_C=J a_*^{-1}J^*\) as an operator on \(Y\). It is self-adjoint and positive, and these operators have compact closure in norm: the images of their unit balls lie in one compact set by uniform coercivity and compactness of both \(H^1(H)\hookrightarrow L^2(H)\) and the trace to \(L^2(\Gamma)\). Approximate that compact set by a common finite-dimensional projection on the left and by self-adjointness on the right. The inhomogeneous truncated equation at \(z\) with boundary forcing \(g\) and no volume forcing reads
\[
  P(Q_C,z)Ju=Q_C(0,g),\qquad
  P(Q,z)=I-Q\,\operatorname{diag}((1+z^2)I,T_z-T_i).
\]
Here \(T_z-T_i\) is holomorphic of bounded order on \(L^2(\Gamma)\) on a connected complex neighborhood linking \(i\) and the compact positive band, avoiding enclosing-sphere DtN poles. This follows directly from the spherical outgoing Hankel multipliers, whose common leading term is \(-(\ell+1)/R_H\) with uniform \(O((1+\ell)^{-1})\) remainder on compact regular frequency sets. Every such pencil is identity at \(i\), hence analytic Fredholm and of finite type at its isolated characteristic values. For actual obstacles the characteristic values near the band are exactly their exterior resonances with analytic multiplicity, by the outgoing gluing at \(\Gamma\). Invertible analytic changes of variables in this truncation preserve multiplicity, equivalently count by the local Schur determinant. A nonzero singular part cannot disappear in the volume resolvent: interior volume test loads pair densely with the adjoint solution space and the exterior spherical continuation is unique. The fixed smooth obstacle has no characteristic point on the positive real axis by outgoing uniqueness or in the upper half of the near-positive neighborhood by self-adjointness.

Take the two real quadratures of \(U_{C_n}\), a complex two-dimensional solution span. On the sphere their full Cauchy data are those of the same quadratures of \(U_{D_n}\), hence their truncated boundary loads \(\partial_\nu u-T_{k_n}\gamma u\) are uniformly bounded on unit coefficient vectors. The real Gram estimate (1) holds also with complex coefficients for these two real functions, by separating real and imaginary parts of the coefficients. Thus \(P(Q_{C_n},k_n)\) has a two-dimensional subspace on which its norm on unit vectors is at most \(C\epsilon_n,\ \epsilon_n=e^{-b/\sqrt{\delta_n}}\).

We provide the uniform two-root step. Near any limit \((Q_*,k_*)\) in the compact norm-closure times the positive band, take a fixed finite-dimensional Schur reduction of the Fredholm pencil with invertible complement; equivalently split kernel and cokernel at the base point and invert the complementary block. The changes of variables and their inverses have locally uniform bounds and are analytic in \(z\). The two-dimensional small-residual subspace projects injectively onto the finite block with inverse bounded there: in the diagonalized pencil its invertible-complement component is \(O(\epsilon_n)\) times the full norm. Consequently the finite square matrix \(S_n(k_n)\) has two singular values at most \(C\epsilon_n\). Its matrix entries and first \(z\)-derivatives remain bounded on a fixed smaller disk. The singular value product for its determinant and the one-column derivative formula (or the cofactor matrix) give
\[
              |\det S_n(k_n)|\le C\epsilon_n^2,\qquad
              |(\det S_n)'(k_n)|\le C\epsilon_n .
\]
An invertible limiting pencil cannot occur along such a sequence. On a fixed disk about a singular base frequency isolating its limiting determinant zero of order \(p_0\), nearby determinants have exactly \(p_0\) roots counted with multiplicity by Rouché. Divide out their monic product. On a smaller disk the remaining unit factor \(g_n\) and its reciprocal and derivative have uniform bounds, by boundary bounds (the roots are in the smaller concentric subdisk), maximum principles and Cauchy. Finite covering of the compact product of all limiting \(Q\) and the frequency band gives a common finite upper bound \(p\ge2\) for all orders used, with uniformly available smaller neighborhoods.

To see why two roots are close, put \(s=\epsilon_n^{1/(2p)}\). If no root is within \(s\) of \(k_n\), the determinant is at least \(c s^{p_0}\), impossible. If just one simple root \(z_1\) is within \(s\), set \(G(z)=g_n(z)\prod_{j>1}(z-z_j)\). At \(k_n\), \(|G|\ge c s^{p_0-1}\) and \(|G'/G|\le C+p/s\). The determinant bound gives \(|k_n-z_1|\le C\epsilon_n^2/s^{p_0-1}=o(s)\). Hence \(|(\det S_n)'(k_n)|=|G||1+(k_n-z_1)G'/G|\ge c s^{p_0-1}/2\), contradicting the derivative bound. This proves the two-pole assertion. The argument uses the analytic determinant derivative in addition to the ordinary one-pole inverse estimate.

**Ordinary frequency slope.** Keep the geometries and \(d_n\) fixed when differentiating in the physical wavenumber. For a nested equal pair the exact real Green identity in FF4 is
\[
 H(d_n)-{ik_n\over8\pi^2}\int_{S^2}H\,\bar F_n
          =2k_n\int_{W_n}|U_{C_n}|^2,\qquad
               H=\partial_k(F_{C_n}-F_{D_n})|_{k_n}.
\]
Indeed on the shell \(L_{k_n}\partial_k U_C=-2k_n U_C\); the inner-wall terms vanish. On the exterior of \(D\) the difference of the derivatives is outgoing and free because the undifferentiated two Cauchy traces coincide on an enclosing sphere, which cancels differentiated outgoing kernels. Green against the common conjugate total on this exterior converts the shell outer boundary term into the stated forward value minus the outgoing–conjugate outgoing flux. The factor is \(ik_n/(8\pi^2)\) for \(s=e^{ik_n r}F/(4\pi r)+O(r^{-2})\). Uniform enclosing Cauchy bounds control \(\|F_n\|_{L^1}\) by the same free sphere representation. Applying (1) proves (2).

For the reconnection application the volume/capacity hypotheses are that every compact in the limiting solid interiors has vanishing uncovered volume and every compact in their fluid meets the varying material in capacity tending to zero. They imply convergence of the zero-extended outer solutions on each fixed ball in the local \(L^2\) norm and smooth bounded Cauchy data on a material-free enclosing annulus. One proof uses Mosco recovery by capacitary cutoffs for tests away from the smooth limiting walls, weak vanishing in the limiting material interiors by volume, and the outgoing truncation's uniform Gårding inequality and its unique limiting exterior solution. Interior elliptic estimates on the free annulus then give the Cauchy bounds. In its connected fluid every limiting real quadrature is nontrivial by the plane asymptotics. The thin-gap assumption on \(O\) follows by the isocapacitary volume bound when its closure is compactly contained in the limiting fluid. Connectivity across a separator supplies the intersections with \(K\).

For provenance, exact-local-clearance-through-limiting-nodal-sets.md develops the two-sided small-volume iteration when **both** fields converge. Here only the outer has a convergent field, and any suppressed *single* competing quadrature would remove the solid itself. Native 47-EX1 uses the good radial shells for a first-eigenvalue housing threshold; the argument here instead uses the disappearing outer material on an arbitrary local separator, without restrictions on the spectrum of its lobes. The compact-pencil setup is also given in bounded-hard-feedback-resonance-distance-v2.md and bounded-housing-pole-count-and-plane-coupling.md.

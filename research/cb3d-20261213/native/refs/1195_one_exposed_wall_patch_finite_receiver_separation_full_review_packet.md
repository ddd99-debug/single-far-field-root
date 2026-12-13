# Uniform finite receiver and dilation tests from one exposed private wall patch

## Statement

Fix a dimensionless frequency interval \(I=[a,b]\Subset(0,\infty)\), \(a<b\), numbers \(0<\tau\le r\le1/8\), and a set \(P\subset S^2\) of positive surface area (in particular any nonempty open observation aperture). All bodies in the pair \(C,D\) separately satisfy the original three-dimensional smooth sound-soft CB assumptions. Place them in a common housing ball of radius \(R\). In coordinates translated to its center and divided by \(R\), suppose that after possibly exchanging their names some \(y\in\partial D\), \(|n|=1\), satisfy
\[
 B(y-rn,r)\subset D,\qquad B(y+rn,r)\subset G_C\cap G_D,\qquad
 B(y,r)\subset G_C,\quad G_j=\mathbb R^3\setminus\bar j .           \tag{1}
\]
Suppose also that inside the closed ball of radius 3 there is a continuous path from \(y+rn\) to the sphere of radius 2, all of whose points are at least \(\tau\) from \(\bar C\cup\bar D\). No global two-sided ball condition, outer area bound, topology bound or trapping bound is assumed. The joint fluid may have bounded components.

There exist one finite set of ordinary receiving directions \(\Theta\subset P\), an integer \(N\ge1\), and \(c>0\) depending only on \(I,r,\tau,P\). For each pair of this class and every prescribed incident direction \(d\in S^2\) there are at most \(N\) real centers \(E\subset I\) such that at every \(x\in I\)
\[
 \frac1R\max_{\theta\in\Theta}
    \left|F_C(\theta;d,x/R)-F_D(\theta;d,x/R)\right|
       \ge c\,\min(1,{\rm dist}(x,E))^N.                            \tag{2}
\]
The incident coefficient is one and \(F\) has the \(e^{ikr}/(4\pi r)\) normalization. The finite receivers work for the whole class and all \(d\); centers can vary. Hence any \(N+1\) distinct frequencies in dimensionless units with minimum spacing \(\ell\) give a maximum discrepancy at least \(c\min(1,\ell/3)^N\) in these units. On at least half of any interval \(J\subset I\) it is at least \(c\min(1,|J|/(4N))^N\). At the single prescribed positive \(k_0\) the same statements apply to simultaneous shape dilations \(tC,tD\), with \(x=tk_0R\) and dimensional discrepancy multiplier \(tR\). None of these estimates excludes an isolated center.

For every fixed pair of *distinct* original bodies such an exposed patch and access path exist at some individual \(r,\tau>0\), allowing the swap. In particular the result includes crossing pairs with equal convex hulls when their private wall patch is only reached through a curved path.

## Proof

Work at \(R=1\) about the common housing center: translation of both bodies multiplies their real-frequency far-field difference by a complex number of modulus one at each receiver. Dilation has the stated factor by the exact change of variables in the exterior equation. For the last assertion, a distinct pair of smooth regular-open materials has a point of one open material \(D\) in the other body's own fluid \(G_C\) after a possible swap. Otherwise they would have the same closure. Join this point in the connected open \(G_C\) to a point outside the housing. Follow the path until its last contact with \(\bar D\), staying thereafter in the unbounded common fluid (choose the outside endpoint and extension radially to infinity in the free region). This contact \(y\in\partial D\) lies strictly in \(G_C\). A small smooth flattening chart of \(\partial D\) there lies in \(G_C\); its local open fluid side is connected and intersects that subsequent path, so it belongs to the unbounded common component. Smoothness supplies an inner tangent ball and an outer tangent ball of the same sufficiently small radius \(r\) there, and \(B(y,r)\subset G_C\). The outer center can be joined in this common component to radius 2; stop at the first such arrival so the path stays in the radius-3 ball. A compact path in the open joint fluid has strictly positive clearance. This proves the assertion, including cases with bounded joint-fluid components.

Use the compact enclosing-sphere operator representation described explicitly in the appended proof. For convenience recall its contents. In the ball of radius 3 the fixed coercive Dirichlet form with outer DtN at \(i\) and zero material trace gives positive self-adjoint operators \(Q_A=J a_A^{-1}J^*\) on \(Y=L^2(B_3)\oplus L^2(\partial B_3)\), with \(Ju=(u,\gamma u)\). Uniform coercivity and compactness of \(J\) make their set norm-precompact. Let \(\mathcal P\) be the compact closure of all triples \((Q_C,Q_D,d)\) coming from (1) and its access path, with the bodies named in the order there. A finite union handles either naming in (2). The enclosing-sphere pencil \(I-Q L(z)\), \(L(z)=\operatorname{diag}((1+z^2)I,T_z-T_i)\), is identity at \(i\). It has a meromorphic inverse on a common connected open set containing \(i\) and a neighborhood of \(I\). The plane load gives the true boundary trace for actual bodies. For any fixed \(\theta\) use the exterior representation on \(\partial B_3\) against \(e^{-iz\theta\cdot u}\) and its normal derivative, transposing \(T_z\) bilinearly onto that smooth test. This gives a meromorphic scalar \(\mathcal F(Q,d,\theta;z)\); at \(i\) it depends continuously on all three real or operator parameters and is real analytic in \(\theta\). At \(i\) the physical scattered trace converges strongly in \(L^2(\partial B_3)\) under operator-norm convergence, including when the shapes themselves degenerate. The decaying exterior solution and its far amplitude then converge on each compact set strictly outside \(\bar B_3\) and in far amplitude. This follows from the sphere representation on the smooth kernel there, transposing the DtN, or directly from spherical harmonics.

We claim that for **every limiting triple** the two angular amplitudes at \(i\) differ somewhere in \(P\). Suppose otherwise and realize the triple by a converging sequence of actual pairs and directions. Analyticity in \(\theta\) and positive area imply that the amplitude difference of the two limits vanishes on the full sphere. A decaying exterior modified Helmholtz solution with vanishing full far amplitude vanishes identically. Indeed its spherical harmonic coefficients outside an enclosing sphere are multiples of the decaying modified spherical Bessel solutions, each with a nonzero coefficient in its leading \(e^{-|u|}/|u|\) asymptotic. Thus the two total limits agree outside the housing sphere of radius 3.

Pass to subsequences \(y_j\to y_*, n_j\to n_*\) and \(d_j\to d_*\). The compact path images in the fixed radius-3 ball have a Hausdorff-convergent subsequence with compact connected limit \(K\). It includes \(y_*+rn_*\) and a point of radius 2, by convergence of the endpoints along a subsequence. Let
\[
 O=\{|u|>1\}\ \cup\ \{u:{\rm dist}(u,K)<\tau/3\}
                 \ \cup\ B(y_*+rn_*,r).
\]
This open set is connected: the neighborhood of the connected set \(K\) is connected, contains both endpoints, and overlaps the other two open sets. Every compact subset of \(O\) is eventually in both fluids, by the path clearance, housing and convergence of tangent balls, using a finite subcover. For \(C_j\) the same holds on \(O\cup B(y_*,r)\), also a connected open set.

At \(z=i\) the fields are nonnegative with \(0\le U_{A_j}(u;i)\le e^{-d_j\cdot u}\) on their own fluids, by the drift escape formula proved in the appendix. Hence local elliptic estimates give locally uniform subsequential limits \(u_D,u_C\) solving \((\Delta-1)u=0\) on the indicated open sets. On \(\{|u|>3\}\) these limits agree from the enclosing-sphere argument. Unique continuation makes them agree throughout \(O\). On \(|u|>1\), escape monotonicity and \(\bar C_j\subset\bar B_1\) give \(U_{C_j}\ge U_{B_1}(u;d_j,i)\), which tends to a strictly positive function there. Nonnegativity and the strong maximum principle on \(O\cup B(y_*,r)\) therefore give \(u_C(y_*)>0\).

On \(B(y_*+rn_*,r)\), comparison with the inner tangent ball to \(D_j\) gives
\[
       0\le u_D(u)\le U_{B(y_*-rn_*,r)}(u;d_*,i).
\]
Indeed pointwise comparison holds before passage to the limit on every compact subset, by inclusion and the escape representation. The modified Helmholtz solution for a fixed-radius ball is continuous under translation and variation of \(d\), and is continuous with value zero at its boundary point \(y_*\). Taking \(u\to y_*\) inside the exterior tangent ball contradicts \(u_C(y_*)>0\) and the equality on \(O\). This proves the claim about limiting triples. Only the open common corridor and the local private ball for \(C\) were used.

For each triple in the compact closure choose one witnessing \(\theta\in P\). Its difference at \(i\) stays nonzero on an open parameter neighborhood by continuity. A finite subcover yields a single finite set \(\Theta\subset P\). In particular, near any fixed triple we can choose a fixed \(\theta\in\Theta\) whose relative meromorphic amplitude is not identically zero at the central triple, by meromorphic continuation from \(i\).

For each point of \(\mathcal P\times I\) regularize both pencils in a product neighborhood by finite Schur complements as in the appendix. Precisely, split off the kernel and cokernel of the central operator at the central frequency. The infinite-dimensional remaining block stays invertible, and its elimination yields a finite determinant \(h_1\) or \(h_2\), with \(h_j=1\) in the invertible case. Multiplying the respective inverse by \(h_j\) makes it holomorphic in \(z\) and continuous in \(Q\) locally, by the adjugate formula. In this chart
\(g=h_1h_2(\mathcal F_1-\mathcal F_2)\) for the chosen fixed \(\theta\) is holomorphic, continuous in all parameters and nonidentically zero at the central triple. Pick a small circle in the chart about the central frequency with no zeros of the central numerator on the circle. For nearby parameters the numerator is uniformly bounded away from zero on the circle and has a fixed number \(m\) of interior zeros by Rouché. Its quotient by the product of the monic linear factors of these zeros is bounded away from zero in the closed disk by the minimum principle and the bounded diameter. The determinants are uniformly bounded above on that disk. For each *actual* positive real frequency both original physical pencils are invertible and the local determinants nonzero.

Use a finite cover of \(\mathcal P\times I\) by the parameter neighborhoods times the real half-radius intervals from these charts. For a given actual triple collect, in all charts whose parameter neighborhoods contain it, the projected real parts in \(I\) of all numerator roots in the respective disks. If the collection is empty add \(a\). Take \(N\) at least one and at least the sum of the zero counts over the finite cover. At each \(x\in I\) some chart covers the triple and \(x\); the modulus of each of its linear factors is at least \({\rm dist}(x,E)\). Taking the minimum of the chart constants and using the maximum over the finite allowed receivers proves (2). Disjoint neighborhoods of radius \(\ell/3\) of \(N+1\) separated points cannot all contain centers. Intervals of radius \(|J|/(4N)\) about all centers cover at most half of \(J\). These observations and the exact dilation covariance give the remaining statements.


# Appendix. Sphere-pencil and drift arguments

# Uniform power-law separation of arbitrarily rough families of nested obstacles under a common dilation

## Statement

Fix \(0<s\le1\) and \(I=[a,b]\Subset(0,\infty)\), \(a<b\). Consider all pairs of original three-dimensional sound-soft bodies \(\bar C\subset D\subset B_R\) with \({\rm dist}(\bar C,\mathbb R^3\setminus D)\ge sR\). Each body has connected material, complete smooth connected one-sided wall and connected own exterior. Their geometry and topology otherwise vary freely. Use any one unit plane and any incidence \(d\in S^2\), with amplitude normalized by \(e^{ikr}/(4\pi r)\). Write
\[
 B_{C,D,d}(x)=R^{-1}\big[F_C(d;d,x/R)-F_D(d;d,x/R)\big].
\]
There are an integer \(N\ge1\) and \(c>0\) depending only on \(I,s\). For every individual pair and direction there exist at most \(N\) points \(E\subset I\) such that
\[
 |B_{C,D,d}(x)|\ \ge\ c\,\min(1,{\rm dist}(x,E))^N,\qquad x\in I.   \tag{1}
\]
The centers may include real parts of complex zeros of regularized amplitudes. In particular every selection of \(N+1\) distinct points of \(I\) of minimum spacing \(\ell\) has maximum forward discrepancy at least \(c\min(1,\ell/3)^N\) in these units. On at least half of every interval \(J\subset I\) this discrepancy is at least \(c\min(1,|J|/(4N))^N\).

At a prescribed \(k_0>0\) the same bounds apply to **single-frequency instances** obtained by simultaneous dilations \(C\mapsto tC,\ D\mapsto tD\), with \(t k_0R\in I\): the dimensional forward discrepancy at this one frequency is \(tR\,|B_{C,D,d}(t k_0 R)|\). The points in \(E\) can include the scale of an exact matching pair. The constants are uniform across shape sequences developing arbitrarily narrow apertures, unbounded curvature or trapping.

## Proof

Translation of either body leaves its forward component unchanged. Scale lengths by \(R\) to take \(R=1\) and center the housing ball at zero, so the variable \(x\) is dimensionless wavenumber. The analytic anchor is \(z=i\). For a smooth compact material \(A\), write \(h_A(y)=e^{d\cdot y}U_A(y;i)\). This is the escape probability for Brownian motion started at \(y\) with drift \(-d\) and killing on \(\bar A\). Indeed the decaying exterior solution with boundary data \(e^{-d\cdot y}\) is the ordinary Brownian first-hit expectation of these data times \(e^{-\tau/2}\). Multiplying by \(e^{d\cdot y}\) turns the exponential at the first hit into the likelihood of the constant drift. Apply the change of measure first to hits before a finite time, then let that time tend to infinity. Subtraction from the incident wave gives the escape probability.

For \(n\perp d\) unit, choose a support point \(y\in\bar C\) maximizing \(n\cdot y\). Take closed balls \(P=\bar B(y+sn/2,s/4)\) and \(L=\bar B(y-16n/s,16/s+s/8)\). Then \(P\subset D\), \(L\supset\bar C\), and \(P,L\) are disjoint. For the second inclusion use \(|u-y|\le2,\ n\cdot(u-y)\le0\) for \(u\in\bar C\). For starts outside the materials, the event of hitting \(P\) and never hitting \(L\) is included in hitting \(\bar D\) and never hitting \(\bar C\). Therefore \(h_C-h_D\ge h_L-h_{L\cup P}\). Evaluating at \(rd\) and multiplying by \(4\pi r\) makes the limit at infinity the difference of the respective forward amplitudes at \(i\). The decaying solution \(U_L-U_{L\cup P}\) is positive on \(\partial P\), zero on \(\partial L\), and positive in their common connected exterior. Positivity on \(\partial P\) follows from the strong maximum principle for \(U_L\) and its escape representation. Comparison outside a larger sphere with the positive radial decaying Yukawa solution of constant boundary value \(\min(U_L-U_{L\cup P})>0\) there gives a strictly positive forward difference at infinity. All these model configurations differ only by rigid motions carrying \(d\) along; common translation leaves the forward amplitude unchanged. Hence
\[
                   F_C(d;d,i)-F_D(d;d,i)\ \ge\ \gamma(s)>0           \tag{2}
\]
uniformly in the pair and the direction.

We give the analytic compactness argument, including degenerating geometries. Take a fixed ball \(B=B(0,3)\) and \(\Sigma=\partial B\). On \(X_A=\{v\in H^1(B):v=0\text{ quasi-everywhere on }\bar A\}\), using zero extension of Dirichlet functions, let \(T_z\) be the outgoing exterior sphere Dirichlet-to-Neumann operator in the radially outward direction. Use the fixed coercive Hermitian form
\[
 a(v,w)=\int_B(\nabla v\cdot\nabla\bar w+v\bar w)
                      -\langle T_i\gamma v,\gamma\bar w\rangle .
\]
Here the last notation denotes the bilinear distribution pairing against the conjugate trace; \(T_i\) is negative self-adjoint. On \(Y=L^2(B)\oplus L^2(\Sigma)\) put \(Jv=(v,\gamma v)\), compact by the interior and trace compact embeddings. Define \(Q_A f=Jv\), where \(v\in X_A\) solves \(a(v,w)=(f,Jw)_Y\) for all \(w\in X_A\), with inner product linear in the first variable. Every \(Q_A\) is positive self-adjoint. By uniform coercivity their images of the unit ball are collectively relatively compact in \(Y\). For each accuracy one finite-dimensional orthogonal projection approximates all outputs uniformly. Self-adjointness gives the same input approximation. Compression to that finite-dimensional space proves operator-norm precompactness. Let \(\mathcal P\) be the compact closure of the triples \((Q_C,Q_D,d)\) under the indicated clearance condition and \(d\in S^2\).

Choose a connected complex open region containing \(i\) and a neighborhood of \(I\), avoiding zero and all outgoing DtN poles of the enclosing sphere. This can be done by a path in the upper half-plane and a thin neighborhood of the compact positive band. On compact subsets the spherical harmonic eigenvalues of \(T_z\) are
\(z(h_\ell^{(1)})'(3z)/h_\ell^{(1)}(3z)=-(\ell+1)/3+O(1/(\ell+1))\) at large degree, locally uniformly by the fixed-argument large-order Hankel expansion. Thus \(T_z-T_i\) is bounded holomorphic on \(L^2(\Sigma)\); \(T_z\) itself acts holomorphically from \(H^1(\Sigma)\) to \(L^2(\Sigma)\). Put
\[
 L(z)=\operatorname{diag}((1+z^2)I,T_z-T_i),\quad P_Q(z)=I-Q L(z),\quad
 e(z,d)=(0,\partial_\nu p_z-T_z\gamma p_z),\quad p_z=e^{izd\cdot y}.
\]
At actual pairs, the weak equation and the outgoing boundary condition for the scattered field give \(J U_A=P_{Q_A}(z)^{-1}Q_A e(z,d)\) wherever the pencil is invertible. At every positive real \(z\) it is invertible by the exterior homogeneous Dirichlet uniqueness, using connectedness of the own fluid. Each compact limiting operator \(Q\) gives an analytic Fredholm pencil with \(P_Q(i)=I\), hence a meromorphic inverse in the chosen region, with only isolated poles of finite rank.

The forward amplitude there is a scalar meromorphic functional of this inverse. For the scattering trace \(u_\Sigma=(J U_A)_\Sigma-\gamma p_z\), use the exterior representation
\[
 F_A(d;d,z)=\int_\Sigma u_\Sigma\,[\,\partial_\nu e^{-izd\cdot y}
                                             -T_z(e^{-izd\cdot y})\,]\,dS .
\]
The DtN has been transposed bilinearly onto the smooth test, justified by spherical harmonic expansion in a real basis. The resulting functional is bounded on \(L^2(\Sigma)\), holomorphic in frequency and continuous in real \(d\). This defines \(\mathcal F(Q,d;z)\) for limiting operators too. In particular it depends continuously on \(Q,d\) at \(i\); (2) gives a nonzero difference for every triple in \(\mathcal P\). The difference is therefore never identically zero as a meromorphic function, even near a positive frequency at which a limiting pencil has a pole. This use of one positive imaginary anchor prevents loss of the argument at rough limits.

At \((Q_C^0,Q_D^0,d_0,x_0)\in\mathcal P\times I\) work in a small complex disk about \(x_0\). For either pencil at the central point, split its domain into kernel and orthogonal complement and its target into range and orthogonal complement of range. The block between the infinite-dimensional complements is invertible and remains so in a product neighborhood of operator and frequency. Elimination gives a finite square Schur complement, since the index is zero. Its determinant \(h_Q(z)\), equal to one if the pencil was invertible, is holomorphic in \(z\), continuous in \(Q\). The operator \(h_Q(z)P_Q(z)^{-1}\) extends holomorphically through all zeros in this neighborhood by the adjugate formula and the bounded eliminated blocks. The extensions also depend continuously in operator norm on \(Q\). Thus on this product chart
\[
 g(Q_1,Q_2,d;z)=h_{Q_1}(z)h_{Q_2}(z)
             [\mathcal F(Q_1,d;z)-\mathcal F(Q_2,d;z)]
\]
extends holomorphically and continuously in the parameters. At the central parameters \(g\) is not identically zero by (2) and meromorphic continuation, since neither local determinant is identically zero. Pick a smaller circle centered at \(x_0\) on which \(g\) is nonzero throughout. Shrink the parameter neighborhood so that \(|g|\) is uniformly bounded below on that circle, both determinants are uniformly bounded above on the closed disk, and the number \(m\) of zeros inside, with multiplicity, stays fixed by Rouché. Factor \(g(z)=w(z)\prod_{j=1}^m(z-\alpha_j)\) in the disk. The zero-free \(w\) has a uniform lower modulus bound by the minimum principle, since on the circle each distance factor is at most its diameter. The same argument works for \(m=0\).

Cover the compact \(\mathcal P\times I\) by finitely many such products, using the open real central half-disk interval in each. For any actual triple, and for every chart containing that triple in its parameter neighborhood, project the real parts of all its numerator roots in the disk onto the closed interval \(I\). Collect the resulting centers in \(E\); one may add \(a\) if it is empty. Let \(N\) be at least one and at least the sum of the zero counts of all charts. At any real \(x\in I\) some such chart covers \(x\). On the real axis actual denominators have no zero. Each \(|x-\alpha_j|\) is bounded below by the distance to \(E\). Dividing the estimate for \(g\) by the uniform upper bound on the determinant product and taking the minimum over the finite chart constants proves (1); use \(\min(1,{\rm dist})\) to pass from \(m\) to \(N\).

Disjoint intervals of radius \(\ell/3\) about \(N+1\) separated points cannot all contain a center. Removing intervals of radius \(|J|/(4N)\) about all centers discards at most \(|J|/2\) in \(J\). These yield the two quantitative conclusions. Finally the exact scale covariance \(F_{tA}(\theta;d,k_0)=tF_A(\theta;d,tk_0)\) follows by the change \(x=t y\) including the spherical-wave denominator. It gives the same-frequency dilation assertion. The norm-compact operator representation here is the enclosing-sphere construction in bounded-hard-feedback-resonance-distance-v2.md; the new use is the uniformly nonzero relative numerator, including at limits of pairs of those operators.

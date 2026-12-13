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

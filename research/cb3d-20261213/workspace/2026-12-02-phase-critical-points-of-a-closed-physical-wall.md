# Extremal phase points and the genus of a closed secondary Dirichlet wall

Use the field, reduced set \(Z\), and real one-form \(\omega=\frac12\operatorname{Im}(\bar\chi\,d\chi)\) of the [spanning-surface and Hessian proof](./2026-12-02-vortex-spanning-surfaces-and-hessian-at-a-common-wall.md). Fix the reference, the wavenumber and the unit incident plane. Let \(M\) be any smooth connected closed embedded zero wall of the total field inside the true exterior. The statements below cover walls disjoint from \(Z\). This is automatic if every point of \(Z\) has original real differential \(\operatorname{rank}D(\Re U,\Im U)=2\).

The map \(\chi|_M\) is nonconstant on every open part of \(M\). On a wall patch write \(U=tW\) in signed distance. Where \(q=W|_{t=0}\ne0\), \(\chi=q/\bar q\) on \(M\) and \(\omega\) is tangent. Points with \(q\ne0\) are relatively dense by Cauchy uniqueness. If \(\chi\) were constant on a relative disk, some fixed nonzero real quadrature of \(U\) would have both Dirichlet and normal traces zero on a smaller disk. Its zero extension across that disk solves the same Helmholtz equation, and unique continuation would make that quadrature zero on the connected true exterior. This contradicts the unit plane at infinity.

Suppose all the periods of \(\omega|_M\) vanish, as happens automatically when \(M\) is spherical. A real phase lift on \(M\) has distinct global maximum and minimum points. Both are ambient stationary points of \(\omega\), since \(\omega\) is tangent to \(M\). At either point write \(D\) for the Hessian of a local real phase; if its three eigenvalues are distinct and nonzero, use orthonormal eigen-coordinates with the leading real common factor
\[
               P_m=c\prod_{i\in I}x_i,\qquad
               \sum_i\lambda_i+2\sum_{i\in I}\lambda_i=0 .
\]
The tangent plane of \(M\) is one of the planes \(x_i=0\), \(i\in I\): smoothness gives \(P_m|_{T M}=0\), and a plane contained in a finite union of planes is one of them. The tangential Hessian of the phase at the extremum is the restriction of \(D\), because the ambient gradient is zero. At a minimum the two tangential eigenvalues are positive; at a maximum they are negative. If \(i\) is the index of the normal coordinate,
\[
 \lambda_i=-\tfrac13\sum_{j\ne i}(1+2\mathbf1_{j\in I})\lambda_j,
 \qquad
 \operatorname{tr}D=\tfrac23\sum_{j\notin I}\lambda_j .
\]
In particular the normal eigenvalue has the opposite sign to both tangential eigenvalues. The trace is positive at the minimum and negative at the maximum for \(m=1,2\). For \(m=3\) the trace is zero, and the leading nodal cone consists of three mutually orthogonal planes. The conclusion allows one extremum to be a triple crossing and the other to have lower order. Repeated or zero eigenvalues remain an explicitly detectable alternative to this classification.

There is also a genus count that does not assume a phase lift on \(M\). Suppose the ambient stationary points of \(\omega\) at zero amplitude in \(G\setminus Z\) form a finite set \(P\) and their Hessians have distinct nonzero eigenvalues. For every such \(M\), with genus \(g\),
\[
       2-2g=\sum_{x\in M\cap P}
                 \operatorname{sign}\Big(\prod_{j\ne i(x)}\lambda_j(x)\Big),
       \qquad |2-2g|\le |P|.
\]
Here \(i(x)\) belongs to the subset \(I(x)\) obtained from the fixed local vanishing polynomial. At an ambient stationary point on \(M\), the Hessian restricted to its tangent plane is nondegenerate as above. The displayed sign is therefore precisely its Poincaré–Hopf index on \(M\), proving the identity. For an analytic original wall, finiteness follows already if the set \(P\) is discrete in \(G\): in a compact neighborhood covering the original wall the physical field extends analytically, and local reduced charts express \(P\) as a subanalytic set by nonvanishing denominators and analytic equations. Outside a sufficiently large ball the incident plane prevents stationarity. A relatively compact subanalytic set has finitely many connected components in this setting, including at the original wall. Thus these conditions can be checked using one physical field, independently of a proposed genus.

All the allowed simple-spectrum Hessian configurations are realized by exact local Helmholtz fields. Given \(k>0\), a nonempty \(I\), and real \(\lambda_i\) with \(\sum_i(1+2\mathbf1_{i\in I})\lambda_i=0\), choose \(c_i\in\mathbb C\) with
\(\operatorname{Im}c_i=-(1+2\mathbf1_{i\in I})\lambda_i\) and \(\sum_i c_i=k^2\). Set
\[
 f_i(x_i)=
 \begin{cases}
 \sin(\sqrt{c_i}x_i)/\sqrt{c_i},&i\in I,\\
 \cos(\sqrt{c_i}x_i),&i\notin I.
 \end{cases}
 \qquad U(x)=\prod_{i=1}^3 f_i(x_i).
\]
At \(c_i=0\) use the entire limiting expressions. The product solves \((\Delta+k^2)U=0\). After division by \(h=\prod_{i\in I}x_i\), the quotient has value one, zero phase gradient, and phase Hessian \(\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)\) at the origin by the quadratic Taylor coefficients. This realizes also the triple-crossing exception at a tangential phase extremum. These fields test the local rigidity; the global one-plane radiation condition and compact-wall topology enter the preceding conclusions separately.

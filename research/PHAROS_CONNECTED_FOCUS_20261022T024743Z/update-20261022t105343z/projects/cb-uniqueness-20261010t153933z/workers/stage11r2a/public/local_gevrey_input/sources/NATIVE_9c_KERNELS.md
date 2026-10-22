## 2. Full Green kernel, transpose reciprocity, and the far-field kernel

Write \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\). For \(z\in G\), define
\[
G_D(x,z)=\Phi_k(x-z)-\mathcal P_D[\Phi_k(\cdot-z)|_\Gamma](x).
\tag{2.1}
\]
The fixed inverse and local boundary estimates show joint smoothness
away from pole collisions, including up to a smooth boundary in a
variable separated from the other variable. Bilinear Green's identity
on a truncated exterior with small pole balls removed gives
\[
G_D(x,z)=G_D(z,x).
\tag{2.2}
\]
The inner-wall values are zero. At the outer sphere the leading
\(ik\)-products of two outgoing fields cancel WITHOUT conjugation and
the remaining integral tends to zero. The pole terms have the same
coefficient because \((\Delta+k^2)\Phi_k=-\delta\).

The same calculation for two smooth outgoing Dirichlet fields gives
\[
\int_\Gamma f\Lambda_Dg\,dS
=\int_\Gamma g\Lambda_Df\,dS.
\tag{2.3}
\]
This is transpose symmetry, not self-adjointness. In particular the
distribution kernel \(K\), with respect to physical area, is symmetric.

Green representation with (2.1) yields
\[
\mathcal P_D f(x)=\int_\Gamma P_y(x)f(y)\,dS_y,
\qquad P_y(x)=\partial_{\nu_y}G_D(x,y).
\tag{2.4}
\]
The sign is positive: the outward fluid normal on the inner wall is
\(-\nu\), while the Green equation has right-hand side \(-\delta\).
If \(f\) is supported away from \(y\), the integration in (2.4) is
separated when taking the normal trace at \(y\). It follows that
\[
K(y,z)=\partial_{\nu_y}\partial_{\nu_z}G_D(y,z),\qquad y\ne z.
\tag{2.5}
\]
This formula does not specify the diagonal finite-part distribution.

For fixed \(x\) in a compact subset of the closed exterior, including
any fixed number of boundary derivatives, (2.1) gives
\[
G_D(x,R\omega)=\frac{e^{ikR}}{4\pi R}
 \{U_D(x;-\omega)+O(R^{-1})\}.
\tag{2.6}
\]
Indeed the free fundamental solution and its whole-wall trace have
the leading plane \(e^{-ik\omega\cdot x}\); the bounded correction
map takes its trace to the corresponding scattered correction. The
remainder is bounded in any chosen smooth data norm before applying
the inverse. Differentiating at \(x=y\in\Gamma\), and using (2.2),
gives the FF4 amplitude
\[
Q(\omega,y)=\partial_\nu U_D(y;-\omega),\qquad
P_y(R\omega)=\frac{e^{ikR}}{4\pi R}Q(\omega,y)+O(R^{-2}).
\tag{2.7}
\]
All mixed derivatives in \(\omega,y\) exist and are continuous, by
the fixed inverse applied to the smooth family of plane traces. Thus
\(Q\in C^\infty(\mathbb S^2\times\Gamma)\). Taking far fields in
(2.4), or taking the limit uniformly in its boundary variable, gives
\[
(\mathcal A_Df)(\omega):=F_{\mathcal P_Df}(\omega)
=\int_\Gamma Q(\omega,y)f(y)\,dS_y.
\tag{2.8}
\]
The other plane directions in (2.6)–(2.7) are only definitions used to
calculate the mathematical kernel. No observation or control beyond
the original \(p\) is introduced.



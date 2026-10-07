Part A: no critical error or proof gap identified after checking Sections 1–8 in textual order. This is an independent mathematical audit, not numerical or formal certification.

1. **Full-boundary representation and differentiable expansion.** For the exterior domain, the normal on its obstacle boundary is \(-\nu\). Outgoing Green representation therefore gives
   \[
   s(x)=\int_{\partial D}\bigl(s\,\partial_\nu\Phi-\Phi\,\partial_\nu s\bigr)\,dS.
   \]
   Substituting \(s=-p\) and \(\partial_\nu s=q-\partial_\nu p\) leaves \(-\int\Phi q\), because Green’s identity for the entire incident solution on \(D\) makes the other two terms cancel. The sign in (1) is correct. Smooth compact boundary ensures finite surface measure and bounded \(q\), including disconnected components.

   The removable quotient can explicitly be written
   \[
   \frac{\sigma-1}{z}
   =\frac{-2\eta\cdot y+z|y|^2}{\sigma+1}.
   \]
   Choosing \(|z|\sup_{\partial D}|y|<1/2\) keeps the square-root argument uniformly positive. This proves the claimed common smooth extension and uniform derivative bounds. Differentiating the integral is justified. The exact expansion, normalization and far-field formula (2)–(3) follow.

2. **Outgoing Killing derivative.** The condition \(\omega\times d=0\) annihilates the incident contribution after subtracting \(ik\beta\). The Helmholtz commutator vanishes by skew symmetry. Independently,
   \[
   \partial_r\!\left(e^{ikr}r^{-1}a(1/r,\eta)\right)
   =e^{ikr}r^{-1}\bigl(ik a-z a-z^2a_z\bigr).
   \]
   Combining this with the stated polar decomposition gives (6) exactly, with the correct signs and powers. Formula (8) follows by another radial derivative. Thus \(W=O(r^{-1})\), has a uniform \(O(r^{-2})\) Sommerfeld residual, and has far field \(T_XF\). The rotational coefficient causes no omitted growth term.

   Zero far field gives \(W=0\) outside a ball by Rellich; constant-coefficient unique continuation propagates this through the connected \(G\). The converse follows from its expansion.

3. **Boundary zero extension and density.** On a patch with \(U=\partial_\nu U=0\), the zero extension has no distributional interface term: Green’s identity produces only \(U\partial_n\psi-\psi\partial_nU\), and both traces vanish. Distributional elliptic regularity and analyticity of Helmholtz solutions apply despite the merely smooth interface. Vanishing on the open \(D\) side then implies local vanishing and, by connectedness, global vanishing of \(U\), contradicting its nonvanishing incident term at infinity.

   Consequently \(q\ne0\) is open dense on the entire boundary. Zero Dirichlet trace gives \(\nabla U=q\nu\), so \(W=(X\cdot\nu)q\) on the boundary. Division is used only where \(q\ne0\); continuity supplies tangency everywhere. No pointwise nonvanishing or analytic-boundary assumption is hidden.

4. **Complete flow.** The affine formula satisfies \(a_t'=R_tb=Aa_t+b\), the group law and inverse formula for all real \(t\). A smooth tangent vector field on compact \(\partial D\) is complete, and ambient ODE uniqueness identifies its curves with \(\phi_t\). The inverse flow upgrades preservation to boundary equality. A point starting in \(D\) cannot reach the preserved boundary, hence cannot leave \(D\); applying the inverse yields equality of the entire open obstacle. Disconnectedness causes no problem.

5. **Covariance and signs.** Since \(a_t\cdot d=t\beta\),
   \[
   e^{ikt\beta}p(\phi_{-t}x)=p(x).
   \]
   Thus the transformed incident coefficient is exactly one. Isometric transformation of the compact-source layer proves outgoingness, and direct uniqueness identifies the physical solution. Its asymptotics give
   \[
   F_{\phi_tD}(\eta)
   =e^{ik(t\beta-a_t\cdot\eta)}F_D(R_{-t}\eta).
   \]
   The derivative is precisely \(-T_XF\). Finite field equivariance differentiates to condition 2. The optional integration argument also checks: \(a_t'\cdot\eta=b\cdot R_{-t}\eta\), so the two derivative contributions cancel for every \(t\).

6. **Bounded-flow classification and Lie algebra.** Nonzero translation has unbounded orbits. With
   \(c=(\omega\times b)/|\omega|^2\),
   \[
   \omega\times c=-b_\perp,\qquad
   \phi_t(x)=c+R_t(x-c)+tb_\parallel.
   \]
   Nonzero pitch again gives unbounded orbits. In the remaining case the motion is rotation about the stated line parallel to \(d\). The centered-phase identity is correct because
   \(c\cdot(\omega\times\eta)=b\cdot\eta\) and \(\beta=0\).
   Projection of the real annihilator space onto \(\omega=\lambda d\) has trivial kernel, proving dimension at most one and uniqueness of the continuous axis.

7. **Exact countertests and limits.** The cavity lies strictly inside the outer ball because \(1/k+1/(4k)<3/k\). Its disconnected exterior supports the specified outer-ball total field and the zero total field in \(Q\); the scattered component in \(Q\) is \(-p\), which solves Helmholtz. Its inner-boundary normal derivative is zero, its far field is the outer-ball far field, and rotations move the off-axis cavity. This correctly tests the excluded disconnected-exterior setting.

   For the translated ball, \(L_{e_3}\eta_1=-\eta_2\), so the two displayed terms are respectively \(ik a\eta_2F_D\) and \(-ik a\eta_2F_D\). The signs cancel exactly. The statements about changed incidence, modulus data, isolated symmetries and nonrigid ambiguity are valid scope restrictions.

8. **Dependencies.** The instantiated standard facts are direct sound-soft well-posedness and local smooth boundary regularity, Green representation, outgoing Rellich, analytic regularity/unique continuation for constant-coefficient Helmholtz, and smooth ODE existence/uniqueness. Their hypotheses hold here. Neither an interior nonresonance condition nor an inverse-scattering uniqueness theorem is used. The cited literature comparisons are reserved for the root’s source audit.
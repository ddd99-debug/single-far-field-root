# Original-wall conormal shape evaluation has real rank two

execution_backend: PHAROS. Author: stage11n, continuation round22.
Status: AUTHOR_UNVERIFIED; no fact_submit is authorized in this round.
This is a complete candidate proposition, not an accepted fact.

Fix \(k>0\) and \(d\in\mathbb S^2\), and set
\(p(x)=\exp(ikd\cdot x)\), with coefficient exactly one. Let
\(D\subset\mathbb R^3\) be a nonempty bounded open set whose material is
path connected, whose complete boundary \(\Gamma=\partial D\) is compact,
connected, smoothly embedded, one-sided and \(C^\infty\), and whose complete
exterior \(G=\mathbb R^3\setminus\overline D\) is connected. These are the
original legal CB hypotheses. Let \(\nu\) point from the material into \(G\).
Let \(U=p+s\) be the actual sound-soft solution on all of \(G\), with zero
trace on all of \(\Gamma\), and with \(s\) outgoing. Put
\(q=\partial_\nu U\), taking its actual fluid-side trace.

For any outgoing field \(v\), its far field \(F_v\) uses FF4:
\[
v(r\omega)=\frac{e^{ikr}}{4\pi r}F_v(\omega)+O(r^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Sphere and wall integrals use their ordinary induced area measures.

For smooth complex boundary data \(f\), let \(\mathcal P_Df\) be the full
outgoing Dirichlet solution on \(G\), and define the scalar operator
\(\Lambda_Df=\partial_\nu\mathcal P_Df\). Fix a point \(y_0\in\Gamma\)
with \(q(y_0)=0\).

For real \(h\in C^\infty(\Gamma)\), let \(\Phi_t\) be any smooth compactly
supported ambient deformation with \(\Phi_0=\mathrm{Id}\) and wall velocity
\(\partial_t\Phi_t|_{t=0}=h\nu\). For small real \(t\), put
\(D_t=\Phi_t(D)\). Let \(U_t=p+s_t\) be its actual solution for the SAME
physical-coordinate function \(p\). Denote the material-outward normal on
\(\partial D_t\) by \(\nu_t\). The pullback under consideration is the
scalar material-point pullback
\[
\widetilde q_t(y)=\nu_t(\Phi_t(y))\cdot\nabla U_t(\Phi_t(y)).
\]

**Proposed conclusion.** This pullback is differentiable in every fixed
smooth seminorm. With \(H=\operatorname{div}_\Gamma\nu\),
\[
\dot{\widetilde q}_0=-\Lambda_D(hq)-Hhq.
\tag{S1}
\]
In particular its evaluation at \(y_0\) is the real linear map
\[
\mathcal T_{D,y_0}h
=\left.\frac{d}{dt}\widetilde q_t(y_0)\right|_{t=0}
=-[\Lambda_D(hq)](y_0).
\tag{S2}
\]
For EVERY relatively open wall neighborhood \(\Sigma\) of \(y_0\),
\[
\mathcal T_{D,y_0}:
C_c^\infty(\Sigma\setminus\{y_0\};\mathbb R)\longrightarrow\mathbb C
\quad\hbox{is onto over }\mathbb R.
\tag{S3}
\]
Thus two real directions \(h_1,h_2\) may be chosen, each with support
compactly contained in \(\Sigma\setminus\{y_0\}\), such that
\[
\operatorname{Im}\bigl(\overline{\mathcal T_{D,y_0}h_1}
                              \mathcal T_{D,y_0}h_2\bigr)\ne0.
\]
Their ambient extensions can be chosen identically zero near \(y_0\).
Small deformations preserve every CB condition and the embedded topology.
No quantitative bound uniform over \(D,y_0\) or shrinking \(\Sigma\) is claimed.

The proof establishes the following carrying kernel statements internally.
Let \(G_D(x,z)\) be the outgoing Dirichlet Green kernel normalized by
\((\Delta_x+k^2)G_D(x,z)=-\delta_z\). Set
\(P_y(x)=\partial_{\nu_y}G_D(x,y)\), for \(x\in G,y\in\Gamma\), and let
\(Q(\omega,y)\) be its FF4 far field. The distribution kernel \(K\) of
\(\Lambda_D\) is symmetric under transpose, with physical area convention;
away from the diagonal it equals
\(\partial_{\nu_y}\partial_{\nu_z}G_D(y,z)\).
Its entrywise imaginary part is the smooth real symmetric kernel
\[
\operatorname{Im}_{\rm entry}K(y,z)
=\frac{k}{16\pi^2}\int_{\mathbb S^2}
      \overline{Q(\omega,y)}Q(\omega,z)\,d\omega,
\qquad
\operatorname{Im}_{\rm entry}K(y,y)>0.
\tag{S4}
\]
For an orthonormal tangent graph chart \(\kappa\) with \(\kappa(0)=y_0\),
\[
\operatorname{Re}K(y_0,\kappa(z))
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad z\to0,
\tag{S5}
\]
uniformly in direction. All operators here retain the complete original
exterior and all real-frequency resonances.

The only carrying native predecessors are `2c98210dc59fde04`, part1
(finite nonzero tangential jet of the actual \(q\)), and
`edce6d1507222d53`, part1 (smooth outgoing Dirichlet fields and their complete
FF4 skew Green pairing). The original C054 Poisson nonvanishing argument
is reproduced, with its exact historical source and review identity retained.
The local layer-parametrix argument is expanded in the proof, with the
precise Taylor primary-source scope recorded in SOURCE_SCOPE.md.

This conclusion is a pointwise rank result for real velocities on the
original wall. It asserts no spatial transversality of the present \(q\),
no parametric genericity, no same-data deformation, no full-wall inverse,
and no exclusion of an original matching pair. General N/X/CB/SC uniqueness
remains open. The odd order three in (S5) is used explicitly; no
two-dimensional analogue is asserted.

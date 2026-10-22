# Whole original-wall conormal rank proof attempt

AUTHOR_UNVERIFIED. PHAROS stage11n round22. No fact_submit authorized or called. This complete author packet is awareness, not a fact. Carrying native facts: 2c98210dc59fde04 part1 and edce6d1507222d53 part1.

## Complete file: STATEMENT.md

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


---

## Complete file: PROOF.md

# Complete author proof: original-wall conormal evaluation

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No native gate in this round.
The statement is STATEMENT.md. All local claims below are internal steps of
this one proposition, not separately asserted facts.

## 0. Fixed outgoing inverse, regularity, and the exact inputs

Use the definitions and normal in the statement. Native
`edce6d1507222d53`, part1, provides smooth complete outgoing Dirichlet
fields and, for any two such fields with traces \(f,g\), the identity
\[
\int_\Gamma\{\overline f\Lambda_Dg-g\overline{\Lambda_Df}\}\,dS
=\frac{ik}{8\pi^2}\int_{\mathbb S^2}
                   F_g\overline{F_f}\,d\omega.
\tag{0.1}
\]
Its normal is the same material-outward normal as ours; its normalization
is FF4. Native `2c98210dc59fde04`, part1, gives a finite nonzero
tangential Taylor jet of the actual \(q\) at every point of \(\Gamma\).
Only this finite-order consequence, not its stronger phase-current
conclusions, is needed in Section6.

Here are the fixed-inverse details needed when differentiating or using
interior sources. They also identify why real interior eigenfrequencies
cause no restriction. Choose \(R\) so large that the deformation is
identically the identity near and outside \(S_R\), and put
\(X=B_R\setminus\overline D\). Let
\(\mathcal V=\{u\in H^1(X):u|_\Gamma=0\}\). The full exterior-sphere
outgoing DtN, denoted \(T_R\), is diagonal in all spherical harmonics:
\[
(T_R)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},
\quad
\operatorname{Im}(T_R)_\ell
=\frac1{kR^2|h_\ell^{(1)}(kR)|^2}>0,
\quad \ell=0,1,\ldots .
\tag{0.2}
\]
The Wronskian of the real and imaginary radial solutions is \(1/z^2\),
so none of these denominators vanishes on \(z>0\). At fixed \(kR\),
\((T_R)_\ell=-(\ell+1)/R+O((\ell+1)^{-1})\). For clarity, the latter
estimate follows by factoring the exact finite outgoing expression as
\[
h_\ell^{(1)}(z)=-i(2\ell-1)!!z^{-\ell-1}e^{iz}B_\ell(z),\quad
B_\ell(z)=\sum_{m=0}^{\ell}\frac{(-iz)^m}{m!}
 \prod_{j=0}^{m-1}\frac{2(\ell-j)}{2\ell-j}.
\]
For \(\ell\ge1\), the product differs from one by at most
\(m(m-1)/(2\ell)\). The missing exponential tail is bounded using
\(m^2/\ell\ge1\) for \(m>\ell\). Thus on any fixed complex disk
\(B_\ell=e^{-iz}+O(\ell^{-1})\), with differentiated estimates from
Cauchy's formula. This gives the displayed asymptotic. The \(\ell=0\)
mode is retained separately, not discarded.

The form
\[
\mathfrak a(u,v)=\int_X(\nabla u\cdot\nabla\overline v-k^2u\overline v)
 -\langle T_R\gamma_Ru,\gamma_Rv\rangle
\tag{0.3}
\]
is Fredholm of index zero on \(\mathcal V\). Indeed, replacing \(T_R\)
by the real diagonal \(-(\ell+1)/R\) and deleting \(-k^2\) gives a
coercive form. Its gradient and positive outer trace terms control the
\(H^1\) norm: otherwise Rellich compactness gives a nonzero constant
limit with zero outer trace. The set \(X\) is connected, since exterior
paths may have excursions outside \(B_R\) replaced in the obstacle-free
spherical collar. The volume inclusion \(H^1\to L^2\) is compact, and
the difference of sphere operators is compact
\(H^{1/2}(S_R)\to H^{-1/2}(S_R)\) by its diagonal estimate.

If \(\mathfrak a(u,v)=0\) for all \(v\), taking the imaginary part at
\(v=u\) and using (0.2) kills every outer trace coefficient. Extend by
the full outgoing series; the extension vanishes outside the sphere,
and unique continuation makes \(u=0\). Hence (0.3) is invertible.
Unique continuation here is for the constant-coefficient Helmholtz
equation in its actual connected fluid; interior analyticity also follows
by making \(e^{kt}u(x)\) harmonic in four real variables. No material
region is filled with a solution.

A boundary lift and (0.3) solve any smooth boundary trace or compactly
supported volume source. The inverse bounds the \(H^1\) norm by the
appropriate data norms. Fixed-chart Dirichlet elliptic estimates give,
on a smaller collar, \(H^{N+2}\) control by \(H^N\) source and the
\(H^1\) norm. To obtain these estimates one flattens the smooth wall,
uses tangential difference quotients of a cutoff equation, and uses the
equation's nonzero second normal coefficient to recover normal
derivatives; iteration gives each finite \(N\). The same estimates apply
uniformly to a sufficiently small smooth coefficient perturbation on
these fixed charts. In particular \(\Lambda_D:C^\infty\to C^\infty\)
is continuous. These are fixed-geometry statements.

This fixed-inverse argument and the exact formulas in (0.2) are the
carrying construction of historical C054, Appendix F, reproduced at the
scope needed here. Its original proof and review identities are in
SOURCE_SCOPE.md and the preserved source text. They are not new outputs
of this round. The full proposition here remains author-only.

## 1. Actual shape derivative and the scalar material pullback

Extend \(h\nu\) smoothly in a compact tubular neighborhood of the
complete wall, using the nearest-wall projection and a normal cutoff.
For instance, for \(x=y+r\nu(y)\), use
\(V(x)=\chi(r)h(y)\nu(y)\), and extend by zero beyond the collar.
Choose \(\Phi_t=\mathrm{Id}+tV\) for small \(t\); any other smooth
deformation with the same velocity gives the same first derivative.
These are ambient diffeomorphisms, so material connectedness, wall
connectedness, exterior connectedness, and embedded topology persist.

Write \(w_t=U_t\circ\Phi_t\), \(F_t=D\Phi_t\), \(J_t=\det F_t\).
On the fixed \(X\), its variational form has coefficients
\[
A_t=J_tF_t^{-1}F_t^{-T},\qquad n_t=J_t,
\]
and the same whole outer-sphere operator \(T_R\). Its fixed load is
\[
\ell_p(v)=\langle\partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle.
\tag{1.1}
\]
It is fixed because \(p\) is fixed in physical coordinates and
\(\Phi_t\) is the identity near the sphere. The coefficients and the
form are differentiable in operator norm \(\mathcal V\to\mathcal V^*\).
The fixed inverse from Section0 and a Neumann series imply
\(w_t\) is differentiable in \(H^1\). In each fixed collar chart,
the difference-quotient equations have smooth coefficients converging
in every finite coefficient norm. Applying the estimates of Section0
to their remainders gives convergence in every fixed \(H^N\) on a
smaller collar. Finite covering and Sobolev embedding give differentiability
in every smooth seminorm up to the wall. This argument asks for no
uniform estimates over unrelated geometries.

Let \(\dot w=\partial_tw_t|_0\) and
\(v_h=\dot w-V\cdot\nabla U\). Differentiating the physical equation on
compact subsets of \(G\) gives \((\Delta+k^2)v_h=0\). Its trace is
\(-h q\), since \(w_t|_\Gamma=0\) and \(\nabla_\Gamma U=0\). Outside
\(S_R\), the original incident field has derivative zero, and the
derivative satisfies the same outgoing sphere relation. Consequently
\[
v_h=-\mathcal P_D(hq).
\tag{1.2}
\]
This is an actual derivative of the original incident problem. It is
not a choice of independent complex Dirichlet data.

The unit-normal transport is
\[
\nu_t(\Phi_ty)=\frac{F_t(y)^{-T}\nu(y)}{|F_t(y)^{-T}\nu(y)|},
\qquad \dot\nu=-\nabla_\Gamma h
\]
for the purely normal wall velocity. Differentiating the gradient
pullback gives
\[
\left.\partial_t[\nabla U_t(\Phi_ty)]\right|_0
=\nabla\dot w-(DV)^T\nabla U
=\nabla v_h+D^2U\,V.
\]
Thus
\[
\dot{\widetilde q}_0
=\partial_\nu v_h+h\partial_{\nu\nu}U
                  -\nabla_\Gamma h\cdot\nabla_\Gamma U.
\tag{1.3}
\]
In fluid Fermi coordinates the Laplacian at the wall is
\(\partial_{\nu\nu}+H\partial_\nu+\Delta_\Gamma\), with
\(H=\operatorname{div}_\Gamma\nu\). The zero trace and Helmholtz
equation therefore give \(\partial_{\nu\nu}U=-Hq\).
Combining this with (1.2) proves (S1) and (S2).

If one instead pulls back the density \(q_t\,dS_t\), its area derivative
adds \(Hhq\); that is a different convention. A tangential wall velocity
would add tangential material transport. Neither change is made here.
The scalar identities agree with the smooth normal-velocity case of
Escapil-Inchauspé–Jerez-Hanckes, arXiv:2011.10344v1, Theorem13,
(20) and (26); the derivation above specifies all transport terms
independently of the paper's material-derivative notational issues.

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

## 3. Smooth imaginary kernel and strict positivity at every wall point

Use inner products linear in the second entry. Applying (0.1) to
arbitrary smooth \(f,g\) and using (2.8) gives the weak operator identity
\[
\frac{\Lambda_D-\Lambda_D^*}{2i}
=\frac{k}{16\pi^2}\mathcal A_D^*\mathcal A_D.
\tag{3.1}
\]
The adjoint has distribution kernel \(\overline{K(z,y)}\).
By transpose symmetry (2.3), this is \(\overline{K(y,z)}\).
Consequently (3.1), tested against all smooth tensor products, is the
distribution-kernel identity
\[
\operatorname{Im}_{\rm entry}K(y,z)
=B(y,z):=\frac{k}{16\pi^2}\int_{\mathbb S^2}
                 \overline{Q(\omega,y)}Q(\omega,z)\,d\omega.
\tag{3.2}
\]
The right side is smooth on the entire product \(\Gamma\times\Gamma\).
Equality of the distribution kernels follows because smooth finite
sums of tensor products are dense in the smooth test-function topology
on this compact product. In particular the entrywise imaginary part
has no surviving diagonal singular distribution. The left side is
real and symmetric, so the right side is real and symmetric as well;
this reality is a consequence of reciprocity, not of the Gram notation
alone. Formula (3.2) is obtained first with smooth data, without
applying an energy formula directly to boundary delta functions.

We next prove that \(Q(\cdot,y)\ne0\) for EVERY fixed \(y\in\Gamma\).
This is the original C054 §2 source argument, retained explicitly
because positive semidefiniteness of (3.1) would not imply it.

In exterior Fermi coordinates \((s,t)\), \(t\ge0\), near \(y\), the
Helmholtz operator has the form
\[
L=\partial_t^2+b(s,t)\partial_t+L_{\rm tan}(s,t,\partial_s)+k^2,
\]
with smooth real coefficients. Choose real \(a_1(s)\) compactly
supported in the chart and equal to one near \(y\), and \(a_0=0\).
For an integer \(N\ge4\), choose \(a_2,\ldots,a_{N+2}\) recursively so
that the coefficients of \(t^0,\ldots,t^N\) in
\(L\sum_{j=0}^{N+2}a_j(s)t^j\) vanish. At order \(t^j\), the new
coefficient is \((j+2)(j+1)a_{j+2}\) plus already known terms. The
recursion preserves compact support in \(s\).

Multiply this polynomial by a smooth normal cutoff equal to one
near zero and extend by zero elsewhere in the exterior. The resulting
smooth compactly supported \(w\) has whole-wall trace zero and
\(\partial_\nu w(y)=1\). Its source \(f=Lw\) satisfies
\(f=O(t^{N+1})\) near the wall, with all differentiated Taylor bounds.
Let \(f_\delta\) vanish for \(t<\delta\), agree with \(f\) for
\(t>2\delta\), and use a smooth transition with derivatives bounded
by constants times \(\delta^{-j}\). Then \(f_\delta\) is supported
strictly inside \(G\), and
\[
f_\delta\longrightarrow f\quad\hbox{in }H^N.
\tag{3.3}
\]
For a derivative of order \(j\le N\), each transition term is
\(O(\delta^{N+1-j})\) on a layer of volume \(O(\delta)\); the
omitted derivatives in the inner layer obey the same estimate.

Let \(w_\delta\) be the outgoing zero-Dirichlet solution of
\(Lw_\delta=f_\delta\). The source estimate in Section0 implies
\(w_\delta\to w\) in \(H^{N+2}\) on a wall collar, hence in
\(C^1\) there. Its separated-source representation is
\[
w_\delta(x)=-\int_G G_D(x,z)f_\delta(z)\,dz.
\]
If \(P_y\) vanished identically on \(G\), differentiation at \(y\)
would give \(\partial_\nu w_\delta(y)=0\) for every \(\delta\),
contrary to the limit \(\partial_\nu w(y)=1\). Thus \(P_y\ne0\).
It is outgoing and homogeneous in its open exterior variable. If its
far field vanished, its outgoing spherical expansion outside an
enclosing ball would have every coefficient zero; unique continuation
in the connected \(G\) would make it zero everywhere. Therefore
\(Q(\cdot,y)\ne0\). From (3.2) we obtain
\[
B(y,y)=\frac{k}{16\pi^2}\|Q(\cdot,y)\|_{L^2(\mathbb S^2)}^2>0.
\tag{3.4}
\]
This proof permits \(q(y)=0\) for the original illumination and uses
no injectivity of an interior single layer.

## 4. The actual off-diagonal singularity, with its error estimate

We prove, rather than assume from a symbol alone, the directional
estimate (S5). The elementary local layer construction used here is
the one in Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal
Variants*, §2.2, equations (2.2.1)–(2.2.9), in the current author PDF
specified in SOURCE_SCOPE.md. Its local statement is: on a smooth
compact boundary the single and double layers of a Laplace fundamental
solution are pseudodifferential operators of order \(-1\), the single
layer is elliptic with symbol of magnitude \(1/(2|\xi|_g)\), and the
Green boundary identity gives the DtN symbol by a parametrix. Taylor
uses a fundamental solution of \(\Delta\) and the outward normal of a
bounded interior; ours uses \((\Delta+k^2)\Phi_k=-\delta\) and the
material-outward normal for an exterior solution. All signs and the
Helmholtz passage are derived below. Taylor's positivity/self-adjointness
of the interior Laplace DtN is not applied to our outgoing operator.

Define the boundary layers
\[
(Sf)(y)=\int_\Gamma\Phi_k(y-z)f(z)\,dS_z,\qquad
(Cf)(y)=\int_\Gamma\partial_{\nu_z}\Phi_k(y-z)f(z)\,dS_z.
\tag{4.1}
\]
The letter \(C\) here denotes only the double-layer boundary operator.
Both kernels in (4.1) are locally integrable on a smooth surface.
They satisfy
\[
S,C\in\Psi^{-1}(\Gamma),\qquad
\sigma_{-1}(S)(y,\xi)=\frac1{2|\xi|_{g(y)}}.
\tag{4.2}
\]
Here \(\Psi^j\) means that in each scalar-function chart, after
cutoffs, the operator has a symbol \(a(x,\xi)\) with
\(|\partial_x^\alpha\partial_\xi^\beta a|
 \le C_{\alpha\beta}\langle\xi\rangle^{j-|\beta|}\),
and a smooth kernel remainder. The principal symbols in use have
remainders one order lower.

The local calculation giving (4.2) is as follows. In a smooth chart
\(\kappa\), put \(w=x-z\), \(g=(D\kappa)^TD\kappa\), and
\(J_\Gamma=\sqrt{\det g}\). The leading kernel of \(S\), expressed
relative to coordinate Lebesgue measure, is
\[
\frac{J_\Gamma(x)}{4\pi\sqrt{w^Tg(x)w}}.
\tag{4.3}
\]
The tangent-plane Fourier transform of \((4\pi|w|)^{-1}\) in two
variables is \((2|\xi|)^{-1}\), with convention
\(\widehat f(\xi)=\int e^{-iw\cdot\xi}f(w)\,dw\).
Changing variables by \(g(x)^{1/2}\) cancels the Jacobian factor in
(4.3) and gives its symbol in (4.2).

For completeness, the lower-order classification is local and does
not use an inverse problem. Taylor-expand \(\kappa(x-w)\), its area
density and its normal about \(x\), writing \(w=r\theta\).
The distance is \(r\) times a positive smooth function of
\((x,r,\theta)\). The free kernel has expansion
\[
\Phi_k(r)=\frac1{4\pi r}+\frac{ik}{4\pi}+O(r).
\tag{4.4}
\]
Expansion to any finite order in \(r\), with differentiated
remainders, yields homogeneous weak-singularity terms starting at
degree \(-1\). Their Fourier transforms give symbols of orders
\(-1,-2,\ldots\); smooth polynomial terms are absorbed into the
smooth localized kernel. The remainder estimates follow by splitting
into dyadic annuli in \(w\) and integrating by parts in its Fourier
transform. For the double layer, the normal factor satisfies
\[
\nu(\kappa(x-w))\cdot(\kappa(x)-\kappa(x-w))=O(r^2).
\]
It multiplies a radial derivative divided by \(r\), whose leading
order is \(r^{-3}\); hence its expansion also starts at degree
\(-1\). This proves the claimed orders, including uniform symbol
estimates after any finite chart differentiation. The term
\(ik/(4\pi)\) in (4.4) is smooth; the other Helmholtz corrections
have lower order. In particular the Laplace layer construction read
in the primary source applies with exactly the symbol in (4.2).

There is an elliptic LEFT PARAMETRIX \(E\in\Psi^1(\Gamma)\) such that
\[
ES=I+R_\infty,\qquad R_\infty\hbox{ has a smooth kernel},\qquad
\sigma_1(E)=2|\xi|_g.
\tag{4.5}
\]
To recall the mechanism, start with the cutoff reciprocal of the
nonzero principal symbol in (4.2). In composing symbols use the
expansion
\[
a\#b\sim\sum_\alpha
 \frac{1}{i^{|\alpha|}\alpha!}
       (\partial_\xi^\alpha a)(\partial_x^\alpha b).
\tag{4.6}
\]
Taylor's formula in the intermediate spatial variable and integration
by parts give (4.6), with remainder of order
\(\operatorname{ord}a+\operatorname{ord}b-N\) after \(N\) terms.
Cancel successively the terms of orders \(-1,-2,\ldots\) in the
initial product minus identity; each cancellation divides only by
the principal symbol. A smooth high-frequency cutoff summation of
these symbols gives (4.5), with a remainder of arbitrarily negative
order and therefore smooth kernel. A partition of unity gives the
global construction. This is a parametrix modulo a smooth operator,
not an assertion that \(S\) is invertible. Any finite-dimensional
kernel of a resonant real-frequency single layer is allowed.

For an outgoing Dirichlet field \(u=\mathcal P_Df\), the free-space
Green representation is
\[
u=\mathcal D_k f-\mathcal S_k\Lambda_Df\quad\hbox{in }G.
\]
With our normal the exterior double-layer trace is
\(\tfrac12I+C\), and the single layer is continuous. The jump sign
can also be checked by flattening: for fluid \(t>0\) and normal
\(+\partial_t\), the flat kernel \(\partial_{\nu_z}\Phi_0\) has
integral tending to \(+1/2\). The remaining weakly singular curved
part gives \(C\). Taking the trace yields
\[
S\Lambda_D=-\tfrac12I+C.
\tag{4.7}
\]
Multiplying by the parametrix gives
\[
\Lambda_D=-\tfrac12E+EC-R_\infty\Lambda_D.
\tag{4.8}
\]
The last term has a smooth kernel. In fact, transpose symmetry (2.3)
allows \(\Lambda_D\) to be applied in the second variable of the
smooth kernel of \(R_\infty\). Continuity
\(C^\infty(\Gamma)\to C^\infty(\Gamma)\) then gives joint
smoothness, including all derivatives of the first variable.
Equivalently, this follows by extending \(\Lambda_D\) to
distributions using its transpose. Thus (4.8) proves
\[
\Lambda_D\in\Psi^1(\Gamma),\qquad
\sigma_1(\Lambda_D)=-|\xi|_g,
\tag{4.9}
\]
with an order-zero remainder. The complete exterior correction is
included in (4.8); it has not been replaced by a local boundary problem.

Now fix the target point. Choose the tangent graph chart
\[
\kappa(z)=y_0+z_1e_1+z_2e_2+\psi(z)\nu(y_0),\qquad
\psi(0)=0,\quad D\psi(0)=0,
\]
where \(e_1,e_2\) are an orthonormal tangent basis. Use cutoffs equal
to one near zero. In Kohn–Nirenberg coordinates, the symbol row at
the output point zero is
\[
a(0,\xi)=-|\xi|+r_0(\xi),\qquad r_0\in S^0,
\tag{4.10}
\]
where the principal part can be smoothly cut off for \(|\xi|<1\);
that change has a bounded smooth off-diagonal kernel.

The inverse Fourier transform of \(e^{-t|\xi|}\) is the half-space
Poisson kernel
\[
\frac{t}{2\pi(t^2+|z|^2)^{3/2}},\qquad t>0.
\]
Its normal derivative at \(t=0\), for \(z\ne0\), is
\((2\pi)^{-1}|z|^{-3}\). Differentiating the multiplier gives
\(-|\xi|\), so the off-diagonal kernel of the principal term in
(4.10) has exactly this POSITIVE coefficient.

We need an actual bound for the remainder. Split \(r_0\) into
frequency annuli \(|\xi|\asymp2^j\), \(j\ge0\), and a low-frequency
piece. The symbol estimates and integration by parts give, for any
fixed \(N\), the bound
\[
|k_j(0,z)|\le C_N2^{2j}(1+2^j|z|)^{-N}.
\tag{4.11}
\]
For \(2^j|z|\le1\), summing the geometric series of \(2^{2j}\)
is \(O(|z|^{-2})\). For \(2^j|z|>1\), choose \(N>2\); the
remaining geometric series has the same bound. The low-frequency
and smoothing terms are bounded. Consequently the coordinate kernel
satisfies
\[
K(y_0,\kappa(z))J_\Gamma(z)
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad z\ne0.
\tag{4.12}
\]
All constants in (4.11) are uniform in the direction of \(z\), so
the remainder in (4.12) is uniform. Since this graph chart has
\(J_\Gamma(z)=1+O(|z|^2)\), division by its positive area density
gives
\[
A(z):=\operatorname{Re}K(y_0,\kappa(z))
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}).
\tag{4.13}
\]
In particular \(A(z)>0\) for every sufficiently small nonzero \(z\),
with a direction-independent lower bound \(A(z)\ge c|z|^{-3}\).
By Section3,
\[
B(z):=\operatorname{Im}K(y_0,\kappa(z))
=B(y_0,y_0)+O(|z|),\qquad B(y_0,y_0)>0.
\tag{4.14}
\]
The symbol calculation alone would not give (4.14). It comes from
the complete outgoing radiation identity and per-point nonvanishing.

## 5. Real annihilators and the punctured support space

For the full velocity space, define the complex distribution
\(K_{y_0}=\Lambda_D^{\mathrm t}\delta_{y_0}\), where the transpose
uses the complex bilinear pairing. Then
\(\langle K_{y_0},f\rangle=(\Lambda_Df)(y_0)\).
The finite-dimensional real annihilator criterion says
\[
\operatorname{rank}_{\mathbb R}\mathcal T_{D,y_0}<2
\quad\Longleftrightarrow\quad
\exists\beta\in\mathbb R:\quad
\operatorname{Im}(e^{-i\beta}qK_{y_0})=0
\quad\hbox{as a real distribution}.
\tag{5.1}
\]
Every nonzero real linear functional on \(\mathbb C\) is a nonzero
real multiple of \(z\mapsto\operatorname{Im}(e^{-i\beta}z)\).
This proves the criterion even if the image is zero-dimensional.

We prove the stronger punctured statement directly. Let \(\Sigma\)
be a neighborhood of \(y_0\) in \(\Gamma\). For
\(h\in C_c^\infty(\Sigma\setminus\{y_0\};\mathbb R)\), the
support is separated from \(y_0\), and (2.5) gives the ordinary,
absolutely convergent integral
\[
\mathcal T_{D,y_0}h
=-\int_\Sigma K(y_0,z)q(z)h(z)\,dS_z.
\tag{5.2}
\]
Suppose this real map is not onto. Then one SINGLE \(\beta\)
annihilates (5.2) for every such \(h\). The off-diagonal product is
smooth. The fundamental lemma for real test functions gives
\[
\operatorname{Im}\{e^{-i\beta}q(z)K(y_0,z)\}=0,
\qquad z\in\Sigma\setminus\{y_0\}.
\tag{5.3}
\]
We use (5.3) only as a consequence of a defect on this subspace.
It is not claimed equivalent to the full distribution identity (5.1).
In particular \(q(y_0)=0\) is not used to cancel derivatives of delta
distributions, and no hypersingular integral across the target is
asserted to be an ordinary integral.

## 6. Finite Taylor order and the antipodal contradiction

Shrink the graph chart so its image is contained in \(\Sigma\).
Write in this chart
\[
e^{-i\beta}q(\kappa(z))=a(z)+ib(z),
\]
with \(a,b\) real smooth. Let \(m\) be the least total degree of a
nonzero Taylor coefficient of the complex function on the left.
By native `2c98210dc59fde04`, part1, \(m\) is finite; here \(m\ge1\)
because the prescribed target is a zero. Thus
\(a,b=O(|z|^m)\), with direction-uniform bounds.

Equations (5.3), (4.13), and (4.14) give on the punctured chart
\[
A(z)b(z)+B(z)a(z)=0,
\qquad
b(z)=-\frac{B(z)}{A(z)}a(z).
\tag{6.1}
\]
Since \(A(z)\ge c|z|^{-3}\), and \(B\) is bounded,
\[
b(z)=O(|z|^{m+3}).
\tag{6.2}
\]
No division by \(a\), \(b\), or \(q\) has occurred. Thus zeros of
their leading polynomials in some directions are harmless.

A smooth function satisfying (6.2) has all Taylor polynomials of
degrees below \(m+3\) equal to zero. To check this, if its first
nonzero such homogeneous polynomial had degree \(j<m+3\), choose
a unit direction where that polynomial is nonzero. The limit of
\(r^{-j}b(r\theta)\) would be nonzero, contradicting (6.2).
Consequently the first degree-\(m\) term of \(a\), denoted \(a_m\),
is nonzero, and Taylor's theorem gives
\[
a(r\theta)=r^m a_m(\theta)+O(r^{m+1}),\qquad
b(r\theta)=r^{m+3}b_{m+3}(\theta)+O(r^{m+4}),
\tag{6.3}
\]
uniformly for \(\theta\in\mathbb S^1\). The polynomial
\(b_{m+3}\) is allowed to be zero; no prior assertion about its
nonvanishing is needed.

Multiply (6.1) by \(r^{-m}\), substitute (6.3), and let
\(r\downarrow0\). The \(O(r^{-2})\) kernel term times
\(O(r^{m+3})\), after this scaling, is \(O(r)\). The variation of
\(B\) and the Taylor remainders also give \(O(r)\). We therefore obtain
for EVERY unit direction
\[
\frac1{2\pi}b_{m+3}(\theta)+B(y_0,y_0)a_m(\theta)=0.
\tag{6.4}
\]
The homogeneous polynomials obey
\[
a_m(-\theta)=(-1)^m a_m(\theta),\qquad
b_{m+3}(-\theta)=(-1)^{m+3}b_{m+3}(\theta).
\]
Apply (6.4) at \(-\theta\), multiply by \((-1)^m\), and add the
result to (6.4) at \(\theta\). Since the degrees differ by three,
the \(b_{m+3}\) terms cancel and give
\[
2B(y_0,y_0)a_m(\theta)=0\quad\hbox{for every }\theta\in\mathbb S^1.
\]
Strict positivity from (3.4) forces \(a_m\) to vanish on the unit
circle and hence identically by homogeneity. This contradicts its
definition. Thus the map in (S3) is onto.

Only finitely many Taylor derivatives were used. The argument does
not require convergence of a Taylor series, analyticity of the wall,
a nonvanishing amplitude on the punctured chart, or a smooth choice
of the phase of \(q\).

## 7. Two genuine supported directions and the exact conclusion

The contradiction proves that the set of complex numbers
\(\{K(y_0,z)q(z):z\in\Sigma\setminus\{y_0\}\}\) spans
\(\mathbb C\) over \(\mathbb R\). Hence two points \(z_1,z_2\)
in that set have nonzero real determinant. Choose small disjoint
coordinate neighborhoods around them, compactly contained in the
punctured neighborhood, and nonnegative smooth real bumps \(h_j\)
of integral one supported there. As the neighborhoods shrink,
(5.2) approaches \(-K(y_0,z_j)q(z_j)\). By continuity of the
determinant, fixed sufficiently small choices give two independent
values. This constructs actual real velocities; their directions
are not complex boundary controls.

The compact union of their supports has positive distance from
\(y_0\). The extension used in Section1 can therefore be supported
away from a spatial neighborhood of \(y_0\), while remaining near
the original complete wall. Each resulting small ambient
deformation is legal and retains the same physical \(p\).
The associated derivative fields are full outgoing fields and
need not have compact support or preserve any far-field datum.

This proves the entire stated candidate proposition. It does not
provide the separate compactness and parameter-regularity hypotheses
for a genericity theorem, and it does not turn a matching pair into
another matching pair. In particular it does not prove an exclusion
of exposed X or strict N. No assumption of connected material or
connected boundary was used to gain a source-impossibility claim;
the argument concerns point evaluation and remains compatible with
the historical multiple-component matching constructions. Complete
original material and radiation are present in \(\Lambda_D\),
\(Q\), and (3.2).

The parity step is specific to the odd exponent three of the
three-dimensional boundary DtN kernel. The exponent two for a
one-dimensional wall would give equal antipodal parities and no
such contradiction. No result in dimension two is inferred.

Author status: all four proposed interfaces have been supplied in
this proof. Correctness still awaits the project's independent
reading and an authorized whole-result native gate.


---

## Complete file: RESULT.md

# Complete author result

execution_backend: PHAROS. stage11n, round22. AUTHOR_UNVERIFIED.
No fact_submit was made; this round was explicitly author-only.

The proposed original-wall rank statement has a complete proof candidate,
including the stronger punctured-neighborhood support conclusion. For every
original legal three-dimensional CB obstacle, every zero \(y_0\) of its
actual conormal for the fixed coefficient-one plane, and every wall
neighborhood \(\Sigma\) of \(y_0\), two real smooth velocities supported
compactly inside \(\Sigma\setminus\{y_0\}\) give independent conormal
derivatives at \(y_0\).

The four interfaces identified in TASK.md are addressed together:

1. PROOF §1 derives smooth differentiability and the scalar material
   formula \(\dot{\widetilde q}=-\Lambda_D(hq)-Hhq\), using the fixed
   physical incident load on a fixed outer sphere.
2. PROOF §§2–3 identifies the transpose-symmetric complete DtN kernel,
   derives its smooth entrywise imaginary part from the smooth-data
   FF4 Green identity, and reproduces C054's per-point Poisson
   nonvanishing argument. Its imaginary diagonal is strictly positive.
3. PROOF §4 proves the uniform off-diagonal estimate
   \(\operatorname{Re}K(y_0,\kappa(z))=(2\pi)^{-1}|z|^{-3}
   +O(|z|^{-2})\). A single-layer PARAMETRIX, rather than an assumed
   real-frequency inverse, retains resonances. The order-zero kernel
   remainder is bounded explicitly by a dyadic argument, and the
   physical-area Jacobian is included.
4. PROOF §§5–7 uses only supported-away test velocities. A real rank
   defect forces \(Ab+Ba=0\); actual finite nonflatness gives
   \(b=O(r^{m+3})\), and the degree-\(m+3\) and degree-\(m\) Taylor
   terms have opposite antipodal parity. Strict imaginary diagonal
   positivity gives the contradiction and two genuine bump directions.

No essential author-level interface remains open inside this candidate.
That is an author assessment, not a verification verdict. The next step is
an independent complete reading, with special attention to §4's
layer-symbol-to-pointwise-kernel passage and §3's smooth-kernel identity,
followed by a single whole-result native gate if main authorizes it.
There should be no separate ceremonial gate for the algebraic identities.

The exact new result concerns actual original-wall velocities. C054's
earlier positive-radius added-ball ranks, source-variable ranks and strong
reference stability retain their established scopes and priority. Native
`ccec61f8b1a236b2` retains its actual backscatter/open-dense fluid-point
rank. Neither is claimed to have already proved the present assertion.

There is no genericity theorem, no spatial transversality assertion about
the present conormal, and no same-data path. This result therefore does
not remove an original matched X curve by deformation. It does not
exclude strict N or prove general CB/SC uniqueness. It uses no new
components, physical controls other than real wall speeds, additional
measurements, computation, or deleted common remote material. The
three-dimensional odd-order parity argument has no automatic
two-dimensional transfer.

Route worth continuing: **yes**, for independent review of this completed
pointwise rank proposition. Any later parametric-transversality or
full-fiber consumer is a separate mathematical assignment.


---

## Complete file: SOURCE_SCOPE.md

# Exact sources, applicability, and reading scope

execution_backend: PHAROS. stage11n, round22. AUTHOR_UNVERIFIED.
The fixed main goal is the complete PROBLEM.md; the present target is only
the pointwise original-wall rank proposition in STATEMENT.md.

## Native facts and shared awareness

| Source | Actual use and reading |
|---|---|
| `2c98210dc59fde04` | Exact native statement retrieved with fact_get. Part1 supplies a finite nonzero complex tangential Taylor jet of the actual q at each original wall point. The stronger nonflatness of every phase projection is not used to assert anything about qK. |
| `edce6d1507222d53` | Exact native statement retrieved; complete part1 hypotheses and smooth outgoing skew Green identity consumed. Its proof §0, original file L300–400, read directly for the exterior Dirichlet solver, smooth boundary regularity, normal conventions and Rellich argument. |
| `ccec61f8b1a236b2` | Entire native statement read, especially parts2,4,6. Context only: actual shape/backscatter/open-dense exterior-point ranks and their precise limits. It is not adopted as an original-wall rank theorem or as a whole conormal differentiability theorem. |
| `fa824ad0821e182d` | Search hit; proof L145–180 read for the existing complete combined-field representation. That representation was not needed in the final proof. No new carrying predecessor is added from this exploration. |
| `daf802c55518691c` | Search hit and targeted term locations only; no mathematical conclusion from it is used. |
| `e069ec44db95bf21`, `56c5c4b65c66dea4` | Assignment context for the exposed-X consumer and prior accepted near-reference work. No theorem from them is used to prove the new one-obstacle rank statement. No repeated proof of the completed consumer. |

The only carrying native predecessors for a future whole submission are
`2c98210dc59fde04` and `edce6d1507222d53` at these stated scopes.
Global memory was searched for conormal shape rank, finite jets, kernel
singularity, and verification/dead-end history. The source screen and
other workers' findings are awareness, never correctness premises.

`X_CONORMAL_SHAPE_RANK_SCREEN.md` was read completely. It is sub57's
ADVICE_ONLY architecture, and the parity strategy is attributed to it.
This round's new obligation was the complete proof of its kernel and
shape interfaces, not rediscovery of the proposed strategy.

`C054_FIXED_INCIDENT_SHAPE_RANK_SCOPE.md` and
`C054_REMAINING_STABILITY_SCOPE.md` were read. Their original positive
results retain their historical status. The primary-scope note
`literature/notes/X_actual_conormal_transversality_sources_20261021.md`
was consumed as sub56's completed source review. Its Payne–Zhao and Xiong
papers concern different scalar/spectral rank statements; neither paper
is used or claimed personally read in this round. There was no duplicate
broad transversality survey.

## C054: exact original carrying text and historical review

The source is the project's own fixed Git mirror
`materials/rethlas-history-20261021/repository.git`, at commit
`5afeef3da02a27edf671e3b35f90083fd504ec03`, with historical root

`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/`.

| Object relative to that root | Git blob | SHA256 | Actual reading this round |
|---|---|---|---|
| `native_phase_044/P.md` | `841748361248108ca52c443463c74d85fed5f050` | `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc` | L1–38, all §§1–3; L152–193, all appended F. Full bytes preserved as `SOURCES/C054_P_fixed.md`. |
| `verification_001/RESULT.md` | `aed535766fe81c907f0774c57ac3b67d22ddbe5e` | `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d` | L1–58 and L126–139, including actual theorem/review identity and per-point Poisson/fixed-inverse review. Full bytes preserved as `SOURCES/C054_review_fixed.md`. |

The source proof's §§1–2 supply the complete outgoing Green construction,
transpose reciprocity, the mixed FF4 expansion, and the per-wall-point
Poisson nonvanishing argument. Appendix F supplies the fixed full
outgoing inverse with all harmonics, its source estimates and smooth
regularity. PROOF §§0,2,3 reprint the required arguments at the present
scope. Thus the new proof does not merely cite a card's claim of positive
diagonal. The source's full §3 source-center rank is read for distinction
but not substituted for original-wall controls.

The real historical review run is `20260917T234708Z_4fd6c40cb31f`, with
terminal `PROVED` and zero stated critical errors or gaps. This is the
old review's identity, not a Pharos receipt for the new result. Original
RH_MODE text is preserved as historical data only. This round performs
no old workflow, new construction, or additional component insertion.

## New narrow primary-source reading: local layer machinery

Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
current author-hosted PDF:

https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf

The exact fetched PDF is `downloads/Taylor_DtN_current.pdf` in this
worker's directory, and its once-extracted text is
`downloads/Taylor_DtN_current.txt`. The PDF has 112 pages. It was fetched
on 2026-10-21 UTC; no publication year or arXiv identifier is inferred
from the upload path. The presently fetched file differs in pagination
from some search snippets, so identities below refer to these bytes.

- PDF SHA256: `925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144`.
- Text SHA256: `59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72`.
- Actual reading: title/preface metadata via the primary PDF; Chapter2
  setup and §2.1, then the whole §2.2, printed pp.8–13, extracted
  L305–585. The proof of the layer connection (2.2.5)–(2.2.9) was read.
  Subsequent rough/fractal chapters were not read or used.

The exact local input is that, for a smooth compact boundary in a smooth
Riemannian manifold, the single and double layers built from the local
Laplace fundamental solution are pseudodifferential of order -1, with
the single layer elliptic and its principal symbol of magnitude
1/(2 abs(xi)_g). The Green boundary identity and an elliptic parametrix
then produce an order-one DtN with the stated principal symbol.
Locations are (2.2.1)–(2.2.9). The source uses the kernel of
`(Delta-V)^(-1)` and the outward normal of a bounded interior, giving
its single-layer symbol a negative sign. Our free fundamental kernel
solves `(Delta+k^2)Phi=-delta`; PROOF §4 derives the signs afresh.

The exterior Helmholtz transfer is proved, not assumed from the source's
bounded harmonic problem: the free-kernel expansion retains the same
order -1 part, double-layer normal cancellation is checked, only a
left parametrix is used, and transpose symmetry controls the smoothing
composition with the actual complete Lambda. The uniform O(r^-2)
remainder is proved by a frequency-annulus estimate. Taylor is not cited
as already proving our full K1/K2 or the new real rank statement.

The native theorem-search tool was queried first for smooth Helmholtz
layer orders. Its four hits were neighboring Lipschitz or harmonic/Dirac
results, and were not adopted. A second query for the smooth DtN
principal symbol returned arXiv:1406.0934 Theorem3.2 and other neighboring
results. Those papers were not read or used. The author-hosted Taylor
source was located through a narrow public fallback search. A title and
correction/version query found no directly identified erratum; this is
not a claim of exhaustive absence. No arXiv number is invented for Taylor.

## Existing shape source: exact restricted corroboration

P. Escapil-Inchauspé and C. Jerez-Hanckes,
*Shape differentiability of Helmholtz scattering problems via explicit
shape calculus*, arXiv:2011.10344v1, Theorem13, (20) and (26).

https://arxiv.org/abs/2011.10344v1

This round directly read `literature/papers/2011.10344v1.txt` L550–608,
including the theorem and complete displayed proof on printed pp.9–10.
The current arXiv landing page was checked and lists v1. The archived PDF
has SHA256 `963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9`;
the text hash is in SOURCE_HASHES.sha256. The earlier source card records
its title-page date ambiguity; it is identified here by exact version
and bytes, not as a publication final version.

The corroborating statement is the smooth scalar normal-velocity formula
`sigma' = gamma_1 U' + h gamma_2 U - grad_Gamma U dot grad_Gamma h`.
The boundary scalar is the physical normal derivative. Our Section1
derives it directly, proves the required smooth dependence, and explicitly
specifies the material pullback, zero Dirichlet reduction and same-p load.
No inference from the paper's potentially ambiguous general material
notation, density transport, or limiting Sobolev theorem is made.

The earlier Kirsch and shape-source notes were read for context; the
Kirsch paper itself was not reopened in this round and is not silently
credited as a personal full-source reading. Native ccec already retains
the actual fixed-p shape-derivative scope in its own proof.

## Evidence and operation boundary

SOURCE_HASHES.sha256 binds TASK, PROBLEM, GUIDANCE, the exact cards,
native fact files, source PDFs/text and preserved C054 proof/review.
Hashes identify full files; they do not enlarge the explicitly stated
reading ranges. The task hash is
`aa59000cd36baf3efc21d6f55dbee03350e724d2c127b715995cc7ac09d62c00`.

The work used native Pharos fact_search/fact_get, gm_search, and
search_arxiv_theorems. Publication is one native gm_add proof_attempt
with a complete evidence body and exact gm_get readback, recorded
separately in PUBLICATION.json. No fact_submit was called. The installed
`pharos` CLI was located; `pharos --version` returned the parser's
missing-command error and did not identify a version. No installed
version is claimed from that failed query. The earlier helper's stated
deployment commit is not relabeled as an independent check this round.

There were no mathematical computations, new agents, actors or Goals,
model/account changes, physical constructions, root/control edits,
other-worker private reads, messages to external recipients, or private
uploads. Local downloads were public primary sources. Apart from the
authorized native global-memory publication and required project report,
new files are confined to this worker's packet, downloads and local log.


---

## Complete file: SELF_AUDIT.md

# Author self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is not a substitute for
the project's verifier. No native gate was authorized or called.

| Interface | Explicit check | Location |
|---|---|---|
| Original geometry and illumination | Fixed original CB, arbitrary fixed k>0,d, coefficient-one p; ambient diffeomorphisms preserve the complete embedded topology | S; P §1 |
| Material scalar, not density | Normal transport and gradient pullback differentiated; area factor is discussed separately | P (1.3) and following |
| Fixed p | Fixed outer-sphere load (1.1); outgoing Eulerian derivative has trace -hq, no incident derivative | P §1 |
| Strong trace differentiability | Fixed H1 inverse first, then difference equations and fixed-chart estimates for each finite smooth seminorm | P §§0–1 |
| Sign of principal singularity | Exterior normal is into fluid; flat Poisson derivative gives +1/(2pi) r^-3 for the off-diagonal kernel of -abs(D) | P §4 |
| Resonances | S is used only through ES=I+R; its nullspace is not inverted or omitted; full outer DtN retains every harmonic | P (0.2), (4.5)–(4.8) |
| Curvature and full correction | C is order -1, EC order zero; R Lambda is smooth by transpose; their row kernels are O(r^-2) | P §4 |
| Physical area | Coordinate kernel is K(y0,kappa(z)) times J_Gamma(z), with J=1+O(r^2) | P (4.12) |
| Uniform directional error | Dyadic estimate (4.11) summed in both frequency ranges; constants do not depend on z/abs(z) | P §4 |
| Transpose versus adjoint | Bilinear outgoing Green gives transpose symmetry. Conjugated Green gives Lambda-Lambda*. Both steps are required | P §§2–3 |
| Delta-data passage | No direct energy calculation for delta data. Smooth-data pairing identifies the entire imaginary distribution kernel with a smooth Gram kernel | P (3.1)–(3.2) |
| Strict positive diagonal | Each P_y nonzero by finite normal-source recursion and cutoff convergence, then nonzero far field by Rellich | P §3 |
| Critical original q | The Poisson nonvanishing proof does not assume the original q(y) is nonzero | P §3 |
| Full diagonal distribution | Full rank obstruction stated distributionally. Punctured controls avoid the diagonal; no claim that q(y0)=0 cancels delta derivatives | P §5 |
| One common annihilator phase | Non-surjectivity in a two-dimensional real target gives one beta annihilating the whole punctured test space | P §5 |
| Finite Taylor inference | Actual finite nonzero jet is supplied by accepted 2c982; b=O(r^(m+3)) kills all lower jets, proved by a ray argument | P §6 |
| Zeros of leading amplitude | Only A is divided by; no division by q or a_m; equality tested in all directions | P §6 |
| Possible b_(m+3)=0 | Explicitly allowed; equation (6.4) already contradicts nonzero a_m in that case | P §6 |
| Antipodal parity | Compare theta and -theta after taking the same r>0 limit; degrees differ by three | P §6 |
| Actual two velocities | Noncollinear point products approximated by real area-normalized bumps; their supports have positive distance from y0 | P §7 |

The low-frequency compact cutoff in the principal Fourier multiplier only
adds a bounded smooth kernel. Any possible order-zero delta contribution
is irrelevant off the diagonal. A direction-uniform O(r^-2) error times
b=O(r^(m+3)) is O(r^(m+1)); it cannot alter the limiting degree-m identity.
Smooth variation of the imaginary kernel and the Jacobian also affects
only higher orders.

The construction of the fixed inverse in §0 is a reuse of the complete
historical C054 foundation, not a new geometry-uniform resolvent theorem.
Taylor's bounded harmonic DtN positivity is not imported into the
outgoing Helmholtz setting. Its local smooth-layer machinery is applied
only after the kernel, fundamental-solution sign, and Helmholtz lower
terms are expanded. PROOF §4 supplies the additional pointwise estimate
that a principal-symbol citation alone would not establish.

The following tempting but invalid inferences were expressly excluded:

- Fixed-phase nonflatness of q alone does not control qK.
- Nonnegativity of the imaginary part of an operator does not imply
  strict positivity at every point of its kernel diagonal.
- A principal symbol alone is not the claimed uniform kernel asymptotic.
- Failure of an off-diagonal annihilator is sufficient for the punctured
  rank result; its success would not automatically determine diagonal
  distribution terms in the full velocity space.
- The present rank need not make the existing conormal's spatial
  derivative transverse, and does not preserve an equality of far fields.
- The theorem is compatible with C093–C095/R019: neither connectedness
  nor a missing remote source is used to claim a universal source
  impossibility. All complete exterior corrections remain in K.
- C125's compactly supported two-wall difference hypothesis is absent:
  v_h is outgoing and generally noncompact, with no second-wall constraint.

No numerical or symbolic computation was used. All estimates and finite
Taylor comparisons are written in PROOF.md. This self-audit found no
essential author-level gap; it does not grant accepted status.


---

## Complete file: SOURCE_HASHES.sha256

aa59000cd36baf3efc21d6f55dbee03350e724d2c127b715995cc7ac09d62c00  TASK.md
f98ffb76a1df4584b9421e670a75bdddd20d6e18d77f1e70bcacaca7d272297a  ../../PROBLEM.md
5580fb17138837d1f094632f1a5aff78f220a031d36560037b95506899a49e16  ../../expert_guidance/GUIDANCE.md
439a0653fbe625f16ade6a7b586607326dab573ff8adcd0ba6b43307a12778d0  ../../control/launch-20261021/X_CONORMAL_SHAPE_RANK_SCREEN.md
1b4ca9258a4176fed30fe0792d8655a97042208b9397c0c18eb98f486866c4cc  ../../control/launch-20261021/C054_FIXED_INCIDENT_SHAPE_RANK_SCOPE.md
0d7c4c29981bd0c1508452d8a4d1994313dd0e76ec57103e48fce086f379895c  ../../control/launch-20261021/C054_REMAINING_STABILITY_SCOPE.md
621e49766aafd88e1299827dbe83732ecf6ecf6d1e23c0171ac4210d431f878d  ../../literature/notes/X_actual_conormal_transversality_sources_20261021.md
ec8b223a33b7a98e4be78fb97dd3395e1ab098f4446e1c8d92ee32750a1dab13  ../../literature/notes/N_actual_shape_source_evolution_20261021.md
fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8  ../../literature/papers/2011.10344v1.txt
963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9  ../../literature/papers/2011.10344v1.pdf
925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144  downloads/Taylor_DtN_current.pdf
59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72  downloads/Taylor_DtN_current.txt
42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc  results/launch-20261021/X_ORIGINAL_WALL_CONORMAL_RANK/SOURCES/C054_P_fixed.md
1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d  results/launch-20261021/X_ORIGINAL_WALL_CONORMAL_RANK/SOURCES/C054_review_fixed.md
60ab6762456a3b3a2242c3d5804d74dcaa866a502fbd3d5e8759244601886bf3  ../../fact_graph/facts/2c98210dc59fde04.md
ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c  ../../fact_graph/facts/edce6d1507222d53.md
7ff83610e7c6e6e85a3cb51e9d59bac98b8f31a3a2f8129d3d01859753ecbd84  ../../fact_graph/facts/ccec61f8b1a236b2.md


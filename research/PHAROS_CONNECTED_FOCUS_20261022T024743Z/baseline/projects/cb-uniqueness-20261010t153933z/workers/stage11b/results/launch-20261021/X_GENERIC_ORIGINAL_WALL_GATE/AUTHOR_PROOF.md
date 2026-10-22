# Complete proof candidate: generic original-wall X exclusion

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. No native verification is authorized in this round.
The final statement is S.md. Every auxiliary step below belongs to this
single proof; no unverified auxiliary result is used as a predecessor.

The three direct native inputs, freshly retrieved, are:

1. **2c98210dc59fde04, part 1.** For the actual coefficient-one plane
   response on a smooth complete wall with connected exterior, the
   complex tangential Taylor jet of its conormal is nonzero to finite
   order at every wall point. In fact the accepted statement is stronger,
   but only this consequence is used here.
2. **edce6d1507222d53, part 1.** Complete smooth outgoing Dirichlet
   fields satisfy the FF4 skew Green pairing with coefficient
   \(ik/(8\pi^2)\), with the normal pointing from material into fluid.
   The actual solutions are smooth up to the wall. This input is used
   in the radiation identity, at its one-obstacle scope.
3. **e069ec44db95bf21, parts 1–3.** For two different original legal
   CB obstacles with equal complete FF4 data for this same plane,
   exactly strict nesting or a nonempty finite union of exposed smooth
   intersection circles occurs. Every such circle lies in both actual
   conormal zero sets. The final part of this proof checks the full
   original-pair hypotheses without restricting the competitor.

## I. Entire original-wall rank argument, internally incorporated

The next statement and proof are the complete stage11n round22 source,
copied byte for byte. They are mathematically internal to this proof;
GM 592ef5583cc08207 is an attribution and source locator, not a fact.
The source's own candidate-status and limited-scope paragraphs are
preserved verbatim as part of that historical module. They describe the
rank proposition alone. The generic theorem is proved in Parts II–IV
after the explicit end marker.

The source statement SHA256 is
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1.
The source proof SHA256 is
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
The complete source and its cited primary passages have been read in
this round. Part II strengthens the source's fixed-smooth-family
regularity to the finite-norm continuity needed for actual shape
openness; it also writes all difference and derivative remainders.

BEGIN VERBATIM N22 RANK STATEMENT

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

END VERBATIM N22 RANK STATEMENT

BEGIN VERBATIM N22 RANK PROOF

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

END VERBATIM N22 RANK PROOF

## II. Uniform finite-norm material regularity and the physical conormal

We now prove the additional regularity needed in the actual shape
topology. The rank statement is no longer a hypothesis: Part I contains
its entire argument. The estimates in this part also give a precise
finite-order implementation of the smooth-family differentiation used
in Part I §1.

### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.

### II.2. Uniform collar estimate with the coefficient norms specified

Take fixed complete wall collars
\[
 W_0\Subset_\Gamma W_1\Subset_\Gamma W_2
                      \Subset_\Gamma W_3\Subset_\Gamma X\cup\Gamma .
 \tag{R11}
\]
The notation means nested collars on the fluid side, all containing
the complete \(\Gamma\) in their boundary, with positive separation
between their artificial outer boundaries. Their closures are compact
in \(X\cup\Gamma\), away from \(S_R\). They admit one finite collection
of fixed smooth flattened boundary charts. Define the interior
differential operator
\[
 L_b w=\operatorname{div}(A_b\nabla w)+k^2J_bw .
 \tag{R12}
\]
A uniform local Dirichlet estimate, at each of the nested pairs, is
\[
 \|w\|_{H^4(W_i)}
 \le C\big(\|L_bw\|_{H^2(W_{i+1})}
                         +\|w\|_{H^1(X)}\big),
 \quad 0\le i\le2,
 \quad w|_\Gamma=0 .
 \tag{R13}
\]
It applies initially to \(H^1\) weak solutions with the displayed
local forcing; it asserts the stated higher regularity as well as
the bound. The constant depends on the fixed charts and collar
separations, \(k\), the lower ellipticity bound \(\lambda\), and the
finite bounds in (R4). It is uniform for every \(b\in\mathcal B\).

Here are the regularity details behind (R13). Flatten a boundary
chart to a half ball. The transformed leading coefficient is real
symmetric, uniformly positive, and bounded in \(W^{3,\infty}\);
the change of coordinates is fixed and smooth. With a smaller
cutoff, tangential difference quotients of the weak equation may
be tested against their negative opposite difference quotients.
These tests have zero trace on the flat face. The leading form
controls their full first gradients by ellipticity. A coefficient
commutator has the form
\[
  (\delta_\tau a^{ij})\,\partial_j w
\]
or its iterated product-rule version. Each is bounded by the
specified \(L^\infty\) coefficient derivatives times already
controlled Sobolev derivatives of \(w\). Cutoff terms are supported
in the larger chart and contribute its \(H^1\) or lower-order norm.
The Cauchy inequality absorbs the fraction of the leading gradient
norm that comes from the commutators and forcing.

At the first step this gives all second derivatives with a
tangential index. The strong equation then reads
\[
 a^{33}\partial_{33}w
 =f-\sum_{(i,j)\ne(3,3)}a^{ij}\partial_{ij}w
       -\sum_{i,j}(\partial_i a^{ij})\partial_jw-cw ,
 \tag{R14}
\]
where \(f\) is the flattened forcing and \(c\) the bounded
zeroth-order coefficient. Since \(a^{33}\ge\lambda'>0\), it gives
the missing second normal derivative in \(L^2\). For the next
step, differentiate once tangentially, keeping the differentiated
zero Dirichlet trace. The commutator forcing is in \(L^2\):
its divergence expansion contains derivatives of \(a\) through
order two and of \(w\) through order two. Apply the preceding
second-derivative estimate. Differentiate (R14) in the normal
direction to recover the remaining third normal derivative.
The terms with two normal indices and at least one tangential
index have already been controlled.

At the final step, differentiate once tangentially again and use
the third-derivative estimate. Equivalently apply the induction to
each first tangential derivative with forcing in \(H^1\).
Expanding all commutators requires at most three derivatives of
\(a\), two of \(c\), and the already obtained three derivatives of
\(w\). This controls fourth derivatives with a tangential index.
Differentiating (R14) twice normally recovers the pure fourth
normal derivative; its other fourth derivatives have a tangential
index. The forcing now needs two derivatives. Repeated slightly
smaller cutoffs eliminate the lower-order local norms in favor
of the original \(H^1\) norm and the \(H^2\) forcing norm.
Interior charts use the same quotient estimates without a
boundary face. A finite covering yields (R13).

These estimates for complex \(w\) hold for its real and imaginary
parts; the coefficients are real. The zeroth-order term does not
need a favorable sign, since it enters the induction at lower
order and the initial \(H^1\) norm is retained. Difference
quotients justify the derivatives first for weak solutions;
passing to their limits gives the claimed weak derivatives and
the same bound. Thus no smoothness or geometry-independent
resolvent has been assumed in (R13).

For a coefficient pair \(a,n\), the ordinary Leibniz rule also gives
\[
 \|\operatorname{div}(a\nabla w)+k^2 n w\|_{H^2(W)}
 \le C\big(\|a\|_{W^{3,\infty}(W)}
             +\|n\|_{W^{2,\infty}(W)}\big)\|w\|_{H^4(W)} .
 \tag{R15}
\]
Indeed an \(H^2\) derivative of the divergence differentiates the
product at most three times, using at most four derivatives of \(w\).
This is the estimate for each of the difference sources below.

This local argument is the fixed-chart shift mechanism used in
Part I §0 and historical C054 Appendix F. It is also consistent
with the primary nonlimiting material-field result of P.
Escapil-Inchauspé and C. Jerez-Hanckes, *Shape differentiability of
Helmholtz scattering problems via explicit shape calculus*,
arXiv:2011.10344v1 (2020), Theorem 3, first line of (7),
with §5.1 and §6.1. Its precise specialization is: for the
sound-soft branch \(\beta=0\), a \(C^{3,1}\) wall, incident traces
of regularity index \(q_{\rm src}=3\), and displacements in a small
\(W^{4,\infty}\) neighborhood, the pulled-back material solution
depends continuously Fréchet differentiably into local \(H^4\);
its derivative is bounded by the displacement norm. The indices
are \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\), where the last
symbol is a regularity index and is not the physical wavenumber.
The paper's \(D^c\) is our complete exterior; its \(U\) is the
total field and only \(U-U_{\rm inc}\) is outgoing. Its \(H^s\)
notation includes exterior local or weighted spaces. We use only
the fixed bounded collar interpretation. Our wall and fixed
entire plane satisfy the indicated assumptions. We have proved
the required finite-norm statement by (R2)–(R15) and the
remainders below, rather than depending on that paper's separate
Cauchy-data notation or an unproved passage from directional to
Fréchet differentiability.

### II.3. H4 differences, Fréchet remainder, and derivative continuity

The equation \(L_bu_b=0\), (R10), and (R13) on \(W_2\subset W_3\)
give
\[
 \sup_{b\in\mathcal B}\|u_b\|_{H^4(W_2)}<\infty .
 \tag{R16}
\]
For \(w=u_b-u_c\), the exact local equation is
\[
 L_bw=-(L_b-L_c)u_c,\qquad w|_\Gamma=0 .
 \tag{R17}
\]
Combining (R5), (R10), (R13), (R15), and (R16), now on
\(W_1\subset W_2\), gives
\[
 \|u_b-u_c\|_{H^4(W_1)}\le C\|b-c\|_{C^6}.
 \tag{R18}
\]
There is no unknown high-order norm on the right: (R16) supplies
the norm of \(u_c\) in the larger collar uniformly.

The \(H^1\) derivative in (R9) has homogeneous inner trace and obeys
\[
 L_bz_b[\eta]=-L'_b[\eta]u_b,\qquad
 L'_b[\eta]w
  =\operatorname{div}(A'_b[\eta]\nabla w)+k^2J'_b[\eta]w .
 \tag{R19}
\]
The same estimate proves
\[
 \|z_b[\eta]\|_{H^4(W_1)}\le C\|\eta\|_{C^6}.
 \tag{R20}
\]
To verify a genuine Fréchet expansion in the strong space, put
\[
 r=u_{b+\eta}-u_b-z_b[\eta],\quad
 \Delta L=L_{b+\eta}-L_b,\quad
 R_L=\Delta L-L'_b[\eta].
\]
The exact remainder equation, including both coefficient and
solution remainders, is
\[
 L_br=-\Delta L\,(u_{b+\eta}-u_b)-R_Lu_b,\qquad
 r|_\Gamma=0 .
 \tag{R21}
\]
The first source is \(O(\|\eta\|_{C^6}^2)\) in \(H^2(W_1)\)
by (R5), (R15), and (R18). The second has this same bound by
(R7), (R15), and (R16). Its global \(H^1\) norm is already
quadratic by (R10). Applying (R13) on \(W_0\subset W_1\) yields
\[
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^4(W_0)}
                         \le C\|\eta\|_{C^6}^2 .
 \tag{R22}
\]

For completeness, the derivative is continuous in the required
operator norm as well. Subtracting (R19) at \(b,c\), with the
same direction \(\eta\), gives
\[
 \begin{split}
 L_b\big(z_b[\eta]-z_c[\eta]\big)
 ={}&-(L_b-L_c)z_c[\eta]\\
    &-(L'_b[\eta]-L'_c[\eta])u_c
      -L'_b[\eta](u_b-u_c).
 \end{split}
 \tag{R23}
\]
Use (R20) for the first source, the Lipschitz derivative bound
following (R7) for the second, and (R18) for the third. Each is
bounded in \(H^2(W_1)\) by
\(C\|b-c\|_{C^6}\|\eta\|_{C^6}\). Together with the last line of
(R10), (R13) gives
\[
 \|z_b[\eta]-z_c[\eta]\|_{H^4(W_0)}
              \le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \tag{R24}
\]
Equations (R18), (R20), (R22), and (R24) prove that
\[
 \mathcal B\longrightarrow H^4(W_0),\qquad b\longmapsto u_b,
 \quad\text{is continuously Fréchet differentiable}.
 \tag{R25}
\]
The \(H^4\) assertion here is not obtained by differentiating a
norm whose finiteness was assumed: (R16) and (R20) establish that
finiteness from the weak inverse first. Only one fixed complete
wall is covered; there is no compactness assumption on a class of
obstacles.

If higher smooth seminorms along a specified smooth family are
needed for Part I §1, the identical argument uses the Dirichlet
\(H^s\) estimate with forcing in \(H^{s-2}\), coefficient bounds
through \(s-1\), and a sufficiently high finite displacement norm.
For each fixed integer \(s\), a smooth finite family has those
uniform bounds locally. Repeating (R17)–(R24) at that fixed \(s\)
gives the corresponding differentiability. No single estimate
uniform in \(s\) is required or asserted.

### II.4. Correct physical normal factor and joint parameter regularity

The material-outward unit normal of \(\Phi_b(D)\) satisfies
\[
 \nu_{\Phi_b(D)}(\Phi_b(y))
       =\frac{F_b(y)^{-T}\nu(y)}{a_b(y)},\qquad
 a_b(y)=|F_b(y)^{-T}\nu(y)|>0 .
 \tag{R26}
\]
Since \(u_b|_\Gamma=0\), its tangential gradient on the reference
wall is zero, so \(\nabla u_b=(\partial_\nu u_b)\nu\) there.
The gradient transform and (R26) therefore give the exact identity
\[
 \begin{split}
 q_{\Phi_b(D)}(\Phi_b(y))
 &=\frac{F_b^{-T}\nu\cdot F_b^{-T}\nabla u_b}{a_b}\\
 &=a_b\,\partial_\nu u_b .
 \end{split}
 \tag{R27}
\]
This is a scalar material pullback. There is no surface-area
Jacobian or normalization by a phase.

On the fixed smooth wall, the trace theorem and the
two-dimensional Sobolev embedding give
\[
 H^4(W_0)\ \xrightarrow{\ \partial_\nu|_\Gamma\ }\ 
 H^{5/2}(\Gamma)
 \ \hookrightarrow\ C^{1,\alpha}(\Gamma),
               \qquad 0<\alpha<\tfrac12 .
 \tag{R28}
\]
One may obtain the first map by flattening to a half space:
the \(H^3\) trace of a first derivative is \(H^{5/2}\); a
partition of unity gives the global trace. In two tangential
dimensions the Fourier Sobolev inequality gives
\(H^{5/2}\hookrightarrow C^{1,\alpha}\) for every
\(\alpha<5/2-1-2/2=1/2\). The smooth fixed normal is a
bounded multiplier.

The map \(b\mapsto a_b\) is continuously Fréchet differentiable
into \(C^5(\Gamma)\), by (R26), the \(C^6\) matrix bounds, and
the lower bound on \(a_b\). Multiplication by \(C^5\) functions
is bounded on \(H^{5/2}(\Gamma)\): in local charts the integer
derivatives through order two use Leibniz, and the remaining
half derivative is controlled by the difference-quotient
seminorm and the bounded third derivatives of the multiplier.
This also gives continuous dependence of that multiplier
operator on its \(C^5\) argument.

Consequently (R25)–(R28) prove
\[
 \mathcal Q_D:\mathcal B\longrightarrow C^1(\Gamma;\mathbb R^2),
 \qquad
 \mathcal Q_D(b)=q_{\Phi_b(D)}\circ\Phi_b,
 \quad\text{is }C^1 .
 \tag{R29}
\]
For nonsmooth elements of \(\mathcal B\), the right side means
the extension \(a_b\partial_\nu u_b\); it agrees with the actual
physical quantity on every smooth displacement. This proves
continuity for arbitrary smooth ambient maps small in \(C^6\),
which is the needed topology assertion.

In particular, for any finite smooth fields \(V_1,\ldots,V_N\)
supported in \(K\), take \(b_t=\sum_jt_jV_j\) with \(t\) in a
small open ball in \(\mathbb R^N\). Then
\[
 Q(t,y)=\mathcal Q_D(b_t)(y)
 \tag{R30}
\]
is jointly \(C^1\) in \(t,y\). In local wall coordinates its
parameter derivatives are evaluation of the \(C^1\)-valued
derivatives in (R29); its spatial derivatives are the
continuous first derivatives of \(\mathcal Q_D(b_t)\).
Their joint continuity follows from the \(C^1\) norm, on the
compact reference wall. This is stronger than the existence
of separate directional derivatives.

### II.5. The usual smooth shape charts are covered

For a smooth real normal graph \(f\) on \(\Gamma\), use one fixed
two-sided tubular neighborhood and set
\[
 b_f(y+r\nu(y))=\chi(r)f(y)\nu(y),
 \tag{R31}
\]
where \(\chi\) is smooth, equals one near zero, and vanishes
strictly before the collar edges. Extend it by zero. This is a
bounded linear map \(C^6(\Gamma)\to E^6_K\), with bound depending
only on the reference collar. For sufficiently small \(C^6\)
norm it realizes the prescribed boundary graph by an ambient
isotopy. Thus (R29) applies to a full shape neighborhood in the
normal-graph chart, not just to finitely many directions.

These charts describe the topology specified in S.md. To see
the role of reparameterization, compose a sufficiently close
embedding with the nearest-point projection onto \(\Gamma\).
This is a \(C^6\)-close diffeomorphism of \(\Gamma\); after its
inverse reparameterization the embedding is exactly a normal
graph. The projection, composition, and inverse are continuous
in \(C^6\) near the fixed identity (the inverse derivative
formulas and compactness control every derivative through six).
The analogous assertion holds at any finite order and hence in
the smooth topology. Tangential reparameterization changes
the differential of a scalar map by composition with an
invertible tangent map, so it does not change transversality.
This proves that the continuity above descends to the actual
shape space.

## III. A finite original-wall family and transversality on the whole wall

### III.1. Compactness selects a single finite family

Fix \(D\in\mathscr C\). Its zero set \(Z=q_D^{-1}(0)\) is compact
because \(q_D\) is continuous on the compact complete wall.
If \(Z\) is empty, \(D\in\mathscr T\) already, and
\(\min_\Gamma|q_D|>0\). Part II also gives a neighborhood of
zero-free shapes. For density at this \(D\) no perturbation is
needed. Suppose from now on that \(Z\ne\varnothing\).

For each \(y\in Z\), the internal rank proposition, Part I
(S1)–(S3) and §§5–7, gives two real smooth normal velocities
\(h_{y,1},h_{y,2}\), supported away from \(y\) on the original
wall, whose actual scalar derivatives at \(y\) are independent.
Their ambient extensions can all be made using the same collar
and the same cutoff as in (R31). The extensions are real,
smooth, compactly supported in one fixed \(K\), and their traces
are \(h_{y,j}\nu\).

For each chosen pair, Part II gives continuity in the wall
position of its two derivative columns at parameter zero.
At its center \(y\) the determinant is nonzero. Choose a
relatively open smaller wall neighborhood \(O_y\) with compact
closure on which the absolute value of this determinant is
bounded below by some \(\delta_y>0\). The neighborhood can be
chosen inside a coordinate chart and inside the open region
where that determinant is nonzero.

Compactness of \(Z\) gives finitely many such neighborhoods
\(O_1,\ldots,O_J\) covering \(Z\). Retain their finitely many
pairs of fields and list them as \(V_1,\ldots,V_N\), with
\(N=2J\). Repeated or linearly dependent fields between
different pairs cause no problem; each specified pair still
has its stated determinant. Define
\[
 b_t=\sum_{j=1}^N t_jV_j,\quad \Phi_t=I+b_t,\quad
 D_t=\Phi_t(D),\quad
 Q(t,y)=q_{D_t}(\Phi_t(y)).
 \tag{T1}
\]
For all \(t\) in a sufficiently small open parameter ball
\(P\subset\mathbb R^N\), these are legal obstacles in the same
ambient-isotopy class, with the same physical incident field.
The family is jointly \(C^1\) by (R30).

At \(t=0\), the column of \(D_tQ(0,y)\) belonging to \(V_j\)
is the actual first variation in that direction. For a
normal wall velocity \(h_j\nu\), Part I §1 identifies it as
\[
 -\Lambda_D(h_jq_D)(y)-H(y)h_j(y)q_D(y).
 \tag{T2}
\]
In particular it is \(-\Lambda_D(h_jq_D)(y)\) at a zero.
The two columns selected for \(O_i\) are independent at all
points of \(\overline{O_i}\) by their construction. This is
parameter rank; it is not asserted to be the spatial rank
of the original \(q_D\).

There are only finitely many compact sets \(\overline{O_i}\).
Continuity of the parameter derivatives in (T1) permits one
shrink of the parameter ball such that, for all \(t\in P\),
the determinant of the pair belonging to \(O_i\) has absolute
value at least \(\delta_i/2\) everywhere on
\(\overline{O_i}\), for every \(i\). Put \(O=\bigcup_iO_i\).
If \(\Gamma\setminus O\) is nonempty, it is compact and disjoint
from \(Z\), so
\[
 \mu=\min_{\Gamma\setminus O}|Q(0,y)|>0.
\]
Joint continuity on the compact wall, or (R29), allows one
further common shrink so
\(\sup_\Gamma|Q(t,\cdot)-Q(0,\cdot)|<\mu/2\) for every
\(t\in P\). If the complement is empty there is no such
condition to check. It follows that throughout this one
parameter ball
\[
 Q(t,y)=0\quad\Longrightarrow\quad
 y\in O,\qquad
 D_tQ(t,y):\mathbb R^N\to\mathbb R^2\text{ is onto}.
 \tag{T3}
\]
Thus every zero at every sufficiently small parameter is
covered. Pointwise rank only at \(t=0\) would not have
established (T3).

### III.2. Equal-dimensional projection and the exact Sard step

The map \(Q:P\times\Gamma\to\mathbb R^2\) is \(C^1\) and
transverse to zero by (T3). Its zero set
\[
 \mathcal W=\{(t,y)\in P\times\Gamma:Q(t,y)=0\}
 \tag{T4}
\]
is a \(C^1\) submanifold without boundary, by the local
implicit-function theorem. Its dimension is
\[
 \dim\mathcal W=N+\dim\Gamma-2=N.
 \tag{T5}
\]
The parameter ball is open and the wall has no boundary,
so no boundary variant of that theorem is being used.
Let \(\pi:\mathcal W\to P\) be projection onto \(t\).
At a point of \(\mathcal W\),
\[
 T_{(t,y)}\mathcal W
  =\{(a,v):D_tQ(t,y)a+D_yQ(t,y)v=0\}.
 \tag{T6}
\]
The derivative of \(\pi\) is onto if and only if for every
\(a\) there is a \(v\) solving (T6). Since \(D_tQ(t,y)\) is
onto \(\mathbb R^2\), this is equivalent to \(D_yQ(t,y)\)
being onto \(\mathbb R^2\). It follows, including empty
fibers, that
\[
 t\text{ is a regular value of }\pi
 \quad\Longleftrightarrow\quad Q(t,\cdot)\pitchfork0.
 \tag{T7}
\]

The precise finite-dimensional source is Morris W. Hirsch,
*Differential Topology*, GTM 33, Springer, 1976, Chapter 3,
§1 Theorem 1.3, p.69, and the projection proof of §2
Theorem 2.7, pp.79–80. The Morse–Sard assertion used is:
if a \(C^r\) map is between second-countable manifolds of
dimensions \(a,b\) and \(r>\max(0,a-b)\), the image of its
critical points has measure zero in target charts, so its
regular values are dense. Here \(a=b=N\), hence \(r=1\)
suffices, irrespective of the number of selected fields.

For clarity the needed equal-dimensional \(C^1\) case can
also be verified directly. Let \(f\) be \(C^1\) on an open
subset of \(\mathbb R^N\), and work on a compact cube with
a slightly larger compact cube still in that open set.
Let \(M\) bound \(\|Df\|\) there, and let \(\omega(\rho)\)
be a modulus of continuity of \(Df\), tending to zero
as \(\rho\downarrow0\). Partition the smaller cube into
cubes of side \(\delta\). In each cube meeting the critical
set select a critical point \(x\). For \(z\) in that cube,
the fundamental theorem along the segment from \(x\) to
\(z\) gives
\[
 f(z)=f(x)+Df(x)(z-x)+e(z),\qquad
 |e(z)|\le\sqrt N\,\delta\,\omega(\sqrt N\,\delta).
 \tag{T8}
\]
The linear image lies in a subspace of dimension at most
\(N-1\), within a ball of radius \(\sqrt N M\delta\).
Its error neighborhood is contained in a rotated rectangular
box whose \(N-1\) long sides are at most \(C_N(M+1)\delta\)
and whose remaining side is at most
\(C_N\omega(\sqrt N\delta)\delta\), once the modulus is at
most one. This remains true if the rank is even smaller.
The box volume is bounded by
\[
 C_N(M+1)^{N-1}\omega(\sqrt N\delta)\delta^N .
 \tag{T9}
\]
There are at most \(C\delta^{-N}\) cubes in the compact
region. Summing these outer-volume bounds and letting
\(\delta\downarrow0\) proves that the image of its critical
set has measure zero. Countably many cubes exhaust the
open set. This proof also works for \(N=1\).

The manifold \(\mathcal W\) is second countable because it
is a submanifold of \(P\times\Gamma\). Cover it by
countably many \(C^1\) charts and apply the preceding
equal-dimensional argument to \(\pi\) in each chart,
exhausting the chart domains by compact cubes.
Thus the critical values of \(\pi\) have Lebesgue measure
zero in \(P\). Every nonempty open parameter ball has
positive measure, so the regular values are dense. This
supplies the exact low-regularity argument even without
invoking a general infinite-dimensional transversality
theorem.

There is a printed dimension-sign ambiguity in Hirsch's
p.79 hypothesis (c), recorded with the actual source
excerpt in SOURCE_SCOPE.md. No general formula from that
line is silently corrected here. The explicit dimension
calculation (T5), the criterion (T7), and the
equal-dimensional proof (T8)–(T9) are the argument used.

Good parameters are also open in \(P\). If \(t_n\to t\)
are bad, choose \(y_n\in\Gamma\) with
\(Q(t_n,y_n)=0\) and \(D_yQ(t_n,y_n)\) not onto.
Compactness gives a subsequence with \(y_n\to y\).
Use a fixed wall chart around \(y\). Joint \(C^1\)
continuity implies \(Q(t,y)=0\), and the corresponding
real \(2\)-by-\(2\) determinant is the limit of zeros.
Thus \(t\) is bad. The bad set is relatively closed,
and the good set is open and dense. Only the density
is needed in the next step.

### III.3. Density in every actual smooth shape neighborhood

For every fixed nonnegative integer \(j\),
\[
 \|\Phi_t-I\|_{C^j}
 \le\sum_{\ell=1}^N|t_\ell|\|V_\ell\|_{C^j}
                       \longrightarrow0\quad(t\to0).
 \tag{T10}
\]
The wall is compact, so a basic \(C^\infty\)
neighborhood in a normal-graph chart is specified by
finitely many finite-order seminorm constraints.
The ambient family (T1) tends to \(D\) in every one
of these seminorms. Hence any prescribed smooth
shape neighborhood contains \(D_t\) for all sufficiently
small \(t\). By the density just proved, such a parameter
ball contains good \(t\), and for those
\(Q(t,\cdot)\pitchfork0\).

The map \(\Phi_t:\Gamma\to\Gamma_{D_t}\) is a diffeomorphism,
and \(Q(t,\cdot)=q_{D_t}\circ\Phi_t\); its tangent derivative
is composition with the invertible \(D\Phi_t\). Therefore
\(Q(t,\cdot)\pitchfork0\) is exactly
\(q_{D_t}\pitchfork0\). This proves density of
\(\mathscr T\) in the actual \(C^\infty\) shape topology.
The same argument using a single prescribed \(C^m\) norm
proves density in the relative \(C^m\) topology for each
finite \(m\). We only state its conjunction with openness
for \(m\ge6\).

No compactness of \(\mathscr C\), countable atlas of that
infinite-dimensional space, probability on shapes, or
Sard–Smale theorem is needed. The number \(N\), the
parameter radius, and every estimate may depend on the
one fixed obstacle \(D\).

### III.4. Openness in the full shape topology

Let \(D\in\mathscr T\). At each zero the ordinary inverse
function theorem in a wall chart makes that zero isolated,
because its \(2\)-by-\(2\) spatial differential is
invertible. The closed zero set is compact; if it were
infinite it would have an accumulation point on the wall,
which would also be a zero and contradict isolation.
Thus it is finite.

If it is empty, its positive minimum modulus persists
under a sufficiently small \(C^0\) perturbation of the
pulled-back conormal. If it is nonempty, take finitely many
coordinate neighborhoods of these zeros with smaller
closures on which the spatial determinants are bounded
away from zero. On the compact complement of their union,
\(|q_D|\) has a positive minimum. A sufficiently small
\(C^1(\Gamma;\mathbb R^2)\) perturbation preserves the
determinant lower bounds on the smaller neighborhoods and
the nonzero modulus on the complement. Every zero of the
perturbed function is therefore regular.

Part II gives precisely this \(C^1\) smallness for every
smooth ambient displacement sufficiently small in \(C^6\).
The normal-graph realization (R31) and the shape-chart
discussion show that this is a whole relative \(C^6\)
shape neighborhood of \(D\). The determinant condition is
unchanged by reparameterization. Hence \(\mathscr T\) is
open in the relative \(C^6\) topology, and consequently
also in every finer relative \(C^m\) topology, \(m\ge6\),
and in the \(C^\infty\) topology. This openness is proved
separately from the behavior of one selected finite
family.

## IV. Full original-pair consumer and the exact remaining alternatives

Let \(D\in\mathscr T\), and let \(B\) be any different legal
CB obstacle with the same complete FF4 far field at the
fixed \(k,d\). There is no shape, size, response, or
topology comparison assumed between \(B\) and \(D\).
Both have the original coefficient-one incident plane;
both retain their complete own exteriors, materials,
and walls. They therefore satisfy every original-pair
hypothesis of native fact e069ec44db95bf21.

To apply that fact, use its labels \(D_1=D,D_2=B\) and
its unbounded common-fluid component
\(E\) of \(G_D\cap G_B\). Its parts 1 and 3 say that a
distinct original pair belongs to exactly one of the
strict-N and exposed-X alternatives. In the latter,
the set called \(T\) there is a nonempty finite union
of smooth embedded circles on the actual intersection
\(\Gamma_D\cap\Gamma_B\cap\partial E\). Part 2 of that
same fact proves along every one of these circles
\[
 \nabla U_D=\nabla U_B=0,\qquad q_D=q_B=0.
 \tag{X1}
\]
These are the actual one-sided derivatives on the
original complete walls; no equality on a hidden
bounded common-fluid component is invoked.

The circle in (X1) would be contained in
\(q_D^{-1}(0)\). Part III.4 shows that this latter
set is finite. A smooth embedded circle has infinitely
many points, so this is impossible. Thus exposed X
is excluded for every such \(B\).

The exhaustive alternative remaining in the same
native fact is exactly
\[
 \overline B\Subset D\quad\hbox{or}\quad
 \overline D\Subset B.
 \tag{X2}
\]
The labels are those of the original obstacles, not
of an intersection, union, filling, or replacement.
For \(B=D\) the first alternative in S.md is immediate.
This proves the theorem as stated.

There is no implication from (X2) to equality in this
proof. Finiteness of the known wall's conormal zero
set does not exclude an additional disjoint zero wall.
If a separate theorem makes the outer wall of a
nested equal-data pair analytic, nonanalyticity of
the known \(D\) could only remove the orientation
\(\overline B\Subset D\); it would not remove
\(\overline D\Subset B\). No such extra argument is
needed or used here.

All perturbations above are actual shape changes
under the same fixed incident plane. Their complete
far fields generally change. No equal-data path was
assumed or constructed. The full original-radiation
correction remains in the rank kernel, and the
whole outer DtN remains in the regularity proof.
The conclusion is therefore compatible with the
retained historical full-source counterpressure and
does not erase any remote material or resonance.
The three-dimensional odd-exponent rank argument
has not been transferred to two dimensions.

This ends one integrated author proof. Correctness
of the new theorem has not been promoted to the
fact graph; that requires a separately authorized
whole-result verifier decision.

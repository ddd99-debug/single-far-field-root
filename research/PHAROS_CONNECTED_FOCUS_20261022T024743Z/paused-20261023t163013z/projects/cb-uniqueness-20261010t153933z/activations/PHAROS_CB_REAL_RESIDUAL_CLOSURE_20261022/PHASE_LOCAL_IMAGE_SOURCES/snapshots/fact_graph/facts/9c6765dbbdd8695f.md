---
fact_id: 9c6765dbbdd8695f
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
---

## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.

## proof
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


# Gate source-access appendix — original mathematical object unchanged

This appendix records access and preserves original source text. It adds no
mathematical premise or conclusion to S/P. The entire original P precedes it
byte for byte, including the full internal n22 statement/proof and every
historical author-status heading. Those status headings describe the frozen
author round; current TASK and the main-owned release authorize this one gate.
Independent reading is advice only; only the native verdict and actual graph
write determine acceptance. The only direct predecessors are
2c98210dc59fde04, edce6d1507222d53 and e069ec44db95bf21, at the scopes in P.

Source finding: a3ab31681c0db594, complete native evidence 107642 characters.
Original S SHA256: 43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b.
Original P SHA256: 8adae9727e98cb08cdb5b822cfc9f0d6d4c1949f797716603a761adfb9f506b6.

## Complete source access

The following are complete actual files, not replacements by summaries.
All PDF/text copies were checked against the author manifest. Full historical
C054 proof and real original review are also reproduced verbatim below.
Only the C054 mechanisms explicitly reproduced inside Part I are used; its
other historical conclusions are not additional premises of this theorem.
C137 retains methodological credit and supplies no direct predecessor here.

| Full source | SHA256 |
|---|---|
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf` | `925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt` | `59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf` | `963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt` | `fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf` | `3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt` | `0f9277116f2ce9348fdb4d5c574ad8fd8a99236e8562d58919acb9903696abe9` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_P_fixed.md` | `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_review_fixed.md` | `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_STATEMENT.md` | `e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1` |
| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_PROOF.md` | `7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e` |

The complete original SOURCE_SCOPE follows verbatim, including its historical
reading and operating-status descriptions. It is retained for precise source
versions, definitions, cited scopes, and original provenance; it is not a new
claim of personal reading or a current prohibition on the released gate.
The gate author's current personal reading record is in SELF_AUDIT.md.
Fresh access: Taylor author PDF succeeded; the E–J canonical landing page
lists v1 only, while the exact-v1 landing URL returned cache miss; the large
Hirsch web fetch exceeded its size limit. All complete fixed local originals
were available and the cited passages were read. No source was inferred from
the failed public fetches. Existing exact theorem-search records are preserved
in author/RETRIEVAL_LOG.json; unrelated hits were not adopted.


BEGIN VERBATIM AUTHOR SOURCE_SCOPE

# Exact source scope and access

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. The deliverable is the single candidate S.md/P.md,
not an accepted theorem or a claimed solution of the main problem.

## Steering, retrieval, and the three native predecessors

TASK.md, the fixed PROBLEM.md, and the current
expert_guidance/GUIDANCE.md were read. Current copies are in SOURCES.
The assignment is explicitly author-only, includes the full n22 rank
argument internally, forbids a fragment gate and an automatic next
round, and asks for the complete generic original-wall consumer.
The current guidance's N priority, X allocation, fixed model/account,
and closed physical-construction routes are retained.

Native gm_search recalled the original-wall rank packet and searched
verification/obstacle history. Native fact_search was performed before
the new proof; the returned old control and strong-analytic facts do
not already state this generic original-wall theorem. Native gm_get
retrieved the complete 55,795-character evidence of
592ef5583cc08207, with status unverified and fact_id null. Its source
text is preserved in SOURCES/RANK_GM_EVIDENCE.md. The full public n22
S/P and the source files specifically named in TASK were then copied
from that result packet, without reading private sibling memory.

| Native fact | Actual fresh reading and use |
|---|---|
| 2c98210dc59fde04 | Complete statement retrieved and preserved. Physical hypotheses and entire part 1 read. Only finite nonzero complex tangential Taylor order of the actual \(q\) is used. No phase conclusion is transferred to \(qK\). |
| edce6d1507222d53 | Complete statement retrieved and preserved. Physical hypotheses and entire part 1 read; its original proof file L300–400 read for outgoing solvability, boundary regularity, source/Green normalization and Rellich. The skew pairing becomes \(k/(16\pi^2)\) after division by \(2i\). |
| e069ec44db95bf21 | Entire statement read freshly. The exhaustive original N/X alternatives, exposed-circle actual jets, and both original nesting orientations are consumed in Part IV. No hidden-fluid equality is asserted. |

The complete returned statements are stored under
SOURCES/NATIVE_<fact_id>_STATEMENT.md. The direct predecessor list is
exactly these three IDs. f0504 part 0 is not a high-order trace input
and is omitted. No fact from the exhausted round13 gate is needed.

## Full rank module and advice status

stage11n round22's complete statement has SHA256
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1;
its complete proof has SHA256
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
Both were read in full, and both occur byte for byte between
explicit markers in P.md. Their source copies are
SOURCES/N22_STATEMENT.md and SOURCES/N22_PROOF.md.
The complete n22 RESULT, SOURCE_SCOPE, and SELF_AUDIT were also read.
Their old status paragraphs remain source history; they do not
restrict the new theorem after the end marker.

The original mechanism is credited to sub57's singular-real-kernel,
positive-radiation-imaginary-kernel, finite-jet parity advice, with the
complete proof authored by n22. The later sub57 review is advice
only and discloses prior mechanism authorship. It supplies no
acceptance to this consumer.

The full sub56 consumer card was read, in two consecutive ranges
covering all 203 lines. Its conditional R-family/R-open/rank structure,
finite-cover guidance, and source locations are retained as advice.
Part II of P.md pays the actual finite-norm regularity independently;
Part I contains the rank proof itself. The new theorem has no
unproved rank or wall-trace hypothesis.

## C054 primary historical proof and real review

The source provenance is the fixed project mirror commit
5afeef3da02a27edf671e3b35f90083fd504ec03, historical root
research/SPRINT-10D-20260905/A01/independent_relay_001/
continuation_054/phase044/.
This round reads the frozen original bytes preserved in n22's
named public SOURCES and copied here. The Git provenance was
already bound by n22 and its review; this round does not pretend
to have rerun their Git-object extraction.

| Original object | Original blob and current SHA256 | Actual reading this round |
|---|---|---|
| native_phase_044/P.md | blob 841748361248108ca52c443463c74d85fed5f050; SHA256 42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc | L1–38, full §§1–3; L105–116, full §7; L152–193, full Appendix F. |
| verification_001/RESULT.md | blob aed535766fe81c907f0774c57ac3b67d22ddbe5e; SHA256 1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d | L1–58; L78–89; L126–139. |

The preserved review is run 20260917T234708Z_4fd6c40cb31f,
terminal PROVED. That is its historical identity, not a new Pharos
verdict. Its point-Poisson nonvanishing argument and complete
fixed inverse are reproduced within the n22 module. Its §7
already establishes actual high-order stability of an existing
strong divided-field transverse reference, with \(r\ge8\) as a
sufficient ambient index. Those positive methods retain credit.
Neither the old added-ball control nor a source-center rank is
substituted for the original-wall \(hq\) controls.

C137's complete fixed weak inverse and same-plane load remain
positive methodological history, as directed by TASK and the
consumer card. C137 was not reopened or used as an additional
direct predecessor in this round. No arbitrary-shape high-order
trace theorem or unknown-body response estimate is attributed
to it.

## Taylor: exact local smooth-layer input

Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
the current 112-page [author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf).
The public URL was opened successfully, downloaded into this
worker's downloads/round14_Taylor_DtN_current.pdf, and extracted
once to the adjacent .txt. The bytes match n22's fixed source:

- PDF SHA256: 925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144.
- Text SHA256: 59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72.
- Actual text reading: L291–585, Chapter 2 setup, §2.1, and
  complete §2.2, including (2.2.1)–(2.2.14), printed pp.8–13.

The local input, with its definitions, is that the boundary
single and double layers of a Laplace fundamental solution on
a smooth compact wall are order \(-1\) pseudodifferential
operators; the single layer is elliptic, with principal-symbol
magnitude \(1/(2|\xi|_g)\). A parametrix and the Green boundary
identity identify the DtN principal symbol. The exact symbol
excerpts are (2.2.4), \(S,A\in OPS^{-1}\), and (2.2.7),
\(\sigma_S=-\tfrac12|\xi|_x^{-1}\).

Taylor's kernel is for \((\Delta-V)^{-1}\), and its DtN
is an interior harmonic one. Its symbol sign, positivity,
and self-adjointness are not imported into the outgoing
Helmholtz problem. N22 §4 derives the current signs,
Helmholtz lower-order terms, left parametrix, smoothing
composition, and physical-area \(r^{-3}+O(r^{-2})\)
row estimate explicitly. No real-frequency single-layer
inverse is used. No year or arXiv ID is inferred from
the PDF upload path.

## EIJH: exact nonlimiting material-field scope

Paul Escapil-Inchauspé and Carlos Jerez-Hanckes,
*Shape differentiability of Helmholtz scattering problems
via explicit shape calculus*,
[arXiv:2011.10344v1](https://arxiv.org/abs/2011.10344v1),
submitted 20 November 2020. The current arXiv landing page
was checked this round and lists only v1. The local PDF
title page also prints an editorial submission date of
August 5, 2021; the source is identified by its actual
version and bytes, not relabeled as a later edition.

The project-local PDF and already-extracted text were used:

- PDF SHA256: 963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9.
- Text SHA256: fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8.
- Read L180–365: exterior domains, traces, local/weighted
  spaces, Problem 1, and Theorems 3–4.
- Read L365–610: actual ambient transformations, material
  versus shape derivatives, and the complete Theorem 13
  calculation including (20) and (26).
- Read L620–765: §5.1, Lemmas 15–16, Theorem 17 and its
  proof, Corollary 18 and its proof.
- Read L984–1135: §6 Banach setup, Table 2, and complete
  §6.1 continuity argument. The preceding limiting-index
  theorems are not invoked.
- The saved image of printed p.6 was directly viewed
  this round to check Theorem 3.

The exact relevant display is the material-solution row
of (7), \(\theta\mapsto U_\theta\circ T_\theta\) into
\(H^{\dot s+1}\), together with (ii)'s \(C^1\) dependence
in \(W^{k_{\rm src}+1,\infty}\). For sound-soft \(\beta=0\),
take \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\) and
\(\dot s=3\). The resulting sufficient nonlimiting index
is \(W^{4,\infty}\to H^4\).

Its \(U\) is the total field, \(D^c\) the exterior, and only
the scattered difference is outgoing. Those definitions
match the actual fixed-plane setting after localization
to a bounded wall collar. The integer \(k_{\rm src}\)
is a regularity index, not the physical wavenumber.
We use this material row as primary methodological
support and corroboration; P.md Part II proves its
needed conservative \(C^6\) implementation directly,
including the coefficient norms and remainders.
The source's separate Cauchy-data row and its potentially
ambiguous transport formulas are not used to bypass
the physical normal factor (R27).

Native search_arxiv_theorems was queried narrowly for
this specific material regularity theorem. It returned
three neighboring but unrelated results, none adopted.
This is a retrieval mismatch, not evidence that the
specified paper is absent. Direct primary access to
the exact arXiv source and existing full local text
supplied the actual reading. No broad survey followed.

## Hirsch: projection, dimensions, and the printed formula

Morris W. Hirsch, *Differential Topology*, Graduate
Texts in Mathematics 33, Springer, 1976, the
[Stanford-hosted scan](https://math.stanford.edu/~ralph/math215b/Hirsch.pdf)
already held in literature/papers.

- PDF SHA256: 3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e.
- Text SHA256: 0f9277116f2ce9348fdb4d5c574ad8fd8a99236e8562d58919acb9903696abe9.
- Actual reading: title/copyright metadata L118–173;
  Theorem 1.3 at L3238–3262, printed p.69;
  parameter setup, Theorem 2.7 and its complete proof
  at L3710–3756, printed pp.79–80.
- The saved printed-p.79 image was directly viewed in
  this round. The formula discussed next is present
  in the scan, not just an OCR artifact.

Theorem 1.3's precise smoothness threshold is
\(r>\max\{0,m-n\}\) for a map from an \(m\)-manifold
to an \(n\)-manifold. Theorem 2.7 assumes a jointly
\(C^r\) evaluation map transverse to the target
submanifold and proves the parameter conclusion
by projecting its inverse-image submanifold.
Its printed (c) has
\(r>\max\{0,\dim N+\dim A-\dim M\}\).
The proof's own dimension calculation instead gives
the usual difference \(\dim M+\dim A-\dim N\).

In the present application \(\dim M=\dim N=2\) and
\(\dim A=0\), so either printed expression is zero.
More decisively, P.md (T5) calculates
\(\dim\mathcal W=\dim P=N\), proves the projection
criterion, and includes a complete cube-cover
proof of the equal-dimensional \(C^1\) Sard case.
No ambiguous general formula or infinite-dimensional
theorem is needed. The theorem's standard provenance
is retained without claiming originality for this step.

## Preservation, publication, and operational identity

SOURCE_HASHES.sha256 binds the exact current steering,
source copies, native fact files, and primary PDFs/texts.
The old N22_SOURCE_HASHES.sha256 is preserved as an old
source record; its older steering hashes are not
represented as hashes of the current task or guidance.
Hashes identify full files, while the ranges above
identify what was actually read.

The publication consists of one native gm_add
proof_attempt with full S/P and all four explanatory
documents, followed by native gm_get and exact
evidence/claim equality checks. PUBLICATION.json
records the returned ID and actual readback.
No native fact_submit or verifier call is made.

The execution backend is PHAROS, evidenced by the
actual native fact_search/fact_get/gm_search/gm_get,
theorem-search, and publication calls. The installed
CLI's actual help was inspected; it exposes no version
option or version subcommand. An installed semantic
version was therefore not established and is not
invented from a source commit or another reader's
deployment statement.

All writing is confined to this worker's result,
downloads, and local-memory files, the authorized
native GM publication, and the required project
worker_report path. No source, fact graph, root
strategy/control file, model/account, actor, Goal,
other worker's private memory, or outward channel
was changed. No mathematical computation or
physical construction was performed.

END VERBATIM AUTHOR SOURCE_SCOPE

BEGIN VERBATIM C054 COMPLETE ORIGINAL PROOF

# Complete proof

## 1. Fixed-domain foundation, Green kernel and source maps

The complete fixed-domain outgoing proof F is appended. We use its invertible truncated variational form, all-harmonic exterior radiation operator, smooth boundary estimates, Rellich implication and interior analyticity. These statements apply at each fixed smooth domain, not uniformly over arbitrary moving geometries. A boundary lift gives the outgoing solution for any smooth Dirichlet trace: flatten a collar, extend a smooth trace, and subtract that extension in the invertible form. At Sobolev order H^(1/2), the local Fourier extension exp(-t sqrt(1+|xi|^2)) supplies the bounded H1 lift. Likewise a compactly supported source f in L2 gives an H1 solution with norm bounded by its L2 norm. For sources bounded in H^s and fixed support, the iterated flattened-chart difference quotient estimates in F give an H^(s+2) bound on a fixed smaller region up to the inner wall. These statements also hold for differences of sources. Their constants refer to one fixed domain.

Set Phi(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi=-delta_0. Define G_D(x,z)=Phi(x-z)+H_D(x,z), where H_D is the outgoing homogeneous correction with whole-boundary trace -Phi(.-z). It is smooth jointly away from boundary-source collisions and analytic in each interior variable. Smoothness in x up to an old boundary and smooth dependence on an interior z follow from the same fixed inverse and boundary estimates. Analyticity in z follows by applying that bounded inverse to the convergent analytic source-boundary series. For x,z interior the regular part is jointly analytic locally. No analytic extension through D is asserted.

Green's second identity, with small spheres around distinct poles and a large sphere at infinity, gives G_D(x,z)=G_D(z,x), without complex conjugation. Both inner-wall traces vanish. On the outer sphere the leading ik products of the two outgoing fields cancel and the remaining integrated difference tends to zero. The small-sphere fundamental coefficients give the asserted symmetry. This also proves the source representation v(x)=-integral G_D(x,z)f(z)dz for an outgoing Dirichlet solution of (Delta+k^2)v=f with interior compact smooth f: differentiate to get f and use exterior uniqueness.

Uniformly on fixed x compact sets, including every fixed boundary derivative, source expansion and the bounded correction map give

 G_D(x,R omega)=exp(ikR)/(4pi R)[U_D(x;-omega)+O(R^-1)].       (1)

Here U_D(.;alpha) is the actual solution for the unit plane of direction alpha, used only to prove a kernel identity, not supplied as extra measured data. Symmetry gives G_D^infinity(omega,x)=U_D(x;-omega)/(4pi). The same formula with partial_(nu_x) holds at a fixed boundary point. Dependence on omega is smooth and real analytic. Also U_D(R omega;d)=exp(ikR d dot omega)+O(R^-1). F supplies the complete expansions, including derivatives.

We will use the elementary zero-Cauchy-data implication at a smooth boundary patch. If a homogeneous Helmholtz field on one side has zero value and zero normal derivative on an open patch, extension by zero through that patch is a distributional homogeneous solution: both interface terms in Green's formula vanish. Interior elliptic regularity and analyticity make it an analytic solution, zero on an open side. It is identically zero locally, then on its connected original domain. Thus a nonzero total plane field cannot have both Cauchy data identically zero on any open wall patch. This argument does not require the wall to be analytic.

## 2. Nonzero Poisson kernel at every wall point

For every y in partial D, P_y(z)=partial_(nu_x)G_D(y,z) is not identically zero on G_D. We give a source proof to include possible critical zeros of the original plane's normal derivative.

Take smooth exterior Fermi coordinates (s,t), t>=0, near y. The Helmholtz operator has the form partial_t^2+b(s,t)partial_t+L_tang(s,t,partial_s)+k^2, with smooth coefficients and leading normal coefficient1. Pick a compactly supported smooth a_1(s) equal to1 near y, and a_0=0. For a fixed integer q>=4 choose a_2,...,a_(q+2) successively in the finite polynomial sum a_j(s)t^j so that the coefficients of t^0,...,t^q in its Helmholtz image vanish. The coefficient at order j contains (j+2)(j+1)a_(j+2) plus known lower terms, so this recursion is possible. All coefficients remain supported in the patch. Multiply by a cutoff in t equal to1 near0 and extend by zero elsewhere on the exterior to obtain a compact smooth w with zero whole-boundary trace and partial_nu w(y)=1. Its source f=(Delta+k^2)w is O(t^(q+1)) with the corresponding differentiated Taylor bounds near the wall.

Let f_delta cut off f for t<delta and agree with f for t>2delta, using a smooth cutoff with derivatives O(delta^-j). Then f_delta is compactly supported strictly in G_D and f_delta->f in H^q: for derivatives of order j<=q the cutoff-layer terms are O(delta^(q+1-j)) on a region of volume O(delta), and the remaining omitted derivatives also tend to zero. Let w_delta solve the outgoing zero-Dirichlet source problem for f_delta. The fixed source estimate of Section1 gives w_delta->w in H^(q+2) on a collar, hence in C1 up to its wall. If P_y were identically zero, the source representation, whose integrand is separated from the wall for each delta, would give partial_nu w_delta(y)=0. Its limit contradicts partial_nu w(y)=1. This proves the assertion.

P_y is outgoing and homogeneous in z throughout G_D. If its far field were identically zero, Rellich and unique continuation would make it identically zero, a contradiction. Thus partial_nu U_D(y;-omega) is nonzero for some omega by(1). Similarly, for every interior x, U_D(x;-omega) is nonzero for some omega: otherwise G_D(x,.) would have zero far field and vanish off its pole by Rellich and unique continuation, contradicting its nonzero fundamental singularity. Removing one point from a connected open subset of R3 leaves it connected, by small-ball detours of paths. The nonzero direction in either case can be chosen different from -d, by continuity of the coefficient in omega.

## 3. Actual real rank-two control from centers in any exterior open set

Fix any nonempty open V in G_D on which U_D(.;d) is nonzero. For an interior x outside closure V define K_x(z)=U_D(z;d)G_D(x,z). For a boundary y define K_y(z)=U_D(z;d)P_y(z). In each case the complex values K(z), z in V, span C as a REAL vector space.

If the span had dimension at most one, there would be c!=0 such that Im(cK(z))=0 on V. This is a real analytic identity in z. It extends throughout G_D minus{x} in the interior case, or G_D in the boundary case. Choose omega!=-d for which the coefficient A(omega) in Section2 is nonzero. Then(1) gives

 K(R omega)=exp(ikR(1+d dot omega)) A(omega)/(4pi R)+O(R^-2).  (2)

The positive number k(1+d dot omega) allows sequences of real R tending infinity with any two chosen limiting phases, for example ones making c A exp(ikR(1+d dot omega)) purely real nonzero and purely imaginary nonzero. Multiplying Im(cK)=0 by R on the latter sequence contradicts(2). Thus the span is two-dimensional. Dividing K_x by any positive fixed smooth defining function at x does not change the assertion. The proof uses continuation of a kernel identity in its SOURCE variable, not extra data for the original inverse problem. The actual centers remain in V; they are not sent to infinity physically.

## 4. Exact many-ball family and its full derivative

Fix any finite list of distinct centers z_1,...,z_N in a relatively compact subset of V. Balls with sufficiently small positive radii a_j have disjoint closures in G_D. The augmented exterior is connected: each path entering a ball can be replaced by a path in a small surrounding annulus, and the finitely many disjoint annuli can be chosen separated. The obstacle D_a is therefore admissible.

Use the exact background layers

 U_a(x)=U_D(x)+sum_j a_j integral_(S2) G_D(x,z_j+a_j t) mu_j(t)dS_t.           (3)

The jth new-wall equation, evaluated at z_i+a_i s, is

 S_ii(a_i)mu_i + sum_(j!=i) a_j integral G_D(z_i+a_i s,z_j+a_j t)mu_j(t)dS_t
       =-U_D(z_i+a_i s),                                                   (4)

where S_ii has kernel a_i G_D(z_i+a_i s,z_i+a_i t). Work with the entire spaces (L2(S2))^N -> (H1(S2))^N. At a=0 the diagonal kernel is 1/(4pi|s-t|). Its eigenvalue on every degree-l spherical harmonic is1/(2l+1), from the Newton expansion and addition formula, so it is an isomorphism L2->H1. The diagonal difference is O(a_i) in that operator norm; the cross terms are O(a_j). To check the norm including all modes, subtract 1/(4pi r) from exp(ik a_i r)/(4pi r), r=|s-t|. The first remainder is constant O(a_i); the rest and its first tangential s derivative are O(a_i^2). Background and off-diagonal kernels and those derivatives are smooth bounded. Cauchy-Schwarz in t bounds both the L2 output and its first tangential derivatives. This also proves smooth parameter dependence of every order: the exponential series and the smooth interior kernels may be differentiated in a on a small parameter neighborhood, with their first tangential derivatives uniformly controlled. At negative radii this is just a mathematical kernel extension via exp(ik a_i|s-t|)/(4pi|s-t|); all scattering claims use positive radii only.

Thus the block inverse exists by a norm-convergent Neumann series near0, and the solved full densities depend C-infinity on a. At0, mu_j=-U_D(z_j), since the constant harmonic eigenvalue is1. Differentiating(3) on any fixed compact set separated from the centers, up to the old wall, gives

 partial_(a_j) U_a(x)|_(a=0)=-4pi U_D(z_j)G_D(x,z_j).                     (5)

This is a complete field derivative, not a finite-mode approximation. Smooth old-boundary derivatives follow by differentiating the smooth background kernel there; every layer has exactly zero old trace. Division by old normal distance is also smooth: a function f zero at t=0 obeys f(s,t)/t=integral_0^1 partial_t f(s,lambda t)dlambda. Formula(5) therefore holds for the quotient, with G/t replaced at the boundary by P_y. The same exact layers give convergence U_a->U_D in each fixed local C^m norm away from the centers, in the divided norm up to the old wall, and in weighted outgoing norms at infinity, and F_(D_a)->F_D in every C^m angular norm. Norm constants may depend on the fixed centers and their separations. The actual old-wall normal reaction is the corresponding derivative of G_D in(3), and is not omitted.

The solved layer is outgoing, has zero total trace on EVERY old and new boundary, and is homogeneous in the actual exterior. Fixed-domain uniqueness identifies it with the original-plane physical U_(D_a). No arbitrary source strength is chosen: all mu_j solve(4).

## 5. No new complex zeros in the complete collars of the added balls

This step is needed because convergence away from the centers alone would not control new zero walls close to the balls. Fix small disjoint closed neighborhoods B_(2delta_j)(z_j) in V; decrease their radii so k delta_j<pi/4. In B_(2delta_j) write the actual field as v_j plus the free outgoing single layer of sphere j, where

 v_j(x)=U_D(x)+sum_(i!=j) a_i integral G_D(x,z_i+a_i t)mu_i(t)dS_t
                    +a_j integral H_D(x,z_j+a_j t)mu_j(t)dS_t.

It is homogeneous and analytic in the WHOLE neighborhood, has uniform C^2 bounds, and converges there to U_D as all radii tend0. In particular v_0:=v_j(z_j) stays bounded away from zero. Decompose it exactly as

 v_j(z_j+x)=v_0 j_0(k|x|)+g(x),   j_0(s)=sin(s)/s,

where g is a homogeneous Helmholtz solution, g(0)=0 and |g(x)|<=C|x| with a uniform C^2 bound. The actual sphere response separates linearly into these two incident fields, because the free small-sphere Dirichlet layer is invertible by the same L2->H1 proof. For the radial part its exact total solution is

 v_0 [j_0(kr)-j_0(ka)h_0(kr)/h_0(ka)]
       =v_0 exp(-ika) sin(k(r-a))/(kr),     a=a_j, r=|x|.                   (6)

For g, its trace g(a s) has H1(S2) norm O(a). The scaled solved free density consequently has L2 norm O(a), and on r=delta_j its outgoing layer is O(a^2/delta_j). Its total field e therefore has boundary values zero at r=a and |e|<=C delta_j at r=delta_j, for 0<a<delta_j/2. All constants are independent of sufficiently small a and of the other small radii.

An explicit real radial Helmholtz function on this annulus is

 b(r)=(delta_j/r) sin(k(r-a))/sin(k(delta_j-a)),

with values0 and1 at the inner and outer boundaries and positive values between. The Dirichlet maximum principle for Delta+k^2 holds on this annulus since k^2<lambda_1(B_(delta_j))=pi^2/delta_j^2<=lambda_1(annulus). One elementary proof of the ball inequality is to set w=r f(r,omega), use integral_0^delta |partial_r f|^2 r^2 dr=integral_0^delta |partial_r(rf)|^2 dr for functions with zero outer trace (the endpoint terms vanish), apply the interval Dirichlet Poincare inequality, and retain the nonnegative angular energy. A negative-part test then proves comparison for the Helmholtz operator. Apply it to C delta_j b plus or minus Re e and Im e. It gives |e|<=sqrt(2) C delta_j b. Since sine(s)/s is positive and uniformly bounded above and below on[0,pi/4], and a<delta_j/2,

 b(r)<=C'(1-a/r),
 |e|/(1-a/r)<=C'' delta_j,        a<r<=delta_j.                            (7)

Meanwhile the factor in(6) divided by1-a/r is exp(-ika) sin(k(r-a))/(k(r-a)), which tends uniformly to1 as delta_j tends0. Choose the fixed delta_j small enough relative to the nonzero U_D(z_j), then all radii small enough that v_0 stays close to that value. Equations(6)-(7) show the complete quotient U_a/(1-a/r) is nowhere zero on a<r<=delta_j, with a uniform positive lower bound in modulus. The quotient extends continuously and smoothly to r=a by its zero trace and elliptic smoothness. The same positive lower bound holds at that limit, so the actual boundary normal derivative is nonzero there. The constants may depend on the centers; no uniform estimate as centers collide or approach D is required.

## 6. Finite-dimensional transversality, including the old boundary

Choose R so large that |U_D|>=3/4 outside B_R; this follows from the unit plane and the outgoing O(1/r) remainder. Choose a smooth positive rho_D equal to normal distance near partial D and to1 away from a compact collar. The quotient W_D=U_D/rho_D extends smoothly to the old boundary. Its zero set in closure(G_D) intersect closure(B_R) is compact. It misses any fixed relatively compact subset of V on which U_D is nonzero. If this zero set is empty, no ball controls are necessary and the following conclusion already holds.

Otherwise fix a smaller nonempty relatively compact open V_0 in V where U_D is bounded away from zero. For each point of that compact zero set, Section3 supplies two centers in V_0 for which the two derivatives in(5), divided by rho_D and interpreted at the old wall as in Section4, are real linearly independent. Continuity preserves this property in a neighborhood of that point. A finite cover supplies a finite list of centers; they may all be taken distinct, since independence is open and deleting finitely many points from V_0 does not destroy its span. Use exactly these centers in(3)-(4).

On the complement of sufficiently small fixed neighborhoods of the centers, a joint map (x,a)->W_a(x):=U_a(x)/rho_D(x) is C-infinity up to the old boundary and for a in a neighborhood of0. Its parameter derivative has real rank two on a neighborhood of the compact old zero set when |a| is sufficiently small. Away from that neighborhood, W_a remains nonzero by compactness and uniform convergence. The artificial sphere boundaries around the centers lie in the nonzero regions controlled by Section5. Outside B_R, increasing R first if needed, the uniform weighted estimate from(3) makes U_a nonzero. Therefore every possible zero not already excluded lies where the joint parameter derivative has rank two. This applies both to the interior map and its restriction x in partial D.

We recall and prove the smooth finite-dimensional fact used here. If a C-infinity map f:X times I->R^s is a submersion along f=0, where X is a finite-dimensional smooth manifold and I an open subset of R^N, then for almost every a in I, f(.,a) is transverse to0. The implicit function theorem makes Z=f^-1(0) a smooth manifold. The projection Z->I has surjective derivative at (x,a) exactly when D_x f is onto: the tangent equation is D_x f v+D_a f b=0, and, since the combined derivative is onto, solvability for all b is equivalent to surjectivity of D_x f. Thus the assertion is Sard's theorem for that projection, applied in countably many charts.

For completeness the C-infinity Sard statement needed here has the following elementary proof. For f:R^n->R^m work locally on compact cubes and induct on n. If n<m the image has m-measure zero by a Lipschitz cube cover, with O(delta^-n) images of diameter O(delta). At a critical point where some first derivative is nonzero, change coordinates to make the first component a coordinate; slice at that coordinate. The remaining map has dimensions n-1,m-1 and is critical on the relevant slice. Induction and Fubini, using compact subpieces for measurability, give a null critical-value set there (this case is empty for m=1). It remains to treat C_1={Df=0}. Let C_j consist of points where all derivatives of orders1 through j vanish. On C_j minus C_(j+1), some derivative of order j has nonzero gradient, so its zero set is a smooth hypersurface containing C_j locally. The restriction of f to it is critical because Df=0; induction on n handles its values. These pieces are covered by countably many charts. On C_q, Taylor's theorem at a point in each cube that meets C_q bounds the image of C_q in that cube by a ball of diameter O(delta^(q+1)). Its total m-measure is bounded by O(delta^(m(q+1)-n)), tending to0 for q sufficiently large. This proves Sard, with the dimension-zero case immediate. Coordinate changes are locally Lipschitz on compact subcharts and preserve null sets. Only C-infinity maps are used, never a C1 unequal-dimension Sard assertion.

Apply the fact separately to the interior x-manifold and to the OLD boundary x-manifold, using the finite zero neighborhood just described; countable charts cover them. Intersect their two full-measure sets of parameters. This intersection meets every sufficiently small positive cube (0,epsilon)^N. Choose radii there. Then W_a is transverse to zero in the interior and on partial D. Near new balls Section5 gives no zeros of the quotient by their boundary distance. A new positive defining function rho_a can be chosen equal to rho_D near the old wall, to r-a near each new wall, and positive elsewhere, equal to1 at infinity. Multiplication by a nonvanishing smooth real factor preserves transversality at zeros. Hence U_a/rho_a has precisely the property in(B). This proves the existence assertion for arbitrarily small positive radius vectors, and not for every such vector.

## 7. Stability under actual smooth ambient changes

At the now fixed selected D_a, choose a containing sphere on whose outside the field is uniformly nonzero. All zeros of its divided field are in a compact manifold with boundary. Real rank two at those zeros, and rank two for the boundary restriction at its boundary zeros, have positive lower singular-value bounds on small compact zero neighborhoods. The field is bounded away from zero on their compact complement. These properties persist under sufficiently small C1 changes of the divided field and its boundary restriction.

We justify such changes for actual obstacles. Let T be a smooth ambient diffeomorphism close to identity in C^r, supported strictly inside that containing sphere, with r for example at least8. Pull the Helmholtz variational problem for T(D_a) back to the fixed truncated exterior X. Its coefficients are

 A_T=det(DT) (DT)^-1 (DT)^-T,       n_T=det(DT),

in the form integral_X(A_T grad v dot grad conjugate w-k^2 n_T v conjugate w) minus the SAME exterior DtN term on the containing sphere. The inner trace space is unchanged and the outer forcing partial_r p-T_k p is unchanged because T is identity there. For T sufficiently C1 close to identity, this operator differs by a small bounded map H1->(H1)' from the fixed invertible one in F. A Neumann series gives a uniformly bounded inverse and H1 convergence of the pulled-back total solution to U_a. Real uniform ellipticity is retained because DT stays close to identity. This is a fixed local real perturbation argument, not a complex global-width estimate.

The local difference equation has forcing made from (A_T-I)grad U_a and (n_T-1)U_a. Tangential difference quotients in fixed flattened inner charts, the elliptic equation for the second normal derivative, and interior cutoff estimates give convergence in H^s for any fixed s allowed by the C^r coefficient convergence. Taking r>=8 gives C2 convergence on the whole compact truncated exterior (use H^s embedding with s>7/2). This estimate can also be obtained by applying the same estimates to the difference after its H1 bound; all coefficients and finitely many derivatives are uniformly bounded. Both pulled-back total fields have zero inner trace. Their quotients by a fixed defining function consequently converge in C1 by the integral formula in Section4. On the physical new domain, rho_a composed with T^-1 is a positive defining function; replacing it by actual distance near the boundary multiplies the quotient by a nonzero smooth factor. Interior and boundary transversality are unchanged. The exterior outgoing map applied on the fixed outer sphere gives convergence of the far fields in every fixed C^m and uniform weighted convergence beyond that sphere. There the total field remains nonzero. This proves the stability assertion of(B) for all sufficiently small smooth C^r diffeomorphisms, with constants depending on the selected actual obstacle.

## 8. Dense nowhere-analytic boundaries inside that physical neighborhood

A compact smooth embedded surface admits arbitrarily small C-infinity perturbations with no open analytic patch. Here small C-infinity means arbitrarily close in any prescribed open neighborhood for the usual Frechet topology, so one may in particular impose the small C^r bound in Section7. We provide the argument to specify its scope.

Use normal graphs of sufficiently C1-small smooth scalar functions over the compact surface, a Frechet open set. Such graphs are embedded and realized by ambient diffeomorphisms supported in disjoint tubular collars, via a cutoff in normal distance. A finite collection of fixed Euclidean graph projections covers all sufficiently small graphs; take countably many closed rational disks with nonempty interior compactly inside their graph domains. An analytic surface patch has, in one such Euclidean chart and on one smaller disk, graph derivatives bounded by M L^|alpha| |alpha|! for some positive integers M,L and every multiindex alpha. This follows from its convergent local real power series on a slightly larger disk, or its local complex power series and Cauchy estimates.

For each chart,disk,M,L, the set satisfying these bounds is closed relative to that Frechet open set, by continuity of every graph derivative. It has empty interior. To see this at a member, a smooth graph perturbation supported inside the chart can be made arbitrarily small in the finitely many derivative norms defining any given open neighborhood, yet have a derivative of some larger order q exceed twice the specified M L^q q! bound at a point inside the disk. For instance take a cutoff equal to1 near that point times N^(-s-1) sin(N x_1+theta), where s bounds the finitely many controlled derivative orders and q>s+1; choose the phase so the qth derivative has maximal absolute value at the point, then N large. The old qth derivative is bounded by the prescribed bound and cannot cancel a perturbation larger than twice it. Local graph changes are realized by the normal-graph parametrization, which is a smooth continuous chart with continuous inverse for small embeddings; equivalently use a vertical ambient diffeomorphism supported within the Euclidean chart. The finite low-order smallness and embedding constraints are retained.

The Frechet space of smooth normal displacements on a compact surface is complete in the metric sum_(j>=0) 2^-j min(1,||f-g||_(C^j)), and every open subset is a Baire space. The standard nested-closed-ball proof gives Baire here: recursively choose a closed metric ball of radius<2^-j inside the preceding open ball avoiding the jth closed nowhere-dense set; completeness supplies a point in their intersection. Consequently the complement of the countable union of the preceding closed sets is dense. Every surface there has no analytic open patch, since any such patch would meet one of the disks and satisfy one of the factorial bounds. Apply this to all finitely many whole boundary components at once. The chosen perturbation lies in the physical stability neighborhood of Section7. Thus it preserves regular complex exterior zeros while making every boundary patch nowhere analytic. No analytic continuation through the old solid, nor a topology change during this final deformation, is used.

## 9. Actual two-obstacle uniqueness criterion

We prove(A), independently of genericity. Let E be an arbitrary admissible competitor with F_E=F_D. The scattered difference is outgoing with zero full far field. F gives U_E=U_D on the UNBOUNDED common exterior Omega, and nowhere else is equality assumed.

Suppose D is not contained in closure E. Pick q in D outside closure E, join q to infinity in the connected G_E, and take the last point y of this path in closure D before it leaves a large containing ball. The set of path times in closure D is nonempty compact, so this last point exists and lies on partial D, strictly exterior to E. After it the path is in Omega. In a small smooth boundary chart at y disjoint from closure E, the connected exterior half-chart meets that final path and hence lies wholly in Omega. It follows that the analytic field U_E, defined on BOTH sides of this patch, vanishes on the patch. Its normal derivative is not identically zero on any such open patch by the zero-Cauchy-data argument in Section1. At some point choose a constant phase so that the real part of U_E has nonzero gradient. The analytic implicit function theorem represents its zero set there by an analytic surface. Since the smooth wall patch is a two-dimensional submanifold contained in that regular surface, it coincides locally (or use the same graph projection and uniqueness of the implicit graph). This contradicts D having no analytic open patch. Thus D is contained in closure E.

For one-sided smooth open E, int(closure E)=E: a boundary graph has exterior points in every neighborhood of a boundary point. Since D is open, D subset closure E implies D subset E. If E differs from D, regular openness also implies E has a point outside closure D; otherwise E subset D by the same reasoning. Repeat the last-exit path argument with the roles reversed, producing an exposed patch of partial E strictly in G_D with its outside half-chart in Omega. There U_D=U_E=0 on the whole patch by boundary continuity. But the real map (Re U_D,Im U_D) has rank two at each of these zeros. Its implicit zero set is locally one-dimensional and cannot contain a smooth two-dimensional patch (its tangent space would have to lie in a one-dimensional kernel). Contradiction. Hence E=D. If E is empty the first patch argument still works; if D is empty, its far field is zero and Rellich would make a nonempty competitor's total field equal to the nowhere-zero plane in its connected exterior, contradicting its boundary trace. The empty case is therefore unique as well, although density in(C) is stated only for nonempty D.

## 10. Approximation near an arbitrary original obstacle and exact scope

Let D be any nonempty admissible obstacle and fix eta>0 and m. Some point on its boundary has nonzero normal derivative: otherwise both Cauchy data would vanish on every boundary patch, contradicting Section1 and the unit incident plane. Near such a point there is a nonempty exterior open V with compact closure in G_D, all of whose points have distance less than eta/4 from closure D and on which U_D never vanishes. Choose the centers furnished by(B) in a smaller such V. Their finite number and separations are now fixed. Take the positive radius vector supplied by Section6 small enough that every new ball is within eta/2 of closure D and that ||F_(D_a)-F_D||_(C^m)<eta/2. The latter follows from the exact layers and all-mode inverse in Section4; the radii can be chosen arbitrarily small within the full-measure parameter set. Since D is included in D_a, the Hausdorff distance of their closures is then <eta/2.

Next choose a nowhere-analytic perturbation from Section8 sufficiently small to retain Section7's regular-zero property, to move every point by less than eta/2 (with strict margins if necessary), and to change the far field in C^m by less than eta/2. Its image E is smooth, bounded, one-sided and has connected exterior because it is an ambient diffeomorphic image of D_a. It has precisely the SAME fixed coefficient-one incident plane and an outgoing scattered field by Section7's actual variational construction. All boundary traces are exactly zero. The two triangle inequalities give(C), and Section9 gives uniqueness of this E among ALL original admissible competitors.

This is a construction of nearby REFERENCES with singleton fibers, not a construction of a second member of any fiber. In particular, the balls and the final wall changes need not preserve F_D exactly. The theorem neither shows that D itself has regular zeros or a nowhere-analytic boundary, nor that an isolated hypothetical ambiguity can be deformed along with these operations. The original full target therefore remains unresolved. The full-class missing transfer is elimination or realization of the exceptional original pairs, not any omitted premise inside(A)-(C).

## 11. Dependencies, antecedents and reproduction

All carrying arguments are Sections1-10 and complete Appendix F. The elementary implicit function theorem, convergent Neumann inverse, finite-dimensional Taylor theorem, Fourier/Sobolev estimates, Green identity and Baire construction are used in their explicitly described settings. Sard's required smooth finite-dimensional version is proved in Section6. No numerical cutoff, measured extra incident direction or unprovided inverse-scattering theorem is a premise.

Contextual primary reference only: N. Honda, G. Nakamura, M. Sini, *Analytic extention and reconstruction of obstacles from few measurements for elliptic second order operators*, RICAM report2008-05, February18,2008, https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf, Sections2.1-2.2, Theorem2.2 and Corollaries2.3-2.4. The report's nonanalytic-boundary local nonextension mechanism is an antecedent. Its proof was read. Its analytic critical-set stratification and reconstruction theorem are NOT invoked: for the smooth patch in Section9 the zero-Cauchy-data extension and implicit function theorem suffice. The later paper is Math. Ann.355(2013),401-427, DOI10.1007/s00208-012-0786-0; no claim of byte identity of versions is made. There is no worldwide priority assertion.

The phase043 full-background small-ball mechanism is also an antecedent; Sections1,3-6 supply every part actually used here, including the new simultaneous controls and complete new-ball collars. F is copied byte-exact from its previously read complete text. The deterministic build materializes statement, complete proof and request. No certificate needs numerical replay because this is an analytic existence proof. Acceptance requires a fresh independent check of this entire submitted scope; no old verdict is a proof premise.


# Appendix F: complete fixed-domain carrying proof

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.



END VERBATIM C054 COMPLETE ORIGINAL PROOF

BEGIN VERBATIM C054 ACTUAL ORIGINAL REVIEW

# Independent verification result

Terminal verdict: PROVED
Run_id: 20260917T234708Z_4fd6c40cb31f
RH_MODE: AUDIT_RH
History visibility: submitted statement and complete proof, supplied agent contract, and the required verification skills. No earlier author verdict is a premise.
Mathematical helpers: gpt-6-astra with ultra reasoning, explicitly selected.

## Theorem and hypotheses

The audited theorem is exactly the submitted (A)–(C): unrestricted-competitor uniqueness of nowhere-analytic regular-zero references; actual small-ball construction of stable divided-field transversality from centers in any nonzero exterior open set; and density of such unique references in Hausdorff obstacle distance and each prescribed far-field C^m norm.

- k>0; d a real unit vector; incident plane exp(ik d·x) has coefficient exactly one.
- Admissible obstacles are bounded, open, smooth, one-sided, with connected exterior, allowing any permitted finite component count; competitors also include the empty obstacle.
- (A) The reference boundary has no nonempty relatively open real-analytic patch and the real differential of its actual total field has rank two at every exterior complex zero; competitors have no additional restrictions.
- (B) D nonempty; V any nonempty exterior open set with U_D nonzero. The centers must be fixed before a sequence of positive radii tends to zero; all fields must be actual outgoing fields satisfying every boundary condition.
- (B) Requires divided-field transversality separately on interior and boundary and openness under a finite C^r ambient topology.
- (C) Only density of unique references in Hausdorff obstacle and specified C^m far-field norms is asserted; no fixed-topology density or full-class uniqueness is asserted.

## Verdict and evidence

The complete submitted proof passes this mathematical audit. There are zero critical errors and zero gaps. The record contains 13 sequential records, including the hypothesis extraction, with 76 explicitly recorded local deductions, plus the external reference check.
The evidence is the analytic proof and the reconstructed implications below. No numerical residual, model consensus, hidden formal axiom, or old verifier verdict is used to establish the mathematical claims.
First unproved or false line within (A)–(C): none identified.

## Sequential audit

### 1. Fixed-domain foundation, Green kernel and source maps

- The fixed invertible Dirichlet variational problem plus trace lifting produces the claimed boundary/source solution maps; higher-order local estimates are deferred to the supplied Appendix F and use a fixed smooth domain.
- The Green correction solves exactly the whole-boundary trace problem. Analytic source dependence holds on neighborhoods separated from the boundary.
- Green reciprocity has no conjugation; outgoing leading flux terms cancel, and (Δ+k²)G=-δ yields the minus sign in the source representation.
- Expanding the source at Rω and applying the bounded correction gives coefficient U_D(x;−ω)/(4π), including fixed old-wall normal derivatives.
- Zero value and zero normal derivative remove both distributional interface terms; local analytic continuation then forces a nonzero plane total field to vanish, a contradiction.

### 2. Nonzero Poisson kernel at every wall point

- The normal Taylor recursion cancels source coefficients through order q while preserving zero trace and prescribed nonzero first normal jet.
- A collar cutoff of a source vanishing to order q+1 converges in H^q: its order-j layer terms scale as δ^(q+1−j), with vanishing layer volume.
- The fixed-domain source estimate implies convergence in H^(q+2), hence C^1, and contradicts identically zero Poisson kernel through the exact source representation.
- Rellich and connectedness give nonzero far-field coefficients for the Poisson kernel. For an interior Green pole, removing one point leaves the three-dimensional exterior connected, so identically zero far field contradicts the pole.
- Continuity permits choosing a nonzero coefficient at a direction ω≠−d.

### 3. Actual real rank-two control from centers in any exterior open set

- A real span of dimension at most one implies Im(cK)=0 with c≠0.
- This real-analytic identity continues through the connected source domain (punctured at the observation point when needed).
- The product expansion has leading phase exp(ikR(1+d·ω)) and O(R^−2) error, since the scattered part of U_D is O(R^−1).
- k>0 and ω≠−d make the radial phase rate positive. Choosing a sequence with a nonzero imaginary leading coefficient contradicts Im(cK)=0.
- The argument changes only a kernel's source variable and supplies real radius-control directions for the original fixed plane.

### 4. Exact many-ball family and its full derivative

- Disjoint exterior balls preserve exterior path connectedness by detours in disjoint annuli.
- The scaled trace equation is correct on every sphere, and background Green layers have exactly zero old-wall trace.
- The Newton single-layer eigenvalues 1/(2l+1) give an isomorphism L²(S²)→H¹(S²) on all degrees.
- Subtracting the singular Newton kernel leaves an O(a) constant plus a remainder with O(a²) first tangential derivative; this controls the full operator norm. Off-diagonal and regular kernels are smooth.
- The operator-valued smooth extension across zero parameters and Neumann inverse give μ_j(0)=−U_D(z_j). Differentiating the full field yields −4πU_D(z_j)G_D(x,z_j).
- Division by old distance uses the exact normal integral formula. Far-field convergence follows from smooth source-parameter kernels and their outgoing expansions.
- For positive radii, uniqueness identifies the layer solution with the exact physical field; no independent source strengths or auxiliary illumination are substituted.

### 5. No new complex zeros in the complete collars of the added balls

- The local incident field v_j includes all other Green layers and the self regular correction, is homogeneous throughout a fixed center neighborhood, and is uniformly smooth.
- Splitting v_j into v_0 j_0(kr)+g gives g(0)=0 with O(r) size; its scaled trace and solved free density are O(a).
- Direct substitution verifies the exact radial identity v_0 exp(−ika) sin(k(r−a))/(kr).
- On r=δ, the residual g response is O(δ)+O(a²/δ)=O(δ); it vanishes exactly at r=a.
- The radial barrier is positive and solves Helmholtz. kδ<π/4 implies k²<λ_1(B_δ)≤λ_1(annulus), validating real/imaginary comparison despite the positive zeroth-order coefficient.
- The comparison yields |e|/(1−a/r)≤Cδ. Choose δ using uniform bounds on an initial fixed larger neighborhood and then choose all radii small; the main quotient stays away from zero.
- Boundary smoothness extends this positive modulus bound to r=a, proving nonzero normal derivative on every new wall.

### 6. Finite-dimensional transversality, including the old boundary

- The divided-field zero set is compact because the actual total field is uniformly nonzero at infinity. A compactly contained control set V_0 can be chosen disjoint from that zero set.
- At every old zero, Section 3 and the exact derivative furnish two independent real parameter directions; openness and compactness supply finitely many distinct fixed centers.
- Uniform convergence excludes new zeros away from the old zero neighborhood, except center collars, which Section 5 separately excludes. Parameter rank two persists near every remaining possible zero.
- For f(x,a)=0, the tangent equation shows the parameter projection on the zero manifold is surjective exactly when D_x f is onto, assuming the joint derivative is onto.
- The supplied smooth Sard proof covers n<m, nonzero first derivative via slicing, derivative-vanishing strata via hypersurfaces, and the final flat stratum by Taylor cube covers.
- Applying Sard separately to the interior and old boundary gives a full-measure intersection meeting every sufficiently small positive parameter cube.
- A new boundary defining function changes the quotient only by a smooth nonvanishing factor at relevant zeros; new walls have no quotient zeros. The conclusion is a sequence of radius vectors, not all small vectors.

### 7. Stability under actual smooth ambient changes

- On a compact manifold with boundary, surjectivity at interior zeros together with tangential surjectivity at boundary zeros gives finite neighborhoods with positive singular-value bounds. Nonvanishing on the remaining compact set is open.
- For T close to identity and equal to identity near the outer sphere, change of variables gives exactly A_T=det(DT)DT^−1DT^−T and n_T=det(DT); the fixed DtN and the coefficient-one plane forcing do not change.
- The coefficient perturbation is small H¹→(H¹)' and preserves uniform ellipticity; the fixed inverse thus persists and gives H¹ convergence.
- Fixed-chart boundary estimates applied to the difference equation, and the unchanged outgoing extension across the artificial outer sphere, give C² convergence for a sufficiently large finite r; r≥8 is sufficient.
- Zero trace and the normal integral identity turn C² convergence of total fields into C¹ convergence of divided fields, including their boundary restrictions.
- Replacing a pulled-back defining function by physical distance multiplies by a positive smooth factor. Fixed outer-sphere outgoing maps control far fields and exclude zeros at infinity.

### 8. Dense nowhere-analytic boundaries inside that physical neighborhood

- A compact smooth embedded boundary admits a common small normal-graph neighborhood and finitely many fixed Euclidean projection charts covering all its sufficiently small perturbations.
- Every analytic patch contains a rational closed disk on which all Euclidean graph derivatives satisfy one integer-indexed factorial bound M L^|α| |α|!.
- For each fixed chart, disk, M, L, the derivative-bound set is relatively closed in the smooth normal-graph topology.
- At a member, a localized high-frequency vertical graph perturbation tends to zero in each of the finitely many controlled low-order norms, while an unbounded higher derivative breaks its factorial bound. Passing back to the normal-graph chart preserves the required finite-order smallness.
- Thus each bound set is nowhere dense. Completeness of the smooth-function Frechet metric and the supplied nested-ball argument give a dense complement of their countable union.
- Such perturbations can be ambiently realized in tubular collars, simultaneously on all components and inside the stability neighborhood from Section 7; no topology change is used at this stage.

### 9. Actual two-obstacle uniqueness criterion

- Rellich gives equality only on the unbounded component of the common exterior; the proof retains this precise restriction.
- If D is not contained in closure(E), a point in D∩G_E admits a path to infinity in connected G_E. Its last intersection with closure(D) exposes a smooth D patch disjoint from E with exterior half-chart in the unbounded common exterior.
- U_E is analytic on both sides of that patch and vanishes there. Its normal derivative cannot vanish on the entire patch, by the earlier zero-Cauchy-data implication and nonzero plane behavior at infinity.
- At a point with nonzero derivative, one real phase component has nonzero gradient. Its analytic implicit zero surface must locally coincide with the smooth wall graph, contradicting absence of any analytic boundary patch.
- Regular openness of smooth one-sided obstacles turns D⊂closure(E) into D⊂E. If E≠D, regular openness also gives a point of E outside closure(D).
- Reversing the last-exit construction exposes an E patch in G_D. The actual U_D vanishes there, contradicting a rank-two real differential whose zero kernel has dimension one.
- The empty competitor and the empty-reference case satisfy the same argument or directly contradict the nowhere-zero plane trace. No nesting, spectral, size or component-connectivity restriction was added to E.

### 10. Approximation near an arbitrary original obstacle and exact scope

- A nonzero normal derivative occurs somewhere on the original boundary, because identically zero normal data together with Dirichlet data would force the nonzero plane total field to vanish.
- A small exterior neighborhood of such a point contains a relatively compact nonempty V where the field is nonzero and whose points are within eta/4 of the original closure.
- Apply the fixed-center sequence from B, then choose its radii small enough simultaneously for the eta/2 Hausdorff and C^m far-field margins.
- Choose the nowhere-analytic deformation inside the physical stability neighborhood and with displacement and far-field change below the remaining strict margins.
- The deformed obstacle remains nonempty, smooth, one-sided, bounded and with connected exterior; triangle inequalities give the stated approximation and A gives its unrestricted-competitor uniqueness.
- The construction does not preserve the original far field exactly and does not prove arbitrary-obstacle or full-class uniqueness. This scope is explicitly respected.

### 11. Dependencies, antecedents and reproduction

- The proof relies on the supplied Sections 1–10 and the actual appended fixed-domain proof; no prior verdict is used as a mathematical premise.
- Honda–Nakamura–Sini is explicitly contextual: its critical-set stratification and reconstruction theorem are not imported. Its citation and local nonextension antecedent are to be checked separately through the required reference workflow.
- The phase043 and byte-identity statements are provenance assertions, not carrying mathematical dependencies, and no inaccessible earlier argument is needed for the submitted reasoning.
- No numerical computation or unreported certificate supports a theorem step; this is an analytic existence proof.

### Appendix F: complete fixed-domain carrying proof

- Smooth-chart H¹ extension and Fourier truncation establish compactness; gradient plus the positive outer harmonic trace norm controls constants and is equivalent to H¹ on the connected truncated exterior.
- The explicit outgoing Hankel sum solves the radial equation. Factoring its coefficient at j=l−m gives exactly the displayed B_l product.
- For l≥1, the product error is bounded by m(m−1)/(2l), and missing tail coefficients by m²/l. Summing against M^m/m! yields B_l=e^(−iz)+O_M(1/l), with all fixed derivatives by Cauchy estimates.
- The real-axis Wronskian prevents simultaneous zeros of j_l,y_l. Finitely many low modes and uniform high-mode B_l bounds give one complex parameter neighborhood with nonzero denominators.
- T_lambda,l=−(l+1)/R+lambda[i+B_l'/B_l] has O(1/l) correction to the Laplace diagonal. Weighted trace norms make its correction compact H^(1/2)→H^(−1/2), with tail O(l^−2).
- The form is an analytic compact perturbation of the coercive reference form. Fredholm index zero follows from finite-rank approximation.
- The exact Wronskian flux is Im T_k,l=1/(kR²|h_l(kR)|²)>0. The imaginary Green identity forces every outer trace coefficient to vanish. The outgoing extension and analytic unique continuation then give trivial kernel and invertibility.
- The right-hand side enforces the original plane's exact outgoing difference condition. A local Neumann inverse provides parameter analyticity without any global resolvent assumption.
- Fixed-domain elliptic boundary estimates give the Sobolev source and derivative controls used earlier. Multiplication by exp(kt) proves interior Helmholtz analyticity via harmonicity in one more dimension.
- Factorial decay of 1/h_l(lambda R), or fixed-sphere Green representation, gives smooth far fields with all angular derivatives. Zero far field forces all outgoing harmonic coefficients to vanish, establishing Rellich.
- The optional reference to an amplitude identity in an unappended section 5 is not used: the supplied Wronskian alternative proves the required nonvanishing.

## External reference check

The prescribed arXiv theorem search did not return the cited result. The named primary report was then found and inspected; a retrieval non-match was not treated as a false-reference finding.
Definition 2.1 allows an analytic-set defining function without regular-gradient assumptions. The submitted smooth-patch argument is proved directly and does not silently equate that definition with a regular analytic graph.
The contextual critical-set and nonextension results occur at the stated locations in the [RICAM report](https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf). Bibliographic metadata agrees with the [publisher record](https://link.springer.com/article/10.1007/s00208-012-0786-0). These sources are contextual; the report's stronger reconstruction theorem is not imported.

## Scope limitations

Acceptance establishes only the submitted (A)–(C). It does not establish uniqueness for an arbitrary given original obstacle, preserve a hypothetical equal-data pair through perturbations, or resolve full-class uniqueness. The unchanged broader open arrow is elimination or realization of exceptional equal-data pairs of original admissible obstacles.
This is an independent mathematical audit, not a Lean/formal certificate or a numerical certificate. No formalization was run and no computational mathematical claim was made.
Historical provenance assertions about phase043 and prior byte identity were not used as proof premises. Only the actual appended text was checked.
No canonical control file, branch, other workspace, device-B state, or goal status was changed.

## Reproduction

Use the statement and full proof in the runtime-provided `prompt.md` for this Run_id, keeping its written order (Sections 1–11 followed by Appendix F). Read AUDIT_RECORDS.json or the run's memory channels for the checked deductions. Reconstruct Appendix F's Hankel/DtN calculations, Sections 4–5's exact layer and collar formulas, Section 6's Sard argument, and Section 9's two exposed-patch contradictions.
Repeat the reference search with the query recorded in the tool trace, then inspect the primary report at Definition 2.1, Theorem 2.2, and Corollaries 2.3–2.4. No runtime installation, numerical replay, paid API, or auxiliary illumination is required.
`verification.json` is the schema-validated machine verdict. `STATE_DELTA.json` describes only this isolated audit. `DEPENDENCY_GRAPH.mmd` records the mathematical dependencies. `CHECKSUMS.sha256` contains SHA-256 values for immutable output files, the input `prompt.md`, and the final run-memory snapshot; its paths are relative to the verification workspace. The runtime-owned `log.md` is still being written and is deliberately excluded from the checksum snapshot.

END VERBATIM C054 ACTUAL ORIGINAL REVIEW

## intuition
The complete original-wall real-rank argument is internal. Uniform fixed-plane material regularity and compact finite-parameter selection yield conormal transversality in every original isotopy class; finite zeros then rule out every exposed circle supplied by the accepted original-pair entrance. Both strict nesting orientations remain.

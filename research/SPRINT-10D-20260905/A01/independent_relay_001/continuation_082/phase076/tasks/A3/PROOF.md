# C082 A3: frequency transversality and a physical simultaneous-dilation obstruction

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE author research; no independent verification is claimed. The configured mathematical role is gpt-6-astra/ultra; effective backend identity is UNVERIFIED.

This is a standalone necessary-condition theorem for a hypothetical pair in the full original class. It does **not** prove uniqueness from the original one-frequency data. The frequency derivative introduced below is a mathematical diagnostic of the fixed obstacles, not an extra datum silently supplied by the original problem. Its exact scaling consequence uses the original fixed k, fixed d, and coefficient-one incident plane throughout the actual dilation path.

Provenance correction after targeted historical exposure: phase_030/S.md and P.md, read at 04:51 UTC after the present draft was assembled, already prove the nested-pair frequency transversality mechanism and its positive-mass identity. No novelty is claimed for frequency differentiation, that nested identity, or the sphere finite-channel warning. The added carrying scope here is arbitrary original pairs, including nonnested geometry, rough comparison boundaries, and hidden common-fluid pockets, using the individual rough-domain selfadjoint pairing; the actual common-dilation and rough quotient consequences are explicitly derived. The pre-dedup draft is preserved as PROOF_v1_before_phase030_dedup.md.

## Definitions and exact hypotheses

An obstacle D is a bounded open one-sided C-infinity subset of R^3 with connected exterior G_D=R^3\overline D. Neither D nor its boundary need be connected. The empty obstacle, if allowed, is handled by U=p and s=0. Fix d in S^2. For every real κ>0, write
\[
 p_\kappa(x)=e^{i\kappa x\cdot d},\qquad
 U_D(x;\kappa)=p_\kappa(x)+s_D(x;\kappa).
\]
The sound-soft trace is zero on the **whole** physical boundary, and only s_D is outgoing. Normalize its far field by
\[
 s_D(r\omega;\kappa)=r^{-1}e^{i\kappa r}F_D(\omega;\kappa)+O(r^{-2}).
\]
Other fixed common normalizations give the same equality and derivative-inequality conclusions. A common differentiable nonzero κ-dependent convention also preserves derivative inequality at a coincidence.

A dot denotes derivative in κ at the specified positive k, with D and d fixed. Every nearby incident field still has coefficient one. On any bounded exterior region, \(\dot U_D\) is smooth up to its own physical wall and obeys
\[
 (\Delta+k^2)\dot U_D=-2k U_D,\qquad
 \dot U_D|_{\partial D}=0.                                      \tag{1}
\]
The first lemma supplies the parameter justification; neither \(\dot s_D\) nor \(\dot U_D\) is asserted to be outgoing.

# Lemma 1: differentiating the physical direct problem

## statement

For each fixed obstacle in the above class, \(U_D(\cdot;\kappa)\) is real analytic in κ near every k>0 in every local smooth norm up to its physical boundary; its scattered far field is real analytic in κ with values in \(C^\infty(S^2)\). Equation (1) holds. In particular all differentiated own-wall traces vanish.

## proof

Here are the precise layer-potential facts and the argument, including why an interior Dirichlet resonance causes no exception. Put \(\Gamma=\partial D\), let ν point out of D, and set
\[
 \Phi_\kappa(x,y)=\frac{e^{i\kappa|x-y|}}{4\pi|x-y|},\quad
 S_\kappa\phi(x)=\int_\Gamma\Phi_\kappa(x,y)\phi(y)\,dS_y,\quad
 K_\kappa^{pot}\phi(x)=\int_\Gamma\partial_{\nu_y}\Phi_\kappa(x,y)\phi(y)\,dS_y.
\]
The following standard smooth-surface layer facts are sufficient, with these exact signs:
(a) the single layer has continuous trace, and its exterior-minus-interior normal derivative is \(-\phi\);
(b) the double layer has exterior-minus-interior value \(\phi\), exterior trace \((\frac12I+K_\kappa)\phi\), and continuous normal derivative;
(c) on a compact smooth surface the boundary operators \(S_\kappa,K_\kappa\) are compact on \(C^{m,\alpha}(\Gamma)\), \(m\ge0,\,0<\alpha<1\), and are analytic in κ in operator norm; potentials and their one-sided smooth traces depend continuously in the corresponding stronger density norms.

For clarity these facts do not assert continuation of the physical field through D. They concern an auxiliary integral potential, defined by its formula on both sides. Their local justification is the usual flattening calculation: split \(\Phi_\kappa=(4\pi|x-y|)^{-1}+H_\kappa\). The first kernel gives the Laplace jump \(\pm\frac12\phi\) by integration over a shrinking half-ball; its remainder with \(\phi(y)-\phi(x)\) is locally integrable. On a smooth surface \(\nu_y\cdot(x-y)=O(|x-y|^2)\), so the double-layer boundary kernel is of weak-singular order \(1/|x-y|\), as is S. Localization, subtraction of Taylor terms, and tangential differentiation give one order of smoothing on Hölder spaces, hence compactness by the compact embedding into the original Hölder space (or into an intermediate Hölder exponent). The κ Taylor series of \(e^{i\kappa r}\), and all of its differentiated remainder kernels, converge uniformly with these weak-singular majorants on the compact surface. This proves the operator-norm analyticity. The same localized estimates and the jump calculation give (c). These are smooth-boundary potential identities, with no nodal-boundary regularity assumption.

Fix a real \(\eta>0\), independent of κ, and use the combined potential
\[
 s_\kappa=(K_\kappa^{pot}-i\eta S_\kappa)\phi_\kappa,\qquad
 A_\kappa\phi_\kappa:=(\tfrac12 I+K_\kappa-i\eta S_\kappa)\phi_\kappa=-p_\kappa|_\Gamma.       \tag{2}
\]
For real κ>0, \(A_\kappa\) is Fredholm of index zero by compactness. To show injectivity, suppose \(A_\kappa\phi=0\). Its exterior potential is outgoing with zero whole trace and is therefore zero by exterior uniqueness. The jump relations give interior value \(v=-\phi\) and
\[
 \partial_\nu v=i\eta v.
\]
Green's identity in every component of D gives
\[
 \int_D(|\nabla v|^2-\kappa^2|v|^2)=i\eta\int_\Gamma |v|^2.
\]
The left side is real. Thus v and then its normal derivative vanish on the whole boundary. The zero extension is a distributional Helmholtz solution (both jumps are zero), and unique continuation, or the local Cauchy uniqueness obtained from this extension, gives \(v=0\). Hence \(\phi=0\). This step is valid at every interior Dirichlet eigenvalue as well. Fredholm index zero now gives invertibility.

The analytic family \(A_\kappa\) remains invertible for complex κ sufficiently close to k: write
\[
 A_\kappa^{-1}
 =[I+A_k^{-1}(A_\kappa-A_k)]^{-1}A_k^{-1}
\]
and use the norm-convergent Neumann series. Thus \(\phi_\kappa=-A_\kappa^{-1}p_\kappa\) is analytic. Applying this in successively higher \(C^{m,\alpha}\) spaces and using the layer regularity yields the asserted local smooth dependence up to Γ. The outgoing potential satisfies the physical problem and equals the prescribed solution by exterior uniqueness.

The far-field formula is
\[
 F_D(\omega;\kappa)=\frac1{4\pi}\int_\Gamma
 (-i\kappa\,\omega\cdot\nu_y-i\eta)e^{-i\kappa\omega\cdot y}
 \phi_\kappa(y)\,dS_y.                                        \tag{3}
\]
It is analytic in κ in every angular smooth norm by differentiation on the compact surface. Differentiating the PDE and the identically zero own-wall trace proves (1). For D empty all assertions follow directly from \(U_D=p_\kappa\). \(\square\)

# Lemma 2: outgoing differentiation of a difference at an exact coincidence

## statement

For two such obstacles, suppose \(F_1(\cdot;k)=F_2(\cdot;k)\). Let E be the unbounded component of \(G_1\cap G_2\). Then \(U_1=U_2\) on E. Moreover
\[
 Z:=\dot U_1-\dot U_2=\dot s_1-\dot s_2
\]
solves the homogeneous Helmholtz equation on E, is outgoing outside a large sphere, and has far field \(\dot F_1-\dot F_2\). Consequently, if that latter difference also vanishes, \(Z=0\) throughout E.

## proof

Rellich's lemma for the outgoing difference \(s_1-s_2\), followed by unique continuation on E, gives equality of the total fields there. Differentiating their equations gives
\[
 (\Delta+k^2)Z=-2k(U_1-U_2)=0\quad\hbox{on }E.                 \tag{4}
\]
It is important to prove radiation for the difference; differentiating an individual outgoing exponential creates a non-decaying term.

Choose a sphere S_R strictly outside both obstacles. Write \(W_\kappa=s_1(\kappa)-s_2(\kappa)\). For all nearby real κ and |x|>R, its exact outgoing Green representation is
\[
 W_\kappa(x)=\int_{S_R}
 [\,\partial_{n_y}\Phi_\kappa(x,y)\,W_\kappa(y)
      -\Phi_\kappa(x,y)\,\partial_n W_\kappa(y)\,]\,dS_y,        \tag{5}
\]
where n points out of B_R. The sign follows from applying Green's formula in the exterior, whose inner normal is -n. At κ=k, \(W_k=0\) in the exterior of S_R, so both Cauchy traces in (5) vanish. When (5) is differentiated, every differentiated-kernel term therefore vanishes, leaving
\[
 Z(x)=\int_{S_R}
 [\,\partial_{n_y}\Phi_k(x,y)\,Z(y)-\Phi_k(x,y)\partial_nZ(y)\,]\,dS_y.                      \tag{6}
\]
This is an outgoing field. Its far-field formula is the derivative of the far-field formula for (5), again with all differentiated-kernel terms zero, and is exactly \(\dot F_1-\dot F_2\). Rellich and continuation prove the last assertion. This proof retains the entire physical field through its complete Cauchy traces and does not discard a wall source. \(\square\)

# Lemma 3: the rough defect and simultaneous zero traces

## statement

If \(D_1\ne D_2\), after possibly interchanging indices the open set
\[
 \Omega=G_2\setminus\overline E
\]
is nonempty and bounded. Suppose that \(U_1=U_2\) and \(\dot U_1=\dot U_2\) on E at k. Then
\[
 U_2|_\Omega,\ \dot U_2|_\Omega\in H_0^1(\Omega),              \tag{7}
\]
and \(U_2|_\Omega\ne0\). No smoothness, Lipschitz condition, finite perimeter, or topology hypothesis on \(\partial\Omega\) is required.

## proof

Smooth one-sided obstacles are regular open. If each D_i were contained in \(\overline{D_{3-i}}\), their closures and interiors would coincide. Distinctness therefore permits a ball contained in \(D_1\setminus\overline D_2\); it lies in Ω. Outside a large ball all points lie in E, hence Ω is bounded.

The elementary boundary inclusions give
\[
 \partial\Omega\subset \partial G_2\cup\partial E,\qquad
 \partial E\subset\partial D_1\cup\partial D_2.
\]
For the second inclusion, a small ball away from both physical walls is either disjoint from the common exterior or contained in it; if it meets E, connectedness puts the entire ball in E.

On \(\partial D_2\) both \(U_2\) and \(\dot U_2\) are zero by their whole own-wall traces. At a point of \(\partial E\cap G_2\), the point lies on \(\partial D_1\). Approach it along E, where the two U fields agree and the two dotted fields agree. Continuity up to the own wall of D_1, and ordinary local continuity of the fields for D_2, make both traces zero. Points on both physical walls are already covered by the own-wall condition. Thus both fields vanish continuously on the whole boundary of Ω.

Extend \(U_2,\dot U_2\) by zero inside D_2, on a fixed enclosing ball. These extensions are Lipschitz: each is smooth up to its own smooth wall with zero trace, so extension by zero creates no first-order distributional jump; a finite boundary-chart cover gives bounded weak gradients, and hence Lipschitz representatives. Write C for a common Lipschitz/gradient bound. For f equal to either restricted field, with \(\delta(x)=\operatorname{dist}(x,\partial\Omega)\),
\[
 |f(x)|\le C\delta(x),\qquad|\nabla f(x)|\le C.
\]
Let \(\chi_\epsilon\) vanish for \(\delta\le\epsilon\), equal one for \(\delta\ge2\epsilon\), and interpolate linearly. The layer \(E_\epsilon=\{\delta<2\epsilon\}\cap\Omega\) has volume tending to zero by measure continuity, with no claimed linear rate. Since \(|f\nabla\chi_\epsilon|\le2C\) on that layer,
\(\chi_\epsilon f\to f\) in \(H^1(\Omega)\). Each cutoff is compactly supported in Ω and can be mollified there. This proves (7).

Finally \(U_2\) cannot vanish on nonempty open Ω: unique continuation in connected G_2 would give zero throughout G_2, contrary to its coefficient-one plane plus \(O(r^{-1})\) behavior. No field has been continued through a solid. \(\square\)

# Lemma 4: a quantitative frequency trace obstruction on every actual bounded global component

## statement

Let U be one actual physical total field at k, let V be any bounded global connected component of \(\{x\in G_D:U(x)\ne0\}\), and put \(v=\dot U|_V\). Then \(U|_V\in H_0^1(V)\), \(v\in H^1(V)\), and with
\[
 B_V(a,b)=\int_V(\nabla a\cdot\nabla\bar b-k^2a\bar b),\qquad
 \|a\|_{k,V}^2=\|\nabla a\|_{L^2(V)}^2+k^2\|a\|_{L^2(V)}^2,
\]
one has
\[
 B_V(v,U)=2k\|U\|_{L^2(V)}^2,\qquad
 \inf_{h\in H_0^1(V)}\|v-h\|_{k,V}\ \ge\ \sqrt2\,\|U\|_{L^2(V)}>0.          \tag{8}
\]
In particular the frequency derivative cannot have zero whole Dirichlet trace in the \(H_0^1\) sense on V.

If the entire boundary of V is smooth and split into fluid zero-wall pieces Σ and physical-wall pieces Γ_V, with outward normal n from V and \(q=\partial_n U\) on Σ, then
\[
 \int_\Sigma \dot U\,\bar q\,dS=2k\int_V|U|^2>0.              \tag{9}
\]
The physical-wall terms vanish because \(\dot U=0\) there; their vanishing is proved, rather than deleting the original physical source from a representation.

## proof

The zero extension across the physical wall is Lipschitz, and U vanishes on every boundary point of its global nonzero component. The cutoff proof in Lemma 3 gives \(U\in H_0^1(V)\). Lemma 1 and boundedness of V give \(v\in H^1(V)\). The weak differentiated equation tested with U gives the first equality in (8). Also
\[
 B_V(h,U)=\overline{B_V(U,h)}=0\quad(h\in H_0^1(V)).
\]
The eigenfunction energy identity is \(\|\nabla U\|^2=k^2\|U\|^2\). Thus for every h,
\[
 2k\|U\|^2=|B_V(v-h,U)|
 \le\|v-h\|_{k,V}\|U\|_{k,V}
 =\sqrt2\,k\|U\|\,\|v-h\|_{k,V}.
\]
Divide and take the infimum. For a smooth complete boundary, second Green identity gives
\(-\int_{\partial V}\dot U\,\partial_n\bar U=-2k\int_V|U|^2\), since U has zero trace. On Γ_V, \(\dot U=0\). This proves (9). For a rough V only (8) is asserted. \(\square\)

# Lemma 5: exact unit-plane scaling and translation

## statement

For a center a in R^3 and t>0, put \(D_{t,a}=a+t(D-a)\). It remains in the original admissible class. For every fixed original k,d,
\[
 F_{D_{t,a}}(\omega;k)
 =t\,e^{ik(1-t)a\cdot(d-\omega)}F_D(\omega;tk).                \tag{10}
\]
The incident coefficient remains exactly one.

## proof

First take a=0. The field \(U_D(x/t;tk)\) solves the exterior problem of tD at frequency k, and its incident part is \(e^{i(tk)(x/t)\cdot d}=e^{ikx\cdot d}\). Its scattered part is outgoing. Uniqueness identifies it with \(U_{tD}(x;k)\), and its large-r expansion gives \(F_{tD}(k)=tF_D(tk)\).

For a translation by b, the field \(e^{ikb\cdot d}U_D(x-b;k)\) has the same coefficient-one incident plane. Since \(|x-b|=r-\omega\cdot b+O(r^{-1})\), its far field is \(e^{ikb\cdot(d-\omega)}F_D(\omega;k)\). Now \(D_{t,a}=tD+(1-t)a\), yielding (10). Dilation and translation preserve boundedness, smooth one-sided boundary, connected exterior and pairwise distinctness. \(\square\)

# Exact hostile tests and the first unproved implication

These tests are supporting calculations, not replacements for an actual pair or an actual bounded global component.

1. **A single physical spherical channel can coincide without the complete plane response.** For a sound-soft ball of radius a centered at the origin under the actual coefficient-one plane, the outgoing partial-wave coefficient is
\[
 t_\ell(ka)=-j_\ell(ka)/h_\ell^{(1)}(ka).
\]
Every degree occurs in the plane expansion, with nonzero coefficient \(i^\ell(2\ell+1)\). Put x=ka and choose \(b=a+\pi/k\). Direct elementary formulas give
\[
 t_0(x)=(e^{-2ix}-1)/2,\quad t_0(x+\pi)-t_0(x)=0,
\]
but
\[
 t_1(x+\pi)-t_1(x)
 =-\frac{i\pi e^{-2ix}}{(x+i)(x+\pi+i)}\ne0.                 \tag{11}
\]
Thus no equal-data pair is furnished; the full plane responses differ in degree one already. At these fixed radii the frequency derivative of their degree-zero difference is
\[
 \partial_\kappa[t_0(\kappa b)-t_0(\kappa a)]_{\kappa=k}
 =-i(b-a)e^{-2ika}\ne0.                                     \tag{12}
\]
Exact equality on one shell/mode does not propagate radially in frequency. The sphere test also explicitly blocks promotion of finite-mode equality to all-mode equality.

2. **The nonzero boundary term in (9) is real.** In the auxiliary standing radial solution \(u(r;\kappa)=j_0(\kappa r)\), fix \(V=B_{\pi/k}\). At κ=k, \(u=0\) on its boundary, \(q=-k/\pi\), and \(\dot u=-1/k\) there. Hence
\[
 \int_{\partial V}\dot u\,q=4\pi^2/k^2
 =2k\int_Vu^2.
\]
It is false to differentiate \(U|_{\partial V}=0\) at one frequency and conclude \(\dot U|_{\partial V}=0\). The domain V is fixed in that differentiation; it is a zero wall only at that frequency. This example is not an incident plane or a physical counterpair.

3. **Scaling is not frequency flatness.** A putative pair equal at k remains equal if both its frequency and inverse geometric scale are changed together so that the products are fixed. This does not imply equality when frequency changes with the obstacles fixed. Formula (10) keeps these operations separate.

The first unproved implication for the original task is:
\[
 \text{a hypothetical pair has exact coincidence at the original geometry}
 \quad\Longrightarrow\quad
 \text{that coincidence is impossible}.
\]
The proved nonzero common-dilation derivative does not supply that implication: a differentiable vector-valued function may have an isolated simple zero. Likewise (8) requires a nonzero frequency trace, which physical propagation can supply; it does not show that supply is impossible.

# Main theorem: every hypothetical original coincidence is transverse to frequency and to common physical dilation

## statement

Fix k>0 and d in S^2. Let \(D_1,D_2\) be distinct bounded open one-sided C-infinity obstacles in R^3 with connected exteriors; no connectedness of the obstacles or their boundaries, convexity, analyticity, star-shapedness, symmetry, nesting, size, multiplicity or finite-parameter assumption is imposed. For each real κ near k, let \(F_j(\omega;\kappa)\) be the full complex far field of the outgoing sound-soft solution with the same coefficient-one incident plane \(e^{i\kappa x\cdot d}\).

If
\[
 F_1(\omega;k)=F_2(\omega;k)\quad\hbox{for every }\omega\in S^2,
\]
then
\[
 \partial_\kappa F_1(\cdot;k)\ne
 \partial_\kappa F_2(\cdot;k)                                \tag{13}
\]
as smooth functions on S^2.

For every center a, form the **actual admissible** obstacles
\(D_{j,t,a}=a+t(D_j-a)\). At the original fixed k,d and coefficient-one incident plane, their far-field difference has nonzero first derivative at t=1:
\[
 \left.\frac{d}{dt}\right|_{t=1}
 \left[F_{D_{1,t,a}}(\cdot;k)-F_{D_{2,t,a}}(\cdot;k)\right]
 =k\,[\partial_\kappa F_1(\cdot;k)-\partial_\kappa F_2(\cdot;k)]
 \ne0.                                                       \tag{14}
\]
Consequently, for this pair and each center, there exist constants c>0 and \(\epsilon>0\) such that
\[
 \|F_{D_{1,t,a}}(\cdot;k)-F_{D_{2,t,a}}(\cdot;k)\|_{L^2(S^2)}
 \ge c|t-1|\qquad(0<|t-1|<\epsilon).                         \tag{15}
\]
No uniform constant over all obstacles is asserted. This is a necessary physical realization constraint, not uniqueness for the original one-frequency data.

## proof

Suppose contrary to (13) that both the far-field values and their first frequency derivatives coincide. Lemma 2 makes both \(U_1=U_2\) and \(\dot U_1=\dot U_2\) on the unbounded common exterior E. Lemma 3 supplies a bounded nonempty Ω with
\(u=U_2|_\Omega\ne0\) and \(v=\dot U_2|_\Omega\), both in \(H_0^1(\Omega)\).
Their weak equations are
\[
 B_\Omega(u,\phi)=0,\qquad
 B_\Omega(v,\phi)=2k\int_\Omega u\bar\phi
 \quad\hbox{for every }\phi\in H_0^1(\Omega).
\]
Use φ=v in the first and φ=u in the second. The Hermitian symmetry of B gives
\[
 0=\overline{B_\Omega(u,v)}=B_\Omega(v,u)=2k\|u\|_{L^2(\Omega)}^2,
\]
contradicting k>0 and u nonzero. This proves (13), with every physical-wall trace and every hidden common-fluid part of Ω retained.

Apply (10) to the difference. Differentiating at t=1 gives
\[
 [\,1-ik\,a\cdot(d-\omega)\,]\,[F_1(\omega;k)-F_2(\omega;k)]
 +k[\dot F_1(\omega;k)-\dot F_2(\omega;k)].
\]
The first term is zero by the assumed original far-field equality; (13) gives (14). Analytic dependence and the exact scaling formula yield an \(L^2\) expansion
\[
 F_{D_{1,t,a}}-F_{D_{2,t,a}}=(t-1)G+O((t-1)^2),
 \qquad G=k(\dot F_1-\dot F_2)\ne0.
\]
For sufficiently small nonzero |t-1|, the remainder norm is at most \(\frac12|t-1|\|G\|\). Thus (15) holds with \(c=\frac12\|G\|\). \(\square\)

## Dependencies, limitations, and reproducibility

The inherited smooth-wall, outgoing uniqueness/Rellich, and analytic unique-continuation foundations are the exact facts proved/described in phase_075/tasks/B4/CARRYING_FOUNDATIONS.md. The rough cutoff mechanism is reproved above, rather than assuming a regular defect boundary. Layer-potential jump and compactness facts are stated with exact conventions and their local derivation in Lemma 1; the Fredholm/invertibility/analytic-family proof is included. No result from a retrieved research paper is a mathematical premise of this proof. Targeted native theorem search was performed and did not identify the derivative theorem; no novelty priority is asserted.

The exact additional historical dependency inspected for deduplication is phase_030/P.md Sections 2--7 and its scoped statement S.md. Section 2 supplies an independently written complete fixed-domain variational proof of analytic frequency dependence with all outgoing angular modes and no interior-resonance exception. The new proof above gives a combined-layer proof as well. Sections 3--4 establish the nested predecessor and explain why a positive scalar crossing or positive curvature cannot exclude an isolated coincidence. Sections 5--7 already use the actual full plane-wave sphere expansion to reject finite-channel/scalar promotion. These precedents are preserved and neither their historical verdict nor their narrower geometric scope is inherited as proof of the present extension.

The complete proof is an author object pending independent review. The original alternatives A/B remain unresolved. The execution source and raw output for the hostile sphere/radial checks are hostile_test.py and hostile_test_output.txt in this directory. No verifier, child agent, model session, Git, Goal or service action is performed by A3.

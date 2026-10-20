# R013 A_001 — a regular-wall gap and local isolation of an actual far-field fiber

RH_MODE = RETHLAS_ONLY. Fresh-context author A. Allowed history: the fixed R013 packet and the local R001 foundations / R012 scope reports listed in READ_LEDGER_001.md. No other R013 author's method has been read. Requested model/effort: gpt-6-astra/ultra; backend weights UNKNOWN. This is an author proof draft, not a nonauthor audit, a whole-problem blueprint, or a verified solution of CB2D.

The original fixed k>0, d in S¹, p(x)=exp(ik d·x) with coefficient exactly one, admissible smooth Jordan materials, complete complex far fields, and outgoing scattered parts are retained throughout the actual-field argument. The local theorem below has a complete author argument. Its novelty relative to the unavailable full R007/R008 proofs and the literature is UNKNOWN. No old acceptance label is used as a proof.

**Result of the independent attempt.** An initial corner-continuation calculation retains a genuine unproved continuation step. A different calculation proves a candidate local-isolation theorem in Hausdorff distance of the *closed materials*, without assuming that the competing boundary is a normal graph. It also gives a common omitted interior ball for a restricted same-data family. This does not exclude a second, isolated, distant member of the original far-field fiber.

## 1. Exact objects and what the proof is allowed to know

For an admissible D write

\[
 K_D=\overline D,\quad G_D=\mathbb R^2\setminus K_D,\quad
 \Gamma_D=\partial D,\quad U_D=p+s_D,\quad q_D=\partial_{\nu_D}U_D.
\]

Here \(\nu_D\) points from material into its own fluid, \(U_D=0\) on **all** of \(\Gamma_D\), and only \(s_D\) is outgoing. No \(q_D\) is a free density. In the original normalization,

\[
 s_D(r\theta)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}F_D(\theta)
              +O(r^{-3/2}).
\]

For two materials let \(E_{12}\) be the unbounded component of \(G_1\cap G_2\). Equal full complex far fields give \(U_1=U_2\) on \(E_{12}\), and initially nowhere else.

For nonempty compact sets the Hausdorff metric used here is

\[
 d_H(K_1,K_2)=\max\{\sup_{x\in K_1}\operatorname{dist}(x,K_2),
                         \sup_{y\in K_2}\operatorname{dist}(y,K_1)\}.
\tag{1.1}
\]

This is not a norm of a boundary graph. The competitor may have arbitrarily folded smooth boundary, no uniform curvature bound, and hidden common fluid. No geometric deformation is assumed to preserve the data.

### Local and standard dependencies, with their exact use

1. Smooth Dirichlet regularity on each original smooth wall: \(U_D\) is smooth from its own fluid side. Constant-coefficient Helmholtz solutions are real analytic in their open domain. One way to see the latter is the harmonic lift \(e^{kt}u(x)\) in three real variables.
2. Two-dimensional Rellich and interior unique continuation: the outgoing difference with zero full far field vanishes outside a large circle, and then on \(E_{12}\). In a circle expansion the outgoing modes are \(a_nH_n^{(1)}(kr)e^{in\theta}\); zero complete far field makes every \(a_n\) zero. No finite angular sampling is substituted.
3. Smooth compact Jordan curves have an injective normal tubular neighborhood. Below it is used only for a *fixed reference wall*. A competing wall need not have a comparable tubular radius.
4. The following local-source theorem is load-bearing:

   **Accessible common-wall propagation.** For two original admissible obstacles with equal full far field, if their walls agree on a nonempty open arc with the same material side and with the exterior collar in \(E_{12}\), then the complete walls and materials agree.

   Source identifiers: paper_id=`local-CB2D-R001`; theorem_id=`C/EXPOSED_GEOMETRY_DRAFT.md §4`, using its §3 and `C/BOUNDARY_ORDER_AND_TRANSFER.md §§2–4`; arXiv_id=not applicable. These local files were read in full, including the erratum on the finite-order dependency. The historical “BO missing” wording in the exposed-geometry draft is superseded by the supplied self-contained boundary-order proof; it is not silently ignored.

   The exact boundary-order input is: a nonzero real Helmholtz solution, smooth up to a C∞ Dirichlet wall from one side, has at each wall point a finite first nonzero Taylor term; this term is a nonzero homogeneous harmonic polynomial vanishing on the tangent line. It does **not** say that the wall is analytic.

   The part of the propagation proof used here is worth recalling. If two tangent wall graphs \(f,g\) separate on intervals approaching a point, an actual zero arc in the fluid gives
   \[
   0=(g-f)\int_0^1\partial_y h(s,f(s)+t(g-f)(s))\,dt .
   \]
   The integral is zero on those open intervals, hence flat at their accumulation point. If \(P_m\) is the first nonzero harmonic jet, this forces both \(P_m(s,0)=0\) and \(\partial_yP_m(s,0)=0\), contradicting the harmonic polynomial recurrence. Thus the set of accessible same-side common-wall points is closed as well as open on the connected original wall. Jordan interiors then agree. This is the actual point at which the complete wall, not just a local arc, is used.

No external paper result is imported. The supplied historical source reports are not claimed to be original mathematical sources or independently re-audited ancestor files. The new lemmas below do not use an interior inverse, a selected resonance basis, or a spectral nonresonance assumption.

## 2. Full actual-source calibration and a regular wall point

Let \(L=\Delta+k^2\). Extend the actual total field by zero:

\[
 W_D=U_D\ \hbox{in }G_D,\qquad W_D=0\ \hbox{in }D .
\]

The zero Dirichlet trace gives \(W_D\in H^1_{\mathrm{loc}}\). For a compactly supported smooth test \(\varphi\), Green's formula on the actual fluid, whose inner outward normal is \(-\nu_D\), gives

\[
 \langle LW_D,\varphi\rangle
 =\int_{G_D}U_D L\varphi
 =\int_{\Gamma_D}q_D\varphi\,ds.
\tag{2.1}
\]

Thus there is the **full** wall source \(q_D\delta_{\Gamma_D}\), with positive sign. There is no derivative of a delta and no material-interior homogeneous-field interpretation. Since \(L\Phi_k=-\delta\),

\[
 W_D=p-S_{\Gamma_D}q_D,\qquad
 F_D(\theta)=-\int_{\Gamma_D}e^{-ik\theta\cdot y}q_D(y)\,ds_y.
\tag{2.2}
\]

For completeness, \(W_D-p+S_{\Gamma_D}q_D\) is an entire homogeneous outgoing solution. Its imaginary Green identity on a large circle has zero interior imaginary part and outgoing limit \(\|F\|_2^2/(8\pi)\); hence its far field is zero and Rellich gives the representation. Both the plane term and the entire original wall were needed to state this argument correctly.

On any common large physical circle the original inhomogeneous exterior condition remains

\[
 (\partial_r-\Lambda_{\mathrm{out}})U_j
       =(\partial_r-\Lambda_{\mathrm{out}})p.
\tag{2.3}
\]

Nothing below replaces (2.3) by a homogeneous outgoing condition on \(U_j\).

**Regular-point lemma.** Every actual \(q_D\) is nonzero at at least one wall point.

If \(q_D\equiv0\), (2.1) makes \(W_D\) an entire homogeneous Helmholtz solution. It vanishes on the nonempty open set \(D\), hence everywhere. This would give \(p+s_D=0\) throughout the exterior, whereas \(|p|=1\) and \(s_D=O(r^{-1/2})\). This contradiction uses the original nonzero unit plane wave and the outgoing scattered field. Consequently select \(x_0\in\Gamma_D\) with \(q_D(x_0)\ne0\).

The two real phases have not been collapsed into one physical input. Indeed, no nonzero real combination of \(\Re U_D,\Im U_D\) is identically zero: on \(x=cd+Re\), \(e\perp d\), the scattered term tends to zero and the plane term is \(e^{ikc}\), for every real \(c\). A single real phase will be used below only as a sign test on the same complex field.

## 3. First attack: gluing around an exposed crossing, with its unpaid terms

This was the initial direct geometric step. It is recorded before the different regular-wall argument, including its failure boundary.

At an exposed transverse crossing \(x\) of a hypothetical different same-data pair, the supplied R001 geometry gives an \(E_{12}\) sector of angle \(0<\alpha<\pi\), both actual normal derivatives zero at the vertex, and a local union of the two actual fluids of angle \(2\pi-\alpha\). Each field is smooth up to its own wall. The local overlap of the two fluid sides is precisely the accessible sector. Therefore the two **complex** fields glue on their open union to a genuine Helmholtz field \(T\), not merely a value-matched function.

The exact local geometry source is paper_id=`local-CB2D-R001`, theorem_id=`C/EXPOSED_GEOMETRY_DRAFT.md §§5–8` and `C/ACTIVE_FILLED_CELLS.md §§2–4`, arXiv_id=not applicable, under the original equal-data hypotheses and the supplied boundary-order theorem. It concerns exposed intersections only and makes no finiteness or equality claim for hidden common fluid.

Let \(M=D_1\cap D_2\) locally. The boundary of the missing sector consists of

\[
 B_1=\Gamma_1\cap D_2,\qquad B_2=\Gamma_2\cap D_1,
\]

understood as the two local buried open half-arcs. Extend the glued \(T\) by zero into \(M\). With compactly supported tests in the coordinate ball,

\[
 LT=q_1\delta_{B_1}+q_2\delta_{B_2}.
\tag{3.1}
\]

The normal on each \(B_j\) is the actual material-to-fluid normal \(\nu_j\). The vertex gives no extra point source: the field is locally H¹, has zero value trace on the two edges, bounded one-sided gradients, and the usual Lipschitz conormal formula applies. In particular, gluing the two fluids has not eliminated the buried conormal sources.

If one localizes this field with \(\chi\in C_c^\infty\), the entire calculation is

\[
 L(\chi T)
 =\chi(q_1\delta_{B_1}+q_2\delta_{B_2})
      +2\nabla\chi\cdot\nabla T+(\Delta\chi)T.
\tag{3.2}
\]

For a homogeneous smooth Helmholtz test \(h\), Green on a sufficiently small regular circle also gives

\[
 \sum_{j=1}^2\int_{B_j\cap B_\rho}q_jh\,ds
   =\int_{\partial B_\rho}
           (h\,\partial_rT-T\,\partial_rh)\,ds.
\tag{3.3}
\]

Zero extension is used on the missing arc of the circle. Neither the circle term in (3.3) nor the cutoff terms in (3.2) are zero by the original assumptions.

**First unproved step in this attack:** smooth one-sided actual fields glued on this large sector imply a homogeneous analytic continuation through the missing material sector. Neither (3.1) nor equality of all one-sided jets proves that statement. The R012 one-sided nonanalytic example does not refute this stronger two-fluid statement; it also does not prove it. I have not supplied such a continuation theorem.

There is a further limitation even if a local continuation exists. The already supplied exact local test

\[
 T=J_2(k\rho)\sin(2\theta)+iJ_4(k\rho)\sin(4\theta)
\tag{3.4}
\]

has two independent real Helmholtz phases, both coordinate axes as full local zero arcs, and zero gradient at the crossing. Its power-series terms solve \(LT=0\) and begin at orders 2 and 4. This example is analytic through the crossing. Hence “continuation plus two phases” is not itself a local exclusion. It has no original unit-plane-wave scattering realization or two complete original obstacles and is **not** a counterexample to CB2D.

Diagnostic provenance: paper_id=`local-CB2D-R001`, theorem_id=`ROOT_TWO_PHASE_CONTACT_001.md, precise local pressure test`, arXiv_id=not applicable. The displayed field and its direct check, rather than an old scope label, are the evidence used here.

This first attack has not produced an actual exclusion. The next sections use a regular boundary point and a first-intersection calculation instead of this corner continuation, any reflection correction, or a point-source annihilator.

## 4. A zero-free exterior patch of the fixed actual field

Fix one original obstacle \(D\), its actual \(U=U_D\), and a regular point \(x_0=\gamma(0)\) from §2. Let \(\gamma(s)\) be local arclength and \(\nu(s)\) the original outward normal. Within the global tubular radius of this fixed compact smooth wall set

\[
 \Psi(s,t)=\gamma(s)+t\nu(s).
\tag{4.1}
\]

Positive \(t\) is actual exterior fluid and negative \(t\) is material. The map is injective for the parameters used here, and \(\operatorname{dist}(\Psi(s,t),K_D)=t\) for positive \(t\) in the tube.

The fixed-wall tubular assertion can be checked without any hypothesis on a competitor. Bounded curvature makes the local normal-coordinate Jacobian nonzero for sufficiently small \(|t|\). If global injectivity failed for every shrinking tube, compactness would give two colliding normal-coordinate sequences with parameters tending to zero. Their base points have the same limit on the embedded curve, contradicting local injectivity in a chart at that limit. A nearest point on the smooth compact curve has a normal displacement; uniqueness in the tube gives the stated distance identity. The positive parallel curve is a Jordan curve enclosing the original Jordan interior, so its unbounded exterior is connected.

Choose a constant \(\zeta\in\mathbb C\), \(|\zeta|=1\), with
\(\Re(\zeta q_D(x_0))>0\), and put \(u=\Re(\zeta U)\). This does not change the physical field, its phase data, or its incident wave. Smoothness gives \(a,b,c>0\) such that

\[
 \partial_t u(\Psi(s,t))\ge c>0
       \quad (|s|<a,\ 0\le t\le b).
\tag{4.2}
\]

The full Dirichlet condition on the original wall then yields the expanded, exact sign calculation

\[
 u(\Psi(s,t))
     =\int_0^t\partial_\tau u(\Psi(s,\tau))\,d\tau
     \ge ct>0 \quad (0<t\le b).
\tag{4.3}
\]

This is a strict inequality for one phase of the **actual** complex field in its actual exterior. It is not a maximum principle for \(|U|\), not positivity of \(q\) on the full wall, and not a deletion of normal zeros elsewhere.

For \(\delta\) less than the fixed tubular radius, let

\[
 D^{+\delta}=\{x:\operatorname{dist}(x,K_D)<\delta\}.
\tag{4.4}
\]

Its boundary is the positive parallel Jordan curve, and its exterior is connected. Fix \(0<\delta_0<b/2\) within that radius. Points \(\Psi(s,b)\) lie in this connected exterior.

The parallel envelope is only a geometric region for exhibited paths. No physical field, incident wave, or measured data are assigned to it, and it does not replace either original material.

## 5. First-intersection lemma, including non-graph competitors

**Statement.** Let \(\widetilde D\ne D\) be another original admissible obstacle with the same full far field and

\[
 K_{\widetilde D}\subset D^{+\delta_0}.
\tag{5.1}
\]

Then

\[
 K_{\widetilde D}\cap
       \{\Psi(s,t):|s|<a,\ 0\le t<b\}=\varnothing.
\tag{5.2}
\]

Thus the competing material cannot occupy this exterior patch or touch the selected open original wall arc. This lemma makes no assertion about distant or hidden wall portions.

**Proof for \(t>0\).** Suppose \(\Psi(s,t)\in K_{\widetilde D}\) for some \(0<t<b\). On this fixed normal fiber form the nonempty compact set of occupied parameters in \([t,b]\), and let \(t_*\) be its maximum. From (5.1), \(t_*<\delta_0<b\). The point \(y_*=\Psi(s,t_*)\) is on \(\Gamma_{\widetilde D}\), and the segment \(t_*<\tau\le b\) avoids both closed materials.

At its top this segment is connected to infinity through the exterior of \(D^{+\delta_0}\), which avoids both materials. The entire segment therefore lies in the actual \(E_{D,\widetilde D}\). Equal far fields give \(U=\widetilde U\) there. Taking the limit to \(y_*\) from the segment and using the full original condition \(\widetilde U=0\) on \(\Gamma_{\widetilde D}\) gives \(U(y_*)=0\). Equation (4.3) instead gives \(u(y_*)>0\). Contradiction.

This maximum-parameter argument, not an unproved graph representation, pays for any folds or multiple intersections of the competing wall with the normal fiber.

**Proof at \(t=0\).** If \(y=\gamma(s)\in K_{\widetilde D}\), it is a boundary point because the just-proved exterior patch has no competing material. Locally \(\widetilde D\) is on the original material side. Its smooth wall is tangent to \(\Gamma_D\) at \(y\), with the same normal. The exterior patch belongs to \(E_{D,\widetilde D}\).

Here is a direct regular-point version of the contact argument. Equality on that open patch and smooth one-sided traces give
\(\nabla\widetilde U(y)=\nabla U(y)\ne0\). Near \(y\), a real projection of \(\widetilde U\) therefore factors on its own fluid side as signed normal distance to \(\Gamma_{\widetilde D}\) times a nonzero continuous function. It has no other zero there. Every nearby point of \(\Gamma_D\) is either on \(\Gamma_{\widetilde D}\) or in \(\widetilde G\); at the latter points the limit from the exterior patch gives \(\widetilde U=0\). The second possibility contradicts the factorization. Thus the two walls agree on an open accessible same-side arc. The complete-wall propagation theorem stated in §1 gives \(\widetilde D=D\), contrary to the assumed distinctness. This proves (5.2).

All equalities were used on connected open patches actually reached from infinity or on true boundary limits. No equality of the fields on hidden common fluid has been assumed.

## 6. Actual continuation dichotomy and a common omitted interior ball

Define the restricted same-data family

\[
 {\cal C}=\{\widetilde D:\ \widetilde D\text{ is original admissible},
    \ \widetilde D\ne D,\ F_{\widetilde D}=F_D,\
    K_{\widetilde D}\subset D^{+\delta_0}\}.
\tag{6.1}
\]

There are two cases.

* If \({\cal C}\) is empty, there is already no competing obstacle in this one-sided outer envelope.
* If \({\cal C}\) is nonempty, fix just one \(D^a\in{\cal C}\). This is an existential choice in a proof, not a constructed physical auxiliary obstacle or additional measurement.

In the second case, (5.2) says \(x_0\notin K_{D^a}\). A genuine open ball about \(x_0\) therefore lies in \(G_{D^a}\). On that ball let

\[
 V=U_{D^a}.
\tag{6.2}
\]

This is the actual field of the hypothesized same-data pair. It is an analytic homogeneous Helmholtz field on the ball. It agrees with \(U_D\) on the exterior cap because that cap connects to infinity through the zero-free patch. Consequently \(V=0\) on the original wall segment and its normal derivative there is the same actual \(q_D\).

**This is the precise extra condition that supplies continuation.** A smooth wall or two phases alone did not supply it. The hypothetical competing material is separated from \(x_0\), so its original field is already defined on a full ball. No Cauchy problem across a general C∞ wall is being solved.

Shrink to a two-sided normal rectangle

\[
 P=\{\Psi(s,t): |s|<a_1,\ -b_1<t<b_1\}
\tag{6.3}
\]

whose closure is inside that ball. With the same real projection, continuity gives

\[
 \partial_t\Re(\zeta V)(\Psi(s,t))\ge c_1>0,\qquad
 \Re(\zeta V)(\Psi(s,0))=0.
\tag{6.4}
\]

Thus

\[
 \Re(\zeta V)(\Psi(s,t))
       =t\int_0^1\partial_t\Re(\zeta V)(\Psi(s,\lambda t))\,d\lambda
\tag{6.5}
\]

has the sign of \(t\). In particular \(V\) has no zero in \(P\) except on \(t=0\). The negative side of this calculation was unavailable in §4 and has now been supplied by (6.2).

**Common-gap lemma.** Every \(\widetilde D\in{\cal C}\) satisfies \(K_{\widetilde D}\cap P=\varnothing\).

The nonnegative part follows from §5. If \(\Psi(s,t)\in K_{\widetilde D}\) at some negative \(t\) in \(P\), let \(t_*\) be the last occupied parameter on the compact interval \([t,b_1/2]\). Compactness and (5.2) give \(t_*<0\). The segment \(t_*<\tau\le b_1/2\) lies in \(G_{\widetilde D}\cap P\). The **open** positive subrectangle \(P_+=\{\Psi(s,t):|s|<a_1,\ 0<t<b_1\}\) belongs to the known common exterior: every one of its normal fibers continues upward through the empty positive patch to the exterior of \(D^{+\delta_0}\). Thus \(\widetilde U=U_D=V\) on \(P_+\), not merely on a curve. Interior unique continuation in the connected component of \(G_{\widetilde D}\cap P\) containing the exhibited segment and \(P_+\) gives \(\widetilde U=V\) along the whole segment.

At its lower endpoint \(y_*=\Psi(s,t_*)\in\Gamma_{\widetilde D}\), the actual Dirichlet condition gives \(V(y_*)=0\). Equation (6.5) says it is nonzero. Contradiction.

Choose a point \(y_0=\Psi(0,-b_1/2)\in D\). There is \(r_0>0\) such that

\[
 B(y_0,r_0)\subset P\cap D.
\tag{6.6}
\]

All members of \({\cal C}\) omit this **same** ball:

\[
 B(y_0,r_0)\cap K_{\widetilde D}=\varnothing,\qquad
 d_H(K_D,K_{\widetilde D})\ge
           \operatorname{dist}(y_0,K_{\widetilde D})\ge r_0 .
\tag{6.7}
\]

The ball depends on the fixed reference field and, in this proof, a chosen actual continuation germ from one member of the nonempty family. It is not a uniform computable bound over all obstacles. A lower bound without an opposing upper bound would not exclude \({\cal C}\); the local theorem below supplies the opposing upper bound **as its explicit proximity hypothesis**.

## 7. Candidate theorem: local Hausdorff isolation, and a countability consequence

**Exact local theorem.** For every originally admissible \(D\), every original fixed \(k>0,d\in S^1\), and its coefficient-one incident plane wave, there exists
\(\varepsilon=\varepsilon(D;k,d)>0\) such that, for every originally admissible \(\widetilde D\),

\[
 \left[
 F_{\widetilde D}(\theta;d,k)=F_D(\theta;d,k)\ \text{for every }\theta\in S^1,
 \quad d_H(K_D,K_{\widetilde D})<\varepsilon
 \right]
 \quad\Longrightarrow\quad \widetilde D=D .
\tag{7.1}
\]

No additional smoothness uniformity, normal-graph assumption, nonresonance, absence of hidden fluid, or sign condition on the complete actual source is a hypothesis.

**Proof.** Apply §§2–6 to \(D\). If \({\cal C}=\varnothing\), take \(\varepsilon=\delta_0\). Any different same-data obstacle with that Hausdorff distance has \(K_{\widetilde D}\subset D^{+\delta_0}\), contradicting emptiness. If \({\cal C}\ne\varnothing\), take \(\varepsilon=\min(\delta_0,r_0)\). A different same-data obstacle within \(\varepsilon\) is in \({\cal C}\), but (6.7) contradicts the strict Hausdorff bound. This proves (7.1).

**Precisely what has been proved at author level.** The actual fiber

\[
 {\cal F}_{k,d}(f)=\{D:\ D\text{ is original admissible and }F_D=f\}
\tag{7.2}
\]

is discrete in the Hausdorff metric on closed materials. In particular it is at most countable.

For the last assertion, the space of nonempty compact subsets of \(\mathbb R^2\) with \(d_H\) has a countable base: finite nonempty sets of rational points are dense, and rational-radius balls about them form such a base. Each member of the fiber has a base neighborhood containing no other fiber member by (7.1). Assign the first such base element to each member; the assignment is injective. Jordan materials are determined by their closures, so this counts the materials themselves.

Countability does not imply finiteness or uniqueness. No continuity of far fields under arbitrary Hausdorff convergence has been assumed or proved. In particular this proof does not assign a same-data status to limits that leave the fiber or the admissible class.

## 8. Explicit attack on the dangerous inferences

The local construct-counterexamples skill is used here as an adversarial checklist, with its persistence instructions overridden by the fixed-file/no-MCP rule of this task.

### 8.1 “C∞ wall plus simple normal data gives analytic continuation”

This inference is not used. Before (6.2), only the exterior sign (4.3) is available. If no separated actual competitor exists, the proof ends in the empty-family case. If one exists, its own field supplies an analytic ball. A nonanalytic wall cannot be replaced by an analytic approximation. In fact that ball would make the selected original wall arc analytic by the analytic implicit-function theorem applied to the nonzero real gradient, but this is a consequence of the actual pair, not an assumption.

### 8.2 “A close competitor must be a graph, so the first hit is obvious”

False as a general geometric inference. Smooth Jordan curves can fold many times inside a thin region. The proof uses the maximum of a compact occupied-parameter set on each *fixed reference* normal fiber. The last point belongs to the complete competing boundary, and its outward segment reaches the actual unbounded fluid. No bound on the number of intersections is used.

### 8.3 “All overlap components carry the same field”

Not used. For positive parameters the connecting path avoids both materials and explicitly reaches infinity. For negative parameters §6 uses \(V=U_{D^a}\) on a ball already contained in that particular actual fluid and uses unique continuation only inside the connected component of \(P\cap G_{\widetilde D}\) containing the exhibited segment. Arbitrary hidden common fluid outside this patch remains untouched.

### 8.4 “The omitted-ball lower bound is a global contradiction”

False. Equation (6.7) is consistent with a different same-data obstacle a positive Hausdorff distance away. The upper bound used in (7.1) is an explicit hypothesis of the local theorem, not a bound derived for all original obstacle pairs. The original CB2D quantifier has no such proximity condition.

### 8.5 A calculated two-wall diagnostic against promoting discreteness to global rigidity

This is a mathematical Helmholtz test, **not** an additional physical incident field or an original scattering counterexample.

Fix the same \(k>0\), take \(a>\sqrt{3/2}/k\), and solve

\[
 R''+\frac1rR'+\left(k^2-\frac1{r^2}\right)R=0,\qquad
 R(a)=0,\ R'(a)=1 .
\tag{8.1}
\]

Writing \(y=\sqrt r\,R\) gives

\[
 y''+\left(k^2-\frac{3}{4r^2}\right)y=0,\qquad
 y(a)=0,\ y'(a)=\sqrt a .
\tag{8.2}
\]

The coefficient is at least \(k^2/2\) for \(r\ge a\). There is a next zero \(b>a\): otherwise \(y>0\) forever. While \(y'\ge0\), after any fixed positive interval \(y\) has a fixed positive lower bound, so \(y''\le-(k^2/2)y\) forces \(y'\) to become negative in finite time. Thereafter \(y''<0\), so \(y'\) stays below a negative constant and \(y\) reaches zero in finite time, a contradiction. ODE uniqueness makes both wall zeros simple.

The complex field

\[
 V_{\rm toy}(r,\theta)=R(r)e^{i\theta}
\tag{8.3}
\]

therefore has two independent real phases, solves Helmholtz on the full annulus and beyond it, and vanishes on both complete circles \(r=a,b\), with nonzero normal derivative on each. Its nodal circles are separated, consistent with local isolation.

It cannot be an original total field \(p+s\) with outgoing \(s\). The two antipodal values satisfy \(V_{\rm toy}(rd)+V_{\rm toy}(-rd)=0\). For an original total field that sum would be \(2\cos(kr)+O(r^{-1/2})\), impossible along \(r=2\pi n/k\). Thus this diagnostic preserves two phases and complete zero walls but deliberately lacks the original source at infinity. It identifies the information still needed for a global step; it does not refute CB2D and does not authorize a new incident-wave project.

### 8.6 Honest strength of the original-plane-wave use

The original plane wave is essential to the actual-field setup, the regular-source proof, the two-phase nondegeneracy, and the correct exterior equality. The local mechanism then uses a regular zero of that actual field. It does not exploit enough of the special unit-plane-wave structure to rule out a second isolated member. Replacing that missing argument by the word “discrete” would be the first false inference in a claimed complete uniqueness proof.

## 9. Contact with the original target, history difference, and reproducibility

The original target still quantifies over **every** pair of admissible smooth Jordan obstacles for one \(k,d\) fixed beforehand:

\[
 \bigl[F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)
          \text{ for all }\theta\in S^1\bigr]\Longrightarrow D_1=D_2 .
\]

Section 7 proves only that a hypothetical second member cannot accumulate at a fixed member in Hausdorff distance. The initial corner calculation also leaves its continuation step open. No complete N2, X2, X0, M, or CB2D branch has been obtained.

**Single first open arrow for the retained mechanism:** the full original unit-plane-wave/outgoing conditions must exclude a second *isolated* admissible member of the same-data fiber. The local omitted-ball theorem does not supply this arrow.

The substantive new first step relative to the supplied R012 summaries is (4.3) followed by the maximal-parameter first-boundary calculation and the actual-continuation dichotomy. There is no normalized point pole, no two-color kernel correction, no free correction budget, no auxiliary physical input, and no optical or stress cancellation asserted as an exclusion. R009 reflection compensation is not reopened. The R001 full-wall propagation is explicitly reused. Whether R007/R008 or earlier work already contains this precise Hausdorff-isolation conclusion requires the historical source request; no novelty claim is made.

Reproduction requires no numerical program: check (2.1) with the inner normal sign; verify (4.3) by the fundamental theorem of calculus; check both maximum-parameter constructions in §§5–6 and their actual paths/components; verify the existential two-case proof in §7; then check the ODE substitution and sign argument in §8.5. Every resonance kernel, both actual phases, all original conormal sources, normal zeros away from \(x_0\), and all hidden fluid are retained. Nothing here is a validated numerical certificate.

This first-stage author draft is ready for immutable freezing and coordinator-directed cross-reading or reconstruction. No two fresh nonauthor full-chain reviews have occurred, and no whole-problem verifier has been submitted.

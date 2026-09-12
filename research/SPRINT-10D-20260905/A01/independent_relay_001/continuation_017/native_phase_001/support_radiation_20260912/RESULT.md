# General radiation obstruction investigation

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY. Exposure=FRESH_CONTEXT_POST_REVEAL_REASSESSMENT.
Bounded support role 2/2; no subagents, no verifier submission, no original-target promotion.
The original fixed-incidence problem remains unresolved.
Revision note: the root identified an interior-eigendensity sign error in the first report. Its rejected bytes are preserved in RESULT_rejected_sign_v1.md. Formula (7) and the corresponding interior-change discussion below are corrected; the radiation kernel and time-reversal formulas are unaffected.

## Notation and dependencies

Fix the original \(k>0\), \(d\in S^2\), \(p_d=e^{ikd\cdot x}\). Set
\[
 \Phi(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},\qquad
 (S_\Sigma q)(x)=\int_\Sigma\Phi(x,y)q(y)\,dS_y.
\]
Use \(u^s(x)=e^{ikr}A(\widehat x)/r+O(r^{-2})\).
The normal \(\nu\) points out of an obstacle. Other fixed far-field conventions rescale \(A\) and the constants together.

Dependencies: smooth boundary regularity of physical solutions; Green's integration by parts; Rellich uniqueness for outgoing Helmholtz fields with zero far field; unique continuation of constant-coefficient Helmholtz solutions on a connected open set. No geometry restriction is added. The Fourier-sphere identity follows by rotating \(z\) to an axis:
\[
 \int_{S^2}e^{ik\omega\cdot z}\,d\omega
 =2\pi\int_{-1}^1e^{ik|z|t}\,dt
 =4\pi\frac{\sin(k|z|)}{k|z|}.
\]

## 1. Exact physical source constraint

### Statement

For any admissible \(D\), let \(q_D=\partial_\nu U_D\), and let \(T_D\) be \(U_D\) extended by zero into \(D\). Then
\[
 (\Delta+k^2)T_D=q_D\delta_{\partial D},\qquad T_D=p_d-S_{\partial D}q_D. \tag{1}
\]
Consequently
\[
 S_{\partial D}q_D=p_d\text{ throughout }D,\qquad
 A_D(\omega)=-\frac1{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}q_D(y)\,dS_y. \tag{2}
\]

### Proof

The zero trace gives \(T_D\in H^1_{\rm loc}\). For a compactly supported test function \(\eta\), integration by parts in the exterior yields
\[
 \int_{G_D}U_D(\Delta+k^2)\eta
 =\int_{\partial D}\eta\,\partial_\nu U_D.
\]
The exterior normal at its inner boundary is \(-\nu\), fixing the sign.
Since \((\Delta+k^2)\Phi=-\delta\), \(T_D-p_d+Sq_D\) solves the homogeneous Helmholtz equation distributionally everywhere and is outgoing outside a ball. Outgoing uniqueness gives (1); its interior value and far-field expansion give (2).

If \(A_1=A_2\), Rellich gives equality outside a large ball. Thus
\[
 w=T_1-T_2\in H^1_{\rm comp},\qquad
 \mu=q_1\delta_{\partial D_1}-q_2\delta_{\partial D_2}
       =(\Delta+k^2)w,\qquad S\mu=-w,\quad\widehat\mu(k\omega)=0. \tag{3}
\]
These distributional statements cover nonnested/crossing configurations without presuming connected common exterior. They do not assert that every set-theoretic difference component is a regular Dirichlet domain.

### Scope and exact obstruction

The representation uses a general surface density, not a finite set of sources or multipoles. It supplies no finite transcendence/rank structure.

The condition \(Sq=p_d\) **throughout the obstacle interior** is stronger than its boundary trace. On a fixed support it removes interior-eigenfunction density ambiguity. On different supports the nonradiating kernel potential may be nonzero precisely in the changing regions. It is this simultaneous reproduction problem that remains unresolved.

## 2. Radiation positivity and its exact kernel

### Statement and proof

For a compact smooth surface density (including finite sums on the surfaces in (3)), define
\[
 Q(q)=\operatorname{Im}\int_\Sigma\bar q\,S_\Sigma q.
\]
The real symmetric cosine kernel contributes a real number. The sphere identity gives
\[
 Q(q)=\frac{k}{16\pi^2}\int_{S^2}
   \left|\int_\Sigma e^{-ik\omega\cdot y}q(y)\,dS_y\right|^2d\omega
 =k\|A_{Sq}\|_2^2\geq0. \tag{4}
\]
For a physical source, (2) implies
\[
 Q(q_D)=\operatorname{Im}\int_{\partial D}\bar q_Dp_d
       =4\pi\operatorname{Im}A_D(d)
       =k\int_{S^2}|A_D|^2. \tag{5}
\]
This is the optical theorem in the stated normalization.

Equal far fields make all radiation Gram entries of \(q_1,q_2\), on the union of surfaces, identical. Cauchy--Schwarz saturates because \(Q(q_1-q_2)=0\). It does not imply equality of densities: the kernel is exactly what (3) supplies.

For the compact field in (3), weak integration by parts gives
\[
 \int\bar\mu\,w=-\int|\nabla w|^2+k^2\int|w|^2. \tag{6}
\]
The left side is the finite sum of surface pairings. The expression is real but has no fixed sign under the original hypotheses.

### Exact counterattack against strict positivity

Let a bounded smooth \(\Omega\) have a nonzero Dirichlet eigenfunction
\((\Delta+k^2)\phi=0\), \(\phi|_{\partial\Omega}=0\).
For \(q=\partial_n\phi\), Green's formula gives
\[
 S_{\partial\Omega}q=
 \begin{cases}\phi,&x\in\Omega,\\0,&x\notin\bar\Omega.\end{cases} \tag{7}
\]
Indeed \((\Delta+k^2)(\chi_\Omega\phi)=-q\delta_{\partial\Omega}\).
Also, pairing Green's formula with \(e^{-ik\omega\cdot y}\) gives
\[
 \int_{\partial\Omega}e^{-ik\omega\cdot y}q(y)\,dS_y=0
 \quad\text{for every }\omega.
\]
Thus \(q\ne0\) but \(Q(q)=0\), exactly.

This is not a physical counterpair. Adding this \(q\) to a fixed physical density changes the interior value \(Sq_D=p_d\) by \(+\phi\), and so violates the full fixed-support physical constraint. The positivity obstruction concerns comparing **different** supports, where this interior change is allowed algebraically on mismatch regions. No sign excluding it has been found.

## 3. Two independent real eigenmodes are necessary

### Statement

For any physical \(U_D\), its real and imaginary parts are real-linearly independent on every nonempty open subset of the connected exterior \(G_D\).

If a bounded connected open \(\Omega\subset G_D\) really is a full zero-trace region with \(U_D|_\Omega\in H^1_0(\Omega)\), its real Dirichlet eigenspace at \(k^2\) therefore has dimension at least two.

### Proof

A relation \(a\Re U_D+b\Im U_D=0\), \(a,b\in\mathbb R\), on an open subset propagates by unique continuation. Along \(x=td\) for large \(t\),
\[
 a\cos(kt)+b\sin(kt)+O(t^{-1})=0.
\]
A nonzero sinusoid attains a fixed nonzero maximum along a sequence \(t\to\infty\), contradiction. Thus \(a=b=0\).
The restricted real/imaginary fields solve the weak Dirichlet eigenvalue equation and remain independent.

### Limitation

Multiplicity is unrestricted in the original problem. This necessary condition cannot establish original uniqueness. Nor does it prove that every nonnested configuration provides a smooth zero-trace \(\Omega\); such topology and trace assertions require a separate argument.

## 4. Time reversal: exact additional illumination and involution

### Statement

For \(A=A_D\), define the entire incident field
\[
 f_A(x)=p_{-d}(x)-\frac{ik}{2\pi}
 \int_{S^2}e^{ik\omega\cdot x}\overline{A(-\omega)}\,d\omega. \tag{8}
\]
Then \(\bar U_D\) is the physical total field for the same obstacle and incident field \(f_A\), with outgoing scattered far field
\[
 A'(\omega)=\overline{A(-\omega)}. \tag{9}
\]
Two obstacles with equal \(A\) therefore have equal response to this same additional illumination.

Applying the operation again gives exactly \(p_d\), not a third independent illumination.

### Proof with all constants

From (1),
\[
 \bar U_D=p_{-d}-\bar S\,\bar q_D
 =p_{-d}+(S-\bar S)\bar q_D-S\bar q_D. \tag{10}
\]
The kernel difference is
\[
 \Phi-\bar\Phi=\frac{2i\sin(k|x-y|)}{4\pi|x-y|}
 =\frac{ik}{8\pi^2}\int_{S^2}e^{ik\omega\cdot(x-y)}\,d\omega.
\]
Furthermore,
\[
 \int_{\partial D}e^{-ik\omega\cdot y}\bar q_D(y)\,dS_y
 =\overline{\int_{\partial D}e^{ik\omega\cdot y}q_D(y)\,dS_y}
 =-4\pi\overline{A(-\omega)}.
\]
Substitution into (10) gives (8). The term \(-S\bar q_D\) is outgoing with far field (9). The boundary of \(\bar U_D\) is exactly zero, so exterior uniqueness proves the physical identification.

For a general entire incident field \(f\) with outgoing scattered far field \(B\), the same calculation sends
\[
 (f,B)\longmapsto
 \left(\bar f-\frac{ik}{2\pi}\int e^{ik\omega\cdot x}\bar B(-\omega)\,d\omega,\
       \bar B(-\,\cdot)\right). \tag{11}
\]
For (8), conjugation and \(\omega\mapsto-\omega\) yield
\[
 \bar f_A=p_d+\frac{ik}{2\pi}\int e^{ik\omega\cdot x}A(\omega)\,d\omega.
\]
The correction in (11) for \(B=A'\) is exactly the negative of the added integral. The result is \(p_d\); double conjugation returns \(U_D\).

Repeated time reversal and linear combinations thus stay in the complex span of \(U_D,\bar U_D\). These fields are independent by Section 3, but a two-dimensional eigenspace already accommodates them. Repeating this operation cannot produce an infinite-incidence Schiffer contradiction.

## 5. Exact hostile examples

### AUXILIARY smooth complex zero wall with vortex

Let \(\alpha\in(\pi,3\pi/2)\) satisfy \(\tan\alpha=\alpha\), set \(R=\alpha/k\), and define
\[
 f(r)=\frac{\sin(kr)}{k^2r^3}-\frac{\cos(kr)}{kr^2},
 \qquad W=f(r)(x+iy).
\]
The origin singularity is removable:
\(f(r)=k/3-k^3r^2/30+\cdots\).
Direct differentiation gives \(f''+4f'/r+k^2f=0\), so \(W\) is an entire Helmholtz field. Its full sphere \(r=R\) is zero. The real eigenmodes \(xf(r)\), \(yf(r)\) are independent.

Its current is
\[
 J=\Im(\bar W\nabla W)=f(r)^2(-y,x,0),\qquad\nabla\cdot J=0.
\]
It is nonzero in general and has zero normal flux through the nodal sphere. Where \(W\ne0\),
\[
 J/|W|^2=(-y,x,0)/(x^2+y^2),
\]
whose period around an axis-linking circle is \(2\pi\).
A global phase lift cannot be presumed.

This is NOT an original physical counterexample. \(W\) is entire, \(O(1/r)\), and contains incoming as well as outgoing spherical components; it lacks the prescribed plane-wave asymptotics. It pinpoints the missing global physical continuation constraint.

### AUXILIARY reciprocal unitary operators with the same nonzero plane column

For this diagnostic normalize \(d=e_3\). Let
\(e_0=(4\pi)^{-1/2}\) and
\(h(\omega)=\sqrt{15/(4\pi)}\,\omega_1\omega_2\).
They are real, even, orthonormal, and \(h(d)=0\). Define on \(L^2(S^2)\)
\[
 \mathcal S_1=I-2P_{e_0},\qquad
 \mathcal S_2=I-2P_{e_0}-2P_h .
\]
Both are distinct unitary symmetric operators with analytic even kernels for their perturbations of the identity.
Writing \(\mathcal S=I+(ik/(2\pi))F\), their kernels are
\[
 A_1(\theta,\eta)=i/k,\quad
 A_2(\theta,\eta)=i/k+(4\pi i/k)h(\theta)h(\eta).
\]
They satisfy reciprocity \(A(\theta,\eta)=A(-\eta,-\theta)\) and the same nonzero column \(A_j(\theta,d)=i/k\). The column optical identity is exact:
\[
 \int|A_j(\theta,d)|^2d\theta=4\pi/k^2=(4\pi/k)\Im A_j(d,d).
\]
No sound-soft obstacle realization is claimed. The diagnostic refutes relying only on operator unitarity, reciprocity and far-field analyticity to upgrade one incident column. It is not the central physical model.

## 6. Actual primary-literature grounding

Native theorem search was used three times; raw responses are in search_arxiv_1.json, search_arxiv_2.json, search_arxiv_3.json.
The time-reversal query returned irrelevant items; Section 4 was derived directly.

The useful primary paper was downloaded and extracted inside the workspace:

- paper_id: Blasten-Liu-2021
- title: Scattering by curvatures, radiationless sources, transmission eigenfunctions and inverse scattering problems
- authors: Emilia Blåsten and Hongyu Liu
- arXiv: 1808.01425v3
- source: https://arxiv.org/abs/1808.01425
- local PDF/text: downloads/support_radiation_20260912/1808.01425.pdf and .txt
- material read: source definitions and (2.1)--(2.5), Lemma 2.5 and its complete proof, surrounding applicability context.

Complete Lemma 2.5: for bounded Lipschitz \(\Omega\subset\mathbb R^n\) with connected complement, \(\varphi\in L^\infty(\mathbb R^n)\), and outgoing \(u\in H^2_{\rm loc}\) solving
\((\Delta+k^2)u=\chi_\Omega\varphi\), let \(u_c\in H^2_{\rm loc}\) solve
\((\Delta+k^2)u_c=\chi_{\Omega_c}\varphi\) outgoing for one connected component \(\Omega_c\).
Then \(u_\infty=0\) iff both \((u_c)_\infty\) and \((u-u_c)_\infty\) vanish.

The paper's source is an \(L^\infty\) volume density, not a boundary delta. The proof first uses Rellich and connected complement to get \(u=0\) outside, then \(u|_{\Omega_c}\in H^2_0(\Omega_c)\); truncation creates no boundary distribution, and outgoing uniqueness finishes. Physical extensions (1) are generally only \(H^1\), with nonzero normal jumps. That truncation argument cannot silently discard their surface sources.
This lemma is a diagnostic applicability check only, not an imported black box in Sections 1--5.

## 7. Reproducibility

Use the installed interpreter on:
results/c017_original/C017_NATIVE_LEAD_001/support_radiation_20260912/exact_checks_stdlib.py

It verifies the radial Helmholtz equation by exact Fraction-valued Laurent algebra, and unitary/common-column matrix identities by exact integers. Actual stdout is exact_checks_stdlib.log.

The initial Sympy script failed because Sympy is absent. Original code is preserved as exact_checks.py and exact_checks_sympy_unavailable.py; actual stderr is exact_checks_sympy_unavailable.log. No package installation, runtime replacement, or environment change occurred. The initial attempt produced no stdout.

No verifier was called and no verified blueprint was created.

## 8. First open arrow and useful next action

Exactly one first open arrow:

> Prove that simultaneous physical interior reproduction
> \(S_{\partial D_j}q_j=p_d\) on \(D_j\), with the original smoothness,
> connected exteriors and equal far fields, excludes a nonzero compact
> \(w=T_1-T_2\), or construct a fully admissible pair realizing it.

This is a general physical compatibility gap. The radiation norm, its cross terms, phase-independence condition and time-reversal closure do not settle it.

A concrete next mathematical action is to put \(w\) and the two reproduction constraints into a geometric stress/virial identity, retaining all one-sided terms on crossing boundaries and bounded common-exterior components. Any proposed sign must follow from the original hypotheses and survive the exact eigennormal kernel (7). Any phase identity must retain vortex periods. The lead is pursuing that complementary route.

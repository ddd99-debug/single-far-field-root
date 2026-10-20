# R013 C_001 — theorem instantiation and independent mathematical challenge

Terminal stage verdict: **CHECKPOINT**.

This is the third research/challenge role's first-stage contribution, not a second main, an audit of an unseen A/B draft, or final acceptance of any branch. RH_MODE=RETHLAS_ONLY. Allowed history: the fixed problem/task packet and supplied references inside this isolated workspace. No A/B draft was available or read. No model, memory/search service, whole-proof verifier, Git, Goal, or configuration operation was launched.

Problem id: `cb2d/CB2D-R001-20261016`. Fixed task: `0189b8a05b4befee0815f15774adde3c7fa23826`. Mathematical baseline: `6712d3bcddee230a72b7e1b225fa08d716cb8745`. Activation: `CB2D-R013-20261020T074014Z-06ec3192`. T0 and hard end remain 2026-10-20T07:40:14Z and 2026-10-20T13:40:14Z. Requested native model is Astra/ultra; backend weights UNKNOWN.

## 1. Frozen original problem and result scope

Fix the original \(k>0\), \(d\in S^1\), and exactly
\[
p(x)=e^{ikd\cdot x}.
\]
Each original material \(D_j\) is a nonempty bounded connected open planar set with connected embedded one-sided \(C^\infty\) boundary, and its own exterior \(G_j=\mathbb R^2\setminus\overline D_j\) is connected. Its actual field satisfies
\[
LU_j=0\text{ in }G_j,\quad U_j|_{\Gamma_j}=0,\quad
U_j=p+s_j,\qquad L=\Delta+k^2,
\]
with \(s_j\) outgoing. All walls, both real phases, actual normal data, normal zeros, full resonance kernels and hidden common fluid remain present. The original question is whether equality of the one fixed incident column of complete complex far fields implies \(D_1=D_2\).

Two different tests are completed below:

1. A direct PDE/source instantiation of the supplied Hovsepyan–Vogelius argument. Its contrast-dependent contradiction does not transfer; the exact surviving identities are calculated.
2. A constructive functional-analytic test. Analytic smoothing, finite-dimensional distribution kernel, positivity/self-adjointness, and even an abstract unitary-operator difference do not imply regularity of null inputs.

These are proved method diagnostics. They exclude **zero new actual obstacle configurations**. They neither construct a same-data obstacle pair nor prove CB2D or any complete N2/X2/X0/M branch.

## 2. External input, definitions, exact assumptions and reading boundary

### 2.1 Source identity

- Authors: Narek Hovsepyan and Michael S. Vogelius.
- Title: *Scattering from analytic and piecewise analytic inhomogeneities*.
- `paper_id`: Hovsepyan–Vogelius, arXiv:2507.13986v1.
- `arXiv_id`: 2507.13986; the supplied extracted front matter identifies v1, 18 July 2025.
- Primary URL recorded by acquisition: <https://arxiv.org/pdf/2507.13986>.
- The task also identifies journal DOI `10.1007/s00205-026-02215-2`; the journal-version bytes and proof were **NOT_READ** here. No byte identity with that version is asserted.
- Supplied PDF SHA256: `75c38bcca55240b00f7431bf6c2beb3eb3b14e51c24c612a06a663d602ab6eb6`.
- Supplied extracted-text SHA256: `350506f89bf70c02dd28bf23bb07b28c86c40d5aa8a20969cca01993cb4873ee`.
- Both hashes were recomputed and matched.

The extracted text was read at lines 1–413 (introduction, all §2, all §3.1), 778–838 (§3.5 setup and theorem), and 1128–1483 (all §§5–6 proofs, including Lemma 5.1). These are full bearing proof portions, not abstract-only reading. The ellipse, cusp and disk application proofs, Appendix §7, and external steepest-descent reference [19] were not read or independently certified. No result from those unread portions is a premise below.

### 2.2 What “nonscattering” means in that source

The source has **one penetrable inhomogeneity**, with refractive index \(1\) outside and a positive constant \(q\ne1\) inside a bounded simply connected domain \(D\). The incident field \(u^{\rm in}\) solves \(Lu^{\rm in}=0\) throughout \(\mathbb R^2\). If the scattered field
\[
u=u^{\rm tot}-u^{\rm in}
\]
vanishes outside \(D\), then the global equation is
\[
(\Delta+k^2q)u=k^2(1-q)u^{\rm in}\mathbf1_D.
\tag{HV-2.2}
\]
For the boundary regularity used in Green's formula, both the Dirichlet and normal traces of \(u\) are zero. This is a compactly supported **volume-forced transmission field**, not a difference of two sound-soft total fields carrying wall distributions.

Testing by a solution of \((\Delta+k^2q)\phi=0\) gives
\[
0=k^2(1-q)\int_Du^{\rm in}\phi,\qquad
\int_Du^{\rm in}\phi=0,
\tag{HV-2.3}
\]
where the second implication uses \(k>0\) and \(q\ne1\).

Its second Green identity is
\[
I_D(\phi):=\int_{\partial D}
 \big(\partial_nu^{\rm in}\,\phi-u^{\rm in}\partial_n\phi\big)\,ds
=k^2(q-1)\int_Du^{\rm in}\phi.
\tag{HV-G}
\]
Consequently nonscattering forces \(I_D(\phi)=0\) for all these tests.

### 2.3 Complete statement of the bearing saddle-point theorem

The imported result is identified as `theorem_id=Theorem 3.1`, with `Lemma 5.1` and §5.1 supplying its bearing calculation. Its hypotheses, retaining the source's notation, are:

1. **H1:** \(\Gamma\) is a simple closed curve, parametrized counterclockwise by \(x(t)=(x_1(t),x_2(t))\), \(-\pi\le t\le\pi\), and both coordinates extend holomorphically to an open \(T\subset\mathbb C\) containing that interval. The preceding parametrization convention allows only finitely many vanishing tangents.
2. **H2:** The enclosed domain has constant index \(0<q\ne1\).
3. **H3:** \(g=x_1+ix_2\) has a simple critical point \(t_0\in T\), \(t_0\ne\pm\pi\), so \(g'(t_0)=0\), \(g''(t_0)\ne0\).
4. **H4:** There is a contour \(\mathcal C\subset T\) joining \(-\pi\) to \(\pi\), passing through \(t_0\), such that \(\Re g(t)<\Re g(t_0)\) for every other point of \(\mathcal C\).
5. **H5:** \(u^{\rm in}\) extends holomorphically in two complex variables to an open set containing \(\{x(t):t\in T\}\).

As in the paper, put
\[
\xi_q(\lambda)=(-i\lambda,\sqrt{\lambda^2+k^2q}),\quad
\widetilde\lambda=\sqrt{\lambda^2+k^2q}-\lambda,\quad
v=u^{\rm in}\circ x,\quad V=(\nabla u^{\rm in})\circ x,
\]
and
\[
I(\lambda)=\int_{-\pi}^{\pi}
\left[(x'_2,-x'_1)\cdot V+i\lambda g'v
  i\widetilde\lambda x'_1v\right]
e^{\lambda g+i\widetilde\lambda x_2}\,dt.
\tag{HV-2.10}
\]
The asserted conclusion is
\[
I(\lambda)=\lambda^{-3/2}e^{\lambda g(t_0)}
\left[C_1+O(\lambda^{-1})\right],\qquad
C_1=k^2(q-1)\sqrt{\frac{-2\pi}{g''(t_0)}}\,
u^{\rm in}(x(t_0))x'_2(t_0).
\tag{HV-3.1}
\]
The square-root branch is fixed by the outgoing half of \(\mathcal C\) at the saddle: if its limiting tangent argument is \(\omega\) and
\(\omega_0=\arg(-g''(t_0))\), the source specifies
\(|\omega_0+2\omega|\le\pi/2\). If
\((q-1)u^{\rm in}(x(t_0))x'_2(t_0)\ne0\), the incident field scatters.

The proof uses an admissible contour deformation from the original interval to \(\mathcal C\) without crossing singularities. For any attempted application this deformation, and its topology within the holomorphic domain, must actually be justified; existence of a path is not being certified here for arbitrary \(T\). No assertion that arbitrary original \(C^\infty\) walls satisfy H1/H3/H4 is made.

The additional bearing result `theorem_id=Theorem 3.4` has the same H1–H5, assumes \(C_1=0\), defines
\[
f=\frac{k^2q}{2}(x'_2+ix'_1)v+V'\cdot(i,1),
\]
and concludes
\[
I(\lambda)=\lambda^{-5/2}e^{\lambda g(t_0)}
[C_2+O(\lambda^{-1})],
\]
\[
C_2=\frac{2\sqrt\pi}{(-2g''(t_0))^{3/2}}
\left[f''(t_0)-f'(t_0)\frac{g'''(t_0)}{g''(t_0)}
-ik^2q\,g''(t_0)x'_2(t_0)V(t_0)\cdot(i,1)\right].
\tag{HV-3.4}
\]
If \(C_2\ne0\), it also implies scattering. The same branch convention applies.

### 2.4 Reconstruction of the actual load-bearing calculation

Two integrations by parts on the closed parametrization yield
\[
\lambda I=\int
\left[\lambda\widetilde\lambda(x'_2+ix'_1)v
V'\cdot(i,1)+i\widetilde\lambda x'_2V\cdot(i,1)\right]
e^{\lambda g+i\widetilde\lambda x_2}\,dt.
\tag{2.1}
\]
Since \(\lambda\widetilde\lambda=k^2q/2+O(\lambda^{-2})\), the leading saddle amplitude is \(f(t_0)\).
At the saddle \(x'_1=-ix'_2\). The mixed derivatives in
\[
V'\cdot(i,1)
=x'_1(iu_{11}+u_{12})+x'_2(iu_{12}+u_{22})
\]
cancel there, leaving
\[
V'(t_0)\cdot(i,1)
=x'_2(t_0)\Delta u^{\rm in}(x(t_0))
=-k^2x'_2(t_0)v(t_0).
\]
Also \(x'_2+ix'_1=2x'_2\) at \(t_0\). Therefore
\[
\boxed{f(t_0)=k^2(q-1)x'_2(t_0)v(t_0).}
\tag{2.2}
\]
This is the full algebra of Lemma 5.1, rather than an inference from the theorem label.

The proof of Theorem 3.4 additionally retains the leading contribution of
\(i\widetilde\lambda x'_2V\cdot(i,1)\); it cannot be discarded merely because
\(\widetilde\lambda\to0\). Section 6 similarly retains endpoint terms on each open segment. Both details matter when testing a transfer.

## 3. Exact same-operator calculation: both leading coefficients disappear

### Proposition 3.1 — the closed-boundary identity is automatic

**Hypotheses.** \(\Omega\) is a bounded Lipschitz domain and \(a,\phi\) are smooth in a neighborhood of \(\overline\Omega\), with \(La=L\phi=0\). The weak version uses the corresponding legitimate Dirichlet and normal traces.

**Statement and proof.**
\[
\int_{\partial\Omega}
(\partial_na\,\phi-a\partial_n\phi)
=\int_\Omega(\phi\Delta a-a\Delta\phi)=0.
\tag{3.1}
\]
This holds with no nonscattering or two-obstacle hypothesis.

In particular \(a=p\), \(\phi=\overline p=e^{-ikd\cdot x}\) gives
\[
\int_\Omega p\phi=|\Omega|>0,\qquad
\int_{\partial\Omega}
(\partial_np\,\phi-p\partial_n\phi)
=2ik\int_{\partial\Omega}d\cdot n=0.
\tag{3.2}
\]
Thus the implication “zero same-operator boundary integral implies zero volume integral” is false, by an exact calculation for the **original** unit plane wave. The conjugate plane wave here is a mathematical Green test, not an added physical illumination or observed column.

**First false line in the attempted transfer.** Replacing \(q\ne1\) by \(q=1\) in HV-2.3 and retaining its divided conclusion. The undivided formula at \(q=1\) is \(0=0\).

### Proposition 3.2 — explicit second-order cancellation

Assume, only for examining the external formula, enough analytic continuation of \(a\) and \(x\) to evaluate their derivatives at the source's saddle. Set \(q=1\), \(La=0\), and
\[
h=g'=x'_1+ix'_2,\quad
W=ia_1+a_2,\quad
R=ia_{11}+a_{12}+\frac{ik^2}{2}a,
\]
with derivatives of \(a\) evaluated at \(x(t)\). Direct substitution, using \(x'_1=h-ix'_2\) and \(\Delta a=-k^2a\), yields
\[
f=hR.
\tag{3.3}
\]
At \(t_0\), therefore,
\[
f(t_0)=0,\qquad
f''(t_0)-f'(t_0)\frac{g'''(t_0)}{g''(t_0)}
=2g''(t_0)R'(t_0).
\tag{3.4}
\]
The derivative of \(R\) in the saddle tangent direction is
\[
(-i\partial_1+\partial_2)R
=\partial_1\Delta a+\frac{k^2}{2}a_1+\frac{ik^2}{2}a_2
=\frac{ik^2}{2}(ia_1+a_2).
\]
It follows that
\[
R'(t_0)=\frac{ik^2}{2}x'_2(t_0)W(t_0).
\tag{3.5}
\]
Inserting this into HV-3.4 cancels its entire bracket:
\[
2g''R'-ik^2g''x'_2W=0,\qquad \boxed{C_2=0.}
\tag{3.6}
\]
No missing next-order contradiction is supplied by Theorem 3.4. More strongly, (3.1) shows that \(I(\lambda)\) is exactly zero at every parameter for same-operator tests, so every genuine asymptotic coefficient must cancel.

### 3.3 Corner coefficients do not restore the missing contrast

For completeness the bearing piecewise-analytic result was also read. In the source's §3.5 geometry, a convex domain lies to the left of a straight corner at 0, with sides at angles \(\pm\theta\), \(0<\theta<\pi/2\), and a smooth remaining boundary separated from the maximizing point. `theorem_id=Theorem 3.13`, under constant \(0<q\ne1\), states
\[
I(\lambda)=\frac{2k^2\tan\theta}{1+\tan^2\theta}
(q-1)u^{\rm in}(0)\lambda^{-2}+O(\lambda^{-3}).
\]
The proof in §6 first retains the open-segment endpoint contributions
\[
\left[\left(iv-\lambda^{-1}V\cdot(i,1)\right)
e^{\lambda g+i\widetilde\lambda x_2}\right]_{\rm endpoints}.
\]
The constant and \(\lambda^{-1}\) terms cancel between the two oriented segments. The next coefficient before using the PDE is
\[
\frac{2\tan\theta}{1+\tan^2\theta}
\big[k^2q\,u^{\rm in}(0)+\Delta u^{\rm in}(0)\big],
\]
which again equals the displayed \(q-1\) coefficient. Its value at \(q=1\) is zero. Selecting one segment and dropping the other endpoint/wall contributions is not a valid transfer.

No straight-sided or analytic comparison geometry is inferred for the original smooth obstacles. This corner calculation is a source-method diagnostic only. The extracted proof at line 1424 prints “as \(\lambda\to0\)” next to a large-\(\lambda\) remainder discussion; its surrounding derivation and theorem use \(\lambda\to\infty\). The cancellation calculation above does not rely on that typo.

## 4. The real two-obstacle boundary and source interface

### Proposition 4.1 — full wall distributions, with their signs

**Hypotheses.** The complete original sound-soft forward problems from §1. Define \(q_j=\partial_{\nu_j}U_j\), where \(\nu_j\) points from material to its own exterior, and define the mathematical zero extension \(W_j=0\) in \(D_j\), \(W_j=U_j\) in \(G_j\).

**Dependencies.** Zero trace gives \(W_j\in H^1_{\rm loc}\); smooth original boundaries allow Green's formula. No assumption on intersection number or finite comparison-cell decomposition is needed.

**Proof.** For a compactly supported smooth test \(\psi\), Green's formula on the exterior has boundary normal \(-\nu_j\). Since \(U_j=0\) there,
\[
\langle LW_j,\psi\rangle
=\int_{G_j}U_jL\psi
=\int_{\Gamma_j}q_j\psi.
\]
Consequently
\[
LW_j=q_j\delta_{\Gamma_j},\qquad
W_j=p-S_jq_j,\qquad
S_jq_j(x)=\int_{\Gamma_j}\Phi_k(x,y)q_j(y)\,ds_y.
\tag{4.1}
\]
The potential sign follows from \(L\Phi_k=-\delta\). For the representation, \(W_j-p+S_jq_j\) is a global homogeneous outgoing solution and hence is zero. In particular
\[
S_jq_j=p\quad\hbox{in }D_j.
\tag{4.2}
\]
These are the actual sources for the same fixed original incident wave; \(q_j\) is not a selectable density.

If the original one-column far fields agree, Rellich's lemma and continuation in the common **unbounded** component \(E\) give \(U_1=U_2\) on \(E\). Thus
\[
V=W_1-W_2\in H^1_{\rm comp}(\mathbb R^2),\qquad
LV=\mu:=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2},\qquad
V=-S\mu.
\tag{4.3}
\]
Compact support follows because a sufficiently large exterior region lies in \(E\). Nothing here sets the two fields equal in hidden bounded common-fluid components. They occur in \(V\) exactly as their actual difference.

The standard exterior uniqueness fact used here has the following precise scope: an outgoing solution of \(Lz=0\) outside a disk, with zero complete far field, vanishes outside that disk; it then vanishes in any connected open region of homogeneous continuation. To see the exterior assertion, expand \(z\) in angular Fourier modes. Outgoingness selects \(H_n^{(1)}(kr)\) in every mode, and the corresponding far-field Fourier coefficient is a nonzero constant times that mode's coefficient. Zero complete far field kills all modes. Constant-coefficient interior analyticity gives the continuation assertion. A global homogeneous outgoing solution also vanishes: the imaginary part of Green's identity in a large disk gives zero flux, whereas the outgoing flux limit is \(\|F_z\|_{L^2(S^1,d\theta)}^2/(8\pi)\) in the original normalization. These observations justify both the implication from equal far fields and the outgoing uniqueness used in (4.1); they do not continue a field through an original wall.

For every entire solution \(L\phi=0\), distributional integration by parts, with a cutoff equal to 1 around \(\operatorname{supp}V\), gives
\[
\boxed{\langle\mu,\phi\rangle
=\int_{\Gamma_1}q_1\phi-\int_{\Gamma_2}q_2\phi
=\langle V,L\phi\rangle=0.}
\tag{4.4}
\]
This is the actual full-wall identity for complex Helmholtz tests. It involves a difference of wall sources. It is not HV-2.3 with a nonzero volume-contrast factor.

**Remaining physical forcing.** For each original total field separately,
\[
(\partial_r-\Lambda_{\rm out})U_j
=(\partial_r-\Lambda_{\rm out})p
\]
on a circle enclosing both obstacles. Subtraction cancels these identical right-hand sides only in the equation for \(V\); it does not make \(U_j\) outgoing or remove (4.2). All equations in this section are complex and retain both phases. No division by any \(q_j\) has occurred.

### Proposition 4.2 — different-operator mathematical tests retain the wall term

One may mathematically test (4.3) by
\(\phi_q=e^{ix\cdot\xi_q}\) satisfying \((\Delta+k^2q)\phi_q=0\), without using it as a physical incident field. The exact identity is then
\[
\boxed{\langle\mu,\phi_q\rangle
=k^2(1-q)\int_{\mathbb R^2}V\phi_q.}
\tag{4.5}
\]
Its left side does **not** vanish from equality of the original far fields when \(q\ne1\). Those data supply the same-\(k\) mass shell, not all off-shell transforms of \(\mu\). Formula (4.5) follows directly from \(LV=\mu\), and is consistent with (4.4) at \(q=1\).

Likewise, for any legitimate bounded Lipschitz cell \(C\) with an actual \(v\in H^1_0(C)\) satisfying \(Lv=0\), let \(b=\partial_{n_C}v\) on its **whole** boundary. Then
\[
\int_{\partial C}b\phi_q
=k^2(q-1)\int_Cv\phi_q.
\tag{4.6}
\]
If a particular construction decomposes \(\partial C=A\cup B\), every term remains:
\[
\langle b,\phi_1\rangle_A+\langle b,\phi_1\rangle_B=0.
\tag{4.7}
\]
This conditional cell statement does not assert that arbitrary original pairs have a finite Lipschitz-cell decomposition. It uses no BO or active-filled-cell theorem. For nonsmooth comparison sets the distributional statement (4.3) remains the interface used here.

Equation (4.6) also follows by extending \(v\) by zero: \(L(v\mathbf1_C)=-b\delta_{\partial C}\). It displays why complete Dirichlet resonance kernels and their normal traces are not eliminated by vanishing homogeneous-test moments.

### 4.3 Attempted division or differentiation at \(q=1\)

For the original plane wave and a geometric domain \(\Omega\),
\[
I_\Omega(q)=k^2(q-1)\int_\Omega p\phi_q.
\]
If one differentiates this identity at \(q=1\), the result is
\[
I'_\Omega(1)=k^2\int_\Omega p\phi_1,
\]
not \(0=k^2\int_\Omega p\phi_1\). The two-obstacle hypothesis supplies no identity \(I_\Omega(q)\equiv0\) in a neighborhood of 1. Similarly differentiating (4.5) retains
\(\langle\mu,\partial_q\phi_q|_1\rangle\). Thus neither an auxiliary test parameter nor a limit restores the missing volume orthogonality.

### 4.4 Exact transfer boundary

What survives is Green's identity, use of mathematical complex tests, two integrations by parts with all endpoints retained, and source bookkeeping. What does not survive is the nonzero volume-contrast equation and its divided orthogonality; for the same operator the first and second saddle coefficients cancel explicitly.

Further, \(p\) is entire and never zero even at complex points, but the original walls are only \(C^\infty\). Their holomorphic parametrizations, suitable saddles, contour deformation and a holomorphic continuation of an actual cell field across a wall are not supplied. Smoothness cannot be replaced by analytic geometry without proof that the original data are preserved.

The first missing premise for **this external proof mechanism** is a nonautomatic vanishing functional, derived from the original actual two-obstacle problem, whose complete source/end-point/volume terms leave a nonzero computable coefficient. Neither (4.4) nor (4.5) supplies such a contradiction. This is a limitation of the instantiated mechanism, not a theorem that every complex-test approach fails.

## 5. Abstract pressure test with an explicit analytic kernel

### 5.1 Assertion being tested and conventions

The proposed general inference is:

> A linear integral operator on angular distributions has a jointly analytic smoothing kernel and a finite-dimensional distribution nullspace; therefore its null inputs are smooth (or belong to \(L^2\)).

We now disprove this assertion. The proof is independent of §§2–4 and of all R001–R012 mathematical claims.

Write \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\) and use normalized measure \(dm=d\theta/(2\pi)\) **only in this abstract construction**. This does not change the physical far-field normalization. A function embeds in \(\mathcal D'(\mathbb T)\) by integration against \(dm\), while \(\delta_\alpha(\varphi)=\varphi(\alpha)\). For distributions use
\(\widehat u(n)=\langle u,e^{-in\cdot}\rangle\).

Set
\[
h(t)=\sum_{n\in\mathbb Z}e^{-n^2}e^{int},\qquad
(Hu)(\theta)=\langle u(\omega),h(\theta-\omega)\rangle.
\tag{5.1}
\]
All derivatives of this series converge uniformly on every compact subset of the complex \(t\)-plane. Thus \(h\) is an entire periodic function, and \(H\) maps every periodic distribution to an entire periodic function. Indeed distributional Fourier coefficients have at most polynomial growth, which is dominated by \(e^{-n^2+|n||\Im\theta|}\).

The Fourier coefficients of \(Hu\) are \(e^{-n^2}\widehat u(n)\). Hence
\[
Hu=0\ \Longrightarrow\ u=0.
\tag{5.2}
\]
In \(L^2(dm)\), \(H\) is positive, self-adjoint and compact.

### Proposition 5.1 — a two-dimensional singular kernel despite positivity

Fix any prescribed angular point \(\alpha\), corresponding if desired to the original \(d\), and set \(w(\theta)=\sin(\theta-\alpha)\). Define
\[
Bu=M_wHM_wu,\qquad
K_B(\theta,\omega)=w(\theta)h(\theta-\omega)w(\omega).
\tag{5.3}
\]

**Claims.**

1. \(K_B\) is jointly entire in the two angular variables; \(B:\mathcal D'\to C^\omega\) is smoothing.
2. On \(L^2(dm)\), \(B\) is compact, self-adjoint, positive and injective, with \(\|B\|\le1\).
3. On distributions,
\[
\boxed{\ker_{\mathcal D'}B
=\operatorname{span}\{\delta_\alpha,\delta_{\alpha+\pi}\}.}
\tag{5.4}
\]
4. The kernel satisfies both transpose symmetry and the usual angular reversal pattern,
\[
K_B(\theta,\omega)=K_B(\omega,\theta)
=K_B(\omega+\pi,\theta+\pi).
\tag{5.5}
\]
The last equality is an algebraic reciprocity pattern; no obstacle realization is asserted.

**Proof.**
Claim 1 follows from the entire factors. For \(f\in L^2(dm)\), Parseval gives
\[
\langle Bf,f\rangle_{L^2}
=\langle H(wf),wf\rangle_{L^2}
=\sum_{n\in\mathbb Z}e^{-n^2}|\widehat{wf}(n)|^2.
\tag{5.6}
\]
If this is zero, \(wf=0\) almost everywhere, hence \(f=0\), since the two zeros of \(w\) have measure zero. Symmetry, compactness and the norm bound follow from those of \(H\) and \(\|w\|_\infty=1\).

For a distribution \(u\), \(Bu=0\) implies \(wH(wu)=0\). The smooth function \(H(wu)\) is zero off the two zeros of \(w\), and by continuity is zero everywhere. Injectivity (5.2) then gives \(wu=0\).

Here is a direct description of all such distributions without any regularity inference. Choose smooth functions \(\ell_0,\ell_1\) with values \((1,0)\), \((0,1)\) at \(\alpha,\alpha+\pi\). For every smooth \(\varphi\),
\[
r=\varphi-\varphi(\alpha)\ell_0-\varphi(\alpha+\pi)\ell_1
\]
vanishes at both simple zeros of \(w\). Thus \(r/w\) extends smoothly there and is a global smooth periodic function. Since \(wu=0\),
\[
\langle u,\varphi\rangle
=\langle u,\ell_0\rangle\,\varphi(\alpha)
+\langle u,\ell_1\rangle\,\varphi(\alpha+\pi).
\]
This proves that \(u\) lies in the span in (5.4). Conversely both deltas are annihilated by multiplication by \(w\), proving equality. Finally \(h\) is even and \(w(\theta+\pi)=-w(\theta)\), which proves (5.5). ∎

Both nonzero generators in (5.4) are singular. In particular \(\delta_\alpha\notin L^2(dm)\), since all its Fourier coefficients have modulus one and are not square-summable. The \(L^2\) nullspace is zero while the nullspace of the **same kernel's distribution extension** has dimension two. Finite-dimensionality in either interpretation supplies no missing regularity.

### 5.2 Even a one-dimensional distribution kernel is possible

If symmetry and positivity are not required, the simpler operator
\[
A_0u=Hu-\langle u,1\rangle h(\,\cdot-\alpha)
=H\big(u-\langle u,1\rangle\delta_\alpha\big)
\tag{5.7}
\]
has jointly entire kernel
\[
K_0(\theta,\omega)=h(\theta-\omega)-h(\theta-\alpha)
\]
and exactly \(\ker_{\mathcal D'}A_0=\operatorname{span}\{\delta_\alpha\}\), by injectivity of \(H\). Thus the issue is not an excessively large nullspace.

### Proposition 5.2 — an abstract difference of unitaries still has these null inputs

Retain \(B\) from (5.3), and on \(L^2(dm)\) set
\[
S_1=e^{iB},\qquad S_2=e^{2iB},\qquad A=S_1-S_2.
\tag{5.8}
\]
Both \(S_j\) are unitary and differ from the identity by operators with jointly entire kernels. The difference \(A\) is compact, normal and analytically smoothing, with
\[
\ker_{\mathcal D'}A
=\operatorname{span}\{\delta_\alpha,\delta_{\alpha+\pi}\},\qquad
\ker_{L^2}A=\{0\}.
\tag{5.9}
\]

**Proof.**
Self-adjointness of \(B\) gives unitarity by spectral calculus. Define
\[
G(t)=\begin{cases}(e^{it}-e^{2it})/t,&t\ne0,\\-i,&t=0.\end{cases}
\]
For \(0\le t\le1\), \(G(t)\ne0\) and
\(|G(t)|=2\sin(t/2)/t\), with limiting value 1 at zero. Since
\(\operatorname{spec}B\subset[0,1]\), \(G(B)\) is bounded and invertible on \(L^2\).

For any distribution \(u\), \(Bu\) is smooth and belongs to \(L^2\), and the convergent kernel power series for \(A\) gives
\[
Au=G(B)(Bu).
\tag{5.10}
\]
Consequently \(Au=0\) iff \(Bu=0\), proving (5.9).

For completeness, the analyticity of the power-series kernels is not being inferred from \(L^2\) spectral calculus alone. For \(n\ge2\), the integral kernel of \(B^n\), evaluated at complex angular arguments \(z,\zeta\), is a bilinear pairing of
\(K_B(z,\cdot)\), \(B^{n-2}\), and \(K_B(\cdot,\zeta)\).
On any compact complex set its absolute value is bounded by
\[
C_{\rm compact}\|B\|^{n-2}.
\]
This follows from Cauchy–Schwarz for the two smooth \(L^2\) sections and the operator norm in between. The factorial coefficients of \(e^{icB}-I\) make the series locally uniformly convergent, including derivatives (or by the holomorphic uniform-limit theorem). Its sum is jointly entire. The same holds for \(A\). Being a function of the self-adjoint \(B\), \(A\) is normal and compact. Transpose symmetry and commutation with the antipodal shift are preserved by the kernel powers, so (5.5) also holds for these smoothing parts. ∎

**Scope limitation.** This construction does not assert that \(S_j\), \(B\), or \(A\) arise from any material, Helmholtz boundary problem, actual normal source, or scattering normalization. It shows that merely adding abstract unitarity, normality or reciprocity to analytic smoothing and a finite-dimensional nullspace does not prove the desired regularity. Actual obstacle realization is precisely the additional structure not established by this example.

## 6. What extra obstacle property is still needed?

For the optional original angular representation, let
\[
H_g(x)=\langle g(\omega),e^{ikx\cdot\omega}\rangle,\qquad
(A_{12}g)(\theta)
=\langle g(\omega),
F_{D_1}(\theta;\omega,k)-F_{D_2}(\theta;\omega,k)\rangle.
\tag{6.1}
\]
These are mathematical operator definitions, not additional measured illuminations. The actual input remains \(g=\delta_d\), so \(H_{\delta_d}=p\). Spatial analyticity of \(H_g\) is automatic for every distribution \(g\); it gives no regularity of \(g\). Proposition 5.1 is exactly a counterexample to the proposed abstract shortcut at the angular-operator level.

A sufficient additional **obstacle-dependent** statement would be that every common-data incident field for distinct original obstacles has an \(L^2(S^1)\) angular representation. This must be derived from the complete two-wall equations, with (4.1)–(4.5), the original forcing and all hidden-fluid components retained. It is not supplied by finite-dimensionality of a cell eigenfunction space. A finite-dimensional spatial space can already be \(\operatorname{span}\{p\}\), whose angular preimage contains the singular \(\delta_d\).

The uniqueness of that angular representation can be checked without assuming it: if \(H_g=0\) in an open set, analyticity gives zero everywhere. Its circular Fourier expansion has coefficients
\[
i^nJ_n(kr)\widehat g(n)
\]
with the angular parametrization convention of §5. Since no \(J_n(kr)\) is identically zero as a function of \(r\), every \(\widehat g(n)\) is zero. Thus \(g=0\). In particular an \(L^2\) representation of the same field as \(H_{\delta_d}\) would force \(\delta_d\in L^2\), which is impossible.

An example of a concrete analytic regularity mechanism sufficient to establish this missing statement would be a separately derived identity, **on the actual common-data nullspace**,
\[
Pg=Rg,
\tag{6.2}
\]
where \(P\) is an elliptic operator of positive order on the circle and \(R\) maps distributions to smooth functions. Elliptic regularity would then make \(g\) smooth. No such identity is obtained here; it is an illustrative additional hypothesis, not a proposed new result, route requirement, or a claim that a bounded left inverse of a smoothing far-field operator exists. Proposition 5.1 shows that (6.2) cannot follow from the abstract properties tested above.

The logically weaker alternative is to exclude just the atomic original input by some direct geometric/PDE mechanism, without proving regularity of the entire kernel. Either alternative needs actual obstacle information beyond the abstract properties. No preference between those routes is imposed on A/B.

## 7. Nonleading first-stage keep/drop challenge

This is a self-contained challenge menu for later comparison with the **frozen** author drafts. It has not been sent as a repair instruction to an author, and it is not a final acceptance decision.

| Candidate inference | Exact test | Result and boundary |
|---|---|---|
| Same-operator Green pairing gives HV volume orthogonality | \(a=p,\phi=\bar p\), (3.2) | False inference: positive area coexists with zero boundary pairing. |
| The next saddle term survives after setting \(q=1\) | Factor \(f=g'R\), compute (3.4)–(3.6) | False inference: both displayed coefficients cancel; the full integral is identically zero. |
| Testing the sound-soft problem with \(q\ne1\) preserves a zero wall moment | Complete distributional identity (4.5) | Unsupported: the off-shell wall term remains, exactly equal to the volume term. |
| A closed-wall argument may retain only one exposed piece | Full boundary and endpoint equations (4.6)–(4.7), §3.3 | Requires a separate proof removing the remaining pieces; none is supplied by the cited theorem. |
| Analytic smoothing plus a finite distribution kernel forces smooth inputs | Explicit (5.3)–(5.4) | False inference, with actual Dirac null inputs. |
| Positivity, normality, reciprocity or an abstract unitary difference fixes that inference | (5.6), (5.8)–(5.10) | Still false in the stated abstract class; no obstacle realization claimed. |
| Finite-dimensional spatial solution space forces \(L^2\) angular density | \(\operatorname{span}\{p\}\) and injectivity of \(g\mapsto H_g\) | False without an additional angular reconstruction/regularity property. |

**Keep:** complete complex-test/source accounting and any separately proved new obstacle property. **Drop:** only the specific false transfers above. Whether either actual author's mechanism supplies the missing property is **NOT_READ / not assessed** until its frozen draft arrives.

R012 P1/correction/control/source-jump failures remain frozen. Their report and inventory were read as history; their proof bodies are not invoked as premises for these new calculations, and no fresh reconstruction of those old results is claimed. BO and active-filled-cell proofs were not used, so no universal finite-intersection or finite-cell geometry is assumed here. R005 C and R007/R008/R010/R011 retain their recorded scopes, without this stage promoting or re-auditing them.

## 8. First open arrow, reproducibility and verification status

**Exactly one first open arrow for continuing the original task:**

\[
\boxed{\begin{gathered}
\text{complete actual two-obstacle equations for distinct original }D_1,D_2\\
\Downarrow\quad\text{not established here}\\
\text{an additional constraint excluding the atomic input }
\delta_d\text{ from their common-data kernel.}
\end{gathered}}
\]

The two tested mechanisms fail to establish this arrow for different, explicit reasons: the medium argument loses its contrast term and retains original wall sources; the abstract regularity argument is disproved by (5.3). The displayed arrow does not purport to be a newly obtained constraint or a substitute theorem.

Reproduce the mathematical results by:

1. Verify the source hashes and read the source ranges in §2.1; reconstruct HV-G, (2.1)–(2.2) and the retained endpoint terms.
2. Check the same-operator Green identity, the positive-area test and the algebra \(f=g'R\).
3. Test the original zero extensions against a compactly supported function, fixing the signs in (4.1) and (4.3); then apply \(L\) to each entire test to obtain (4.4)–(4.6).
4. Compute the Fourier multiplier of \(H\), divide smooth test functions by \(w\) after subtracting their two point values, and check (5.4).
5. Apply the spectral calculus only on \(L^2\), use \(Bu\in L^2\) for distribution inputs, and use the explicit kernel estimates for the entire-kernel assertion in Proposition 5.2.

All these claims have analytic proofs above. There is no numerical experiment, approximate residual, executable mathematical certificate, or computed obstacle configuration. Hashes certify bytes only. This is author-level mathematical work by the challenge role; no two fresh nonauthor full-chain reconstruction, formal proof, axiom audit or whole-problem verifier was performed. There is no complete original blueprint to submit or rename as verified.

Stage decision: deliver these precise diagnostics for the next targeted cross-check. This completes C_001's first-stage task and does **not** end the R013 round.

# R017 MAIN002 — translated wall defects and the finite physical detuning closure

Author: original native main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`. Problem: `cb2d/CB2D-R001-20261016`. Date: 2026-10-21 UTC. Activation: `CB2D-R017-20261021T073820Z-74452e8e`. This is a second-stage author derivation, not an independent review or a round-closing action.

**Verdict: CHECKPOINT.** The new calculations below close two proposed cross-draft implications by displaying their complete compensating terms. They do not prove N2[2] or construct an equal-data pair. The narrowly reviewed antipodal geometric screen is retained at its own scope. No other incoming author result acquires independent acceptance here.

## 1. Exact object, hypotheses and evidence boundary

Fix the original \(k>0,d\in S^1\), \(p_k(x)=e^{ikd\cdot x}\), and two original legal materials \(\overline D\subset\Omega\). Write

\[
 A=\Omega\setminus\overline D,\quad\Gamma=\partial D,\quad
 \Sigma=\partial\Omega,\quad\delta=\operatorname{dist}(\Gamma,\Sigma)>0.
\]

Material normals \(\nu_D,\nu_\Omega\) point out of their materials. Thus the annular normal is \(-\nu_D\) on \(\Gamma\). All source densities in this document are the actual normal derivatives for the original coefficient-one plane. No density is a free control.

For the conditional calculations in §§3–6 assume the hypothetical endpoint

\[
 F_D(k,\theta)=F_\Omega(k,\theta)=F(\theta),\qquad
 \dim_{\mathbb R}\ker(-\Delta_A-k^2)=2.                 \tag{1.1}
\]

Set \(U=U_D(k)=p_k+s_D\), \(w=U|_A\), and use the physical real basis

\[
 \phi_1=\Re w,\qquad\phi_2=\Im w,\qquad
 \alpha_i=\partial_{\nu_D}\phi_i|_\Gamma,\quad
 \beta_i=\partial_{\nu_\Omega}\phi_i|_\Sigma.           \tag{1.2}
\]

The phases are independent: a real dependence continues to the connected exterior of \(D\), where a nonzero sine/cosine of the original plane cannot be canceled by a decaying scattered field. This is a decay argument, not a claim that conjugation preserves outgoing radiation. Hence (1.2) spans the complete kernel under (1.1). We retain normal zeros and arbitrary spectral index. We never divide by \(q_D,q_\Omega\), or a normal pair.

Use the original normalization

\[
 \Phi_k(x,y)=\frac i4H_0^{(1)}(k|x-y|),\quad
 (\Delta+k^2)\Phi_k=-\delta_y,\quad
 s_j=-S_{j,k}q_j,\quad
 F_j(\theta)=-\int_{\partial j}e^{-ik\theta\cdot y}q_j(y)\,ds_y.
                                                               \tag{1.3}
\]

The complete Hankel kernel, including its logarithmic and regular parts, is used throughout. The original source and radiation conventions were fully read in MAIN001 and reused by their unchanged hashes. There is no truncation to a finite mode space.

### Exact inputs and statuses

| Object | Frozen proof SHA256 | Use and limit |
|---|---|---|
| Own MAIN001 | `cb977ba346485615e49c9d4433c2f44e581bec849f5252264ae75fbf54f94dc4` | Prior author derivation; full reading/authorship reused, not newly independently accepted. |
| P001 | `3287e2f62d0e89f1d04b00abf108d779a2b6604cc1329ff74dcd1ca36c148108` | Full current read: finite translation, cross-wall source measure, outer analyticity, reflection defect. Author research. |
| C001 | `870c3093df8e098e0b7c485b31510d805572935785eb521a09fde457b54d91c0` | Full current read: complete conformal/shear defects and actual finite forward calculations. Continuum error and full spectrum unresolved. |
| R001 | `41c3a4ecd6c7fea1d287fa9f62128f2a0d9f11444f1470c84df839be1c8d0991` | Full current read: exact time reversal and nonphysical operator diagnostics. Not a fresh review of its own new proof. |
| R002 targeted review | `4cdac084487e6e1453fbc8faf74dfc86a6a5edf61b8a5da99929303504ed8e1b` | One nonauthor review only of the geometric antipodal screen, not of P/C/R001 or this document. |

All 103 files listed by the three delivered freezes and the narrow review manifest matched their recorded sizes/hashes; `INPUT_BYTE_CHECK.json` records this. Byte identity is not proof acceptance. The numerical code was read, not executed. No historical failed evaluator, optional failed algebra invocation, or memory/search operation was retried.

## 2. Personal confluence before the new calculation

### 2.1 P's finite matrix and its precise domain

For \(|h|<\delta\), (U(x+h)) is defined near all of \(\Sigma\). Its incident plane is \(e^{ikd\cdot h}p_k\), and its scattered far field is \(e^{ik\theta\cdot h}F\). Consequently the difference from \(e^{ikd\cdot h}U_\Omega\) is outgoing. The full Green identities give

\[
\begin{aligned}
 B_\Sigma(h)&:=\int_\Sigma\overline{q_\Omega(x)}U(x+h)\,ds_x\\
 &=\frac i{4\pi}\left[e^{ikd\cdot h}\|F\|_2^2
              -\int_{S^1}e^{ik\theta\cdot h}|F(\theta)|^2\,d\theta\right],\\
 A_\Sigma(h)&:=\int_\Sigma q_\Omega(x)U(x+h)\,ds_x
       =-2i\sin(kd\cdot h)F(-d).                         \tag{2.1}
\end{aligned}
\]

These follow by applying the sesquilinear full-source identity to the outgoing difference and the bilinear plane test to the same field; the plane coefficient is not dropped. For \(h=te\), \(e\perp d\), define

\[
 S(t)=\int\sin(kt\theta\cdot e)|F|^2,\qquad
 C(t)=\int[1-\cos(kt\theta\cdot e)]|F|^2.
\]

With \(M_\Sigma(h)_{ij}=\int_\Sigma\beta_i(x)\phi_j(x+h)\,ds_x\), where the translated phase denotes the actual exterior phase, (2.1) yields

\[
 M_\Sigma(te)=\frac1{8\pi}
       \begin{pmatrix}S(t)&C(t)\\-C(t)&S(t)\end{pmatrix}.       \tag{2.2}
\]

For \(t\ne0\) sufficiently small, \(C(t)>0\): the analytic far field is nonzero on an open arc and \(1-\cos(kt\theta\cdot e)\) cannot vanish throughout that arc. Here \(F\not\equiv0\): otherwise Rellich gives \(U_D=p_k\), contradicting the whole Dirichlet wall and \(|p_k|=1\). Nothing in (2.2) says that a translated field has zero traces on the fixed annulus. Section 3 calculates those missing traces, including crossings.

### 2.2 C's actual step and the scalar-repair obstruction

The supplied physical step uses the same original plane on two separately recomputed obstacles. In normalized \(kx\) coordinates with first axis along the original \(d\), its shear is

\[
 T_{\beta,\gamma}(u,v)=(u+\beta v^2+\gamma v^3,v),\quad
 D=O_{\pi/5}T_{1,.04}(B_3),\quad
 \Omega=O_{\pi/5}T_{\beta,\gamma}(B_5).
\]

The final fixed step is \(\beta=.9880158597041008\), \(\gamma=.03236748958371309\). Its legal-geometry estimates are distinct from its numerical response evidence. The frozen N=2048 record reports full angular approximate response norms \(32.309189092496304\to32.04225156039576\). It also reports actual continuum source error, complete annular kernel, source matching, and continuation radius as **UNKNOWN**. The supplied quadrature-tail calculation concerns the approximate finite density, not its unknown error from the actual density. This main performed no forward replay or new numerical certification.

The complete transported Helmholtz defect is, for \(F(v)=\beta v^2+\gamma v^3\),

\[
 ((\Delta_y+1)(\phi\circ T^{-1}))\circ T
 =F'^2\phi_{uu}-2F'\phi_{uv}-F''\phi_u                 \tag{2.3}
\]

when \(\Delta\phi+\phi=0\); off a reference eigenvalue its additional body defect is retained. Two fields \(aR(r)\cos(m\theta),aR(r)\sin(m\theta)\) would require the transported current equation

\[
 \operatorname{div}(m a^2R^2\nabla_y\theta)=0.
\]

At a simple radial zero, its first boundary coefficient contains

\[
 2m a^2(R')^2\nabla_y r\cdot\nabla_y\theta.
\]

For the supplied shear, at \(\theta=\pi/2\),

\[
 \nabla_y r\cdot\nabla_y\theta=F'(r)/r=2\beta+3\gamma r>0. \tag{2.4}
\]

Thus a common scalar amplitude cannot repair those transported modes without forcing zero Cauchy data on an arc. This does not exclude a non-scalar correction, but such a correction must solve the complete body and both-wall Cauchy problem. It is not a physical control merely because its representation has more coefficients. The geometry in this numerical step is not shown to have complete kernel dimension two.

### 2.3 R's exact reverse field and the narrowly reviewed screen

Writing \(\mathcal J_k\) for the full real \(J_0/4\) single layer,

\[
 \overline{s_D}-2i\mathcal J_{D,k}\overline{q_D}
       =-S_{D,k}\overline{q_D}
\]

is outgoing. The accompanying incoming field is the reverse plane **plus** the smooth Herglotz correction. In angular notation the latter is \(-i(4\pi)^{-1}J\overline F\), with \(J\) the antipodal operator. It is nonzero when \(F\ne0\). Conjugation alone supplies no extra pure physical input.

The narrow geometric screen legitimately obtains the reverse plane by a common material isometry \(g(x)=Rx+t\) satisfying \(R^Td=-d\). The field \(e^{-ikd\cdot t}U(gx)\) has that incoming plane and zero traces on both actual walls. If its four real phases and those of \(U\) were dependent, far-field decay reduces the dependence to a purely imaginary total field with purely imaginary plane part. Its purely imaginary outgoing scattered part has zero radiative flux, hence vanishes. A whole bounded Jordan wall would then lie in the zero set of one nontrivial sine plane, which is impossible. Thus the complete real annular kernel has dimension at least four.

I retain this restricted N2[2] exclusion with its **one scoped nonauthor reconstruction**. It is not a general N2[2] proof. The old nonantipodal orbit argument and outer-wall analyticity through high-order zeros are reused/duplicated interfaces, not newly registered R017 exclusions. R001's operator construction and the coordinator's fixed-outer diagnostic construct no second material. Their retained smooth correction is consistent with, not a replacement for, the physical source.

## 3. New cross-calculation: the exact translated inner-wall compensation

### Statement

Under (1.1), extend \(U\) by zero into \(D\), writing \(W_D\). Extend each \(\phi_i\) by zero outside \(A\), writing \(\widetilde\phi_i\). For \(|h|<\delta\), define the genuine inner-wall matrix

\[
 M_\Gamma(h)_{ij}=\int_\Gamma\alpha_i(x)
          (\Re W_D,\Im W_D)_j(x+h)\,ds_x.
\]

Then, with both phases and all original source terms,

\[
 \boxed{M_\Sigma(h)=M_\Gamma(h)-M_\Gamma(-h)^T.}           \tag{3.1}
\]

No transversality, finite intersection count, nonzero normal, analyticity of the inner wall, or finite global sheet hypothesis is needed. This is an author-level identity and diagnosis; it is not a pair exclusion.

### Proof including the cuts

The zero extensions lie in \(H^1_{\rm loc}\), and the full distributional identities are

\[
 L_kW_D=q_D\delta_\Gamma,\qquad
 L_k\widetilde\phi_i=\alpha_i\delta_\Gamma-\beta_i\delta_\Sigma,
 \quad L_k=\Delta+k^2.                                  \tag{3.2}
\]

Pair the second identity with the translated real phase \(W_{D,j}(\cdot+h)\), and the translated first identity with \(\widetilde\phi_i\). Integration by parts, equivalently the symmetric weak bilinear form with a compact cutoff outside the support of \(\widetilde\phi_i\), gives

\[
 M_\Gamma(h)_{ij}-M_\Sigma(h)_{ij}
   =\int_\Gamma\widetilde\phi_i(y-h)\alpha_j(y)\,ds_y.     \tag{3.3}
\]

Because \(\Gamma-h\subset\Omega\), \(\widetilde\phi_i(y-h)=W_{D,i}(y-h)\). The right side is \(M_\Gamma(-h)_{ji}\). This proves (3.1).

The right side of (3.3) is exactly the translated source sheet in the annular region. Where it crosses the old inner wall, the compact annular phase has zero trace. Thus arbitrary contacts and moving endpoints do not create omitted half-traces. We have not continued the physical field through the material: the zero extension has the explicit surface source (3.2). This distinction is essential.

At a transverse shift \(h=te\), the material (D-h) is legal, strictly inside \(\Omega\), and \(W_D(x+h)\) is its actual coefficient-one total field outside it because \(d\cdot h=0\). For a general shift its coefficient-one field is \(e^{-ikd\cdot h}U(x+h)\); both the plane factor and the corresponding real phase rotation must then be included.

### What happens to the positive finite-shift matrix

Combining (2.2) and (3.1) pays the exact compensation

\[
 M_\Gamma(te)-M_\Gamma(-te)^T
   =\frac1{8\pi}\begin{pmatrix}S(t)&C(t)\\-C(t)&S(t)\end{pmatrix}.
                                                               \tag{3.4}
\]

Let \(G_\Gamma(h)=\int_\Gamma\overline{q_D(x)}W_D(x+h)\,ds_x\). Taking the trace and skew part yields the scalar form

\[
 B_\Sigma(h)=G_\Gamma(h)-\overline{G_\Gamma(-h)},\qquad
 \Im G_\Gamma(te)+\Im G_\Gamma(-te)=\frac{C(t)}{4\pi}>0.  \tag{3.5}
\]

This is not a squared-modulus replacement for a reflected pair. It is a signed relation between two actual translated boundary traces. The positivity in the second formula follows only after using the original plane and outgoing full far field in (2.1).

For comparison, the complete physical response of the translated inner material relative to the fixed outer material is exactly

\[
 R_h(\theta)=(e^{ik\theta\cdot h}-1)F(\theta),\qquad
 \|R_h\|_2^2=2C(t),\quad h=te\perp d.                  \tag{3.6}
\]

Thus the right side of (3.5) is \(\|R_h\|_2^2/(8\pi)\). The nonzero translated physical response supplies the positive term; there is no contradictory zero trace.

### Dangerous inference tested: complete kernel rank does not control translation rank

The failed step would be to place \(W_D(\cdot+h)|_A\) in the same \(K_A\). It has both the inner trace in (3.3) and the translated sheet \(q_D(\cdot+h)\delta_{\Gamma-h}\); its outer trace is generally nonzero as well. Completeness of the two-dimensional kernel does not remove these terms.

There is a precise mathematical countertest to the proposed rank argument, requiring no alternative physical density. For any nonzero compactly supported \(L^2\) function \(\widetilde\phi\), its finitely many distinct translates are linearly independent. Indeed, a dependence implies

\[
 \widehat{\widetilde\phi}(\xi)\sum_{j=1}^N c_je^{i\xi\cdot h_j}=0.
\]

The Fourier transform is nonzero on some open set. The exponential polynomial therefore vanishes identically; restriction to a line with distinct projected \(h_j\) and the Vandermonde equations gives \(c_j=0\). A zero extension of one annular eigenfunction already has this property. Its translates do not belong to the original fixed-domain Dirichlet kernel. This refutes the generic finite-rank inference, not the original physical conjecture and not the existence of a physical pair.

An arbitrary real basis change replaces every matrix in (3.1) by the same congruence. It supplies no missing zero. Common normal zeros and all resonances remain accounted for.

## 4. The first-order check and why it supplies no hidden positivity

The near-wall expansion of the zero extension gives, uniformly after integration,

\[
 M_\Gamma(te)=t\int_\Gamma(e\cdot\nu_D)_+\alpha\alpha^T\,ds+o(t),
 \quad t\downarrow0.                                  \tag{4.1}
\]

The corresponding negative shift contains \((-e\cdot\nu_D)_+\). At points with tangent translation the estimate follows from the \(C^2\) signed distance and Taylor formula; no count of tangencies is required. Therefore (3.1) differentiates to

\[
 \int_\Sigma(e\cdot\nu_\Omega)\beta\beta^T\,ds
 =\int_\Gamma(e\cdot\nu_D)\alpha\alpha^T\,ds
 =\frac{k}{8\pi}\left[\int_{S^1}(\theta\cdot e)|F|^2\right]I_2,
 \qquad e\perp d.                                    \tag{4.2}
\]

Each one-sided integral in (4.1) is positive definite: a real phase whose normal vanishes on an open outgoing portion together with its zero value would vanish by Cauchy uniqueness. Their **difference** in (4.2) can have either sign or vanish. The two positive half-wall terms cannot be added in place of that difference. Formula (4.2) is a reused force/Rellich consequence of the finite relation, not a newly claimed source exclusion.

## 5. A second substantive join: frozen off-circle sources versus actual finite scaling

The previous calculation leaves the translated boundary defect. A different cross-interface uses P's all-frequency cross-source measure and MAIN001's exact finite physical scaling, retaining the response of both complete sources.

### 5.1 Compact difference at the hypothetical endpoint

For each material \(j=D,\Omega\), let \(W_j^k\) be its actual total field extended by zero into the material. At (1.1),

\[
 \widetilde w=W_D^k-W_\Omega^k
\]

is precisely the compact zero extension of \(w\). Consequently

\[
 L_k\widetilde w=q_D^k\delta_\Gamma-q_\Omega^k\delta_\Sigma.
\]

Define full, frozen source transforms and the compact volume transform by

\[
 Q_j^k(\xi)=\int_{\partial j}e^{-i\xi\cdot y}q_j^k(y)\,ds_y,
 \qquad W(\xi)=\int_Ae^{-i\xi\cdot x}w(x)\,dx.
\]

The exact all-frequency identity is

\[
 \boxed{Q_D^k(\xi)-Q_\Omega^k(\xi)=(k^2-|\xi|^2)W(\xi).} \tag{5.1}
\]

This uses the complete original source, not a monopole or an asymptotic truncation. It is valid at every real Fourier vector and for both real phases separately. On \(|\xi|=k\), it returns the complete equal far field. Off that circle its right side is a genuine compact volume term.

Writing \(H(\xi)=\Re(Q_D^k\overline{Q_\Omega^k})\), (5.1) gives

\[
 \boxed{2H(\xi)=|Q_D^k(\xi)|^2+|Q_\Omega^k(\xi)|^2
                   -(k^2-|\xi|^2)^2|W(\xi)|^2.}         \tag{5.2}
\]

Thus the off-circle negative contribution proved in P001 is consistent with the same physical compact annular field. It is not a negative physical radiation power.

For completeness, choose a real \(\eta\in C_c^\infty\) supported in a ball of radius less than \(\delta/4\). The convolution supports of the two original source sheets are disjoint. Plancherel therefore yields

\[
 \int H(\xi)|\widehat\eta(\xi)|^2\,d\xi=0,
\]

and hence the complete identity

\[
 \int(k^2-|\xi|^2)^2|W(\xi)|^2|\widehat\eta|^2
 =\int(|Q_D^k|^2+|Q_\Omega^k|^2)|\widehat\eta|^2.         \tag{5.3}
\]

All integrals converge by the smooth cutoff. Equal positive terms have not been identified with a contradiction. No global Fourier positivity has been used.

### 5.2 The actual sources change under a physical dilation

For \(\lambda>0\), let \(q_j^\lambda,U_j^\lambda,F_j(\lambda)\) be the actual source/field for the same reference material and plane \(e^{i\lambda d\cdot x}\). This is only bookkeeping for a permitted physical deformation with the original \(k,d,p_k\) fixed: if \(\rho=\lambda/k\), then

\[
 U_{\rho j}^{k}(\rho x)=U_j^\lambda(x),\quad
 q_{\rho j}^{k}(\rho y)=\rho^{-1}q_j^\lambda(y),\quad
 F_{\rho j}^{k}=F_j(\lambda).                           \tag{5.4}
\]

The factors in the source and (ds) cancel. No extra physical illumination or measured column is introduced; both geometries are scaled with the original physical plane held fixed. The formal parameter \(\lambda\) does not make a frozen source a source at a new geometry.

Set

\[
 \Delta Q_j(\lambda,\xi)=\int_{\partial j}e^{-i\xi\cdot y}
                    (q_j^\lambda-q_j^k)(y)\,ds_y.
\]

The **whole angular physical response**, with both density changes, is

\[
\boxed{\begin{aligned}
 R_\lambda(\theta)&:=F_D(\lambda,\theta)-F_\Omega(\lambda,\theta)\\
 &=(\lambda^2-k^2)W(\lambda\theta)
       -\Delta Q_D(\lambda,\lambda\theta)
       +\Delta Q_\Omega(\lambda,\lambda\theta).
\end{aligned}}                                                   \tag{5.5}
\]

Proof: insert \(q_j^\lambda=q_j^k+(q_j^\lambda-q_j^k)\) into the exact far-field source formula (1.3), then use (5.1). There is no omitted tail, source regular part, volume term, or phase.

This is the precise place where a putative contradiction from P's fixed-source off-circle negativity fails. Replacing \(R_\lambda\) by \((\lambda^2-k^2)W(\lambda\theta)\) deletes the last two functions in (5.5). Their values are determined by the complete original forward problems on both scaled walls. They have not been proved zero, small, one-sided, or finite rank. The fact that \(w\) has two real basis coefficients does not put \(U_D^\lambda\) into the old kernel: \(L_kU_D^\lambda=(k^2-\lambda^2)U_D^\lambda\) in the old annulus, and its outer trace need not vanish.

### 5.3 Cross-check with the finite mass/source closure in MAIN001

Put \(w_\lambda=U_D^\lambda|_A\), \(T_\lambda=U_D^\lambda|_\Sigma\), and

\[
 \mathcal B_\lambda(H)=H(d)-\frac i{4\pi}
              \int_{S^1}H(\theta)\overline{F_\Omega(\lambda,\theta)}\,d\theta.
\]

Green's formula with the **old** zero-boundary field \(w\), with annular orientations as in §1, gives

\[
 \int_\Sigma T_\lambda\overline{q_\Omega^k}\,ds
      =(\lambda^2-k^2)\int_A w_\lambda\overline w\,dx.
\]

The exterior outgoing difference and the actual source at \(\lambda\) give

\[
\boxed{\mathcal B_\lambda(R_\lambda)
 =(\lambda^2-k^2)\int_Aw_\lambda\overline w
   +\int_\Sigma T_\lambda
       (\overline{q_\Omega^\lambda}-\overline{q_\Omega^k})\,ds.}       \tag{5.6}
\]

Equations (5.5) and (5.6) are consistent full-function and projected descriptions of the same actual deformation. Applying \(\mathcal B_\lambda\) to (5.5) does not eliminate the source-change terms; it relates them to the retained outer Cauchy term and the actual \(w_\lambda\), not merely to \(w\).

For an explicit exact record, denote

\[
 \mathcal D_\lambda(\theta)=\Delta Q_D(\lambda,\lambda\theta)
                            -\Delta Q_\Omega(\lambda,\lambda\theta).
\]

Then the combined equation is

\[
\boxed{\mathcal B_\lambda(\mathcal D_\lambda)
 =(\lambda^2-k^2)\left[\mathcal B_\lambda(W(\lambda\cdot))
                    -\int_Aw_\lambda\overline w\right]
 -\int_\Sigma T_\lambda
       (\overline{q_\Omega^\lambda}-\overline{q_\Omega^k})\,ds.}       \tag{5.7}
\]

This displays the exact source susceptibility that a frozen-source argument would have discarded. It is a paid balance, not a new sign estimate. The incident-plane evaluation (H(d)), the two actual source changes, and every angular mode remain visible. At \(\lambda=k\) all finite differences vanish. MAIN001's positive infinitesimal mass permits an isolated endpoint; it does not prohibit that endpoint.

## 6. Physical and proof boundary of the cross-attack

The two executed joins have different carrying terms:

1. **Finite spatial translation:** the shifted inner sheet and its genuine inner trace pay the positive matrix through (3.1)–(3.5). These fields have changed boundary data on the old annulus. Arbitrarily high translation correlation rank does not contradict a two-dimensional zero-trace kernel.
2. **Finite physical scaling:** the two actual source updates pay the difference between the off-circle frozen source and the true far field through (5.5)–(5.7). The compact eigenfield controls only the explicitly shown old source difference. A complete kernel is not a fixed exterior response under scaling.

The unit plane is used in (2.1), in the exact material translation factor, in (5.4), and in the (H(d)) term of (5.6). The second complete wall enters the compact difference (5.1), the disjoint-sheet test (5.3), the actual \(\Delta Q_\Omega\), and the outer source correction in (5.6). None is an arbitrary Herglotz density or a freely assigned loading.

No formula in this document suppresses a product forcing: in positive Helmholtz convention \((\Delta+k^2)(ph)=4\eta ph'\) in the original complex-coordinate notation; the negative variational convention changes that sign. No such product has been used as a homogeneous test here. General X2 hidden fluids are not identified; §§3–5 are confined to the explicitly strict nested hypothetical pair.

## 7. What survives, what is reused, and the first unpaid arrow

**Strongest newly written relationship:** the full translated inner/outer matrix compensation (3.1), together with the complete angular finite-scaling source relation (5.5) and their projected consistency check (5.7). These are MAIN author calculations. They answer the proposed cross-draft test but do not add a source sign or remove an actual matched pair.

**Reused:** GL2 endpoint equivalence; decay-based phase independence; full outgoing source identity; local force/Rellich identities; old outer-wall analyticity through high-order zeros; MAIN001 finite mass/source identity; R016 scope and all older accepted restrictions.

**Limited reviewed scope retained:** a common geometric isometry reversing \(d\) is incompatible with complete real annular kernel dimension two at equal data. R002 is one review of this screen only. No terminal two-review gate has occurred.

**Author/discovery only:** P's off-circle and reflection calculations; C's scalar ansatz exclusions and actual discrete nonlinear decrease; R's reverse correction and abstract operators; coordinator fixed-outer diagnostic; all new equations in this MAIN002 document.

The **single first unpaid terminal arrow** remains exclusion or actual realization of the original entire-wall relation \(q_\Omega\in\operatorname{span}_{\mathbb C}\{\beta_1,\beta_2\}\), with the real coefficient matrix invertible, on a legal distinct pair outside the reviewed symmetry screen. The executed detuning candidate does not pay that arrow: its exact remainder is \(\mathcal D_\lambda\) in (5.5), with the nonzero-parameter outer Cauchy contribution in (5.7). Treating either as zero is its first unsupported line. The translation candidate fails specifically at deleting \(M_\Gamma(h)-M_\Gamma(-h)^T\). These are precise failed implications, not new source theorems or a claim of impossibility of other methods. In particular, the necessary identity (3.1) is not asserted to be sufficient for full matching.

No second equal-data material has been constructed. No actual configuration beyond the already delivered narrow geometric screen is excluded by the new MAIN calculation. No uncontrolled continuum response is promoted from C's finite data.

## 8. One next allocation decision

**Limited DROP of the translation/detuning rank route as a standalone terminal mechanism; send its exact compensation equations for the next nonleading keep/drop challenge.** Do not spend a further stage certifying higher translation matrices, differentiating (5.7) repeatedly, or enlarging C's far-from-zero endpoint certificate on the premise that these balances supply a missing sign. This is one route/allocation decision, not a round stop or a judgment that the original problem is impossible. Independent P/C discovery remains distinct; any newly supplied physical mechanism must be assessed on its actual additional input.

The reason is mathematical: the full inner-wall term equals the proposed positive translation term, and the full two-source update prevents frozen off-circle information from becoming an independent restriction on actual scaled outputs. The large-rank inference is false for translated compact eigenfunctions, while the full finite equations already account for both original walls. No untested positivity or endpoint source replacement remains hidden in this recommendation.

## 9. Coverage and reproducibility

| Target | Current conclusion |
|---|---|
| U, full original uniqueness | UNPROVED |
| B, exact original-plane counterpair | NOT CONSTRUCTED |
| Certified near-root / controlled nonlinear state | NOT ESTABLISHED |
| Complete N2[2] | UNPROVED; only the stated geometric symmetry subclass is screened out at its reviewed scope |
| General N2 | UNPROVED; all higher multiplicities retained |
| General X2 / X0 | UNPROVED; no hidden-fluid identification or general nonnested result |
| M | UNPROVED; original R005 same-source/S/original-mu scope unchanged |
| New MAIN002 class | D: exact full-source identities and failed-interface diagnosis, author level |

Reproduce the analytical identities using the displayed distributional Green formulas and full source transforms; no numerical assumption is needed. `verify_inputs.ps1` only checks local hashes and sizes. Incoming C code and selected raw scalar evidence were inspected without execution; their full arrays were byte-bound rather than mathematically validated. The read ledger distinguishes those operations. The harmless dictionary-display issue in the initial checker stdout produced null summary fields; the saved JSON was read back and showed 103/103 matching files and the unchanged MAIN001 hash. No claim rests on that initial display.

No external theorem, whole-problem verifier, Lean build, memory success, control stop, Goal pause, publication, or remote readback is claimed. This frozen stage is for subsequent coordination under the unchanged R017 deadline.

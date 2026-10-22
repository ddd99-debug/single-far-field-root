# Shape-uniform high-frequency source audit

2026-10-21, sub2. Bounded primary-source continuation for max's glancing-preserving response problem. **Advisory literature analysis, not a submitted or verified fact.**

The complete `worker_report/max/20261021T131659Z.md` and `tasks/max_glancing_source_bridge_20261021.md` were read, along with fixed `PROBLEM.md` and current `expert_guidance/GUIDANCE.md`. The old shifted-glancing family is not being repaired by an estimate. The replacement geometry and its actual balance map remain max's work.

## Finding

**ER06/ER09/DGS07 establish the needed fixed-obstacle current expansions, including the glancing transition, but the passages read do not establish their uniformity under an arbitrary finite-dimensional shape family.** They also do not give shape derivatives of the remainders. The precise missing statement is boundedness of the *family of actual dephased currents* in the relevant symbol/remainder seminorms, on common glancing, illuminated, and shadow charts. A compact parameter set is useful only after this bounded-family assertion has been proved.

There is a useful positive separation of obligations:

1. **Uniform solvability can be supplied by a primary theorem with explicit geometric constants.** Chandler-Wilde–Monk 2008, Lemma 3.5/Corollary 3.9 and Theorem 4.3/Corollary 4.4, give shape-uniform exterior stability and combined-field inverse bounds for the star-shaped families relevant here. Thus an unnamed nontrapping constant need not be left in the argument.
2. **The local glancing construction is available in primary text.** Melrose–Taylor's author monograph, especially §§3.6–3.7, 4.2–4.4, 6.1–6.2, and Proposition 7.1.9 with proof, identifies the canonical transformations, phases, amplitudes, and smoothing correction whose family dependence must be controlled. Its symbol-topology continuity statement concerns a parametrix after its phases have been constructed; it is not a stated continuity theorem from obstacle shape to all these objects.
3. **C⁰ response convergence is sufficient for a degree-based existence argument.** A precise sufficient interface is given below. It preserves the full complex current and all four zero-row observables. It does not require a differentiable root branch. Its uniform high-frequency part is still an obligation, not something paid by the citations.

No carrying published theorem for the complete shape-uniform, coefficient-one planar current/response statement was located in this bounded search. This is a statement about the sources inspected, not a theorem that such uniformity is false or unavailable elsewhere.

## 1. Normalization and geometry that a family theorem must actually address

Let \(p\) range over a fixed compact parameter set \(P\) lying in an open parameter domain. Let \(B_p\) be a smooth strictly convex planar body, with an embedding \(X_p\) of its entire boundary. For the **independently solved actual** Dirichlet problem with incidence \(e^{iK d\cdot x}\), put

\[
q_{p,K}=\partial_{\nu_p}U_{p,K},\qquad
V_{p,K}(t)=K^{-1}e^{-iK d\cdot X_p(t)}q_{p,K}(X_p(t)).                 \tag{1}
\]

The normal points from material into fluid. Thus the complete normalized current is

\[
q_{p,K}(X_p(t))/K=e^{iK d\cdot X_p(t)}V_{p,K}(t).                    \tag{2}
\]

It is (1), not the oscillatory function (2), that has a geometric-optics limit. The phase in (2) changes with the shape and must remain in every complex observable.

For the support-angle convention in max's report, write

\[
X_p(\theta)=H_p(\theta)n(\theta)+H'_p(\theta)t(\theta),\quad
\rho_p=H_p+H''_p>0,\quad ds_p=\rho_p\,d\theta,\quad
\partial_{s_p}=\rho_p^{-1}\partial_\theta .                         \tag{3}
\]

A concrete family hypothesis should provide:

- joint smoothness in \((p,\theta)\) on a neighborhood of \(P\times\mathbb S^1\), and bounds \(M_{j,\alpha}\) for the finite spatial and parameter derivatives that the proof uses;
- \(0<\rho_*\le\rho_p\le\rho^*\), hence \(1/\rho^*\le\kappa_p\le1/\rho_*\); a lower curvature bound and a lower radius-of-curvature bound are different requirements;
- a common enclosing radius \(R\), and, for the explicit star-shaped estimates below, a common interior center with \(X_p\cdot\nu_p\ge h_*>0\);
- common coordinate neighborhoods, bounded coordinate inverses, and uniform nondegeneracy of each shadow-boundary defining function \(Z_p\), including \(|\partial_{s_p}Z_p|\ge z_*>0\) at its zeros;
- common separation of the front/rear stationary points from the glancing neighborhoods, and common positive lower bounds for the nonstationary phase derivative on their complement.

For a specified jointly smooth finite-dimensional family, compactness can indeed bound each named geometric derivative and preserve strict inequalities. It does **not** prove that the unspecified asymptotic constant \(C(B_p)\), the threshold \(K_0(B_p)\), or a chosen parametrix depends locally boundedly on these data. That is the missing analytical step.

In normal-angle coordinates the incidence tangencies occur at fixed angles. Their *positions* are fixed only if the relevant values of \(H_p,H'_p\) are fixed there. Preservation of additional jets is useful geometry, but does not establish a global scattering remainder estimate. Normal and measure changes cannot be dropped by switching parameterizations: in (3), \(n\) is fixed while \(\rho_p\) changes; in a general material parameterization both normal and measure change.

Analyticity is stronger than the smoothness used by ER09/DGS07. A finite analytic family should be specified on a common neighborhood, with the needed derivative bounds; pointwise assertions that each member is analytic do not name a common analytic radius. The smooth Airy expansion does not by itself give optimal analytic truncation or an \(e^{-cK}\) remainder. No W7 analytic-cap assertion is inferred here.

For the original fixed physical frequency, \(K=kL\) is only a rescaling variable. Exactly,

\[
q^k_{LB_p}(LX_p)/k=q^K_{B_p}(X_p)/K,\qquad
F^k_{LB_p}(\omega)=\sqrt L\,F^K_{B_p}(\omega).                       \tag{4}
\]

All shapes continue to use the same original coefficient-one plane wave. This audit introduces no extra measured frequency or incident wave.

## 2. What ER06, ER09, and DGS07 actually give

The source conventions match (1): ER09 (2.5) defines \(\eta\) as the outward normal derivative of the *total* field; DGS07 (2.3), (5.1) uses \(v=\partial_\nu U=KVe^{iKd\cdot X}\). These are not freely chosen or frozen densities. ER09 pp.277–278 explicitly explains that the asymptotic derivations do not rely on invertibility of its simpler integral equation; the actual exterior solution does not acquire an interior-nonresonance hypothesis.

The following powers are the papers' fixed-body estimates. Constants may depend on the body. The family column records what is **not** supplied.

| Primary passage | Geometry and source | Estimate, after the normalization (1) | Region / differentiation | Missing family input |
|---|---|---|---|---|
| ER06, preprint 137/2006, Thm.2.1, p.5, (2.12)–(2.13) | Fixed convex smooth obstacle; actual plane-wave current. Incidence direction \(\alpha\) is retained explicitly | \(\eta^{\rm slow}=\sum_{a=0}^{A}\sum_{b=0}^{B}K^{2/3-2a/3-b}b_{a,b}(\alpha,x)\Psi^{(a)}(K^{1/3}Z(\alpha,x))+R\). Printed remainder: \(\lvert D_x^rR\rvert\le C(1+K)^{-\min(2A/3,B+1/3)+r/3}\) | The displayed variables are frequency, incidence, and position on a fixed boundary | \(\alpha\) is not an obstacle-shape parameter. The preprint gives no shape-to-symbol seminorm map |
| ER09, Thm.2.1(i), pp.280–281, (2.9)–(2.10) | Fixed smooth convex body with all principal curvatures positive; here dimension two | \(V=\sum_{j=0}^{N}K^{-j}a_j+\widetilde r_N\), \(a_0=2i\,d\cdot\nu\), and \(\lvert D_x^r\partial_K^\ell\widetilde r_N\rvert\le C K^{-N-1-\ell}\) | Any fixed compact subset of the illuminated region; every fixed derivative order | Common illuminated cutoffs, bounded coefficients and remainder constants over shapes |
| ER09, Thm.2.1(ii), Cor.2.1, Rem.2.1, pp.281–282 | Same source; planar extension to complete boundary | \(V\sim\sum_{a,b\ge0}K^{-1/3-2a/3-b}b_{a,b}\Psi^{(a)}(K^{1/3}Z)\). ER09 states the unnormalized rectangular remainder belongs to \(S^{-\mu}_{2/3,1/3}\), \(\mu=\min(2A/3,B)\); division by \(K\) gives the conservative bound \(C K^{-1-\mu+r/3-2\ell/3}\) | Local near glancing, then global by Cor.2.1; spatial and frequency derivatives | No \(\partial_p\) estimates; no membership asserted on a manifold of varying shapes |
| DGS07, Thm.5.1/Rem.5.2/Cor.5.3, pp.493–498 | Simple convex \(C^\infty\) contour with nonzero curvature; actual normalized plane-wave current \(V\) | For a rectangle \(0\le a\le A,0\le b\le B\), \(\lvert\partial_s^r R_{A,B}\rvert\le C K^{-\mu_{A,B}+r/3}\), \(\mu_{A,B}=\min\{2(A+1)/3,B+1\}\) | Entire boundary after matching; \(s\) is proportional to arclength; the symbol interpretation also tracks frequency derivatives | Common glancing normal forms and bounds for their coefficients/remainders; common matching and shadow estimates |
| DGS07, Thm.5.4 and proof, pp.498–499 | Same fixed contour | \(\lvert V\rvert+\lvert V_s\rvert\le C\); for \(r\ge2\), \(\lvert\partial_s^rV\rvert\le C_r[1+\sum_{j=2}^{r}K^{(j-1)/3}(1+K^{1/3}\lvert\omega(s)\rvert)^{-j-2}]\), \(\omega=(s-t_1)(t_2-s)\) | Through both glancing transitions; the transition width is \(K^{-1/3}\) | Uniform \(C_r\), common chart conversion, and uniform simple-zero constants |
| DGS07, Thm.6.5/Rem.6.6, pp.503–504, (6.11) | Two-dimensional smooth positive-curvature contour; actual plane-wave source | \(\lvert q(s,K)\rvert\le C K^{2/3}e^{-cK^{1/3}\operatorname{dist}_{\rm sh}(s)}\); hence \(\lvert V\rvert\le C K^{-1/3}e^{-cK^{1/3}\operatorname{dist}_{\rm sh}(s)}\) | Their shadow interval \(\Lambda_4\), with endpoint distance of order \(K^{-1/3+\delta}\), \(0<\delta\le1/3\); yields the stated \(L^2\) exponential bound \(e^{-cK^\delta}\) after absorbing powers | The remark supplies the point-source-to-plane-wave uniformity in source location. It does not supply shape-uniform \(c,C\), differentiated remainders, or a phase lower bound |

ER06 and ER09 are different versions, not independent corroborating theorems. Use ER09's explicit positive-curvature hypothesis, rather than expanding the scope from ER06's terse convexity wording. The remainder exponents in their displayed formulations and DGS07's convenient bound should not be silently interchanged. The interface below can use DGS07's weaker bounds, so it needs no improvement of an exponent by comparing versions.

### The exact DGS07 extension mechanism and its constants

The proof of Corollary 5.3 is particularly useful because it does not just assert a global expansion. Near glancing it uses the local symbol expansion and the universal bounds (5.10)–(5.12) on \(\Psi\). On the illuminated overlap it uses (5.13)–(5.14), solves the coefficient-matching equations (5.15), and glues with a smooth cutoff. In the deep shadow it uses rapid decay, allowing continuation of the coefficients there. Theorem 5.4 then writes \(Z=h\omega\), with \(h\) positive and bounded away from zero, and differentiates the expansion.

Consequently, once a family has **uniform local Airy and illuminated/shadow estimates**, this matching step can be made uniform by choosing common overlaps/cutoffs and bounding the divisions by \(Z\) there. That conditional observation identifies a manageable downstream step. It does not establish the missing uniform local estimates. In particular:

- DGS07's \(c_{N,r}\) in (5.14) is explicitly allowed to depend on the overlap width \(\Delta\).
- The proof uses bounds on derivatives of \(b_{a,b},Z\), a positive lower bound for \(h\), and the actual remainder seminorms. Those quantities are not controlled merely by saying that \(p\in P\).
- ER09 Definition 2.1 explains invariance under changes of the boundary variable. It does not imply symbol membership after adding an unproved shape variable to that boundary variable.

## 3. Primary glancing construction inspected beyond the citations

### Melrose–Taylor, author monograph

The accessible primary text is *Boundary Problems for Wave Equations with Grazing and Gliding Rays*, 241-page author manuscript, saved locally. It is a manuscript, not a newly identified published shape-family theorem. Its exact useful passages are:

| Passage | What its proof actually provides | Consequence for this audit |
|---|---|---|
| Def.3.6.3 and Thm.3.6.10, pp.65–66; §3.7 proof, pp.67–70 | Glancing hypersurfaces are reduced by canonical transformations to a model; the nonvanishing iterated Poisson brackets are essential. The proof includes the symplectic homotopy (3.7.12)–(3.7.14) and integration of its vector fields | A quantitative family version must keep the transversality/bracket bounds and coordinate neighborhoods uniform. The homotopy variable in this proof is not a theorem about the external obstacle parameter |
| Prop.4.2.8 and §4.3/Prop.4.3.1, pp.75–78 | Construction of phases via Hamilton–Jacobi theory and the fold; smooth extension with the required Taylor jets at the boundary | Need a joint choice of phases and extensions, with bounds on the finite derivatives used. Smooth existence separately for each operator does not state that choice |
| §4.4, especially (4.4.5), Prop.4.4.11, pp.79–81 | Transport equations are reduced to transport along a Hamilton field, together with a parity equation; amplitudes can satisfy the Dirichlet boundary constraint | This gives a concrete dependency chain for coefficient bounds, rather than an arbitrary formal density. It still needs a bounded construction as the coefficients of the pulled-back operator vary |
| §6.1 and Lemma 6.2.1/proof, pp.96–98 | Conditions on the phases and amplitude symbol classes; Airy quotient estimates follow by the chain rule and universal Airy estimates | Uniform phase seminorms and strict sign/nondegeneracy bounds would control this analytical step. Universal Airy-function constants are not the missing shape constants |
| Prop.7.1.9/proof, pp.110–113, especially (7.1.10)–(7.1.22) | Fourier–Airy Dirichlet parametrix, elliptic boundary FIO inversion, eikonal and transport cancellation, smoothing residual. The proof invokes continuity in the symbol topology when passing from rapidly decaying amplitudes to symbols | This is continuity of the operator construction with its phase data already in place. It does not state that \(p\mapsto(\theta_p,\zeta_p,g_p,h_p,J_p^{-1},\text{residual}_p)\) is bounded or differentiable in the needed topologies |
| Prop.7.3.2/7.3.6 and proof, pp.115–116 | Identification of the outgoing hyperbolic solution modulo a smooth error, by energy/regularity arguments | A shape-uniform stationary high-frequency remainder still requires a uniformly controlled smoothing family and a global outgoing correction. Smoothness of each error separately is insufficient |

The plausible proof route is to carry the external shape parameters through the normal-form, transport, finite-order extension, and residual-correction constructions, with all denominators bounded away from zero. **That is a proposed adaptation, not a result quoted from these propositions.** For finite-order accuracy it should be formulated as a finite-seminorm statement; the inspected passages do not name the needed number of derivatives of the shape. This audit therefore does not invent a claim such as “a uniform \(C^6\) bound suffices.”

The published 1985 *Near peak scattering* paper is the source cited by ER09/DGS07 (notably Theorem 9.27). Its publisher abstract/metadata was located, but its complete original PDF was not obtained in this retrieval. No claim about an additional family theorem inside unread pages of that article is made.

### Ivanovici–Lascar–Lebeau–Planchon, 2023; arXiv:1605.08800v3

This subsequent primary paper was checked because its introduction advertises uniformity in its generating-function construction. The relevant passages are Theorem 2.1, Remark 2.3, Proposition 2.4 and its construction, the proof of Lemma 3.2, and Appendix §6.2.

Its principal application is **interior** wave propagation with gliding rays. Remark 2.3 explains the outgoing/incoming Airy replacement for the exterior diffractive case. Appendix §6.2 exposes the phase coefficients through the boundary metric \(R_0\), normal derivative \(R_1\), and \(q(\eta)=R_1(0,\eta)\): e.g. (6.26) involves \((R_1/q)^{1/3}\), followed by transport equations. This is useful evidence about which geometric nondegeneracies enter the construction.

The uniformity claimed and used there concerns the paper's semiclassical, source-distance, mode, and rescaling variables for its specified metric. Lemma 3.2 really does consider a smoothly rescaled operator, but for a propagation-away-from-the-wavefront estimate. It is not a global coefficient-one scattering current theorem for arbitrary shape controls. Its all-parameter notation cannot be read as adding a new obstacle parameter not included in the statement. No interior dispersion estimate is imported into W.

## 4. A genuinely shape-uniform piece: the outgoing solver

Chandler-Wilde–Monk, *Wave-Number-Explicit Bounds in Time-Harmonic Scattering*, SIAM J. Math. Anal. 39 (2008), 1428–1455, has explicit geometry in its constants.

For a smooth star-shaped obstacle inside a common ball of radius \(R\), Lemma 3.5 bounds the radiating solution with zero obstacle Dirichlet data and compactly supported volume forcing \(g\):

\[
K\|u\|_{V_R}\le(n-1+2\sqrt2 KR)\|g\|_{L^2},\qquad
\|u\|_{V_R}^2=\|\nabla u\|_2^2+K^2\|u\|_2^2.                     \tag{5}
\]

Here \(n=2\). Corollary 3.9 gives \(\alpha^{-1}\le5+4\sqrt2 KR\) for the exact DtN variational formulation, under its weaker star-shaped assumption. These bounds have no unnamed curvature/nontrapping constant. The proof of Lemma 3.5 uses a Rellich–Morawetz identity, the sign of \(x\cdot\nu\), and an outgoing boundary estimate.

Theorem 4.3 and Corollary 4.4 bound the \(L^2\) inverses of the combined-field operator and its adjoint explicitly in

\[
R_0=\max_\Gamma|x|,\quad
\delta_-=\inf_\Gamma x\cdot\nu,\quad
\delta_+=\sup_\Gamma x\cdot\nu,\quad
\delta^*=\sup_\Gamma|x-(x\cdot\nu)\nu|,
\]

and \(K/\eta\). For \(\eta=K\), \(KR_0\ge1\), the inverse is bounded uniformly when \(R_0/\delta_-\) is bounded. Assumption 3 is satisfied by the smooth positive-support families under discussion. This is actual arbitrary-shape uniformity within the stated class. Lemma 4.5's proof controls the interior and exterior normal traces of a single layer, with the geometric quantities above kept explicit.

Operator normalization matters: their \(A'=I+K'-i\eta S\) uses twice the usual layer operators, so \(A'=2R_K\) for DGS07's \(R_K=\tfrac12I+D_K-iKS_K\). The resulting inverse bound for \(R_K\) has the corresponding factor two.

This provides a way to convert a **uniformly small constructed PDE or integral-equation residual** into an actual-solution estimate. It does not construct that residual, identify its Airy coefficients, or supply pointwise/high tangential derivative bounds for the current. Upgrading a residual to those norms also needs uniform boundary regularity estimates, with the derivative orders and powers of \(K\) recorded. Thus solver stability removes one uncertainty but does not close the family-current interface.

## 5. Parameter differentiability: what is available and what it does not imply

Kirsch 1993, Theorem 2.1, pp.83–87, and the remarks on p.88, gives the fixed-frequency shape derivative of the far field for sound-soft scattering in dimensions two and three. The derivative field is outgoing, solves the Helmholtz equation, and has boundary data

\[
U'[h]|_\Gamma=-(h\cdot\nu)q.                                     \tag{6}
\]

Its proof pulls the variational problem back to a fixed domain and differentiates the coefficients. The displayed proof is written in dimension three although the theorem includes two; no spherical formula from that proof is being reused as a planar identity. The result supports continuity/differentiability at each fixed frequency. It gives no large-\(K\) bound for a differentiated Airy remainder. For the force observable one also needs continuity of the pulled-back normal trace in an appropriate trace norm; that should be established by the pulled-back boundary problem or integral equation, not inferred solely from the far-field derivative statement.

The distinction is already visible before solving a differentiated PDE:

\[
\partial_p(q/K)=e^{iKd\cdot X_p}
\big(\partial_p V+iK\,d\cdot\partial_pX_p\,V\big).                  \tag{7}
\]

Likewise differentiation of an Airy term hits \(K^{1/3}Z_p\). Fixed glancing positions imply \(\partial_pZ_p=0\) at those zeros if a joint choice of \(Z_p\) exists, but they do not bound \(\partial_pR\). Derivatives in incidence direction or in frequency in ER09 do not substitute for these shape derivatives.

Hiptmair–Schwab–Spence, arXiv:2408.01194v2 (11 April 2025), gives an instructive, more quantitative comparison. Theorem 4.1/Corollary 4.2 uses bounded real \(C^1\) radial shapes and a complex neighborhood with \(K\|\operatorname{Im}r\|_{C^1}\le C\). Its main theorem is for a **transmission** problem. Remark 3.2 explicitly points to the exterior Dirichlet solver estimates and explains a possible analogous argument; it does not state the current Airy expansion. Even holomorphy on such a neighborhood would cost a factor of order \(K\) per Cauchy derivative. It cannot turn a mere \(O(K^{-1/3})\) C⁰ error into a vanishing C¹ error. The shrinking complex neighborhood does not say that real compact-family C⁰ estimates are impossible.

## 6. A sufficient actual-response interface for max

This is an **explicit target for a family proof**, not a claim that the cited fixed-body results already prove it. It asks only for what is enough for continuous finite-dimensional balancing; a full parameter-differentiated parametrix would be stronger.

Assume the geometry bounds of §1. Let \(s\) denote actual arclength on each curve, with all comparisons made using the bounded common pullbacks. Write

\[
V_{0,p}=2i(d\cdot\nu_p)\mathbf1_{\{d\cdot\nu_p<0\}}.
\]

Seek constants \(C,K_0\), independent of \(p\in P\), such that for all \(K\ge K_0\):

\[
\begin{aligned}
&\|V_{p,K}-V_{0,p}\|_{L^\infty(\Gamma_p)}\le CK^{-1/3},           &&\text{(U1)}\\
&\|V_{p,K}\|_{L^\infty}+\|\partial_sV_{p,K}\|_{L^\infty}
  +\|\partial_s^2V_{p,K}\|_{L^1}\le C,                           &&\text{(U2)}\\
&\|V_{p,K}-2i\,d\cdot\nu_p\|_{C_s^2(N_{f,p})}\le CK^{-1},       &&\text{(U3)}\\
&\|V_{p,K}\|_{L^\infty(N_{r,p})}\le CK^{-2}.                    &&\text{(U4)}
\end{aligned}                                                             \tag{8}
\]

Here \(N_{f,p}\) and \(N_{r,p}\) are common-size neighborhoods of the front minimum and rear maximum of \(d\cdot X_p\), lying strictly inside illumination and shadow respectively. Require also continuity in \(p\) of the actual observables at each fixed \(K\).

For each fixed body these estimates follow from the cited results. In particular, the \(K^{1/3}\) term in DGS07's second-derivative bound has integrable width \(K^{-1/3}\), giving (U2). The leading Airy term gives (U1); illuminated and shadow estimates give (U3)–(U4). The exact unproved upgrade is that the constants and neighborhoods in **all four** can be chosen for the family. Uniform joint local symbol bounds, uniform exterior correction, and the DGS07 matching mechanism would supply this upgrade.

Define the four real physical observables using the project's far-field convention:

\[
\begin{split}
c_K&=\frac{e^{i\pi/4}}{\sqrt{8\pi K}},\\
T_K(p)&=K^{-2}\int_{\Gamma_p}\nu_p|q_{p,K}|^2\,ds
       =\int_{\Gamma_p}\nu_p|V_{p,K}|^2\,ds\in\mathbb R^2,\\
B_K(p)&=F^K_{B_p}(-d)
       =-c_K\int_{\Gamma_p}e^{iKd\cdot x}q_{p,K}(x)\,ds\\
      &=-\frac{e^{i\pi/4}\sqrt K}{\sqrt{8\pi}}
               \int_{\Gamma_p}e^{2iKd\cdot X_p}V_{p,K}\,ds\in\mathbb C.
\end{split}                                                               \tag{9}
\]

The accepted statement `f6548348a72fbee7` was freshly retrieved to check this interface: \(T_K=-2M_K\), and equality of the two real force components and of the complex backscatter is exactly the complete zero-row condition. No vanishing outer trace is inferred.

Let \(f(p)=\min_{\Gamma_p}d\cdot x\), attained at \(x_f(p)\), and let \(\rho_f(p)=1/\kappa_p(x_f(p))\). Under (8), elementary integration and one-dimensional stationary phase give the following **conditional consequences**:

| Quantity | Uniform conclusion if (8) is proved | Why this is the relevant normalization |
|---|---|---|
| Complete current | \(\|q/K-e^{iKd\cdot X_p}V_{0,p}\|_\infty=O(K^{-1/3})\) | Keeps the changing physical phase; it is not convergence of \(q/K\) to a fixed function |
| Force | \(T_K(p)=4\int_{d\cdot\nu_p<0}\nu_p(d\cdot\nu_p)^2\,ds+O(K^{-1/3})\) | Both real force rows converge together |
| Complex backscatter | \(e^{-2iKf(p)}B_K(p)=-\sqrt{\rho_f(p)/2}+O(K^{-1})\) | Keeps amplitude and phase, with the precise two-dimensional far-field constant |

For the last line, the front phase \(2d\cdot X_p\) has arclength second derivative \(2\kappa_f\). The leading amplitude is \(-2i\). Their stationary-phase constants combined with (9) give the displayed negative real coefficient. (U3) gives an \(O(K^{-1})\) error after the \(\sqrt K\) prefactor. Away from the front and rear, two integrations by parts use (U2) and give \(O(K^{-3/2})\) after that prefactor. The rear contribution is \(O(K^{-3/2})\) by (U4). These are conditional transfer estimates, not a new verified response theorem or a proof of a balance Jacobian.

Dephasing the two obstacles **separately** must not change the equation \(B_{K,+}=B_{K,-}\). In a joint response map retain the two factors \(e^{2iKf_+}\) and \(e^{2iKf_-}\), or multiply their difference by one common nonzero phase. A front-support parameter varying by order \(K^{-1}\) can have an order-one phase effect; the limit must be formed in the corresponding scaled coordinates. No control design or nondegeneracy of that map is asserted here.

For completeness the entire pressure matrix is still obtained from the same current, not an additional approximation. Put \(W=e^{2\sigma a\cdot X_p}(a\cdot\nu_p)\), and let \(\mathcal P_{p,K}\) denote pressure divided by \(K^2\) on the reference body. Then

\[
\operatorname{tr}\mathcal P_{p,K}=\int W|V_{p,K}|^2ds,\qquad
\chi(\mathcal P_{p,K})=\int W e^{2iKd\cdot X_p}V_{p,K}^{2}ds.      \tag{10}
\]

On \(LB_p\), \(\mathcal P=P^k_{LB_p}(\sigma/L,a)/(k^2L)\). The smallest real-phase eigenvalue uses **both** quantities in (10). Estimates (8)–(9) alone do not give a uniform relative bound for growing \(\sigma\), a sign for that eigenvalue, or either creeping-path lower bound. Absolute errors can be amplified by the exponential weight. This audit supplies no replacement finite-\(S\) construction and no all-weight sign claim.

### C⁰ degree versus C¹ inversion

Suppose max constructs a continuous actual four-component residual \(\mathcal R_K\) on the closure of a fixed bounded parameter domain \(\mathcal O\), using the exact observables (9), with the physical phase scaling retained. If

\[
\sup_{\overline{\mathcal O}}|\mathcal R_K-\mathcal R_0|\longrightarrow0,
\quad 0\notin\mathcal R_0(\partial\mathcal O),
\quad\deg(\mathcal R_0,\mathcal O,0)\ne0,                          \tag{11}
\]

then for large \(K\) the actual map has a zero: the straight-line homotopy avoids zero on the boundary. No \(\partial_p\mathcal R_K\) estimate is required. The boundary gap and the limit degree must be established for the actual proposed controls, not borrowed from a different rotation/translation map. A nonsingular limiting zero can provide that degree after a suitable local restriction.

C⁰ control alone does not provide a unique root, a differentiable branch, or a Newton/implicit-function estimate for the finite-\(K\) map. Nor does fixed-body convergence imply the uniform convergence in (11). If C¹ inversion is chosen, the missing condition must be stated on the differentiated **dephased/phase-scaled residual**, including measure, normal, source, and phase derivatives. Existing incidence/frequency derivatives do not pay it.

Thus the smallest useful next source obligation is **(8) uniformly on the actual compact family, together with fixed-frequency continuity of all four observables**. A family-uniform Airy theorem is one way to prove it, but requiring unnecessary parameter derivatives at the outset would be stronger than degree existence needs.

## 7. Reading, retrieval, and scope ledger

Only public mathematical searches and project-local reads were used. No new actor, fact submission, mathematical computation, physical construction, or outward publication was performed. Downloading and extracting document text was document handling only. New downloads have their PDF and one text extraction in `literature/papers/`.

| Source / version | Reading actually completed this continuation | Local file / primary link; limitations |
|---|---|---|
| Fixed project problem/current guidance | Complete `PROBLEM.md`, complete current `GUIDANCE.md`; operator current launch/preferences also inspected | Project files. Historical operator material was not treated as current task authorization |
| max completed report 20261021T131659Z and new bridge task | Both complete, including old-family obstruction, repaired glancing geometry, remaining physical phase/shape issues and sibling boundaries | `worker_report/max/20261021T131659Z.md`; `tasks/max_glancing_source_bridge_20261021.md` |
| Native f6548348a72fbee7 | Complete accepted statement via pinned `fact_get`, without project argument | Used only to bind the four actual observables and normalizations. No new verification |
| ER06, MiS preprint 137/2006 | Source definition, simple-equation caveat, §2.2/Thm.2.1 and displayed remainder, pp.3–5; paper metadata | [PDF](../papers/ecevit-reitich-2006.pdf), [text](../papers/ecevit-reitich-2006.txt), copied from existing `workers/max/downloads/`; [institutional preprint record](https://www.mis.mpg.de/de/publications/preprint-repository/article/2006/issue-137). No multiple-scattering proof claimed read |
| ER09, Numer. Math. 114 (2009), 271–354 | Introductory source context; §2.1–§2.2 through Rem.2.1, including Definitions 2.1–2.2, Thm.2.1, Cor.2.1, source/invertibility conventions, pp.276–282 | [PDF](../papers/ecevit-reitich-2009.pdf), [text](../papers/ecevit-reitich-2009.txt); [DOI](https://doi.org/10.1007/s00211-009-0249-z). Remaining multiple-scattering sections searched for parameter terminology, not read as proof dependencies |
| DGS07, Numer. Math. 106 (2007), 471–510 | Source/CFIE definitions and parameterization, pp.474–476; Thm.5.1, Rem.5.2, complete Cor.5.3 extension proof, complete Thm.5.4 proof, pp.493–499; Thm.6.5 and Rem.6.6, pp.503–504 | [PDF](../papers/dominguez-graham-smyshlyaev-2007.pdf), [text](../papers/dominguez-graham-smyshlyaev-2007.txt); [DOI](https://doi.org/10.1007/s00211-007-0071-4). Numerical/coercivity sections not used as family estimates |
| Melrose–Taylor, *Boundary Problems for Wave Equations with Grazing and Gliding Rays*, author manuscript | Table of contents; §§3.6–3.7, relevant §§4.1–4.4; §5.1 reduction; §§6.1–6.2; complete Prop.7.1.9 proof and §§7.3–7.4 opening. Exact carrying passages tabulated in §3 above | [PDF](../papers/melrose-taylor-grazing-gliding-author.pdf), [text](../papers/melrose-taylor-grazing-gliding-author.txt); [author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf). Downloaded this continuation. No claim to have read all 241 pages |
| Melrose–Taylor 1985, *Near peak scattering and the corrected Kirchhoff approximation for a convex obstacle*, Adv. Math. 55, 242–315 | Publisher metadata/abstract and the exact quotations of its results in ER09/DGS07; original full paper **not obtained** | [Publisher](https://www.sciencedirect.com/science/article/pii/0001870885900933), [DOI](https://doi.org/10.1016/0001-8708(85)90093-3). Publisher PDF endpoint failed; author publication list did not provide that PDF. Do not label original Thm.9.27's full proof directly read |
| Ivanovici–Lascar–Lebeau–Planchon, arXiv:1605.08800v3, 7 Apr 2023; Annals of PDE 9 (2023) | Introductory uniformity scope; Definition 2.1, Thm.2.1, Rems.2.2–2.3; Prop.2.4 and construction through its oscillatory-integral setup; full Lemma3.2 proof; Appendix §6.2, including (6.7)–(6.29), Props.6.5 and subsequent formal recursion remarks; opening Lemma6.9 | [PDF](../papers/1605.08800v3.pdf), [text](../papers/1605.08800v3.txt); [arXiv v3](https://arxiv.org/abs/1605.08800v3). Downloaded this continuation. No full dispersion/Strichartz proof reading claimed |
| Chandler-Wilde–Monk 2008, published SIAM version | Introductory statements; Assumption1 and complete Lemma3.5 proof; Assumption2 and Cor.3.9; Assumption3, Thm.4.3, Cor.4.4 and complete Lemma4.5 proof | [PDF](../papers/chandler-wilde-monk-2008.pdf), [text](../papers/chandler-wilde-monk-2008.txt); [author-hosted published PDF](https://www.personal.reading.ac.uk/~sms03snc/CWMonkSIMA2008.pdf), [DOI](https://doi.org/10.1137/060662575). Downloaded this continuation. `personal.rdg.ac.uk` failed hostname TLS verification; the `personal.reading.ac.uk` URL succeeded without disabling validation |
| Kirsch 1993, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9, 81–96 | §§1–2 through the remarks after Thm.2.1, pp.81–88, including full displayed pullback proof. Subsequent algorithm not used | [PDF](../papers/kirsch-1993-domain-derivative.pdf), [text](../papers/kirsch-1993-domain-derivative.txt); [DOI](https://doi.org/10.1088/0266-5611/9/1/005). Existing project source |
| Hiptmair–Schwab–Spence, arXiv:2408.01194v2, 11 Apr 2025 | Model/abstract and frequency-sensitive holomorphy discussion screened; Thm.3.1, Rem.3.2, Thm.4.1, Cor.4.2 and derivative/coefficient dependence in Lemmas4.4–4.5 inspected. No full theorem proof or sound-soft variant claimed established | [PDF](../papers/2408.01194v2.pdf), [text](../papers/2408.01194v2.txt); [arXiv v2](https://arxiv.org/abs/2408.01194v2). Downloaded this continuation; current arXiv version checked |
| Other screened files | `spence-kamotski-smyshlyaev-2015-coercivity`: title/abstract/intro only; `1402.2888v2`: title/abstract identified as harmonic-ratio paper, irrelevant to this question | Not used as mathematical evidence. No W7 harmonic-lift audit undertaken |
| Prior sibling/history reports | User-supplied scope retained; existing literature ledgers used only for source metadata. No new re-audit of C093–C095, source-curve ends, W7, or the two-creeping-path constants | M finite-order/projection counterpressure and C010 distinction remain shared context, not an impossibility proof. No sibling task duplicated |

Search ledger: pinned `gm_search` first found the earlier fixed-reference avoidance of shape uniformity and max's current shape-control plan. A theorem search for smooth shape-dependent glancing parametrices returned unrelated statements, not a carrying theorem. Public searches varied “Melrose Taylor near peak”, “glancing parametrix smoothly parameters”, “strictly convex shape uniform”, “Kirchhoff approximation shape uniform”, “high frequency shape derivatives”, “frequency-explicit shape holomorphy”, and the explicit star-shaped stability title. The primary downloads above, not search snippets, support the audit. Targeted ER/DGS correction searches produced no relevant corrigendum in the returned results; this is not a comprehensive bibliographic nonexistence claim.

The useful handoff is therefore exact: **pay uniform (8) for the actual chosen family, then use all four components of (9) in the phase-scaled continuous response map.** Shape C¹ estimates can be postponed if the construction uses degree. Neither the missing uniformity nor the eventual degree/Jacobian or growing-weight pressure sign has been silently supplied here.

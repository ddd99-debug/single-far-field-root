# Author self-audit of the complete round04 candidate

Stage 20261014T075449Z; original worker stage11r2n.
**AUTHOR_UNVERIFIED.** This is an author audit, not an independent
reconstruction, native verifier verdict, or acceptance. No fact_submit
is authorized or made.

## Mathematical checks and their limits

| Issue | Check made in the complete proof | Outcome at the candidate's scope |
|---|---|---|
| Original physical data | Fixed unit \(p=e^{ikd\cdot x}\), arbitrary fixed \(k,d\), complete original own fluids, strictly nested original walls. | No parameter search, extra illumination, new density, analytic-wall restriction, or material PDE continuation. |
| Source definition | §1 constructs \(T_a,P_a,e_a,\psi_a\) from the whole \(\mathcal E\), proves the \(L^\infty\) projection bound, uniqueness, \(F_a(\mathcal E)=0\), and \(F_a(p)=\delta_a^2\). | The source remains exactly \(f_a=a\psi_a\). |
| Strict positive gap | The phase is made smooth only on a genuine conormal-phase coordinate box by averaging. Unit modulus gives one plane; the complete compact wall identifies it with the original plane; the original outgoing field then contradicts a constant demodulated phase. | No global phase branch, unproved phase representative regularity, or substitute source is used. |
| Source domain | Positivity of \(L\widetilde\rho\) yields a uniform \(H^1\to L^2(\nu)\) trace. The literal \(F_a\) is bounded on all \(H^1(\Omega)\). | Weak conormals are determined by that entire functional, not by an arbitrary extension of its \(H^1_0\) restriction. |
| Entire source support | The ball bound is at all centers. Source approximation cuts off only near the inner wall and converges both in \(L^1\) and ambient \(H^{-1}\). | No nodal or wall contribution is discarded. |
| Actual potential regularity | The source variation bound \(Cs^2\) gives a dyadic \(h(1+|\log h|)\) potential difference estimate. The inner Dirichlet correction is homogeneous on compact fluid sets. | Continuous response on the entire outer wall, including \(r=0\); no global \(C^1\) conclusion. |
| Green normalization | \(L\Phi_k=-\delta\). The material normals give \(Q(v,w)-F(w)=\langle r_v,w_+\rangle-\langle q_v,w_-\rangle\). | Both weak conormals and the outgoing DtN work remain. |
| Full spectrum | §4 constructs the reduced inverse using every \(\lambda_j\ne k^2\), then retains the entire resonant component and actual nonzero outer lift. | Negative denominators below \(k^2\) are retained with their signs. |
| Regulator extension | \(\rho_\varepsilon=\sqrt{\rho^2+\varepsilon^2}\) is positive on the shell, equals \(\varepsilon\) and has derivative zero at both walls. | It is never zero extended. The optional ambient extension is constant \(\varepsilon\) outside. |
| Coefficient | \(H_\varepsilon(t)=t\arctan(t/\varepsilon)/2\), with \(H''_\varepsilon=\varepsilon^3/(t^2+\varepsilon^2)^2\). Independent one-sided/two-sided normal integrals agree. | Wall coefficient \(\pi/4\); sheet coefficient \(\pi/2\) times \(|a_{\mathcal R}|\). |
| Critical-stratum chain rule | \(H_\varepsilon(|U|)\) is smooth in \(|U|^2\) at every zero, with value and first derivative zero at the walls. Its global Laplacian has no positive-regulator wall delta. | The accepted amplitude classification, not a regular-node-only computation, determines the complete limit. |
| Closed-shell limit | Positive measures have common compact support; a cutoff proves mass convergence, then smooth approximation gives continuous-test convergence. | No post-limit restriction to the open shell deletes the wall masses. |
| Every fixed \(H^1\) test | §6 proves a uniform \(H^1\) form bound from the primitive and uses weighted Cauchy–Schwarz on approximants. | Smooth-test weak convergence is not used as an unsupported rough-test limit. |
| Boundary form sign | Expansion of \(\mathscr E_\varepsilon\) gives a **minus** boundary term \(-\int|w|^2\partial_n\rho_\varepsilon/\rho_\varepsilon\). Both terms vanish because \(U=0\), regardless of the trace of \(w\). | Exact identity \(\mathscr E_\varepsilon-\mathscr P_\varepsilon=Q\) holds for all \(H^1\) functions. |
| Positive-regulator minimizer | The actual field cannot have constant phase on a fluid ball. Thus the \(\mu\)-form is positive on every nonzero \(z\in\mathcal E\), uniformly for \(0<\varepsilon\le1\). | Strictly convex finite-dimensional minimization has one solution for every \(\varepsilon>0\), even when the limiting nodal Gram matrix is singular. |
| Arbitrary-\(H^1\) extension | The competitor and energy triangle bounds give \(\|z_\varepsilon\|_{H^1}=O(\varepsilon^{-1/2})\); \(Q(z_\varepsilon)=0\) then gives \(\varepsilon Q(w+z_\varepsilon)=O(\sqrt\varepsilon)\). | MAIN14's extension is checked directly. No source-orthogonality assumption on \(w\) is needed. |
| Unbounded invisible modes | A mode with zero nodal trace vanishes pointwise on each regular patch and on the walls. Its local \(m_\varepsilon\) norm squared is \(O(\varepsilon^2\|\kappa\|^2)\). | For minimizing \(\kappa_\varepsilon=O(\varepsilon^{-1/2})\), that local cost is \(O(\varepsilon)\), even if its coefficients diverge. |
| Minimum versus limit | Finite regular patches control the visible quotient; all remaining cost is nonnegative. Subsequence compactness gives the lower bound, finite-Radon-measure exhaustion gives the full trace, and a fixed trace minimizer gives the upper bound. | No unjustified interchange of a fixed-vector limit and a minimum. |
| Degeneracies | The full real Gram matrix, its whole kernel and pseudoinverse, \(b\in\operatorname{Ran}G\), empty \(\mathcal R\), \(G=0\), repeated eigenspaces, and zero distance are handled explicitly. | \(G=0\) need not mean \(c_{\mathcal R}=0\); the proof retains that distinction. |
| Entire outer wall | The response is continuous and the nonzero set of \(r\) is dense. | \(B_a=0\) implies the entire trace is zero without an area-zero assumption on \(\{r=0\}\). |
| Exact consumer | Optimized small-o energy is equivalent to **both** outer nonradiation and the nodal trace lying in the whole resonant trace image. | Outer trace zero alone does not remove the nodal distance. Neither condition is asserted for the canonical source. |
| Logarithmic collar test | Real smooth collar controls keep an arbitrary outer trace while their full \(N_\rho\) seminorm tends to zero. The current/source functional has a fixed exact boundary value. | Its continuity is equivalent to nonradiation. Small control norms do not prove that continuity. |
| Inner return | Zero extension gives \(L\widetilde v_a=-f_a+q_{v_a}\delta_{\Gamma_-}\), and FF4 gives \(\mathcal A_a(d)=\delta_a^2-\langle q_{v_a},p\rangle\). | Positive inner return is conditional on nonradiation; its opposite estimate is still unpaid. |
| Shell shifts | \(L(1_\Omega z)=q_z\delta_{\Gamma_-}-r_z\delta_{\Gamma_+}\). | A resonant comparison is not substituted for the same actual physical response. |

The source-free Helmholtz form remains indefinite. The two regulated
positive forms have the same leading trace cost, so their difference
does not supply the missing small-o estimate. A zero leading coefficient
would still not imply finite unregularized quotient energy.

No unresolved internal error was found in this author audit at the
stated necessary-cost scope. That is an author assessment only. The
candidate has not passed the native verifier and is not a graph fact.

## Version history and corrections preserved

FIRST_FORMULA.md was saved early, before the whole proof. It already
contains the primitive coefficient, uniform-form plan with actual
bounds, the arbitrary-\(H^1\) cross-term estimate, and the invisible-mode
scaling. It was not just a task outline.

The initial complete statement was preserved as STATEMENT_v01.md before
clarifying its closed-shell wording. An accidental sentence that could
be read as restricting the limit to the open shell was replaced by the
explicit instruction never to do that. This was a wording correction;
the measure proof already retained both wall masses.

The first proof portion is preserved as PROOF_PARTIAL_v00.md. The first
full generated proof text is PROOF_v01.md; PROOF_v01_exact.md additionally
preserves the actual then-current file bytes, including one extra final
line feed. Both are retained rather than silently normalized.

Before the final freeze, the statement explicitly defined \(q_z,r_z\)
and both wall traces. The outgoing Green kernel was renamed
\(\mathcal G_-\) throughout to avoid collision with the own-fluid set
\(G_-\), and its \(L_x\mathcal G_-=-\delta_y\) normalization was made
explicit. There was no change of mathematics or source. The final
statement/proof snapshots and combined publication body are identified
in VERSION_MANIFEST.json and VERSION_MANIFEST.md.

No prior round file or accepted graph file was edited. Exact-copy
comparisons and checksums are document validation, not mathematical
verification.

## Scope of earlier review and the next review

Sub47's full MAIN08–11 audit found no gap at that narrower scope, but
was partly proof-exposed before its reconstruction freeze. It was not
blind and is not a native acceptance. It did not check the later
arbitrary-\(H^1\) extension, source modulus, or this integrated proof.
This round's full author exposure is intentional and disclosed.

The exact whole statement/proof should be the unit of any later native
review. Main retains that decision after the actual terminal
checker/queue and actor-slot checks. This author preparation makes zero
native fact_submit calls and does not start an automatic further round.

The useful mathematical object is a complete sharp source/domain and
all-resonance optimization interface. The general N, X, CB, and SC
targets remain independently OPEN. Progress toward N exclusion still
needs a genuinely independent estimate for this same original source.


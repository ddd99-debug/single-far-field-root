# B06 source and dependency audit

Advice only, same activation 20261014T075449Z. This audit concerns the complete v02 B06 source theorem. It neither audits the whole CB fact graph nor imports a strict-nesting result.

## Object identity and actual reading

| Object under authors/B/round06 | Bytes | SHA-256 | Reading |
|---|---:|---|---|
| STATEMENT.md | 13048 | 9b8f6f47d04173003d7821c6958837cca4ae78059a698990321dc06237def1bb | Entire, before reconstruction freeze; reread as WHOLE |
| PROOF.md | 44019 | 03ee277684c700945fe93571d966162fb7c184afd26fac78c30871c69a758a02 | Entire lines 1–300, 301–640, 641–949, after freeze |
| WHOLE.md | 57067 | 0d21fb101d4e330eef644a8afad9943ba172ade3e3d2b0b1057f3deb206d6fea | Entire lines 1–397, 398–800, 801–1246, after freeze |
| SOURCE_READINGS.md | 5501 | 57ec0ac4fdf8dee9526abbb2c687f9096e41cd0466abf0389f2fd69aa7964049 | Entire, after freeze |
| FAILED_TESTS.md | 3127 | b58e539c4236b76655ccf3e22434cc5179e16a1bf6b0163cf6dfc9fd5a4d8e46 | Entire, after freeze |
| SOURCE_COMPARISON.md | 8617 | 495b3c90de3b870a8b0cb1c9e76e030cfd027bea3fc9d42b399a30a0d6354a56 | Entire, after freeze |

A direct byte comparison returned equality between WHOLE.md and the exact concatenation STATEMENT.md + PROOF.md. The whole hash is the one specified in the assignment. No old version, author summary, or selected excerpt substitutes for the final whole proof.

## Native retrieval exception and authenticated fallback

Before reconstruction, one fact_search for the six IDs returned “Error executing tool fact_search.” One exact fact_get for d7d67e80115d22f9 with with_proof=true returned “Error executing tool fact_get.” Neither was retried. No service, model, account or API configuration was changed.

The authorized fallback was used:

- baseline/ENTRY_FACT_BINDINGS.json and baseline/native/{edce6d1507222d53,e134fee5ad2d6fa8,2c98210dc59fde04,352e15c5acb74e86}.json;
- control/MAIN_FACT_BINDING_D7D67.json and control/MAIN_NATIVE_GET_D7D67.json;
- control/MAIN_FACT_BINDING_13151E.json, its SOURCE_PACKAGING correction, and control/MAIN_NATIVE_GET_13151E.json;
- the six actual fact_graph/facts/<ID>.md files.

Each graph hash was freshly measured and matched its binding. Each stored native statement/proof was decoded and hashed; the hashes matched the recorded accepted payloads. For the two current-stage inputs, the record's documented restoration of one final LF was respected. No text or heading in the graph was edited. The bindings report accepted/correct/nonempty-ID/no-write-error; I have not represented these cached native reads as successful fresh calls from this checker.

| Accepted input | Actual graph SHA-256 | Carrying proof read and exact use |
|---|---|---|
| d7d67e80115d22f9 | 2af7a3eb3d392a76bf3046a21e6aacedb192b403b13a0ce6462cb8e584edfded | Statement; §§1–5, including 1.1, 3.1; Appendix A. Regular-C endpoint Wronskian, n≥6, flat lower state, complete conormal conversion and accumulating-component argument. G1 is the one mismatch between its interval hypothesis and B06's literal wording. |
| 13151e527ea18cb0 | c1e1937641bb6cc3ae28275eb928aac2049e872db79dc032bc3d7ee3300c691e | §§2–6. Full zero-arc operator, odd response, both fifth-order wall loads, all-degree projection including the C0 mode, and collected Ln. No separate indicial or whole-loop exclusion is imported. |
| 352e15c5acb74e86 | 7c1e2bf1dc5e14fc5bffd9c98a3f58e79b5a8970510a7c2923ebf0c5a9cf214e | §§1–4 and §6. Exact gauge, complete undivided raw row, every wall shift and successor, all-degree recurrence, flat-tau/flat-delta implication. No finite-order singular inverse or divided residue classification is applied to the flat endpoint. |
| e134fee5ad2d6fa8 | a197d9f702c8b3fd7c5886f801aa7c6ba7aab93f4d089d6cbfcce64b8b48ec05 | Statement; §§1–5 and source appendix. Exposed common jets, first undivided row, delta=0 on a zero-twist arc, actual phase finite order. Statement and §4 were additionally checked after freeze. No nowhere-zero-twist conclusion is transferred to the endpoint. |
| 2c98210dc59fde04 | 60ab6762456a3b3a2242c3d5804d74dcaa866a502fbd3d5e8759244601886bf3 | Statement; §§1–3, §7. Actual two real phases and full boundary finite order, complete conormal jets, common exposed-quadrant entrance. Statement was additionally displayed after freeze. Whole-field finite order is not applied to a selected lower coefficient. |
| edce6d1507222d53 | ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c | One-obstacle statement and proof §§0,2. Source sign, FF4 centering, separate whole own-exterior representations, and distributional zero extension. Its special collar consumer is not used. |

The initial concatenated display of three long accepted files was truncated and is not counted as complete reading. Required carrying sections were separately displayed. The unrelated portions of those large facts are not asserted to have been audited in full. The task's total of 40 accepted facts is not a claim that this checker revalidated all 40.

## Physical hypotheses and coordinate matching

The statement fixes arbitrary k>0 and d before selecting the obstacles, and the plane coefficient remains one. Each field solves the equation in its entire original own exterior and vanishes on its complete wall. Material, wall and own-exterior connectedness are retained as specified. The stronger connectedness assumptions in B06 satisfy the weaker one-obstacle source assumptions. No geometry is replaced, no resonance is removed and no further physical incidence is queried.

For e134 the old transverse coordinates are (u,v)=(Y,X), the old twist is −tau, and the old cubic mismatch is 6(b+f). For even n, Im(u+iv)^n=−(−1)^(n/2)Hn. Its leading row therefore becomes exactly tau A′+[tau′/2+(n+1)delta]A=0. The full raw-row and zero-arc inputs already use B06's coordinates, gauge and Taylor-factorial convention.

The positive common quadrant lies in E; smooth own-fluid limits provide the same edge jets. The formal extensions used to name those jets are not asserted to solve Helmholtz in material. Zero extensions carry their actual surface sources. Hidden-fluid differences remain in w. No N theorem, especially ddd197 or a strict-shell interior identity, was used.

The actual-world rank-two endpoint entrance needs G1's regular-interval clarification. This qualification cannot be supplied by an unrelated accepted theorem or by treating source-memory labels as facts.

## Standard analytic inputs: precise source, statement and applicability

**Inherited outgoing/source facts.** I reopened [Chandler-Wilde, Graham, Langdon and Spence (2012), original Bath PDF](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The researchportal URL failed; this original-host alternative succeeded. Lemmas 2.5–2.7, pp.105–106, concern outgoing Helmholtz fields outside bounded obstacles, smooth far fields, flux and Rellich uniqueness. Theorem 2.10, p.106, gives the exterior Dirichlet solution for H^{1/2} data on a bounded Lipschitz material with connected Lipschitz exterior; existence is supplied by Theorem 2.27 and Corollary 2.28(i), pp.126–127. Theorems 2.20–2.21, pp.116–117, give interior S∂νu−Du and exterior Du−S∂νu representations, with the material-outward normal. These original statements and the carrying representation proof were checked. B06 uses smooth compact walls and their actual fields, so the hypotheses hold separately for each obstacle. Its FF4 far field is 4π times the paper's three-dimensional normalization. No interior trace inverse is needed. The accepted edce proof also supplies direct continuation and zero-far-field arguments, independently of a citation-only application to the potentially nonsmooth boundary of E.

**Inherited smoothness and continuation.** I reopened [Hunter, Notes on Partial Differential Equations, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). Theorem 2.10 and Corollary 2.11, pp.24–25, give harmonic analyticity and connected-domain uniqueness from a common full jet. The lift exp(ks)u converts a real Helmholtz solution into a harmonic one within its own fluid. Theorems 4.30–4.31, pp.115–116, give H² and H^{r+2} regularity for an existing H0¹ solution of a uniformly elliptic divergence-form equation on a bounded C²/C^{r+2} domain, with C¹/C^{r+1} coefficients and L²/H^r forcing; the estimate retains the L² solution norm. The original statements and boundary argument were checked. A cutoff on the truncated own exterior, followed by bootstrapping with a=Id, meets these assumptions. This is regularity at arbitrary frequency, not a nonresonant existence argument. B06 already assumes smooth actual fields; these sources also support its accepted predecessors. No conclusion concerns analytic continuation through a smooth material wall.

The complete finite-boundary-order input is not silently attributed to either source above. It is proved internally in accepted 2c98210dc59fde04 §2 (harmonic lift, weighted frequency, shifted centers and finite power bound), and that entire carrying proof was read. It applies to each nonzero whole physical real phase, not to every coefficient in the tower.

## Elementary inputs used in B06 itself

These are directly checked mechanisms, not unnamed imported PDE estimates.

| Input | Precise assertion and hypotheses | Original carrying location and check |
|---|---|---|
| Finite harmonic decomposition | A homogeneous two-variable polynomial is a unique sum of radial powers times harmonic Cℓ,Hℓ; H0 is omitted. Δ(R2^{q+1}Hℓ)=4(q+1)(ℓ+q+1)R2^qHℓ, and likewise Cℓ. | d7d67 Appendix A.2 and B06 (2.2)–(2.5); derive from z^p conjugate(z)^{r−p} and differentiate. All denominators are positive integers. |
| Regular linear ODE | Continuous coefficients on a compact interval give a unique invertible fundamental matrix; smooth coefficients give smooth solutions and variation of constants. Bounds depend on that fixed coefficient interval. | d7d67 Appendix A.3 gives the convergent iterated-integral proof. B06 (4.4a) divides only by c2≠0 on a fixed neighborhood. It supplies no bound at a singular tau inverse. |
| Adjoint concomitant | For P=Σ p_r ∂t^r, lambda Pu−uP*lambda is the derivative of the full finite integration-by-parts sum. | B06 (3.1); differentiated directly. No lower derivative is absent. |
| Smooth Taylor estimates | Fixed finite smooth jets give uniform remainders on compact rescaled charts; coefficients flat at 0 beat every fixed polynomial R^-M loss. | B06 §§1,4,8 and (A2); d7d67 Appendix A.4. The cutoff is constant near the origin, so its radial form and divided rescaling cause no nonsmooth coefficient there. No series convergence is asserted. |
| Zero extension and distributions | A smooth Dirichlet field extended by zero has no value jump, L U0=qδΓ and Hessian interface qν⊗ν. Differentiating a source is distributional differentiation with its full test adjoint. | edce §2 and B06 §6. Checked by integration by parts with fluid outward normal −ν. All multiplications of distributions are by smooth functions; there is no product of two interface distributions. |
| Compact convolution | For compactly supported w, Φk*Lw=LΦk*w=−w. | B06 (9.1), using explicit LΦk=−δ. Applied to each real phase and to χRw; no material PDE is inferred. |
| Fubini and sphere integrals | Finite compact source measures and bounded sphere kernels allow interchange. ∫e^{ikω·z}=4π sinc(k|z|); second/fourth moments have the rotationally invariant delta-tensor coefficients. | B06 §7 and Appendix A. Computed by one-dimensional polar integration, traces and symmetry. All same-wall and cross-wall terms remain. |
| Projection/Gram inequality | Orthogonal projection subtracts a positive semidefinite Gram remainder; for two vectors its exterior-product norm cannot increase. | B06 (7.6)–(7.7); checked with the exact orthogonal g0,g1 norms. No coercive inverse or unproved observability theorem is inserted. |
| Singular-value bounds | det G=(smax smin)² for this real two-column map; upper norms, a nonzero projected leading column, and the determinant lower bound give both scales. | B06 §8; the null-A(0) phase includes all successor terms. |
| Spherical harmonic orthogonality | The displayed quadratic (T·ω)(v·ω) is trace-free because T·v=0, and is orthogonal to constants and linear functions. | B06 (A3), (S11)–(S13); direct second/fourth sphere moments suffice, including its norm 8π/15. |

No new external black-box theorem is needed for the B06 algebra. The finite coefficient prescription (A2) is complete: all coefficients capable of contributing at the target orders are obtained from q^[n+3], the exact wall maps, exact area and exact cutoff. Formula (A4) then evaluates the entire free-successor column, rather than hiding it inside the prescription.

## Non-predecessors and limits of this audit

B04's old moment calculation is reconstructed in B06 (1.1)–(1.4), (4.9)–(4.10); neither B04 nor A04 is used as an accepted input. The independent reconstruction obtained the same moments without opening those author sources. The full current and annular terms are likewise calculated internally. Historical claims of source positivity or whole-field doubling are not invoked to supply a reverse estimate.

No broad literature novelty search was performed or required for this bounded source check. This is not a novelty certificate, native verdict, new fact, or permission for an author call. The sole statement-level qualification found is G1; the absent general endpoint exclusion is explicitly outside the scoped theorem.

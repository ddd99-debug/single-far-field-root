# Verification result

Run: 20260908T183654Z_07c655258969

RH_MODE = AUDIT_RH

Terminal verdict: PROVED

This verdict concerns only the seven supplied conclusions of **Finite analytic closed-zero-surface catalog and exact pair consequences**. It is an independent mathematical proof audit, not a numerical or formal certificate. The original physical uniqueness problem remains unresolved.

## Frozen input and audit boundary

The input is the existing [prompt.md](prompt.md), containing the complete user-supplied Statement and Proof. It was not edited. Hypotheses include k>0, d in S^2, the exact coefficient-one incident plane wave, bounded open obstacles with compact one-sided C-infinity boundary, and connected individual exteriors. Neither obstacle nor boundary connectedness is assumed. The conditional crossing statement retains its additional full-neighborhood Helmholtz-extension hypothesis.

Allowed history: current user packet, current verification instructions/skills, bounded independent subaudit packets, and mathematical primary sources. No earlier verdict, companion countertest, external project state, or author-side formal build was a mathematical premise. Both independent helpers were explicitly requested as gpt-6-astra with ultra reasoning. No runtime installation, model downgrade, other-workspace modification, branch action, publication, canonical-state edit, or Goal-status action was performed.

## Sequential checks

### Section 1: hypotheses and theorem scope

Critical errors: none. Gaps: none.

- Smooth boundary regularity gives local C-infinity up to boundary; constant-coefficient elliptic analyticity gives real analyticity in the open exterior.
- Outgoing three-dimensional scattering gives uniform O(1/r); hence the prescribed R exists.
- |U_D| >= 1-|u_D^s| > 1/2 for |x|>=R, so any catalog surface is contained in B_R.
- Seven conclusions are local/catalog/pair consequences only; the original inverse uniqueness problem and companion countertest are outside the acceptance scope.

### Section 2: analytic regularity, including critical points

Critical errors: none. Gaps: none.

- F=(Re U_D)^2+(Im U_D)^2 is a real analytic scalar function on each relatively compact exterior ball.
- If F vanished identically on a ball, both real and imaginary parts would vanish there. Continuation on connected G_D and |U_D|>1/2 at infinity exclude this.
- The zero set of a nonzero analytic function on a connected three-dimensional ball has real dimension at most two. Containment of the embedded smooth two-dimensional patch gives dimension at least two and hence exactly two.
- An analytic zero set, restricted to a ball, is semianalytic and locally subanalytic. The surface chart is a C-infinity submanifold without manifold boundary.
- Lebl Theorem 2.1, read in the original arXiv v3 HTML and PDF (printed p.4), has precisely these hypotheses and does not require nonsingularity of the containing analytic set, nonzero gradients, or CR/Levi-flat structure.
- Application to every chart gives ambient real analyticity of the whole surface. The vanishing gradient of |U_D|^2 at all zeros is acknowledged and does not invalidate the analytic-set argument.

### Section 3: separation, collar and connectedness of the promoted exterior (3.1)-(3.2)

Critical errors: none. Gaps: none.

- The smooth separation theorem applies to a connected compact embedded boundaryless hypersurface in R^3, with no sphere or genus-zero restriction; it gives exactly two connected complementary sides and a global outward normal.
- Compact Sigma disjoint from closed D-bar has positive distance from it. Compact smooth embeddedness supplies an injective two-sided normal collar; shrinking its radius makes both half-collars disjoint from D-bar.
- Finite union closure gives G_{D union B}=G_D intersect (R^3 minus B-bar).
- An open connected subset of R^3 is path connected. A G_D path from any exterior x to fixed inner-collar w must first meet Sigma. The entire prefix before first contact stays on the unbounded side.
- Continuity at first contact puts a point of this prefix in the outer collar. The prefix lies in G_H. Since Sigma is connected, its outer half-collar is connected and path connected, so all x are in one component of G_H.
- This argument uses no pairwise-intersection connectedness assumption and no transverse crossing regularity.

### Section 3: complete boundary, strict enlargement, field promotion and injectivity (3.3)-(3.4)

Critical errors: none. Gaps: none.

- Sigma and boundary D are positively separated. Local membership in D union B shows boundary H=Sigma union (boundary D minus B-bar); boundary D inside B becomes interior to H.
- Each connected component of boundary D, being disjoint from Sigma, stays on one side. A compact smooth manifold has finitely many components, since connected coordinate neighborhoods give a finite subcover.
- The resulting finite union of separated original components and Sigma has compact one-sided C-infinity boundary. H is open.
- The inner collar supplies an open subset of H outside D-bar, so D is strictly enlarged. The exterior lower bound puts Sigma in B_R. Its bounded side cannot contain any point outside B_R: outside the closed ball is connected to infinity, and openness excludes a point of the bounding sphere in the bounded side.
- Restriction of U_D to G_H solves the same Helmholtz equation, keeps incident coefficient exactly one and outgoing scattered part, and vanishes on every retained original component and on Sigma.
- Boundary regularity holds separately near retained D components and interior analytic Sigma. Exterior Dirichlet uniqueness for real k>0, radiating scattered fields and connected exterior applies even if H is disconnected.
- Equality outside B_R gives exact equality of full complex far fields. Intersecting the explicit complete boundary with G_D recovers exactly Sigma, proving injectivity.

### Section 4: nontrivial real field and rough nodal-domain cutoff (4.1)-(4.3)

Critical errors: none. Gaps: none.

- Along x=t e with e perpendicular d and t large, the incident real part is exactly 1 and the scattered real part tends to zero; thus v is not identically zero.
- A component O of {v nonzero} is open, has a constant sign, and its closure is a compact subset of the closed ball. The boundary trace and continuity ensure the zero extension of v vanishes on every boundary point of O, including points on boundary D.
- In smooth one-sided coordinates the identity v=t a follows from integrating the normal-coordinate derivative. Extending a smoothly and replacing t by t_+ gives the asserted locally Lipschitz zero extension. Compactness supplies bounded values and gradients near closure O.
- For positive v, the closure of {x in O:v(x)>epsilon} is contained in {x in closure O:v(x)>=epsilon}, which is compact and avoids boundary O. Hence the support of w_epsilon is compactly contained in O.
- Positive-part truncation and zero boundary values give a Lipschitz w_epsilon with weak gradient 1_{O intersect {v>epsilon}} grad v. Compactly supported mollification gives H1 approximation by smooth tests in O, with no regularity of boundary O.
- Bounded v and gradient on the compact region justify dominated convergence in both L2 terms as epsilon decreases to zero. This proves H0^1(O), H0^1(Q) after zero extension, and the gradient identity. Negative v is handled by -v and multiplying back by -1.

### Section 4: exact energy, orthogonality, Parseval and J<=M (4.4)-(4.7)

Critical errors: none. Gaps: none.

- Weak testing is performed inside O with the compactly supported approximants, so no integration over a possibly irregular nodal boundary is used. The gradient and function limits give exact energy equality.
- Each nodal restriction is nonzero in L2. Distinct domains have disjoint supports for values and for the proved weak gradients, so both cross inner products are zero.
- The one-dimensional sine squared norm is L on (-L,L); therefore the product normalization is L^(-3/2). The listed eigenvalues and multiplicity indexed by N_+^3 are exact.
- The complete sine basis and H0^1 Parseval energy formula follow by odd extension and density; Q strictly contains the support because L>R.
- M is finite. A span of M+1 nonzero orthogonal restrictions has dimension M+1 and every vector has energy k^2 times its norm squared.
- Annihilating all M coefficients with eigenvalue <=k^2 leaves a nonzero vector supported only on eigenvalues strictly >k^2, contradicting the exact energy identity. Selecting M+1 members also rules out infinitely many localized domains.
- No halving, complex-mode count, or unproved eigenfunction regularity of a nodal boundary is used.

### Section 5: dichotomy and nonempty nodal selection (5.1)-(5.2)

Critical errors: none. Gaps: none.

- Nodal domains are open and path connected. Since Sigma is contained in {v=0}, each nodal domain lies on a single side of Sigma.
- A domain excluded from E_Sigma lies in the bounded side, hence is one of the J localized domains. There are no nonlocalized excluded domains.
- The inner collar is a nonempty open subset of G_D inside the bounded side. Analytic nontriviality of v ensures it contains a point of some nodal domain, so the excluded subset I(Sigma) is nonempty.
- With all nonexcluded real nodal domains included, A_{I(Sigma)} equals E_Sigma intersect {v nonzero} exactly. Empty interior of the analytic zero set makes this union dense in E_Sigma.

### Section 5: relative reconstruction and finite catalog (5.3)

Critical errors: none. Gaps: none.

- The only boundary of E_Sigma relative to G_D is Sigma. Every relative neighborhood of a point of Sigma meets its inner open side, which is disjoint from the relative closure of E_Sigma.
- Thus no boundary point enters int_{G_D}(closure_{G_D} E_Sigma), and E_Sigma is regular open in G_D.
- Density and containment give equality of relative closures of A_{I(Sigma)} and E_Sigma. Taking relative interiors recovers E_Sigma and then its relative boundary Sigma.
- Consequently distinct surfaces cannot have the same excluded subset, even if they intersect or are nested.
- The injection is into the nonempty subsets of J fixed localized domains. The exact bound is 2^J-1 <= 2^M-1. If J=0, no surface exists.

### Section 6: fixed-field uniform distance and individual normal collars

Critical errors: none. Gaps: none.

- The catalog is finite by the preceding argument. Each member is compact and disjoint from the closed obstacle, with positive distance, and has a positive normal tubular radius.
- If the catalog is nonempty, choose a single positive eta below half the minimum distance and below every tubular radius. Then every distance is at least 2 eta.
- For |t|<eta, displacement from Sigma has length |t|, so the tube avoids D-bar; the individual normal maps are diffeomorphisms onto their images.
- Quantifiers concern this fixed D and its finite catalog only. No lower bound in terms only of k,R,J, no disjointness between different tubes, and no bound for hidden competitor boundaries is inferred.

### Section 7: common field on the unbounded component and nested consequences (7.1)

Critical errors: none. Gaps: none.

- Subtracting the coefficient-one incident fields leaves a radiating homogeneous Helmholtz difference whose complete far field is zero. Rellich gives equality outside a common ball.
- Unique continuation propagates equality precisely through the connected unbounded component E(D,H); it gives no equality on bounded components.
- If D-bar is contained in H, then G_H is contained in G_D. Its assumed connectedness identifies G_H with E. Every point of boundary H has a full neighborhood in G_D.
- The exterior trace of U_H=U_D is zero on all of boundary H. Its connected components are compact embedded C-infinity boundaryless surfaces in G_D, hence catalog members.
- For D subsetneq H, closure inclusion gives G_H subset G_D, so the same equality holds on G_H. A boundary-H component disjoint from boundary D contains no point of D (since D subset H), and therefore lies in G_D. Passing to trace gives the stated weaker-inclusion conclusion.
- No connectedness of D or H is added; their individual exterior connectedness is the relevant hypothesis.

### Section 7: full visible local patches and complete exposed components (7.2)

Critical errors: none. Gaps: none.

- At q in boundary H intersect G_D intersect boundary E, choose a sufficiently small smooth boundary chart whose closure stays in G_D. Its exterior half is connected and contained in G_D intersect G_H.
- The boundary-E condition supplies points of E in this half-chart. Being connected, the whole half-chart lies in the same component E.
- Taking the zero Dirichlet trace of U_H=U_D yields U_D=0 on the entire local boundary patch, not merely an exposed subset. The local analytic-set argument applies at q including critical points.
- For a whole connected component Sigma of boundary H compactly contained in G_D, a uniform exterior collar exists and can avoid both D-bar and the finitely many other H boundary components.
- An exposure point puts part of this connected collar in E; all of it then lies in E. Its zero trace proves U_D=0 everywhere on Sigma.
- Therefore each distinct complete component of this specified type, across every competitor H, is one of the already bounded catalog members. The proof does not extend this count to partial or hidden components.

### Section 7: explicitly conditional crossing-extension implication

Critical errors: none. Gaps: none.

- A genuine Helmholtz extension is explicitly assumed on a full neighborhood of q; it is not inferred from smooth jets or geometry.
- Choose the H boundary box within this extension neighborhood. Its connected exterior half lies in G_H and supports both the extension and U_H, even where original U_D was undefined.
- Since q lies on boundary E, this half-box contains a nonempty open part of E. There the extension agrees with U_D and hence U_H.
- Interior continuation for the difference on the connected half-box gives equality throughout it. The zero boundary trace then holds on the full H patch through q.
- The extension cannot be the zero germ: that would force U_D to vanish on an open part of its connected exterior, contradicting the incident-field lower bound at infinity.
- Interior Helmholtz analyticity and the same equal-dimensional analytic-zero-set argument therefore give analyticity at q. No extension-existence assertion is used.

### Section 8 and complete-statement reconciliation

Critical errors: none. Gaps: none.

- All seven conclusions in the supplied Statement have been matched to the proof: analytic catalog, exact injective promotion, finite real-domain bound, fixed-field collar, two nesting cases, visible patches/components, and the conditional contact result.
- The companion geometry-only countertest and earlier verifier verdicts are not used as premises. The standalone statement about the companion is outside the requested acceptance boundary.
- Every substantive assumption has an identified role: coefficient-one plane and outgoing decay establish nontriviality/localization; k>0 and real Helmholtz give scattering uniqueness and energy count; one-sided smooth compact boundaries give trace/collar/finite-component properties; connected exterior gives continuation and promotion connectivity; compact embedded connected catalog surfaces give separation and encoding.
- No first unproved or false line was found within the seven-claim scope. The first open arrow outside that scope remains establishing common-field extension or zero trace on the hidden parts, or excluding their configuration from global Dirichlet/outgoing data.

## Imported dependencies and evidence

- [Lebl, arXiv:0710.3801v3, Section 2](https://arxiv.org/html/0710.3801v3#S2): Theorem 2.1, printed p.4, is the carrying analytic-set regularity theorem. The exact contextual hypotheses were checked. The ancillary Lemma 2.6 is correctly located but is not used to infer any physical-field extension. Primary HTML and PDF and raw theorem-search results are preserved in sources/.
- [Baratchart et al., arXiv:1809.08334, Appendix A](https://arxiv.org/pdf/1809.08334): Theorem A.1, printed pp.32-33, supports smooth embedded-surface separation; the compact catalog surfaces satisfy its properness assumption.
- [Colton, MSRI Publications 47 (2003)](https://library.slmath.org/books/Book47/files/colton.pdf): Theorem 3.1, printed p.80, gives the radiating zero-far-field uniqueness input. The initial step of the proof of Theorem 3.5, p.83, corroborates restriction to the unbounded common component. The all-incidence inverse-uniqueness theorem is not imported.
- Standard local smooth Dirichlet regularity, constant-coefficient elliptic analyticity, analytic zero-set dimension, compact tubular neighborhoods, and sine-basis Parseval are applied with their stated local/compact/real-k hypotheses. The nodal Sobolev argument, spectral dimension argument, promotion connectivity and reconstruction are given directly in the candidate and were checked deduction by deduction above.

Independent subaudits covered Sections 4-5 and Sections 3,6,7 respectively. Their dependency boundaries were explicit; the root checked the other dependencies and independently reconstructed all sections. Agreement is corroboration, not a proof premise.

## First unproved or false line and limitations

Within the seven-claim scope: none found.

Exactly one first open arrow outside that scope remains: derive the needed common-field extension or zero trace on hidden competitor-boundary parts, or exclude their configuration using the complete global Dirichlet and outgoing data.

This audit provides no classification of arbitrary hidden boundaries, no equality on bounded common-exterior components, no automatic contact extension, no parameter-only collar estimate, and no proof of existence of a distinct equal-data physical pair.

## Reproducibility and output

1. Read prompt.md in its original order, retaining the hypotheses above.
2. Read the 13 sequential records and 4 reference records in audit_checks.json; the corresponding timestamped raw memory records are under ../../memory/20260908T183654Z_07c655258969/ relative to the verification workspace layout (workspace path: memory/20260908T183654Z_07c655258969/).
3. Repeat the arXiv-first searches recorded under sources/ and reference_checks, then inspect the specified primary pages. A theorem-search index miss is recorded as a retrieval outcome, not a false-reference finding when primary access succeeds.
4. Reconstruct the cutoff, energy, spectral and relative-topology arguments exactly as recorded. No numerical computation is used for a mathematical conclusion; no Lean proof or axiom audit is claimed.
5. Validate the required JSON with the configured validate_verification_output tool. The configured write_verification_output tool writes verification.json and records that write in memory.
6. Run the included verify_artifacts.py with the existing interpreter at C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. It checks the stored checksums and verdict consistency. CHECKSUMS.sha256 excludes itself and the runtime-managed mutable log.md. It includes the original prompt, final JSON, audit records, source files, and frozen memory snapshots.

All new files remain inside the current isolated verification workspace. STATE_DELTA.json records the scoped audit result and proposes no canonical or Goal change.

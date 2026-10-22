# Accepted dependencies and exact analytic interfaces

N round04; activation 20261014T075449Z. **AUTHOR_UNVERIFIED.**
The candidate is the single statement/proof in STATEMENT.md and PROOF.md.
Only the three accepted fact IDs below are mathematical predecessors.
Earlier author drafts, main notes, and the helper's opinion are advice.

## Accepted predecessor map

| Fact ID | Exact carrying content | Uses inside the present proof |
|---|---|---|
| a47c11bc04d476f2 | Assertion 5 and proof §§9.1–9.3: compact Lipschitz zero-extended amplitude; full positive distribution \(L\widetilde\rho=a\,dx+\sigma\); integrable \(a\); regular-sheet coefficient \(2|a_{\mathcal R}|\); both physical-wall coefficients; no additional critical-stratum measure. Proof §0.3: complete real Dirichlet spectrum and energy completeness. | §§0,2,4–9. The \(s^2\) ball estimate is already in its proof and is explicitly recovered here; it is not claimed as a newly discovered predecessor. |
| ccec61f8b1a236b2 | Actual common field and both complete own fluids; smoothness up to each wall; outgoing Dirichlet solvability at every real \(k>0\), bounded weak maps, Green symmetry, real analyticity and continuation; nonconstant conormal phase on nonzero patches and dense nonvanishing. Proof §§0.1–0.2,0.5,1,2,3,5 at these interfaces. | §§0–4,7,10–11. Source construction uses the actual conormal phase. The entire-wall consumer uses continuity of the actual response and dense nonvanishing, not an imported area-zero assertion. |
| 2abf707933a28273 | Analytic addendum A–B: trace/lift, exterior outgoing solution and local regularity framework at smooth-domain hypotheses. | §§0,2–4,10–11. This is supporting accepted analytic infrastructure. Its main-statement \(\Lambda\) is a single-layer operator; no finite-codimension inequality or single-layer inverse is used. |

All three apply to the original strictly nested smooth CB matching pair,
with fixed arbitrary \(k>0,d\), incident coefficient one, complete walls,
and connected own exteriors. The shell is proved connected in §0.
There is no analytic-wall assumption, simple-divisor assumption,
nonresonance condition, omitted Dirichlet eigenvalue, or change of source.

The current graph SHA-256 identities are:

- a47c11bc04d476f2:
  dd585bebd88eba2ed7e2dd36d94a4a0451bf63e5f20aec331d227f070e38413a
- ccec61f8b1a236b2:
  7ff83610e7c6e6e85a3cb51e9d59bac98b8f31a3a2f8129d3d01859753ecbd84
- 2abf707933a28273:
  b301304a70d34d31f63097850e86c98e9d32a23e50a8f33eabb2f2ced17c13ba

Fresh native with-proof getters succeeded for these inputs. Their complete
returned fields are preserved in native/<fact_id>.json; storing a complete
field is distinguished from the precise proof ranges actually reread in
SOURCE_READINGS.md. The graph hashes agree with the prior authenticated
stage versions. No native theorem submission occurs in this author round.

## Analytic source locations and checked hypotheses

These are the original locations behind the accepted infrastructure.
They are not additional unverified predecessors. The proof itself supplies
the new trace/source and minimization arguments and cites accepted IDs.

**CWGLS2012.** Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon,
Euan A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037.
Primary repository PDF:
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf .
The project already archives this exact paper and its text extraction.
No arXiv identifier or Matlas paper_id for this paper was located.

1. Appendix A.2, pp.273–274 distinguishes a Lipschitz open set from a
   domain, the latter connected. Appendix A.4 following (A.24), p.279,
   gives a bounded trace \(H^1(O)\to H^{1/2}(\partial O)\), a bounded
   right inverse, and the anti-duality extending
   \(\int a\overline b\). The kernel is \(H^1_0(O)\), p.280.
   Every shell or collar used here has smooth boundary and is Lipschitz.
   The ordinary local trace construction agrees with the weighted
   measure trace by completion. No PDE is continued through material.

2. Equations (A.27)–(A.29), pp.280–281, give the weak normal trace for
   \(u\in H^1(O)\) with \(\Delta u\in L^2(O)\):
   \[
   \langle\partial_nu,\varphi\rangle
    =\int_O\nabla u\cdot\nabla\overline{\ell\varphi}
           +(\Delta u)\overline{\ell\varphi},
   \]
   independent of the bounded lift \(\ell\), with the corresponding
   \(H^{-1/2}\) norm estimate. The printed introductory \(H^2=W^1_2\)
   exponent inconsistency is already recorded in the accepted proof.
   Nothing here relies on it. More significantly, the actual \(f_a\)
   is only proved \(H^{-1}\cap L^1\), not \(L^2\). For \(v_a\), §4
   defines its conormals by the **entire literal all-\(H^1\) functional**
   \(Q(v_a,\cdot)-F_a\); it does not misapply the \(L^2\)-Laplacian
   formula to that response.

3. Exterior problem (2.12), p.105, with Sommerfeld condition (2.9),
   Theorem 2.10, p.106, and Corollary 2.28(i), p.127:
   for a bounded Lipschitz obstacle with connected Lipschitz exterior,
   every \(k>0\), and every \(h\in H^{1/2}(\Gamma)\), there is one
   outgoing Helmholtz solution in local \(H^1\), up to the wall,
   with Dirichlet trace \(h\). The combined-potential operator in
   Theorem 2.27, p.126, is bounded and invertible at \(s=0\) for
   \(\operatorname{Re}\eta\ne0\); its layer mapping estimates give
   bounded dependence into truncated-fluid \(H^1\).
   Both original obstacles satisfy these assumptions. Interior
   resonance does not invalidate this exterior solution operator.

4. Lemmas 2.5–2.8, pp.105–106, give outgoing far-field expansion,
   flux identity, and Rellich uniqueness. In particular a homogeneous
   outgoing exterior field with zero far field is zero, and a
   zero-Dirichlet outgoing field is zero. The paper's far-field
   coefficient uses \(e^{ikr}/r\) in dimension three; the present
   FF4 convention uses \(e^{ikr}/(4\pi r)\). Proof §11 explicitly
   keeps this conversion and obtains no leftover \(4\pi\) factor.
   The accepted proof also supplies its own spherical-expansion
   uniqueness argument. The paper's cited Colton–Kress book proof
   was not separately opened in this round.

5. Theorem 2.15, pp.110–111, gives at \(s=0\) the bounded single-layer
   \(H^{-1/2}(\Gamma)\to H^1\) and double-layer
   \(H^{1/2}(\Gamma)\to H^1\) mappings on bounded interior/exterior
   pieces. Equations (2.23)–(2.24), pp.109–110, give their far-field
   coefficients. Exterior representation (2.48), Theorem 2.21,
   p.117, uses the material normal pointing into the exterior.
   Our distributional source signs are independently checked before
   applying this normalization.

6. Exterior Dirichlet-to-Neumann definitions and Theorem 2.31,
   pp.129–130, give the bounded map \(H^{1/2}\to H^{-1/2}\).
   This is \(\Lambda_+^{\rm out}\) in this theorem. It is not the
   single-layer operator called \(\Lambda\) in 2ab's main statement.
   The actual source has no outer surface delta, which is the
   reason the two conormals match.

**Hunter2014.** John K. Hunter, *Notes on Partial Differential Equations*,
author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .
These locations and their proofs were recorded in the accepted sources;
the original Hunter PDF was not newly opened in round04.

7. Theorem 4.25, pp.108–109, specialized to \(-\Delta\) on the bounded
   smooth shell: the positive Dirichlet eigenvalues, with all
   multiplicities and divergence to infinity, have a real complete
   \(L^2\) orthonormal eigenbasis; the quadratic form supplies
   \(H^1_0\) energy completeness. The accepted a47 proof gives the
   latter energy argument explicitly. The compactness behind the
   spectrum is Theorem 4.23, p.106, and Theorems 3.45 and 3.49(1),
   pp.73–76. The present dual expansion retains every
   \(\lambda_j<k^2\), the entire eigenspace at \(k^2\), and every
   \(\lambda_j>k^2\).

8. Theorems 4.30–4.31, pp.114–116: for a bounded \(C^{j+2}\) domain,
   real symmetric uniformly elliptic \(C^{j+1}\) leading coefficients,
   \(F\in H^j\), and a zero-trace weak solution of
   \(-\operatorname{div}(A\nabla u)=F\), one has \(H^{j+2}\) boundary
   regularity with norm bounded by \(C(\|F\|_{H^j}+\|u\|_{L^2})\).
   Here \(A=I\), and for homogeneous Helmholtz fields \(F=k^2u\).
   Subtracting a smooth wall lift and using a cutoff whose commutator
   is in fluid justifies bootstrap near the physical wall. The
   source response itself is **not** declared globally \(C^1\).
   Interior smoothness of its homogeneous correction is enough for
   its proved logarithmic Lipschitz modulus.

9. Theorem 2.10 and Corollary 2.11, pp.24–25: harmonic \(C^2\)
   functions are real analytic, and continuation holds on a connected
   open set. Apply this to \(e^{kt}u(x)\) in four dimensions for a
   Helmholtz solution \(u\). Distributional-to-smooth local regularity
   is proved by the cutoff/Fourier iteration in accepted ccec §0.2.
   Zero Cauchy data permit zero extension on a wall patch through the
   weak Green formula, then this fluid continuation. The current proof
   does not assume an analytic physical wall.

## What is new within this candidate

The all-\(H^1\) amplitude trace construction, literal source interface,
potential modulus, regulator form limit, control of the
\(\varepsilon\)-dependent minimizing coefficients, finite-patch handling
of the trace kernel, full pseudoinverse, and exact source consumer are
proved internally in one ordered argument. The gap and residual are
also reconstructed internally from accepted conormal input. Their
current status is one unverified proof attempt, not a chain of
unverified lemmas cited as facts.

The main and prior author arguments suggested these calculations.
MAIN14's arbitrary-\(H^1\) extension is established by (7.3)–(7.4);
MAIN15's modulus is established by (2.3)–(3.3). Neither note is a
predecessor. No new paper theorem is imported, so a future native
submission of this exact dependency structure would have these three
predecessors and no newly imported external_refs. Main must make its
own later review/submission decision; this file is not authority to submit.

## Overlap scope

Two native fact searches, each with limit 40, returned all 38 current
accepted IDs under the regulator/source/trace terminology. They are
saved in native/OVERLAP_SEARCH.json and SECOND_OVERLAP_SEARCH.json.
The relevant accepted candidates were examined at their recorded
statement scopes; no accepted copy of the full arbitrary-\(H^1\),
all-resonance minimum theorem was located. The amplitude ball bound,
basic outgoing maps, nodal classification, and spectrum are already
accepted and are credited accordingly.

2c98210dc59fde04, e1a550f65eb9c368, 0432438feecbf0d8,
f8b1ea68664329c2, f240adcc527d81d1, 184062570f94c998,
edce6d1507222d53, d3f5f9ce49d040a2, and 9777c4cd61c4e2fd
were overlap/navigation candidates, not additional predecessors.
The narrow regular-divisor source-energy result is not widened to
this theorem's critical-stratum scope. This is an accepted-graph
overlap check, not a literature novelty certification.


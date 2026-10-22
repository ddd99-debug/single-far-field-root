# External-source audit for fact 4438cebb4584682f

Status: supplementary source audit prepared by main on 2026-10-10; pending the frozen packet's independent non-author reconstruction. This is not an additional mathematical verdict. The accepted statement, proof, empty predecessors and original empty external_refs are unchanged.

Binding: results/max/CONDITIONAL_POSITIVITY_FACT_READBACK.json; original response results/max/CONDITIONAL_POSITIVITY_SUBMIT_RESPONSE.json; verifier log results/max/CONDITIONAL_POSITIVITY_VERIFY_LOG.md, run 20261010T161410Z_80f3d2e30e4b, verifier session 01a12697-e71a-7030-b8a4-2904cd2a896d. Main also retrieved the fact with proof. The response has accepted=true, fact_id=4438cebb4584682f and no write_error key. There are no internal predecessors to recurse into. Ops separately checked content/log binding; that check is evidence integrity, not a second verdict.

The statements below are the precise specializations needed by the proof, expressed in this packet's notation. These are standard external results, not new project facts or novelty claims. Source locations refer to the actual texts consulted, not unexamined bibliographic pointers.

## E1. Joint spectral representation

Consulted primary text: M. Kaltenbäck and N. Skrepek, *Joint Functional Calculus for Definitizable Self-adjoint Operators on Krein Spaces*, Integral Equations and Operator Theory 92, article 29 (2020), DOI 10.1007/s00020-020-02588-3, **Theorem 2.2 and Remark 2.3, PDF page 4 of 36**; Theorem 2.4, pages 4–5, identifies spectral support. [Publisher PDF](https://link.springer.com/content/pdf/10.1007/s00020-020-02588-3.pdf). Local full text: literature/papers/Kaltenbaeck_Skrepek_2020.pdf and .txt.

Needed statement: a finite commuting tuple of bounded selfadjoint operators on a complex Hilbert space has a unique compactly supported projection-valued Borel measure E on R^n, with T_j=integral x_j dE. Polynomial functional calculus is multiplicative; h(T)=integral h dE. Thus any relation h(T)=0 forces h=0 on the support.

Hypothesis check at accepted proof §1: the quotient of I_d by the null vectors is completed to a complex Hilbert space. Multiplication by each real coordinate is a contraction, since the sphere relation gives the displayed sum-of-squares bound. Symmetry on the dense quotient extends to a bounded selfadjoint operator. The multiplication operators commute on the dense subspace, hence on the completion. Their squared sum is the identity. The resulting spectral measure is supported on |omega|=1. No unbounded-operator domain condition or continuity of the original functional L is assumed. If the Hilbert space is zero, the zero projection-valued measure supplies the trivial case separately.

The article itself points to K. Schmüdgen, *Unbounded Self-adjoint Operators on Hilbert Space* (2012), Theorems 5.21, 5.23 and Proposition 5.24(ii). Those book pages were not directly inspected here and are a bibliographic pointer only; the checked source is the authors' published statement above. No theorem concerning Krein-space definitizability is being applied.

## E2. Radon–Nikodym densities

Consulted primary author notes: John K. Hunter, *Measure Theory*, Chapter 6, **Theorem 6.27, printed pages 75–77**, signed measures; **Theorem 6.30, printed pages 77–78**, complex measures. [Original chapter](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes_ch6.pdf). Relevant theorem text and the proof of 6.27 were read through the web PDF reader on 2026-10-10. Direct local download twice failed with TLS SSL_ERROR_SYSCALL; do not claim that a local PDF was archived.

Needed statement: if eta is a finite positive measure and tau a finite real signed (or complex) measure with tau absolutely continuous with respect to eta, there is an eta-integrable density M, unique eta-almost everywhere, such that tau(B)=integral_B M d eta for every measurable B.

Hypothesis check at proof §§1–2: each tau_ij is a scalar spectral measure of two Hilbert vectors and has finite total variation. In particular, for any disjoint finite partition, Cauchy–Schwarz bounds the sum of absolute matrix entries by ||xi_i|| ||xi_j||. The diagonal measures are positive and finite, so eta=sum tau_jj is finite. If eta(B)=0, all E(B)xi_j vanish; all entries vanish on every subset of B, proving absolute continuity. The real-symmetric property is established before the signed version is used. Positivity and trace one transfer to the matrix density outside a common null set; this requires only a countable dense set of coefficient vectors, followed by continuity in the vector, not an uncountable intersection of full-measure sets. The zero eta case is harmless.

## E3. Polynomial density and measure determination

Consulted primary text: Robert Oeckl, *The Schrödinger representation and its relation to the holomorphic representation in linear and affine field theory*, **arXiv:1109.5215v2 (10 September 2012), Appendix A, Theorem A.1, printed page 37**. [Versioned source](https://arxiv.org/abs/1109.5215v2), [PDF](https://arxiv.org/pdf/1109.5215v2). The downloaded local file literature/papers/1109.5215.pdf identifies v2 on its first page; accompanying .txt is its extraction. The source states the weighted locally compact version; only the following compact specialization is used.

Needed statement: on compact Hausdorff K, a complex subalgebra of C(K) containing constants, separating points and closed under conjugation is uniformly dense in C(K).

Hypothesis check at proof §§1,4,6: K=S^2 is compact Hausdorff; restrictions of complex polynomials form an algebra; the constant 1 belongs to it; different sphere points differ in at least one real coordinate; coefficient conjugation preserves the algebra. The source's weight is w=1, which belongs to C_0(K) because K is compact. Density is used for finite spectral/matrix/signed measures, never to assert uniform continuity of the original L.

Measure determination used with density: if two finite signed/complex Borel measures on a compact metric space agree on a uniformly dense subalgebra, the uniform bound for integration extends agreement to every continuous function, and the measures agree. One may check the last implication directly using continuous distance cutoffs converging boundedly to indicators of closed sets, then the uniqueness theorem for finite measures on the Borel sigma-algebra. This is a standard elementary measure consequence, not an assumption that L already is a measure.

## E4. Monotone convergence and finite-measure limits

Consulted primary author notes: Hunter, *Measure Theory*, Chapter 4, **Theorem 4.6, printed page 41**, [original chapter](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes_ch4.pdf). Needed statement: for measurable 0<=f_n increasing pointwise to f, integral f_n increases to integral f, allowing infinity.

At proof §5, t=(1+d.omega)/2 lies in [0,1), off d. The functions 1-t^N increase to 1 there; nu is positive. Each term is integrable because 1-t^N<=N|omega-d|^2/4, already proved in the accepted proof. Monotone convergence requires neither finite total nu nor an integrable dominating function. It gives the possibly infinite mass before boundedness is imposed. The bounded-convergence use in the measure-determination consequence of E3 is with a finite total-variation measure.

## Boundary of the audit

Taylor expansion on the sphere, finite-dimensional positive matrix algebra, the Chebyshev polynomial derivative and the final surface-area integral are displayed elementary calculations in the accepted proof. The supplementary Hausdorff moment formula is derived explicitly, not imported through a Hausdorff representation theorem. No Courrège or Lévy–Khintchine theorem is used as a black box.

This audit supplies external dependency statements and applicability checks for the frozen packet. It does not claim that the abstract functional is realizable by a Helmholtz eigenfield, that any new CB pair is excluded, or that the representation theorem is new in the literature. General CB and SC remain UNRESOLVED. Formalization remains NOT_FORMALIZED.

At freeze, include this file and source hashes in DEPENDENCY_GRAPH/INPUT_SNAPSHOT, and give the independent reviewers the unchanged accepted proof plus this supplement. Do not overwrite the fact graph's original external_refs or present this supplement as a new accepted fact.


# Verification result

Run: 20260917T191730Z_76ae605c930e

Terminal verdict: PROVED

Machine verification verdict: correct

RH_MODE: AUDIT_RH

Allowed history visibility: supplied statement and full carrying proof, verifier instructions, primary literature and checks from this run. No prior verdict, canonical-state claim or author summary was a mathematical premise.

The audited theorem is exactly the selected (A)-(D): fixed original k>0, d in S^2, c>0 and p(x)=exp(ik x dot d) with coefficient one; confocal nonround E_t; arbitrary separated common C under (A)'s exterior assumptions; consecutive exact radial zero construction under (B); the stated positive-parameter analytic shields under (C); and the fixed-geometry actual-field bounds, with all cavity resonances included, under (D).

The hypotheses remain unchanged. In (A), C is bounded, open, one-sided smooth, may be empty, is separated from closure(E_b), and both actual exteriors are connected. In (B), every a>1 is permitted at the same fixed k,c. In (C), ell>h and 0<epsilon<(ell-h)/4, and C_epsilon is exactly the superlevel set in the submitted statement. In (D), K is fixed, bounded, open, one-sided smooth, has connected exterior and compact closure strictly inside E_h; K,h,ell are independent of epsilon. Constants may depend on the fixed geometry,k,T. No nonresonance, simple eigenvalue, Z=0 or pointwise normal-derivative condition is added.

There are 29 ordered statement-check records and two reference-check records, with zero critical errors and zero gaps. The detailed deduction list is in [AUDIT_DETAILS.md](AUDIT_DETAILS.md). The exact structured memory records are retained under ../../memory/20260917T191730Z_76ae605c930e/.

The proof of (A) eliminates the complete high angular tail using both exact shell wall values. Each remaining radial solution has integrable-potential energy control and O(1/r) decay. Continuation takes place in the actual connected exterior, still excluding C, and contradicts the fixed incident plane. Rellich then gives full far-field separation. The proof of (B) constructs simple successive radial zeros by an explicit Pruefer argument; the resulting sign-changing field belongs to the full finite-dimensional cavity eigenspace. The regular-level and exterior-path arguments establish (C).

The crucial new dependency for (D) is the complete outward fluid collar Omega_{epsilon^2/(4 Delta)} contained in Q_epsilon. Ordered eigenvalue convergence and the explicitly computed shape derivative act on the entire eigenspace, together with all lower modes. The weighted full outer normal-trace Gram is positive definite by Cauchy continuation. Min-max consequently puts the whole resonant cluster at least c epsilon^2 below k^2. All other eigenvalues remain separated. This gives the polynomial inner inverse without an imaginary-resonance-width premise.

On the outer truncation, constant recovery, weak membership, ambient compactness and fixed outgoing uniqueness give a uniform full-dual inverse. The exact physical north cap supplies slice Poincare and an exponential cutoff iteration. The two cutoff equations retain the actual plane load and have opposite neck commutators. Their bounds yield a valid small-coefficient absorption, followed by (D1), fixed-surface convergence and unnormalized mass convergence. The independent G1-G3 and G4-G6 reviewers reconstructed these respective dependencies; root checked them again as part of the full textual pass.

The special-function citations are formula checks, not substitutes for the local proofs. [DLMF 30.13](https://dlmf.nist.gov/30.13) agrees with the coordinate operator and separated equations after Lambda=lambda_D+q^2. [Dunster v3](https://arxiv.org/pdf/1601.00699v3), equations (1.1), (1.20), (2.1), has the same convention and exact first-derivative removal. Its large-frequency asymptotic results are unused. Both primary sources were checked after the required arXiv theorem search returned unrelated results.

First unproved or false line within the selected proof: none found. Beyond the selected scope, the first construction arrow remains an attained admissible second whole zero wall for the complete same-plane outgoing field outside the excluded fixed-confocal design; this proof does not supply it. The audit does not promote the full original problem.

Reproduction: read the supplied proof in its displayed order, and use AUDIT_DETAILS.md for the 29 deduction groups; check the two reference records against their cited primary equations; reconstruct the exact energy, min-max and cutoff estimates. No decimal root, floating-point certificate, formal build or package-dependent mathematical computation is a premise. CHECKSUMS.sha256 covers this run's output and memory files; it authenticates bytes, not mathematical truth.

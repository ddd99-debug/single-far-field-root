# Source and exposure audit

RH_MODE=RETHLAS_ONLY. Configured gpt-6-astra/ultra; effective backend UNVERIFIED. This author role called no child, model session, verifier, Git, Goal, service, configuration, or installation operation. All outputs are in this task directory; shared native MCP memory was initialized/appended under the supplied problem_id.

## New selected source mechanism

1. Pu-Zhao Kow, Simon Larson, Mikko Salo, Henrik Shahgholian, *Quadrature domains for the Helmholtz equation with applications to non-scattering phenomena*, arXiv:2204.13934. `quadrature_2204_13934.pdf` and its extracted text are retained. Read definitions, Theorem 1.2, Corollary 1.4, Corollary 1.9, and full Proposition 2.1 / Theorem 1.2 proofs. A k-quadrature domain integrates Helmholtz test functions against an interior distribution, equivalently a compact potential satisfies Lw=1_D-mu. “Non-scattering” is a PENETRABLE contrast with an incident real entire Helmholtz field positive on the boundary; it is not a sound-soft exterior.

2. Pu-Zhao Kow, Mikko Salo, Henrik Shahgholian, *A minimization problem with free boundary and its application to inverse scattering problems*, arXiv:2303.12605; journal DOI 10.4171/IFB/515. `hybrid_2303_12605.pdf` and extracted text are retained. Read Definition 1.1, the variational hypotheses, full Theorem 2.1 proof, full Lemma 2.3 extension proof, full Theorem 2.4 proof and source interpretation (2.10)-(2.13), and full Theorem D.1 proof.

The relevant diagnostic statements are the following. They are not invoked as existence premises for any original sound-soft obstacle.

- Theorem 2.1: if D is a bounded hybrid k-quadrature domain for mu in E'(D) and density (0,h), h in L-infinity(D), |h| bounded below by a positive constant near its boundary, and for some k0>=0 an entire solution u0 of (Delta+k0^2)u0=0 is positive on the boundary, then there exists a bounded contrast rho bounded away from zero almost everywhere near the boundary such that the PENETRABLE pair (D,rho) is non-scattering for u0 at k0. Here k0 may differ from the quadrature k.
- Theorem D.1: for a bounded domain D in R^n with real-analytic boundary and a function g real analytic on a neighborhood of its boundary and strictly positive on the boundary, for each k>=0 there is a bounded positive measure mu1 supported strictly inside D such that D is a hybrid k-quadrature domain for mu1 with density (g,0).
- Theorem 2.4: for the hybrid domain D={u*>0} constructed under all the hypotheses of Theorem 7.6 / Theorem 1.5, and an entire incident u0 positive on boundary D as in (2.3), there exist bounded rho (nonzero near boundary) and locally Lipschitz u_(rho,g) satisfying (Delta+k0^2+rho 1_D)u_(rho,g)=g surface_measure and u_(rho,g)=u0 outside D. This theorem is cited only to describe the scope mismatch; no application of its broad existence claim is made in the D1 proof. In particular its hidden construction hypotheses are not adopted as an original-obstacle theorem.

Why positivity matters in the proofs: v0=u0+w is positive near the wall, permitting division to define rho, and a cutoff extension is joined to the positive constant 1 inside. The proof changes the medium contrast and preserves a NONZERO trace u0. Neither operation imposes p+q=0. The D1 radial test reconstructs the relevant hybrid identity directly, so it imports no existence or regularity conclusion from these papers as a black box.

Actual targeted native theorem search returned 2303.12605 Theorem 2.1 and Theorem D.1, and 2204.13934 Corollary 1.9. `native_hybrid_search.json` preserves the real response. Earlier broad searches were substantially off-target; none of their unrelated theorems was imported.

The primary source landing pages are https://arxiv.org/abs/2204.13934 and https://arxiv.org/abs/2303.12605. `search_tool_logs.json` preserves actual earlier stored web/native search outputs, including irrelevant results; their inclusion is provenance, not endorsement. The later background query is recorded explicitly in DERIVATION.md Section 10.3 and native memory; none of its three off-target theorems was used.

## Initial independent attempt, subsequently deduplicated

Before historical full proof exposure D1 derived the full-field reversal involution C(I+ikF/(2pi)) and its two-input closure. The parent then identified phase_078/tasks/R3/ATTEMPTS_AND_TESTS.md Section 2, which was read together with that task's PROOF_v2.md. This is marked REDISCOVERY, not new C087 progress.

The actual early source reads were Hazard and Ramdani, *Selective acoustic focusing using time-harmonic reversal mirrors*, SIAM J. Appl. Math. 64 (2004), 1057-1076, DOI 10.1137/S0036139903428732, Section 2 including Propositions 2.1-2.3; and David Colton, *Inverse Acoustic and Electromagnetic Scattering Theory*, MSRI Publications 47 (2003), Section 3, full Lemma 3.3 and Theorem 3.4 Green proofs. Both PDFs and extracted texts are retained. The latter also grounds the optical and mixed reciprocity normalizations used in Section 10 of DERIVATION.md; the source hypotheses are fixed real positive k, actual sound-soft exterior solutions, complete boundary, and only the scattered field outgoing.

Narrow native memory checks subsequently found old: phase013 actual two-ball vortex tests; phase049 complex-angle ball indicator; phase016/phase061 transplantation tests; phase075 global phase-lift/flux results. These were used only to avoid repeating routes, not as mathematical proof premises. The phase049 precise paths were sent to the parent and B2. No other current author draft was read.

## Additional lead exposure

After the quadrature test was derived, the parent proposed the plane-annihilator calculation. DERIVATION.md Section 10 records D1's complete source derivation and physical optical obstruction, including the retained-background formula. This contribution is explicitly collaborative, not claimed as part of D1's initial independent discovery.

## Tool limitations

The permitted Python interpreter reported that numpy, sympy, pypdf and pdfplumber were unavailable. No installation was attempted. Existing pdftotext was used only as an executable to extract locally downloaded public papers. The exact certificate uses Python's standard library only. No absence of a package is treated as mathematical evidence.

# External-reference audit

Run: 20260908T155014Z_10ca7e5c5c56

Six full-statement arXiv theorem searches preceded built-in web search and direct primary-source inspection. Related search hits were not silently substituted for the cited statements. Raw retrieval is recorded in reference_retrieval_log.json.

## Primary-source audit: spherical definitions and recurrences

The returned spherical-asymptotic Proposition 1 is relevant background, but no returned item is the exact cited NIST definition/recurrence. The high-rank Bessel and bilateral zeta items have different definitions and are not substitutes.

DLMF uses spherical functions j_n(z)=sqrt(pi/(2z)) J_(n+1/2)(z), with h_n^(1) the first Hankel solution. At positive real z and integer n, 10.47.1 is exactly the displayed spherical ODE; 10.51.1–2 give f_n'=f_(n-1)-(n+1)f_n/z and hence f_n'=n f_n/z-f_(n+1).

The common increasing-r normal introduces k by differentiation at z=kR. Subtracting the two derivative recurrences gives the exact b_l recurrence and its signs. The outgoing choice agrees with h0=-i exp(iz)/z.

Sources: [Primary source 1](https://dlmf.nist.gov/10.47), [Primary source 2](https://dlmf.nist.gov/10.51).

## Primary-source audit: fixed-argument large-order estimates

The returned Ferrers/Gegenbauer theorem concerns a different joint scaling; the integer cylindrical-Bessel result does not directly verify half-integer spherical degree and its displayed product is not adopted. The Laguerre result is irrelevant. No exact cited-source match was returned.

DLMF 10.19(i) holds as real positive order tends to infinity with fixed nonzero argument. Substitution nu=l+1/2 through 10.47 yields the spherical leading factors. The proof separately uses its fixed-argument series and recurrences to obtain the O(1/l) and compact-argument bounds.

The passage is a fixed-k, compact positive kR argument limit, not high-frequency asymptotics. Adjacent ratios give the L2-bounded regular remainder, reciprocal-Hankel decay, and the regular transfer ratio rho=alpha/beta. Finite resonant denominators are handled independently by exact zero isolation.

Sources: [Primary source 1](https://dlmf.nist.gov/10.19), [Primary source 2](https://dlmf.nist.gov/10.47).

## Primary-source audit: Hunter Theorem 2.10 and Corollary 2.11

Search returned a general nonlinear analytic-elliptic theorem and unrelated planar statements, not the named Hunter results. None was treated as an exact match.

Theorem 2.10 gives real analyticity for C2 harmonic functions on open sets. Corollary 2.11 uses equality of all derivatives at one point of a connected open set. Equality on an open subset supplies that hypothesis.

For Helmholtz U, exp(kt)U is harmonic in one additional real dimension. Interior weak regularity supplies C2, and applying the real harmonic result separately to real and imaginary parts gives the continuation used after zero-Cauchy extension. No analytic boundary theorem is being assumed.

Sources: [Primary source 1](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf).

## Primary-source audit: Hunter Sobolev and elliptic estimates

The three returned results concern Lame systems, transmission regularity, and Dini-coefficient adjoint equations. Their assumptions differ, so they were rejected as matches to the cited classical results.

Chapter 3 provides bounded traces, extension/localization on smooth bounded domains, and compact Sobolev embeddings. Theorems 4.30–4.31 are homogeneous Dirichlet boundary estimates on C2/C^(m+2) domains with C1/C^(m+1) uniformly elliptic coefficients. The neighboring §4.11 supplies the interior versions.

For interior Helmholtz differences, localize with a smooth cutoff chi on a fixed inner ball: -Delta(chi U)=k² chi U-2 grad chi·grad U-(Delta chi)U. Initially the RHS is L2 for H1 U; apply the boundary H2 estimate to chi U∈H0¹, then bootstrap with nested cutoffs and smooth constant coefficients. Thus the cited boundary estimates genuinely imply the needed interior estimate; no zero trace is imposed on the uncut physical field or rough screen edge. The proof's explicit edge-capacity/Hardy recovery provides the separate rough-edge step.

Sources: [Primary source 1](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf).

## Primary-source audit: Stefanov–Uhlmann, proof of Proposition 1

The returned arXiv:1808.01425 Lemma 3.5 states a related Rellich/continuation implication with its own global H2 extension hypotheses. It is not substituted for the cited Stefanov–Uhlmann passage.

The cited author manuscript, page 3, explicitly infers coincidence outside a ball from equal fixed-frequency far fields by Rellich, then extends equality by analytic continuation.

In the present proof the outgoing flux identity gives zero far field for a homogeneous screen or smooth-obstacle solution. Rellich is used outside a large sphere, where the field is smooth; local Helmholtz continuation propagates zero through the connected complement. The energy identity and connectedness are separately proved. The manuscript's local-volume obstacle uniqueness theorem is not used.

Sources: [Primary source 1](https://www.math.purdue.edu/~stefanov/publications/obst.pdf).

## Primary-source audit: Chandler-Wilde–Hewett arXiv:1407.6863

The returned fractal-screen Corollary 7.5 is from arXiv:1611.09539, not the cited paper; the elastic system and ordinary exterior-obstacle definition also differ. None is used to assert curved-screen convergence.

The cited paper is Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens. Its Dirichlet problem uses Sobolev boundary data and a Sommerfeld outgoing Helmholtz solution for a planar screen.

The proof expressly treats it as contextual literature. It does not identify the planar layer-potential spaces or estimates with the curved spherical trace problem. The required curved two-window limit and thickening convergence are proved in the submitted appendices, so no invalid specialization is made.

Sources: [Primary source 1](https://arxiv.org/pdf/1407.6863).

## Primary-source audit: resonator route-selection literature

No external theorem from these contextual references is imported; no theorem-match claim was made.

The author publication list contains acoustic/Helmholtz resonator and small-aperture work. The linked Duyckaerts–Martinez manuscript studies lower bounds on resonance widths for a general Helmholtz resonator with straight neck.

The candidate explicitly declines to use these resonance-width results for the two independent complex coefficients or aperture/thickening bridge. Bibliographic context is accurate and adds no unverified mathematical dependency.

Sources: [Primary source 1](https://gadylshin.narod.ru/publications.html), [Primary source 2](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf).


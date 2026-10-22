# Standard external-source audit: b94bf5a4f5a56f58

Date: 2026-10-10 UTC. Execution backend: PHAROS; bounded helper sub4.

This is advice about the five specified standard dependencies of the symmetry-source statement and proof. It is not a fact submission, an independent reconstruction of the whole mathematical argument, a novelty assessment, or a CB coverage verdict. No verifier logs or full-review verdicts were consulted. The accepted statement/proof and original external_refs were not changed.

## Scope and content binding

Inspected inputs:

| File | SHA-256 |
|---|---|
| results/max/SYMMETRY_SOURCE_STATEMENT.md | 4d98e74882afb03de0e4ff675c94d426b667098326b241d65410fe8566f3f7a7 |
| results/max/SYMMETRY_SOURCE_PROOF.md | 961a212a2a6edb22377e5f13f1ba08e26a4242acbbe0223857a4379a7ea666bc |
| results/max/SYMMETRY_SOURCE_FACT_READBACK.json | d96ca50bd07d32db08997ec8085b817747d5c3ae51ddc14d453a58dce01af433 |

The saved readback's fact_id is b94bf5a4f5a56f58. Its statement and proof match the two files after removal of a single terminal newline. Only the readback's mathematical fields and identifier were used. Two attempted live fact_get calls, one for each audit target, returned only “Error executing tool fact_get”; no fresh live readback is claimed. This audit therefore records its binding to the saved readback and the exact file bytes above, without replacing main's acceptance/integrity checks.

## Inspected source texts

**CWGLS.** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and E. A. Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305, DOI 10.1017/S0962492912000037. The [Bath peer-reviewed PDF](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf) and the existing [local PDF](../../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf) were inspected at the locations below. This file has 218 PDF pages including a repository cover; printed page p is PDF page p−87, with PDF pages counted from 1. The actual printed page 104 was also rendered and inspected, rather than relying only on extracted text.

**Hunter PDE.** John K. Hunter, *Notes on Partial Differential Equations*, original author-hosted [Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Chapter 3](https://www.math.ucdavis.edu/~hunter/pdes/ch3.pdf), and [Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), linked from the [author's chapter index](https://www.math.ucdavis.edu/~hunter/pdes/pdes.html). The theorem passages below were read in the web PDF reader. These are inspected original chapter texts, but their full PDFs are not locally archived; access details are recorded below.

**EGHLSVY.** P. Etingof, O. Golberg, S. Hensel, T. Liu, A. Schwendner, D. Vaintrob and E. Yudovina, *Introduction to representation theory*, [arXiv:0901.0827v5 PDF](https://arxiv.org/pdf/0901.0827v5), [local PDF](../../literature/papers/Etingof_etal_0901.0827.pdf). The local PDF identifies v5, 1 February 2011, in its arXiv stamp; its displayed title-page date is 26 November 2024. Both identifiers are recorded to avoid silently treating a typesetting date as a new arXiv version. The referenced printed pages equal the 1-based PDF pages. The theorem and averaging proof on page 33 and Schur's lemma on pages 8–9 were inspected.

These are author-written or publisher/repository original texts used as standard theorem sources. This does not mean that each is the historical first publication of the underlying theorem.

## S1. Rellich's lemma and outgoing exterior uniqueness

**Locations.** CWGLS, Lemmas 2.5–2.6, printed p. 105 / PDF p. 18; Lemmas 2.7–2.8, Corollary 2.9 and Theorem 2.10, printed p. 106 / PDF p. 19. The connected-exterior convention is explicitly introduced immediately before Lemma 2.6; the radiation condition is (2.9), printed p. 104.

**Needed forms.** For real k>0 on a connected exterior of a bounded Lipschitz obstacle, an outgoing Helmholtz solution with zero far field is zero. In the class C² in the exterior and H¹ locally up to its boundary, outgoing solutions with prescribed Dirichlet trace are unique. The radiation/flux lemmas identify the limiting imaginary flux with k times the squared L² norm of the source's far-field coefficient.

**Application checks.**

- Proof §2 uses this with the obstacle D_+ and H=S_+q. The boundary is smooth, bounded and complete; G_+ is connected by hypothesis; q is smooth after S4; and S3 supplies the solution class and radiation condition. Zero interior trace transfers to zero exterior trace. Neither an interior nonresonance condition nor invertibility of the boundary single-layer operator is being invoked.
- Proof §5 applies Rellich to s_-−s_+ on G_+. Strict nesting ensures G_+⊂G_-, so this difference solves the same homogeneous equation there and is outgoing. Its far field vanishes by the asserted equality of the complete complex far fields.
- The source convention in Lemma 2.5 is u(rθ)=e^{ikr}F_CW(θ)/r+O(r⁻²) in three dimensions. Thus F_CW=F_FF4/(4π). Vanishing is unchanged, and the imaginary flux in FF4 is k‖F_FF4‖²/(16π²), not k‖F_FF4‖².
- The final “entire outgoing field is zero” step is a consequence, not a separately quoted inverse theorem. Interior Green's identity on a ball gives zero imaginary flux. Apply Lemma 2.8 in the exterior of that ball, then S2 to extend the vanishing. The entire field is H¹_loc by S3 and the zero-trace extension, and S4 supplies its interior smoothness.

All exterior invocations use the actual connected full exterior. None crosses a hidden component using far-field data.

## S2. Helmholtz continuation, including extension across a smooth wall

**Locations.** CWGLS, Theorem 2.4 and its proof, printed p. 104 / PDF p. 17. An independently inspected route to the interior continuation statement is Hunter PDE Chapter 2, Theorem 2.10, printed pp. 24–25 / chapter PDF pp. 7–8, and Corollary 2.11, printed p. 25 / PDF p. 8.

**Needed forms.** A Helmholtz solution on a connected open set which vanishes on a nonempty open subset vanishes throughout that set. On a smooth boundary patch, simultaneous zero Dirichlet and Neumann traces permit zero extension as a weak Helmholtz solution across that patch.

**Source caution.** CWGLS Theorem 2.4 literally says bounded Lipschitz “open set”, while its proof concludes by using a component containing all of D. The paper distinguishes an open set from a connected domain in Appendix A.2, printed p. 274 / PDF p. 187. The global conclusion requires connected D, or a zero-Cauchy patch reaching every component. It must not be imported for arbitrary disconnected D. The needed connected case is sufficient here.

**Application checks and precise bridge.** In proof §2, v has zero value on Γ_+ by membership in H¹_0(Ω), and its outer normal derivative q has just been shown zero. In a small ball meeting this wall and avoiding Γ_-, integration by parts leaves no value-jump or normal-derivative interface term; zero extension is H¹ and solves the homogeneous equation weakly. S4 first makes it smooth on this ball. Interior continuation propagates its exterior open-set zero into Ω, and then through the connected Ω used in §1. This is a local extension argument; it does not assume that the complement of the shell is connected.

For completeness, the applicability of Hunter's harmonic continuation to Helmholtz is explicit: for a smooth solution z, the function Z(x,t)=e^{kt}z(x) satisfies Δ_(x,t)Z=0. Apply harmonic analyticity/continuation on the connected product open set, separately to real and imaginary parts. No analyticity of Γ_+, Γ_-, or a boundary-flattening map is assumed. Proof §5 also uses this interior continuation on the already connected G_+ or on all of R³.

## S3. Single-layer mapping, equal traces, radiation, and the source sign

**Locations.** CWGLS: kernel (1.2), printed p. 92 / PDF p. 5; potential (2.19), printed p. 108 / PDF p. 21; Theorem 2.14, printed p. 109 / PDF p. 22; Theorem 2.15(i), printed p. 110 / PDF p. 23; equal traces (2.26), printed p. 111 / PDF p. 24; jump relation (2.41), printed p. 115 / PDF p. 28. Green's second formula is Theorem 2.19, printed p. 116 / PDF p. 29.

**Needed forms.** For q∈H⁻¹ᐟ²(Γ), the outgoing single layer is H¹_loc(R³), solves Helmholtz off Γ, and has equal interior and exterior Dirichlet traces. With the normal pointing from material to exterior,

$$
\partial_\nu^{ext}S_kq-\partial_\nu^{int}S_kq=-q.
$$

The kernel is exactly e^{ik|x−y|}/(4π|x−y|).

**Application checks.** The smooth closed Γ_+ and smooth q=∂_{ν_+}v satisfy the density and geometry assumptions with room to spare. Take s=0 in Theorem 2.15(i); no endpoint mapping assertion is needed. Theorem 2.14 supplies radiation and C² regularity off the surface. Equal Sobolev traces are already enough for §2. The stronger classical continuity mentioned there is also valid for a smooth surface and smooth density: the local integral of the weak singularity |x−y|⁻¹ over a shrinking smooth surface cap tends uniformly to zero, while the integral over its complement is continuous. This elementary kernel observation does not assume global H² regularity.

The distributional identity in §2 is a direct consequence of the displayed kernel, rather than a separate quoted mapping theorem:

$$
(\Delta+k^2)\Phi_k=-\delta,\qquad
(\Delta+k^2)(\Phi_k*(q\delta_\Gamma))=-q\delta_\Gamma.
$$

The sign is fixed by the outward flux of 1/(4π|x|) over a small sphere, whose limit is −1. In §5, zero extension from the exterior gives the opposite sign,

$$
(\Delta+k^2)W_+=q_+[p]\delta_{\Gamma_+},
$$

because the outward normal of the exterior domain on the obstacle is −ν_+. Thus W_+−p and −S_+q_+[p] have identical sources. This agrees with (2.41). The whole-interior conclusion S_+q_+[p]=p does not replace that condition by a boundary equation at an interior resonance.

## S4. Compact embedding and elliptic regularity

**Locations.** Hunter PDE Chapter 3, Theorem 3.45, printed pp. 73–74 / chapter PDF pp. 29–30, for W¹,p_0 compactness; Theorem 3.49, printed p. 76 / PDF p. 32, for Sobolev embeddings on a bounded smooth domain. Hunter PDE Chapter 4, Theorem 4.27, printed pp. 112–113 / PDF pp. 24–25; Theorem 4.28, printed p. 114 / PDF p. 26; and Theorem 4.31, printed p. 116 / PDF p. 28. Equations (4.34)–(4.35) and the surrounding standing assumptions in §4.11 specify the uniformly elliptic divergence-form operator.

**Needed forms.** A bounded open Ω⊂R³ has compact embedding H¹_0(Ω)→L²(Ω). On a bounded C^(m+2) domain, a weak zero-Dirichlet solution of −Δz=f with f∈H^m belongs to H^(m+2); the corresponding implication holds locally without a boundary condition in interior subdomains.

**Application checks.**

- In Theorem 3.45 use n=3, p=2, q=2<6=p*. The shell is bounded and v∈H¹_0(Ω). The energy identity in §1 bounds an L²-orthonormal eigenfunction sequence in H¹_0, contradicting compactness. This concerns the complete eigenspace and gives no multiplicity-one assumption.
- For regularity, write −Δv=k²v. Start with f=k²v∈L², apply Theorem 4.31 for m=0, then iterate: v∈H² implies f∈H², then v∈H⁴, and so on. The coefficients a_ij=δ_ij are uniformly elliptic and smooth; both separated shell walls are C∞. Sobolev embedding makes every derivative continuous up to the boundary, so v∈C∞(closure Ω) and q is smooth. One cannot start by assuming that f=k²v is already smooth.
- The estimates retain a ‖v‖_L² term. They are regularity statements for an existing weak solution, with no assumption that −Δ−k² is invertible. Full shell resonance is therefore allowed.
- In §2 the same interior iteration applies to the weak extension across the wall. Actual exterior sound-soft fields in §5 have smooth boundary traces and smooth coefficients. Boundary regularity is local: truncate outside a large ball, subtract a smooth lift of the artificial outer-sphere trace, and use the same zero-Dirichlet estimates. The artificial sphere is away from the obstacle and its trace is smooth by interior regularity.
- Theorems written for real-valued functions apply to the real and imaginary parts separately. No estimate upgrades the global zero extension W_+ itself to H² across its nonzero source wall.

## S5. Finite-group complete reducibility and multiplicities

**Locations.** EGHLSVY, Theorem 3.1 and its averaging proof, printed/PDF p. 33; Proposition 1.16, printed/PDF pp. 8–9; Corollary 1.17, printed/PDF p. 9.

**Needed forms.** A finite-dimensional complex representation of a finite group is a direct sum of irreducibles. Between nonisomorphic complex irreducibles every intertwiner is zero, and the endomorphisms of an irreducible are the scalar maps.

**Application checks.** In §4 the group is explicitly assumed finite only when multiplicities are discussed; E is finite-dimensional by S4; the coefficient field is C, of characteristic zero and algebraically closed. Maschke's averaging therefore applies. Schur's lemma is the additional standard input implicit in identifying a Hom-space dimension with a multiplicity.

The remaining identification is proved within the supplied argument: evaluation at ε_H gives

$$
\operatorname{Hom}_G(\mathbb C[G/H],V)\cong V^H,
\quad
v\longmapsto(\varepsilon_{RH}\longmapsto Rv).
$$

Well-definedness uses H-fixedness. Complete reducibility plus Schur's lemma then identifies this Hom dimension with the number of copies of V in C[G/H]. A G-equivariant injection into E forces the asserted multiplicity inequality. No separate Frobenius reciprocity theorem is required, and no compact-group or topological representation theorem is used for an infinite subgroup G.

## Archival status and remaining limits

The existing full CWGLS and EGHLSVY PDFs are retained in literature/papers; EGHLSVY's text extraction and the CWGLS p. 104 rendering were added during this audit. Source hashes, inspected page ranges and access status are recorded in [the archive note](../../literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md).

Hunter's PDE chapters were inspected online. Direct HTTPS curl downloads of Chapters 3 and 4 through math.ucdavis.edu failed with exit 35 / SSL_ERROR_SYSCALL; an HTTP attempt for Chapter 4 returned HTTP 502. Chapter 2 was read online but no successful download was obtained or claimed. These chapters remain an explicit full-PDF archival gap, not uninspected bibliography pointers.

Colton–Kress (1983/1998), McLean (2000), Costabel (1988), and the textbooks cited in Hunter are bibliography pointers here; their original book/paper pages were not inspected. CWGLS states the needed scattering theorems in the inspected text, but points elsewhere for some proofs. Hunter likewise states some higher regularity results with a textbook reference. This report checks the standard statements and their application, not the entire historical proof chain of each standard theorem.

For the five requested dependencies, the inspected forms support the specified uses after the connectedness restriction, FF4 conversion, regularity bootstrap and Schur-lemma dependency are made explicit. The unresolved source issue is local archival completeness for Hunter, together with the deliberately uninspected deeper textbook proofs. This does not certify the rest of the symmetry argument or change the unresolved status of general CB/SC.

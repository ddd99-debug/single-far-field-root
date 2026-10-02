# Sources, applicability and comparison with classical uniqueness

## Local frozen dependencies actually inspected

The authoritative local inputs T002.md and T002.refs/USER_TASK.md were read fully, and the root INPUT_MANIFEST.json was read. The initial attempt to read INPUT_MANIFEST inside T002.refs failed because the file is at workspace root; no missing input was presumed to be available.

Read C096 repaired STATEMENT.md and complete PROOF.md (Components 1–3, final statement), RESULT.md, topology_T001/ATTACKS_AND_FAILURES.md, DEPENDENCY_SCOPE.md, and lead/ESCAPE_ROUTE_SCREENING.md. The repaired T/P/G/F proof is evidence, not a verdict premise. T needs a shared open wall; P needs that geometry plus its actual edged port. Neither can be applied to strict separated nesting. G identifies the SC category, but the explicit example here directly proves its own SC conditions. F's shared-cylinder geometry is not reused. The full-spectrum and smooth trace principles in C096 P1/P2 are consistent with, and rederived in, the present shell setting.

No C095 response inverse, two-phase load, scalar resonator, topology surgery, small-slot convergence, shape derivative, or old spectral retuning result is used. Candidate E was not duplicated.

## Primary public sources downloaded and read

All downloads are confined to this author's downloads directory. These sources guide provenance and comparison; no unproved external uniqueness theorem is used as a black box in B-CN.

### Borges–Lai: the continuous-symmetry special case is already published

paper_id=BorgesLai_2020; arXiv id=2005.01541v1; theorem_id=Theorem 3.1. Carlos Borges and Jun Lai, *Inverse scattering reconstruction of a three dimensional sound-soft axis-symmetric impenetrable object*. Source: https://arxiv.org/abs/2005.01541 . Local PDF/text: downloads/BorgesLai_2005.01541.pdf and .txt. Read the forward definitions in Section 1 and the complete Theorem 3.1 statement/proof on manuscript pp.6–7.

Complete relevant source assertion in its setting: two sound-soft axis-symmetric scatterers with the same axis, taken as the z axis, whose scattered fields on an enclosing measurement surface coincide for one plane wave exp(ik x·d) with d!=(0,0,+1) and d!=(0,0,-1), must coincide. The physical exterior problem is Helmholtz with zero total Dirichlet trace and Sommerfeld radiation for the scattered field. In the paper's generating-curve description the surface comes from an open simple meridian curve ending on the axis. We use only real k>0 and full complex data, not the finite receptor vectors or multifrequency reconstruction algorithm.

The proof splits into every azimuthal order using the Jacobi–Anger plane-wave expansion, observes nonzero incident modes under oblique incidence, and obtains infinitely many independent Dirichlet eigenfunctions at one eigenvalue in a comparison domain. It contradicts finite-dimensionality. Its special assumptions matter twice: rotation preserves the comparison geometry, and nonaxial incidence gives nontrivial modal forcing. Removing either loses the proof. We do not import a claimed continuation through material or a nonnested common-fluid inference from this source: the present theorem is strictly nested, with equality only propagated through connected G2.

Therefore common continuous-axis uniqueness is not a new C097 result. B-CN is a finite-cyclic, explicit spectral-sector version of this standard mechanism, with all actual Cauchy data supplied. That is its mathematical relation to the literature; no worldwide novelty has been established.

### Ikehata: ordinary positive-supersolution bounds

paper_id=Ikehata_1912.05139; arXiv id=1912.05139; theorem_ids=Theorem 1.2, Proposition 1.1, Corollaries 1.2–1.3. Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*. Source: https://arxiv.org/abs/1912.05139 . Local PDF/text: downloads/Ikehata_1912.05139.pdf and .txt. The complete seven-page extracted article was read, including its proofs.

Complete relevant statement of Theorem 1.2: for a bounded C² sound-soft obstacle D in R^m, m=2 or 3, with connected exterior and closure contained in an open connected set Omega, if there is a real C² function v>0 throughout Omega satisfying Delta v+k0²v<=0, then its fixed-plane far field at any 0<k<=k0 uniquely determines D among such obstacles. Proposition 1.1 states that on bounded connected Omega such a positive supersolution at k0 exists exactly when k0²<=lambda1(Omega). The cylinder corollary uses a positive transverse first eigenfunction and k²<=lambda1 of that transverse domain; the slab version uses the corresponding interval eigenvalue.

The proof uses the ground-state transform div(v² grad(u/v))+(Delta v+k²v)v(u/v)=0 and a maximum principle or its energy identity. Thus positivity of the comparison function is a decisive extra assumption. It does not give a sector with arbitrary high centrifugal barrier on an electrically large region. Conversely, B-CN's sector bound requires exact finite symmetry and oblique forcing, assumptions absent from that theorem. The concrete pair at radius approximately 100/k is not justified by an ordinary small enclosing-ball bound. This is a mechanism comparison, not a priority claim.

### Colton: all-mode Rellich and historical many-incidence context

paper_id=Colton_MSRI47_2003; arXiv id=not applicable; theorem_id=Theorem 3.1. David Colton, *Inverse Acoustic and Electromagnetic Scattering Theory*, in *Inside Out: Inverse Problems*, MSRI Publications 47 (2003). Source: https://library.slmath.org/books/Book47/files/colton.pdf . Local PDF/text: downloads/Colton_MSRI47.pdf and .txt. Read Section 3's assumptions and complete Rellich proof, printed p.80.

Complete used crosscheck: a Helmholtz solution in a connected obstacle exterior satisfying the Sommerfeld radiation condition and having zero far-field pattern vanishes throughout that exterior. The proof projects on every spherical harmonic, uses the outgoing spherical Hankel radial solution and zero far field, then analytic continuation. PROOF.md Lemma 1 supplies that argument locally with the project's 1/(4pi) normalization.

The primary publisher record for Colton–Sleeman, *Uniqueness Theorems for the Inverse Problem of Acoustic Scattering*, IMA J. Appl. Math.31 (1983),253–259, DOI10.1093/imamat/31.3.253, is https://academic.oup.com/imamat/article-abstract/31/3/253/814585 . Its abstract identifies fixed-frequency finite-distinct-incidence uniqueness results. The full article was NOT downloaded/read, so no numerical incidence bound or theorem from it is invoked. This bibliographic record is provenance only.

## Exact comparison with the many-incidence Schiffer argument

Here is the classical mechanism restricted to the current safe smooth nested setting, proved rather than imported. Suppose two strictly nested materials had equal data for M distinct plane-wave directions at the same k. Each corresponding actual U1 restricts to a shell Dirichlet eigenfunction at k². These M restrictions are linearly independent: a finite linear combination zero on the shell continues to zero throughout connected G1, and its finite distinct-plane incident sum would be O(1/t) on every sufficiently distant ray. Choose one ray separating all directional frequencies; the mean-square calculation of PROOF.md Lemma 4 forces every coefficient to be zero. Therefore M independent incidents force at least M eigendirections. Infinitely many directions are impossible because each Dirichlet eigenspace is finite-dimensional. This is the finite-dimensional contradiction underlying Schiffer's method.

In B-CN, one measured fixed-p field supplies a dependent family of rotated copies because BOTH actual materials have the same finite rotation symmetry. Their coefficients and phases are fixed algebraic projections of that field. No new experimental incident wave or free wall load is added. Finite N alone would yield only a finite-dimensional requirement, which does not contradict an arbitrary resonant eigenspace. The additional calculation is the explicit sector coercivity mu_r²/R_L²: one of the sectors REQUIRED by the actual original plane cannot occur at k² when mu_r>kR_L. It is stronger than counting two or N eigenfunctions and permits any multiplicities in the other sectors.

For continuous axial symmetry one may choose arbitrarily large N, so the old arbitrary-size oblique-axis uniqueness follows. For finite N the criterion is conditional on electrical radius. Generic nonsymmetric shapes have no invariant sector; their exact two-wall work in Lemma 6 replaces the zero right-hand side. Axial incidence has P_r p=0 for r!=0. Neither case is resolved by this report. No uniform stability bound is inferred as incidence approaches the axis, symmetry is broken, or a high mode becomes very weak.

## Retrieval limitations

Several native theorem searches for oblique symmetry uniqueness, cyclic-sector eigenvalue bounds, and Schiffer's argument returned unrelated weighted Laplacian, periodic or electromagnetic theorems. None was used. Focused public searches located the primary papers above. The searches are targeted provenance checks, not a comprehensive novelty review. No private candidate or unpublished proof was uploaded; theorem queries were generic public mathematical statements.

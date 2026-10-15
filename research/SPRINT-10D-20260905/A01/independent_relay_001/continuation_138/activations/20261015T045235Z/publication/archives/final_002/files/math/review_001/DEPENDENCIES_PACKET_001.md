# C138 restricted algebraic-patch theorem — dependencies packet 001

Status: AUTHOR_CANDIDATE dependency boundary, frozen with statement/proof packet 001. No acceptance of this candidate is asserted.

## Exact imported C059 scope and bindings

The supplied local complete source is data/c138.refs/C059_P.md (including the appended certificate) and its proof body C059_P_BODY.md. Its statement is C059_S.md. The actual acceptance C059_ACCEPT.md and C059_DEPENDENCIES.json, request/response/final bindings, file index and returned C059_resp1_obj.json have been read. The source/binding checks are preserved in results/c138/SOURCE_CHECK_001.json.

The accepted scope is exactly C059 S(A)-(D). For this candidate the needed content is narrower: the coefficient-one full sphere expansion; radial identities; convergence with every finite derivative on punctured real space; its outgoing physical interpretation; and the other-concentric-sphere trace exclusion. No assertion about arbitrary inner zero walls is imported. The concentric exclusion is rederived in proof Sections 5-6 rather than widened.

The actual request binding records:

| Source | UTF-8 bytes | SHA-256 |
| --- | ---: | --- |
| C059_S.md | 3675 | 2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a |
| C059_P.md | 27005 | 21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93 |

The prior scoped report is not a proof of any new C138 line and is not submitted for reverification. C059's contextual external papers and rational growth certificate are not carrying dependencies of this candidate.

## Newly supplied proof obligations

| Item | Exact content | Proof location |
| --- | --- | --- |
| D1 | Exact positive finite polynomial for |h_l(A)|^2 at every l and A>0 | Section 2, equation (5), from its third-order ODE |
| D2 | Explicit all-degree coefficient bound and holomorphic continuation on C* x C | Section 2, equations (6)-(8) |
| D3 | No zero branch with meromorphic coordinates and a pole in t | Section 3, equation (9) and all Laurent-order cases |
| D4 | Algebraic nonconstant-t zero germ continues on a finite cover to a meromorphic radial pole | Section 4, finite exceptional set, monodromy and root bound |
| D5 | A smooth arc contained in a polynomial zero set supplies a suitable irreducible zero germ | Section 5, including equation (11) and the finite closed-cover argument |
| D6 | Constant radius is possible only at A | Section 6, full large-degree tail and Legendre orthogonality |
| D7 | Equality of far fields gives whole-wall zero trace and full rotational invariance, including q zeros and all components | Section 7 |
| D8 | An open algebraic Cartesian surface patch supplies a nonempty algebraic off-axis meridian arc after D's symmetry has been proved | Section 8 |

The elementary mathematical tools used in their usual exact senses are: power-series calculus and uniform holomorphic convergence; one-variable identity and removable-singularity theorems; implicit function theorem; factorization and the Euclidean algorithm for polynomials over C(t); finite-cover path lifting and finite permutation monodromy, with the application explained in Section 4; elementary polynomial root bounds, proved there; finite closed covers of a real interval; integration by parts, interior elliptic regularity and analyticity for constant-coefficient Helmholtz via its harmonic lift; uniqueness of smooth ODE flow; spherical-harmonic/Legendre completeness. No advanced compact-normalization theorem is needed, and no undeclared meromorphic-end assumption is applied to general smooth walls.

## Excluded dependencies and limitations

C137 is not a dependency. Its accepted local reference-kernel certificate is not used as a nonperturbative wall exclusion. The helper's averaged stream sign, small-A scaling, finite exact algebra checks and unproved all-A axial/current inequalities are not premises. The full proof of the modulus identity used from its research was included explicitly in Section 2.

COORDINATOR_ALGEBRAIC_BRIDGE_003.md contributed the finite-cover argument now checked and incorporated into Section 4. COMPLEX_ESCAPE_OBSTRUCTION_001.md is the author precursor of Sections 2-3. These research notes are provenance, not separate black boxes. The coordinator's report of C041 phase027 NOTE3 is method ancestry only; that file has not been read outside this workspace, and finite point-source independence is not substituted for an infinite-tail proof.

The unrestricted T_sph remains unresolved. The precise missing implication in the common-factor route is that a general smooth closed wall's complex zero germ must have an end excluded by Section 3, or some other exact contradiction. Neither local analyticity nor entire growth proves that implication.

No independent verifier has been called by this author. The coordinator controls the single permitted native review after the helper has actually returned. This packet is ready for that separate review only when the accompanying immutable hash binding and role-status release are present.

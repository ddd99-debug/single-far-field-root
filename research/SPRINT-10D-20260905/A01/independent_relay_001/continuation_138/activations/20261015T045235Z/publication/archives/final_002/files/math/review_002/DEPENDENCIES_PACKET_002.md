# C138 unrestricted T_sph — dependencies packet 002

Status: AUTHOR_CANDIDATE. This is the dependency boundary for the full new statement/proof packet 002. No verification of packet 002 is asserted here. RH_MODE=RETHLAS_ONLY; all allowed historical sources are inside this workspace.

## Accepted source used, with exact limited scope

The complete supplied C059 statement and proof were read, including C059_P_BODY.md, actual acceptance, dependencies, request/response/final bindings and returned report. The source-check record is results/c138/SOURCE_CHECK_001.json. The exact request-bound sources are:

| Local source | UTF-8 bytes | SHA-256 |
| --- | ---: | --- |
| data/c138.refs/C059_S.md | 3675 | 2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a |
| data/c138.refs/C059_P.md | 27005 | 21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93 |

Imported content: the coefficient-one full sphere response (1.3); convergence with every fixed finite derivative on compact punctured real subsets; satisfaction of Helmholtz and the outgoing radiation condition; its identification with the physical sphere scattering field; and exclusion of a different positive concentric whole-zero sphere. The radial formulas, complex convergence and concentric exclusion are explicitly rederived in proof Sections 1-2 and 9. C059 excludes only other concentric spheres, not an arbitrary inner wall. No such wall exclusion is imported or inferred from its old verdict. Its broader contextual citations and rational certificate are not carrying dependencies here. No C059 re-verification is requested.

## Previously reviewed C138 content and separation

Packet 001's exact algebraic-open-meridian-patch theorem and physical algebraic-boundary-patch consequence received an actual native correct verdict at 2026-10-15T06:05:20Z, with critical_errors=[] and gaps=[]. The returned API response SHA-256 is 4ac15e05aa549dad901442496e6469505678036ece60d7da76a962cbd78feb30; its request and return bindings are in results/c138/review_001. That verdict does not cover the new analytic-curve argument or T_sph. Packet 002 reprints the full estimates and physical chain it shares with 001, rather than using an acceptance label to conceal any needed proof. The packet 001 files, request, report and hashes remain unchanged.

## New obligations proved within packet 002

| Obligation | Exact content | Proof location |
| --- | --- | --- |
| N1 | Positive finite modulus polynomial for h_l(A), all-degree coefficient estimate and complete holomorphic-series bound K_A | Sections 1-2 |
| N2 | Both correlated phase identities and their local t bound and linear imaginary-part bound | Section 3 |
| N3 | Finite local analytic branches; closed pure one-dimensional part of a proper two-variable analytic zero set; closed connected component carrying the germ | Sections 4 and 8 |
| N4 | Compact disk maximum principle with every added t=0 end assigned comparison value zero | Section 5 |
| N5 | Tanh comparison gives |t|<=8L/pi without a proper projection | Section 6 |
| N6 | Positive fiber suprema attained; upper semicontinuity including empty fibers; harmonic comparison with a closed-disk neighborhood and explicit dilation limit; bounded subharmonic Liouville; constancy on the connected curve | Section 7 |
| N7 | Constant positive common-zero radius equals A using all large angular degrees | Sections 8-9 |
| N8 | Physical exterior comparison, whole-boundary Cauchy uniqueness, rotation tangency at every point and global symmetry | Section 10 |
| N9 | A smooth wall has an off-axis regular meridian point; local analyticity follows from a real field combination; complexification gives the actual common-zero germ; contradiction with strict inclusion | Section 11 and final theorem |

## Foundational results used in their precise senses

The following are classical elementary analytic/PDE tools, not imported new research-paper assertions. Their assumptions and uses are explicit. There is no paper_id, theorem_id or arXiv identifier because no external research-paper theorem is used as a black box.

1. **Holomorphic function theory.** A locally uniformly convergent series of holomorphic functions is holomorphic and its derivatives converge locally by Cauchy integrals. A one-variable holomorphic function whose zeros accumulate inside its domain is identically zero. Bounded isolated singularities are removable. A nonconstant holomorphic map to C is open; its modulus cannot have an interior maximum. A harmonic function on a simply connected disk has a holomorphic harmonic conjugate. Entire bounded holomorphic functions are constant. These apply only on their stated nonzero-t domains, branch disks or ordinary mu disks.
2. **Implicit functions and local roots.** A real analytic scalar function with nonzero gradient has a regular real analytic zero curve locally; a simple root of a holomorphic equation depends holomorphically on its parameter. The argument principle counts roots and their power sums by contour integrals. Finite permutation monodromy is removed by a finite power substitution. Section 4 derives the needed local analytic branch and purity facts using these tools; no global normalization theorem or finite-degree global projection is assumed.
3. **Subharmonic theory on C.** An upper-semicontinuous, locally upper-bounded extended-real function, not identically -infinity, is subharmonic when it satisfies disk harmonic comparison (equivalently the sub-mean inequalities). Its distributional Laplacian is a nonnegative measure; the Jensen/Riesz formula expresses increments of circle means by the radial integral of that measure. Section 7 proves the requisite comparison, including continuous closed-disk harmonic majorants by uniform dilation approximation, and recalls the short Liouville deduction from that formula. Pullback of log modulus of a nonvanishing holomorphic function is harmonic; the Laplacian of the squared norm of a holomorphic branch is four times its squared derivative norm. These statements supply the strict comparison contradiction in Section 5.
4. **Constant-coefficient elliptic regularity and continuation.** A distribution solving (Delta+k^2)w=0 on an open real set is smooth there. Its lift w(x)exp(ks) is harmonic in one more variable, hence real analytic. An analytic solution vanishing on a nonempty open subset of a connected domain is identically zero. The local zero-extension argument needs both zero Dirichlet and Neumann data on a smooth patch; Section 10 checks these interface terms and uses no analytic-boundary assumption.
5. **Exterior acoustic uniqueness and trace operations.** Outgoing Helmholtz fields outside a ball admit outgoing spherical-harmonic expansions. Their far-field coefficients determine these expansions; zero far field gives a zero exterior field. Smooth sound-soft scattering solutions have the boundary traces used here. The corresponding C059 expansion and estimates are supplied in full locally. Legendre and spherical-harmonic orthogonality/completeness identify trace coefficients. These are applied in connected G_D only; c in D excludes the singularity from that comparison domain.
6. **Smooth geometry and ODE flow.** A smooth tangent vector field on a compact smooth boundary has a complete flow agreeing with the ambient flow by uniqueness. The rotational field therefore preserves every boundary component. A transverse intersection with a meridian half-plane gives a smooth regular curve; the analytic implicit-function argument then supplies the local analytic parametrization. No topological assertion forcing a radial graph is used.

## Provenance, excluded premises and reproducibility

The precursor notes COMMON_CURVE_RIGIDITY_CANDIDATE_001.md and COMMON_CURVE_MAXIMUM_AUDIT_001.md are author research. Coordinator notes COMMON_CURVE_TEST_004, ENTIRE_RADIAL_TEST_005 and CENTER_END_TEST_006 prompted the two-phase and center-end analysis. Every carrying argument is included in the proof packet, so those notes are provenance, not separate assumed results. The coordinator's finite-cover algebraic argument and C041 finite-source ancestry are not needed for the new common-curve rigidity proof. No global novelty claim is made.

C137's local reference-kernel certificate is not a dependency. The helper's positive adjacent phase coefficients, averaged stream collar sign, small-A exact scaling and rational tests are preserved separately but are not hypotheses of this proof. The all-A stream/current sign remains unproved and is not substituted by an unnamed constant. No assumption excludes isolated zeros, multiple zeros, axis singularities, center ends, branching or infinitely many sheets.

Native memory initialization and theorem retrieval were denied once earlier; their denials remain preserved and were neither bypassed nor retried. They are operational facts, not mathematical verdicts or proof dependencies. Ordinary research saves remain authorized. No new model, helper, Horizon, Git write, configuration change or author verifier call is part of this packet.

The exact task and recovery prompts are bound separately. Reproduction requires the three frozen packet files and the explicitly named local C059 source/bindings; no hidden history is necessary to reconstruct the argument. The author requests fresh full-chain independent review, especially the global component selection and Sections 5-7, before any target acceptance. General N/CB uniqueness and formalization remain outside this packet's conclusions.

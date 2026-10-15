# C137 dependency boundary and precise historical comparison

Evidence status: REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong in native run 20261015T034829Z_009ff7db7299; no subtheorem acceptance is inherited from that review. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. The original complete task is separately preserved in ORIGINAL_TASK.md; the mathematical theorem is STATEMENT.md. REPAIR_002.md records the precise definition repair and preserved rejection.

## Load-bearing dependency map

| Object used | Exact scope | Where it is paid |
|---|---|---|
| Sobolev trace, compactness and Dirichlet regularity | Bounded smooth domains; zero whole-boundary trace for the H2 upgrade; no exclusion of any eigenvalue | PROOF Lemma 1: flattened difference quotients, Fourier trace/compactness and the explicit curvature/divergence H2 and normal-trace constants |
| Full reference Dirichlet spectrum and reduced inverse | Ordinary unweighted L2 for A_0 alone; every mode at k^2 is included in Pi_0 and set to zero in R_0 | PROOF Lemma 1, complete compact positive inverse and fixed g0>0, with explicit C_R |
| Full spherical outgoing DtN | Three dimensions, real k,R>0, every integer l>=0 and -l<=m<=l, H1/2 to H-1/2 | PROOF Lemma 2, finite radial formula, positive square recurrence, Wronskian flux, whole-series convergence and outgoing layer realization |
| Fixed exterior invertibility | Smooth connected truncated own exterior, zero trace on the entire inner obstacle, full outgoing outer DtN at any k>0 | PROOF Lemma 2, coercive shift, explicit finite-rank Fredholm reduction, injectivity by the whole imaginary form, zero extension and continuation |
| Reference annihilator | The entire eigenspace of one actual confocal reference shell with the stated real alpha_i,s_±; arbitrary fixed d and v perpendicular to d | PROOF Lemma 3 reconstructs K preservation, both correlated-source Green formulas, whole-space gluing, Cayley–Hamilton and exact Q_0p=gamma p |
| Coefficients and actual eigenfunction control | Smooth global F, delta<=1/2, then C_ell d_A<=1/2; no self-adjoint assertion for A_F in ordinary L2 | PROOF Lemma 4, direct Jacobian/inverse/derivative estimates, d_A<=128delta and fixed R_0 decomposition |
| Complete source estimate | Both actual conormals belong to the same e; complete walls, high finite kernel derivatives, positive point/wall separation | PROOF Lemma 5, true normal times true area, BOTH terms in (5.3), H2 to H1/2 to L2 normal traces |
| Original-plane response | Exactly coefficient-one exp(ik d dot x), F identity near the outer sphere, no equal-data hypothesis | PROOF Lemma 6, full load (partial_R-Lambda_out)p, explicit L_p, Neumann bound using M_ext and C_ext |
| Physical source/field bridge | Smooth strictly nested actual pair with connected own exteriors and full complete far fields | PROOF Lemma 6, complete outgoing Rellich, shell restriction, signed source distributions and entire outgoing uniqueness; no removal of hidden fluid |
| Actual nonconfocal at-least-threefold resonant family | Fixed original k,d; special reference explicitly c=0, alpha_i=0, s_-=rho^2, s_+=4rho^2; reflection/permutation invariant inner radial deformation, full physical geometric scaling and fixed spatial cutoffs | PROOF Lemma 7: full angular/radial reference spectrum, parity projections, all-test eigen-equations, weighted Rayleigh quotient, explicit C_F and t_* |

The Hilbert coercive-form fact is proved using Riesz representation, closed range and the adjoint. The compact Fredholm step is explicitly factored into a Neumann-invertible operator and a finite-rank block; it is not assumed as an exterior scattering theorem. The compact self-adjoint spectral argument and full angular/radial completeness are given in the proof. No external abstract is used as a substitute for these steps.

## Complete standard source identity used, with original identifiers

For every integer l>=0 and real z>0, the outgoing spherical Hankel function is

    h_l^(1)(z)=(-i)^(l+1)e^(iz)/z sum_(j=0)^l
                        [(l+j)!/(j!(l-j)!)](i/(2z))^j,
    |h_l^(1)(z)|^2=z^-2 sum_(j=0)^l
                        [(2j)!(l+j)!/(2^(2j)(j!)^2(l-j)!)]z^-2j,
    Im(conjugate(h_l^(1)(z)) h_l^(1)'(z))=z^-2.

Source: NIST Digital Library of Mathematical Functions, Chapter 10, spherical Bessel functions; paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. Primary pages actually read: https://dlmf.nist.gov/10.49 and https://dlmf.nist.gov/10.50. The conjugated square is used only for real positive z, not arbitrary complex arguments. PROOF (2.1)–(2.3) derive all of these identities from the radial equation and the displayed finite polynomial. The outgoing normalization, radius scaling and surface Sobolev convention are fixed there. The source is a standard formula check, not the only justification of a load-bearing PDE result.

The outer coordinator's direct TeX fetch returned 403, recorded in data/c137.refs/DLMF_SOURCE_NOTE_003.md. No successful downloaded TeX corpus is claimed, and no retry or bypass is used. The author's web background search returned, among other leads, a two-dimensional elastic/acoustic DtN paper (arXiv:1609.00583); its problem is not the present three-dimensional Dirichlet obstacle problem, its full proof was not downloaded/read, and no result from it is imported. Other search abstracts and the broad elliptic lecture-note results are discovery leads only. The self-contained proof is the carrying evidence.

## Exact C136 boundary

The fixed accepted packet is at commit 57502bb80d840f137bd51ef540066b5e5cbd50a4, under

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_136/activations/20261014T200122Z/publication/archives/candidate_001/files/math/

Its STATEMENT_PACKET_001.md, PROOF_PACKET_001.md and DEPENDENCIES_PACKET_001.md are fully supplied and fully read in data/c137.refs/. Their exact hashes are in SOURCE_BINDINGS_001.json and checked in SOURCE_CHECK_001.json. The actual response and unchanged-packet binding at 548303f4b1615bdeb6a3f3c0b7d6b4e4f83727ec were read. The real verdict is correct only for that complete confocal statement.

The relevant complete reference assertion is: on every shell between two strictly nested confocal ellipsoids with s_-+alpha_i>0, the polynomial-coefficient K preserves the full complex Dirichlet k^2 eigenspace E; the complete outer-source map satisfies K g_e=g_(Ke); for its whole characteristic polynomial P of degree m and every unit v perpendicular to the original d, Q=partial_v^(2m)P(K) annihilates all g_e and satisfies Qp=(2m)!(-k^2)^m p. There is no simplicity or source-map injectivity assumption, and no resonance is excluded. This is precisely the statement reconstructed in PROOF Lemma 3, including the inner source used for gluing and the material-normal signs. It is not inferred merely from the old response.

C136 PROOF.md §§8A–8D at 44bd11accd5bd4da29bae6a061c21209e76db2e0 were read as AUTHOR_RESEARCH. None of their general-wall defect estimates or moving complement inverse is a premise here. This proof does not set the old double-layer defect to zero: it computes an exact different source difference (5.3), retaining its two complete terms.

## Directed historical comparison, not broad novelty or proof import

All fourteen entries in data/c137.refs/SOURCE_BINDINGS_002.json match their supplied byte counts and SHA-256, recorded in SOURCE_CHECK_002.json. The statements/results listed below were actually read in full. The historical proof files are supplied but not imported; no status is promoted from a result summary. In particular C023/C043's proofs were not read and are not dependencies.

| Record and exact delivered scope | Relation to this candidate |
|---|---|
| C012_STATEMENT: every solid-ellipsoid Dirichlet eigenfunction has a global regular extension; its physical conclusion requires the entire closed solid ellipsoid to lie in the actual fluid | The confocal K/boundary algebra is reused through the fully reconstructed C136 argument. No solid extension through the hidden inner material is used. |
| C020_RESULT and DEPENDENCIES: a six-control actual double-wall/triple-eigenvalue family conditional on a complete first field W; full source moments; specified flat/dipole obstructions and a local plane endpoint exclusion | Actual multiple-resonant geometric families and local plane exclusion are not claimed as globally new. The present family is defined independently, and its strict interval is paid by the explicit full-source and unit-plane response budgets. Unread C020 proofs are not imported. |
| C023_S and RESULT: finiteness of each complete actual fixed-plane obstacle fiber in the stated broad smooth class | This is a finiteness scope, not a claim that each fiber is a singleton. It supplies no premise for the local quantitative source estimate here. Its proof has not been reaudited in C137. |
| C043 phase031 S/RESULT: actual unnormalized H1 gap and uniqueness of sufficiently small-capacity references against all admissible competitors, with an existential threshold | It already provides a different smallness uniqueness mechanism. This candidate claims neither qualitative openness nor smallness arguments as new; its hypotheses are a specific reference C4 neighborhood with a full resonance budget, not small capacity. |
| C043 phase032 S/RESULT: conditional positive-capacity zero-volume inner-limit field/source convergence and capture of two nonzero actual sources under an assumed pair sequence | It is a different conditional limit mechanism. No sequence-existence or compactness implication from it is used here. |
| C048_S: aligned nonround confocal prolate whole-plane exclusion including common external obstacles; excited nodal design and positive-aperture nonattainment | The overlapping confocal exclusion is reuse. This theorem does not claim the common-exterior-obstacle extension, and its calibrated nonconfocal pair is separately proved. |
| C106_CALIBRATION_CONFOCAL_STATEMENT: aligned confocal prolate all-resonance exclusion with complete high angular modes; full-device outgoing-feedback identity | The confocal/high-tail diagnostic is reuse; its exact separated field proof is not imported. The current full DtN retains all angular degrees on a containing sphere while the actual inner wall is nonconfocal. |

The exact refs and repository paths of these comparator texts are in SOURCE_BINDINGS_002.json; C012/C020/C048/C106 entries are bound at 3de7b9a1c6c6122a311a12768fd0a25bb47a7029, C023/C043 at e033c81f139f572fd8e09969dd8c5fcd89bba31f. No worldwide priority or whole-library comparison is asserted.

## Constants and evidence exclusions

The only inverse operators in the certificate are R_0 on the FIXED reference complement and mathcal B_0^-1 for the FIXED full outgoing exterior. For the calibration reference explicitly choose c=0, alpha_1=alpha_2=alpha_3=0, s_-=rho^2 and s_+=4rho^2. Only with this specified normalization is K_0=Delta_S2 in the displayed special formulas. The full kernel is exactly three-dimensional, K_0|E_0=-2I, P_0=(z+2)^3, and the full reference spectral gap is bounded below by 1/(2rho^2); the spectrum is proved by all-degree radial comparison, not a selected-mode assumption. The deformed eigenspaces retain every additional mode if one appears.

The normalized special source operator is Q_0=partial_v^6(K_0+2)^3 and gamma=-720k^6. Since p(0)=1, Psi(z)=-[partial_v^6(K_0+2)^3Phi_k(.-z)](0)/(720k^6). Its order is at most 12, and its z-gradient uses at most 13 separated-kernel derivatives. M0,M1 are defined from this very Psi; epsilon_src,C_src,C_hat,delta_* and t_* are recomputed through their displayed definitions for this reference. Their finiteness and strict positivity where required use the unchanged arguments, not old unspecified-parameter constant values. Geometric quantities, A_0,E_0,g0,C_R and M_ext depend on the same actual domains and do not acquire a common-alpha shift. The general confocal part keeps arbitrary original alpha_i,s_± and the full characteristic polynomial; it is not restricted to alpha_i=0.

No desired source distance, pure-plane separation margin, unknown actual-field norm, moving internal spectral gap, arbitrary Cauchy-propagation bound, or radiation-only shell norm is a constant. The trace norm C_S has the explicit fixed collar bound (2.6). Kernel maxima M0,M1 have the explicit finite derivative formula (3.5) and a positive point/wall separation. C_F is the C4 norm of specified compactly supported spatial functions, independent of spectral differentiability.

All-parameter analytic proofs are in PROOF.md. No mathematical computation, floating-point scattering, optimization or scan was needed or run; the filesystem hash checks are provenance checks only. There is no computed PDE certificate or evaluated numerical threshold. No Horizon, Lean build or axiom audit was run or claimed. Native memory initialization and native theorem search were rejected once; RUN_NOTES.md preserves the actual returns. No tool rejection is interpreted as a false mathematical claim.

## One remaining general arrow

For an arbitrary original admissible strictly nested pair outside the paid neighborhood, exclude e in the full Dirichlet shell kernel with S_+partial_nu+e=p on D_+. That general source separation is not proved here; N/CB remain open. Independent validation of this local packet is a separate evidence requirement, not an inferred mathematical conclusion.

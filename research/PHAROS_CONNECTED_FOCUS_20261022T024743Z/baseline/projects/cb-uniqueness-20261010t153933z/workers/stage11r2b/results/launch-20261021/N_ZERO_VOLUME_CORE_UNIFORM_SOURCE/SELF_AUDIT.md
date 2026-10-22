# Whole-object author audit

Execution backend: PHAROS. AUTHOR_UNVERIFIED.
This is an author check, not a verifier verdict or independent acceptance.

## Mathematical checks

| Obligation | Where paid and checked |
| --- | --- |
| Actual norm and anti-dual | S.md fixes the full ambient H^1 norm and V_B' norm; all inverse bounds use them |
| Whole inner zero trace | P1 proves its equivalence to material-zero extension, using individual charts only |
| No uniform extension hypothesis | Compactness and traces are on the single fixed ball after zero extension |
| Full outgoing sphere | P2 includes every degree/multiplicity; denominators are nonzero by the radial Wronskian |
| Low modes and resonances | Finite low denominators are kept; no inner Dirichlet eigenvalue is excluded |
| High modes | The reversed finite radial polynomial gives the O(1/l) multiplier remainder, not a finite-mode substitute |
| Fixed coercivity | P3 proves a_0 coercive on ALL H^1(D_L), before V_B is chosen |
| Complete compact remainder | Volume Rellich and gamma' R_k gamma give a fixed compact H->H' operator |
| Gårding estimate | P3 derives the L^2 compact remainder bound by a normalized contradiction, with constants independent of B |
| Onto the entire anti-dual | Individual Fredholm index zero plus full outgoing injectivity gives isomorphism, not only one-load solvability |
| Uniformity rather than individual inverses | P5 negates one neighborhood/one bound, constructs shrinking neighborhoods and normalized almost-null vectors, and obtains a contradiction |
| Radiation limit | Nonnegative diagonal flux makes each FIXED limiting trace coefficient zero; no false uniform positive lower bound over l is used |
| Outer conormal gluing | Fixed global tests off K include those crossing S_L; zero trace alone is never treated as zero Cauchy data |
| Limiting domain | The weak vector solves on the fixed entire R^3\K after zero extension; it is never assigned to V_K |
| Connected complement | Used only after the global weak equation is justified, to propagate the exterior zero set |
| Zero volume | Used after continuation to conclude that the ambient weak vector is zero a.e. |
| Concentrated gradients | The full fixed Gårding/compact form argument is applied after weak-limit vanishing |
| Same original forcing | P4 derives ell_p from partial_r(U-p)=T_k(U-p); p retains coefficient one |
| Whole source and sign | P6 derives +(partial_nu_B U_B)dS on every wall component, with exterior normal -nu_B |
| Global H^(-1) source budget | A fixed chi and full ambient H^1 norm give the bound, before any competitor is chosen |
| No smallness invention | The common bound is finite but not claimed small |
| No screen-limit invention | No common capacity trace, V_K limit, strong H^1 convergence, or strong H^(-1) convergence is asserted for arbitrary confined obstacles |
| Complete FF4 | The consumer uses zero full far field of an outgoing difference, and all harmonic coefficients, not finite moments |
| Original field identification | Rellich and actual connected G_A give equality on the seed collar; all later fields are limits of actual u_B |
| Hidden fluid | Off-K compact sets are eventually physical fluid of B_j; finite-j equality on an inaccessible G_B_j\K component is not assumed |
| Independent reference information | (C1)-(C2) are supplied before B; no unknown B norm or data-equality reformulation is used to manufacture them |
| Ambient nonextension | (C2) concerns H^1 on a bounded ball through K, not global integrability of p |
| Whole continuation domain | H_A is single-valued and solves on all G_K, or all the exactly specified connected Omega containing O\K |
| Conditional consumer | A hypothetical matching sequence produces an ambient H^1 extension, contradicting precisely (C2) |
| Source preservation in the consumer | T_B_j and fixed T_A remain complete; a possible weak residual source on K is not deleted |

## Stress tests and limits

1. A positive-capacity disk can allow both shrinking balls near one point
   and approximations retaining the whole disk. The theorem permits
   different limits; uniform boundedness does not select a boundary
   condition. This remains consistent with the completed reuse screen.

2. Merely assuming each B has an inverse is insufficient. The new
   normalized almost-null argument explicitly quantifies over obstacles
   in successively smaller neighborhoods. It uses no common charts or
   fixed topology, so thin handles and arbitrary individually smooth
   geometry are included in its stated class.

3. Radiation weights can tend to zero in high angular degrees. The
   proof uses their strict positivity only coefficient by coefficient,
   then pays all remaining gradient energy with the coercive compact
   form. It never treats outgoing flux as a uniform H^(1/2) norm.

4. A zero outer trace alone would not allow continuation by zero.
   Equation (5.4) includes sphere-crossing tests and hence supplies
   the missing weak conormal identity. The same issue is checked
   in the fixed-B injectivity proof.

5. Zero volume is not capacity zero and is not removability for arbitrary
   Helmholtz fields. The source supported on K may be nonzero. The
   zero-volume step acts only on an already zero-off-K ambient H^1
   homogeneous almost-null limit, after connected-domain continuation.

6. If the supplied continuation has a jump across a smooth part of K,
   finite energy measured separately away from K does not by itself
   make it ambient H^1. Conversely, being undefined on K or having a
   named complex cut does not prove such a jump. The consumer uses
   the exact ambient extension condition, so neither substitution
   enters.

7. The consumer requires no convergence to U_K or W_K. C043 phase032's
   actual mass/mask/strong two-source theorem is not silently transplanted
   to the arbitrary confined family. Smooth-reference W is not screen W.

8. C142 exact arbitrary-ellipsoid uniqueness already includes oblate and
   triaxial references at every original k,d. The scoped source provides
   an off-focal-disk continuation but not the non-H^1 input used here.
   This packet does not repeat its uniqueness proof or announce a new
   perturbative reference family from that missing input.

9. The prolate focal segment has zero capacity and was already covered
   by round24. No new prolate application is counted. R019's disconnected
   original-p examples are not excluded by a theorem requiring complete
   confinement and an independently nonextendible reference field; no
   donor material or remote source is dropped from them.

## Administrative checks and status

The C043 S/P bytes were compared exactly with both req1 fields;
their hashes and original response hashes agree with the source card.
C142 S/P/actual-response hashes agree with its actual acceptance.
The original source/review paths and honest reading ranges are in
SOURCE_SCOPE.md. Such bindings are document identity, not proof.

All new theorem steps are internal to this complete author object.
No fact_submit, gate replay, new actor, mathematical computation,
private sibling memory access, root-control/Goal change, old source
edit, or external publication occurred. The native GM proof_attempt
will contain the entire five-document object, and its exact readback
will be checked. A natural timestamped report is required before
this round ends; HANDOFF.json records its completed path and IDs.

Author verdict: no carrying gap identified in (U), (P), (S), or the
conditional consumer (C) after the above checks. This is not an
accepted fact. The unproved physical application input is (C2), or
its fixed-domain counterpart, for a new reference family. General
CB/SC remains open.

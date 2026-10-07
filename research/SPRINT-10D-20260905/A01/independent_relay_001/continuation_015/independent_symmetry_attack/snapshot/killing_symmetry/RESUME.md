# Resume / bounded handoff

Status: complete author-side proof candidate for the C015 Killing-symmetry auxiliary task. No native verifier or Lean run. Original inverse-obstacle Goal remains unresolved.

## Files

- STATEMENT.md: exact hypotheses, four-way equivalence, finite covariance, bounded-flow classification, scope.
- PROOF.md: full proof, exact outgoing coefficient, C-infinity boundary zero extension, complete flow, phase and center checks, exact counterattacks.
- SOURCES.md: primary-source theorem quantifiers, translation convention, explicit standard-dependency ledger and retrieval limits.
- RESEARCH_NOTES.md: actual derivation hazards, attempted counterattacks, non-overlap with root's further data-center work.
- FROZEN.sha256: hashes of these five substantive files, generated after the final author-side readback.

## Main result to verify

For a nonempty bounded sound-soft C-infinity open obstacle D with connected exterior, one fixed k>0 and d in S^2, and exactly p=exp(ik x dot d), let F be the full complex far field. For real X(x)=omega cross x+b with omega cross d=0, put beta=b dot d. Then

    L_omega F+ik(b dot eta-beta)F=0 on S^2

if and only if the complete flow of X preserves D. Equivalently W=(X dot grad-ik beta)U vanishes in the exterior, or X dot nu vanishes everywhere on the boundary.

The derivative field is genuinely outgoing. The proof does not divide by q at its nodes and does not require analytic boundary, connected D, connected boundary, or an interior spectral nonresonance assumption.

For phi_t x=R_t x+a_t, exact active-obstacle covariance is

    F_{phi_tD}(eta)=exp(ik[t beta-a_t dot eta])F_D(R_{-t}eta),

with derivative at zero equal to minus the proposed operator.

Boundedness excludes nonzero translations and nonzero screw pitch. Nontrivial possibilities are pure rotations about one line parallel to d; a transverse b records an off-origin axis. The real infinitesimal stabilizer has dimension at most one.

## Critical review targets

1. PROOF.md (1)-(8): physical full-boundary representation and exact smooth expansion justify the rotational derivative despite its growing coordinate coefficient.
2. Section 3: zero extension supplies boundary Cauchy uniqueness for C-infinity, and only density of q!=0 is used.
3. Section 4: compact boundary plus inverse flow upgrades tangency to full preservation of the open D, including disconnected boundaries.
4. Equations (16)-(22): same coefficient-one incidence, active transformation sign, screw decomposition and center phase.
5. Section 7: disconnected-exterior cavity is an assumption countertest, not an admissible counterexample; no inference from trivial stabilizer to uniqueness.

## Literature boundary

The related generalized Karp theorem read in primary form quantifies over all observation and all incidence directions. It is not the present single-incidence converse. The translation source is two-dimensional and used only for convention comparison; all three-dimensional covariance calculations here are supplied in the proof. See SOURCES.md for exact links and reading scope.

## Unproved / out of scope

No claim is made that any two different admissible obstacles with the same far field are related by a Euclidean flow. No unrestricted uniqueness conclusion, nonrigid-family exclusion, arbitrary finite-symmetry converse, or terminal original-problem result follows. The root's separate data-defined-center and finite-orbit analysis has not been included or assumed.

Only this private runtime directory was written. The C014 halfspace and concrete-ball packages remain frozen and unchanged.

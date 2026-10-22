# stage11r2n — controlled round04 report

Report stamp: 2026-10-14 11:41:38 UTC, from the native UTC clock.
Project cb-uniqueness-20261010t153933z; activation 20261014T075449Z.
Mandatory report: worker_report/stage11r2n/20261014T114138Z.md.
The current-stage authors/N/round04/ROUND_REPORT.md copy is identical.

**AUTHOR_UNVERIFIED. General N/X/CB/SC remain independently OPEN.**
Zero fact_submit calls, zero new accepted facts, no helper/child,
and no independent or native review of this round04 object.
This is the requested bounded author return, not stage closure,
Goal completion, a reset, or an automatic start of another round.

## Work completed

The complete integrated candidate is STATEMENT.md (332 lines,
13728 bytes) plus PROOF.md (1049 lines, 48703 bytes).
WHOLE_THEOREM.md contains both complete bodies with their status and
predecessors (1395 lines, 62889 bytes). FIRST_FORMULA.md was saved
early with substantive carrying calculations, before the whole proof.

1. Reconstructed the original \(a\)-weighted residual internally,
   including the entire-\(\mathcal E\) minimizer's existence and
   uniqueness, bounded \(\psi_a\), strict gap \(\delta_a^2>0\),
   \(F_a(\mathcal E)=0\), and \(F_a(p)=\delta_a^2\). The proof uses
   the accepted nonconstant physical conormal phase and the same
   coefficient-one plane, without a global argument of \(U\).

2. Proved the complete positive-measure \(H^1\) trace bound, extension
   independence, literal all-\(H^1\) source functional, and compact
   ambient \(H^{-1}\) source. Recovered the already accepted amplitude
   \(s^2\) ball bound and used it for the actual source's absolute
   Green integral and local \(h(1+|\log h|)\) modulus. The actual
   outgoing response is continuous at every outer-wall point,
   including \(r=0\). No global \(C^1\) claim or \(f_\mu\) substitution.

3. Kept the complete source Green law, both weak conormals, the
   actual outgoing DtN work, all eigenvalues below and above \(k^2\),
   the entire resonant space, and the real outer boundary lift.
   The reduced inverse is explicitly signed; no lower mode is deleted.

4. Derived the entire closed-shell regulator measure from
   \(H_\varepsilon(t)=t\arctan(t/\varepsilon)/2\), obtaining
   \(m_\varepsilon\to(\pi/4)\sigma\).
   Both wall terms and the full regular-sheet measure remain.
   Critical strata are handled through the accepted complete amplitude
   law and an actual-field chain calculation, not a regular-node-only
   model. The regulator is not zero extended.

5. Proved a uniform positive form estimate and extended the limits
   to every fixed \(H^1\) function by density and weighted
   Cauchy–Schwarz. Expanded the exact square independently:
   \(\mathscr E_\varepsilon-\mathscr P_\varepsilon=Q\).
   The boundary term has a minus sign and vanishes on both walls
   because \(\partial_n\rho_\varepsilon=0\), without requiring zero
   trace of the test function.

6. Proved the full arbitrary-\(H^1\) minimum over actual
   \(\varepsilon\)-dependent minimizers:
   \[
   \lim_{\varepsilon\downarrow0}\varepsilon
       \min_{z\in\mathcal E}\mathscr E_\varepsilon(w+z)
   =\frac\pi4\left[
      \int_{\Gamma_-}|q||w_-|^2+
      \int_{\Gamma_+}|r||w_+|^2+
      \min_{z\in\mathcal E}\int_{\mathcal R}
         2|a_{\mathcal R}||\operatorname{Tr}_{\mathcal R}(w+z)|^2
   \right].
   \]
   The positive-regulator minimizer is unique. Its coefficients are
   \(O(\varepsilon^{-1/2})\), so
   \(\varepsilon Q(w+z_\varepsilon)=O(\sqrt\varepsilon)\);
   this directly establishes MAIN14's extension without \(F(\mathcal E)=0\).
   Potentially unbounded invisible modes are kept and have vanishing
   cost on each regular patch. Finite-patch coercivity, full Radon
   exhaustion, and a fixed competitor prove the actual minimum limit.
   The whole Gram pseudoinverse, kernel and degeneracies are explicit.

7. Specialized to the same actual canonical response. Optimized
   \(o(1/\varepsilon)\) energy is equivalent to complete outer
   nonradiation **and** nodal trace in the image of the entire
   \(\mathcal E\). The latter is not inferred from the former.
   Reconstructed the exact logarithmic-control continuity equivalence
   at full source scope; it pays only the outer condition.

8. Retained the complete inner-plane identity
   \[
   \langle q_{v_a},p\rangle=\delta_a^2-\mathcal A_a(d).
   \]
   Nonradiation would give a positive real inner return; its opposite
   estimate remains unpaid. A shell resonant shift adds both wall
   surface sources and is never substituted for the actual response.

## Published evidence and exact identities

**3bcf9b2580fba7f6** is the single native GM proof_attempt containing
the entire final statement and proof. Its complete native readback
matches the submission exactly. Native status is **unverified**,
fact_id **null**. It is shared awareness, not a correctness premise.

SHA-256:

- STATEMENT.md = versions/STATEMENT_v02.md:
  ad06d8e3f595e1b8e9bd5112934c74425605bbdf504883a5273ed3f8c96687d4
- PROOF.md = versions/PROOF_v02.md:
  b5e265df27a398ac1e20c3337942f17e1980cd5261c2da6bb502ee97e7d8d4d0
- WHOLE_THEOREM.md = versions/WHOLE_THEOREM_v02.md =
  native/GM_EVIDENCE_READBACK.md:
  02d61a4bb22c22955756a3c77512413ae38c56035e5d9db31cd9dcc80595737e

PUBLICATION.json and native/ preserve the input, receipt and exact
readback. FROZEN_OBJECT.json has the complete statement, proof and
accepted predecessor list. Versions are preserved, including the
initial statement wording correction and the v01 final-newline
difference. VERSION_MANIFEST, CHECKSUMS and VALIDATION bind the files.

All seven requested documents are present:
STATEMENT, PROOF, SOURCE_CONSUMER, DEPENDENCIES, SOURCE_READINGS,
SELF_AUDIT and RESULT. PUBLIC_LOG records the branch decisions without
private notes. No prior round bytes or fact-graph files were edited.
The 24 explicitly recorded source identities passed checksum
validation, including the exact round03 carrying proof and fixed packet.

## Accepted inputs, source reading, and review limits

Only a47c11bc04d476f2, ccec61f8b1a236b2 and 2abf707933a28273
are predecessors, at their stated scopes. Fresh native with-proof
getters succeeded; exact graph hashes are unchanged. Scoped reading
ranges are recorded honestly; a complete acquired field is not
reported as a complete fresh proof reading.

Two native searches returned all 38 accepted IDs then indexed under
the relevant terms. Relevant overlap candidates were checked; no
accepted copy of the full arbitrary-\(H^1\) optimized theorem was
located. This is not a literature novelty certification. The amplitude
ball bound and standard analytic infrastructure were already accepted.

The primary CWGLS2012 paper was checked at its exact archived text
locations and official repository. Hunter2014 source locations remain
inherited through the accepted proofs; its original PDF was not newly
opened. The Matlas query returned unrelated results and imported none.
No new external theorem became a predecessor.

The main08–11/14/15 and earlier author notes were advice. Sub47's
narrower MAIN08–11 audit had partial author-proof exposure before
freezing and is not blind. It did not check MAIN14/15 or the integrated
round04 candidate. SELF_AUDIT is only an author audit; no native
acceptance or independent review is claimed.

## Route worth continuing: yes

The integrated sharp source/domain and all-resonance cost theorem is
a coherent reusable unit for one later authorized whole-object review.
The author audit found no remaining internal error at that stated
necessary-cost scope; only the native verifier can accept it.

Its conversion to N exclusion remains uncertain. The next mathematical
consumer still needs an independent estimate for the SAME original
source that pays outer nonradiation and, for the optimized-small-o route,
the explicit nodal image condition. The identical leading costs of two
positive regulator forms do not give such an upper bound. A zero
leading coefficient also would not imply finite unregularized energy.

Do not restart the thin/logarithmic small-extension argument as a
source estimate: the full functional's continuity already means
nonradiation. Even after nonradiation, the opposite original inner
return would still need proof.

Recommended next action: main reviews this single frozen whole object
and decides any single native call only after the actual terminal
checker/queue and actor-slot checks. This author does not submit,
spawn a reviewer, or automatically continue into round05.

## Workflow boundary

No private worker-memory read or write occurred in round04. The
earlier round03 exception remains disclosed: its opening generic
recall read short tails of this worker's own private notes/events,
then stopped; no other worker's private memory was read and no
private memory was written. That historical exception is not erased
by the clean current-round record.

No mathematical computation, pharos compute task, physical
counterpair/root/donor/radius search, extra illumination/data,
material PDE continuation, Git action, account/model/backend/Goal
change, or new activation occurred. First current-round clock was
11:03:09 UTC; this natural report is within the requested about-12:20
return and 5400-second backstop. The original activation ALLSTOP stays
17:54:49.309805 UTC, with reserve 17:54:19.309805 UTC.

Remote archival and GitHub publication are ops-owned and are not
claimed here. This local return does not close the stage. No automatic
further round or native submission is started.


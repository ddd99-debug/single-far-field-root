# Bounded correction record — stage11a round14

2026-10-21 UTC · execution_backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is a correction and preservation task, not new
mathematical progress or a verifier acceptance. No fact_submit was made.

The frozen source is ../N_SIGNED_REFERENCE_DEFECT/, original GM finding
dd5879b55eb3dcf2. Its complete files and the original timestamped report
worker_report/stage11a/20261021T161353Z.md remain unchanged. OLD_SHA256SUMS
records all their baseline hashes. All old line numbers below refer to
those frozen bytes. The corrected manuscript's equation numbers are retained.

| Old location | Correction in the new version |
|---|---|
| PROOF 87--88 | integral phi_j L0 H=+integral Psi partial_nu+ phi_j=0. |
| PROOF 186, (4.1) | Pi L0 w=+sum_j phi_j integral h partial_nu+ phi_j. |
| Old report 36 | The same positive projection is stated in this note and the new report; the old timestamped report is preserved, not silently edited. |
| PROOF 324--325 | p-S_-^F q_e is the TOTAL field. Its scattered part -S_-^F q_e is outgoing. |
| RESULT 64--65 | The quadratic amplitude budget belongs to the same actual original-p response. Every hypothetical e reproducing p is identified with that response; there is no amplitude-independent quadratic estimate for arbitrary e in E_F. |
| PROOF Section 10 and RESULT scope | Make the old C137 coverage of every fixed legal direction's small tail explicit; distinguish its actual spectrally scaled multiple-resonant family from the unproved intersection with fixed linear cancellation paths. |
| New STATEMENT.md | Full standalone restatement of the corrected candidate and its quantifiers, definitions, constants and scope; no new theorem. |
| SOURCE_SCOPE.md | Preserve the entire old ledger verbatim, then record only the actual new reading and correction scope. |

For L0=-Delta-k^2 the common convention is

    integral_Omega (u L0 v-v L0 u)
       =integral_boundaryOmega (v partial_n u-u partial_n v).

With u=phi_j and v=w, the first argument has zero trace and the surviving
outer term is +integral h partial_nu+ phi_j. The analogous H formula has
the same sign. This is not an inner-wall orientation correction: the shell
outward normal on the outer wall is nu_+.

By contrast, in old PROOF 99--101, equation (2.2), u=z and v=R0 f has zero
trace. The surviving term is -integral Psi partial_nu+ R0 f, giving the
original negative ell(G0 R0 f). In old PROOF 197--198, equation (4.3),
integral z f=integral(h partial_nu+ z-Psi partial_nu+ w); solving for the
last flux preserves the original negative volume term. Neither sign is
globally flipped. The positive projections of f and L0 H_h coincide, so
Pi(f-L0 H_h)=0 and the full decomposition (4.2) is unchanged.

The bounded check traced these corrected equalities through the existing
consumer. The full reference projections, (4.4)'s tangential conormal,
(4.6)/(5.2)'s outer-trace contact, the piecewise residual and (a_F-1)j
interface source, the full outgoing transpose and incoming Hermitian
adjoint, both complete wall terms in M_p(V), and every remainder constant
are preserved. In particular C1=26+5k^2, C2=41+4k^2,

    K_V=M1^2 M_ext L_p Z_* (C2+2 M_ext C1^2),
    t_V=min{1/(2M1),1/(2 M_ext C1 M1),1/sqrt(2K_V)}

are unchanged. No newly observed carrying gap emerged from this bounded
sign and quantifier check. This author assessment is not a whole-candidate
verification and does not inherit historical C137's acceptance.

The comparison interval is within old C137's validity neighborhood. For
the same reference and protected neighborhoods,
||F_t-id||C4=|t| ||V||C4 puts every fixed legal direction's sufficiently
small tail in the old positive-radius neighborhood. A smaller quadratic
sufficient budget there does not demonstrate new excluded geometries.
The separate historical Lemma 7 family preserves multiple resonance by
exact spectral scaling; the scope card does not identify it with id+tV,
M_p(V)=0, and does not prove the classes disjoint. This version makes no
new original-proof reading claim for that construction.

EXACT_DIFF.patch is a literal unified diff of every changed manuscript
file against its original, with /dev/null entries for STATEMENT.md and
this correction record. SHA256SUMS binds the corrected text and diff.
One integrated native GM proof_attempt carries the complete corrected
S/P/RESULT/SOURCE_SCOPE and this record; PUBLICATION.json binds its exact
evidence readback and the new required timestamped report. All status
labels remain AUTHOR_UNVERIFIED. Main alone decides any later whole gate;
this round starts no automatic next task.

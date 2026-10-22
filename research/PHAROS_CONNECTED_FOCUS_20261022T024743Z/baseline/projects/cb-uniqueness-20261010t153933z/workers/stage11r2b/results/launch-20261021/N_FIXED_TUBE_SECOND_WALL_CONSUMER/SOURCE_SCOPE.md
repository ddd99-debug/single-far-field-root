# Sources, exact historical bindings, and scope

execution_backend: PHAROS. New theorem status: AUTHOR_UNVERIFIED.
Direct native predecessors used by this proof: **none**.
The exact reviewed historical inputs below are retained as historical
mathematical inputs, as required by TASK.md. They have not been assigned
invented native identifiers.

## 1. C139 P1/P2

Read-only source repository, relative to this worker:

    ../../materials/rethlas-history-20261021/repository.git

Fixed commit: 7cc51ec9ce79bf19e49b0514fa8bfce5756096df.
Exact prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/

The local sources/C139/ copies are the unchanged files at that prefix:
STATEMENT.md, PROOF.md, and review_001/ACTUAL_RESPONSE.json,
review_001/FINAL_PACKET_BINDING.json, review_001/REQUEST_BINDING.json,
review_001/RESPONSE_BINDING.json. The last four have their basenames
locally.

Actual reading this round: the whole statement; PROOF lines 1–170,
including exact P1/P2 at 26–36 and all carrying reconstruction at
40–166; physical comparison and Cauchy/analytic-wall argument at
168–249; the entire actual response and all three saved binding files.
PROOF lines 250–359, including appended historical task material, were
archived but not newly read. No reading credit is claimed for separate
C138/C059 packets or for the full 151235-byte historical request.

The new proof consumes P1/P2 at **all** positive radii, with every
angular mode, the center puncture, and ramified and critical germs
retained. Its plane analytic-set branch mechanism is the reviewed
construction in C139 §2.2. The physical comparison and Cauchy arguments
are reconstructed, using §§3–4 as method sources. The final C139
ball-versus-smooth-competitor conclusion is not used to assert
perturbative openness.

The actual original response says correct, with empty critical errors
and gaps, for B_all and its carrying proof. Original run:
20261015T093527Z_1fc153a9c375; response time:
2026-10-15T09:47:29.791943+00:00. Its original request metadata leaves
backend identity beyond metadata unknown. It is not relabeled as a
current PHAROS verdict.

Measured hashes of the saved exact source bytes:

| Object | SHA-256 |
| --- | --- |
| STATEMENT.md | 1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8 |
| PROOF.md | 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a |
| ACTUAL_RESPONSE.json | 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f |

They match the original request/final/response bindings. The original
request hash is
6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651;
this was read from the saved binding, not newly measured from the
request. Historical candidate/pending wording in the frozen source
predates the actual correct return. Neither that wording nor the old
verdict is transferred to this new consumer.

## 2. C043 phase031(B)

Same read-only repository. Fixed commit:
5afeef3da02a27edf671e3b35f90083fd504ec03.
Exact prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/

Files from native_phase_031/ copied unchanged to sources/C043/:
S.md, P.md, BIND.json, req1.json, resp1.json.
The original review files are

    verification/req1/results/20260917T140050Z_e71f20396b47/RESULT.md
    verification/req1/results/20260917T140050Z_e71f20396b47/verification.json

and are saved as REVIEW_RESULT.md and verification.json.

Actual reading: S in full; P lines 1–180, including complete outgoing
foundation F and §§1–7; the full independent 22-section review;
verification.json; BIND.json; and resp1's complete structured
verification report. The original per-check exported memory and
unexported helper conversations were not read.

The exact S/P strings in req1 were extracted with jq -j and compared
with the saved source files by cmp; both passed with no byte
difference. Measured request/response hashes match the saved binding:

| Object | SHA-256 |
| --- | --- |
| S.md | e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893 |
| P.md | cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5 |
| req1.json | d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491 |
| resp1.json | 2c10700eb6f15ac28016554226a7c7477caeb8d340fae13dff8df557b1964712 |
| REVIEW_RESULT.md | 469094415d635595f52e81770e126146185f3eaf1afec44e4b3bf6131356d141 |
| verification.json | cd1137551066e70a4fe98cd06ebb503fa77fcb00704592cc7240233caa9972af |

The actual historical verdict is correct, with no errors or gaps, for
A–C. Only (B), whose complete quantifiers are in the new statement,
is the small-center theorem used here. Its fixed containing radius is
$R=a$ and the capacity is absolute Newtonian energy capacity. This is
not native 788781's closed-symmetric-difference capacity theorem.
The reference in the final application is the derived small unknown
$B$; the arbitrary competitor is $D_f$. Original $p$ and complete
complex far-field equality are unchanged.

The original binding's administrative field backend=UNVERIFIED is
preserved; the actual mathematical response and review are separately
present. No current native fact identity or new verdict is inferred
from administrative metadata. No phase032 theorem, positive-capacity
limit, optional old amplitude identity, old certificate, or
unknown-inner resolvent bound is imported.

## 3. Primary complex analysis

Jean-Pierre Demailly, *Complex Analytic and Differential Geometry*,
version Thursday June 21, 2012, Chapter II.
[Author PDF](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).
Exact shared primary files:

    ../../literature/papers/Demailly_Complex_Analytic_Differential_Geometry_2012.pdf
    ../../literature/papers/Demailly_Complex_Analytic_Differential_Geometry_2012.txt

Their measured SHA-256 values, respectively:
d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1;
b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35.
The text title page identifies this version.

Carrying reading: II-5.7–5.9 and proofs, printed p.104;
II-8.1(a)/(b) and II-8.2 with their full proofs, pp.116–117.
Extraction lines 5555–5618 and 6222–6292 contain these passages.
A noncarrying excerpt around II-6.11–6.13 was displayed, but no result
from it is used. The primary web fetch timed out; reading was from
the saved shared primary text. No claim to have read the 455-page
book in full or freshly downloaded it is made.

The complete scopes of the two source theorems used are stated in
PROOF §3, which also reconstructs the side-boundary argument.
The fixed-map semicontinuity statement is not invoked as an
arbitrary-parameter theorem. The source gives no scattering result;
the present application is new author work.

Maciej P. Denkowski, *A c-holomorphic effective Nullstellensatz with
parameter*, [arXiv:1406.5310v1](https://arxiv.org/abs/1406.5310v1),
submitted 2014-06-20. Lemma 2.1, p.5, is the method source for Hadamard
division. Actual reading: definitions on pp.1–2, full Theorem 1.1
statement, and Lemma 2.1 with its entire proof. The rest of the
Nullstellensatz proof is not claimed as newly read or used.
Exact primary files:

    ../../literature/papers/1406.5310v1.pdf
    ../../literature/papers/1406.5310v1.txt

Measured hashes, respectively:
9c6ec0e8611d72b60979aac5523c4e02a94e387b01fe574d9f75eb43799e0287;
dcafcdf27eb4a940276164e1ee7925ecc02cfba898b68632187b07d638e95786.

The arXiv version page was freshly opened and lists only v1, with a
2017 journal reference. No published-version proof is claimed to have
been obtained this round. The precise Lemma 2.1 was also returned by
search_arxiv_theorems, arxiv_id 1406.5310, theorem_id Lemma 2.1.
Its original general statement assumes a locally compact
first-countable parameter space, a convex $x$ neighborhood,
holomorphic sections, and $h(t,0,y)=0$, and concludes
$h(t,x,y)=\sum_jx_jh_j(t,x,y)$ with continuous holomorphic sections.
PROOF §4 derives the integral formula and bounds directly. An
infinite-dimensional shape ball is not inserted into the source
parameter space. Theorem 1.1, including its fixed-origin-zero
requirement, is not invoked.

The earlier broad Matlas dimension query returned nearby or unrelated
results, none used. The successful narrow Hadamard query/result is in
SEARCH_RECORD.json. The method sources are identified in
external_refs.json. Search and hash checks are not proof verification.

## 4. Project awareness and excluded dependencies

Read the fixed PROBLEM, current GUIDANCE, both launch START_HERE files,
the FC assignment specification, N_ANALYTIC_REFERENCE_FRONTIER,
N_REFERENCE_WEAK_NODAL_BRIDGE, the C043 source-budget card, and the
completed sub56 complex-hypersurface source-applicability report.
The latter is advice: its suggested formulas were rederived inside
this proof and are not treated as accepted facts.

Indexed searches located native 788781237016f43a and, on the focused
query, f0504a2b98a31670, 9777c4cd61c4e2fd, ab6f20c968358530.
None is a direct predecessor of this consumer. The active FC solver
and proof were not inspected. Search hits do not constitute reading
their full proofs.

No C137 estimate is transferred to the unknown inner obstacle.
The bounded polar product is not the global radial-cut times whole-Q
domain obstructed by the C142 quartic result. C093–C095/R019 remains
a scope constraint: arbitrary local analytic illumination is not
substituted for the actual same-plane field. No new physical example,
donor, torus, connecting material, root search, or source prescription
was attempted.

No mathematical computation, new actor, fact_submit, Goal change,
model/account change, sibling private-memory read, root control edit,
or outward publication occurred. Copying, text comparison, JSON
extraction and hashes certify source identity only.

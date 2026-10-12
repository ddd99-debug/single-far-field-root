# stage07 one-paper source audit — sub18

ADVICE / UNVERIFIED. Interim saved 2026-10-12 18:29 UTC; final note in preparation.
This is a bounded literature helper, not a worker, verifier, or fresh A/B review.
No helper, fact submission, Goal, stage, mathematical computation, or publication
was started. Helper save deadline remains 18:45 UTC; process cap 18:47 UTC.

The exact v1 PDF and once-extracted text already existed and were reused.
Primary arXiv record was opened directly; this is web fallback, not a Matlas hit.
Read stage07 formal TASK §§1–6 and main's current MAIN_01 §§1–6. Read the
paper's entire main argument, including Lemma 2.1 CGO construction, Proposition
3.2 proof, Proposition 3.5 lifting, Lemmas 4.2–4.14, and Theorems 4.1/1.2.
External GT11 and other cited proofs have not been independently read here.

Preliminary conclusion: the paper creates a geometry-dependent CGO illumination
whose weighted norm is exponentially large on a known collar ball but whose
outer weighted Cauchy norm is polynomial. Taking that family as adjoint tests
is lawful; assuming equal data for that family is not. Testing the single
actual Cauchy column gives only a scalar reciprocal pairing, not the vector
equality needed by Lemma 4.10's gluing step. A precise complete-wall test
identity and the failed attempts to recover the growth comparison are being
written in `literature/notes/2610.12206v1-stage07.md`.

Native GM limitation: the actual helper surface exposes only gm_search/gm_get,
fact_search/fact_get, and theorem search. `pharos/gateway/roles.py` confirms
the reader role has no gm_add. A native CLI recovery attempt was refused in
the helper home because only compute/usage/render are allowed there. No role
switch, project-root bypass, or hand edit of shared memory was attempted.
The final report will include a ready-to-ingest ADVICE/unverified GM payload
for the already running main; no GM entry ID is claimed.

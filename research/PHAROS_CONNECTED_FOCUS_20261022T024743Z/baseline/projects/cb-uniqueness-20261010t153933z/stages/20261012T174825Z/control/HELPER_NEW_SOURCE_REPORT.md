# stage07 one-paper source audit — sub18

ADVICE / UNVERIFIED. Completed 2026-10-12 18:38 UTC, before the 18:45 save deadline.
Bounded native helper audit; not a worker, verifier, or fresh A/B review.

Full note: literature/notes/2610.12206v1-stage07.md.
Primary source: https://arxiv.org/abs/2610.12206v1, PDF 20 pages, v1 dated
2026-10-08. Existing PDF/text reused; their hashes and precise page/lemma
locations are in the note. Web fallback, not a Matlas hit. Read formal TASK
§§1–6, main MAIN_01 §§1–6, and the complete carrying proof in paper §§2–4
plus §5. External GT11/BV proofs were not independently read here.

Theorem 1.2/Remark 1.4 allow a datum depending on the two configurations.
Theorem 4.1 constructs CGO traces fh. Lemmas 4.11–4.14 compare an h^-6
upper bound with exp(2c/h) growth only after equal Neumann vectors for fh
permit homogeneous gluing. The following precise adjoint transfer was
attempted; the conclusion is more specific than a dimension mismatch.

- Fixed actual data Kf0=0 allow <Kfh,f0>=0, not Kfh=0. Gluing the auxiliary
  solutions leaves (−Δ+V2)zjoined = rh δ∂Ω, rh=(Λ2−Λ1)fh. Scalar
  annihilation does not control this complete interface source.
- For an exact own-wall-zero test z1, let Z1 be its zero extension. The
  original compact relative field gives the bilinear identity

      integral_Γ2 q2 Z1 = integral_Γ1 (∂ν1 z1) w2.

  The right side retains the actual hidden-fluid opposite trace. No
  bounded Dirichlet inverse or kernel deletion was used to derive this
  interface. The paper provides neither a signed lower bound for this
  mixed pairing nor localization on its full resonant trace range.
- Direct weighting of the actual U lacks the manufactured CGO growth
  factor. Multiplying U by a null harmonic CGO exponential instead
  leaves 2σ h^-1 exp(σΨ/h) grad Ψ·grad U, at the relevant exponential
  scale. This is not the paper's corrected small residual.

Reusable inputs: complete-boundary Carleman design with both outer Cauchy
traces paid, non-Morse polynomial loss, and finite-perimeter handling of
all hidden regions/coincident walls. The first unpaid arrow for A is a
source-sensitive dual/range estimate controlling the complete cross-wall
pairing with a strict margin on the actual joint kernel. No A1/A2,
theta<1, new theorem, acceptance, or impossibility of the whole approach
is claimed. No extra physical illumination is used in the audit.

Native GM write status: NOT WRITTEN. The helper's native reader role
exposes gm_search/gm_get but no gm_add; deployment roles.py confirms it.
The CLI also refused mcp-call from this helper home. No role switch,
project-root bypass, or shared-store hand edit was attempted. Main can
perform the requested native gm_add using the complete ready payload:

    stages/20261012T174825Z/control/HELPER_NEW_SOURCE_GM_PAYLOAD.json

It is labeled ADVICE / UNVERIFIED and verifiable=false. No GM ID is
invented. Native gm_search itself worked after omitting the project
argument in this pinned reader; the initial overridden call failed.

No new actor, Goal, project, stage, fact_submit, mathematical computation,
alternative-paper collection, or outward Git publication occurred.
The helper returns and ends now; main/A/B retain their actual ownership
and the unchanged stage deadline. This report is not a fresh final A/B
review and does not authorize or start further work.

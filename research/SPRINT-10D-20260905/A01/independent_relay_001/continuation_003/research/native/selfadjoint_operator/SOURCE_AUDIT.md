# Source and dependency audit

RH_MODE=RETHLAS_ONLY; history-aware helper; no independent verifier call.
Only workspace files were read. The installed interpreter and Poppler
were executed under the user's explicit exception; their directories
were not inspected. No package/runtime installation was attempted.

## Authoritative input and allowed contextual reads

Read fully: workspace AGENTS.md, data/relay001/main.md, original.md,
continuation_003.md; the new continuation003 M6 optical-Green, M7
Green-realization and M8 pair-circulation statement/proof files and
their actual verification JSON. These establish task context only.
No controller theorem is a premise of the present operator countertest.

## Primary source actually used

David Colton, *Inverse Acoustic and Electromagnetic Scattering Theory*,
Inside Out: Inverse Problems, MSRI Publications 47 (2003).
paper_id=Colton-MSRI-47-2003; arXiv id=not applicable.
Primary PDF: https://library.slmath.org/books/Book47/files/colton.pdf
Local files: downloads/colton_msri_2003.pdf and .txt.
PDF size at download: 368543 bytes. File hashes are in CHECKSUMS.sha256.

Read the title/date, problem definitions (2-3), far-field normalization
(2-7), analytic far-field discussion, and the full surrounding section
from Rellich Theorem3.1 through reciprocity (3-1), far-field definition
(3-3), Herglotz density definition, adjoint relation (3-4), Lemma3.3
and its complete proof, Theorem3.4 and its complete proof, and the
following unitarity formula. Relevant printed pages: 71--72 and 80--83.

Imported statements, all in the original smooth real-frequency
sound-soft connected-exterior setting:

- Reciprocity: A(theta,eta)=A(-eta,-theta), equation (3-1).
- Lemma3.3: 2*pi*((Fg,h)-(g,Fh))=i*k*(Fg,Fh), for arbitrary L^2
  Herglotz densities g,h. Its proof uses the radiating Green identity,
  a mixed incident/scattered representation identity with 4*pi, then
  zero total Dirichlet traces on the entire boundary. This is a full
  two-input identity, not a scalar optical theorem.
- Theorem3.4 and its proof: F is compact and normal;
  i*k*F*F=2*pi*(F-F*) and i*k*FF*=2*pi*(F-F*).
  The subsequent displayed definition S=I+i*k*F/(2*pi) is unitary.
- Theorem3.1: a radiating Helmholtz field with zero far field vanishes
  on the connected exterior. Its proof expands all spherical harmonic
  coefficients as outgoing Hankel multiples and uses the zero far
  field, followed by analytic continuation. The candidate also gives
  the short flux-to-Rellich uniqueness argument needed for q.

No interior spectral exclusion appears in these identities. The
nearby Theorem3.2 instead characterizes injectivity by absence of a
nontrivial interior Dirichlet eigenfunction representable as a
Herglotz wave. That theorem is not imposed on the physical obstacles.
The auxiliary pair's injectivity is proved directly from its spectrum.
The source's OCR loses some conjugation bars in (3-4); F*=JFJ is
derived from the pointwise kernel reciprocity, not read literally
from that damaged extraction. The disconnected-obstacle extension
of the read Green proof is explicitly reconstructed in HOSTILE_TESTS.

## Native theorem retrieval and web fallback

Native search_arxiv_theorems was called before web fallback for this
branch's operator and time-reversal subgoal. The initial search
returned unrelated theorems indexed under arXiv 2009.11334 (Theorem5.2),
2305.06182 (Theorem4.1), 2101.10923 (Theorem9.7), 1901.07148
(Theorem6.3), and 1902.01708 (Theorem3.8). A second abstract-operator
query returned 1112.1632 (Theorem5.5) and 1801.01680
(Proposition4.9/Lemma3.3). None was imported. In particular a linear
Krein-space signature operator called J is not our anti-linear
reflection/conjugation J; matching terminology would not establish
applicability.

The final exact query and full raw tool response are persisted in
native_search_replay.json. It returned 1602.02883 Theorem13 (a full
far-field-operator inverse-medium uniqueness theorem), 2305.06182
Theorem4.1 (integrable Dirac/nonlinear-Schrodinger scattering), and
1908.06508 Theorem2 (transport/tensor-tomography inverse source).
None is used: their operators, hypotheses, or data scopes differ.
Missing retrieval support is not evidence against the physical claim.

Web fallback located the primary MSRI/SLMath Colton PDF above. A prior
attempt to fetch a Colton--Coyle--Monk survey from a UC Davis URL with
Invoke-WebRequest failed with an unexpected EOF. The subsequent
Poppler call correctly reported a missing PDF. That attempt supplied
no source content and no premise. The successful Colton download used
the already installed Python urllib; the PDF was extracted with the
already installed pdftotext. All downloaded literature stayed inside
this owned workspace directory.

## New self-contained proof and executable

The two-cycle computation, physical time-reversed incidence proof,
three-dimensional matrix construction, sphere embedding, analytic
Legendre-series tail, and codimension-one equality kernel are derived
in blueprint.md. The sphere moments and addition formula are expanded
there; no retrieved partial uniqueness theorem is used as a black box.
exact_matrix_audit.py uses only Python standard-library exact Fraction
pairs; exact_matrix_audit.json is its complete successful stdout data.
It audits the finite block only, not obstacle realization or the
infinite-dimensional proof. No floating-point claim is promoted.

The complete candidate files were frozen at the parent's request;
native verification and any promotion are parent-controlled.

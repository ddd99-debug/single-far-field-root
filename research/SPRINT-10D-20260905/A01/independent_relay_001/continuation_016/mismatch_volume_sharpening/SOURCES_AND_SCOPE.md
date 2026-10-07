# Sources, actual reads, and scope

## Primary spectral source

Michael Levitin, Dan Mangoubi and Iosif Polterovich,
*Topics in Spectral Geometry*, author-hosted version TSG230529.pdf:

[Author's complete PDF](https://www.michaellevitin.net/Book/TSG230529.pdf).

Actual retrieved bytes: 11,395,291.
SHA-256: b96684a73839c4a25f03f360213f64f88208ce95220cce243c51720e0993bf00.
PDF length: 348 pages. These facts describe the actual downloaded bytes,
not a claim to have read all pages.

The complete relevant passages actually read are printed pp.151–162,
PDF zero-based indices 158–169, including:

- Definition 5.1.1 and Theorem 5.1.2: exact volume normalization and
  Faber–Krahn for a bounded domain.
- Theorem 5.1.4, Remark 5.1.7, Definition 5.1.8 and Proposition 5.1.11:
  coarea, the critical-set qualification, rearrangement, and the complete
  stated Pólya–Szegő proof.
- The conclusion of the Faber–Krahn proof on pp.158–159, including why
  the rearrangement is an admissible Dirichlet test function.
- Remark 5.1.14: equality implies a ball up to a null set even without
  boundary regularity. The further capacity refinement is identified
  by the source but is not imported into the new argument.
- Theorem 5.1.20 and its complete proof, and Remark 5.1.21:
  Krahn–Szego permits disconnected domains; the source identifies the
  two-equal-ball optimizer and excludes connected-domain attainment.

The book's general W^{1,p} rearrangement statement in Remark 5.1.13
is read but is not silently used as a proved all-function lemma in this
package. The new non-strict argument instead gives an explicit extension
of smooth-domain Faber–Krahn to arbitrary bounded open sets using
H^1_0 density. Its equality step explicitly imports the standard
null-set equality implication described above.

The underlying Euclidean isoperimetric inequality and its rigidity,
Sobolev chain rule, compactness in a smooth containing ball, interior
elliptic regularity and unique continuation are standard foundations.
This package does not claim an independent reading of every reference
cited by the book, nor a derivation of those foundations from axioms.
The exact source proof interface and all new applications are explicit
in PROOF.md. The separate Krahn–Szego proof is a cross-check; the new
proof does not invoke Courant's nodal-domain theorem.

## Retrieval record

The built-in web fetch could not open this 11.4 MB PDF because of its
content-length limit. An initial Python urllib request returned HTTP 406
(tool e0045d, exit 1). The same public URL with a conventional browser
User-Agent and PDF Accept header succeeded; no environment was installed
or changed.

The existing bundled Python and pypdf read the remote PDF in memory.
No full third-party PDF or extracted page text was saved in the repository.
read_primary.py is the actual source-reading script. The
PRIMARY_READ_*.json receipts bind the complete downloaded byte hash and
the extracted-text hashes of the actual selected pages.

The first successful pagination probe (c12e9a, exit 0) inspected PDF
indices 150,153,163,173 to locate printed numbering. Its unrelated
pagination passages are not proof dependencies. The substantive read
(72e454, exit 0) extracted and displayed all of indices 158–169 with no
output truncation. Both successful downloads had the same complete PDF
SHA-256 stated above.

## Native input and independent coverage

INPUT_BINDING.json records the complete source-file bytes/SHA and exact
byte intervals copied as:

- NATIVE_LEMMAS_1_2.snapshot.md: complete definitions, foundations,
  Lemma 1 and Lemma 2, including their full proofs.
- ORIGINAL_CLASS.snapshot.md: the exact original-class target statement.

The actual native PROOF.md source hash is
2a3dfa59acae77dfe5010f34f7d81b85b7096c50b796380bbf2ec40e5ad110fb.
The source bytes belong to the explicitly recorded read version; this
does not freeze any later author edits.

The independent check reconstructs all of the following:

- constant-complex-phase exclusion using the prescribed coefficient-one
  plane wave at infinity and connected individual exterior;
- boundedness and openness of the filled mismatch, and its component
  boundary containment;
- zero values on those boundaries by equality on E;
- H^1_0 membership by compact-superlevel truncation, without a classical
  trace on an irregular mismatch;
- real linear independence, zero-mean selection, positive and negative
  energy identities, and sign-support H^1_0 membership;
- the exact ball eigenvalue and three-dimensional constants;
- equality exclusion for the actual connected physical Q, retaining the
  distinction between a ball and equality modulo a null set.

No material defect in the native Lemmas 1–2 was found in this check.
Their compressed zero-extension argument is expanded in the new proof.
The original nonsharp Proposition 3 is improved here, not declared false.
No later incoming-spectrum construction, numerical mode scan, or native
verification verdict is a premise of this result.

## Limits and novelty

The spectral estimate is classical Krahn–Szego in this dimension; the
new package supplies its precise application to the already constructed
physical filled-mismatch components and a direct two-sign derivation.
No priority claim is made. It does not estimate arbitrary symmetric
differences or establish a uniform excess over the threshold for the
physical class.

There was no numerical experiment, numerical certification, new native
request, helper model, network model API, Git operation or Lean run.
Only primary-source retrieval was performed. The new draft is a candidate
for fresh mathematical verification. Original problem UNRESOLVED;
effective backend identity UNVERIFIED.

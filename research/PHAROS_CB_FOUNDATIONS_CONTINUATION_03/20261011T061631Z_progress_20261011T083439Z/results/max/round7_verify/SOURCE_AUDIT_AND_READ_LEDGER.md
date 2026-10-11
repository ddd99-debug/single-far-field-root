# Round7 source audit and actual reading

Author: max; execution backend: PHAROS. This is preparation for one
native intermediate-proposition submission, not independent review or
expert certification. The full used theorem statements and checks are
embedded in SUBMITTED_PROOF_v1.md Section 0 and separately in
ANALYTIC_FOUNDATIONS.md. This ledger distinguishes source access from
mathematical acceptance.

## Primary source passages opened by this worker in this round

1. **CWGLS2012**, Chandler-Wilde, Graham, Langdon, Spence,
   *Numerical-asymptotic boundary integral methods in high-frequency
   acoustic scattering*, Acta Numerica 21 (2012), 89--305,
   DOI 10.1017/S0962492912000037. Read the existing full extraction
   `literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt`
   at printed pp.104--106 (exterior definition, radiation, Rellich,
   existence and uniqueness), p.110 (Theorem 2.15), p.117 (Theorem 2.21),
   pp.126--127 (Theorem 2.27 proof, compactness, Corollary 2.28), p.129
   (Theorem 2.31), p.269 (Fredholm statement), pp.273--275 (domain and
   Sobolev definitions), and pp.279--281 (trace, lift, duality and weak
   normal derivative). These were read as actual primary text, not
   adopted from the inherited audit. The full PDF is in the stage's
   `delivery/dependencies/inherited_standard_sources/` and the project
   literature store. Its SHA256 is recorded in the machine manifest.
   Rendered and visually read p.280 as `sources/CWGLS_p280.png`.
   **Actual printed typo:** the definition line has H^2(D)=W_2^1(D).
   Section 0.1 flags this and supplies the weak-normal-trace construction
   directly on the explicitly defined H^1/L2-Laplacian graph space.
   No correction is falsely attributed to OCR or to a published erratum.

2. **Hunter2014**, John K. Hunter, *Notes on Partial Differential
   Equations*, author copy, revision 18 June 2014. Opened the original
   full PDF at `https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf`
   and checked its cover date. Read the original chapter PDFs `ch2.pdf`,
   `ch3.pdf`, `ch4.pdf` on the same author site. Specifically: Theorem
   2.10 with its derivative estimate/Taylor proof and Corollary 2.11,
   printed pp.24--25; Theorem 3.45 and proof pp.73--74, domain extension
   p.75, Theorem 3.49(1) p.76; equations (4.34)--(4.37) pp.110--111,
   Theorem 4.27's difference-quotient mechanism pp.112--114, boundary
   flattening and Theorems 4.30--4.31 with proof pp.114--116. Also read
   Theorem 5.71 p.171 and Definition 5.74/discussion pp.172--173 in the
   full original. The applied n,p,q, smooth-domain, real-coefficient,
   zero-trace and source-regularity checks are in Section 0.
   Browser access to these original passages succeeded. A fresh curl
   attempt to archive ch4.pdf failed with exit35 SSL_ERROR_SYSCALL;
   **no full local Hunter PDF or PDF hash is claimed**. This repeats an
   access limitation, not absence of the theorem or a mathematical gap.
   Uninspected Evans/Gilbarg--Trudinger references behind these notes
   are not represented as separately read original pages.

3. **Kirsch1993**, Andreas Kirsch, *The domain derivative and two
   applications in inverse scattering theory*, Inverse Problems 9,
   81--96, DOI 10.1088/0266-5611/9/1/005. Read the actual publisher scan
   saved in `stages/20261011T061631Z/literature/real_shape_audit/`:
   setup p.82; Theorem 2.1 and equations (2.4)--(2.5) p.83; exact
   spherical DtN (2.7) and coercive comparison p.84; full pullback proof
   pp.83--87; derivative remarks and Lemma 2.2 p.88. Visually inspected
   the existing rendered p.83 to recover the exact minus sign and real
   vector-field domain. Only Theorem 2.1, its precise derivative and
   the spherical normal map are used; Lemma 2.2's extra finite-zero
   wording is not imported. The theorem is applied to the original
   connected smooth obstacles with fixed unit plane and real speeds.
   The independent fixed-domain argument is retained in Section 1.

The arXiv theorem search was used twice with complete trace/regularity
and real Dirichlet shape-derivative statements. It returned analogous
elliptic, elastic and layered-medium results, not the carrying sources
above. They were not imported and no arXiv or theorem-search identifier
has been fabricated for a book, author notes, or this 1993 paper.
Targeted web queries for corrections returned the original Kirsch
publication and CWGLS copies, but no identified correction to either
carrying assertion. This is a limited check, not an exhaustive claim.
The withdrawn Liu paper listed by guidance is not used.

## Standard inputs reconstructed inside the submitted proof

- Section 0.3 proves Hilbert projection, the needed Riesz representation,
  finite-rank approximation of compact maps, and injective compact
  perturbation implies bounded invertibility. No unexpanded Fredholm
  alternative remains in the outgoing construction.
- Section 0.3 proves the real Hilbert orthogonal range-closure identity.
- Section 0.4 proves the exact locally convex separation used for smooth
  ranges, including the dominated one-dimensional extension and maximal
  extension argument. It identifies the real dual of complex smooth
  functions with all complex distributions.
- Section 0.2 proves constant-coefficient distributional elliptic
  smoothing by cutoff Fourier iteration; harmonic analyticity is a
  separately stated, actually read Hunter theorem.
- The smooth-domain trace lift is additionally displayed in a Fourier
  half-space chart, while its exact norm/duality setting is carried by
  the primary CWGLS trace statement. Green/source normal signs and
  all FF4 constants are computed in the proof itself.

## Project/history overlap and what is not a predecessor

`fact_search` was performed before proof preparation, including exact
boundary-control/backscatter/real-adjoint and axial-rotation queries.
No returned accepted fact had the present complete statement.
`fact_get(2abf707933a28273, with_proof=true)` was read for its exact
operator scope and analytic addenda. It is an overlap/source guide,
not a declared mathematical predecessor. Other search hits concerned
scoped shell symmetry, detector functionals and local X conditions.

Recalled own round6 notes and all canonical statement/proof sections;
read current guidance, LIVE_STAGE, TASK, the released verifier-turn
notice, original PROBLEM and OPERATOR, current stage task and all four
companions. Read the C054 catalog entry and relevant C029/C051/C054/C055
history revisions. Prior-round full C054 reading is recorded in own
memory; it is not rebranded as a new full read or source dependence.
Read helper REAL_SHAPE_SOURCE_AUDIT.md as advice, then read Kirsch
personally as above. IKS2010 is not used for a real range theorem, and
its source reading is not credited to this worker.

After the midrun steering appeared, read its TASK.md, MATH_REVIEW.md and
complete reviews/N_CONTROL_REVIEW.md. Read the original C015/M90 Part B
Section 8 kernel argument and nearby scope discussion. That
single-obstacle injectivity is acknowledged
as old; the short argument is already internal to Section 2 and does not
become a separate new fact. No unpublished higher-order shape theorem,
analytic-wall result, local factorization theorem, or multiplicity-two
bridge is imported. No fresh independent reviewer credit is claimed.

## Source scope conclusion

All imported load-bearing analytic inputs identified by this task have
an exact carrying statement, an actual original-source reading, and an
explicit applicability check in Section 0; the remaining functional
and distributional steps have limited proofs there. Standard theorems
remain external imports and are included in structured external_refs.
This audit does not itself accept the proposition. The entire six-part
control proposition, including full real/smooth/distributional domains,
all zero quotients, full resonant eigenspace and radiation obstruction,
is still submitted to the native verifier as one coherent result.

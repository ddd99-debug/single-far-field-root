# Exact source and reference ledger

The delivered unit consists of statement.md and proof.md in this directory,
with self_audit.md. Its status is AUTHOR, not native accepted. There are
no routine sub-facts and no native submissions in this round.

## Native input

Fact 9b5f259c2bbd5308 was fetched with with_proof=true. Its entire statement
and carrying proof were read in successive complete chunks. The actual
geometry, normals, common trace/Friedrichs definitions, finite-R uniqueness,
corrected residual, rigid-translation covariance, finite-field norms, and
complete source identity are the exact inputs used here. In particular:

- theta is in the prescribed compact subset of (pi/6,pi/3);
  L_minus,L_plus are in [1/32,1/16]; D=2ell is comparable to sqrt(R).
- The common trace space is the quotient of H^1(R^2), not a direct sum
  of freely chosen face values.
- The consumed residual is e_far+e_cl^(1), with all four newly generated
  tails, and common lift O(R^(-3/2)sqrt(log(2+R))).
- The actual identity is
  s_T[p]-g_R=(v_*-g_R)+F_R-<A_R^(-1)Phi_x,h_minus+h_plus+e_R>.
- The accepted finite-field estimates are O(R^(-1/2)) for v_*-g_R and
  O(R^(-5/4)) for F_R, in the indicated central and full mode norms.
- No uniform inverse or vanishing tip response was imported from it.

Fact 7408e92180c4a7e1 was fetched with proof. Its complete statement and
the proof through the supported-force inverse and material derivative
sections were read for the general duality technique. It is about a
different two-arm screen and is NOT a predecessor or an inverse premise
of this unit. The previous b878930cfbe3181a completion was recalled from
the worker's own local record; that theorem is not re-proved or used here.

Shared memory aabc425341cd83f7 was fetched in full. It records the earlier
failure of fixed-family cone compactness and the old uncorrected trace
scale. It is awareness only. Native9b supersedes its trace-scale obstacle;
the fixed-family issue motivated a direct energy argument. The current
plans 078d39128ccc728b and f043627fa37cea2c, and preliminary calculation
e16f16b16d79b6a6, are author findings, never fact-graph premises.

## Primary literature used

Key: CWGSS20.
Authors: Simon N. Chandler-Wilde, Euan A. Spence, Andrew Gibbs,
Valery P. Smyshlyaev.
Title: High-frequency bounds for the Helmholtz equation under parabolic
trapping and applications in numerical analysis.
arXiv: 1708.08415v5, 3 December 2019.
Journal: SIAM Journal on Mathematical Analysis 52(1) (2020), 845–893.
DOI: 10.1137/18M1234916.
Primary links: https://arxiv.org/abs/1708.08415v5 and
https://arxiv.org/pdf/1708.08415v5.

Local retained PDF: downloads/1708.08415v5.pdf.
SHA256: 59b65bdf7c901d4be0b707cfc221a88732b9f1c1b088ab8ddecbe746bd54dee4.
Extracted once: downloads/1708.08415v5.txt.
SHA256: 4da65d510af5e6014c9a9dc6cbe8cc8d0598407e6ae3b7311e9e81e52c77c97b.
Read: complete Section 2.1, extracted lines 880–1084, printed pages
15–18, including Lemmas 2.1–2.6 and the proofs present there.

Used scope: the local differential identity of Lemma 2.1, its radial
case in Lemma 2.3, and Lemma 2.4 only at d=2,k=1,alpha=1/2. The
manuscript gives all needed formulas and re-derives them. The outgoing
sphere inequality applies only in a whole Euclidean annulus outside
the screen and source. The paper's integrated identity for globally
L^2 normal derivatives is not applied to our crack tips. The paper's
parabolic-trapping or Lipschitz-obstacle inverse theorems are not used.

Version check: the arXiv abstract page read in this round lists v5 as
latest. Targeted correction/erratum searches located the author and
publisher versions and no relevant correction. This is a report of
that search, not a claim that no unindexed correction can exist.
The current GUIDANCE do-not-cite section was read before use; it does
not exclude this paper.

Matlas grounding: broad and intermediate exact-mechanism queries first
returned unrelated results, which were not used. A final query spelling
out the complete sphere inequality returned this exact paper's Lemmas
2.5 and 2.6, and the identical full sphere inequality as Lemma 2.7 of
arXiv:2109.11267. The latter paper was not read or used. Lemma 2.4 of
CWGSS was read directly in the retained v5 primary text, along with
its proof. No false Matlas theorem identifier is claimed.

The arXiv page for 1702.00745v5 was inspected as an adjacent multiplier
reference, but that paper was not downloaded, used, or cited as a proof
input. BW1209.4883, FW1411.6913, and FHH1505.01043 appear in the older
two-arm materials; no theorem from them is needed or cited in the new
proof. Their absent proposed shared paths were not replaced by access
to another worker's private directory.

## Structured citation for a later, separately authorized gate

    key: CWGSS20
    authors: [Simon N. Chandler-Wilde, Euan A. Spence,
              Andrew Gibbs, Valery P. Smyshlyaev]
    title: High-frequency bounds for the Helmholtz equation under
           parabolic trapping and applications in numerical analysis
    arxiv: 1708.08415v5
    year: 2020
    cited_for: Lemmas 2.1, 2.3 and 2.4, only the local identity and
               d=2, k=1, alpha=1/2 full outgoing-sphere inequality;
               needed forms re-derived in the author proof.

Exact task boundary: no fact_submit now. This ledger prepares traceable
review material and does not authorize or perform a later gate.

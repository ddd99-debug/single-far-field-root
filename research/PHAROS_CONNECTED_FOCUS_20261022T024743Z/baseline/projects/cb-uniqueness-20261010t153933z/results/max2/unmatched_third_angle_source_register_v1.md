# Exact source register for the unmatched-jet candidate

Worker: max2. Reading date: 2026-10-10 UTC. Execution backend: PHAROS.
This register is evidence of source use, not verification of the candidate.
The three external_refs entries are copied without alteration from
X_STANDARD_EXTERNAL_REFS.json, already attached to accepted fact
9f9202935386ed39. The new candidate re-proves its boundary finite-order
and all-order jet arguments and does not cite a stronger unprinted
statement from that fact.

## CWGLS2012

S. N. Chandler-Wilde, I. G. Graham, S. Langdon and E. A. Spence,
*Numerical-asymptotic boundary integral methods in high-frequency acoustic
scattering*, Acta Numerica 21 (2012), 89--305.
DOI: 10.1017/S0962492912000037. No arXiv identifier is used.
Primary PDF:
https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf .
The project holds the PDF and
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt.
This round re-read text lines 700--845, especially Lemma 2.5 on
printed p.105 and Lemma 2.7 on printed p.106 (PDF pp.17--19).

The complete specialization used is stated at the start of the proof.
The paper's exterior is the complement of a bounded Lipschitz set;
application is to the complement of a ball, not a potentially nonsmooth
union of obstacles. Its field satisfies the same real-wavenumber
Helmholtz equation and Sommerfeld condition. FF4 differs by a nonzero
normalizing factor, so zero far field is unchanged. Equal fields have
difference \(O(r^{-2})\), whose squared sphere integral tends to zero.
The source refers elsewhere for the proof of Rellich's lemma; no
independent reading of that cited textbook is claimed.

## HunterPDE2

John K. Hunter, *Notes on Partial Differential Equations*, Chapter 2,
Theorem 2.10 and Corollary 2.11, printed pp.24--25, PDF pp.7--8.
Primary author-hosted chapter:
https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf .
No arXiv identifier or unverified publication year is assigned.
This round re-read the theorem and corollary and their proofs, including
the derivative-estimate Taylor remainder and the open-and-closed
equal-jet argument. The derivative estimate immediately preceding the
theorem was also inspected. No new local PDF download is claimed.

The exact used statements appear in the proof's input list. The
domain is an open connected subset of Euclidean space; the harmonic
lift \(e^{kt}u(z)\) is harmonic because
\(\Delta_{z,t}(e^{kt}u)=e^{kt}(\Delta_z+k^2)u=0\).
Apply it to each real component on the product of \(E\), or \(G_j\),
with an interval. This yields only interior continuation, with no
analytic-wall or through-material assertion.

## HunterPDE4

John K. Hunter, same notes, Chapter 4, Theorems 4.28 and 4.31,
printed pp.114 and 116, PDF pp.26 and 28, with the boundary argument
of Theorem 4.30 on printed pp.115--116.
Primary chapter:
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf .
No arXiv identifier or unverified year is assigned. This round read
the exact statements and the boundary flattening and difference-quotient
argument. The higher-order statements cite a textbook for a detailed
general proof; that textbook was not newly inspected.

The proof states the complete Laplacian specialization used. The
paper's divergence-form principal matrix is the identity here, which
satisfies uniform ellipticity and every coefficient smoothness
requirement. Artificial outer traces are smooth by interior regularity;
a smooth lift makes the truncated solution zero-Dirichlet. Bootstrapping
an existing solution with \(f=k^2u\) plus smooth terms gives every
boundary derivative. The estimate retains an \(L^2\) term, so no
nonresonance or inverse estimate is inferred.

## Internal arguments and comparison facts

The finite boundary-order proof, tube conjugation, harmonic polynomial
recurrences, unmatched graph substitutions, gauge, nodal-interval
inequality, Wronskian argument, and original-domain deformations are
proved inside this candidate. Their proofs are not imported from
global memory, historical R007/R033, the rational-resonance draft,
or an unprinted accepted statement.

Fact 9f9202935386ed39 was retrieved with proof and supplies the exact
matched-jet comparison scope. Its statement is recovered when
\(\delta=0\). Fact e134fee5ad2d6fa8 was recalled only as an orthogonal
scope comparison and is unused. Neither N fact is a predecessor.
The proposed payload therefore has an empty internal predecessor list.
No new literature theorem or numerical assertion was needed.

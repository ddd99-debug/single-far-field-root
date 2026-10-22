# max controlled round15 — natural report

Timestamp: 2026-10-11 14:10:03 UTC
Execution backend: PHAROS.
Same project cb-uniqueness-20261010t153933z and stage20261011T061631Z.
This bounded assignment has a COMPLETE AUTHOR / UNVERIFIED candidate.
No fact_submit was authorized or called; no new fact_id is claimed.
Absolute round cap15 remains; no automatic later author round or stage.

## Actual-interior endpoint

The complete655-line candidate INTERIOR_NODAL_FLUX.md v3 reduces the
FIRST unpaid interior zero-cutoff flux to the explicit regular real-sheet
source measure on every compact subset of the ACTUAL shell interior:

 div V_f=ell_f dX
   +[f(arg a)-f(arg a+pi)] [-Im(v_h bar a)] dH^2|R,

where R is the regular real nodal-sheet locus, a=partial_n U for any
local unit normal, and v_h=-integral_Gamma- h qP uses the entire source.
The density is orientation independent. The measure charges none of
the remaining strata, although its closed support can meet their closure.

The derivation supplies the previously missing integrated estimates:

* A compatible analytic stratification and the actual Helmholtz
  Cauchy-jet recursion exclude two-dimensional critical strata.
  All non-sheet zeros are contained locally in finitely many strata
  of dimension at most1, so H^2 of that exceptional set is zero.
* The original Bierstone--Milman fiber theorem uniformly bounds
  coordinate-line sign intervals for the derivatives of U/|U|.
  Bounded monotone variation on each interval gives their L1 norm.
  No transversality, genericity or source-dependent cutoff sequence
  is assumed.
* The denominator-free full V_f formula gives
  |ell_f|<=C_f ||h|| (1+|grad(U/|U|)|) on separated interior compacts.
  Six scalar-gradient projections and the same fiber theorem prove
  local finiteness of sheet area.
* Finite ball covers with sum r_j^2->0 produce a cutoff eta with
  integral|grad eta|->0. Bounded V_f then removes the exceptional
  flux. Merely noting V_f->0 at singular zeros is not used as proof.
* The amplitude-cutoff fluxes have uniformly bounded local total
  variation and converge as signed measures along the full epsilon
  limit, uniformly on the ACTUAL real L2 source unit ball for each
  fixed continuous compactly supported test.

Every individual nodal-complement component C has its own formula:

 dmu_C=[iota_C^+ f(arg a)-iota_C^- f(arg a+pi)]
                                      [-Im(v_h bar a)] dH^2|R.

Both local sides are retained even when they belong to the same global
component. Bounds are independent of C; no global finite component count
or smooth component boundary is assumed. Arbitrary smooth periodic f
is retained. Pi-periodic tests cancel the full two-sided jump but need
not cancel a one-sided component flux.

The source functional has the exact smooth real kernel

 K_(psi,f)(y)=integral_R psi(X)[f(arg a)-f(arg a+pi)]
                                Im[q(y)P(X,y)bar a(X)]dH^2_X.

All source derivatives and Fubini are justified by finite local area and
compact interior separation. Both actual matched translations and axial
rotations give -Im(v_h bar a)=0 on every regular sheet and pass the
complete interior check.

## Exact remaining source and global questions

For a fixed actual h, all these full-interior phase defects vanish if
and only if the two cos/sin defects vanish, if and only if

 Im[v_h(X)bar(partial_n U(X))]=0 for every X in R.

Thus the remaining uniform condition on physical smooth phase controls
is precisely

 Im[q(.)P(X,.)bar(partial_n U(X))] belongs to Hcal_0^perp
                                                   for every X in R,

with Hcal_0=closure_L2(ker A cap smooth). The candidate proves neither
this inclusion nor its failure. It does not identify Hcal_0 with the
full L2 kernel. These interior phase kernels are distinct from the
original outer real-divisor M_j source moments, which remain unpaid.

No equal-data path, parameter differentiation of an unregularized Haar
measure, outer divisor annihilation or isolated original-pair exclusion
is obtained. General N, X, CB and SC remain OPEN.

## Separate physical-wall trace observation

PHYSICAL_WALL_TRACE_AUDIT.md is a separate self-contained AUTHOR note,
outside the frozen interior candidate. Using only accepted source
traces and the elementary full-vector bound, it shows V_f tends
uniformly to0 on BOTH complete physical walls for each fixed smooth
h in ker A, including critical wall points. The actual smooth tubular
volume bound then makes the wall-distance cutoff term vanish,
uniformly in the amplitude-cutoff multiplier and in C.

At the outer wall this is uniform on the Hcal L2 source unit ball,
by compact cross-wall separation. At the inner wall it is asserted
only for each fixed smooth h; no uniform L2 source estimate is imported.

This pays that physical wall-distance term only. It does not supply
global L1 integrability of ell_f or uniform variation of amplitude
fluxes as compacts exhaust the inner wall. Remaining near-wall nodal
branches are not deleted. It is not used as a premise of the candidate.

## Exact original-source reading

New carrying source: Edward Bierstone and Pierre D. Milman,
Semianalytic and subanalytic sets, Publ. Math. IHES67 (1988),5--42,
DOI10.1007/BF02699126. The original published PDF, its one text
extraction, and rendered printed pp14/21 are preserved in round15/source.

Used statements: Proposition2.10/Corollary2.11, printedp14, and
Theorem3.14, printedp21. Their definitions, complete statements,
proofs and relevant preceding lemmas were actually read; pp14/21
were also visually checked. The proof explicitly verifies all
semianalytic/subanalytic, relative-compactness and fiber hypotheses.
Uniformization was inspected but is not a dependency.

Matlas matched the fiber statement in2110.02397 Proposition3.9 and
stratification in math/0608300 Theorem3.1; these are source-identification
matches, not substituted proof reads or carrying references. The
unsubmitted JSON includes the structured original-source reference.

Accepted inputs ccec61f8b1a236b2 and9777c4cd61c4e2fd are used only at
their actual source/analytic/rigid-control scopes. Accepted0432 ande1a550
are unchanged. The complete round14 phase proof, MAIN29/30 and
operator1322 were read. Their overlapping sheet coefficient is counted
once; every needed local calculation is reproduced in this candidate.

## Published evidence, integrity and native state

Global findings:
- 61f3ba1e70b2df44: the actual semianalytic/capacity plan.
- 8ab475bb6c368936: complete author v2, preserved and superseded.
- d4adf3b6c663e353: COMPLETE final v3 proof evidence.
- 591fa2aea8996aa0: complete separate physical-wall trace evidence.

The v2, final v3 and wall-note evidence were fetched using gm_get and
compared byte-for-byte with their respective full filesystem strings.
All comparisons passed. The native response wrapper was correctly
unwrapped before the comparison; an initial comparison at the wrong
wrapper level did not represent a mathematical or content difference.

Final proof SHA256:
33531376b4fb89260832e2c6fb1be4863cba0ca44dc48ec39383e296fdc839c6.
Unsubmitted candidate JSON SHA256:
acb783317f027a14c3357851497677843faa70b57ad499cfde847376b78ee5b6.
Original BM PDF SHA256:
86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38.

STATEMENT.md, the complete proof, structured CANDIDATE_UNSUBMITTED.json,
SOURCE_AUDIT.md, timely partial, v1/v2 preserved bodies, version diff,
and the separate wall note are available under
stages/20261011T061631Z/results/max/round15/.
One extra terminal LF in the generated statement copy was removed after
preserving that copy, so the statement matches the JSON exactly.
No old-round byte was modified.

Native fact_submit calls:0. No verifier turn is held by max and no
max call is in flight. The existing X16 review was not touched; this
report makes no unobserved claim about its current completion status.
This author audit is not native acceptance or fresh independent review.

## Assessment and recommended next step

Route worth continuing: yes, for the complete coherent local
classification and its exact source consumer. Its author derivation
now reaches the requested actual-interior endpoint; it is ready for
whole-scope native review when lawfully allocated, not fragmentary
coefficient submissions. This report itself allocates no slot or round.

For the general uniqueness mechanism the outlook remains uncertain.
The precise next mathematical obligation is actual-source annihilation
of the interior kernels above, together with the still separate outer
M_j equations and global near-inner-wall integrability. Div V=ell plus
the now identified source measure alone does not force any of these.

No new physical counterpair, root, mode, donor, incident datum or
standalone spectral branch was opened. No helper, mathematical
computation, new main/project/Goal/stage, model/account change, Git or
outward action. Work used reasoning, authorized memory tools, original
literature retrieval, document I/O, PDF reads, diffs and hashes.
The mandatory report was written before ending the controlled round.
Original reserve14:18:05.888300UTC and absolute stop14:21:05.888300UTC
remain unchanged; no automatic later round or stage.

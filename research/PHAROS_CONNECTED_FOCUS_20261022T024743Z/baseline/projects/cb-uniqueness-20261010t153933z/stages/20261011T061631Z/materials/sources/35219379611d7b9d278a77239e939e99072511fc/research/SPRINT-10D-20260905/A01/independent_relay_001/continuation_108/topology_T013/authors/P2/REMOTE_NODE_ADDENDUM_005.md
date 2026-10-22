# Mandatory scope correction to remote-node follow-through 004

P2, 2026-10-04. This addendum qualifies the theorem statement of
REMOTE_NODE_FOLLOWTHROUGH_004.md; read the two files together.
The original 004 bytes are preserved. Their SHA256 is

    486e94dcab88118a73a2ed3928ea61bf940ba8c2b8ccf448f4ec6eb8c19e985f

The lead and P1 independently flagged the same missing explicit
geometric hypothesis: support in a C epsilon old-wall collar alone
does not imply that the reference boundary equals the old wall on the
fixed remote patch used in section 4. In particular such a support
condition would permit uncontrolled small-amplitude reference ripples.
No C2 control of those ripples follows from their small amplitude.

Add the following hypothesis to section 1 of 004:

**Fixed reference-patch hypothesis.** There is a fixed nonempty old
remote-node wall patch Q and a fixed open neighborhood W of its closure,
on both sides of that wall, with positive clearance from every root,
stem and other old wall, such that for j=1,2 and every sufficiently small
epsilon_j,

    D_j,epsilon_j intersect W = D_j^0 intersect W.

All smooth remote-node changes on this neighborhood are made solely
through the ambient diffeomorphism Psi_j,eta of section 1, whose C2
distance to the identity tends to zero. Equivalently the root-only
reference geometry is exactly old on W, before the controlled ambient
node change. There are no additional uncontrolled reference collar edits
on W. Choose the nonzero-normal point and all smaller collars of sections
3-6 inside this fixed patch and neighborhood.

This hypothesis is satisfied by the prescribed P1 star construction:
its root smoothing agrees exactly with old sheets outside the local
joining collars, which shrink about finitely many attachment sites;
the finite centerlines and other nodes have fixed clearance from a
suitable remote patch. The independent node/wall changes are then
the stated real ambient Psi_j. This is a restriction of the general
support-only wording, not an inference from that wording.

With this explicit hypothesis, v_j=U_j composed Psi_j has homogeneous
Dirichlet trace on the fixed old wall throughout W; equations (4.1)-(4.3)
and the uniform local W2,4 estimate in 004 apply there. Its access and
between-graph segments, C033 use, and fixed-ball distinctness argument
are unchanged. The proof remains confined to fixed finite geometry;
there is no uniformity in R/N or at shrinking roots.

The final claimed class is exactly 004 WITH this addendum. General
C epsilon collar perturbations without this hypothesis are not included.
No additional research, angle test or cylinder variant is proposed.

First open arrow remains: finite real node/root/whole-wall replacements
outside this corrected C2-small anchored class -> distinct actual
connected materials with exactly equal complete original-p far fields,
or an exclusion covering all such replacements.

Correctness: corrected scoped author argument, no independent final audit.
Novelty: OLD_COROLLARY / NEW_APPLICATION.
Terminal contribution: M/preparation only; full connected targets open.

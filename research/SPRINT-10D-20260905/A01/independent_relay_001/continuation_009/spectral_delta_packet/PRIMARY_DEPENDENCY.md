# Exact primary dependency: Faber--Krahn on arbitrary open sets

This is the sole additional quantitative paper theorem needed for
the strict-volume part. The three-dimensional spectral count does
not depend on it.

**Dependency used.** If A subset R^3 is nonempty, open and of
finite volume, let lambda_1(A) be the infimum of the Dirichlet
Rayleigh quotient over H10(A), with H10 defined as the closure
of compactly supported smooth functions. Then

    |A|^(2/3) lambda_1(A) >= (4pi/3)^(2/3) pi^2.

If equality holds, there is an open ball B with |B|=|A| and
|A symmetric-difference B|=0.

Only this necessary equality conclusion is used. There is no
assertion that an arbitrary rough open A literally equals B:
removal of capacity-zero sets must not be excluded silently.
No topological or boundary-smoothness assumption is added to A.

**Primary source actually read for this packet.** Lorenzo Brasco
and Giovanni Franzina, *On the Hong-Krahn-Szego inequality for the
p-Laplace operator*, author-hosted complete primary PDF:

https://cvgmt.sns.it/media/doc/paper/520/HKSp_final_rev.pdf

The exact locator in its printed pagination is Section 2, printed
page 7, the assertion headed “Faber-Krahn Inequality”, equation
(2.6). The Sobolev-space definition and weak problem are on printed
page 4; the connected first-eigenfunction assertions are Theorems
2.3 and 2.4 on printed pages 4--5. Section 3, printed pages 7--9,
contains the nodal-domain argument for the two-ball bound.

The local primary PDF and existing complete pdftotext extraction,
both byte-bound in SOURCE_MANIFEST.json, are

    .runtime/generation/data/relay001/continuation_009.refs/
        nodal_brasco_franzina_hks.pdf
        nodal_brasco_franzina_hks.txt

relative to independent_relay_001. The extraction through Section 3
was read directly during preparation of this packet. No new
download, extraction, installation or numerical run was needed.
The full PDF/extracted paper is not copied into this public packet.

**Applicability.** The primary statement allows every finite-volume
open subset of R^N and 1<p<infinity. We use only p=2,N=3.
Its gradient-norm closure definition agrees with H10 defined in
the H1 norm on bounded sets by Poincare. The unit-ball first
eigenvalue at p=2,N=3 is pi^2; PROOF_MAIN.md Section 4 checks the
radial eigenfunction and radius normalization. Thus its equation
(2.6) gives exactly the displayed inequality.

The paper phrases equality as a ball. The present application
deliberately retains only equality modulo null sets, the ordinary
measure-theoretic necessary conclusion of Faber--Krahn, which also
follows from the equality case of the classical symmetrization/
isoperimetric argument. This weaker conclusion suffices because
the physical nodal restriction is extended continuously by zero
before it is compared with a ball eigenfunction.

The source recalls rather than newly proves the classical
Faber--Krahn inequality. Accordingly it is explicitly an imported
standard isoperimetric theorem here, not a theorem claimed proved
from scratch by this packet. The physical strictness is proved
in full in PROOF_MAIN.md Section 4. The sign and simplicity facts
needed here are proved independently in Section 3, so no nonlinear
or disconnected-set p-Laplacian spectral statement is imported.
Neither the quantitative stability results nor the full HKS
theorem are used.

No claim about the original inverse obstacle problem is attributed
to this primary paper.


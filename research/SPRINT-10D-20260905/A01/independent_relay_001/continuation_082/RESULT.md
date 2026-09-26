# C082 / phase076: physical comparison constraints and failed component realizations

The original full-class, fixed-k, fixed-d, coefficient-one-plane sound-soft uniqueness problem remains **UNRESOLVED**. No admissible distinct same-data pair, controlled non-diagonal near-root, or complete uniqueness proof was obtained. This is a researched checkpoint, not original-goal completion.

## Exact service-verified result

The complete statement is [SUBMITTED_STATEMENT_REQ1.md](phase076/SUBMITTED_STATEMENT_REQ1.md); the complete proof, including the actual scattering and rough-domain foundations, is [SUBMITTED_PROOF_REQ1.md](phase076/SUBMITTED_PROOF_REQ1.md). The one actual [fresh return](phase076/resp1_structured.json) says `correct`, with no critical errors or gaps. Exact submitted/returned text and proof hashes are in [ROOT_ARCHIVE_BINDING.json](ROOT_ARCHIVE_BINDING.json). This is conventional mathematical verification, not Lean formalization.

For a hypothetical original same-data pair, let E be the unbounded common exterior and choose the nonempty bounded full comparison region Omega=G2 minus closure(E). Hidden fluid is retained. For the SAME real affine velocity X=Mx+b applied to both actual obstacles, put S=(M+M^T)/2. If the derivative of their complete far-field difference vanishes, the actual field u=U2 restricted to Omega satisfies

    integral_Omega grad(u_a).S grad(u_b)=0,  a,b in {Re,Im}.

Consequently every nonzero positive or negative semidefinite S gives a nonzero full physical derivative and a pair-dependent linear opening of the data difference. Translations and skew parts cannot cancel that conclusion. It does not exclude an isolated equality at the base geometry.

For an actual bounded GLOBAL nonzero component V, the material response z obeys the complete rough boundary-class bound

    dist_k(z,H01(V)) >= sqrt(2) |integral_V grad(U).S grad(conj U)| /(k ||U||_2).

The statement supplies its positive-definite and directional-slab versions. It also proves nonzero frequency slope for any hypothetical original same-data pair and the exact corresponding common-dilation slope at the original fixed k. No uniform far-field inverse or arbitrary wall-control bound is inferred.

## What the two physical routes actually changed

The exclusion route reached the original arbitrary comparison geometry, rather than assuming nesting or a deformation path. A later nonrigid commutator gives a sufficient small-common-strain compensation threshold. This extension has a separate [nonauthor audit](phase076/reviews/R_PHYSICS/NONRIGID_AUDIT.md), and is outside req1. Unrestricted independent wall corrections and isolated same-data pairs remain possible within the logical scope of these tests.

The realization route used a fully specified smooth open cup, its actual unit-plane boundary data, and complete-boundary approximate scattering solves. These computations had no rigorous continuous residual/resolvent enclosure and did not produce a near-root. A subsequent exact proof excludes the WHOLE specified cup family's proposed zero disk, for every R>=2 delta and every positive k: [cup proof](phase076/tasks/C2/cup_followthrough/CUP_RESONANCE_PROOF.md). The all-leading-order conclusion uses a proved rational-degree bound plus 17 exact parameter-polynomial identities, not finite numerical agreement. The separate [independent review and replay](phase076/reviews/R_ANALYSIS/C2_CUP_REVIEW.md) supports the repaired scope; it has no inherited fresh verdict.

Complete component filling preserves the field and connected exterior, but smoothness of the WHOLE replacement boundary remains essential. Exposed old-wall collars obstruct certain comparison-origin fills. The repaired [complete-component follow-through](phase076/tasks/A4/FOLLOWTHROUGH_REPAIRED_2.md) further shows: one-field constant component weights can only keep or erase a component; a constant mixture of the two whole zero-extended physical fields can only be an original endpoint; and a connected hidden-pocket repair with both unit-branch mouths requires actual equality on that entire pocket or a new separating wall. These claims have a separate [full nonauthor review](phase076/reviews/R_GEOMETRY/followthrough_review_0519/FULL_REVIEW.md), outside req1. Their whole-extension and E-preservation hypotheses must not be dropped.

Thus the tested cup, signed reweighting and constant-mixture repairs do not realize the desired object. The remaining arrow is a complete smooth spatial replacement wall with its ACTUAL interior/exterior Cauchy matching, including every original source and hidden-fluid trace. No result here supplies that wall, rules out every such wall, or reduces all original configurations to this construction.

## Attribution and one next decision

Rough comparison geometry, H01 and the two-phase spectral background have classical antecedents: [Ikehata, section 1.1](https://arxiv.org/pdf/1912.05139) and [Stefanov--Uhlmann, Proposition 1](https://www.math.purdue.edu/~stefanov/publications/obst.pdf). The nested frequency method also existed in this project's phase030. These are credited prior foundations; no literature-first claim is made. C033 is reused at its complete original scope.

**One recommended next decision:** investigate the static spatial two-field replacement-wall problem at a genuine critical comparison frontier, using BOTH actual Cauchy traces of U1-U2 on each retained hidden pocket and preserving exposed whole old components. Test a complete smooth separator rather than tuning constant weights or presuming an equality-preserving path. This is a recommendation for a later authorized stage, not an automatically dispatched task or a claim that every original pair reduces to it.

See [ARCHIVE_SCOPE.md](ARCHIVE_SCOPE.md) for evidence levels and repairs, [REPRO.md](REPRO.md) for exact dependencies and computations, and [RESUME.md](RESUME.md) for the real execution boundary. Upload and CI do not promote the mathematics.

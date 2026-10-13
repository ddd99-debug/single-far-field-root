# D1 first actual derivation: exact source periods and wall traces

Run 20261013T041641Z; object J-U001; independent AUTHOR D1; no descendants.
RH_MODE=RETHLAS_ONLY; HISTORY_AWARE within the explicit local read scope.
Requested model gpt-6-astra, reasoning effort ultra, service priority by inheritance. Effective model/backend/service tier UNKNOWN to this author. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.

## Hypotheses and exact object

Use the fixed coefficient-one plane p=exp(ik d.x), k>0, and one actual member (D,G,U,q) of J-U001. G=R^3\cl(D), U=p+s in G, U=0 on the complete smooth wall Gamma, q=partial_nu U with nu pointing from material to fluid. The entire material, wall, and own exterior have the stated CB connectivity. No extra topology or zero-free assumption is made. Let Z={x in G:U(x)=0}. The two fields are equated only in their known common unbounded component E.

Write H=S_Gamma q with kernel exp(ik|x-y|)/(4pi|x-y|). The supplied exact source representation is H=p in D and H=-s in G. Define the mathematical global function

    W(x)=1-exp(-ik d.x)H(x).

Thus W=0 in D and W=exp(-ik d.x)U in G; it is the plane-normalized zero extension, not a physical continuation through material. In distributions on R^3,

    (Delta+2ik d.grad)W=exp(-ik d.y)q(y) delta_Gamma.       (1)

Indeed (Delta+k^2)(p-H)=q delta_Gamma, and conjugation by p gives (1). This retains the full original wall and its actual density.

## First equation and proof

On any piecewise smooth closed curve gamma in G\Z,

    (1/(2pi)) integral_gamma Im(dU/U)
      = (1/(2pi)) integral_gamma Im(dW/W)
      = wind(W composed with gamma,0).                    (2)

The difference of the first two integrands is k d.dx, whose closed-curve integral is zero. Local smooth arguments for the nonvanishing complex function W show that the last integral is its integer winding. In particular the exact source version of the circulation is

    integral_gamma Im[ -d(exp(-ik d.x) S_Gamma q)
                         /(1-exp(-ik d.x) S_Gamma q) ].   (3)

Equation (3) does not free q: q remains the actual full Cauchy density satisfying the source identity in the whole material.

Let eta be a smooth closed curve on Gamma on which q is nowhere zero. The fluid parallel curve is eta_t(y)=y+t nu(y), t>0 small. Smooth one-sided boundary regularity and compactness give, uniformly on eta,

    U(eta_t(y))=t q(y)+O(t^2),
    W(eta_t(y))/t -> b(y):=exp(-ik d.y)q(y).

Since min_eta |q|>0, straight-line interpolation between W(eta_t)/t and b avoids zero for sufficiently small t. Homotopy invariance of winding then gives the exact integer identity

    wind(U composed with eta_t,0)=wind(q composed with eta,0). (4)

The normal coordinate has one positive sign throughout this own-fluid collar. At an additional zero wall inside G the other side changes the trace by -1, which changes the phase by a constant pi and does not change any period.

## Nonautomatic attempted implication

The intended new bridge is to use the entire source identity H=p in D and the actual exterior Cauchy relation to force all relevant q-periods and all interior vortex periods to vanish. Equations (1)-(4) do NOT do this. A connected closed wall permits q:Gamma->C to have zeros; even a nowhere-zero q on a wall with handles can have nonzero periods. For a sphere-like wall, nonvanishing q would remove its own wall periods, but not the periods around zeros lying away from the wall. No inference from material simple connectivity to simple connectivity of G\Z is available.

The first unproved implication is therefore:

    H=p throughout D, H outgoing off the complete actual source,
    and complete sound-soft Cauchy matching
      => the periods carried by the actual interior zeros cannot
         supply the nonzero discrepancy-domain period required by M8.

This is an attempted source/topology constraint, not a proved exclusion.

## Own-fluid, source, and tail checks

All curves in (2)-(3) lie in this field's own G\Z. Formula (4) uses its own outward fluid collar only. No opposing field is evaluated in material; no hidden common-fluid equality is used. The source in (1) contains the complete q, all components of its real/imaginary parts, and no spectral truncation. At infinity s=O(r^-1), so W=1+O(r^-1) uniformly and has a single-valued logarithm outside a sufficiently large ball. Thus far exterior periods are zero, but a homotopy bringing gamma there can meet Z; that obstruction is retained. FF4 is maintained by the kernel 1/(4pi).

## Dependency scope

1. Current TASK.md, actual RUN_CONTRACT.json, and COMMON_ACTUAL_OBJECT_001.md, read completely; their mathematical hypotheses and source normalization are used.
2. inputs/c107/corpus_text/083a535a13a2be4d6a36b41c146d9ede5e465a24.txt, read completely (including sections 1-4 and the auxiliary proof). M8 sections 2-4 give the exact scoped prior requirement: every nonzero component of a bounded Dirichlet discrepancy field must have a nonzero phase period. This is reuse, not a new D1 result. The prior's auxiliary outgoing vortex is not a physical obstacle or pair.
3. The present identities use elementary differentiation, the given representation, one-sided Taylor expansion, and winding homotopy. No new external theorem or public source is invoked.

## Precise next executable deduction

Compute the wall-normal Taylor expansion one order beyond (4), retaining the complex q and the surface curvature, and derive the boundary equation obeyed by a hypothetical wall phase. Test whether the PDE or the full source identity supplies a sign or a restriction on the winding of q. Separately formulate the exact relative-surface period identity with every interior zero intersection retained. These tests can distinguish a genuine source constraint from mere circulation bookkeeping.

## Scope and state

Necessary exact identities only. No existence construction or physical counterexample search was made. N, X, CB, and SC remain OPEN. No verifier request, fresh reviewer, model descendant, Git, Goal, or service action was made. Known prior refusals are respected; local numbered records substitute for unavailable MCP persistence under the current explicit task.

Terminal verdict: CHECKPOINT

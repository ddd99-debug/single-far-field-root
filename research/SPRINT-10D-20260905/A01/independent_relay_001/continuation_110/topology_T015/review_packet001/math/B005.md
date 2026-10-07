# B005 — one actual signed scalar for the weaker rank-one test

AUTHOR_RESEARCH / continuation of B004. The raw source matrix R is uniformly invertible by the new exact low-source calculation. No simple root or rank-one root is assumed. All quantities below are the actual infinite seed response; this is not an arbitrary matrix example.

## Reduced target with a numerical threshold from actual data

Let Cbar be the affine chord of the complete old endpoint C matrices, x=u-.085, r=.005^2-x^2, and K the EXACT old complete-inverse chord correction C=Cbar+rK. Columns are numbered 0,1 (f,-if), rows 1,2. Define

    N(u)=R22(u) C12(u)-R12(u) C22(u),
    Nbar(u)=R22(u) Cbar12(u)-R12(u) Cbar22(u),
    B_rank(u)=R22(u) K12(u)-R12(u) K22(u).

Then N=Nbar+r B_rank and Z12=N/det R. A nonzero N at any actual determinant root proves rank C=1 there. This is sufficient, not necessary: a different entry could exclude C=0 if N happened to vanish.

B004 and the complete endpoint enclosures give, uniformly on I,

    R22>.045102, R12>.139041,
    Cbar12>262.337137, -Cbar22>729.698008.

Therefore

    Nbar > (.045102)(262.337137)+(.139041)(729.698008)
         = 113286881950902 / 10^12 > 113.

The numerator is checked by literal BigInt multiplication (see receipt). Since 0<=r<=1/40000, the SINGLE signed estimate

    B_rank(u) >= -4,520,000                         (5.1)

on I would imply N>0 on I, and hence rank one at EVERY root, including at least one of the actual finite odd-order roots supplied by the old analytic sign argument. No endpoint sign inference is used for (5.1); it is the first unproved inequality of this attempt.

This test is weaker than proving F'<0 and uses only one ACTUAL source phase. It does not require excluding trace Z=2, which the actual endpoint calculation already shows is impossible on the whole interval.

## The exact remaining whole-inverse pairing

For the second true source column j=1, let hbar,hslope,W=T1 hslope+T2 hbar have the old full meanings. Write the two low rows L^(1),L^(2), and set

    ell0=R22 L^(1)-R12 L^(2),
    ell1=R22 L1^(1)-R12 L1^(2),
    ell2=R22 L2^(1)-R12 L2^(2),

where L=L0+xL1+x^2L2. Then exactly

    B_rank=ell0 T^-1 W-ell1 hslope-ell2 hbar.       (5.2)

In particular, preserving just det R, the full inverse norm, or the value of C at the endpoints does not evaluate (5.2). The needed source is the particular W for -if, not an arbitrary residual and not a new Q control.

Split W at normalized row35. The old differentiated-source-tail bound is eta <10^-15+10^-67 H, where H is the maximum full endpoint-solution norm. The old complete-inverse bound is ||T^-1||<8, and both low row norms are <1. Since |R22|+|R12|<.201718,

    |ell0 T^-1 W_tail| <1.613744 eta.              (5.3)

Thus the unresolved term is exactly

    ell0 T^-1 P_(n<35)W-ell1 hslope-ell2 hbar,     (5.4)

with ALL tail feedback in T^-1. A lower bound for (5.4), enlarged by the explicit (5.3), would test (5.1). True endpoint coefficients through43 and the signed whole adjoint response would suffice to evaluate it; CERT serializes neither. They are mathematically defined by the frozen full inverse, not undefined. The preserved old source's precondition()/solve_point() were read to confirm that Rpre and hs are local arrays and that only norms, residual errors, C and determinant are returned. No rerun of those solves was made.

## Outcome, costs, and transfer limitation

The attempt has proved nonsingularity of the actual raw source, computed signed actual full-feedback endpoint matrices, disproved the small-feedback and global trace-separation shortcuts on those very matrices, and reduced the weaker rank-one goal to the explicit single source pairing (5.4). It has NOT bounded (5.4) from below, so it cannot claim rank one at an odd-order root or a non-Lipschitz actual core correction.

Even if rank one and odd order k were later established, the local seed scalar reduction would need the nonzero coefficient and quantitative neighborhood bounds to give a cost proportional to |residual|^(1/k); this is not a bounded linear inverse when k>1. Applying it to positive-t d requires actual perturbation/jet control relative to the vanishing seed singular value and the chosen phase, plus the strong shape/source lift. Analyticity and the already existing ramified arc do not provide these bounds by cancellation of the old arc's own acceleration. No extra protected region or arbitrary iteration-residual correction has been established.

Exactly one first open arrow for this narrowed seed attempt: obtain a signed lower bound for the actual expression (5.4), including (5.3), sufficient to prove N(u*)!=0 at an actual odd-order root (uniform (5.1) would suffice). This is a concrete missing calculation, not a status label or a claimed physical obstruction.

### Immediate arithmetic transcription correction (append-only)

The tool's exact BigInt output for the displayed product sum is **113289870283302 / 10^12**, not 113286881950902 / 10^12 as transcribed above. Use 113289870283302 / 10^12 in that equality. The proved strict lower bound >113 and the sufficient threshold -4,520,000 are unchanged. The returned numerator is saved verbatim in RANK_TARGET_ARITHMETIC.json. This corrects a draft transcription, not the executable arithmetic.

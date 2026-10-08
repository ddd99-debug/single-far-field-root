$ErrorActionPreference='Stop'
$outDir=Join-Path (Get-Location) 'results/c018_topology/T036/authors/C'
$source=Get-Content -Raw 'inputs/c107/corpus_text/00ca9a2ebb04444198323fabf5feddcfedab9b64.txt'
$start=$source.IndexOf('## Lemma 1: finite boundary vanishing order, with a direct proof')
$finish=$source.IndexOf('## Lemma A: no tangent secondary sheet',$start)
if($start -lt 0 -or $finish -lt 0){throw 'Missing full boundary-lemma anchors'}
$foundation=$source.Substring($start,$finish-$start).Trim()
$intro=@'
# Complete author proof — scoped old-method aperture test

The exact current statement is STATEMENT.md. This is an author proof of a restricted test, not an independently verified CB terminal result. C077's variable-angle method is explicitly reused. The full local finite-boundary-order proof below is reproduced from the FULL-read C076 proof blob 00ca9a2ebb04444198323fabf5feddcfedab9b64, carrying C033. Its byte-bound original and scope are in READ_SCOPE.json. No historical verdict is a premise.

## Local foundation, stated and proved in full

'@
$angle=@'

## Local scaled-field angle consequence, with proof

Let two actual Helmholtz fields, smooth up to their respective smooth zero walls, agree after a nonzero constant complex scaling on a common open fluid sector adjacent to a transverse wall intersection. No unbounded access or equality of far fields is assumed. Suppose one real component of the first actual field is nontrivial on its own connected exterior. Then the angle between the tangent planes at every point of that exposed sector edge is a rational multiple of pi.

Indeed all derivatives of the two scaled fields agree on the open sector; continuity to the edge gives identical true-side jets. The preceding boundary lemma gives a finite nonzero leading jet P_m of a nontrivial real component. The true-side Helmholtz equation makes P_m harmonic, and both smooth zero traces make it zero on both tangent planes. Write, with z along their intersection, P_m=sum_a z^a p_a(x,y), and choose the largest a with p_a nonzero. Then Delta_(x,y)p_a=0, since the higher z term is absent. It is homogeneous of positive degree n and zero on both transverse lines. A homogeneous harmonic polynomial in two variables is rho^n(A cos(n theta)+B sin(n theta)); after choosing the first zero line theta=0 it is a nonzero multiple of rho^n sin(n theta). The second zero line therefore has n times its angle in pi Z. The angle between oriented normals is that angle or its supplement, hence also in pi Q. On a connected edge its continuous value must be constant, because a connected interval in a countable set is one point. No vanishing-order bound, simple eigenvalue, constant local order, or analytic extension through material was assumed.

For an actual original-plane U, Re U is nontrivial on every open subset of its connected own exterior: an open zero would continue globally, contradicting Re U((2pi N/k)d)=1+O(1/N). This verifies the hypothesis without changing the incident phase. Equality U=lambda U_S on a component is used only to compare Re U and Re(lambda U_S) there.

## Exact normal calculation used in the concrete geometry

The full geometry and exact two-component decomposition are in GEOMETRY_AND_TOPOLOGY.md and the self-contained C003 below. On n(t)=(0,t,sqrt(1-t^2)), set b=(a+epsilon t)/2 and v=e2-t n, so v is tangent to the sphere, |v|^2=1-t^2, and v.e1=0. At either tied circle r=L plus or minus w sqrt(b), the gradients of F0,F1 are

    g0=plus_or_minus (2sqrt(b)/w)n+(e1-epsilon v)/(2r),
    g1=plus_or_minus (2sqrt(b)/w)n+(-e1-epsilon v)/(2r).

The common radial sign is minus on the inner circle and plus on the outer circle. Thus

    |g0|^2=|g1|^2=4b/w^2+[1+epsilon^2(1-t^2)]/(4r^2),
    g0.g1=4b/w^2+[-1+epsilon^2(1-t^2)]/(4r^2).

Both radial components are nonzero; the opposite e1 components show the gradients are not proportional. Their angle beta satisfies cos(beta)=1-2/Q_pm, where

    Q_pm=16(10 plus_or_minus sqrt(b))^2 b+1+epsilon^2(1-t^2).

Differentiate the product b(10 plus_or_minus sqrt(b))^2: its b derivative is (10 plus_or_minus sqrt(b))(10 plus_or_minus 2sqrt(b)). Since b'=epsilon/2,

    Q_pm'=8epsilon(10 plus_or_minus sqrt(b))(10 plus_or_minus 2sqrt(b))-2epsilon^2 t.

For epsilon=1/8 and -1<t<1, 5/16<b<7/16<1. The inner derivative is strictly greater than 72-1/32=2303/32; the outer derivative is even larger than 100-1/32. Hence each angle varies on the arc. This is an exact analytic inequality, not a floating-point test. Combined with the local scaled-field angle consequence, it excludes constant linear dependence on either entire component or any open subset of it.

'@
$c3=Get-Content -Raw (Join-Path $outDir 'C003_CONCRETE_HIDDEN_COMPONENT_TEST.md')
$c4=Get-Content -Raw (Join-Path $outDir 'C004_NO_FLUID_ENTRY.md')
$closing=@'

## Main scoped assertion and first unsupported terminal implication

The main assertion is exactly STATEMENT.md. The actual smooth CB geometry and two overlap components are constructed above. The full local old lemma and polynomial argument imply the angle test; the exact normals then exclude componentwise dependence. C004 supplies the first-crossing proof using the WHOLE target weak solution, actual copy availability, and both overlap components separately. This establishes the author-level no-entry/restriction statement for the declared aperture.

The first unsupported terminal implication would be to infer from this concrete calibration that every hidden-component transplant fails, or that no enclosing complete second zero wall of this U can exist. Neither implication is made. General J036 still lacks an actual source-normal proportionality completing to a different lawful whole target. Full fixed-output matching, proof acceptance, and global CB uniqueness remain separate.

Reproducibility: inspect the raw-bound selected originals in READ_SCOPE.json; verify the normal differentiation and inequalities symbolically; then check each first-crossing step, particularly the actual intersection closure identity and the local full availability of U_S. No numerical executable or external source is required. Independent review/proof service: NOT_SUBMITTED.
'@
($intro+$foundation+$angle+$c3+"`n`n"+$c4+$closing) | Set-Content -LiteralPath (Join-Path $outDir 'PROOF.md') -Encoding utf8
Get-Item -LiteralPath (Join-Path $outDir 'PROOF.md') | Select-Object Name,Length

$ErrorActionPreference = 'Stop'
$own = Join-Path (Get-Location).Path 'results/c018_topology/T006/authors/C'
$old1 = Join-Path $own 'PROOF.md'
$old2 = Join-Path $own 'INFINITE_OUTER_WALL_TEST.md'
$expected1='9478b8cef8bf8824e7d153cd94fe6cfc34cdac01c436ea333adb99095a6c7fa9'
$expected2='d006ff067a749da9d9b43b3522f57dc8ef4fd138d0ee9b39c6ecb9ef40a9f3d3'
if ((Get-FileHash -LiteralPath $old1).Hash.ToLowerInvariant() -ne $expected1) { throw 'Original PROOF changed' }
if ((Get-FileHash -LiteralPath $old2).Hash.ToLowerInvariant() -ne $expected2) { throw 'Original outer proof changed' }
$p=Get-Content -Raw -LiteralPath $old1
$o=Get-Content -Raw -LiteralPath $old2
$statement=Get-Content -Raw -LiteralPath (Join-Path $own 'CANDIDATE_O_STATEMENT.md')
function Cut-Part([string]$text,[string]$start,[string]$end) {
  $a=$text.IndexOf($start,[StringComparison]::Ordinal)
  if ($a -lt 0) { throw ('Missing marker '+$start) }
  $b=$text.IndexOf($end,$a+$start.Length,[StringComparison]::Ordinal)
  if ($b -lt 0) { throw ('Missing end marker '+$end) }
  return $text.Substring($a,$b-$a)
}
$defs=Cut-Part $p '## Definitions: actual geometry, source and forward residual' '# lemma C1:'
$defs=$defs.Replace('Fix a finite N>=1. The definite competitor tested first is N=3: sixteen real harmonic coefficients per wall, including nonaxisymmetric ones.','Fix a finite N>=1. The inner radius has all real harmonics through degree N; the outer radius is an unrestricted smooth real graph. In particular N=3 allows sixteen real inner coefficients, including nonaxisymmetric ones.')
$defs=$defs.Replace('rho_A,rho_B in V_N.','rho_A in V_N, rho_B an unrestricted smooth real function.')
$lemmas=Cut-Part $p '# lemma C1:' '# lemma C4:'
$lemmas=$lemmas.Replace('not from SECTION or a historical verdict','using only the forward exterior Dirichlet construction')
$lemmas=$lemmas.Replace('In a finite-dimensional open neighborhood of each base point, eta -> F(eta) is real analytic','For any fixed finite-dimensional analytic family of trial outer graphs through the sphere, eta -> F(eta) is real analytic near each base point')
$lemmas=$lemmas.Replace('Every coefficient of rho_A(s),rho_B(s) belongs to V_N.','Every coefficient of rho_A(s) belongs to V_N; no such restriction is imposed on the outer graph.')
$lemmas+=@'

The boundary recurrence referred to as (4), for R=a,b and n>=1, is explicitly

    U_n(R,theta)=-sum_(j=0)^(n-1) sum_(h=1)^(n-j)
       [rho_R(s,theta)^h]_(n-j)/h! * partial_r^h U_j(R,theta).    (4)

Here rho_a=rho_A, rho_b=rho_B and [ ]_q denotes the s^q coefficient. At the inner wall it is the one-sided pulled trace identity just proved; at the outer wall it is ordinary differentiation inside the actual inner fluid domain. At either wall rho_R(0)=0. The order-n term involving the new radius coefficient is q_R rho_(R,n), where q_R=partial_r U0(R); all remaining terms involve earlier radius coefficients.

'@
$import=Cut-Part $p '## external dependency and definitions' '## proof'
$select=@'
# lemma C5: analytic arcs in the complete finite-parameter zero set

## statement

Let M be a finite-dimensional real analytic parameter manifold, and J,t real analytic scalar functions on M. If eta0 is a limit of S={eta:J(eta)=0,t(eta)>0}, then there is a real analytic arc eta(s), defined at s=0, with eta(0)=eta0 and eta(s) in S for all sufficiently small positive s.

'@
$selectProof=@'
## proof

The set S is semianalytic and hence subanalytic. Apply the stated rectilinearization theorem with K={eta0}. Given eta_n in S tending to eta0, for all sufficiently large n select lifts y_n in the finitely many compact L_i with phi_i(y_n)=eta_n. Pass to one i, a convergent subsequence y_n->y*, and one fixed coordinate quadrant Q in phi_i^(-1)(S). Then y* is in the closure of Q and phi_i(y*)=eta0. Choose any v in Q. The segment (1-s)y*+s v belongs to Q for 0<s<1 because each strict sign is preserved and each zero coordinate stays zero. Its image under phi_i is the required analytic arc; shrink s to remain in the chosen parameter chart. Positivity of its analytic t implies a finite first nonzero Taylor coefficient. This is an assertion about the actual complete zero set, not about a preselected regular root path. QED.

'@
$outer=Cut-Part $o '# lemma O1:' '# theorem O:'
$outer=$outer.Replace('This conclusion uses ONLY the inner geometry and physical outgoing solver; the outer geometry has not been truncated.','For clarity, start with the finite-degree U0. At each n<m, recurrence (4) at a contains products of finite inner-radius coefficients and radial derivatives of earlier finite-degree U_j, hence gives finite angular boundary data for U_n. Its incident g_n is finite by C3. The exact spherical outgoing Dirichlet solver therefore has no coefficients outside the union of those finite supports, since H_l(a) is nonzero and outgoing uniqueness fixes each coefficient. This proves the induction using ONLY the inner geometry and physical outgoing solver; the outer geometry has not been truncated.')
$lastProof=Cut-Part $o 'O1 identifies every possible nearby smooth outer wall' '## Meaning and honest boundary'
$lastProof=$lastProof.Replace('Compactness of the seed cylinder gives a common neighborhood as in theorem C.','The absence of an accumulating zero sequence gives an open finite-parameter exclusion neighborhood at each seed. Cover the compact lambda cylinder by finitely many such neighborhoods and choose a sufficiently small tubular neighborhood contained in their union. Simultaneously shrink the scalar-root strip from O1. This supplies delta_N in (S2), further reduced below min(1/2,a/4,(b-a)/4). A C2-small outer graph is pointwise inside this strip and so must be the unique O1 graph if it were a full zero wall.')
$lastProof=$lastProof.Replace('QED.','The inverse similarity x=Oy/k preserves both complete zero walls and the outgoing condition and restores the fixed original k,d. QED.')
$radial=@'
# lemma R: complete fixed-radius radial estimates

## statement

For H_l=j_l+i y_l at every fixed positive radius, H_l is nonzero. On compact complex sets avoiding zero, as l tends to infinity,

    j_l(r)=r^l/(2l+1)!! [1+O(1/l)],
    y_l(r)=-(2l-1)!!r^(-l-1)[1+O(1/l)],
    H_l'(r)/H_l(r)=-(l+1)/r+O(1/l).

Every fixed derivative has the corresponding compact-set bound. For fixed 0<a<b, H_l(b)/H_l(a)=(a/b)^(l+1)[1+O(1/l)].

## proof

The radial equation r^2 v''+2r v'+(r^2-l(l+1))v=0 gives the convergent Frobenius series

    j_l(r)=r^l/(2l+1)!! sum_(m>=0)
       (-r^2/2)^m/[m! product_(h=1)^m(2l+2h+1)],
    y_l(r)=-(2l-1)!!r^(-l-1) sum_(m>=0)
       (-r^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].

Empty products and (-1)!! are one. The l=0 trigonometric formulas and the degree recurrence identify both normalizations, including the absence of an extra regular term in y_l. On |r|<=R the regular sum's successive absolute ratios are at most R^2/[2(2l+3)]. For the irregular sum, l>=1 and m>=1 imply m|2l-2m+1|>=l, giving ratio at most R^2/(2l). For large l, a geometric-series estimate bounds the remainder after the initial term by O(1/l). The logarithmic derivative remainder is controlled by sum m q_l^m=O(1/l), and higher fixed derivatives follow on a larger compact set by Cauchy's estimate. The ratio j_l/y_l is factorially small, so the Hankel derivative and two-radius quotient follow. The Wronskian j_l y_l'-j_l' y_l=r^(-2), obtained from the radial equation and the normalizations, excludes simultaneous real zeros of j_l and y_l. Thus H_l never vanishes at a positive real radius. Low degrees are handled by this Wronskian, not by an asymptotic cutoff. QED.

'@
$finalStatement=($statement -split "`n",2)[1]
$out="# Proof of local finite-inner/all-outer exclusion`n`n"+$defs+"`n"+$radial+"`n"+$lemmas+"`n"+$select+"`n"+$import+"`n"+$selectProof+"`n"+$outer+"`n# theorem O: local exclusion with unrestricted outer wall`n`n## statement`n`n"+$finalStatement+"`n## proof`n`n"+$lastProof
[IO.File]::WriteAllText((Join-Path $own 'CANDIDATE_O_PROOF.md'),$out,[Text.UTF8Encoding]::new($false))
$binding=[ordered]@{
  observed_utc=[DateTime]::UtcNow.ToString('o');
  original_proof_sha256=(Get-FileHash -LiteralPath $old1).Hash.ToLowerInvariant();
  original_outer_proof_sha256=(Get-FileHash -LiteralPath $old2).Hash.ToLowerInvariant();
  originals_unchanged=$true;
  statement_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CANDIDATE_O_STATEMENT.md')).Hash.ToLowerInvariant();
  candidate_proof_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CANDIDATE_O_PROOF.md')).Hash.ToLowerInvariant();
  composition='C1,C2,C3,C3b source parts; general C5 curve-selection deduction; O1-O3 and final theorem; full radial lemma R; only scope/assembly edits documented in script; no prior acceptance inherited'
}
$binding | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $own 'evidence/CANDIDATE_O_BINDING.json') -Encoding utf8
$binding | ConvertTo-Json -Depth 5

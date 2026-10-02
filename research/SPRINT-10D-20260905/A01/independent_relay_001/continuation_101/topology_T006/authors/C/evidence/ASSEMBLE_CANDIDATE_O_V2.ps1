$ErrorActionPreference='Stop'
$own=Join-Path (Get-Location).Path 'results/c018_topology/T006/authors/C'
$oldS=Join-Path $own 'CANDIDATE_O_STATEMENT.md'
$oldP=Join-Path $own 'CANDIDATE_O_PROOF.md'
$hashS=(Get-FileHash -LiteralPath $oldS).Hash.ToLowerInvariant()
$hashP=(Get-FileHash -LiteralPath $oldP).Hash.ToLowerInvariant()
if ($hashS -ne 'a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518') { throw 'First bound statement changed' }
if ($hashP -ne '9cee821dcf706549ced9f576a3f615c0a68c2497156328714588ffe5d5fe114b') { throw 'First bound proof changed' }
$before=Get-Content -Raw -LiteralPath $oldP
$after=$before
$oldStatement=@'
For any fixed finite-dimensional analytic family of trial outer graphs through the sphere, eta -> F(eta) is real analytic near each base point into the fixed real Hilbert space L2(S^2;C). Consequently

    J(eta)=integral_S2 |F(eta)(theta)|^2 dOmega                 (3)

is a real analytic scalar and J=0 if and only if BOTH complete wall equations hold. This use of L2 only encodes exact zero; it is not an analytic dual or an inverse estimate.
'@
$newStatement=@'
Let xi denote ONLY the finite-dimensional parameters of rho_A in V_N and the actual source coordinates (t,z,c,lambda). There is a fixed separated collar C_b={y:||y|-b|<epsilon_b} of the reference outer sphere such that the actual inner field (xi,y)->U_xi(y) is jointly real analytic there and has a holomorphic extension on fixed smaller complex neighborhoods. Its pulled inner combined-field density is analytic into L2(S2).

For any finite-dimensional jointly real-analytic observation family X_sigma(theta) with image in C_b, defined on the compact sphere and having a common small complex extension, the COMPLETE trace

    F(xi,sigma)(theta)=U_xi(X_sigma(theta))

is analytic into the fixed real Hilbert space L2(S2;C). Hence

    J(xi,sigma)=integral_S2 |F(xi,sigma)(theta)|^2 dOmega        (3)

is real analytic and is zero exactly when the entire observed wall is zero, the inner wall already being imposed by the actual forward solver. The arbitrary outer graph space is NOT declared finite-dimensional or parametrized by sigma. O1 later forces every sufficiently close outer zero wall to be its unique analytic graph r_xi, and only after that elimination is the exact residual Z a function of finite-dimensional xi alone. The L2 norm here detects exact zero only; it is not an analytic control dual or inverse estimate.
'@
if (-not $after.Contains($oldStatement)) { throw 'C2 statement block not found' }
$after=$after.Replace($oldStatement,$newStatement)
$oldConclusion='All source traces in (1) depend holomorphically on the finite parameters locally. The separated evaluation of its layer potential on X_B has nonsingular analytic kernels, with a uniform positive real separation and a fixed complex extension margin. Hence (2) is real analytic into L2.'
$newConclusion='All source traces in (1) depend holomorphically on xi locally. At every observation point in the fixed separated collar C_b, the layer kernels are nonsingular and jointly analytic in xi and that point, with a uniform positive real separation and a fixed complex extension margin. Integration against the analytic L2 density proves joint analyticity of U_xi in this collar. Composition with any observation family X_sigma as stated, on its common compact complex charts, gives uniform holomorphic bounds into L2 and hence the claimed trace analyticity. This proof first concerns the inner/source parameters and observation points, not a finite-dimensional parametrization of all possible outer walls.'
if (-not $after.Contains($oldConclusion)) { throw 'C2 conclusion block not found' }
$after=$after.Replace($oldConclusion,$newConclusion)
$after=$after.Replace('The squared real Hilbert norm is a continuous quadratic polynomial, giving (3). The true trace is smooth, so L2-zero means pointwise zero everywhere on the whole outer surface. The exact inner trace was imposed by T_r. QED.','The squared real Hilbert norm is a continuous quadratic polynomial, giving (3). The observed true trace is smooth, so L2-zero means pointwise zero everywhere on that whole observed surface. The exact inner trace was imposed by T_r. QED.')
$anchor='At either wall rho_R(0)=0. The order-n term involving the new radius coefficient is q_R rho_(R,n), where q_R=partial_r U0(R); all remaining terms involve earlier radius coefficients.'
$induction=@'


The full finite-degree induction needed later uses ONLY recurrence (4) at the INNER wall. Suppose t(s) first has a nonzero term at order m and put K=max(N,1). The field U0 has angular degree at most 3. Suppose U_j has degree <=3+Kj for all j<n<m. Each [rho_A^h]_(n-j) is a finite sum of products of h functions in V_N, so has degree <=Nh<=K(n-j), because h<=n-j. Radial derivatives leave angular degree unchanged. Every product on the right side of (4) at a therefore has degree <=3+Kj+K(n-j)=3+Kn. C3 gives incident g_n degree <=3+n<=3+Kn. The exact exterior solution with these data on the reference sphere has no other harmonic degrees: outside their support the incoming regular coefficient and the Dirichlet boundary value both vanish, and H_l(a)!=0 forces the outgoing coefficient to vanish. Consequently U_n has degree <=3+Kn on the whole reference exterior. This proves the induction for EVERY n<m, with every azimuthal order retained. No finite-support claim about a nonzero-parameter field or an unrestricted outer graph has been made.

At n=m the same inner recurrence gives U_m(a) degree <=3+Km. Subtracting kappa U_p, whose entire inner trace is zero, leaves finite incident and boundary data, so U_m-kappa U_p is also finite angular. The independent O1 real-root recursion will supply the needed finite outer coefficients for orders below m; the order-m outer coefficient is allowed to have arbitrarily many angular modes.
'@
if (-not $after.Contains($anchor)) { throw 'Recurrence anchor not found' }
$after=$after.Replace($anchor,$anchor+$induction)
if ($after.Contains('as in theorem C')) { throw 'Omitted theorem C reference remains' }
Copy-Item -LiteralPath $oldS -Destination (Join-Path $own 'CANDIDATE_O_STATEMENT_v2.md')
[IO.File]::WriteAllText((Join-Path $own 'CANDIDATE_O_PROOF_v2.md'),$after,[Text.UTF8Encoding]::new($false))
$oldLines=$before -split "`n"
$newLines=$after -split "`n"
$prefix=0
while ($prefix -lt $oldLines.Count -and $prefix -lt $newLines.Count -and $oldLines[$prefix] -ceq $newLines[$prefix]) { $prefix++ }
$suffix=0
while ($suffix -lt ($oldLines.Count-$prefix) -and $suffix -lt ($newLines.Count-$prefix) -and $oldLines[$oldLines.Count-1-$suffix] -ceq $newLines[$newLines.Count-1-$suffix]) { $suffix++ }
$start=[Math]::Max(0,$prefix-3)
$oldEnd=[Math]::Min($oldLines.Count,$oldLines.Count-$suffix+3)
$newEnd=[Math]::Min($newLines.Count,$newLines.Count-$suffix+3)
$diff=[Collections.Generic.List[string]]::new()
$diff.Add('--- CANDIDATE_O_PROOF.md')
$diff.Add('+++ CANDIDATE_O_PROOF_v2.md')
$diff.Add(('@@ -{0},{1} +{2},{3} @@' -f ($start+1),($oldEnd-$start),($start+1),($newEnd-$start)))
for ($i=$start;$i -lt $oldEnd;$i++) { $diff.Add('-'+$oldLines[$i]) }
for ($i=$start;$i -lt $newEnd;$i++) { $diff.Add('+'+$newLines[$i]) }
[IO.File]::WriteAllLines((Join-Path $own 'CANDIDATE_O_v2.diff'),$diff,[Text.UTF8Encoding]::new($false))
$binding=[ordered]@{
  observed_utc=[DateTime]::UtcNow.ToString('o');
  preserved_statement_sha256=$hashS; preserved_proof_sha256=$hashP;
  statement_v2_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CANDIDATE_O_STATEMENT_v2.md')).Hash.ToLowerInvariant();
  proof_v2_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CANDIDATE_O_PROOF_v2.md')).Hash.ToLowerInvariant();
  diff_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CANDIDATE_O_v2.diff')).Hash.ToLowerInvariant();
  statement_unchanged=$true;
  compactness_argument='Explicit finite cover and tubular/product neighborhood already in preserved bound proof; retained in v2; no theorem C reference';
  scope='Only standalone completeness and parameter-space clarification; no new mathematical route; no acceptance claim'
}
$binding | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $own 'evidence/CANDIDATE_O_BINDING_v2.json') -Encoding utf8
$binding | ConvertTo-Json -Depth 5

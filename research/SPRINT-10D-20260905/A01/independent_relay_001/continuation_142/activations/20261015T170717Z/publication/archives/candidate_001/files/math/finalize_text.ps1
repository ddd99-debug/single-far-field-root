$ErrorActionPreference = 'Stop'
$workspace = (Resolve-Path -LiteralPath '.').Path
$outputDir = Join-Path $workspace 'results/c142'
$enc = New-Object Text.UTF8Encoding $false
$problem = [IO.File]::ReadAllText((Join-Path $workspace 'data/c142.md'))
$proofPath = Join-Path $outputDir 'PROOF.md'
$proof = [IO.File]::ReadAllText($proofPath)
if ($proof.Contains('# theorem T_ell — original complete final target')) { throw 'Final theorem already present; refusing to duplicate or overwrite it.' }
$draftDir = Join-Path $outputDir 'drafts'
[IO.Directory]::CreateDirectory($draftDir) | Out-Null
[IO.File]::Copy($proofPath, (Join-Path $draftDir 'author_before_final_statement_001.md'), $false)
$statementHeader = @'
# C142 — exact T_ell statement and hypotheses

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Complete author candidate, independently
unaccepted. The ten-hour upgrade and current user instructions supersede
historical scheduling text in the original input; the mathematical target
and every hypothesis remain unchanged.

In the stipulated sound-soft scattering problem, fix any real k>0, real
unit direction d, center c in R3, real orthonormal principal axes e1,e2,e3,
and positive semiaxes a1>=a2>=a3>0. Let

    E={x: sum_i [((x-c).e_i)^2/a_i^2] <1}.

For the SAME coefficient-one incident plane p(x)=exp(ik d.x), equality
F_D(.;d,k)=F_E(.;d,k) of the COMPLETE COMPLEX far fields implies D=E.
D is any nonempty bounded path-connected open material whose complete
boundary is compact, embedded, one-sided C-infinity and connected, and
whose own exterior R3closure(D) is connected. No relative position,
nesting, focal-disk inclusion, competitor symmetry, analyticity, convexity,
star shape, smallness, handle restriction, spectral simplicity, low-frequency
condition or incidence-direction exception is added. All multiplicities
and every real k>0, including interior resonances, are retained.

The reference includes strict triaxial, oblate, prolate and spherical cases.
Sphere and prolate are the accurate prior C139/C141 scopes; only strict
triaxial and oblate are new reference coverage in this candidate. This
does not assert uniqueness for two arbitrary nonellipsoidal CB obstacles.

The complete original input follows without shortening. Its operational
history is preserved as text, not executed as a replacement schedule.

````text
'@
# A literal closing four-backtick fence avoids PowerShell escape ambiguity.
$statement = $statementHeader + [Environment]::NewLine + $problem + [Environment]::NewLine + ('`' * 4) + [Environment]::NewLine
[IO.File]::WriteAllText((Join-Path $outputDir 'STATEMENT.md'), $statement, $enc)
$theoremHeader = @'

# theorem T_ell — original complete final target

## statement

The complete original input is reproduced below without shortening. Its
mathematical target is T_ell in section 1, with every original quantifier
and CB hypothesis. Historical scheduling text is retained for identity;
the ten-hour upgrade and current activation instructions control execution.

````text
'@
$theoremProof = @'

## proof

For a1>a3 and 0<=alpha<1, sections 1-5 construct the exact coordinate
operators, entire joint spectrum and full actual coefficient-one field,
including both physical Green layers, every degree/multiplicity, all fixed
derivative tails, single-valued outgoing continuation and both retained
phase corrections. Section 6 pays the exact compact-cut curve theorem
on each of the two same-line restrictions of the full W and Wsharp.
Section 7 compares the fields only in the infinity-accessible component
of the actual competitor exterior and obtains local wall rigidity from
both real wall parameters and both complex ruling directions. Section 8
derives the current-coordinate complete confocal energy exclusion, obtains
accessible-wall containment in partial E, and only then uses positive
distance from the focal disk and the original connected full boundary to
close the entire boundary and material. Section 9 directly includes the
oblate endpoint and supplies the accurate prolate and sphere cases without
a limiting-parameter or missing-source premise. Thus equality of the
stipulated complete complex far fields implies D=E throughout the exact
original T_ell scope.

This is the full author candidate for independent native review, not an
independent verification or final root acceptance. The sole first open
validation arrow is the exact frozen full packet and carrying sources to
the coordinator-owned independent native review. No verified blueprint,
formal proof, broader general-CB conclusion or extension is claimed.
'@
$complete = $proof + [Environment]::NewLine + $theoremHeader + [Environment]::NewLine + $problem + [Environment]::NewLine + ('`' * 4) + [Environment]::NewLine + $theoremProof + [Environment]::NewLine
[IO.File]::WriteAllText($proofPath, $complete, $enc)
[IO.File]::Copy($proofPath, (Join-Path $outputDir 'blueprint.md'), $false)
$statementContainsOriginal = ([IO.File]::ReadAllText((Join-Path $outputDir 'STATEMENT.md'))).Contains($problem)
$proofContainsOriginal = ([IO.File]::ReadAllText($proofPath)).Contains($problem)
$sameBlueprint = (Get-FileHash -LiteralPath $proofPath -Algorithm SHA256).Hash -eq (Get-FileHash -LiteralPath (Join-Path $outputDir 'blueprint.md') -Algorithm SHA256).Hash
$log = 'Original complete input retained in STATEMENT: ' + $statementContainsOriginal + '; retained in final theorem: ' + $proofContainsOriginal + '; blueprint byte identity: ' + $sameBlueprint
[IO.File]::WriteAllText((Join-Path $outputDir 'text_contract_check.log'), $log + [Environment]::NewLine, $enc)
$log
if (-not ($statementContainsOriginal -and $proofContainsOriginal -and $sameBlueprint)) { throw 'Text contract check failed.' }

$ErrorActionPreference = 'Stop'
$c141Base = (Get-Location).Path
$proofPath = Join-Path $c141Base 'results/c141/PROOF.md'
$taskPath = Join-Path $c141Base 'data/c141.md'
$proof = [System.IO.File]::ReadAllText($proofPath)
$task = [System.IO.File]::ReadAllText($taskPath)
if ($proof.Contains('# theorem T_pro_all')) { throw 'Exact final target already present; no duplicate append.' }
$intro = @'

# theorem T_pro_all — exact complete final target

## statement

The complete original input is reproduced below without shortening. Its
unique mathematical target is T_pro_all in section 1, with all its original
quantifiers and CB hypotheses. Historical operational text is preserved for
identity and does not replace the human's finite C141 boundaries.

````text
'@
$ending = @'
````

## proof

For the original k, c, b, d and prolate semiaxes, sections 1–5 construct the
full actual field, its single-valued continuation on Omega x Q, its complete
joint n,m derivative tails and the linear exponential angular estimate,
with the incident coefficient one restored exactly. Section 6 pays the
retained h phase and every hypothesis of the compact-segment curve law on
each of the two same-line restrictions of the full W and Wsharp. Section 7
uses the actual competitor exterior and both real wall parameters to obtain
the entire local common hypersurface, then both ruling directions to force
a complete confocal zero wall. Section 8 reconstructs the arbitrary-d full-
mode confocal exclusion and identifies the whole boundary and material.
Consequently equality of the stipulated complete complex far fields implies
D=E for every parameter and competitor in the exact statement.

This is the complete author candidate for independent review. No independent
native acceptance, verified blueprint or formal proof is claimed before an
actual review returns and binds these exact bytes.
'@
$utf8 = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($proofPath, $proof + $intro + "`n" + $task + "`n" + $ending + "`n", $utf8)
$reread = [System.IO.File]::ReadAllText($proofPath)
if (-not $reread.Contains($task)) { throw 'Verbatim original task embedding failed.' }
Write-Output 'Complete original task embedded verbatim in final theorem section.'

$ErrorActionPreference='Stop'
$authorRoot=Split-Path -Parent $PSScriptRoot
$encoding=New-Object System.Text.UTF8Encoding($false)
$current=[System.IO.File]::ReadAllText((Join-Path $authorRoot 'PROOF.md'))
$edit=Get-Content -Raw (Join-Path $PSScriptRoot 'reverse_v002.json') | ConvertFrom-Json
$start=$current.IndexOf('The outgoing condition selects h_l.')
$finish=$current.IndexOf("`n`nThe resulting spherical-operator conclusions")
if($start -lt 0 -or $finish -le $start){throw 'Edit anchors not found'}
$original=$current.Substring(0,$start)+$edit.oldFirst+$current.Substring($finish)
if(-not $original.Contains($edit.newSecond) -or -not $original.Contains($edit.newGap)){throw 'Reverse edit text missing'}
$original=$original.Replace($edit.newSecond,$edit.oldSecond).Replace($edit.newGap,$edit.oldGap)
$oldPath=Join-Path $PSScriptRoot 'PROOF_v001_reconstructed.md'
$newPath=Join-Path $PSScriptRoot 'PROOF_v002_full_modes.md'
if((Test-Path -LiteralPath $oldPath) -or (Test-Path -LiteralPath $newPath)){throw 'Refusing to overwrite saved revision'}
[System.IO.File]::WriteAllText($oldPath,$original,$encoding)
[System.IO.File]::WriteAllText($newPath,$current,$encoding)
$diff=Compare-Object ($original -split "`n") ($current -split "`n") -SyncWindow 1000 | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'v001_to_v002.line_diff.json'),$diff,$encoding)
$receipt=[ordered]@{v001_preservation='Exact reverse of recorded textual edits; reconstructed after v002, not a contemporaneous backup';python_attempt=@{exit_code=1;stdout='';stderr='';completed_preservation=$false};files=@();current_equals_v002=((Get-FileHash -LiteralPath (Join-Path $authorRoot 'PROOF.md') -Algorithm SHA256).Hash -eq (Get-FileHash -LiteralPath $newPath -Algorithm SHA256).Hash);acceptance_inheritance=$false}
foreach($targetPath in @($oldPath,$newPath)){$receipt.files+=@{name=(Split-Path -Leaf $targetPath);bytes=(Get-Item -LiteralPath $targetPath).Length;sha256=(Get-FileHash -LiteralPath $targetPath -Algorithm SHA256).Hash.ToLower()}}
$json=$receipt | ConvertTo-Json -Depth 8
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'REVISION_RECEIPT.json'),$json,$encoding)
$json

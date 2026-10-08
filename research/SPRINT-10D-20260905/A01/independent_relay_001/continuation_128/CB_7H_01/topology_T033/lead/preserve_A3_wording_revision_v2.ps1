$ErrorActionPreference='Stop'
$taskRoot=Join-Path (Get-Location) 'results/c018_topology/T033'
$source=Join-Path $taskRoot 'route_A/third_author/002_TWO_SOURCE_PHASE_MAP_AND_PLANE_CONTROLS.md'
$utf8=[Text.UTF8Encoding]::new($false)
$body=$utf8.GetString([IO.File]::ReadAllBytes($source))
$nl=if($body.Contains("`r`n")){"`r`n"}else{"`n"}
$new=@('ONE FIRST OPEN ARROW: prove that the complete actual two-source equations','force a negative complete real Hessian direction at every F!=0 stationary','pair in the surviving critical-phase and degenerate-normal cases.') -join $nl
$old=@('ONE FIRST OPEN ARROW: exclude a nonzero radiative null direction K_Bf of','the complete actual phase-transfer map under BOTH source identities, or','extract a negative complete real Hessian direction from those same data.') -join $nl
if(-not $body.Contains($new)){throw 'Exact line-wrapped new wording missing.'}
$prior=$utf8.GetBytes($body.Replace($new,$old))
$hex=([BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($prior))).Replace('-','').ToLower()
if($hex -ne '10b61a0b40edfdc383a15a2cabd662c5040050c3bea4fee595e2eeeae902891a'){throw ('Reconstruction mismatch '+$hex)}
$dest=Join-Path $taskRoot 'prompt_lineage/A3_002_prefinal_wording_BYTE_RECONSTRUCTED.md'
if(Test-Path -LiteralPath $dest){throw 'Existing reconstruction will not be overwritten.'}
[IO.File]::WriteAllBytes($dest,$prior)
[pscustomobject]@{provenance='RECONSTRUCTED by exact author-documented three-line reversal, verified against the author prior SHA; not contemporaneous capture';sha256=$hex;bytes=$prior.Length;original_untouched=$true}|ConvertTo-Json

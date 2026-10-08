$ErrorActionPreference='Stop'
$taskRoot=Join-Path (Get-Location) 'results/c018_topology/T033'
$source=Join-Path $taskRoot 'route_A/third_author/002_TWO_SOURCE_PHASE_MAP_AND_PLANE_CONTROLS.md'
$bytes=[IO.File]::ReadAllBytes($source)
$utf8=[Text.UTF8Encoding]::new($false)
$text=$utf8.GetString($bytes)
$old='ONE FIRST OPEN ARROW: exclude a nonzero radiative null direction K_Bf of the complete actual phase-transfer map under BOTH source identities, or extract a negative complete real Hessian direction from those same data.'
$new='ONE FIRST OPEN ARROW: prove that the complete actual two-source equations force a negative complete real Hessian direction at every F!=0 stationary pair in the surviving critical-phase and degenerate-normal cases.'
if (-not $text.Contains($new)) { throw 'Recorded new wording not found.' }
$prior=$utf8.GetBytes($text.Replace($new,$old))
$sha=[Security.Cryptography.SHA256]::Create()
$hex=([BitConverter]::ToString($sha.ComputeHash($prior))).Replace('-','').ToLower()
if ($hex -ne '10b61a0b40edfdc383a15a2cabd662c5040050c3bea4fee595e2eeeae902891a') { throw ('Reconstructed hash mismatch: '+$hex) }
$dest=Join-Path $taskRoot 'prompt_lineage/A3_002_prefinal_wording_BYTE_RECONSTRUCTED.md'
if(Test-Path -LiteralPath $dest){throw 'Do not overwrite reconstruction.'}
[IO.File]::WriteAllBytes($dest,$prior)
[pscustomobject]@{provenance='RECONSTRUCTED from current file and author recorded exact wording diff; verified against author prior SHA; not a claim of contemporaneous capture';path=$dest;sha256=$hex;bytes=$prior.Length;original_author_file_untouched=$true}|ConvertTo-Json

$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$certRelative='results/c018_topology/T035/lead/certificate002/RESULT.json'
$certPath=Join-Path $taskRoot $certRelative
$data=Get-Content -Raw -LiteralPath $certPath | ConvertFrom-Json
function Parse-Rational($text) {
  $parts=$text.Split('/')
  $a=[System.Numerics.BigInteger]::Parse($parts[0])
  $b=if($parts.Length -eq 2){[System.Numerics.BigInteger]::Parse($parts[1])}else{[System.Numerics.BigInteger]::One}
  if($b -le 0){throw 'nonpositive denominator'}
  [pscustomobject]@{a=$a;b=$b}
}
$thetaLower=Parse-Rational $data.Theta_total[0]
$quarticUpper=Parse-Rational $data.K4_upper
$thetaOK=($thetaLower.a -gt 352*$thetaLower.b)
$quarticOK=($quarticUpper.a -lt 4940*$quarticUpper.b)
$interfaceOK=($data.ordinary_output_N -eq 20 -and $data.both_interfaces.Count -eq 2 -and $data.both_interfaces[0] -eq 19 -and $data.both_interfaces[1] -eq 20)
$modeOK=($data.spheroidal_modes -eq 18)
$countOK=($data.coefficients.'1'.Count -eq 23 -and $data.coefficients.'2'.Count -eq 23)
if(-not ($thetaOK -and $quarticOK -and $interfaceOK -and $modeOK -and $countOK)){throw 'certificate consequence check failed'}
$boundFiles=@($certRelative,'results/c018_topology/T035/scripts/integrate_certificate_001.py','results/c018_topology/T035/scripts/integrate_certificate_002.py')
$bindings=@()
foreach($relative in $boundFiles){
  $path=Join-Path $taskRoot $relative
  $bindings +=[ordered]@{path=$relative;bytes=(Get-Item -LiteralPath $path).Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$result=[ordered]@{
  arithmetic='integer cross multiplication of exact returned rational bounds';
  status='AUTHOR_CONSEQUENCE_CONDITIONAL_ON_FULL_CERTIFICATE_PROOF_AUDIT';
  Theta_strictly_above_352=$thetaOK;K4_strictly_below_4940=$quarticOK;
  interfaces_19_20_retained=$interfaceOK;carrying_modes_0_through_17=$modeOK;
  both_coefficient_arrays_cover_0_through_22=$countOK;
  tau_squared_upper='528/1235';physical_energy_increase_lower='88*tau^2/k^2';
  normal_speed_strong_upper='57078377648739';
  graph_acceleration_range=@('-10/9','0');
  source_bindings=$bindings;
  full_integration_reexecuted_by_C=$false;
  independent_review_acceptance_claimed=$false
}
$json=$result|ConvertTo-Json -Depth 8
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'certificate002_path_check.return.json'),$json,[System.Text.UTF8Encoding]::new($false))
$json

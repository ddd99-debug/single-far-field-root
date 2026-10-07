$ErrorActionPreference='Stop'
$base=(Resolve-Path 'results/c018_topology/T014').Path
$packet=Join-Path $base 'packet02'
$dest=Join-Path $base 'verification01'
if(Test-Path -LiteralPath $dest){throw 'verification01 exists; no overwrite'}
[IO.Directory]::CreateDirectory($dest)|Out-Null
$statement=[IO.File]::ReadAllText((Join-Path $packet 'STATEMENT.md'))
$core=[IO.File]::ReadAllText((Join-Path $packet 'PROOF.md'))
$deps=[IO.File]::ReadAllText((Join-Path $packet 'DEPENDENCIES.md'))
$prior=[IO.File]::ReadAllText((Join-Path $packet 'priors/C037_A.md'))
$nl=[Environment]::NewLine
$proof=$core+$nl+$nl+'# Complete declared dependency scope'+$nl+$nl+$deps+$nl+$nl+'# Exact noncarrying historical comparator (not a premise)'+$nl+$nl+$prior
$encoding=[Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText((Join-Path $dest 'STATEMENT.md'),$statement,$encoding)
[IO.File]::WriteAllText((Join-Path $dest 'FULL_PROOF_ARGUMENT.md'),$proof,$encoding)
$request=[ordered]@{statement=$statement;proof=$proof}
[IO.File]::WriteAllText((Join-Path $dest 'ACTUAL_ARGUMENTS.json'),($request|ConvertTo-Json -Depth 4),$encoding)
$record=[ordered]@{
 prepared_utc=[DateTime]::UtcNow.ToString('o');stage='C109';problem_id='c018_topology/T014';
 object='packet02 complete forward theorem; NOT CB/SC or state extension';
 statement_sha256=(Get-FileHash -LiteralPath (Join-Path $dest 'STATEMENT.md') -Algorithm SHA256).Hash.ToLowerInvariant();
 packet_core_proof_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'PROOF.md') -Algorithm SHA256).Hash.ToLowerInvariant();
 full_proof_argument_sha256=(Get-FileHash -LiteralPath (Join-Path $dest 'FULL_PROOF_ARGUMENT.md') -Algorithm SHA256).Hash.ToLowerInvariant();
 actual_arguments_sha256=(Get-FileHash -LiteralPath (Join-Path $dest 'ACTUAL_ARGUMENTS.json') -Algorithm SHA256).Hash.ToLowerInvariant();
 invocation_status='PREPARED_NOT_YET_CALLED';tool='verify_proof_service';tool_parameters=@('statement','proof');
 existing_transport_timeout_seconds=3600;timeout_configuration_changed=$false;backend='UNKNOWN';
}
[IO.File]::WriteAllText((Join-Path $dest 'PRECALL_BINDING.json'),($record|ConvertTo-Json -Depth 5),$encoding)
$record|ConvertTo-Json -Depth 5


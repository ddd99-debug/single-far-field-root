$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location) 'results/c018_topology/T009'
$map=@(
 @{source='reviews/R1/exact_algebra_v8_output.txt';alias='R1_MATHEMATICAL_ALGEBRA_OUTPUT.txt';kind='successful exact finite rational check';code='reviews/R1/exact_algebra.js'},
 @{source='reviews/R1/algebra_requests_and_errors.txt';alias='R1_MATHEMATICAL_REQUESTS_AND_ERRORS.txt';kind='exact arithmetic attempts and errors';code='reviews/R1/exact_algebra.js'},
 @{source='reviews/R1/python_attempt.json';alias='R1_MATHEMATICAL_PYTHON_FAILURE.txt';kind='failed tool attempt, not mathematical rejection';code='reviews/R1/exact_algebra.py'},
 @{source='reviews/R2/EXACT_ALGEBRA_JS_RUN.json';alias='R2_MATHEMATICAL_ALGEBRA_OUTPUT.txt';kind='successful exact finite rational check';code='reviews/R2/exact_seed_check.js'},
 @{source='reviews/R2/EXACT_ALGEBRA_RUN.json';alias='R2_MATHEMATICAL_PYTHON_FAILURE.txt';kind='failed tool attempt, not mathematical rejection';code='reviews/R2/exact_seed_check.py'}
)
$entries=@()
foreach($item in $map){
 $source=Join-Path $stage $item.source;$alias=Join-Path $stage $item.alias
 if(Test-Path -LiteralPath $alias){throw 'An exact mathematical alias already exists'}
 Copy-Item -LiteralPath $source -Destination $alias
 $sourceSha=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
 $aliasSha=(Get-FileHash -LiteralPath $alias -Algorithm SHA256).Hash.ToLowerInvariant()
 if($sourceSha -ne $aliasSha){throw 'Byte alias mismatch'}
 $entries+=@{source=$item.source;alias=$item.alias;bytes=(Get-Item -LiteralPath $source).Length;sha256=$sourceSha;scope=$item.kind;code=$item.code;code_sha256=(Get-FileHash -LiteralPath (Join-Path $stage $item.code) -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$record=[ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');scope='Finite seed algebra only; does not replace full PDE/infinite-tail proof';all_below_one_million_bytes=$true;split_required=$false;entries=$entries}
[System.IO.File]::WriteAllText((Join-Path $stage 'MATHEMATICAL_EVIDENCE_BINDING.json'),($record|ConvertTo-Json -Depth 8),[System.Text.UTF8Encoding]::new($false))
$request=Get-Content -Raw (Join-Path $stage 'verification/REQUEST_001.json') | ConvertFrom-Json
$sha=[System.Security.Cryptography.SHA256]::Create()
function Get-TextSha([string]$value){([System.BitConverter]::ToString($sha.ComputeHash([System.Text.Encoding]::UTF8.GetBytes($value)))).Replace('-','').ToLowerInvariant()}
$requestBinding=[ordered]@{request_file_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'verification/REQUEST_001.json') -Algorithm SHA256).Hash.ToLowerInvariant();argument_keys=@($request.PSObject.Properties.Name);statement_utf8_sha256=(Get-TextSha $request.statement);proof_utf8_sha256=(Get-TextSha $request.proof);statement_file_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'submission02/STATEMENT.md') -Algorithm SHA256).Hash.ToLowerInvariant();proof_file_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'submission02/SERVICE_PROOF.md') -Algorithm SHA256).Hash.ToLowerInvariant()}
if($requestBinding.statement_utf8_sha256 -ne $requestBinding.statement_file_sha256 -or $requestBinding.proof_utf8_sha256 -ne $requestBinding.proof_file_sha256){throw 'Actual request string binding failed'}
[System.IO.File]::WriteAllText((Join-Path $stage 'verification/ARGUMENT_BINDING_001.json'),($requestBinding|ConvertTo-Json -Depth 6),[System.Text.UTF8Encoding]::new($false))
@{math_aliases=$entries.Count;all_byte_exact=$true;request_arguments_exact=$true}|ConvertTo-Json

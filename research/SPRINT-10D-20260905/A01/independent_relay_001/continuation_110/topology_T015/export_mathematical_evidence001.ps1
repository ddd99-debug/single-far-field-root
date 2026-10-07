$ErrorActionPreference = 'Stop'
$stage = [IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/c018_topology/T015'))
$target = Join-Path $stage 'mathematical_evidence001'
if (Test-Path -LiteralPath $target) { throw 'Existing evidence export is immutable; use a new version.' }
[IO.Directory]::CreateDirectory($target) | Out-Null
$paths = @(
 'authors/B/SEED_SOURCE_PAIRING_EXACT_002.json',
 'authors/B/SEED_SOURCE_PAIRING_EXACT_003.json',
 'authors/B/SEED_SOURCE_PAIRING_CROSSCHECK_004.json',
 'authors/B/RANK_TARGET_ARITHMETIC.json',
 'authors/B/RANK_MAJORANT_ARITHMETIC.json',
 'lead/pencil_sign_exact.stdout.txt',
 'lead/reproduction002/ACTUAL_OUTPUT.txt',
 'lead/reproduction002/RECEIPT.json',
 'reviews/R1/reproduction001/RETURNED_EXACT_003.json',
 'reviews/R1/reproduction001/RETURNED_CROSSCHECK_004.json',
 'reviews/R1/reproduction001/REPRODUCTION_RECEIPT002.json',
 'reviews/R2/reproduction_001/actual_003.json',
 'reviews/R2/reproduction_001/actual_004.json',
 'reviews/R2/reproduction_001/independent_arithmetic.json',
 'reviews/R2/reproduction_001/pencil_actual.stdout.txt',
 'reviews/R2/reproduction_001/receipts.json'
)
$records = @()
foreach ($p in $paths) {
 $source = [IO.Path]::GetFullPath((Join-Path $stage $p))
 if (-not $source.StartsWith($stage + [IO.Path]::DirectorySeparatorChar)) { throw 'Source escaped stage.' }
 if (-not (Test-Path -LiteralPath $source -PathType Leaf)) { throw ('Missing exact evidence: ' + $p) }
 $bytes = [IO.File]::ReadAllBytes($source)
 if ($bytes.Length -ge 1000000) { throw 'A deterministic split is required; do not silently omit.' }
 $alias = $p.Replace('/','__').Replace('\','__') + '.txt'
 $dest = Join-Path $target $alias
 [IO.File]::WriteAllBytes($dest, $bytes)
 $s = (Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
 $d = (Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($s -ne $d) { throw 'Byte-copy mismatch.' }
 $records += [ordered]@{original_stage_path=$p; alias=$alias; bytes=$bytes.Length; source_sha256=$s; alias_sha256=$d; byte_exact=$true}
}
$binding = [ordered]@{scope='Mathematical outputs and scoped reproduction receipts only; no private model streams or public-paper corpora'; conversion='NONE: exact bytes copied under .txt names'; sources_may_be_wrappers='Preserve each complete original. Crosscheck004 wrapper/payload and pencil formatting are NOT asserted byte equal to each other.'; records=$records}
[IO.File]::WriteAllText((Join-Path $target 'BINDING.json'), ($binding | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
[ordered]@{files=$records.Count; binding_sha256=(Get-FileHash -LiteralPath (Join-Path $target 'BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant(); scope='Export only, no new mathematical execution'} | ConvertTo-Json

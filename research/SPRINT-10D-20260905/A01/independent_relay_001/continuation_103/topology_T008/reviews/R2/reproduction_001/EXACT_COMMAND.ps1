$ErrorActionPreference = 'Stop'
$r2Path = Join-Path (Get-Location).Path 'results/c018_topology/T008/reviews/R2'
if (Test-Path -LiteralPath $r2Path) { throw 'R2 already exists; refusing to overwrite' }
New-Item -ItemType Directory -Path $r2Path | Out-Null
$r2Replay = Join-Path $r2Path 'reproduction_001'
New-Item -ItemType Directory -Path $r2Replay | Out-Null
Copy-Item -LiteralPath 'results/c018_topology/T008/submission02/radial_exact_polynomials.mjs' -Destination (Join-Path $r2Replay 'radial_exact_polynomials.mjs')
$r2SourceHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $r2Replay 'radial_exact_polynomials.mjs')).Hash.ToLowerInvariant()
if ($r2SourceHash -ne 'e88ebca8b4592e91908ca0ff2c0480c9ed7a95ade57dbb2dc1383be3d9fcd7ab') { throw 'Source hash mismatch' }
node --version
node (Join-Path $r2Replay 'radial_exact_polynomials.mjs')
$r2NodeExit = $LASTEXITCODE
'NODE_EXIT_CODE=' + $r2NodeExit
if ($r2NodeExit -ne 0) { throw 'Exact replay failed' }
$r2OutputHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $r2Replay 'radial_exact_polynomials.output.txt')).Hash.ToLowerInvariant()
'SOURCE_SHA256=' + $r2SourceHash
'OUTPUT_SHA256=' + $r2OutputHash
if ($r2OutputHash -ne 'e954e252881d84c619d8289171e1beaf9894944ac1b6c37ab04438a7d87770f0') { throw 'Output hash mismatch' }
'FROZEN_OUTPUT_BYTE_HASH_MATCH=True'

param([Parameter(Mandatory=$true)][string]$Path,[Parameter(Mandatory=$true)][string]$Target,[Parameter(Mandatory=$true)][string]$Mechanism)
$base = (Get-Location).Path
$resolved = (Resolve-Path -LiteralPath $Path).Path
if (-not $resolved.StartsWith($base + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
$entry = [ordered]@{round='CB2D-R003-20261016';role='C';target=$Target;parent_RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';pre_dispatch_at_utc=[DateTime]::UtcNow.ToString('o');prompt_path=$Path;bytes=(Get-Item -LiteralPath $resolved).Length;sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant();mechanism=$Mechanism}
$entry | ConvertTo-Json -Compress | Add-Content -LiteralPath runtime/C_DISPATCH_LEDGER.jsonl -Encoding utf8
$entry | ConvertTo-Json -Compress

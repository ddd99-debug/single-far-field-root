param([Parameter(Mandatory=$true)][string]$MessageFile,[Parameter(Mandatory=$true)][string]$Recipient,[Parameter(Mandatory=$true)][string]$Mechanism)
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path.TrimEnd('\') + '\'
$resolved = (Resolve-Path -LiteralPath $MessageFile).Path
if (-not $resolved.StartsWith($root,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
$bytes = [System.IO.File]::ReadAllBytes($resolved)
$entry=[ordered]@{round='R006';lane='B';file=$MessageFile;sha256=(Get-FileHash -LiteralPath $MessageFile -Algorithm SHA256).Hash.ToLowerInvariant();bytes=$bytes.Length;utc=[DateTime]::UtcNow.ToString('o');recipient=$Recipient;mechanism=$Mechanism;parent_RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';transport_visibility='Visible pre-dispatch text only; protected transport is not byte authentication'}
$utf8=New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::AppendAllText((Join-Path $root 'results/cb2d/CB2D-R001-20261016/lanes/B/DISPATCH_LEDGER.jsonl'),($entry|ConvertTo-Json -Compress)+"`n",$utf8)
$entry|ConvertTo-Json -Compress

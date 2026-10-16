param([Parameter(Mandatory=$true)][string]$Path,[Parameter(Mandatory=$true)][string]$Target,[Parameter(Mandatory=$true)][string]$Mechanism)
$root=(Get-Location).Path
$p=[IO.Path]::GetFullPath((Join-Path $root $Path))
if (-not $p.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
$b=[IO.File]::ReadAllBytes($p)
$rec=[ordered]@{round='CB2D-R003-20261016';role='B';target=$Target;parent_RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';pre_dispatch_at_utc=[DateTime]::UtcNow.ToString('o');prompt_path=$Path;bytes=$b.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLower();mechanism=$Mechanism}
$line=$rec | ConvertTo-Json -Compress
[IO.File]::AppendAllText((Join-Path $root 'runtime/B_DISPATCH_LEDGER.jsonl'),$line+"`n",[Text.UTF8Encoding]::new($false))
$line

param(
    [Parameter(Position=0, ValueFromRemainingArguments=$true)]
    [string[]]$PharosArgs
)
$ErrorActionPreference = 'Stop'
if (-not $PharosArgs -or $PharosArgs.Count -eq 0) {
    $PharosArgs = @('doctor')
}
$payload = ConvertTo-Json -InputObject @($PharosArgs) -Compress
$encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($payload))
& wsl.exe --distribution Ubuntu-24.04 --cd /home/ddd/src/Pharos --exec /home/ddd/src/Pharos/runtime/venv/bin/python /mnt/g/AI4Math/Pharos-local/bridge.py $encoded
exit $LASTEXITCODE

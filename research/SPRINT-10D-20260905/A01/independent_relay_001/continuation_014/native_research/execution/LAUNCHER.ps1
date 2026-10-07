$ErrorActionPreference = 'Stop'
$c014Root = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$c014Dir = Join-Path $c014Root 'logs/relay001/continuation_014'
if (Test-Path -LiteralPath $c014Dir) { throw 'Existing one-shot log directory: preserve; do not duplicate uncertain launch.' }
New-Item -ItemType Directory -Path $c014Dir | Out-Null
$c014Log = Join-Path $c014Dir 'native.log'
$c014Final = Join-Path $c014Dir 'final.md'
$c014Status = Join-Path $c014Dir 'run_status.json'
$c014State = @{ state='running'; model='gpt-6-astra'; effort='ultra'; fresh_session=$true; problem_id='relay001/continuation_014'; started_at_utc=(Get-Date).ToUniversalTime().ToString('o') }
function Save-C014State { [System.IO.File]::WriteAllText($c014Status, ($c014State | ConvertTo-Json), [System.Text.UTF8Encoding]::new($false)) }
Save-C014State
Write-Output ($c014State | ConvertTo-Json -Compress)
Set-Location -LiteralPath $c014Root
$c014Exit = 1
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $c014Root `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $c014Final `
      'Use native AGENTS.md and solve the exact original problem in data/relay001/continuation_014.md. Use problem_id=relay001/continuation_014 and reference_dir=data/relay001/continuation_014.refs if it exists. First read the full current input, initialize native memory and save your own preliminary judgment before selected old proofs. Follow the exact current output/freeze boundaries. Actually pursue an original physical fixed-plane proof or counterexample mechanism, using the full current staged input and choosing a substantive original-target method distinct from the bounded physical upper-halfspace spectrum investigation assigned outside your session. Choose your method independently and perform real research; a local lemma is not the original endpoint.' `
      2>&1 | Out-File -LiteralPath $c014Log -Encoding utf8
    $c014Exit = $LASTEXITCODE
}
catch { $_ | Out-File -LiteralPath $c014Log -Append -Encoding utf8; $c014Exit = 1 }
finally {
    $c014State.state='terminal'
    $c014State.exit_code=$c014Exit
    $c014State.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-C014State
}
Write-Output ($c014State | ConvertTo-Json -Compress)
exit $c014Exit

[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [ValidateSet('doctor', 'setup-update', 'permissions', 'status', 'graph-sync', 'check', 'dry-run', 'run-one', 'resume-run')]
    [string] $Action = 'doctor',

    [string] $TaskId,
    [string] $RunId = 'latest',
    [string] $Project = 'ConjectureLab',
    [int] $TimeoutSeconds = 3600,
    [string] $Distro = 'Ubuntu-24.04',
    [string] $Workspace = 'G:\AI4Math\horizon-conjecture-lab',
    [string] $WslWorkspace = '/mnt/g/AI4Math/horizon-conjecture-lab'
)

$ErrorActionPreference = 'Stop'

function Invoke-HorizonWsl {
    param([Parameter(Mandatory = $true)][string] $Command)

    $prelude = 'export PATH="/home/ddd/.local/bin:/home/ddd/.npm-global/bin:/home/ddd/.elan/bin:/home/ddd/bin:$PATH"; export CODEX_HOME="/home/ddd/.codex"; '
    if ($WslWorkspace -notmatch '^/[A-Za-z0-9._/-]+$' -or $WslWorkspace -match '(^|/)\.\.($|/)') {
        throw 'WslWorkspace must be an absolute WSL path containing only letters, digits, dot, underscore, slash, and hyphen.'
    }
    $quotedRoot = "'" + $WslWorkspace + "'"
    & wsl.exe -d $Distro -- bash -lc ($prelude + 'cd ' + $quotedRoot + '; ' + $Command)
    if ($LASTEXITCODE -ne 0) {
        throw "WSL/Horizon command failed with exit code ${LASTEXITCODE}: $Command"
    }
}

function Assert-SafeTaskId {
    if ([string]::IsNullOrWhiteSpace($TaskId)) {
        throw "-TaskId is required for '$Action'."
    }
    if ($TaskId -notmatch '^[A-Za-z0-9._-]+$') {
        throw 'TaskId may contain only letters, digits, dot, underscore, and hyphen.'
    }
}

function Assert-SafeRunId {
    if ($RunId -notmatch '^(latest|[0-9]+)$') {
        throw 'RunId must be latest or a numeric Horizon run id.'
    }
}

if (-not (Test-Path -LiteralPath $Workspace -PathType Container)) {
    throw "Horizon conjecture workspace is missing: $Workspace"
}

$configPath = Join-Path $Workspace 'config.yaml'
if (-not (Test-Path -LiteralPath $configPath -PathType Leaf)) {
    throw "Horizon config is missing: $configPath"
}

switch ($Action) {
    'doctor' {
        $configText = Get-Content -LiteralPath $configPath -Raw
        $requiredConfig = @(
            'harness: codex-frontier-safe',
            'model: gpt-6-astra',
            'effort: ultra',
            'sandbox: workspace-write',
            'bypass_sandbox: false',
            'allow_launch_tasks: false',
            'allow_launch_runs: false',
            'rev: v4.34.0-rc2'
        )
        foreach ($needle in $requiredConfig) {
            if (-not $configText.Contains($needle)) {
                throw "Required safe Horizon setting is missing: $needle"
            }
        }

        $health = Invoke-RestMethod -Uri 'http://127.0.0.1:8193/health' -TimeoutSec 10
        if ($health.status -ne 'ok') {
            throw "Rethlas verifier is not healthy: $($health | ConvertTo-Json -Compress)"
        }
        Write-Output "[OK] Rethlas verifier 8193: model=$($health.model) effort=$($health.reasoning_effort)"
        Write-Output '[OK] Horizon safe config markers are present.'

        $resolvedWorkspace = (Resolve-Path -LiteralPath $Workspace).Path.TrimEnd('\')
        $mappedWorkspace = (& wsl.exe -d $Distro -- wslpath -w $WslWorkspace).Trim().TrimEnd('\')
        if ($LASTEXITCODE -ne 0 -or -not [string]::Equals($resolvedWorkspace, $mappedWorkspace, [System.StringComparison]::OrdinalIgnoreCase)) {
            throw "Windows/WSL workspace mismatch: Windows=$resolvedWorkspace WSL=$mappedWorkspace"
        }
        Write-Output "[OK] Windows/WSL workspace mapping: $resolvedWorkspace"

        Invoke-HorizonWsl 'type -P horizon | grep -Fxq "/home/ddd/.local/bin/horizon" && readlink -f /home/ddd/.local/bin/horizon | grep -Fxq "/home/ddd/src/Archon-Horizon/.venv/bin/horizon" && horizon --version'
        Invoke-HorizonWsl 'horizon permissions --json'
        Invoke-HorizonWsl '/home/ddd/src/Archon-Horizon/.venv/bin/python -I scripts/validate_horizon_child_codex.py'
        # Execute Codex only after the child-equivalent resolver has certified it.
        Invoke-HorizonWsl 'codex --version'
        Invoke-HorizonWsl 'codex login status'
        Invoke-HorizonWsl 'lean --version'
        Invoke-HorizonWsl 'lake --version'
        Invoke-HorizonWsl 'command -v git && command -v rg && command -v pdftotext && command -v dot && command -v bwrap && command -v uvx && command -v jq'
        Invoke-HorizonWsl '/home/ddd/src/Archon-Horizon/.venv/bin/python scripts/validate_horizon_config.py --require-codex-config'
        Invoke-HorizonWsl 'python3 scripts/validate_handoff.py'
    }
    'setup-update' {
        Invoke-HorizonWsl 'horizon init --update --json'
    }
    'permissions' {
        Invoke-HorizonWsl 'horizon permissions --json'
    }
    'status' {
        Invoke-HorizonWsl 'horizon ps'
        Invoke-HorizonWsl 'horizon task list --json'
        Invoke-HorizonWsl 'horizon roadmap list'
        Invoke-HorizonWsl 'horizon usage --json'
    }
    'graph-sync' {
        if ($Project -notmatch '^[A-Za-z0-9._-]+$') {
            throw 'Project may contain only letters, digits, dot, underscore, and hyphen.'
        }
        Invoke-HorizonWsl "horizon graph -p $Project sync"
    }
    'check' {
        if ($TimeoutSeconds -lt 1) {
            throw '-TimeoutSeconds must be positive.'
        }
        Invoke-HorizonWsl "horizon check --timeout $TimeoutSeconds"
    }
    'dry-run' {
        Assert-SafeTaskId
        Invoke-HorizonWsl "horizon run $TaskId --rounds 1 --dry-run --no-dashboard --json"
    }
    'run-one' {
        Assert-SafeTaskId
        # This WSL/Codex nesting has previously misread an outer process marker.
        # Until a dedicated regression test clears the workaround, disable only
        # the child session's automatic pre-command synchronizer; the agent still
        # performs explicit inbox/state reads.
        Invoke-HorizonWsl "ARCHON_HORIZON_NO_SYNC=1 horizon run $TaskId --rounds 1 --no-dashboard"
    }
    'resume-run' {
        Assert-SafeRunId
        Invoke-HorizonWsl "ARCHON_HORIZON_NO_SYNC=1 horizon run --resume $RunId --rounds 1 --no-dashboard"
    }
}

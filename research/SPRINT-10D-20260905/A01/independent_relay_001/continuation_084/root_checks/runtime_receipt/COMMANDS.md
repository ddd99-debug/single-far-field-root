# C084 exact minimal read-only commands

The same existing native entry point was invoked once:

    & 'C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1' -Action doctor

For each checkout C:/Users/dell/src/Rethlas and C:/Users/dell/src/Archon-Horizon:

    git --no-optional-locks -C <repo> remote -v
    git --no-optional-locks -C <repo> branch --show-current
    git --no-optional-locks -C <repo> rev-parse HEAD
    git --no-optional-locks -C <repo> status --short

Official remote comparisons and existing verifier health:

    git ls-remote --symref https://github.com/frenzymath/Rethlas.git HEAD
    git ls-remote --symref https://github.com/frenzymath/Archon-Horizon.git HEAD
    Invoke-RestMethod -Uri 'http://127.0.0.1:8092/health' -TimeoutSec 10

WSL read-only observations used wsl.exe -d Ubuntu-24.04 -- /home/ddd/src/Archon-Horizon/.venv/bin/python -c <read-only Python> with subprocess timeout 45 seconds:

    git --no-optional-locks -C /home/ddd/src/Archon-Horizon remote -v
    git --no-optional-locks -C /home/ddd/src/Archon-Horizon branch --show-current
    git --no-optional-locks -C /home/ddd/src/Archon-Horizon rev-parse HEAD
    git --no-optional-locks -C /home/ddd/src/Archon-Horizon status --short
    git ls-remote --symref https://github.com/frenzymath/Archon-Horizon.git HEAD
    git --no-optional-locks -C /mnt/g/AI4Math/horizon-conjecture-lab/.lake/packages/mathlib rev-parse HEAD

Installed version was read via importlib.metadata.version("archon-horizon"). The existing lean-toolchain and mathlib name/url/rev/inputRev from lake-manifest.json were read. No raw config/account contents were saved.

The doctor action supplies actual Lean/Lake versions and existing runtime/config/handoff checks. Its permissions JSON and account/identity output lines are omitted from the saved text. It was not a model smoke test and did not dispatch a model request.

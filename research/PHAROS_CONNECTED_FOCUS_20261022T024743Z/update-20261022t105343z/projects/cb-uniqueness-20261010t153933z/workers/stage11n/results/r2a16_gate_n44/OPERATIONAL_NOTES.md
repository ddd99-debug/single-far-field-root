# Read-only CLI probes

execution_backend: PHAROS. Worker stage11n, round44.

- `pharos --version` returned CLI usage, exit 2; it does not expose a
  version option. No installed-version number is asserted.
- `pharos status --help` returned the documented read-only syntax.
- `pharos status cb-uniqueness-20261010t153933z --json` returned exit 1:
  status is unavailable from worker homes, which permit only compute,
  usage and render through that CLI. This restriction was respected;
  no root working-directory change, bypass or repeat was attempted.

The native fact_submit remains the actual verification call; CLI status
did not start a gate, retrieve a verdict, or change project state.

#!/usr/bin/env bash
set -euo pipefail
cd /home/ddd/src/Pharos
source scripts/env.sh
case "${1:-doctor}" in
  watch)
    shift
    exec /home/ddd/src/Pharos/runtime/venv/bin/python -B -u /mnt/g/AI4Math/Pharos-local/status_watch.py "$@"
    ;;
  ops|codex)
    shift
    exec codex "$@"
    ;;
  shell)
    shift
    exec bash -i "$@"
    ;;
  login)
    shift
    exec bash scripts/setup-codex.sh login "$@"
    ;;
  *)
    exec pharos "$@"
    ;;
esac

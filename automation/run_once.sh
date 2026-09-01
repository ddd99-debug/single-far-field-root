#!/usr/bin/env bash
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$(CDPATH= cd -- "$script_dir/.." && pwd)
config_path=${SFF_AUTOPILOT_CONFIG:-"${XDG_CONFIG_HOME:-$HOME/.config}/sff-autopilot/config.toml"}
python_bin=${SFF_AUTOPILOT_PYTHON:-}
[ -n "$python_bin" ] || python_bin=$(command -v python3 || command -v python || true)
case "$python_bin" in
    /*) ;;
    *) printf '%s\n' 'CHECKPOINT: SFF_AUTOPILOT_PYTHON must be an absolute executable path under systemd' >&2; exit 2 ;;
esac
[ -x "$python_bin" ] || { printf '%s\n' 'CHECKPOINT: configured Python executable is unavailable' >&2; exit 2; }

cd "$repo"

if [ "${1:-}" = "--smoke-test-issue" ]; then
    exec "$python_bin" -m automation.smoke_test --config "$config_path"
fi

if [ "${1:-}" = "--config" ] && [ -n "${2:-}" ]; then
    config_path=$2
fi
exec "$python_bin" -m automation.dispatcher --config "$config_path" --once

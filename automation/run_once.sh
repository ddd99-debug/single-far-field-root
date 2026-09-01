#!/usr/bin/env bash
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
config_path=${SFF_AUTOPILOT_CONFIG:-"${XDG_CONFIG_HOME:-$HOME/.config}/sff-autopilot/config.toml"}

if [ "${1:-}" = "--smoke-test-issue" ]; then
    exec python3 "$script_dir/smoke_test.py" --config "$config_path"
fi

if [ "${1:-}" = "--config" ] && [ -n "${2:-}" ]; then
    config_path=$2
fi
exec python3 "$script_dir/dispatcher.py" --config "$config_path" --once

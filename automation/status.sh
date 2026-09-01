#!/usr/bin/env bash
set -eu

config_path=${SFF_AUTOPILOT_CONFIG:-"${XDG_CONFIG_HOME:-$HOME/.config}/sff-autopilot/config.toml"}
printf 'config: %s\n' "$config_path"
if [ -f "$config_path" ]; then
    printf 'config permissions: '
    stat -c '%a' "$config_path" 2>/dev/null || true
else
    printf 'not installed\n'
    exit 1
fi
state_dir="${XDG_STATE_HOME:-$HOME/.local/state}/sff-autopilot"
printf 'state: %s\n' "$state_dir"
find "$state_dir" -maxdepth 1 -name 'ledger-*.json' -type f -print 2>/dev/null || true
systemctl --user is-active "sff-autopilot@B.timer" 2>/dev/null || true
systemctl --user is-active "sff-autopilot@A.timer" 2>/dev/null || true

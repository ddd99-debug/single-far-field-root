#!/usr/bin/env bash
set -eu

config_dir="${XDG_CONFIG_HOME:-$HOME/.config}/sff-autopilot"
state_dir="${XDG_STATE_HOME:-$HOME/.local/state}/sff-autopilot"
printf 'This stops SFF user timers and removes only %s and %s. No repository will be deleted. Continue? [y/N] ' "$config_dir" "$state_dir"
read -r answer
[ "$answer" = y ] || [ "$answer" = Y ] || exit 0
systemctl --user disable --now sff-autopilot@A.timer sff-autopilot@B.timer 2>/dev/null || true
rm -rf -- "$config_dir" "$state_dir"
rm -f -- "$HOME/.config/systemd/user/sff-autopilot@.service" "$HOME/.config/systemd/user/sff-autopilot@.timer"
systemctl --user daemon-reload 2>/dev/null || true
printf '%s\n' 'SFF autopilot private configuration/state removed; research clones were preserved.'

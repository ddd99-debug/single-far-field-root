#!/usr/bin/env bash
set -eu

role=A
login=ddd99-debug
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=""
while [ "$#" -gt 0 ]; do
    case "$1" in
        --repo) repo=${2:?missing repository path}; shift 2 ;;
        *) printf 'usage: %s --repo /absolute/path/to/single-far-field-root\n' "$0" >&2; exit 2 ;;
    esac
done
[ -n "$repo" ] || { printf '%s\n' 'missing --repo' >&2; exit 2; }
repo=$(CDPATH= cd -- "$repo" && pwd)

command -v git >/dev/null || { printf '%s\n' 'CHECKPOINT: git is unavailable' >&2; exit 2; }
command -v gh >/dev/null || { printf '%s\n' 'CHECKPOINT: gh is unavailable; sign in with existing GitHub authentication first' >&2; exit 2; }
command -v codex >/dev/null || { printf '%s\n' 'CHECKPOINT: codex is unavailable; install/sign in normally first' >&2; exit 2; }
[ -d "$repo/.git" ] || { printf '%s\n' 'CHECKPOINT: --repo is not a Git clone' >&2; exit 2; }
[ "$(git -C "$repo" config --get remote.origin.url)" = "https://github.com/ddd99-debug/single-far-field-root.git" ] || { printf '%s\n' 'CHECKPOINT: origin must be ddd99-debug/single-far-field-root' >&2; exit 2; }
[ "$(gh api user --jq .login)" = "$login" ] || { printf '%s\n' 'CHECKPOINT: gh login does not match Device A' >&2; exit 2; }

config_dir="${XDG_CONFIG_HOME:-$HOME/.config}/sff-autopilot"
state_dir="${XDG_STATE_HOME:-$HOME/.local/state}/sff-autopilot"
escaped_repo=$(printf '%s' "$repo" | sed 's/[&|]/\\&/g')
umask 077
mkdir -p "$config_dir" "$state_dir"
chmod 700 "$config_dir" "$state_dir"
config="$config_dir/config.toml"
if [ ! -e "$config" ]; then
    cp "$script_dir/config.example.toml" "$config"
    sed -i "s|/absolute/path/to/single-far-field-root|$escaped_repo|; s|role = \"B\"|role = \"$role\"|; s|github_login = \"yuezidd-eng\"|github_login = \"$login\"|" "$config"
    chmod 600 "$config"
fi

codex --help >"$state_dir/codex-help.txt" 2>&1 || true
codex exec --help >"$state_dir/codex-exec-help.txt" 2>&1 || true
if systemctl --user show-environment >/dev/null 2>&1; then
    mkdir -p "$HOME/.config/systemd/user"
    sed "s|@REPO@|$escaped_repo|g" "$script_dir/systemd/sff-autopilot@.service" >"$HOME/.config/systemd/user/sff-autopilot@.service"
    cp "$script_dir/systemd/sff-autopilot@.timer" "$HOME/.config/systemd/user/sff-autopilot@.timer"
    systemctl --user daemon-reload
    printf 'Installed. Enable with: systemctl --user enable --now sff-autopilot@A.timer\n'
else
    printf 'systemctl --user is unavailable. Fallback: bash %s/run_once.sh\n' "$script_dir"
fi
printf 'Rethlas remains disabled until all A-only gates and a local explicit command are configured. Set only codex_noninteractive_args after local capability inspection.\n'

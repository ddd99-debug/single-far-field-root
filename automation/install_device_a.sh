#!/usr/bin/env bash
set -eu

role=A
login=ddd99-debug
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=""
enable=0
while [ "$#" -gt 0 ]; do
    case "$1" in
        --repo) repo=${2:?missing repository path}; shift 2 ;;
        --enable) enable=1; shift ;;
        *) printf 'usage: %s --repo /absolute/path/to/single-far-field-root [--enable]\n' "$0" >&2; exit 2 ;;
    esac
done
[ -n "$repo" ] || { printf '%s\n' 'missing --repo' >&2; exit 2; }
repo=$(CDPATH= cd -- "$repo" && pwd)

git_bin=$(command -v git) || { printf '%s\n' 'CHECKPOINT: git is unavailable' >&2; exit 2; }
gh_bin=$(command -v gh) || { printf '%s\n' 'CHECKPOINT: gh is unavailable; sign in with existing GitHub authentication first' >&2; exit 2; }
codex_bin=$(command -v codex) || { printf '%s\n' 'CHECKPOINT: codex is unavailable; install/sign in normally first' >&2; exit 2; }
python_bin=$(command -v python3 || command -v python) || { printf '%s\n' 'CHECKPOINT: python3 is unavailable' >&2; exit 2; }
git_bin=$(CDPATH= cd -- "$(dirname -- "$git_bin")" && pwd -P)/$(basename -- "$git_bin")
gh_bin=$(CDPATH= cd -- "$(dirname -- "$gh_bin")" && pwd -P)/$(basename -- "$gh_bin")
codex_bin=$(CDPATH= cd -- "$(dirname -- "$codex_bin")" && pwd -P)/$(basename -- "$codex_bin")
python_bin=$(CDPATH= cd -- "$(dirname -- "$python_bin")" && pwd -P)/$(basename -- "$python_bin")
[ -d "$repo/.git" ] || { printf '%s\n' 'CHECKPOINT: --repo is not a Git clone' >&2; exit 2; }
[ "$("$git_bin" -C "$repo" config --get remote.origin.url)" = "https://github.com/ddd99-debug/single-far-field-root.git" ] || { printf '%s\n' 'CHECKPOINT: origin must be ddd99-debug/single-far-field-root' >&2; exit 2; }
[ "$("$gh_bin" api user --jq .login)" = "$login" ] || { printf '%s\n' 'CHECKPOINT: gh login does not match Device A' >&2; exit 2; }

config_dir="${XDG_CONFIG_HOME:-$HOME/.config}/sff-autopilot"
state_dir="${XDG_STATE_HOME:-$HOME/.local/state}/sff-autopilot"
escaped_repo=$(printf '%s' "$repo" | sed 's/[&|]/\\&/g')
umask 077
mkdir -p "$config_dir" "$state_dir"
chmod 700 "$config_dir" "$state_dir"
config="$config_dir/config.toml"
# One command generates only Device A's audit/root profile, validates it once,
# and writes the nonsecret fingerprint cache before a timer can be enabled.
cd "$repo"
"$python_bin" -m automation.bootstrap --repo "$repo" --role "$role" --login "$login" --gh-binary "$gh_bin" --codex-binary "$codex_bin" --python-binary "$python_bin" --defer-profile-validation
"$python_bin" -m automation.dispatcher --config "$config" --probe
if systemctl --user show-environment >/dev/null 2>&1; then
    mkdir -p "$HOME/.config/systemd/user"
    escaped_script=$(printf '%s' "$script_dir/run_once.sh" | sed 's/[&|]/\\&/g')
    escaped_config=$(printf '%s' "$config" | sed 's/[&|]/\\&/g')
    escaped_python=$(printf '%s' "$python_bin" | sed 's/[&|]/\\&/g')
    sed -e "s|@REPO@|$escaped_repo|g" -e "s|@SCRIPT@|$escaped_script|g" -e "s|@CONFIG@|$escaped_config|g" -e "s|@PYTHON@|$escaped_python|g" "$script_dir/systemd/sff-autopilot@.service" >"$HOME/.config/systemd/user/sff-autopilot@.service"
    cp "$script_dir/systemd/sff-autopilot@.timer" "$HOME/.config/systemd/user/sff-autopilot@.timer"
    systemctl --user daemon-reload
    if [ "$enable" -eq 1 ]; then
        systemctl --user enable --now sff-autopilot@A.timer
        printf 'Installed and enabled Device A timer.\n'
    else
        printf 'Installed disabled. Enable with: %s --repo %s --enable\n' "$script_dir/install_device_a.sh" "$repo"
    fi
else
    printf 'CHECKPOINT: systemctl --user is unavailable. Fallback (one manual run only): /bin/bash %s/run_once.sh --config %s\n' "$script_dir" "$config" >&2
    exit 2
fi
printf 'Installed verified Device A audit/root bootstrap: GPT-5.6 Sol uses xhigh, the highest supported Codex configuration effort. Rethlas remains a hard checkpoint.\n'

@echo off
wsl.exe -d Ubuntu-24.04 --cd /home/ddd/src/Pharos --exec /home/ddd/src/Pharos/runtime/venv/bin/python -B /home/ddd/src/Pharos/runtime/ops/w4-launch-20261024T102121Z/stage_control.py request-stop --reason USER_PAUSED

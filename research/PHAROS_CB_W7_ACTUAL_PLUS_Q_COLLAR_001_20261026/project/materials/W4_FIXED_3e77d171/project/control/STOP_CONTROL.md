# 本项目独享的真实停止机制

模型无关guard已启动，只处理本项目control/STOP_REQUEST.json。

main先写冻结交接并暂停本项目Goal，再写合法停止请求；guard会停止本项目main、工人、助手及服务，并写STOPPED.json。

用户可运行：

    /home/ddd/src/Pharos/runtime/venv/bin/python -B /home/ddd/src/Pharos/runtime/ops/w4-launch-20261024T102121Z/stage_control.py request-stop --reason USER_PAUSED

不涉及其他项目、旧Goal或已冻结文件。

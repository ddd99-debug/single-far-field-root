# 本项目专属停止接口

已部署的无模型guard只接受本项目STOP_REQUEST.json。main按执行合同先冻结数学包并原生暂停Goal再请求停止。guard核查项目归属后真实停止，然后启动已授权私有终场归档。

手工暂停本阶段：

    /home/ddd/src/Pharos/runtime/venv/bin/python -B /home/ddd/src/Pharos/runtime/ops/w5-launch-20261024T131614Z/stage_control.py request-stop --reason USER_PAUSED

不得执行materials/W4_FIXED_3e77d17中的旧W4 stop脚本。

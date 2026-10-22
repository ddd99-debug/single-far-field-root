# 旧根目录截止门的退役

2026-10-21 10:29 UTC。当前 expert_guidance/GUIDANCE.md 明确本次没有固定新截止，旧阶段时钟不支配新启动。
原根目录 .run_deadline 仍保存1792000489.309805（旧阶段绝对截止）。部署 pharos/execution/loop.py 的 _deadline_passed 会在每轮启动前读取该文件，因而新的合法任务会直接退出为 deadline。
将原文件原字节移动保存为 RUN_DEADLINE_RETIRED_20261021.txt，根目录不再有活动截止门。没有修改任何旧阶段记录、旧Goal、账号、模型或其它项目。此修复只落实当前连续研究授权；30分钟/4小时控制节拍继续由当前main的clock工具执行。

当前准备的新worker启动将显式使用 PHAROS_MAX_ROUNDS=0（原生默认无限自然轮）与 PHAROS_ROUND_HARD_TIMEOUT=14400（默认单轮后备保护）；它们不是新的项目期限或旧有限阶段重启。任务自然完成后由main按报告调度。

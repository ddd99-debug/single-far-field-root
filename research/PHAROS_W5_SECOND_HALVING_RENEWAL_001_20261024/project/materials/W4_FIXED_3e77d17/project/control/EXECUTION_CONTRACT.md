# W4 执行与停止合同

本阶段是用户于2026-10-24新授权的隔离Pharos阶段。按完整附件推进，不恢复旧宽泛Goal。

## 生命周期

1. main 必须先绑定必读W3/W2/W1和当前固定D0，区分继承前件、公开审查范围、native BLOCKED与本人实际阅读；不把“哈希通过”写成数学验证。
2. 在本项目新建且只建一个W4专属Goal，目标是同一D0的有限减半块/真实费用与可重启证书；不要创建一般CB无限攻坚Goal。没有研究deadline或用户数字token预算。
3. 数学方案和具体分工归main。原生 pharos assign/start/sub 启动并及时消费结果，最多8个实际模型执行角色；若审查启动，先腾出现有容量并计入一槽。main和纯进程监控不计研究数。不能用仅PID存在冒充实际研究调用正常。
4. 本次8容量仅覆盖原附件“同时最多3”的数量；其他边界全部保留。不启动并行Rethlas/Horizon宽泛项目，不动其他项目。
5. 当附件九(a)–(e)任一停止事件成立时，立即不再新派发，也不自动派生下一阶段。收回或停止本阶段工作，写冻结候选/部分结果/拒绝和在途状态、阅读游标、可见用量及第一未付公式，按八节分类。未证明主命题时仅CHECKPOINT，不借归档升级证据。
6. 先原生 update_goal(status=paused) 暂停当前W4 Goal，不能标一般CB已完成或BLOCKED。保存 control/PAUSE_READY.json、冻结材料与摘要后，写 control/STOP_REQUEST.json（schema见下）。外部无模型停止guard会核对项目归属、暂停仍活动的本项目Goal、停止本项目main/工人/助手/审核索引监控，并写 control/STOPPED.json。无须等待用户再次批准已授权阶段停止。
7. 用户直接暂停可以随时运行项目独享 stage_control.py request-stop --reason USER_PAUSED；必须停止真实进程，不以文字paused替代。guard只管理本项目，保护全部旧Goal/服务和其他项目。
8. 禁止重放先前被拒绝的native登记、修改审批策略、换模型/账号/通道绕过。新的公开独立数学审查与真正获准的原生注册分别记状态；缺合法登记证据保持BLOCKED，不做伪证。

## 停止请求

control/STOP_REQUEST.json 必须包含 stage=PHAROS_W4_ACTUAL_HALVING_BUDGET_001、project=cb-w4-halving-20261024、reason 为 W4_FINITE_HALF_BLOCK_PROVED / W4_TARGET_PRICE_PARTIAL / W4_SCOPED_OBSTRUCTION / W4_NO_NEW_CARRYING_ESTIMATE / EXECUTION_BLOCKED / USER_PAUSED 之一。说明触发条件、归档路径和 first_unpaid_formula。文件写完rename，避免半写触发。

## 主代理回执

尽快写 control/MAIN_ACK.json：已接收任务/数量覆盖、实际thread与Goal、旧项目保持paused的范围、已直接读文件与游标、每名实际执行角色的类型/名字/PID/任务/日志/模型/努力级/活动或认证证据、实际研究总数、当前审查数与下一检查点触发。不要等数学结论才写启动回执。

# R005 本地停止证据与 supervisor 交接

数学研究与模型审查现已停止；主控余下只整理交付和核验字节。实际最后角色接口返回保存在 runtime/FINAL_ROLE_OBSERVATION.json：main running（交付中），A completed，B/C/R2 interrupted，R1 未出现在当前活跃角色表。没有本轮子角色仍显示 running。接口没有提供 provider 取消回执，故该层证据 **UNKNOWN**，不称已经完成 provider 侧取消。

| 本轮角色 | 实际本地操作返回 | 证据文件 |
|---|---|---|
| A | interrupt 返回此前 completed 完整终报 | runtime/RELEASE_A_FINAL_RETURN.json |
| B | interrupt 返回 previous_status=running；后续观察 interrupted | runtime/RELEASE_B_SECOND_CYCLE_RETURN.json |
| C | 收到完整 C015 和 stage2 终报后 interrupt，返回 previous_status=running；后续观察 interrupted | runtime/RELEASE_C_FINAL_RETURN.json |
| 新非作者 R1 | 完整首报后 interrupt，真实返回保存；当前表不再列出 | runtime/RELEASE_C_REVIEW_R1_RETURN.json |
| 新非作者 R2 | 完整首报后 interrupt；当前表 interrupted | runtime/RELEASE_C_REVIEW_R2_RETURN.json |

只处理本轮自有 native 角色；没有停止服务、其他项目、旧角色进程或 supervisor Goal。最终 main 进程退出、owned-process 核验、同一 Goal 的真实暂停以及分支发布/固定提交远端回读由 supervisor 负责。本文件不声称上述 supervisor 动作已发生。

原身份与唯一时钟来自 runtime/ACTIVATION_BINDING.json、RUN_CLOCK.json：RUN_ID=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，ACTIVATION_ID=01a14784-ad0a-7502-b46e-3e273ae478a2，T0=01:33:13Z、HARD_END=07:33:13Z。时间未重置。准确研究完成与交付时间以 runtime/STATUS.json 的真实 UTC 和最终清单生成时间为准。

native 同一 problem memory_init 成功回执为 runtime/PROBLEM_CREATE_RESPONSE_R005.json；最终完整数学合流与状态追加回执为 M_FINAL_SYNTHESIS_MEMORY_RETURN.json、M_FINAL_NOTATION_MEMORY_RETURN.json、M_BRANCH_FINAL_RETURN.json。没有完整原题证明，整题服务 NOT_COVERED；Horizon doctor 原执行策略拒绝未绕过，形式化 NOT_COVERED。

当前作者结果入口：A/RESULT.md、B/RESULT.md、C/stage2/RESULT.md。C/RESULT.md 是完整保留的第一阶段版本，不能误当作遗漏第二阶段；C/runtime/STAGE1_IMMUTABLE_CHECK.json 实际验证其旧数学/结果字节未改。两份新的 C 非作者报告在 reviews/corner_scope/R1、R2。所有当前证明/失败/范围文件已完成，后续不自动启动 R006。

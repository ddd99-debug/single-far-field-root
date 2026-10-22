# R009 依赖与版本边界

固定任务：`73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0`。数学恢复基线：`a1d964c5e2ee721773036874f0d5c653997bcc5d`。本轮输入原字节及 manifest 核对见 `runtime/TASK_VERIFICATION.json`、`runtime/INPUT_VERIFICATION.json`；正文和审查的完整字节索引见 `PROOF_INVENTORY.json`。不以旧 correct/AUDIT 标签替代承重证明读取。

| 依赖 | 本轮用途 | 保留的边界 |
|---|---|---|
| 原 PROBLEM / 原问题文件，SHA `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876` | 固定 k,d、单位平面、任意光滑 Jordan 材料、完整远场及原出射/零壁条件 | 问题未改，原 q 不是自由密度 |
| R001 完整二维源/辐射规范 | 完整 Hankel 核与 `Im F(d)=||F||²/(8π)` | 不继承三维常数或整题结论 |
| R002 M004、完整产品源及接口 | 原 S、规范 R、全部 E/Ec/J/log、真实产品源域 | 不推出坐标 proper、全局有限分支或任意路径提升 |
| R003 angular/collar 及原反射接口 | 同一 S、交换共轭、实际有限路径和原 disk/mu | 不更换 S 或原 mu，不由投影闭合推出根返回 |
| N2b 与固定 END 源勘误 | 两相完整源历史、固定切点/上限、实际整数与移动端点 | 保留全部源余项；`ph` 体强迫不被齐次周期删除 |
| R007 B002 与其准确 R1 首报 | 已实现正规 Delta 非零 collar 的局部壁、图、密度、完整两相与物理继续 | 点依赖半径与固定完整历史条件保留；不是一般光滑内壁自动解析；没有 mu 零结论 |
| R005 C，原数学 ref `f5b186aa48bf1b36d50439b5116a1755068e265f` | 假设 N2 对，则原同 q/S/disk/mu 的 Mixed 质量为正 | 原限定审查范围不变；未重审十九前件，不说全部 corner 质量为零 |
| R008 A004 + MAIN003 + 后到密度补充 + 对应 R1 | 每个有限基底上规范 R 有界 | 完整链按固定版本使用；不等于全局有限根/层、proper 或普通混合质量零 |
| R008 B 的 whole-open P_hist 结果及 R2 | 整个开区间 P_hist=0 的准确局部继续 | 不改成正测零集、若干密度点或无限阶零点 |
| R008 MAIN001 条件下界与对应限定检查 | 若实际非退化领圈存在，则其某个紧子弧事件有正原 mu 下界 | 不证明该领圈必存在；继续或改退出域不消原 mu |
| R009 A/B/C001–003、MAIN001–004 | 真实迹/共振、源端点、非局部运输、全部源配对与不同机制的失败式 | 作者结论逐式使用；定向检查只覆盖 REVIEW_SCOPE 中列项 |

R007 精确接口绑定：B002 正文 `8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb`；R1 首报 `5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b`。新 R2 全文核对这两项并明确继承边界，没有将其接口检查记作旧全链的新验收。

R008 的来源与先后范围通过该固定基线的 `REPORT.md`、`PROOF_INVENTORY.md`、MAIN005 最终裁决及实际冻结首报恢复；没有用早期 pending 覆盖后到审查，也没有把后到审查倒写为早已接受。R005 的原证明与依赖在 `R005/results/PROOF.md`、`R005/results/DEPENDENCIES.md`，原 corner_scope 审查保持原范围。

实际读取证据分两层：各 native 作者/检查者的 `READ_LEDGER_*` 与输入绑定；外层 `results/coordinator/READ_LEDGER_*`。哈希检查、索引筛查、局部读取、全文读取及相同 hash 的既有全文复用分别记载。未让所有角色通读全部历史。

本轮不承重使用新外部定理。外部仅作条件/首次性范围筛查，见 `results/coordinator/EXTERNAL_SCOPE_SCREEN_003.md`；不宣称非局部反射的一般构造为本项目首创。新非作者的补充证明与作者原证分开，见 `REVIEW_SCOPE.md`。

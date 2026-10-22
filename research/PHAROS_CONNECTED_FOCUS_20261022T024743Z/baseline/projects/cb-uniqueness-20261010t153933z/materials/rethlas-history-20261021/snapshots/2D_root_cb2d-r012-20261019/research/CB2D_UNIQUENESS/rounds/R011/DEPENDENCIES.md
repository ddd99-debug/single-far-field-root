# R011 承重依赖和范围

固定数学基线 `e09834271dda414b5171718e181b43a9f15e1150`；原 problem SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`。26 个针对性来源的路径、固定提交、blob、字节数和 SHA256 见 `SOURCE_MAP.json`，其来源是入口真实校验 `runtime/INPUT_VERIFICATION.json`。hash 校验不等于证明阅读或接受。

| 承重链 | 使用的固定原件 | 范围 |
|---|---|---|
| 真实暴露几何、完整胞腔、两相有限阶 | R001 at ce7d35d53c1c7ead4963a728ad03423a3107dbb8：ACTIVE_FILLED_CELLS、EXPOSED_GEOMETRY、BOUNDARY_ORDER_AND_TRANSFER、ROOT_TWO_PHASE_CONTACT、ROOT_ERRATA、ROOT_ADJUDICATION | 有限暴露图，不假设埋藏接触全有限；任意光滑壁不加解析性 |
| 全部源及二维常数 | 同一 R001：ROOT_FULL_SOURCE_RADIATION、PLANAR_STARTING_IDENTITIES、pde/physics 首报 | Φ=(i/4)H0^(1)，LΦ=-δ；R=||F||²/(8π)>0，全部原壁和正则源项 |
| 本轮入口和已知障碍 | 固定 R010 REPORT、PROOF_INVENTORY、REVIEW_SCOPE、A001 §9 与 R1、B002、C002、MAIN003 | 高阶正交只排除违反类；有限投影可解不等于点态 Cauchy 排除 |
| 限定谱/面积族 | R011 A001 §§5–7 → 新 R1_002 完整限定重建 → MAIN003 根裁决 | AUDIT_FINDING_ONLY；不是完整 X0；标准谱推论不登记新源估计 |
| 相位/容量/完整源失败式 | R011 A/B/C/MAIN001 → MAIN002/C002 → MAIN003 | 作者级推导，保留负交叉项、零集轮廓、绕数、体项、全部出射通道和共振核 |

R005 C、R007/R008 仅从固定项目状态保留其原同源、同 S、同原 μ 和原审查范围；本轮没有另行赋予新的独立验收。R009 反射校正路线默认冻结。三维/Pharos 旧定理未作为新的二维定理直接使用，也未恢复相应身份或任务。

协调者入口阅读全文范围见 `results/ENTRY_SCOPE_AND_SOURCE_AUDIT.md`。本轮作者稿的实际全文回读见 `results/COORDINATOR_READ_LEDGER_002.json`、`003.json`、`004.json`；原 native main 与 R1 各有独立当前读取账本，不能把一个角色的读取算给另一角色。仅首次大输出截断的阅读不算完整，已用互补段完成的范围在账本说明。

公开派发与工具调用证据见 `runtime/dispatches/`；原本地 raw session 不作为隐藏推理导出。memory 拒绝与缺失不被文件恢复替代为 API 成功。当前 native generation 复制了同一二维的本地 continuity scaffold；未向旧 memory 写入或重试被拒绝的 memory/search API。模型配置证据仅证明实际请求/turn context，后台权重 UNKNOWN。

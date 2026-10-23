R49 全包独立审读与哈希账 — sub81，2026-10-23

本账附于 [R49_WHOLE_ADVICE.md](R49_WHOLE_ADVICE.md)，身份为 ADVICE_ONLY。全文读取不等于原生核验；获取完整前件不等于全文重审前件。本次没有借用 sub74 的 R48 阅读信用。

项目根记作 P=/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z。A=P/activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022。S=A/R49_WHOLE_ADVICE_SUPPORT。

作者原目录为 P/workers/stage11r2b/results/real_residual_closure_20261022/round49_flux_qualification。其完整只读快照在 S/packet；当前指令和固定任务快照在 S/context；本次原生获取在 S/native；完整自然报告在 S/NATURAL_20261023T120150Z.md。原文件没有编辑、重新 assembly 或 finalize。

完整机器哈希清单是 [SNAPSHOT_SHA256.sha256](R49_WHOLE_ADVICE_SUPPORT/SNAPSHOT_SHA256.sha256)，列出所有保存的 context、packet、native 文件、完整自然报告及 documentary checks。它不把“保存/哈希”误标成“阅读”。以下表明确数学阅读范围。最终报告和本账的哈希另见 [R49_WHOLE_ADVICE.sha256](R49_WHOLE_ADVICE.sha256)。

| R49 对象 | 本次实际读取 | 备注 |
|---|---|---|
| S.md | 全部1–243行 | 全部实际/条件结论、量词、S1–S14及限制 |
| P.md | 全部1–667行 | 三段1–230、231–460、461–667；完整 P1–P9，无段落跳读 |
| RESULT.md | 全部1–62行 | 新初始资格及冻结成员限制 |
| SOURCE_PARAMETER_COST_LEDGER.md | 全部1–146行 | 完整源/算子/参数次序/费用/量词/未解范围 |
| SELF_AUDIT.md | 全部1–57行 | 全部11项及审计结语 |
| TASK_SNAPSHOT.md | 全部1–9行 | R49实际任务边界 |
| STATE_DELTA.json | 全部34行 | 作者身份与每项未解结论 |
| DEPENDENCY_GRAPH.mmd | 全部17行 | 依赖方向 |
| external_refs.json | 完整空数组 | R49无新增直接 external theorem |
| WHOLE_EVIDENCE.md | 全部数学载荷通过上述八个完整组成件阅读；另读开头及结构 | 1279行封装含S/P/RESULT/源账/自审/STATE/graph/external_refs；已核 fresh native evidence 逐字相等，不从摘要推定全文 |
| ROUND_REPORT.md | 完整202行，后以自然报告全文再次读齐 | 首次合并显示的局部截断已由下一项完整读取补齐 |
| worker_report/stage11r2b/20261023T120150Z.md | 全部202行 | 完整自然返回；与ROUND_REPORT及fresh GM37a evidence均逐字一致 |
| ASSEMBLY_CHECKS.json、FINAL_BINDING_CHECKS.json | 全部 | 自行重做下面的关键字节核对，不把作者true字段当作独立检查 |
| assemble.mjs、finalize.mjs | 全部，29/53行 | 只读文档组装逻辑，未执行；未访问脚本提到的worker-local memory |
| PAYLOAD_HASHES、SOURCE_HASHES、CHECKSUMS | 完整清单及原目录/快照核对 | 分别10、12、33条；都通过正确工作目录下的检查 |
| GM_PUBLICATION、REPORT_GM_PUBLICATION | 完整元数据 | id与对象绑定 |
| GM_NATIVE_READBACK、REPORT_GM_READBACK | evidence绑定及元数据读取 | evidence内容已由完整组成件/完整自然报告阅读；不是新增数学内容 |

| 当前控制与任务来源 | 本次确切阅读范围 | 保留的范围边界 |
|---|---|---|
| PROBLEM.md | 全部74行 | 固定 k/d、单位p、完整CB/FF4；未改动 |
| OPERATOR.md | 当前1–90行，偏好206–236行 | 历史余部未计全文阅读；当前约24角色等仅main职责，bounded helper无扩张 |
| expert_guidance/GUIDANCE.md | 当前1–38行 | 历史余部未计全文阅读 |
| A/PARALLEL24_COMMON.md | 全部19行 | 当前helper无Goal、无actor/gate，当前账户不回退 |
| 固定 PHAROS_LONG_TERM_TASK.md | 全部251行 | 首次大显示后再读55–65、65–190、191–251补齐；固定SHA如下 |
| 固定 SOURCE_INDEX.md | 1–75行 | 当前来源及native入口、核验索引；后部事实库存不作数学阅读信用 |
| 固定 READING_LEDGER.json | 全部67行 | 只读继承阅读范围，不继承未亲读证明的信用 |
| A/INTERFACE.md | 1–20行完整；其余仅显示中的背景 | 固定X/Yplus、原残差、完整两壁及geometry约束；历史“未有H”头部不覆盖COMMON的新状态 |
| packet/sources/COMMON.md | 全部17行 | 作者当时快照；当前COMMON另读，区别保存 |
| packet/sources/OPERATOR_READ_SCOPE.md | 全部40行 | 首次显示的截断另行全文补齐 |
| packet/sources/GUIDANCE_READ_SCOPE.md | 全部70行 | 作者当时读取范围，历史段落不升级为当前命令 |

以下六个前件均通过现有 project-bound fact_get(with_proof=true) **本次重新获取**；不是仅相信 packet/sources 的作者副本。返回完整 statement/proof/predecessors/glossary 与冻结源逐字段相同，JSON键序列化差异不影响内容相等。每项的原始源字节和本次JSON字节都分别由完整机器清单保存。前件保留的历史 AUTHOR 标题是原文；其可用身份由本次 native fact_get 的 verified-fact 入口确定。本账不声称重审全部历史核验。

| fact_id | 本次声明阅读 | 本次证明阅读，行号针对S/native导出的proof.md | 本次承重用途／明确未扩大范围 |
|---|---|---|---|
| 16b7be00bddb7233 | 全部157行 | 264–365，P4–P5完整 | 已接受的静止W3全G_(3/k)深度；核心填充/access/像外方法。未重审P1–P3反射核，未宣称新直接Savina引用；R49标量扩展独立全读 |
| 428d11a65fe08077 | 全部208行 | 15–101、168–248、527–662 | I1–I6、完整六根/三moment、full load/Gram/background/同根误差；不把C0极限升级为参数C1或多参数controller |
| be009316fe50f7a8 | 全部167行 | 1–193、325–364、465–527、834–1040 | 原collar与复域kernel、相位独立/realGram/passive、完整腔核、完整源抵消/background、全部误差及实际极点q图。未声称本次全读其1095行proof |
| 9c6765dbbdd8695f | 全部120行 | 169–414、2150–2196 | 全模外域逆、真实形导、Green/Poisson kernel及Appendix F的fixed-domain机制；generic X分类结论不用 |
| edce6d1507222d53 | 1–130行；当前使用part1完整 | 238–366，§2完整 | 原单位p的完整FF4/Green/源公式及共轭/法向；其余力矩或几何分类不用 |
| 3079f11ab880c409 | 全部226行 | 1–118、232–303 | incoming layer/跳跃/transpose及完整光学pairing；未用增广balanced-control的余核一维分类 |

前件证明的未列行只获取并保留，**不计本次新阅读**。R49附带的 R48_S.md、R48_P.md、R48_NATIVE.json 完整复制并校验原清单，但未在本次重读全部历史正文，也未作为已接受数学前件。R49自身重建的P3–P5和P8均已全文审读。未读取其他helper意见来替代本次判断；未研究R50的一般非恒定kernel。

本次主要亲读载荷的SHA-256：

| 文件 | SHA-256 |
|---|---|
| packet/S.md | 32ee3bf202db96d018ce61ef4641bd4cbb721811bd818281875fcbb530ebdb3d |
| packet/P.md | 07c4be73d178b2ad27d7eaf973f225b25e3538ab48e19702d688484941b7b1bb |
| packet/RESULT.md | 86f922ad91be3b1ececbd658e217f09411280da1688223f9e2944646b49d0c43 |
| packet/SOURCE_PARAMETER_COST_LEDGER.md | a4487d5dba28f998377c5a8260ab9ac6d5128d48acca459c1873923afac28484 |
| packet/SELF_AUDIT.md | 3133be394c075d92140950d3e21c20b87eae6946fa450cdaba51b93a350dc798 |
| packet/WHOLE_EVIDENCE.md | d5d5e8006dd0b32e941f37a05dd380bf142823a768b1b6dc189f1ae4d8348d5d |
| NATURAL_20261023T120150Z.md / packet/ROUND_REPORT.md | c0ece4905cad5fe3e1db062d54419aa54b636085505a4364467ba2b2c3890825 |
| context/PHAROS_LONG_TERM_TASK.md | d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5 |
| context/PROBLEM.md | 5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb |
| context/OPERATOR.md | fc78e8793879eb3c2cd7eef4d9d9e01f1abba876792404355619811d19d65514 |
| context/GUIDANCE.md | 511b2aac3ed8655feb5dc5ca6ee660e156858450ea96a9bb9bede05e6b991aa6 |
| context/PARALLEL24_COMMON.md | 3f14448d2bd05ca8b231a46b8c81a87585e95a586a2fae28098261232ed0fd0d |
| context/INTERFACE.md | 10ef3f80d24c4e39fd4021c3db5da07d2a8b6e53aeaaa210993d2fa8d5b08971 |

前件冻结源字节哈希（位于packet/sources；其完整内容与fresh native相等）：

| fact_id | SHA-256 |
|---|---|
| 16b7be00bddb7233 | 9eca8b763527a38fc3c5b79dfeac95d6203b16be600683133053674ed31bd83d |
| 428d11a65fe08077 | 8ffbcea6ca9c09db649a300fb068699eaf9c6663facc6d2072b86c6c790b7395 |
| be009316fe50f7a8 | 53067d3ae6335a1e88d723705ed31f20c8662761d68f2912fe0c0d3628af82b4 |
| 9c6765dbbdd8695f | cabf8a80ba6a1f7b32bdc9751ec3f6098f5e0342e0b4d48bc3b18d5e2917eb52 |
| edce6d1507222d53 | 6e3b690e2cdf0b056a42c31dbead95d50c94686e38dd008c2fd04f145edb5da4 |
| 3079f11ab880c409 | 545ea9d3eace1a69d14a736ceb2ea36cef53d90e30bcb82993b1acea46c86fa8 |

[BINDING_CHECKS.json](R49_WHOLE_ADVICE_SUPPORT/BINDING_CHECKS.json) 保存实际检查输出及调用说明。fresh GM5fb evidence逐字等于WHOLE，fresh GM37a evidence逐字等于自然报告和ROUND_REPORT；作者fresh状态是unverified、fact_id=null。原包与副本各自33条总清单全部通过，副本10条payload及12条source清单亦全部通过。结尾另核原包仍未漂移；结果在SOURCE_POSTREAD_CHECK.txt和SOURCE_COPY_COMPARISON.txt。哈希和比较仅证明来源/版本，不是数学正确性。

两次文档调用问题已如实保留：首次给MCP显式项目basename得到generic tool error，改用原有project-bound调用后成功，未重启服务或读取认证；首次从support父目录运行相对sha清单产生“文件不存在”，改在packet目录运行后全部通过。这些不是数学失败，也不是源内容不一致。失败响应留在native/*_failed_explicit_project.json。

本次未调用任何Goal工具、fact_submit、actor启动/分派、数学计算、账户/模型配置、凭证或worker-private memory读取、自动后继或外部发布。只新写本意见、本账和本审读支持目录。文件读取、复制、JSON导出、字符串比较、SHA-256和行数统计均为文档操作。

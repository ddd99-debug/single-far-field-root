from pathlib import Path
p=Path('ROUTES.md');s=p.read_text()
s=s.replace('更新：2026-10-21 14:38 UTC（14:15宏审计已发布1422检查点；P接受与阅读覆盖询问接续）。','更新：2026-10-21 14:45 UTC（控制与P接受后的事件综合；历史覆盖账本在途）。',1)
a=s.index('用户新授权与执行反馈已逐字存INSTRUCTIONS；');b=s.index('\nstage11r2b第18轮完整报告',a)
s=s[:a]+'''用户新授权与执行反馈已逐字存INSTRUCTIONS；GUIDANCE已显式替代旧两研究/四总及不扩并行。本项目同时最多6研究，main加最多一verifier总8。P完整gate已accepted fa824ad0821e182d，stage11n的142905Z自然报告已全文读，验证槽空闲。当前1证明工人＋4现有原生助手，5研究实际在途；第六proof容量在评估独立新桥后补，不能重复表示或重证P。旧r2a/r2n不恢复。

| 当前角色 | 当前独立问题 | 历史已解部分/真实缺口 | 运行决策 |
|---|---|---|---|
| stage11n，round12已完成 | P已接受，完整报告已读 | 全E实际源帧已付；不能拿它声称角端点或pure-p消费者 | 不重复gate；等真正可证明的新桥再单个assign/start |
| stage11a，round11 | 一般X完整两侧谱源像及恒模PSD结构首probe | 4cd51全有界E已付；全迹/edge与单侧源限制须核，普适分离器未有 | X_COMPLETE_SPECTRAL_IMAGE_PROBE，14:40已assign/cmp/start，无gate |
| sub56 | 相容单向量的有限正预算能否控制实际谱源缺陷 | H(tau)单向量预算不等于全核统一速率；必须连接实际B G^-1 L而非有限K的符号投影 | helper_one_vector_positive_budget，PID333012，14:38启动；不续开长谱项目 |
| sub55 | C001—C151实际阅读证据账本 | 候选路径、公开提及不等于理解；区分本人/助手及未知 | helper_c001_c151_read_coverage，PID330795，14:34启动，沿用原角色 |
| sub57 | 恒模完整谱源像的独立消费者 | 多分量恒模不等于每个分量单plane；实际两侧干涉须有独立输入 | helper_constant_modulus_consumer，PID341355，14:41启动 |
| sub58 | C096/C097准确拓扑与complete ports历史接续 | C084整块重组已恢复；真实pi1/CB柄/隐藏源ports不混淆 | helper_c096_c097_topology_ports，PID335932，14:39启动 |

**当前空出的一份容量：** P源帧完整任务自然完成，其下游没有角端点消费者；源泄漏首probe仅留下等价定量义务，故不自动加续轮。非线性体源新构想也只有表示、无独立严格比较，暂不派proof。一般X已启动一项真正完整范围首probe，助手检查它的消费者及历史ports；谱方向仅有界核查一项新单向量预算。main根据返回生成下一有内容worker任务；不将空槽当进展，不因覆盖询问额外开角色。''' +s[b:]
p.write_text(s)

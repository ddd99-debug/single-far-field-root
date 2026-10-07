# C012 PHASE2：M72 终态、支持稿取回与日志例外

这次有界复核未发现新的必须修复项。PHASE1 指出的额外支持声明完整性问题，已由同一次 fresh 运行实际取回并逐节审查完整证明而闭合；原请求没有改写。本记录不是新的 native verification，也不是最终发布批准。ATD 后续研究、最终 Git/index/HEAD 与发布状态不在本阶段判断内。

## 实际输入与读取范围

`INPUT_BINDING.json` 固定 35 个当前来源副本，全部采用短文件名并记录原路径、字节数与 SHA256。当前 M72 statement、response、TRANSPORT、native RESULT、完整 13476 B 支持证明、完整 force/operator audit、完整 SEQUENTIAL_AUDIT 的 21 项 statement checks 和 4 项 reference checks、REPRODUCE 和有限代数实际输出均已直接全文阅读。M72 主证明全部内容沿用 PHASE1 的全文独审，并再次机械绑定到未改的完整请求和原生 prompt。未重读所有旧证明，也未重跑 native、数值、Lean 或 Git 检查。

当前 `RESULT.md`、`VERIFICATION_INDEX.md` 与完整 exporter 也已阅读。46 项独立只读字节/结构核对全部成立，实际执行为 `check_receipt.py`，工具 chunk `bfe8f0`，exit 0。`MECHANICAL_BINDING.json` 保存每项条件及实际值、原生 36 行实际校验值、完整 transport 和来源哈希。没有把源码可读、脚本 exit 0 或既有 verdict 当作数学前提。

## 额外支持声明已经真实闭合

M72 原 statement 除卫星定理外，确实另外声明完整障碍动量恒等式及严格前向正性，故仅说它“不是卫星定理的前提”不能删除审查义务。PHASE1 当时保留此项未闭合是必要的。

现在原作者 `momentum_identity/PROOF.md`、同一 native run 的 `references/momentum_identity_PROOF.md` 和公开取回副本三者逐字相同：13476 B，SHA256 `93cde1a6771cdcec9ba984d65642d517e6df10c021665dbe01e7a6fb3e346014`。原 request SHA256 仍为 `0f31a93ebbd8810cc13715e91c9930fe3d086803a4a59690f9009fab40624c3e`，其中不含这份完整支持证明；它包含未改的 23525 B 主证明及原附脚本。原生 prompt 与完整 request statement/proof 的协议规范化比较成立。

取回稿九节的实质链条完整：有限包围球面上的配对为 `B_R=-4πf(d)`；混合流量与纯出射流量给 `4π Im f(d)=k∫|f|²`；混合应力的积分差写成光滑向量场的恒等散度零张量，而非将 Helmholtz 场延拓穿过障碍物。准确混合应力通量为 `-4πk d Im f(d)`，纯出射通量为 `k²∫θ|f|²`。结合外域内法向符号得到

    F_D = k² ∫(d−θ)|f(θ)|²,
    F_D·d > 0  （D 非空）.

严格性来自非空原障碍物的远场不恒零、连续性与权重只在单点 θ=d 为零。全部边界分量共同计入；没有推出每个分量单独为正。完整 force audit 的 Sections 1–9 及总顺序审计最后三项支持稿记录，均有这些具体推导；最后的 dependency reconciliation 明确审查了这条独立声明。operator audit 则闭合主卫星证明所需的完整层势算子及一致小球余项。两份局部审查各自留下的分工依赖在总记录中确实被完成，没有以相互投票替代推导。

原生来源检索记录保留了不匹配的 arXiv 搜索结果及 Serranho Theorem 2.11 原印刷范围符号问题；末项直接对比 Banjai–Sauter Proposition 3 的全部实 Sobolev 阶映射及核规范，解决前面的来源 pending。本次复核检查了这些完整来源适用性记录，没有重新取回或冒称再次独立查看源 PDF。

因此应表述为“原请求未嵌入的完整旧支持稿，被同一 fresh 运行主动取回并完整审查”，不能表述为“原请求已附齐”或“作者事后修改请求后获同一 verdict”。此旧动量恒等式也不应另计为本轮原创结果。

## 真实终态与唯一日志差异

运行 `20260909T055544Z_8eeec7a37aa0`、session `01a084bc-93b0-7770-8a0a-d0a7989d6356` 的完整 response 与 native verification.json 语义相同，实际 verdict 为 correct、0 critical errors、0 gaps。TRANSPORT 为 FINISHED，05:55:44.819772Z 开始、06:07:22.726993Z 完成；handle 35550 已消费 exit 0 由根侧通知，本子任务未再操作该 handle。可见配置是 Astra/ultra，effective backend 仍为 UNVERIFIED。

逐个重新计算原生清单全部 36 行，35 行完全相同，唯一不匹配为 `log.md`：清单期望 `7315236731e135b723fa52e401eb542679237adae508e474fc7113405367370f`，观察到的末写终态为 `73a8e4f7f33e15c0d19c2716d700c650954042cdf63427024058945b0fc14cb2`，516381 B。另名控制器终态日志快照与实际日志逐字相同。这里只比较日志字节和哈希，未复制完整日志到审查包。

原生 CHECKSUMS.sha256 的 SHA256 `50b5a542bbe0472223486c24594a4d66696d07b5da0d5118128fb8719034eb69` 保持不变，公开 native_CHECKSUMS 与其逐字相同。`actual_checksum_check.all_match` 仍是 false；独立 observation 的 36 行与本次重算逐项相同。完整证明、请求、verdict 和原生清单均未被修补成“全匹配”。这是一项真实文件冻结例外，不能抹掉，也不单凭日志差异推翻数学证明。

当前 `.runtime/export_c012_current.py` 只允许精确 M72 run 且仅一项 `log.md` 差异；其他 run 或第二项差异均会断言失败。它额外断言 35 个非日志文件一致、另名快照与终态日志相同，并在已有 export/binding 时要求既有字节或完整 JSON 一致。当前 run 搜索范围为 `20260909T0[56]*`。M69/M70/M71 三份既有 binding 与 PHASE1 哈希逐项相同，未被此例外改变。

## 当前报告范围

当前 RESULT/INDEX 准确计为四项完整 fresh，明确 M72 数据严格不同、零的是一个新增分量的完整合力及关于任意原点的力矩、背景半径先固定、远处紧区间先于卫星半径选定。它们没有声称阈值随区间逃向无穷一致，也没有把全障碍正性错误分配到单个分量。

当前报告正确披露完整支持稿取回、原请求未改、35+1 日志处理与旧结果复用。不能将 M69 的 whole-solid ellipsoid 限制、M70 的原子入射辅助核、M71 的外极点本征函数、M72 的严格可检测零受力分量组合成原始系数一平面波同远场对或全类别唯一性证明。原始 Goal 仍 ACTIVE / UNRESOLVED。

本阶段没有尚未读完的 M72 承重回执项，也没有遗留的额外支持声明缺稿。后续 ATD 候选及其可能的新增 fresh、最终文稿修订、完整发布清单和实际 Git 校验尚不在本阶段范围。PHASE1 原文件及 manifest 保留；本阶段只冻结自己的审查记录和输入快照。

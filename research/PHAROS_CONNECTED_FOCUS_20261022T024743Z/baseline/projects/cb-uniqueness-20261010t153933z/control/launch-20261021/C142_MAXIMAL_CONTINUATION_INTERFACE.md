**C142：固定实际场的最大延拓边界｜sub55｜ADVICE_ONLY｜2026-10-21**

结论：此次真读未找到一般 N 尚未消费、能够独立支付 C0–C4 某个完整前件的“最大可达零壁”原则。C142 的全边界开闭是已有解析刚性的消费者；C143 的首次接触延拓是真正局部输入，但已经接受，且没有自动迭代到远端的结论。建议记录**无新一般输入**，不再派例行开闭证明。

**最后接受范围。** C142 主件的独立 `correct` 为 `20261015T174455Z_bf98fee39a42`：任意椭球参考体对任意题定 CB 竞争体，故包含两个嵌套方向。扩展件另有 `20261015T183053Z_461eca6eceb8` 的 `correct`，分别接受条件准则与四次体指定乘积延拓域的否定；没有接受一般非椭球唯一性。`extension_candidate_001` 正文保留的 pending 是冻结时状态，不是终态。[S1–S2]

**实际已有域与新证明的域。** 固定原 N 的同数据对 \(\overline D_-\Subset D_+\)，令 \(U=U_-\)、\(\Omega=D_+\setminus\overline D_-\)。原物理入口由已接受 e069 保留，不增加测量或拓扑前件。

| 对象 | 已有或新增的区域 | 逻辑地位 |
|---|---|---|
| 实际 \(U_-\) | \(G_-=G_+\cup\Gamma_+\cup\Omega\) | 本来就在此单值、解析；\(\Gamma_+\Subset G_-\)，穿过它无需再证明场延拓 |
| \(U_+\) 的同数据延伸 | 从 \(G_+\) 到 \(G_-\)，由同一个 \(U_-\) 提供 | 已知嵌套入口；不包括穿过 \(\Gamma_-\) 进入材料 |
| C142 参考场 \(\widetilde U_K\) | 从 \(G_K\) 新延拓到 \(\mathbb R^3\setminus\Sigma\)，另有 \(W\) 在 \((\mathbb C\setminus[-\sigma,\sigma])\times Q\) 的全纯单值域 | 特殊参考体的新承重定理；\(Q=\{\omega\cdot\omega=1\}\)，不是一般 N 的既有物理域 |

零集不会自动随场的解析域扩大：即使 \(U\) 在整个 \(G_-\) 没有奇点，仍须排除另一紧闭零壁；把它叫作“最大可达零壁”没有完成这一排除。

**C142 真正怎样排除。** §§2–5 先用完整联合谱、原平面系数的阶乘衰减、固定实外域逆给出的两项实际源范数，支付共同复无穷邻域。径向 ODE 在切口外无奇点；大圆固定实际出射 germ，才得到单值 monodromy。全阶求和及导数尾随后给 C1 与全角 C2：
\[
 \max(|A|,|A^\sharp|)\le C e^{B(1+\|\omega\|)}/|z|.
\]
常数不是未知延拓范数。先定义完整反射场，再限制到同一条复直线；这不是第二次入射。[S1]

§§6–7 从可达正规壁点复化两个真实参数，用两族直线迫使 \(z\) 局部恒定，再恢复整张坐标零层。§8 的独立全径向能量恒等式这时才精确消去高模；有限剩余场在无穷远为 \(O(1/r)\)，与单位原平面矛盾，支付 C4。最后才有
\[
 A_{\rm acc}\subset\partial K
 \Longrightarrow \operatorname{dist}(A_{\rm acc},\Sigma)>0
 \Longrightarrow A_{\rm acc}=\partial D.
\]
场比较只在 \(G_D\setminus\Sigma\) 的无穷远分量进行。开闭没有产生延拓、增长或整层排除。C0 还已经给出 \(\partial K\cong S^2\) 的坐标层，不能无证覆盖一般有柄参考体。[S1–S2]

最关键的边界账在 compact-cut 引理：有界角参数上，曲线闭包新增的有限端**只能落在已知实切口**，其非零端值预算可算。未知最大延拓域可能增加别的边界端；“最大”既不估计这些端，也不把纤维包络补成全平面的次调和函数。因此不能直接重用该最大值论证。

**直接后继实际付到哪里。** C143/002 对四次参考体、\(\overline D\Subset B_{0.3}\) 支付整条复逃逸管的正源间隙、固定实际源范数和两相位尾，确实排除这个子类。对任意假设同数据的 \(D\Subset K\)，可见起点已自动满足；它证明必须发生有限实源接触，**不是**证明场在那里奇异。005 又以完整 Green 源形变、闭合初始边缘的解析数据及阶乘能量估计，证明同一实际场穿过首次接触，保持完整复零壁。[S3–S4]

但首次接触的方向不等式不延续到后续退出接触。006A 的精确几何反检验让坏掠接触留在任意短的外侧初始边缘；这不是实际同数据对或场奇点。004 的完整周期律也要求已经支付的闭合提升循环及两份源间隙，不给这些循环存在，更不保证返回物理远端分支。故 N 在这里不欠“隐藏起点”，欠的是后续实际源分支与增长识别。[S5–S6]

| 所谓“停止” | 准确解释 |
|---|---|
| 实际场奇点／解析域边界 | 不发生于实 \(G_-\) 内；穿过 \(\Gamma_-\) 或进入更远复域尚无通用保证。Green 核接触只是表示失效候选，005 已证明首次接触处场可延拓 |
| 零壁临界集 | \(U=0,\nabla U=0\) 可使正规零壁参数化失效，却不使域内 \(U\) 奇异。稠密正规点只支持局部论证，未排除独立紧零壁 |
| 分支／monodromy | 已给定的实 \(U\) 无此歧义；复延拓须保留 germ 与提升历史，不能预设唯一最大单值投影域。坐标分支、核根变号、场返回差不能混同 |
| 独立源增长预算 | 这是证明可能停止的地方，未必是场停止。延拓存在仍不蕴含 C2；固定实逆只在已控制的核域给估计，移动源、缩小的解析半径或新增边界端仍须另付 |

C142 扩展甚至已否定所选四次实际场的“小径向切口 × 全 Q”延拓，且明确**不定位奇点、不否定替代域**。所以把最大性写成“能到所有所需复线、端点均可过、保持同一有界源返回”，只是把未付的解析机制重新列为假设；没有较原 N 更小的新承重输入，予以否决。[S2]

这不否认 C137 固定参考严格预算，也不把其证书串成同数据路径；不删 80586ba8c9e84cbe 的 \(h\)，不推出一般解析双壁不可能，保留 R019/K10 的 entire 辅助 pair。全文固定原 \(k,d\)、单位 \(p\)、完整 CB 与 UNIQUENESS_ONLY；没有给 e069 已付入口合成新障碍。

---

**精确来源与真读范围（不计正文）**

只从本项目 `materials/rethlas-history-20261021/repository.git` 按固定 `commit:path` 读取。以下定义路径前缀以免重复；每个“前缀＋后缀”都是完整原路径。

- `B142 = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/`；固定提交 **`f4788f132341cad3e94de5e98ab789add29b72bb`**。
- `B143 = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_143/activations/20261016T022404Z/publication/archives/`；固定提交 **`737f08d3a6593b7139bd6ccc751c93701986c4f8`**。

**S1｜C142 主件。** 真读 `B142/candidate_001/files/math/PROOF.md` §§1–10（1–1174 行），另读末尾 theorem/proof（1175–1188、1283–1300 行）；数学 STATEMENT 与 `DOMAIN_AND_VISIBLE_WALL.md` 全文。真读 `B142/accepted_main_001/files/math/ACCEPTANCE.json`、`review_001/ACTUAL_RESPONSE.json` 全文。读取的主 proof 字节 SHA-256 实核为 `f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353`，与接受记录一致。完整谱、源预算、曲线端控制、可达壁及整层能量均读了证明，不只读结论。

**S2｜C142 扩展终态。** 真读 `B142/extension_candidate_001/files/math/extension/` 下 `PROOF.md`、`STATEMENT.md`、`TRANSFERABLE_CRITERION.md` 全文；`B142/final_001/files/math/FINAL_RESULT.md`、`extension/ACCEPTANCE.json`、`extension/review_001/ACTUAL_RESPONSE.json` 全文。实核 proof SHA-256 `9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831`，criterion SHA-256 `80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7`，均与最终接受记录相同。

**S3｜C143/002。** 真读 `B143/candidate_002/files/math/{PROOF_PACKET_002,STATEMENT_PACKET_002}.md` 全文；`B143/accepted_002/files/math/ACCEPTANCE_PACKET_002.json` 与 `review_002/ACTUAL_RESPONSE.json` 全文。proof 字节实核 `fef49650571b0e462a53905991f0f433543d6f8089882503c7ce9dfdf0fff6f8`；对应独立运行 `20261016T031811Z_8522766bae2f`。

**S4｜C143/005。** 真读 `B143/candidate_005/files/math/{PROOF_PACKET_005,STATEMENT_PACKET_005}.md` 全文，包含 I–XII 全部初始边缘、源形变、混合问题及解析估计；`B143/accepted_005/files/math/ACCEPTANCE_PACKET_005.json` 与 `review_005/ACTUAL_RESPONSE.json` 全文。proof 字节实核 `572921ed809653250fe443768ec7d2469fe30a8e892f2b75cc110f380faed04d`；独立运行 `20261016T053540Z_0963ee922f22`，准确限定 local visible-start。

**S5｜C143/004。** 真读 `B143/accepted_004/files/math/STATEMENT_PACKET_004.md` 全文；同处 `PROOF_PACKET_004.md` 的 1–199、232–295、348–433、474–507 行（两源间隙、周期律、条件消费者、完整壁配对、内外 germ 区别）。同处 `ACCEPTANCE_PACKET_004.json`、`review_004/ACTUAL_RESPONSE.json` 全文；独立运行 `20261016T042001Z_32ff18d39e1c`。没有声称通读该包所有构造。其远场符号采用无 FF4 的旧系数；本文未移植其远场数值常数，物理量始终按本项目 FF4。

**S6｜C143/006。** 真读 `B143/candidate006/files/math/PROOF_PACKET_006.md` Part A（103–261 行），`STATEMENT_PACKET_006.md` 1–120 行；`B143/accepted006/files/math/ACCEPTANCE_PACKET_006.json`、`review_006/ACTUAL_RESPONSE.json` 全文。独立运行 `20261016T080344Z_50b8a150d005`；此处只用原接受的后来掠接触反检验，不调用未读的 B/C 证明。

另读本项目 PROBLEM/GUIDANCE 全文、`PORTFOLIO_AFTER_EXPANSION.md` 全文、`N_HISTORY_AUDIT.md` 的 C142/C143 相关条目与精确来源（204–248 行），以及 `B143/final_002/files/math/FINAL_RESULT.md` 全文。C144–C151 只保留既有历史审计定位，未重新通读，未把其报告升级成此次证明阅读；C143/007–008 也只读终结报告所述范围。C048 原附录及 C139/C140 原件没有另行重审；本次读的是 C142 重建证明及 C143 明列的使用接口。C137 数值与 R019 证书均未重做。e069、80586 的接受范围按本次任务给定保留；此次 fact_get 调用未返回正文，不冒称本次复核。

唯一写入为本文件；没有启动 actor、送 fact、运行数学计算、读取私有记忆、改控制状态／路线板／事实图或外部发布。以上是来源综合与架构判断，不是新 fact。

**C078–C080 本轮实际 reader／source 附录**

2026-10-21 UTC；actor：**sub58**；execution_backend：PHAROS；ADVICE_ONLY。对应 [机制卡](U_X_C078_C080_POSITIVE_INPUT_SCREEN.md)。这是供 main 采用的阅读增量，不直接修改 C001_C151 主账；main 读此卡不能继承 sub58 的原件阅读。

**来源身份与操作。** 全部历史只读自本项目 materials/rethlas-history-20261021/repository.git，固定提交 **5afeef3da02a27edf671e3b35f90083fd504ec03**。原路径前缀为

research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_NNN/

以下 C078/C079/C080 分别代入 NNN=078/079/080。本地逐字快照位于 [sub58 来源目录](../../subagents/sub58/review_binding/c078_c080/)。[SOURCE_MANIFEST.tsv](../../subagents/sub58/review_binding/c078_c080/SOURCE_MANIFEST.tsv) 列出 **26 个取得的原文件**的原路径、固定 commit、Git blob、SHA256、字节与行数；文件数不计作数学成果。

先由 SOURCE_AND_READING_INVENTORY.csv 定位三个未知行，再按 INDEXED_SOURCE_PATHS.json 仅筛这三个编号的最终结果、范围及实际 review 路径。初次索引搜索输出过宽且被截断，不作全文读取声明；后改为按 JSON 键和固定提交精确选择。没有据路径索引宣称阅读证明。

**可入覆盖账本的三行。**

| 编号 | sub58 本轮最终结果/陈述 | sub58 原承重证明 | sub58 原实际审阅 | 本轮使用；未覆盖范围 |
|---|---|---|---|---|
| C078 | root RESULT 1–54；ROOT_SCOPE_ASSESSMENT 1–15；ARCHIVE_SCOPE 1–9；REQ1 S 1–56；REQ2 S 1–18，均全文 | **只选 REQ2 P，1–268 全文**。E 1–39；嵌入 A–D S 41–98；嵌入 A–D P 100–268。分两次 1–155、156–268 读完，无未读区间。未另外将 REQ1 P 算作第二份深读证明。 | REQ1 与 REQ2 的真实 ACTUAL_RETURN 及 RETURN_BINDING：完整 report、verdict、errors/gaps、端点及绑定；echo S 与全文读过的 S 逐字比对。 | 正面原入射强迫、完整角耦合、incident-subtracted 紧性、真实核解析紧化。不是 C078 全目录已读；作者后续 REAL_CONTROL_RETURN_TEST 及其它未列文件未读、不继承 fresh。 |
| C079 | root RESULT 1–28；ROOT_SCOPE_ASSESSMENT 1–25；ARCHIVE_SCOPE 1–7；最终 REQ3 S 1–87，均全文 | **未读**。没有取其原 P、代码或证书；不以返回对证明的概述代替本人阅读。 | 最终 REQ3 真实 ACTUAL_RETURN 与 RETURN_BINDING，范围同上；原 REQ1/REQ2 的拒绝仅通过最终范围记录核对，没有新读两份拒绝正文。 | 保留完整物理收缩、protected-similarity 下界、分离闭包实导数排除及完整图控制阈值的最终量词；未获得当前 X 新消费者。不是整 C079 已理解。 |
| C080 | root RESULT 1–38；ROOT_SCOPE_ASSESSMENT 1–15；ARCHIVE_SCOPE 1–7；REQ2 S 1–45；REQ4 S 1–30，均全文 | **未读**。没有取原 P、证书程序/输出或运行任何整数检查。 | REQ2、REQ4 真实 ACTUAL_RETURN 与 RETURN_BINDING，范围同上；REQ1/REQ3 拒绝只按最终范围记录，未新读原拒绝正文。 | 保留两条分开的实际响应路径、完整物理误差与指定路径全参数下界。返回所述七程序等重放属于历史审查者，绝非本轮执行。不是整 C080 已理解。 |

三个编号可以从“未确认指定模块阅读”更新为上表具体范围；只有 **C078** 可新增“本 actor 指定原证明全文”标记。C079/C080 不能新增原证明阅读标记。三者都可记录指定实际原审正文读取。原审完整且已修复的历史结果维持准确范围内高可信；本轮没有重新验证或撤销它们。

**五份实际 review 的精确身份。**

观察时间来自各固定 root_checks/reqN/RETURN_BINDING.json，是原 root 的实际观察时间，不是本轮时间，也不虚构服务 completion ID。每份 ACTUAL_RETURN.json 均为保全的结构化返回，原 endpoint 相同；没有 proof echo 或私有 verifier transcript。

| 接受对象 | 固定路径 | 原 observed UTC | 实际 verdict 与范围 |
|---|---|---|---|
| C078 A–D | C078/root_checks/req1/ACTUAL_RETURN.json | 2026-09-22 05:20:37.515124 | correct；critical_errors=[]；gaps=[]；精确 A–D。 |
| C078 E1–E2 | C078/root_checks/req2/ACTUAL_RETURN.json | 2026-09-22 05:31:27.975579 | correct；空 errors/gaps；新结论仅 E；实际报告明确检查完整嵌入 A–D。 |
| C079 A–E 修复版 | C079/root_checks/req3/ACTUAL_RETURN.json | 2026-09-22 08:35:57.112927 | correct；空 errors/gaps；一次完整修复后的 A–E，非拆取旧 favorable fragments。 |
| C080 A–D | C080/root_checks/req2/ACTUAL_RETURN.json | 2026-09-22 11:39:26.556457 | correct；空 errors/gaps；完整有限波长响应与非线性反检验。 |
| C080 E1–E3、F | C080/root_checks/req4/ACTUAL_RETURN.json | 2026-09-22 12:24:04.560258 | correct；空 errors/gaps；完整移动域可微性修复、两个实际端点及指定全参数路径下界。 |

对应实际返回 SHA256（本轮行政重算，与原 RETURN_BINDING 全部相同）：

| 对象 | SHA256 |
|---|---|
| C078 req1 return | fd6126d713f6980be4563c0958156fef47378d1e72f0c48909f7f9957e42e053 |
| C078 req2 return | 5f2067ffdd5e44b097695000f1199e573c5d63b537368eb81869606b372631da |
| C079 req3 return | d26ece5a32dbad86f4bb442020f4fa89249eebe203fbb4e1f33e015289858db5 |
| C080 req2 return | 1877a64ce694816594a40c2efacfe7a2eac18f15eaf5c281b18ba0f93c2bcfa2 |
| C080 req4 return | c740badec02cd69dcb06151d58680772b7d43eab5996bf298c169a6e3174ffd6 |

**独立完成的字节核对。** 五份返回的 statement 字段均通过 jq 原样解码、cmp 与本轮实际读取的冻结 S 比较，全部相同。选定的 C078 REQ2/root_checks/request.json 的 statement、proof 两字段也分别与本轮 S/P 比较，全部相同；故所读 P 是该精确请求的输入。原绑定的 proof_unchanged_since_snapshot=true 是历史记录，不伪装成服务返回 proof 的证明。未取得其余四份 request/P 来重复这一输入证明核对。

| 精确已读/绑定对象 | 行数／字节 | SHA256 |
|---|---|---|
| C078 REQ1 S | 56／6256 | 0748f6c2771b6bdaf9a92f503791c3fc1c71b946c0241f3e1c0c046c374e76de |
| C078 REQ2 S | 18／2150 | b360ef0d70d38eb4ecc51145d9c0e3bd1151f125d0fb522d898866b06c3aef39 |
| C078 REQ2 P | 268／38345 | c75883d47037bf9ed5f887d623a722c510acf5bbb1618e0061527c97501f3705 |
| C078 REQ2 request 容器 | 两个字段；仅作输入绑定，非第二份证明阅读 | 4abd9f64ff05a5a05d260dd080c8703f50ab23c6e630cd274db34f78411c542a |
| C079 REQ3 S | 87／10867 | a69af3080250755b9ac54a3923ac5d66ad87972be9fb5989e8f049ed1acb4b28 |
| C080 REQ2 S | 45／5287 | 70d9a3f09fde0f679b579031e925b79b0b3145159a0462f6b536dd05f2060b95 |
| C080 REQ4 S | 30／4055 | ef326fdd74ab1b0011bd7ba80e5684afcc6d933d2060abc255d83a7959e52479 |

**C078 原证明机制定位。**

| P 范围 | 实际读取的内容及使用 |
|---|---|
| 1–39 | E 的完整新证明：真流体估计/紧性；精确 Green 单双层核去相位的解析延拓；实际 PDE 与输入依赖；最终边界。 |
| 41–98 | 完整 A–D 原陈述，逐条核过所有几何、真域、量词、单场/差场及截止修复限制。 |
| 100–126 | 原完整物理场的正则性、全 Cauchy 出射表示、导数余项、Rellich 与非齐次外球条件。 |
| 128–154 | 两个完整环面、真公共外域、两圈曝光、法向角、反演及无非平凡圆轴旋转的几何证明。 |
| 156–182 | 全 Kelvin 微分；法向、面积/体积与零延拓的完整源；全部 Fourier 卷积。 |
| 184–208 | 系数一原平面的奇性输入；三个字符块非零；TOTAL 场全角尾；结尾明确不转移到差。 |
| 210–236 | 旧场直接反演的真实残差，指定单场修复成本，双响应入射抵消与完整远场差系数；非普适控制下界。 |
| 238–254 | 全 cutoff 乘积项、每个完整自身外域修复及其范围；未识别两响应。 |
| 256–268 | 贡献/未付箭头、经典来源及未使用的历史依赖。本轮没有另取所列外部论文；它们不是本次新调用的黑箱。 |

**当前比较材料的实际读取边界。**

- 本次 task 全文；PROBLEM 全文先读；OPERATOR 当前授权/偏好及显示的旧历史文字只作上下文，不恢复过期阶段。GUIDANCE 当前 3C＋3U、U N2/X1 与历史高可信/coverage 规则已读；合并工具输出的中部被截断，不记 GUIDANCE 历史长尾全文阅读。
- stage11b/20261021T222050Z.md 自然报告全文；U_SPHERE_ACTUAL_CONORMAL_ZEROS/RESULT.md 全文。既有 U_FIXED_SHAPE_SINGLE_PLANE_PARAMETER_SCREEN.md 本轮只回读 1–160 行；不继承前一会话原文献阅读，不读 b16 数学 P、不续其扫描。
- native fact_get：e069ec44db95bf21、9c6765dbbdd8695f **完整 statement**。最初带 project 参数调用返回 tool error；去掉参数后由已绑定的本项目服务成功返回。没有伪装成事实缺失或数学障碍；没有修改服务、账户或模型。
- native GM6e84a1061af6a48f：读取 claim 及 **完整 STATEMENT 段**。原先整份 evidence 显示被截断，后只输出声明到 PROOF 分隔线前，补足；不记为完整 proof 阅读或接受。
- 已完成卡：C131_T036_INTERFERENCE_INTERFACE.md 的主体机制/比较部分已读，末尾来源账本输出有截断，不记整卡全文；RESTORED_C084_RECOMBINATION_INTERFACE.md **全文**；C087_REQ3_REQ4_SCOPE_INTERFACE.md **210–249 行（§§5–6）**定向重读；C093_C095_POSITIVE_REUSE.md **1–90 全文**。这些是已有 reader 的机制卡，不是本轮新增对应 C 的原 S/P/review 阅读。
- R019 的完整证明及原审包 **本轮未重读**。其准确反检验范围来自上述完成卡；不存在把其他 reader 的历史 full read 继承到 sub58 本轮的记录。

**未作的动作。** 没有数学计算、证书重放、fact_submit、GM/事实图/全局账本/Goal 修改、worker assignment、新 actor、外部检索或发表；没有其它项目/C158 读取。Git 只读原件、JSON 解码、cmp、hash、行数及来源清单均为行政字节绑定。主交付仅本卡对应的机制报告与本附录；来源快照留在本 helper 的 review_binding 中。

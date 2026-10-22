**U3：早期 X 原源引用谱系的有界恢复**

2026-10-22 UTC；reader：既有 sub58；execution_backend：PHAROS；ADVICE_ONLY。执行 `tasks/launch-20261021/helper_u_x_early_source_lineage.md`。本轮没有新数学定理、原生接受或 worker 派单。

**结论：真实引用只选出一个根账尚未识别的早期模块 C030/phase016；其承重部分其实已通过名为 `C033_COMPLETE.md` 的副本读过。依任务在此停止恢复，不填满三个名额，也不另读一份已经覆盖的证明／原审。** 当前一般 X 的原单位平面波对完整混合源的选择限制仍未付。本次实质增量是消除来源编号错位，并恢复 C030 原结论的完整正面范围；不是发现旧证明失效。

这里必须分开三个名字：原 `continuation_030/native_phase_016` 是暴露接触定理；`C033_COMPLETE.md` 是后继包给这个定理选段的文件名；原 `continuation_033/native_phase_019` 则是轴对称实际出射源延拓／相容修正的另一项成果。原根账 C033 行将携带文件名与 continuation 编号并列，不能据此认为真实 C033 原证明已读。保留所有旧读者记录和数学信用，只建议 main 给它们补上准确来源映射。

**引用怎样实际到达 C030。** 所有原件取自本项目 `materials/rethlas-history-20261021/repository.git`，固定 commit `5afeef3da02a27edf671e3b35f90083fd504ec03`。以下 H 为 `research/SPRINT-10D-20260905/A01/independent_relay_001/`。完整路径、git blob、SHA256、行数见[本轮来源清单](../../subagents/sub58/review_binding/EARLY_SOURCE_LINEAGE_20261022/SOURCE_MANIFEST.tsv)。没有访问其它项目或 C158。

| 引用的实际起点 | 下一步及定位证据 | 选择结论 |
|---|---|---|
| `X_HISTORY_AUDIT.md` L112 | 指向 H/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md 全文，以及 H/continuation_044/phase033/native_phase_033/S.md、N.md。 | 先沿实际文件，不以相邻 C 编号猜来源。 |
| C044 `DEPS.json` L2–16；`N.md` §1 | 明确携带 `../phase_016/S.md` assertions 1–3 和 `../phase_016/P.md` 至完整 Lemma E，并物化为 `C.md`；N 是自己的完整拓扑／实际场／源证明。 | 在镜像内按 phase_016 定位到 C030，根账该行原为 UNKNOWN。 |
| C044 `C.md` 与上述 `C033_COMPLETE.md` | 两者都是 blob `ea6128eca8aca5a3e794922fabfc5f129869ebbc`；SHA256 同为 `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c`。 | 同一份已读携带稿，不是两个数学模块。 |
| C044 `C.md` L5–13、L15–150 | 分别与 C030 原 S L1–9、原 P L1–136 **逐字节相同**。实际 `cmp` 三项全通过，见[绑定检查](../../subagents/sub58/review_binding/EARLY_SOURCE_LINEAGE_20261022/BINDING_CHECKS.txt)。 | 已付内容精确到原证明的前 136 行；不能扩大到原 P L137–174 或原审。 |
| 同一携带稿 L21、L31–107、L109–119 | phase009 的有限边界阶证明已完整收入；phase014 的 author-only no-cone 思路在 Lemma A 按所需范围重新证明。 | 两项原语已经在这份携带稿内支付，没有尚缺的原证明可供本轮重复追读。未据 phase 数字冒定 continuation ID。 |
| C044 `DEPS.json` L26–31 | 明列 phase032 limit、phase008/009 finiteness、phase020/027 involution tests、WEB、ATTACK 为 not_carrying。 | 不因为早期账本有 UNKNOWN 就读取这些模块；这不是对其有效性或其它用途的否定。 |

**选中模块的正面结果与实际证据等级。**

| 对象及本轮亲读 | 原结果保持什么 | 输入／输出与当前 X 的精确比较 | 证据等级 |
|---|---|---|---|
| C030/phase016：原 S 全 L1–14；模块最终 RESULT 全 L1–27 | 任意原 admissible 同固定单位 p、同完整复远场对：暴露同向切触是局部共壁；反向切触不可能；暴露共同片传播为双方完整边界组件；其余暴露集为有限条嵌入闭圈，每圈恒定有理角。原 S 还保留第 4 项：每个完整边界组件均遇 C 时两障碍相等；特别覆盖 CB 的暴露共同开片。具体应用是共同中心的正光滑径向壁，若保留非空开片，则不同局部 cavity/dent 替换不能给相同原远场；无小量或非共振前件。 | 输入是两个已经真实匹配的物理场，非自由指定密度。输出是暴露几何及共同 jets 的结构限制。它不强迫不同 CB 对有共同片，不排除严格嵌套或剩余有理角闭圈；不证明 hidden 场相等，不给 Taylor 收敛或全场微分恒等式。第 4 项及径向应用没有补上一般 X 的混合源选择。 | 原 RESULT L13 报告 req1 `correct`、0 errors／0 gaps；本轮是**原结论／原摘要亲读，原审接受由该摘要报告**。既有携带证明范围已读且本轮精确绑定；没有亲读原 raw review，不能将其改记为“本轮原审全文”。 |

C030 原 S blob 为 `1230656d858abc90ccfb5516aac75ca999caa9b6`，RESULT blob 为 `2622a81410778d75e4d33e19ed0b88e90f4e5808`。原 P blob `6a02fe800a53e1296d6911961aaaf4bdf6fd0cab` 本轮只作全文字节保全、标题／引用定位及前缀比较；**未另全文读其 174 行，未读 Lemma F 正文或原 review**。原 S 的完整正面应用不能因本次没有补读这些段落而降为无效。

**编号核对时读到的真正 C033：保留成果，但不扩成第二条引用谱系。** 为核实上述名字是否同物，本轮全文读 H/continuation_033/RESULT.md L1–39（blob `cb663d74f834aa37512a2009aca202826c87d4db`）。这是完整摘要阅读，不是原 S2/S3、P2/P3 或原审阅读；没有把它选作 C044 实际承重前件。

其准确正面机制是：对固定复椭圆内充分近球的轴对称径向壁及整个入射，**实际**出射系数满足
\[
 |c_\ell|\le CM(\ell+1)^4\frac{(Ae^{-\eta})^\ell}{(2\ell+1)!!},
 \qquad A>a,\quad 0<\eta<L,
\]
因而原实际场在 \(|x|>Ae^{-\eta}\) 含两根物理轴正规延拓；小量阈值依赖固定径向／角向余量。全标量强迫进入投影无限 BASE 逆域；真实 degree 1/2 entire-incidence 控制可将两个有限相容坐标精确消为零。不是仅有形式有限模计算，也没有将误差任意指定。

摘要同时保留版本边界：req1 的非轴对称控制范围错误确实被拒；轴对称修订 S2/P2 的六个完整范围与 S3/P3 的有限相容修正分别报告 `correct/0/0`。S3d/P3d 未提交。常数余项仍在，所得 h 尚未实现为几何修正，完整耦合实墙／出射方程仍未闭合；整个入射虽有代数上的系数一平面端点，那里没有已付的完整双壁。后续 ATTACK、KERNEL/K_MARGIN/AXIS、GAUGE、BOUND 由摘要明确标作原作者跟进，不继承三次请求的接受。**这些是摘要恢复的正面成果及自身界限，不是本轮独立证明或否定；没有沿它再读证明、重放证书或开 gate。**

**已付机制具体落在哪里；为何停止这次恢复。**

| 已有卡／原范围 | 当前可以继续保留的机制 | 本次核对后的接口边界 |
|---|---|---|
| [X_HISTORY_AUDIT](X_HISTORY_AUDIT.md)，及 [X_SPECTRAL_IMAGE_HISTORY_AUDIT](X_SPECTRAL_IMAGE_HISTORY_AUDIT.md) | C030 的暴露共同片／有限有理角闭圈；C044 的真实全域粘合、全壳与有符号源；当前谱源像的逐分量可见性、单侧 entire 禁止及实际混合表示。 | X_HISTORY 关于 native 二择尚未定位的文字是旧时点；XIMG 已明确以既有 e069、4cd51 为入口。本轮没有把这些继承事实算作整 C 阅读。 |
| C044 `N.md` §§3–6／S(A)–(D) | **T 为空时**先证明完整外层原材料组件耗尽并集，再在真正开 collar 上接原场，得到全部合法 hybrids、原 min/max 与同一 p；每个紧壳差源非零但对所有 entire Helmholtz tests 配对为零。CB 的原对 N/X 入口已有此正面来源。 | T 非空的一般 X 不继承 T 空分支的“没有 hidden cavity”。完整源的 Green 配对消失也没有将源抹除。 |
| [C081 闭边／原源卡](U_X_CLOSED_EDGE_SOURCE_BOUNDARY.md) | B2 是修订且原审认可的单零环面辅助场；C4 是作者双不交零环面；B4 是有独立原审的 Killing-polynomial 源筛查。 | B4 需先有真实流体开集上的完整 \(P(Z)U=0\)。非零纯转动模被排除；与 d 对齐且 P(0)=0 的允许例外仍在。几何闭合、周期 jets 和有限维商不产生这个恒等式。此轮不重启 flat-circle 诊断。 |
| [C066 全场输运卡](C066_FULL_FIELD_TRANSPORT_INTERFACE.md) | 真旋转不变全壳 → 有限消去 → 实际安全截面／所有流体圆弧 → 球内 PDE 与完整 Cauchy 匹配 → 合法源抵消 → 识别实际 \(U_A\) → 原 p 矛盾；轴向例外也由后半闭环支付。 | 完整壳域／边界的不变性、真实轨道覆盖和匹配是承重输入；带共同球的实际外域不必旋转不变。一般 X 的有限维完整谱空间没有自动给这些几何。 |
| [C069 全源延拓卡](U_X_C069_FULL_SOURCE_TRANSPORT_REUSE.md) | 真实近球壳完整谱支、参数解析性、全阶角向分级，给全径向收敛与覆盖指定共同源支撑的完整延拓、全壁 Cauchy 匹配及原分支识别。 | 此为原结构化族的已付定理，不退为局部 germ／形式递推。一般 X 尚无该真实全 Cauchy 截面、谱支分级及填充后的参考问题。 |

当前缺的仍是原平面如何限制**同一实际几何的全混合源**。两张完整墙、own-fluid 的 hidden 分支、每个以后被迫出现的模态及完整出射尾都必须保留。任意复测试波只作数学测试；有限维商、周期 jets、紧源 Green 消失均不能代付选择律。原 C093–C095/R019 的同单位平面照射与联合自洽闭合仍是 CB 以外普适源限制的反检验，不能只截中央源或丢共同远材料；本轮未重读其原件、也未更改其信用。

**新 worker 问题：0。** 这条实际引用链没有交出尚未使用的独立原源输入。用“排除全混合源”重新命名原缺口，或验证当前路线不依赖的 flat-circle 捷径，都不是本次发现的新可执行子问题。C031/C032、C034–C042 等未循引用选中的 UNKNOWN 行保持未知；没有得到“这些模块无用或无效”的结论。

**实际阅读账本及供 main 采用的 delta。** [ROOT_LEDGER_DELTA.json](../../subagents/sub58/review_binding/EARLY_SOURCE_LINEAGE_20261022/ROOT_LEDGER_DELTA.json) 只列本轮实际读者／版本／行段；根账本保持原样。基线根两文件哈希和三行副本也在同目录。编号映射应先由 main 采用再按口径重算，**不能把一份携带证明按 C030、C033 各新增一次 proof 覆盖**；不向 main 转授任何原件阅读。

| reader sub58／对象 | 本轮实际范围与未读边界 |
|---|---|
| C030 S／模块最终 RESULT | 全 L1–14／L1–27；这是唯一由真实引用选中的早期原模块。 |
| C030 P | 仅标题／引用行定位、字节绑定；P L1–136 与本轮全读的既有携带稿相同，故单列“经同字节携带稿读取”。P L137–174 不申报全文读取；原 review 未读。 |
| 真正 C033 根 RESULT | 全 L1–39，编号辨识所需的附带摘要读取。S2/S3、P2/P3、原 review、证书程序均未读／未运行。 |
| C044 S／N／DEPS；C125 C033_COMPLETE | 全 L1–26／L1–94／L1–37；携带稿全 L1–150。S/N 和携带稿均是已覆盖种子复读，不报新数学或新 proof 范围；C044 原 review 未读。 |
| 两张起点卡 | X_HISTORY、X_SPECTRAL_IMAGE 各全 120 行；后者首次长输出缺段由 L1–46 补齐。 |
| 比较卡 | CLOSED_EDGE 全 166 行，末段补读；C066 明确复读 L1–24、107–125、143–153，另检索相关行；C069 仅 L1–43。它们是卡片阅读，不追加其历史原 P／原审范围。 |
| 项目上下文／覆盖 | PROBLEM、任务全文；OPERATOR 启动／偏好及历史文本；GUIDANCE 当前方向和来源规则；根账表头及相关行／C030,C033,C044 JSON。没有以本次有界助手任务冒充一次 main 全局审计。 |

本次只有此报告、来源副本／绑定及待采用阅读事件。没有新增 actor、gate、数学计算、私有记忆访问、root 指导／GM／事实图／Goal／模型／账户变更或外部消息／发布。一般 X／N／CB 的开放状态未改变。

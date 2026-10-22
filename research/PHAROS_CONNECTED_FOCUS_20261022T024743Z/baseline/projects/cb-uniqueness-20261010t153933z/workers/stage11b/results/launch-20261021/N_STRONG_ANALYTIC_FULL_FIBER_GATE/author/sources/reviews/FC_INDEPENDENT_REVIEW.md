**a21 固定解析内延拓 FC：完整独立阅读回执**

execution_backend: PHAROS；reader: existing sub56；任务：tasks/launch-20261021/helper_fc_whole_independent_read.md。阅读终点身份核对：2026-10-22 03:34:17 UTC+8（2026-10-21 19:34:17 UTC）。

本次逐段读完指定 S139 行、P642 行及三个配套正文，并回到实际 C137/C139 固定原稿、承重证明段和原审返回核对。**在该完整、冻结的 FC 陈述范围内，未发现承重数学错误或未支付的论证环节；结论为 ADVICE_ONLY_NO_CARRYING_GAP_FOUND。** 这不是 native verifier 的接受，不产生 fact_id。作者 GM 仍是 AUTHOR_UNVERIFIED / status=unverified / fact_id=null。历史正确返回只支持各自原范围，不验证 a21 的新论证。

此次审读对象确实是新的完整 FC 证明，不以本人先前的 C139 P2、复因子文献或来源卡阅读替代。未读取 active stage11r2b23 证明，也未审查或重复其条件下游消费者。

**固定对象与版本。** 以下相对路径均相对于本项目。原包为 workers/stage11a/results/launch-20261021/N_FIXED_ANALYTIC_INNER_EXTENSION/；作者自然完成报告为 worker_report/stage11a/20261021T192448Z.md。独立快照位于 [N_FIXED_ANALYTIC_EXTENSION_REVIEW_SNAPSHOT](N_FIXED_ANALYTIC_EXTENSION_REVIEW_SNAPSHOT/)，包括 candidate/ 原包、作者报告、审读任务、原始历史绑定及两次完整原生 GM entry。

| 作者文件 | 逐段阅读范围 | 起始及终点相同的 SHA256 |
|---|---|---|
| S.md | 1–139，全部 | ac712d77ccd4cf86324563d51039167b61f9d0d4bd0e902e9fe1de596baa023e |
| P.md | 1–642，全部；按 1–210、211–435、436–642 连续实读 | d94ced1ba020eeb80249a97094f3b74e04b2f5df2da86a64325c546fe8ba601a |
| RESULT.md | 1–75，全部 | 8711318d554af23375ebffb283f3ddaaae9a659191c461ba2754ed6734197533 |
| SOURCE_SCOPE.md | 1–196，全部 | 462b229c779802625748cf079b88bebdc5820f5a3511268bdaf3c95c0dc7393d |
| SELF_AUDIT.md | 1–52，全部 | 7d7dcf914f9f25bad3f8b20c164835785f0d074baed9ad80a63560ce615de707 |
| SHA256SUMS | 12 项清单，全部核对 | 62f53637651a99e03d39487ceea632b2e6916bb711f2954347cfd9a7940fabe8 |

最初读取新证明前已取得上述文件散列；随后保存的 candidate/ 快照与这些散列一致，12 项清单逐一通过。终点再次逐文件 cmp 原包与快照：上述六文件和 sources/ 的七文件均相同；作者报告、审读任务也与快照相同。散列与复制只用于身份绑定，不计为数学阅读。

完整 native gm_get 两次取得 db2094ecc18027c5，entry 时间为 2026-10-21T19:23:56.355631+00:00。完整 evidence 为 48,236 个解码字符；逐一提取其中五个 BEGIN/END 文件正文，与本地 S/P/RESULT/SOURCE_SCOPE/SELF_AUDIT 精确相同，包括末尾换行。终点的整个结构化 entry 与起点相同。GM_ENTRY_BEGIN.json 与 GM_ENTRY_END.json 保存的是原生返回中的完整 entry，不是重新编写的摘要。初次显式 project-name 调用失败，按已绑定项目省略该参数后的调用成功；失败调用不算证据。

**完整论证的逐环节检查。**

1. **量词、定义域和参考分支，S8–94 / P11–68。** k,d,a,c,L,rho 先定，b=(a+L)/2 确实满足 a<b<L；tau=rho/16、r_*=rho/2、M=L+tau、Gamma、T、sigma 全在 f 前选定。对于 T_tau 的每个复点，P(1.3) 的 Re((z-c)·(z-c))>rho²−2rho tau>0 保证同一个主平方根，且 r_*<|r(z)|<M。这里使用双线性点积定义平方、Hermitian 范数作界，二者没有混用。连接实环带的球并使整个管域连通。参考函数由 C139 P1 的 W_A 与该分支复合，保留 e^{ik d·c}，没有选择一个新参考解，也没有用材料内零延拓。

2. **固定完整外逆和空间，P70–127。** V 是内球迹零的完整复 H¹ 空间，V′ 为反对偶；B_0 的第一变量线性、测试变量共轭线性，边界项减去完整 outgoing DtN。C137 的 C_Lambda=1+1/b+k 与原球面谱范数一致。C137 Lemma 2 支付每个固定 k>0 的有限逆 M_0，不要求材料或环带非共振。它的原证明保留所有角阶、完整虚通量、紧质量项及实际外域唯一延拓。新稿没有把 C137 的整个双体源证书当作本次输入，也没有借用未知内障碍的逆范数。

3. **复旋转的统一角域与导数余量，P129–198。** R=A R_z(t)，A 为任意实旋转，|Im t|<T+1；对每个旋转生成元再取 |s|≤1/2，范数上界 e^{T+3/2}<sigma=e^{T+2} 使全部 R R_j(s)theta 留在预定 Q_sigma 内。Cauchy 圆上的界来自已给的 ||f||_sigma，得到每个 |X_j h_R|≤2 epsilon，三个真实旋转场张成球面切空间，故完整球面梯度≤6 epsilon。这里没有对无限阶反复损失角宽。联合的 t、s 余量也足以使 t↦h_R 在 C¹ 范数中全纯。P(3.3) 的 cutoff 只在实半径上求值；复杂参数时它仅规定固定实环带上的系数，没有暗中将平滑 cutoff 复化。

4. **非 Hermitian 系数与真正的全纯逆，P200–260。** J_h=det D_h、A_h=J_h D_h^{-1}D_h^{-T} 使用转置而非伴随，不含 h 的共轭。矩阵 Neumann 界、三维行列式界及 26delta 上界对复矩阵仍有效；它们不依赖 J_h 的正性。反对偶约定使 h↦B_h 是复线性算子空间中的全纯族。P(4.3) 令 ||B_0^{-1}(B_h−B_0)||<1/4，因此完整逆的范数收敛 Neumann 级数给出 ≤2M_0，而非将实形变的 coercivity 无证推广到复参数。所有常数均只含固定参考数据。

5. **完整原载荷与物理坐标识别，P262–367。** 载荷确为 (∂r−Lambda_b)p(c+Rx)，因为 outgoing 的是 U−p。R^T R=I 保证复参数的显式 P_R 仍满足 Helmholtz。P(4.6) 以 K_T=e^{T+1} 和 E_T=e^{kbK_T} 支付其可能很大的有限复范数；这个常数虽大，但不含未知场，也没有除掉单位入射幅度。实 t 时，r↦r+chi(r)f(Rtheta) 单调，端点恰为 a+f(Rtheta)、b，故经 c+R· 确实覆盖原 D_f 的实际截断外域。实变量变换与完整弱逆唯一性给 P(5.1)，于是 G_A(t)=g(A R_z(t)theta)。它是同一个实际 U_f 的坐标表达；没有使用在原固定 D_f 上另一个入射方向的响应数据。对复 t 不必宣称一个新的物理外域问题存在。

6. **实际迹的所有角阶，P369–453。** 每个固定球谐投影都是 G_A(t) 的有界线性泛函，所以其全纯恒等式从实 t 延至整条 strip。在 t=iT、m=−ell，e^{imt}=e^{ell T}，因此 (6.1) 的衰减符号正确。全文的 J_j、J_± 计算给不可约性与相邻权重的非零连接；此处 m=−ell 是所需的一个极端权重。归一化 Haar 平均的投影算子 trace=1，故标量恰为 1/(2ell+1)，得到 ||g_ell||₂≤C_b epsilon sqrt(2ell+1)e^{-ell T}。没有丢掉 sqrt(2ell+1)，也没有先假定未知 g 已在整个复球面上全纯。ell=0 包含在同一式内。不同实旋转只用于同一 g 的轨道与有限维平均。

7. **每一阶的精确 Hankel 向内界，P455–507。** (7.1) 是每个非负整数 ell 的有限精确式，不是固定阶渐近式。j=ell−q 项相对最高项的比值为 |w|^q/q! 乘积 ∏2(ell−j)/(2ell−j)，各因子≤1，因此分子由 A_ell |w|^{-ell−1}e^{2|w|} 控制。实 u=kb>0 时，(7.4) 的全部平方系数为正，最高项恰为 A_ell²u^{-2ell−2}，同一个 A_ell 正确消去。故 (7.5) 对全部 ell（含零）与整个管域成立，不存在未控制的低模、k 值或分母零点。正平方恒等式按 C137 P84–103 的径向方程递推核对；本次亦直接核对官方 DLMF 的有限 Hankel 公式，见下面来源账本。

8. **完整复角增长，P509–543。** 球谐采用自身齐次调和多项式在 Q 上的延拓。双变量 addition kernel 先由真实球面上的旋转不变性、zonal 方程和 trace=2ell+1 定标，再作多项式全纯延拓。代入第二变量 bar omega 得 P_ell(|omega|²)，与 Hermitian 平方和一致。Q 上 |omega|²≥1，Legendre 积分中底数为正，故 P_ell(s)≤(2s)^ell。最终 sqrt((2ell+1)/(4pi)) Gamma^ell 的因子足以控制全部 m。没有将复角取模误作仍在实球面。

9. **整管域的全级数与 PDE，P545–582。** 按每个 ell 对全部 m 使用 Cauchy–Schwarz，把 (6.3)、(7.5)、(7.8) 组合后得到准确的 (2ell+1)q^ell，q=e^{-T}bGamma/r_*=e^{-2}。其可和上界在整个开放 T_tau 上一致，给出的 C 正是固定常数乘 (1+q)/(1−q)²。各项在已固定平方根分支上全纯，正常收敛给所有紧子集上的导数收敛；每项的 Helmholtz 方程以及 C139 参考项的方程由实恒等式延续到连通复管域。因此 (8.2) 是整个管域的 sup 界，而非仅形式展开或局部壁 collar 的估计。空间延拓首次在此构造，没有被此前的算子参数全纯性预先假定。

10. **完整真实外域部分与两端余量，P584–623。** epsilon<(b−a)/4 确保 b 围住整个 D_f，且 b<L 留下非空物理重叠 b<r<L。U_f−U_0=s_f−s_0 在 r>b 出射，C137 的完整径向表示将 E_f 与它识别。T_tau 的真实部分是 rho−tau<r<L+tau；因 a+f>3a/4>rho，交 G_f 正是 (9.2)。该集合每点可沿实际流体径向路径到一张半径位于 (b,L) 的共同球面，故连通。唯一延拓覆盖 L<r<L+tau 的外端余量，也覆盖 f<0 时处于参考球内的真实外域点。rho−tau 一侧未被偷偷删除；该较内端在材料内的值由正常收敛构造本身给出。正径向图同时保证完整光滑一侧墙、材料和自身外域连通。内部构造的 H_f 是齐次延拓，仍不是物理零延拓。

上述检查未发现需要数学修补的携带步骤。仅有不承重的排版问题：P146 的 Rtheta、P164 的 X_j、P279 的 H^{1/2} 和 H^{-1/2} 之后残留反斜杠转义的美元符。去掉这些闭合美元符前的反斜杠即可；数学表达的意思明确。本次没有编辑作者文件。

**C137 原始来源及实际消费范围。**

固定提交 99e34bc1c748dda09f0130ed9220dc87be4813da，来源只读于本项目 materials/rethlas-history-20261021/repository.git。路径前缀为：

research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/

本次读 STATEMENT_PACKET_002.md 全171行；重点核其 S7–13 的几何、S26 的谱范数、S50–73 的 V/V′/全 DtN/固定逆及 S102–107 的原载荷。读 PROOF_PACKET_002.md P1–155 和 P306–341，尤其 Lemma 2 的精确 statement（P73–75）、有限 Hankel/正平方/DtN（P79–111）、全级数/出射性（P113–129）、迹与全逆（P131–155），以及 Lemma 6 的原 total-field load、算子差、物理解识别（P314–341）。

原 S 虽以共焦双体描述全定理，本次所需 annulus specialization 在其实际几何内：取 alpha_i=0、内参考球半径 a、任意介于 a 与 b 的外参考球、R=b，即得到本次固定内球到外截断球的 V。固定外逆部分也没有使用外参考体的壳谱。这里不把双体源证书或其 C4 假设整包移植为复形变定理；新的复系数和全纯参数部分由新 P3–4 自己支付。C137 原 load 的物理幅度界是实平面的界，新稿另行支付复杂旋转下的 L_T，未直接沿用实平面 |p|=1 的旧估计。

| C137 原件 | SHA256 | 本次处理 |
|---|---|---|
| STATEMENT_PACKET_002.md | 62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4 | 从固定 git blob 取得并全文读，存于 snapshot/historical/ |
| PROOF_PACKET_002.md | 143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38 | 上列范围实读；作者保存副本与固定 git blob 精确 cmp |
| review_002/ACTUAL_RESPONSE.json | f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121 | 全文读；保存副本与固定 git blob 精确 cmp |

原 review_002 实际 run 为 20261015T040241Z_62bfffa4d9dc，返回 correct、critical_errors=[]、gaps=[]。本次全文读实际返回及 REQUEST_BINDING.json、NATIVE_RETURN_BINDING.json、FINAL_PACKET_BINDING.json 三份原始绑定。它们将上述 S/P 字节与该返回相连；原审正文明确检查 Lemma 2 的完整外逆/全级数出射和 Lemma 6 的非齐次载荷。冻结正文的 pending 标头早于该实际返回，不覆盖返回。原返回还覆盖整个 C137 的其余定理，但它们没有在 FC 中被调用。

没有本轮通读 C137 P156–305 或 P342–647，没有重做整个 C137、特殊共振族、双壁源误差或任意内体预算；原 REQUEST/DEPENDENCIES 的整篇数学正文也未新读。三份绑定的保存与哈希不计为这些正文阅读。固定全逆的原正确范围保留，无需因这些未用部分没有重读而将历史整体降级。

**C139 原始来源及实际消费范围。**

固定提交 7cc51ec9ce79bf19e49b0514fa8bfce5756096df，同一项目只读镜像；路径前缀为：

research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/

本次读 STATEMENT.md 全16行，确认原完整 B_all 不含中心位置或内外半径范围限制，但 FC 没有消费该完整竞争体结论。实际承重阅读为 PROOF.md P1–66：P7–24 定义与原平面相位，P26–32 的 P1，P42–65 的精确全模式、紧集正常收敛、Helmholtz 方程、出射及物理识别。P1 给的是 (t,z) 变量的 V_A、以及 W_A(t,mu)=V_A(t,tmu) 在 C*×C 的全纯实现；新稿作 kr(z)、d·omega(z) 的复合合法。不存在将只在实变量成立的形式级数无证当作全纯函数的步骤。

| C139 原件 | SHA256 | 本次处理 |
|---|---|---|
| STATEMENT.md | 1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8 | 固定 git blob，全文读 |
| PROOF.md | 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a | P1–66 实读；作者保存副本与固定 git blob 精确 cmp |
| review_001/ACTUAL_RESPONSE.json | 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f | 全文读；作者副本与固定 git blob 精确 cmp |

原 review_001 实际 run 为 20261015T093527Z_1fc153a9c375，返回 correct、critical_errors=[]、gaps=[]。实际返回及 REQUEST_BINDING、NATIVE_RETURN_BINDING、FINAL_PACKET_BINDING 三份原始绑定均全文读。返回明确检查完整球场、系数一平面、punctured compact convergence、radiation 和 holomorphic continuation，且直接给出本次匹配的 PROOF hash。原请求绑定列出 C138、C059 的完整 inline 源，本次没有以此冒称自己重读这些原件，也没有重开其证明。

C139 P34–36 的 P2 statement 在读取 P1–66 时可见，但不是 FC 前件；P67–359 未在本次读取。没有将先前读过 P2/球竞争体证明的记录转记成本轮新证明阅读。FC 只取 P1，原 P2 和 B_all 的高可信完整范围照旧保留，既不缩窄也不由本卡扩张。

**其他来源及 reader ledger。**

| 对象 | 本轮确切范围与身份 | 对 FC 的作用 |
|---|---|---|
| DLMF 10.49.1、10.49.6 | 通过官方网页实读这两个显示公式及适用的整数阶/复变量说明；公开查询未含私有稿件 | 核对新 P(7.1) 的精确有限式。公式一致：[10.49.1](https://dlmf.nist.gov/10.49.E1)、[10.49.6](https://dlmf.nist.gov/10.49.E6)。正平方下界实际按已读 C137 的展开核对 |
| Thangavelu math/0612012v5、Lassalle 1978 | 只读新 SOURCE_SCOPE 对作者阅读的说明；本轮未亲读论文正文，不继承作者阅读信用 | 新 P6 的有限维论证已在本文逐步检查，不以 Gutzmer theorem 的未知场全纯前件作黑箱 |
| sources/SUB58_SOURCE_SCOPE.md | 快照/清单绑定，未作本轮全文数学阅读 | 不作 FC 前件，也不算独立批准 |
| sources/FC_FRONTIER.md | 从组合输出读到指定架构和范围；中间输出截断，明确不计全文 | 只作任务背景；FC 的确切量词直接以已全文读的 TASK、S、P 为准 |
| C137_SOURCE_BUDGET_FOUNDATIONS.md | 来源定位卡的实际可见段；未以卡代替原 S/P/review | 只定位固定路径；所有上表承重段另读实际原件 |
| sources/TASK_AT_ROUND.md | 全文读，已保存原任务哈希 ccff4a5ce703406cc80aac4f8aa4cf0f418f69646fe24285395bb2fdadca1dcc | 作者原 FC 问题与无 gate 边界 |
| 作者自然报告 | 全177行读；SHA256 0692d3fb7cc9f53c83603e674c3215aeda2b040fd1021e5b02af41c99d5d0314 | 作者状态、主包与源范围；报告不替代证明 |
| 本次 helper task | 全11行读；SHA256 af25d91db63d0e555c0ab1a28899483c4a4d28c1acaf82f5ae36423ad58440c2 | 精确授权与交付边界 |
| PROBLEM / GUIDANCE | 固定 PROBLEM 全文；当前 GUIDANCE 起始正文及尾部补读到当时第122行，包括 19:30 接续 | 固定单位 p、3D CB、N 优先、六份额/单在途审核与 human-closed 约束 |
| OPERATOR / 原 task_packet | OPERATOR 当前偏好/授权与显示历史段，旧历史曾截断；RESEARCH_REVIEW 分次阅读，SOURCE_MAP 只定位/显示，不计全表审计 | 不执行旧阶段时钟，不将操作摘要转作新数学前件 |

本轮只使用已绑定项目的 gm_get，没有 fact_submit、fact graph 写入、gm_add 或任何“新接受”调用。任务不要求重新查询/提交既有无关 facts；新 FC 本来未将 a20、788781 等消费者列为前件，因此没有为本次审读去获取它们的证明。

**剩余下游范围。** FC 是只依赖已知 D_f 的强解析邻域输入：在预定有限 Q_sigma 的 sup 范数下接近球，得到预定有限 T_{rho/16} 上与同一球分支 O(||f||_sigma) 接近的齐次单值全纯延拓。它确实比物理外域 H¹ 连续或形状参数解析多支付了材料内的固定空间域；这个新增环节没有在审读中消失。

它没有证明除去实际已知壁因子后的三复变量共同零超曲面稳定，没有证明任意匹配内体必有可供使用的实际可达墙片，也没有给未知内体响应范数或几何预算。二维共同曲线定理不能直接当成三复变量中共同超曲面的排除。对于可能全部处于小中心球内的内体，仍须另有合法推出的几何/容量结论；不能因预先选了 rho 就假定未知体小。上述只登记 FC 输出的边界，没有读取或裁判 active r2b23 如何处理这些问题。

固定正 rho 与固定 k 的常数允许很大；没有 rho↓0 或频率的一致性。一个固定复角域的解析范数邻域不覆盖所有实解析且 C¹/有限 C^m 小的墙，不覆盖任意 CB 拓扑。有限管域结论不抵触也不删除旧 C142 对更大全复乘积域的障碍；不推出一般 N、CB、SC 或完整近球竞争体唯一性。

唯一研究写入是本回执和它的专用证据快照；作者原件、根策略/阅读账本、专家指导、旧档案和私有 worker memory 未改。未新增/停止角色、未建改 Goal、未运行数学计算或物理构造、未改模型账户、未向外发布。所有直接推导均止于对新稿既有步骤的核查，本卡不是新增定理证明。

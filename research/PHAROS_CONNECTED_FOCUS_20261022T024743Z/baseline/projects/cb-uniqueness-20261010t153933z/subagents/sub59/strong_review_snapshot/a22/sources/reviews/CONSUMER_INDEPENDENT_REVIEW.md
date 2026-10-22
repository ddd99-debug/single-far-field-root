**固定复管严格内壁消费者：独立全文审读**

execution_backend: PHAROS；reader: existing native sub59；2026-10-21 UTC。执行 tasks/launch-20261021/helper_fixed_tube_consumer_whole_read.md。审读对象是 stage11r2b round23 的完整 GM 0e7f63208c32edc0，不是 FC 作者稿，也不是后续合成稿。

**判断：在声明的历史 C139 P1/P2、C043 phase031(B) 及独立给定的 (7) 前提下，未发现这份完整条件命题的实质性缺口。** 新证明的解析部分与物理消费者可以在同一套先验固定常数下衔接。此判断仅为 **ADVICE_ONLY**；不是原生 gate、accepted fact、一般 CB 唯一性结论或对 FC 的判定。没有需要在本报告中定位为“首个未证步骤”的内部承重箭头。

**本次读到的准确版本。** 原包为 workers/stage11r2b/results/launch-20261021/N_FIXED_TUBE_SECOND_WALL_CONSUMER/。读取前复制完整包到 [独立快照](../../subagents/sub59/review_snapshot/packet/PROOF.md)，并保存原生 GM 完整返回及完成报告。下表各新文件的读前、读后 SHA-256 相同；19:39:24 UTC 的结束核对中，整个原包与快照 diff 无差异，两个清单全部通过。没有发生需要另列的数学修订。

| 文件 | SHA-256，读前＝读后 |
|---|---|
| STATEMENT.md | b816224605b6c9e8eca71dc61cdb23cebcf71b2d3f5fe0f22b45ef121fa5f053 |
| PROOF.md | 6cbc02c432424d445ed3d62c108f4f6bffe6005ac3c09f0110831d009e585c49 |
| RESULT.md | 27edce036a1f096b3a17ca3d9a41619f5da49ed264b75bd7692334b38938a39c |
| SOURCE_SCOPE.md | 46e05a841a122456ad6c55c0806800e4cf3017eb881b0941a11395fa33910f04 |
| SELF_AUDIT.md | 1b081e912eac09e9a717532d9c77bbec94cffa9a863eca385c726ab4325e28fc |
| external_refs.json | d20471e243acdb8971d69f83a118778aa487f1667c4d0c83b6f9921fa014064b |
| SHA256SUMS | 2831f1e91379c356e131e61bf9a3b04ff2812f0e39124ff8f2e63590cf362eac |
| SOURCE_SHA256SUMS | 1846d90aa8ddd5ae20aaa899adb375976ce42b9b647a208ac972a526ec3c103b |

GM 原始时间为 2026-10-21T19:32:40.427153+00:00，author=stage11r2b，kind=proof_attempt，status=unverified，fact_id=null。末次原生回读的 claim 与完整 evidence 和初次返回一致。五份内嵌正文逐一从原生 evidence 用 jq -j 提取，再与快照 cmp，均逐字相同。初次直接显示 GM 的长输出被截断，因此没有把那次显示计作全文阅读；全文信用来自下述逐段阅读，以及五份内容与原生 GM 的逐字绑定。

已全文读到自然完成报告 worker_report/stage11r2b/20261021T193308Z.md，报告时间 19:33:08 UTC，SHA-256 为 39b9cefc50b19ae79b91f4bf5cfeb4ebc7cd2ce183cf9725d57efa49ec0e06b5；快照与原件 cmp 相同。完整行政核对记录保存在 [REVIEW_BINDINGS.json](../../subagents/sub59/review_snapshot/REVIEW_BINDINGS.json)，原生回读保存在同目录 GM_NATIVE_READBACK.json。检索、哈希及 cmp 只确认身份，不代替以下数学审读。

**条件命题和量词。** 固定任意原 k,d,a,c，先以 C043 的 \(\epsilon_{043}(k,a)\) 选 \(\rho<a/4\)，再固定 \(L>a\)、有限 \(\sigma>0\) 和 \(0<\tau_+<\rho/8\)。其后才选全部中间域及 \(\epsilon_*,\delta_*,\tau_-\)，最后量化 f、独立给定的实际同原 p 延拓 \(H_f\) 和任意未知 B。输入要求 \(H_f\) 在完整较大复管上单值全纯、满足齐次 Helmholtz 方程、在实际已知外域实交集等于 \(U_{D_f}\)，并有原幅度的统一 sup 误差。结论仅排除 \(\overline B\Subset D_f\) 且全复 FF4 相同的合法 CB。下列审读始终按这个完整条件命题进行。

1. **固定复域及所有插值路径，PROOF 8–86、273–285。** 式 (9) 确保二次径向量的实部为正，因此所用 r 是全管单值、非零且与共轭相容的平方根。由 \(u\cdot v=0,\ |u|^2=1+|v|^2\)，确有 \(|\omega|\le\sqrt{1+32t^2}\) 及 \(|\omega-u/|u||\le4t+8t^2\)。式 (10) 因而把整个闭 \(\Omega_4\) 放进较大管内，且留有正余量。径向 stadium 凸，\(\Re r>3\rho/4\) 使 \(\Phi(r,\omega)=c+r\omega\) 的逆确为作者的 r、\(\omega\)，没有另一个平方根分支。各 \(Q_{jt}\) 闭包有界，\(\overline{\Omega_2}\Subset\Omega_3\Subset\Omega_4\) 及有限 Cauchy 余量均成立。作者给出的路径证明 \(Q_b\) 连通。小 f 的正径向图自动给光滑嵌入、连通材料、连通完整壁及连通自身外域；这里无需额外 f 导数小量。该构造是有界极坐标乘积，不是全复二次曲面的无界延拓主张。

2. **球面商的二维基线及三维提升，PROOF 88–187。** 原 C139 P2 确实覆盖每个正 b 和任意复角坐标；没有 \(b<A\) 或中心包含前提。先除 \(t-A\)，再用全模 Wronskian 得
   \[
   \left.\partial_t\left(j_\ell(t)-\frac{j_\ell(A)}{h_\ell(A)}h_\ell(t)\right)\right|_{A}
   =-\frac{i}{A^2h_\ell(A)},\qquad
   \frac12\int_{-1}^1R_A(A,\mu)\,d\mu=-\frac{i}{A^2h_0(A)}\ne0.
   \]
   导数紧集收敛允许取零阶 Legendre 系数。这只证明沿已知壁因子的一般重数为一，没有推出 \(q\) 处处非零。若商对在 \(b=A\) 有非孤立共同 germ，有限解析分支参数化给共同曲线；t 非恒定时开映射使其命中另一个正实半径，违反 P2；t 恒为 A 时，非恒定角坐标与上式矛盾。故包括 A 在内的所有正半径处，二维共同零 germ 为空或孤立。提升时使用真实纤维
   \[
   z_3=b\eta/k,\qquad z_1^2+z_2^2=(b/k)^2(1-\eta^2).
   \]
   两个轴端 \(\eta=\pm1\) 各保留两条复直线，纤维仍仅一维。这里得到的是三复变量中没有共同超曲面，不是没有共同复曲线。

3. **固定投影图的开放性，PROOF 189–269。** 每个基准共同零点只需一个不恒零于任何一维分支的线性切片 w；局部分支有限给孤立中心纤维。选定闭侧边界后，联合模有正最小值 \(m_x\)。扰动小于 \(m_x/2\) 就不能在该侧边界共同为零，因此投影的各紧基底原像紧；其纤维是球内紧解析集，故有限，共同零集维数至多一。非零点用普通局部正下界。固定紧环带的有限子覆盖给统一 \(\eta_*\) 与包含完整环带的开 V，再由距离选完整较小管。这个论证使用 [Demailly 原书](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf) II-5.9、II-8.1(a) 和 II-8.2 的证明机制；它是此处对扰动函数对的应用，并非把原“固定映射纤维维数上半连续”一句话直接当成参数定理。检查中没有发现遗漏的 properness、rank-two、简单零或一致重数假设。

4. **实际已知壁零迹与 sharp，PROOF 287–347。** 实 S² 是 Q 的局部极大全实片；作者的实相容图加逐变量恒等原理，以及 \(Q_\sigma\) 连通，足以推出 \(f^\sharp=f\)。式 (22) 使 \(a+f(\omega)\) 落在固定径向域中。实际外侧场与 \(H_f\) 的等同性、原声软迹和连续性给实壁严格零值，再延到 \(Q_{4t}\) 的整个复壁；sharp 使用的是同一零迹的共轭。故 \(g_f=r-a-f(\omega)\) 是确实可除、径向导数为一的已知因子。没有用“近似零迹”代替整除。

5. **商估计穿过临界／多重零仍有效，PROOF 324–393。** 比较的两条径向积分路径分别从 \(a+f(\omega)\) 和 a 到 r；端点都在凸 \(\mathcal R_{2s}\) 内，逐点连接线亦在其中。半径 s 的 Cauchy 圆位于 \(\mathcal R_{3s}\)，给导数误差 \(\delta/s\)；固定基准二阶导数上界给路径位移误差 \(M_2|f|(1-u)\)。积分正好得到
   \[
   \|P_f-P_0\|_{\Omega_2},\ \|Q_f-Q_0\|_{\Omega_2}
   \le \delta/s+(M_2/2)\epsilon.
   \]
   式 (26) 使两误差之和严格小于 \(\eta_*\)，有足够余量。整个估计未除以 \(\inf|g_f|\) 或任何实际法向导数；壁上及商的临界点没有被删除。[Denkowski v1](https://arxiv.org/pdf/1406.5310v1) Lemma 2.1 是积分除法的方法来源，而本稿已经在其自己的固定凸域上直接给出公式和范数界。其 Theorem 1.1、局部紧参数空间及固定原点零值前提均未被调用。

6. **从原共同外域到真实内壁，PROOF 395–469。** 严格包含给 \(G_{D_f}\subset G_B\)，原共同流体恰为连通 \(G_{D_f}\)；完整 FF4 等值通过出射全模展开及唯一延拓只先得到这里的实际场等同。若 \(R_B=\max_{\overline B}|x-c|>\rho\)，则整个 \(R_B<r<L\) 球壳属于真实 \(G_B\)，且处处在供给的实管内。它与 \(r>\max(R_B,a+\epsilon)\) 的已知真实外域有非空交集，故 \(H_f=U_B\) 在整个球壳。最大半径点必在原完整壁，短外向径线进入该球壳；以其为中心的一侧光滑图中，流体盒连通且与球壳交于开集，因此等式延到这一个真实流体盒并传到实际壁迹。这里没有假定 c 属于 B，没有假定去小球后的整个 \(G_B\) 连通，也没有把等值自动延到所有隐藏流体。

7. **任意光滑未知壁的解析化，PROOF 471–536。** 若这个实际墙片上的 \(q_B\) 恒零，真实 \(U_B\) 向材料侧作零延拓后两项界面源均为零。其分布 Helmholtz 方程经 \(e^{kv}\) 的额外实变量提升变为调和方程，故局部解析；材料侧开集为零，继而连通 \(G_B\) 上为零，与原单位平面波的远处模矛盾。因此可以选一个 \(q_B(y)\ne0\) 的点，而不是要求整壁无临界点。适当实相位的实部有非零梯度；实际光滑墙片通过隐函数图的唯一性等于一个实解析图。复隐函数图上两函数 \(H_f,H_f^\sharp\) 的限制在实二维开基底为零，逐变量恒等原理遂给一个复二维共同超曲面。严格内含与 \(r(y)>\rho\) 给 \(g_f(y)<0\)，故这个共同超曲面也属于商对的共同零集，违反固定较小管上的维数界。未知墙片可以任意小：所需只是一个已被统一禁止的 germ，不需给 B 的图尺寸、曲率或 conormal 任何统一下界。

8. **小中心分支是原 C043 的合法换锚，PROOF 538–569。** \(R_B\le\rho\) 给整个闭材料位于 \(\overline{B_\rho(c)}\subset B_a(c)\)。固定测试 \(\chi((x-c)/\rho)\) 的梯度能量为 \(\rho J_\chi\)，故
   \[
   \operatorname{cap}_N(\overline B)\le\rho J_\chi
   <\epsilon_{043}(k,a)/2<\epsilon_{043}(k,a).
   \]
   原 C043 phase031(B) 确实对任意竞争者成立，固定包含球约束只施加于参考体。这里参考体是 B、竞争体是 \(D_f\)，所以无需把 \(D_f\) 塞进 \(B_a(c)\)，也无需任何未知内场范数。C043 原完整同单位 p 数据与本稿 FF4 等值一致；固定非零归一化不改变等值。由此得到 \(B=D_f\)，与严格内含矛盾。

9. **依赖顺序与结论边界。** \(\rho\) 先于 f/B；固定管、s/t、\(\Omega_j\)、投影图、\(m_x,\eta_*,\tau_-\)、基准 \(M_2\) 及最后阈值全部先于 f/Hf/B。只有取得矛盾用的流体盒、Cauchy 点、相位和局部超曲面依赖 B，其尺寸从未进入阈值。原 p、全部模式、实际出射响应、完整原壁及共振模式均保留。该链没有从外体的小响应推未知内体预算，也没有把自由指定局部照射当成实际原 p 场。FC 的生产、其与此处 rho/domain 的共同选取是否由另一份定理实际供给、以及任意竞争者如何归约为严格内含，仍不属于本次审读结论；本次未读也未假定 a21 或未来合成证明。

**历史输入的具体身份与审查范围。** 全部 13 份历史副本都通过了对本项目只读 repository.git 的精确 commit:path → cmp 核对，不只核作者自己提供的清单。C139 使用 commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df，前缀为：

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/

核对了原 STATEMENT、PROOF 及 review_001/ 下 ACTUAL_RESPONSE、FINAL_PACKET_BINDING、REQUEST_BINDING、RESPONSE_BINDING。原 actual response 的 verdict=correct，critical_errors/gaps 均为空，run=20261015T093527Z_1fc153a9c375，返回时间 2026-10-15T09:47:29.791943+00:00；其摘要明确覆盖 P1/P2 全正半径机制及 B_all。这里仅按实际需要调用 P1/P2，并借鉴实际 Cauchy 墙片方法，不把最终球唯一性直接说成扰动开放性。未重复审判整个 C138/C059 历史库。

C043 使用 commit 5afeef3da02a27edf671e3b35f90083fd504ec03，前缀为：

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/

核对了 native_phase_031/ 的 S、P、BIND、req1、resp1，以及 verification/req1/results/20260917T140050Z_e71f20396b47/ 的 RESULT、verification。req1 的 statement/proof 用 jq -j 与原 S/P cmp，二者完全相同；原实际 response 的结构化报告及 250 行独立报告均已读。原结论为 A–C 范围内 correct，errors/gaps 空；本消费者只调用 (B)。BIND 中 backend=UNVERIFIED 的行政字段按原样保留，既未伪造当前原生身份，也未据此否定现存完整历史审查。

| 历史文件 | SHA-256 |
|---|---|
| C139 STATEMENT | 1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8 |
| C139 PROOF | 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a |
| C139 ACTUAL_RESPONSE | 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f |
| C043 S | e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893 |
| C043 P | cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5 |
| C043 req1 | d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491 |
| C043 resp1 | 2c10700eb6f15ac28016554226a7c7477caeb8d340fae13dff8df557b1964712 |
| C043 原 REVIEW_RESULT | 469094415d635595f52e81770e126146185f3eaf1afec44e4b3bf6131356d141 |
| C043 verification | cd1137551066e70a4fe98cd06ebb503fa77fcb00704592cc7240233caa9972af |

C139 原 request 的 6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651 是从实际 REQUEST_BINDING 读取的身份；本次没有取出或通读其 151235-byte 完整 request，不能将此条算成新测量。C139 的 S/P/response 则实际测量且与三份原 binding 对上。全部其余源 hash 见快照 SOURCE_SHA256SUMS。

**实际阅读范围。** 以下是本 reader 的本次阅读，不借用作者或其他助手的全文信用。

| 对象 | 本次实际范围 |
|---|---|
| 任务与约束 | 本任务全文；PROBLEM 全文；OPERATOR 全文；当前 GUIDANCE 分段读取，含截至 19:30 的尾部更新。未作总体路线或额度变更。 |
| 新完整包 | STATEMENT 1–163；PROOF 1–569，分 1–210、211–410、411–569 显示并逐步审读；RESULT 1–46；SOURCE_SCOPE 1–205；SELF_AUDIT 1–52；external_refs 与 BINDING_CHECKS 全文。 |
| 原生 GM | metadata 与完整 evidence 均取回；全部五份正文从 evidence 单独提取，与以上完整读取文件逐字 cmp。前后 evidence 相同。 |
| 自然报告 | stage11r2b/20261021T193308Z.md 全文，前后与快照相同。 |
| C139 原件 | STATEMENT 全 16 行；PROOF 1–249，包含完整 P1/P2 26–36、承重重构 40–166、实际物理/Cauchy/墙片 168–249；ACTUAL_RESPONSE 及三个 binding 全文。P250–359 仅保存和绑定，未计为本次阅读；更早 C138/C059 独立原件未本次重读。 |
| C043 原件 | S 全 20 行；P 全 180 行，包括 F 与 §§1–7；原独立 REVIEW_RESULT 全 250 行、verification、BIND 及 resp1 结构化 statement/verification_report 全文；req1 的完整 S/P 字符串与已读原件逐字确认。 |
| 来源适用卡 | literature/notes/N_complex_hypersurface_stability_sources_20261021.md 全 172 行；它的结论仅作定位和适用提示，本次另核原定理和新应用。 |
| Demailly | 已保存的 2012-06-21 原书文本，提取行 5555–5618、6222–6292：II-5.7–5.9、II-8.1/8.2 及完整相关证明，印刷 p104、pp116–117。作者网站 PDF 本次亦成功打开确认版本。未通读 455 页，不把卡中的 II-2/II-6 阅读算成本次个人阅读。 |
| Denkowski | 已保存 arXiv:1406.5310v1 的文本行 35–90、223–270：参数/解析集定义、Theorem1.1 完整陈述、Lemma2.1 及完整证明。未通读 Theorem1.1 证明或发表版；本次 arXiv abs/pdf 的 web 返回 cache miss，阅读信用来自固定本地 primary 文本。 |

两份 primary PDF/TXT 的实测 SHA-256 与作者 SOURCE_SCOPE 一致：Demailly PDF=d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1，TXT=b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35；Denkowski PDF=9c6ec0e8611d72b60979aac5523c4e02a94e387b01fe574d9f75eb43799e0287，TXT=dcafcdf27eb4a940276164e1ee7925ecc02cfba898b68632187b07d638e95786。没有将本地原文读取写成新下载，也没有向外部服务发送本项目稿件。

本轮有界审读已完成。未编辑作者文件，未作 fact_submit/retry、新 actor/Goal、数学计算、根账本/配置修改、模型或账户变更、物理构造、外部发布。下一步若需原生接受，应由主代理依真实单审核状态安排完整消费者 gate；本报告本身不产生接受，也不消费 FC 或任意竞争者归约的未来成果。

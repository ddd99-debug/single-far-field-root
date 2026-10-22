# C3 fixed-incoming nodal/Runge source ledger

2026-10-22 UTC / 香港 · reader sub57 · execution_backend PHAROS · ADVICE_ONLY。
任务 `tasks/launch-20261021/helper_c_fixed_incoming_nodal_design.md`，同一 C3 研究份额。本次只完成所列窄来源筛查，未作完整领域综述或穷尽不存在声明。

交付：[C_FIXED_INCOMING_NODAL_DESIGN_SCREEN.md](../../../../control/launch-20261021/C_FIXED_INCOMING_NODAL_DESIGN_SCREEN.md)。
下列本地路径从项目根起算。PDF通过公开出版者、arXiv或作者站下载；每个新PDF用pdftotext -layout提取一次，保留文本。未重提取已有项目文献，未运行数学计算。文件绑定见同目录 `SOURCE_SHA256SUMS`，校验清单路径相对 subagents/sub57 的工作目录。

| 对象与版本 | 公共源URL | 本地保存 | 实际阅读，不转授为全篇/依赖证明信用 |
|---|---|---|---|
| Enciso–Peralta-Salas, arXiv:1506.00940v1 (2015-06-02) | https://arxiv.org/pdf/1506.00940v1 | `literature/papers/1506.00940v1.{pdf,txt}` | 文本1–390行：引言、§2完整、§3开头。此后找到正式版，承重采用下一行。 |
| Enciso–Peralta-Salas, Analysis & PDE 9 (2016), 1433–1446 | https://msp.org/apde/2016/9-6/apde-v9-n6-p05-p.pdf | `literature/papers/Enciso_PeraltaSalas_2016_compact_topology.{pdf,txt}` | 文本1–380行，特别§2 pp.1435–1440全部，Definition2.1、Theorem2.2、Remark2.3与证明。§§3–4非线性分析未读。 |
| Enciso–Hartley–Peralta-Salas, JEMS 20 (2018), 301–314 | https://ems.press/content/serial-article-files/32276 | `literature/papers/Enciso_Hartley_PeraltaSalas_2018_Berry.{pdf,txt}` | 文本140–178、296–575、580–660：Lemma2.2、§4完整、§5余维比较。§3高能渐近以及全篇其它段落未读。arXiv1503.05101元数据页读；其v1PDF未另下载。 |
| Onofrei, JIEA26(4) (2014), 553–579，作者站正式排版 | https://www.math.uh.edu/~onofrei/JIEA-paper.pdf | `literature/papers/Onofrei_2014_Helmholtz_control.{pdf,txt}` | 文本1–655行，§§2–3全读，§4开头仅作几何例子确认。§5稳定性未读，数值图像/计算未评估。pdftotext有Adobe-Japan1字体告警；承重(3.12)–(3.13)与模型文字可读；没有把未辨字体用于推断。 |
| Alves–Antunes, Numer. Math.156 (2024), 375–394，正式版 | https://link.springer.com/content/pdf/10.1007/s00211-024-01395-x.pdf | `literature/papers/Alves_Antunes_2024_exterior_MFS.{pdf,txt}` | 文本1–394：模型、Theorem1全证明、Definition1/Corollary1（不采用）、Theorem2陈述和证明首段。Theorem2后半未读，§§5–6未读。网页同步阅读对应原文。 |

**版本与禁引核对。**

- arXiv1506.00940与1503.05101元数据页各仅列v1。本次优先阅读正式2016/2018版。正式2016文本(2-4)保留齐次h，并于结尾用w4=w3+h；v1此前直接卷积。这是实际观察到的版本差别，不声称发现新的原文错误。
- 正式2016主非线性定理增加d=3处理；本次使用的Helmholtz Theorem2.2本来就是d≥3。不能用v1摘要的d≥4限制误排三维Helmholtz工具。
- Onofrei作者Research.html的出版目录直接链接所下载JIEA-paper.pdf。DOI跳转工具失败不等于论文不可获取，已通过作者公开站取得正式排版全文。
- Alves–Antunes正式页与PDF刊发时间2024-02-28。当前主卡只采用实k>0下的Theorem1机制；不依赖其任意复κ表述或Corollary1源集版本。
- 已检查expert_guidance/GUIDANCE.md的Do not cite / superseded段；所用四文不在项目禁引项。定向搜前三文标题加erratum/corrigendum，未发现明确勘误命中；不声称穷尽所有后续版本或文献。
- 仅公共查询和下载；未上传任何项目内容。

**实际检索与访问边界。**

1. 先查本项目literature文件名和已全读的C104–C124恢复卡，避免重复历史原稿。GM查询“outgoing Runge nodal prescription Enciso Peralta Salas fixed incoming source support complex walls”返回`Error executing tool gm_search`；稍后一次fact_search也返回工具错误。故未获得新GM/fact结果，不宣称完整事实图检索成功。
2. 调用search_arxiv_theorems两次：紧超曲面Helmholtz零集/Runge；出射源在补集各分支的逼近。后一轮正常返回但多为谐和、抛物、Riemann面相邻问题，没有直接适用Helmholtz原定理；弱相关不是不存在结论。
3. 公共web查询围绕Enciso/Peralta-Salas + Helmholtz/hypersurfaces、complex nodal links、outgoing Runge/fundamental solutions/source support、Onofrei active manipulation、MFS exterior density。仅从原文获得主卡结论；ResearchGate、聚合页、报告/slide只用于定位，不给数学阅读信用。
4. 已定位但**未作承重阅读**：2023/2024 *On Positivity Sets for Helmholtz Solutions*的Herglotz Proposition2.2；Smyrlis2009 *Applicability and applications of the method of fundamental solutions*；2023 Beltrami survey；2018相关讲义；其它主动cloaking、waveguide及量子Coulomb文献。没有用这些snippet补齐主卡的缺失假设。
5. 未读Thom isotopy原书、Lax/Malgrange原始Runge论文；主卡明确依据已读四文的实际证明接口加本轮ADVICE分析，不把这些依赖列成独立亲读。

**历史与主项目读限。**

- `PROBLEM.md`、`OPERATOR.md`和本次指定task已读。当前GUIDANCE的3C+3U指令、相关现状、禁引条款已读。ROUTES/最新checkpoint输出很长且被截断，只作当前边界定位，**不记整份全文阅读**，不据此修改主项目分工。
- `control/launch-20261021/C_C104_C124_PHYSICAL_INPUT_REUSE.md`完整136行卡重读。保持该卡21份RESULT、C109/C120-D原P与实际原审的既有信用；本次未重复阅读这些原件。main先前全读该卡来自本次明确任务，不再擅自写根覆盖账本。
- 既有光滑节点解析性笔记仅部分输出，不作为本卡承重来源，不计全文新增阅读。
- 接受c9b870abbc056ca4/536348d713ad1b11/c20a00c4648e849b只按任务给定准确特殊类范围提及，没有本轮fact_get全证明读取或新下游调用。

**形成的研究内容。**

四份来源短注保存在`literature/notes/`。主卡将文献陈述与本轮接口推理分开：精确annihilator条件(R)、完整incoming族(I)/(W)、闭壁外Cauchy图(C)、固定嵌套双迹图(G)均为ADVICE_ONLY。它们用于检验本次迁移链，不是新的已接受事实，也不宣称原创定理。

正面输入是实拓扑种子和整张单壁值迹的内源密度；两个未付接口是完整collar的固定incoming/source兼容和复余维一实相位修补。本轮没有造原题seed，也没有独立新输入足以支持进一步worker问题；不把原问题重命名派工。C1 multiplet和C2 C067保持独占；未计算Schur/aperture、未重做C069/C070。

无新actor、fact_submit、GM/root治理状态/覆盖账本/Goal/模型/账号编辑、私有工人记忆读取、其它项目/C158访问、外部通信或发布。仅新增授权交付、公共来源本地副本与这些阅读记录。

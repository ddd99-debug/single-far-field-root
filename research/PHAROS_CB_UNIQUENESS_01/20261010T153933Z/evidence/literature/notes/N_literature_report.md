# N 分支开局文献报告

日期：2026-10-10 UTC。作者角色：有界 literature helper。状态：**ADVICE_ONLY / UNVERIFIED**。读取了 `PROBLEM.md`、`expert_guidance/GUIDANCE.md`、`materials/task_packet/RESEARCH_REVIEW.md`，并核对执行包约束。没有 fact_submit、数学计算、反例构造、worker-local memory 访问或代理启动；本报告不改变 ROUTES 或目标。

## 对 main 的直接结论

本轮未取得可关闭一般 N 的已有定理。可用的经典机制有准确的附加限制；两个表面上覆盖原 CB 目标的一般唯一性主张不能作为前件：**Genqian Liu 的当前版本已撤稿；Ramm 的单列→Green 核及跨单层壁延拓步骤仍有明确缺口。** 这不是对目标真假的判断，也不是穷尽世界文献的声明。

在本题 N 中，必须继续保留整个复壳核及实际源条件。以下各文献均没有证明任意合法严格嵌套原 CB 对的

\[
q_+[p]\notin \mathcal N_+\mathcal E_\Omega,
\qquad \mathcal E_\Omega=\ker(-\Delta_{\Omega,D}-k^2;\mathbb C),
\]

也没有从完整内部条件 \(\mathcal S_+\mathcal N_+v=p\) 推出所需普适矛盾。该接口来自项目研究评估，仍须 worker 按实际依赖验收。

## 已读原文的定理范围与机制

| 原始来源及读取版本 | 精确适用范围/结果 | 证明机制；对本题的限制 |
|---|---|---|
| [Ikehata 1912.05139v1](1912.05139.md)，正文 Final 2012，arXiv 2019；Theorem 1.2、Corollaries 1.1–1.3 | 二/三维有界 C² sound-soft 障碍、连通自身外域；闭包在已知连通开集 O 内；实 v∈C²(O)、v>0、Δv+k₀²v≤0；固定 d、0<k≤k₀。O 可无界。圆柱/板层版本以横截面第一谱阈值限制 k | u/v 的加权最大值/能量法。有界 O 上正 supersolution 存在恰对应 k²≤λ₁(O)，不能删除这项限制来处理任意共振壳 |
| [Stefanov–Uhlmann 2004](stefanov-uhlmann-2004.md)，作者原稿；Theorem 1、Proposition 1 | n≥2、C² 障碍、连通自身外域；所有候选在同一 O₋⊂Oⱼ⊂O₊ 中，Vol(O₊\O₋)<ωₙk⁻ⁿ；固定任意 k,d。三维为 4π/(3k³) | 差域上的非零 Dirichlet 本征函数与体积/Poincaré 下界矛盾。覆盖任意障碍附近的小扰动，不是全局任意差层 |
| [Kress 指定教程](kress-sapporo1.md)，现存 2006/2007 文件；Theorems 2.1–2.2 | 2.1：固定 k、无限多个不同入射方向。2.2：固定 k、全部入射方向。单波尺寸结果只在正文回顾 | 有限重数与无限多独立入射；或混合互易、两次 Rellich、点源趋壁。**第二次 Rellich 需要全方向数据**。正确差域必须包含隐藏流体 |
| [Genqian Liu 1610.03237](1610.03237.md)，当前 v8（2021-04-18）撤稿；审查旧 v7 Theorem 1.1 | 旧主张覆盖固定 k,d、C² sound-soft 的原目标 | 旧版 p.6、(3.3)→(3.4) 把实际复本征场强制取实。实基存在不等于物理复系数皆实；该主张不可引用 |
| [Ramm AML 2016](ramm-2016-aml.md)，期刊 PDF；Theorem 1、Lemma 4 | 主张固定 k,d、连通 C² 壁的一般唯一性 | pp.83–84 将全入射核提升当作单方向的特例；一条 y 方向的远点系数不满足 Rellich 的全角消失前提 |
| [Ramm 1604.01601v3 / GJMA 2018](1604.01601.md)；Theorems 1–3、Lemma 4、2018 Remark 2 | Theorem 3 专门主张嵌套排除，范围正中 N | (20) 的跨壁单层等式没有得到支持；2018 (31)–(34) 后把外侧 I⁻ 的解析延拓认作内侧同一积分 I⁺，遗漏实际法向跳跃。后续文本没有补上 N |
| [Hongyu Liu 2408.10132v2 / CAC 2024](2408.10132.md)；Theorems 2.1–2.3 | 2.1：**固定一对** sound-soft 障碍，随机 k 或 d 几乎处处可区分。2.3：基本形状的旋转平移先验类，并额外假定位置已知和基本形状可区分 | 谱离散性/重数和解析性。对固定对的零测异常集不能交换成预固定任意 p 下所有 CB 对唯一；2.3 的连续旋转族投影步骤另有未核实缺口 |
| [Liimatainen–Lin–Ola 2610.12206v1](2610.12206.md)，2026-10-08；Theorem 1.2、Remark 1.4 | 二维有界 C∞ 测量域；有限壁分量的内障碍、连通流体；实 C^{1,α} 势；0 非 Dirichlet 本征值。对每一配置对存在**依赖该对**的非零外壁数据 f | 几何相关调和权与 CGO 照明，Carleman 多项式上界对指数下界。不能把特选 f 换成预固定三维单位 p；恢复势还需全 DN map |
| [Xu–Zhang–Zhang 1709.07878v1](1709.07878.md)；Theorems 2.1–2.2、3.9 | 三维 C² sound-soft；固定 k，但需所有入射方向的单波和双波叠加模长。固定 d₀ 只是参考方向 | 完整远场算子的因子分解、酉性及谱相位尾部。可保留有限共振零空间；仍不能凭一个已知列获得全核、全谱或角导数 |

各条的详细假设、读取页段、缺口位置和 PDF/text 链接见对应笔记。它们是阅读范围，不是验收事实。三维这些论文通常用散射项 e^{ikr}A/r；项目 FF4 为 F=4πA。引用算子常数前必须转换，不能把文献远场算子 F 与项目远场函数 F 混同。

## N 值得考虑的技术，以及第一条缺少的桥

1. **相位秩与完整重本征空间。** Ikehata §1.1 对 Gintides 的回顾利用实际 u 与其共轭线性独立，从第一谱阈值推进到第二谱阈值。对 N，首先应准确表达实际壳场实虚部的独立性；这解释为何简单谱或恒定相位不能任意假定。仍缺：针对任意重数的实际复系数得到新限制；仅重证简单谱排除属于经典局部范围。Gintides 原论文尚未取得，若要承重应补原文并验收，不把此回顾算新发现。

2. **保留相位的加权能量。** Ikehata 的 ground-state transform 可作为构造新分离泛函的模板。第一障碍是权的正性、完整零壁上的非退化性和零阶项符号；一旦直接要求正 supersolution，便重新落回低谱/薄域范围。需要实际 p 特异的信息支付新权，而不能把待证条件藏进权的假设。

3. **保留共振核的因子分解。** Xu–Zhang–Zhang 的 sound-soft ℱ=-4πGS*G* 不以 S 可逆为起点，coercive+compact 结构控制全谱的尾部，是比“直接删除共振内核”更合适的研究工具。第一障碍：尾部符号/有限异常子空间不能自动排除固定 p 的实际源，且单列关系不是全算子相等。若用于全阶通量/前向原子路线，尚需同时建立合法函数空间、统一增长界和保相位连接；有限维系数本身不给这些性质。

4. **完整差域与弱界面工具。** Stefanov–Uhlmann 和 Kress 明确保留共同流体的隐藏分支。Liimatainen–Lin–Ola 的 collar 弱拼接及有限周长界面论证可作技术参考。此项主要防止漏壁、错误 H² 延拓和丢隐藏缺陷；本身没有新的 source-specific 矛盾。

5. **参数异常集作为定位工具。** 固定对的谱/解析异常集有助于说明“泛型成立”离“任意预固定 p”还差什么；不建议把随机选择 k,d 当作本轮目标替代，也不据此新开参数扫描。

以上是候选 transferable techniques，**没有在本轮执行证明 probe**。是否进入 worker 任务由 main 决定；只有准确命题经 worker/verifier 后才能作为前件。

## 不可跳过的数据量与壁源检查

- 一个观察角开集可通过解析性补全**观察**角，不产生入射角变化。
- 固定 d 的混合互易只给点源散射的一个观察方向。平移一条趋无穷射线也不产生全角 Green 核信息。
- 实基可选不允许改变物理复场的系数、相位或单位入射归一化。
- 实际外壁单层势在内外侧的零阶迹可连续；法向跳跃仍是 q。跨壁的函数延拓与“把同一势积分改在另一侧求值”是不同操作。
- 共振 first-kind 边界方程不替代整个 D₊ 内的源条件；在因子分解和投影中保留全部有限维核。
- 涉及交并域时 Rellich 只首先识别共同无界外域。没有任何此轮文献授权忽略隐藏有界流体、原完整壁或一般柄。

## 检索与留存边界

先用 pinned Pharos `gm_search` 检查已有记录，再用 `search_arxiv_theorems` 做三轮完整命题/机制检索：固定单平面波 smooth sound-soft 唯一性；正 supersolution/Dirichlet 谱限制；实虚部的共振独立性。服务有响应，但前两轮主要返回邻近问题；没有把弱匹配当成不存在文献的证据。

随后 web/arXiv/作者站检索了 eigenvalue、full resonant trace、fixed incident direction、phase rigidity、scattering operator、inside-outside duality、Ramm lifting lemma/勘误、Genqian Liu withdrawn、Schiffer almost surely、pair-dependent single measurement 等组合。语义检索的 1709.07878 theorem 编号不等于 PDF 编号，报告以实际 PDF 的 3.6/3.9 为准。

所有在表中作承重阅读的原文均存于 `literature/papers/`，每个 PDF 仅在本 helper 中做了一次 `pdftotext -layout`，后续读取缓存文本。Ikehata p.3 另做一次图像核对，确认闭包符号与共轭符号，未进行数学计算。Genqian Liu v8 没有正文 PDF，故保留当前撤稿 HTML，并将审查的 v7 明标为历史版本。下载来源清单见 [N_sources.tsv](../papers/N_sources.tsv)，字节校验见 [N_downloads.sha256](../papers/N_downloads.sha256)。共享目录已有其他 helper 的同文笔记时，本报告只使用这里明示的独立阅读，不覆盖其笔记。

本轮未取得 Colton–Sleeman 1983、Gintides 2005 原刊全文；相关精确更强常数未独立验收。inside-outside duality 搜索得到主要依赖全算子/多频的线索，未作完整新方向阅读；不能声称已排除该理论的全部可能用途。没有重做所有谱论书籍或新近论文全部技术细节，也没有声称不存在其他当前结果。

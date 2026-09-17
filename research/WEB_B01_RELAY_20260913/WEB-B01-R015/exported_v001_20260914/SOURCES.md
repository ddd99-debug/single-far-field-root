# R015 的来源、实际使用和证据边界

## 数学仓库固定输入

仓库 ddd99-debug/single-far-field-root。
HISTORICAL_MATHEMATICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead。
本批已读输出HEAD = 5742249cc68207599eb85ad013cfc9767283f42c。

历史路径前缀：research/SPRINT-10D-20260905/A01/independent_relay_001/。

- continuation_038/native_phase_024/A.md；blob 906c8fade76bb4a7934f6a63fffb38a39c1a23ff。全文已在原会话读取，本批按1–74、75–165再次取得；使用有限喷射外域证书、复杂系数椭圆估计、终端半阶增益及全径向传播，不将其C²参数表述改写成原文已证明复模数全纯。
- 同目录B.md；blob a2faf01f7a3070761c33b2f63f25716e03fb8a5f。复用此前完整同字节读取；使用真实Schwarz符号、Fredholm性和完整非线性通量还原。未新增全局符号结论。
- 同目录C2.md；blob ba2e40a8f4d57215ab15ae646ffa841091f156ff。最终修订完整证明先前已读，本批重读1–100及85–170覆盖后段。使用真实高几何/低加边估计、有限核/余核选择、尺度迭代与完备性。新的复参数统一域及解析有限图是R015推导，不是引文中的现成结论。
- continuation_039/native_phase_025/F.md；blob dcdc86a495a98a1dfc60fe5547e5c04a520ad546。基础全文所需部分先前已读；本批针对性读取1120–1340，核对N的固定实Q全纯性限制及R的实际归一化/加边公式。没有重新运行其数值证书，也未重新审计全历史。

固定链接示例：
https://github.com/ddd99-debug/single-far-field-root/blob/4bb6c4d5158b7ab438e3005011f223e639820ead/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_038/native_phase_024/C2.md

## 本会话原字节

R014/v001全文用于接续和区分紧的小椭圆剩余算子，非新主定理的Fredholm前提。
R013/v001用于此前已准确读取的Bierstone–Milman Theorem5.1的有限维proper解析一致化及物理提升；不重做该PDF分析。
R003/v002（特别§8.3）完整相减关系c=K d、K=I的校准；本批扩展到辅助基点的适用性依赖R004已经构造的笛卡尔实际图。
R004/v002（特别§1、§4–6）完整C²受控图、唯一简单相容根和实际小零图；本批不重算这些数值/证明，只使用原候选结论。INPUT记录字节绑定，完整文件及必要代码/raw保留在累积ZIP中，远端旧链仍部分缺失。

## 外部一手定位

J. Dölz and F. Henríquez, Parametric Shape Holomorphy of Boundary Integral Operators with Applications, SIAM Journal on Mathematical Analysis, DOI 10.1137/23M1576451；作者预印本arXiv:2305.19853。
出版方摘要/作者条目已检索，显示该工作研究复杂形变下边界积分算子及解的参数全纯性，并讨论声软Helmholtz散射。这只是先例定位，未读全文定理不作为本稿承重输入；特别没有从它导入临界匹配宽度、复Q规范化或尺度Newton结论。
https://epubs.siam.org/doi/10.1137/23M1576451
https://arxiv.org/abs/2305.19853

Banach值Cauchy公式、局部一致全纯极限及有限维解析隐函数定理是普通基础工具；新用范围及实际算子前件在正文展开。没有声称全球新颖性、没有将作者自审称为独立审查。

<a id="cr-20261221"></a>
## CR · 交缝 Robin、两相压力与实际下降的代价（2026-12-21）

**INCOMPLETE — OPEN，已暂停。** 完整 CB、一般 N、一般 X、镜像、半转 T、轴向 N₂ 均未判定。只有下列各自范围内的数学结论。没有终局全链验收或 Lean 形式化。

[阶段首页](research/cb3d-cr-20261221/README.md) · [物理拼合及未证公式](research/cb3d-cr-20261221/physical-gap.md) · [按依赖阅读](research/cb3d-cr-20261221/reading-guide.md) · [审核边界](research/cb3d-cr-20261221/audit.md) · [逐次回执](research/cb3d-cr-20261221/review-index.md) · [离线包](research/cb3d-cr-20261221/CB-CR-20261221.zip)

本轮从冻结的 MT 接续，固定任意预定频率和方向、系数一的唯一平面波。只在单条正交交缝、没有隐藏共同流体的镜像构造中，将外包络的实际压力与同一个连通差室匹配。不要把该构造的几何条件推广到一般 X。最值得复用的是下列几组结论。

1. [robin](research/cb3d-cr-20261221/review-robin/manuscript.md) 的 R1–R13 给出实际整面两相误差与全复远场相等的双向等价。在任意重共振仍可求解。真实曲边上十个和次分辨 $V^2$，故每个正误差都能用一次实埋面形变下降，重算后仍能继续。斜率下界直接积分不足以支付全部费用。
2. [edge](research/cb3d-cr-20261221/review-edge/manuscript.md) 的指定五阶处理推迟首个可能的对数至十阶。径向试验起图本身的实际系数未定。[outer](research/cb3d-cr-20261221/review-outer/manuscript.md) 在另一件有完整二重谱的非旋转实体上检出非零项，排除该外包络的所有光滑单室补全。
3. [unattained](research/cb3d-cr-20261221/review-unattained/manuscript.md) 的 FA、WC、FBX 最直接检验无限代价。对一个先固定的外包络，实际全阶无对数，完整二重本征压力对整缝全阶相合。对任意有限步数，Robin、全模态压力、真切面迹和全远场四个平方损失可同时精确减半，非对称体积保正。允许改起始室。局部两相零图的失败仍排除该外包络的一切合法单室零点。
4. [actual-string](research/cb3d-cr-20261221/review-actual-string/manuscript.md) 的 JA、KA 在同一件实际材料上同时取得真单体场两相和完整模态对的整圈全阶校准，保持任给有限点的模态压力导数及任意长有限四项减半。起值可随路径变。勿与 [joint](research/cb3d-cr-20261221/review-joint/manuscript.md) 的交集外场 $Y$ 混同。
5. [motion-02](research/cb3d-cr-20261221/review-motion-02/manuscript.md) 的首个路径缺口为 HF.21。在一件尚未排除的安全几何上，令 $\tau=\sqrt\Phi$，需每次都能在 HF.18 的带宽费用内使真实加权迹在可控像空间的投影范数至少为 $c\tau^{1+\beta}$，$\beta<1$。若成立，非线性余项和分层求和给出光滑极限，拼合即可成为 CB 反例。[price-02](research/cb3d-cr-20261221/review-price-02/manuscript.md) 排除了由两个压力投影直接控制总误差的普遍做法。
6. **仅作者稿**。[DB](research/cb3d-cr-20261221/author/cr-20261221/distortion.md) 对同一个 FBX 外包络的任意有限畸变预算给出四个正下界和有限反查。[AB](research/cb3d-cr-20261221/author/cr-20261221/annular-bending.md) 在另列的局部环带条件下给显式累计代价。两者均未获原生独审。

历史回执中 minimum 和 price 的原版已停用。RI5 需 [reentrant-03](research/cb3d-cr-20261221/review-reentrant-03/manuscript.md) 的实际增量投影。工作进程未绑定、额度中断及修订未复审的材料见[问题表](research/cb3d-cr-20261221/findings.md)。[复现说明](research/cb3d-cr-20261221/reproducibility.md)列出计算与原始材料。旧 MT 及更早章节的路径、范围和索引行均保留。

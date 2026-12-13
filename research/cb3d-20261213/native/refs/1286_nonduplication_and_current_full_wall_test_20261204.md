# 已对照的原证明与单平面波的剩余问题

2026 年 12 月 4 日。本记录对应三维声软 CB 原题。给定任意 \(k>0,d\in S^2\)，入射为系数一的 \(e^{ikd\cdot x}\)，测量完整复远场。候选实体的材料、完整光滑单侧边界和自身外域均须连通，允许一般拓扑和有界公共流体分量。

|归档原件|已经得到的结论|对本轮研究的影响|
|---|---|---|
|107–110，含原证明与反向核查|固定频率下填充差异腔室，已有单平面波返回的相位穿越结论。非端点谱的截面至少两次。|已核验的精确谱计数说明，严格嵌套的壳层已有双重狄利克雷共振时，这项检验自动通过。|
|C095，Git 原件 aad2488611d5e0b451474284eecbd49bc3db2687 及 J1 修正|中央两物体和同一组远处实心环面构成两个分离材料系统，在规定平面波下完整远场相同。|材料及完整边界的连通性仍是原题条件。visible-flux-capacitary-reconnection.md 已排除小容量细桥、光滑壁套扰动下的精确连通化，允许两侧的壁在各处改变。|
|D1，Git 原件 12a5fae575452f22b6d926bef642d09a4d33591e|两个不同求积域可给出同一外势，D1 用显式球面层计算出真实零边值条件的误差。|Kow–Larson–Salo–Shahgholian 的可穿透散射求积域需要选择介质对比度与入射条件。该构造没有给出两个原题声软壁。|
|C086 R4，Git 原件 7d91bc5a36100f3e72b5d7f0b346b6bb40a0f685|保持或交换两完整物体并把 \(d\) 送到另一方向的反射或中心反演，已给出缺陷腔室至少四维的下界。|没有把反演所得的额外角通道重新提出为新结果。|
|最近点、极值帽面与 conormal 一阶喷射原稿|nearest-points-of-enclosing-physical-zero-walls-contact-curvature-and-quadratic-jets.md 已给出最近点处的二阶消失。two-independent-polynomial-traces-at-collapsing-extreme-wall-caps.md 对另一侧约束了半定 Hessian 和两个多项式。|简单零、最近点和基本 Hessian 接触不能再作为新机制。|
|uniform-green-pole-separation-at-infinity.md，angular-frequency-discriminant.md|前者固定两个物体并允许极点方向和频率调整。后者在一个固定频率保留所有方向都存在外部二维公共零片的可能。|本轮检查整条真实外壁随方向变化时的积分恒等式，并另行检查仅用一次真实实验即可检验的二阶相位变分。|

15m 已保存四份逐字输入对应的独立正确回执，包括任意拓扑的严格包围者分类和光滑壁附近公共外域的容量估计。二次相位及运动外壁两份原稿的原生审核标识分别为 one-plane-translation-only-quadratic-phase-tangents-and-all-support-cap-signs-review-01 和 moving-entire-walls-angular-transport-and-point-source-support-caps-review-01。结论以各自绑定的原生回执为准。

对一个严格嵌套的候选对，仍须证明同一个系数一的旅行平面波及其出射散射场能否同时满足两个完整零壁条件。对相交的一对，还须保留未接触无穷远的公共流体分量。当前原题 OPEN，尚无全证明链核验或 Lean 形式化。

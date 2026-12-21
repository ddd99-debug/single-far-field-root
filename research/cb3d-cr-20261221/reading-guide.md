# CR 阅读路线

[阶段首页](README.md) · [公式与断点](physical-gap.md) · [版本索引](review-index.md) · [作者稿目录](author-index.md)

研究对象是一个给定平面波下完整复远场的唯一性。先读题面，再决定要核验的数学结论。各组合稿反复嵌入所用前件，局部字母可能重名。编号与文本一律随所在组合稿解读。本页把相关版本放在同一处，完整原始回执见各稿同目录的 verification.json 和 binding.json。

## 最短核查顺序

1. [题面](problem.md)、[指令](prompt.txt)、[已用冻结材料及行号](baseline.tsv)。MT 的两件材料在 [O1–O4](author/cr-flow-20261221/flow-mt-order.md) 分开反查。[angle](review-angle/manuscript.md) 补上全谱带投影和 A1–A4 的有界读数。MT 的 circle-03 实体保留 $|U_A|>1/2$ 的开面点，rooms-04 的三重谱实体在多出的角读数上保留 $|\xi|/\sqrt{1+\xi^2}$ 距离。二者均属于单室测试范围，分量和读数不能互换。
2. [robin](review-robin/manuscript.md) 从三域、混合逆、整面载荷开始，逐式读 R1–R13 和最后的真实步长。[glue](review-glue/manuscript.md) 处理物理迹与完整谱簇投影。R252 可交叉检验零点，R954、R965、R966 的分离壁计算没有被当作棱边定理。
3. [edge](review-edge/manuscript.md) 的 E、T、L 处理外域系数的提取、对数起阶及有先验的下界。[outer](review-outer/manuscript.md) 的 O6–O9 将首个可能障碍变为实际非零障碍。若只想检查算术，可直接看[五阶和十阶多项式](replay/edge-ten.txt)、[独立递推](replay/edge-check.txt)、[两极](replay/edge-poles.txt)和[十四阶](replay/outer-rim-fourteen.txt)。
4. [unattained](review-unattained/manuscript.md) 在 GitHub 打开 Raw 后搜索各节标题。先读 U1–U3 的两个分开的谱问题，U4–U12 的通道、孔径、全阶校准和实际物理极限。再读 FA1–FA2 和 FA7，回查 AF 的四个损失与真实非线性方程。最后按 WC1–WC4、FBX1–FBX3、B、M、N、LS、FT 顺序核验为何任意有限段都存在而零点仍不存在。FBX 的半径 12 参考端不要求额外的高指标选择。
5. [actual-string](review-actual-string/manuscript.md) 读 HA2 的共轭和实矩阵、JA1 的两个全阶恒等式、JB–JC 的投影与层选择、JD–JH 的实际修正和各阶保护，以及 KA 至末尾的额外点观测和四损失联立。KA 的正起值依赖要求，不能取同一间起始室的无限尾。压力射流是指定实框架的法导，最小二乘误差另对完整空间取最小。
6. [motion-02](review-motion-02/manuscript.md) 的 HR1、HR7 和 HF1–HF8 是回到题面的充分路线。先核对真实投影是什么，再看增量。只会解控制方程的像内部分还缺 HF.21。未给出这条路线上的真实成功起点。

## 费用和反查的互相制约

|读哪一稿|要核实什么|
|---|---|
|[coding](review-coding/manuscript.md) 和 [cost](review-cost/manuscript.md)|固定扩充阻抗可以读出更多迹分量，要求统一先验。不能跨不同阻抗直接加下降量。|
|[phase-step-02](review-phase-step-02/manuscript.md)、[exact-paired](review-exact-paired/manuscript.md)、[profile](review-profile/manuscript.md)|远离切面的高频扰动及真实非线性项。有限阶响应不等于对所有高频的一致逆。|
|[layer](review-layer/manuscript.md)|单室薄层可沿真实法图降到任意小值，但极限损失非对称性。|
|[detune-02](review-detune-02/manuscript.md) 和 [budget](review-budget/manuscript.md)|Z 或 U 的共振锚点缩放为 $a$。另择 $\Phi_*>0$ 起点后，任意有限次精确减半，物理迹和全远场损失严格下降。每层费用量级为 $a^2\sqrt\Phi$，允许离开重谱。BF 先定有限预算再定最终材料。|
|[resolution-02](review-resolution-02/manuscript.md)、[motion-02](review-motion-02/manuscript.md)|总费用要同时控制低阶安全量和每个固定高阶。带宽限制、真实通量与投影角度分别核验。|
|[reentrant-03](review-reentrant-03/manuscript.md)、[price-02](review-price-02/manuscript.md)、[joint](review-joint/manuscript.md)|先对实际增量作 RV 投影。辨认交集外场 $Y$、单体场 $U_A$、外包络场 $Z$。joint 里的两类射流不是 JA 的两类射流。|
|[inserted](review-inserted/manuscript.md)、[odd](review-odd/manuscript.md)、[gaussian](review-gaussian/manuscript.md)|移动正臂时重算外场与四幂阻抗。固定剖面下 $\Phi_{\rm new}\ge c t^2\eta^7$ 依赖剖面假设。变化剖面的对角序列能从 $\asymp t^2\eta^3$ 达到 $0<\Phi_{\rm new}=o(t^2\eta^7)$，不能取得统一的同级下界。|
|[block-pair](review-block-pair/manuscript.md) 和 [paid 的修订记录](author/cr-edge-20261221/edge-paid-repair.md)|移动两壁能调的增长前缀，与把全尾费用一同带到极限，是两项不同的检查。paid-02 无完整回执。|

## 由单个真外场反查所有埋壁

- [rotation](review-rotation/manuscript.md)、[parabola](review-parabola/manuscript.md)、[flat](review-flat/manuscript.md)、[quasi-02](review-quasi-02/manuscript.md)、[quasi-arm](review-quasi-arm/manuscript.md) 分别涉及旋转片、抛物线递推、平坦残差及近旋转先验。区分哪一臂有附加条件。
- [analytic-03](review-analytic-03/manuscript.md)、[roots-03](review-roots-03/manuscript.md)、[wide](review-wide/manuscript.md) 的核心是从真实延拓到公共零图再到穿缝解析。不要对任意光滑臂假设复延拓。两相同时零的要求比一张实零图强。
- [automatic](review-automatic/manuscript.md)、[transform](review-transform/manuscript.md)、[curves-02](review-curves-02/manuscript.md)、[critical](review-critical/manuscript.md) 考察采样点列、圈和变换。先核对变量、权、是否使用同一图盘以及有无额外最大值代价。
- [annular-02](review-annular-02/manuscript.md) 的 WC 假设需被实际外包络兑现，[unattained](review-unattained/manuscript.md) 中的 FBX 完成了这个衔接。组合稿中的 N 是延拓章节，与严格嵌套问题 N 无关。

## 最后没有收到原生确认的部分

[DB](author/cr-20261221/distortion.md) 的 DB2–5 用带面标签的闭室双 Lipschitz 极限和真实二次首项在一列放大尺度上恢复切半平面，DB6 对重新求解的外场用反射后的能量检验，DB7–8 给出有限检测及选参核对。[AB](author/cr-20261221/annular-bending.md) 的 AB1–4 只在固定环带修补传递跳跃，AB5 用能量与内球链给代价，AB6 用辐射通量和球 Hankel 尾把远场单独计价。它们没有改变 FBX 的已审文字。

[定义补页](author/cr-20261221/scope-repair.md)、[负二阶回返](author/cr-20261221/return-flux.md)、[非负能量](author/cr-20261221/positive-energy.md)、[六阶矩](author/cr-20261221/six-removed.md)、[作者补查](author/cr-20261221/late-checks.md) 保留了后期尝试与使用范围。不能用未绑定的工作文件给修订稿补签。另见[交缝分支](author/cr-edge-20261221/edge-moving-scope.md)、[外包络分支](author/cr-outer-20261221/outer-late-guide-zh.md)、[形变分支](author/cr-flow-20261221/flow-guide-zh.md)。分支文件早于最终清单，审核状态以[逐项输入回执](review-index.md)为准。

# 定理 1.1 的 Lean 证明进度

**定理 1.1 尚未在 Lean 中完整证明。** [原命题](../SFF/Geometry.lean) 要求对任意正波数和单位入射方向，构造两个不同的障碍物。每个障碍物都须在自己的外域满足 [Helmholtz 方程、零边界条件、辐射条件和远场展开](../SFF/Waves.lean)，且测得的复远场相同。

[论文与定义的文件摘要](binding.json) · [原始核验包](../../snapshots/SFF-Lean-20261228-1203Z.zip) · [SHA-256](../../snapshots/SFF-Lean-20261228-1203Z.sha256)

## 三维多环散射

* **环阵列本身已解。** [physical_rings](../SFF/RingScattering.lean) 证明单位波数、轴向平面波照射任意有限分离同轴实心环阵列时，散射解存在且远场唯一。此处尚未加入中央障碍物。证明覆盖 [矩阵积分算子紧性](../SFF/MatrixKernel.lean)、[外侧跳跃](../SFF/TorusJump.lean) 和 [辐射条件](../SFF/ArrayWave.lean)。通过可实现边界迹的对偶性证明存在性，未假定组合场积分方程可逆。
* [同一线性解算子](../SFF/StableResponse.lean) 对固定阵列的每个外域紧集有界。它可处理平面波、种子场、两项控制和 [轴上点源的任意阶源位置导数](SourceOrders.lean)，包括有限叠加和环面上一致逼近得到的连续边界数据。轴向导数的 [方程](JetEquation.lean)、[辐射和远场](AxialFields.lean) 均有证明。
* [load_decay](../SFF/LoadDecay.lean) 给出随阵列移远的统一估计。种子场加有界控制到达各环时至多为 `A/R`。[回波](../SFF/ActualReturn.lean) 目前只有 `M(R,z)·A/R` 的界，常数依赖阵列。尚未证明实际回波趋零、主照明逼近误差、移动阵列的连续性及复球内所需的正则性与界。[首项照明逼近](../illumination/BeamAssembly.lean) 不能代替这些结论。

## 非线性双壁

* 对 `L ≥ 30`、`u ∈ [0.08,0.09]`、`cost(v) ≤ 1/32`，[迭代](../SFF/ProjectedRoot.lean) 同时解出两面墙上各一个实投影，所有方向的位移误差均不超过 `2⁻ⁿ/4`。所得 [解析曲面](../SFF/GraphDevice.lean) 符合几何要求。[两个剩余函数](../SFF/FreeTrace.lean) 在零输入处有 [联合 Fréchet 导数](../SFF/ReducedDerivative.lean) 和 [一致二次余项](../SFF/ResidualTaylor.lean)。
* **一个能精确修正的方向。** 取只有零阶系数的输入 `v₀=(u+i/10)t`，其中 `t` 为充分小的实数。固定种子外向场时，投影迭代保持原半径，[剩余量](WallCorrection.lean) 却等于 `t j₀(s)`，在内壁对任意非零 `t` 都不为零。加入 [显式外向单极子](ResonantRepair.lean) 后，[两面墙的完整复边界条件](WallFamily.lean) 在该辅助入射场下同时成立。这个方向的壁面没有变形。
* [任意有限轴向修正](ArrayCorrections.lean) 与真实环阵列叠加后，在两套外域满足方程和辐射条件、具有同一个远场展开，并在环面上满足零边界条件。对上面的特殊修正，中央壁上的残量恰为实际照明与目标照明之差。仍须对一般小输入共同选出外向修正、壁面和控制，使 [两面中央壁的复边界值](../SFF/TwoObstacles.lean) 同时为零，并与同一阵列的实际回波相容。

## 如何复核

在仓库的 `formal/Scattering` 目录运行 `python3 -B checks/check_bundle.py` 可查验文件和已保存的记录。要重新验证证明，按[工程说明](../README.md) 准备锁定版本的 Lean 和 mathlib，在同一目录运行以下命令。

~~~sh
lake build SFF
lake env lean Audit.lean
lake env leanchecker -v SFF
lake env leanchecker -v --fresh SFF
lake env lean checks/ReleaseCheck.lean
python3 -B illumination/replay.py
python3 -B checks/replay_combined.py
~~~

主工程 288 个模块、4,995 个声明已通过 [独立构建](independent.log)、[公理检查](axioms.log)、[内核重放](kernel.log) 和 [从头重放](Fresh.log)。另有 5 个照明模块和 9 个轴向源与双壁模块。合并后检查了 5,140 个声明，包含自动生成的声明，只允许 `propext`、`Classical.choice`、`Quot.sound`。

最后三条命令会在完整定理测试处以 `OPEN` 非零退出，分别对应 [主工程](release-check.log)、[加入照明](illumination.log) 与 [全部模块](combined.log)。[检查程序](InspectCombined.lean) 将 `MainStatement` 与独立展开的命题作定义等价核对，并以已证明的环域延拓为阳性对照。[三个已有入口](closed-goal.txt) 仍需额外数学输入。

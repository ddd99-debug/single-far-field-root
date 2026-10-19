# R009 A002 — CHECKPOINT

**等级 D，AUTHOR_RESEARCH；没有排除实际 collar，没有 I/S/T 晋级。** 同一 activation CB2D-R009-20261019T044601Z-54288054，未重置 T0/HARD_END。本次返回只结束 A 的第二子回合。

完整证明在 PERSONAL_DERIVATION_002.md。本次全文读取冻结 R009 MAIN001_v2、B001，并补读外壁解析/原 S 的准确旧正文；指定冻结 hash 均匹配。旧同上下文材料按原读取范围、相同 hash 复用。未使用 C 的增长路线。

实际完成两个不同构造：

1. **原 S 上的 Cauchy 路径积分。** 用完整 p/E/Ec/log 源导数 a=U_z，沿从原外壁到实际 collar 的合法 alpha 构造 H_alpha=int_alpha J_X a dz。它确为整个物理 Helmholtz 解；原外壁返回值精确是 i B_+/2，含完整 q_+。两壁迹仍被原齐次 annihilator 消去，故不能绕过 MAIN 的迹距离障碍。已定位并停止这条恒等接口。
2. **真实环域上的反射分离函数。** 用原外壁 Schwarz 反射 r_+ 和原散射场构造 V=chi[-s(r_+(x))]，精确满足内壁 0、外壁 p。反射点位于共同真实外域，两套完整实际密度均合法表示它。其全部强迫为

   \[
   LV=\chi k^2(1-|\sigma_+'|^2)V_0
        +2\nabla\chi\cdot\nabla V_0+(\Delta\chi)V_0.
   \]

   近外壁曲率项首项是 4k² c r p；完整原共振投影为 int_A(LV)bar(U)=conjugate(F(d))≠0。薄管极限中，二阶截断项恰补回这个值，且 delta³||LV||²→|Gamma_+|int|psi''|²>0。保持双壁零迹的校正不能消除此投影。

进一步实际代入完整非局部 Cauchy 公式，构造了沿同一 S 运输的齐次修正 h。它在 mixed 点的准确迹是 p(b,phi(b))≠0；物理内壁点 (b,bar b) 不在这个已付图邻域。需要的 phi^{-1}(bar b) 路径及 h 的物理全环域继续尚未构造。即使另付继续，其内壁迹 g_- 必须满足 int_Gamma- g_- bar(q_-)=-conjugate(F(d))，不能自动置零。

这不是重做 001 的 Phi/割线预算，也不把新的局部公式计为源排除进展。两相、实际端点 i f/(2 tau)、原整数/切口和全部共振核均保留。没有将外源材料内零支替代真实环域 U。

**唯一第一开放箭头：**原固定单位平面、两张完整实际壁源及外壁芽到 collar 的同一 S 关联，给出超出这些自动 Cauchy/迹/强迫预算的不相容，排除实际有限层 Delta 非零 mixed collar。

下一项若沿本路线继续，应计算 (4.4) 的固定平面 Cauchy 反射在真实内壁对角线的实际值与继续缺陷，先支付 phi^{-1}(bar b) 的合法路径；若只回到 (4.8) 的非零内壁配对，停止。不能再默认齐次分离函数存在或扩写更多整个测试。

M、一般 N2、原题均未证明；X2 未覆盖。R005 C、R008 原 mu 条件正下界及 finite-base/P_hist 准确范围保持。未调用子 agent、模型、验证器或 native memory；001 文件保持不动。本次精确有理代数检查 6 项通过，仅为局部系数和截断补偿复核，不是数学认证；首次脚本元数据布尔语法失败已保留，修订另存 v2。

此前 memory_init/search 的自动审批拒绝未重试、未换通道或模型。新文件不是 native memory 成功记录，无 Rethlas/Lean 认证。

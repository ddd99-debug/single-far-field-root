# CB2D-R008 / A / current checkpoint 002

Terminal verdict: CHECKPOINT.

**当前数学入口为本文件及 STATE_DELTA_002.json。001 原件保留；其“全部加权缺陷仅在无穷远”和 Green 高度推论已撤回为未建立。** 自查发现的首个越界是把“混合端趋近角点”的序列套入旧 C 对“实际好角点到达”的范围，详见 [002 修订](A002_GLOBAL_DEFECT_CORRECTION.md) 的 GAP-001。

本子回合已实际完成原 disk 比较、全源高层数极限攻击及不同的物理双壁源测试。以下均为新作者级推导，没有独立验收。

## 当前有效成果

1. **正规 Delta!=0 领圈强制正原 mu 质量。** 在原 S 上零延拓局部次调和测试，再在原 disk 上比较，得到显式下界 dnu_C>=c_a k_h(t)dt>0。这严格保留人工割线与原返回。若要排除该类质量，必须排除领圈的存在；局部继续不能直接删质量。完整证明：[原 disk 比较](A001_ORIGINAL_DISK_COMPARISON.md)。

2. **保留层数的矩与新源极限约束。** 在 x=Re(R_b-2log rho) 无界时仍证明

       int f_t(y) exp(-m A_b) F_b dmu ->0,
       f_t(y)=t y^2/(t^2+y^2), m>=1,

   其中 F 是原 S 上任意有界全纯测试。矩是对全部原 mu 的结论，不能擅自条件化为 Delta!=0 子测度的矩。

   对高层数实际混合端可能趋近的有限正规角点 b，新证明强制

       lambda_H=-H_z tau(s)/(H_w bar tau(u)) >0 real,

   并强制 H# 与 H 共享该局部整函数零支，以及完整源残差

       V#(b)-(H#_w(b)/H_w(b))V(b)=0.

   全部 E/Ec/J/log 及原平面波仍在 V,V# 中。正号对应可缩窄的真实流体带 0<r<h_n(s)，其首阶宽度系数已用原 u0/H_w 写明。修订后的加权缺陷支持只缩到“坐标无穷远 + 满足这些条件的角点极限集”，没有证明该集有限或被排除。完整证明：[002 修订](A002_GLOBAL_DEFECT_CORRECTION.md)，其无界 x 估计引用 [001 全局稿第 3 节](A001_GLOBAL_DEFECT_AND_SOURCE_INFINITY.md)。

3. **原双相源正定矩阵及不可删除的体余项。** q 与 bar q 在任意开源弧上线性独立；原 disk 下界给局部原 mu 源矩阵的严格正下界。若测试内壁迹为 psi overline(q_c)、外壁迹为零，则

       int_Aphys u_c (Delta+k^2)T_c =int_Gamma- psi|q_c|^2>0,

   并有明确的 L2 体余项下界。故该测试不可能齐次；ph 仍带 4 eta p h' 强迫与完整外壁项。外壁内部零源支不等于内障碍真实环域场。完整证明：[双壁源测试](A001_TWO_WALL_SOURCE_TEST.md)。

## 失败公式与四层状态

保留的首个越界公式为 001 全局稿 (6.1)：support(lambda) subset Iinf union Ecrit。旧 C 没有支付混合端向正规相反侧切触角点的聚集，002 已补出精确剩余集。另两条实际失败机制为“继续 => 原领圈零质量”和“带正局部源迹且外壁零迹的齐次测试”；分别由原 mu 下界和正 Green 配对阻断。

| 层 | 当前增量 | 状态 |
|---|---|---|
| M | Delta!=0 原 mu 领圈下界；全原 mu 加权矩；混合端高层数角点极限的实际源约束 | UNPROVED；没有任何完整混合类排除 |
| N2 | 条件于原严格嵌套对的源正定性、完整共振核和强迫约束 | UNPROVED；不冒充一般 N2 |
| X2 | 未建立非嵌套合流；隐藏流体全部保留 | UNPROVED |
| 原题 | 原固定 k,d、单位入射、两相、所有原壁及量词不变 | UNPROVED；无整题 blueprint |

**唯一首个开放箭头：完整原双壁源条件，保留返回、割线、层数、受约束的角点极限、无穷远、其他到达类及真实体余项，推出正规 Delta!=0 实际领圈不存在（等价于该正规类在原 mu 下零质量）。** 此箭头之后仍有 Delta=0 等剩余类，不等于完整 M。

## 交付与审查边界

完整读入：任务/绑定/时钟；原问题；R007 REPORT、PROOF_INVENTORY、REVIEW_SCOPE；B002 与对应实际 R1 首报；MAIN005；以及三条新推导实际承重的指定旧原件。READ_LEDGER_001.json 逐项记录实际路径、hash、读入范围和截断补读。旧 C 的十九项包没有被声称在本轮重新全链验收；其同源、同 S、原 mu 和原审查范围不变。MAIN005 jet 递推仍为作者级，未作为新结论前提。

原件和错误版本均不覆盖。当前依赖图为 DEPENDENCY_GRAPH_002.mmd，旧 DEPENDENCY_GRAPH.mmd 仅记录被纠正的 001。作者自查订正在 SELF_CHECK_002.md；append-only memory 保存了初稿结论、首缺口与纠正记录。字节核验见 INTEGRITY_001.json 和 CHECKSUMS.sha256，不代表数学验收。

RH_MODE=RETHLAS_ONLY；角色 A 作者；requested gpt-6-astra/ultra；独立后端身份 UNKNOWN。未启动新模型/子agent/verifier/Goal，未改 Git、服务、配置、权限、账号或 control，未读工作区外文件。未提交整题验证；没有新拒绝重试。未触碰 8092、旧定时任务、三维散射或 Pharos。公共检索仅一般数学，无私有全文；未引入未读外部论文定理。

统一 T0=2026-10-19T01:20:24.343136Z，HARD_END=2026-10-19T07:20:24.343136Z。本次返回仅为 A 的真实数学检查点，不结束 R008。

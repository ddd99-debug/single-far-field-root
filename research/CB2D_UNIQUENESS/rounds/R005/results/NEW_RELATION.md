# R005 最强新增关系：完整角点分支排除 C

准确结论：假设原固定 k,d、系数为一的 p 下存在严格嵌套同远场光滑 Jordan 对，则其同一实际正规化 S、规范 R 与原角向概率 mu 必有 **mu(Mixed)>0**。这是 C 的完整定性排除；不是 M，也不是一般 N2。

数学状态：PROVED（准确限定的非形式化证明）。证据等级：AUDIT_FINDING_ONLY；两名新非作者各自重建完整链。未运行整题 Rethlas 验证或 Lean。

令 A=R-2log(rho)，xi=exp(-A_b)，f_t(y)=t y²/(t²+y²)。在 corner-only 假设下，新关系是

    lim_(t→∞) ∫ f_t(Im A_b) xi^m dmu = 0，m=1,2,...，

与原 R003 的复用关系

    lim_(t→∞) ∫ f_t(Im A_b) dmu = D=2g(z0)>0。

几何方面，新证明给出：实际 good corners 的 |N_j|→∞、b_j→b 必有

    H(b)=H#(b)=0，H_z(b)H_w(b)=0。

若两个特征导数均非零，实际负切向比使同一固定 C2 源图中的扰动零图拥有公共真实流体条带；沿该条带继续两相和同一实际分支，在环境紧集上得到无界 R，违反正规化的局部有限性与 properness。余下整个解析临界集不能有曲线分支：Helmholtz 最低次项迫使它为特征线，# 反射又给两条相交零轴，Taylor 递推迫使 H 恒零。故紧源环面上的高层聚点仅有有限集合 E。

xi 在 E 上只有有限个非零值 xi_j。取 P(X)=∏(1-X/xi_j)，则 P(0)=1，而正测度 f_t dmu 集中于 E，故 ∫f_t P(xi)dmu→0。上述矩关系却给同一极限 D>0，矛盾。未假设 N 可积、全局有限层、proper 坐标投影、光滑壁解析或所有共同源分量为直线。

完整证明 [PROOF.md](PROOF.md) 是冻结 v2 的逐字节副本，SHA256 `b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb`。其开头“AUTHOR_RESEARCH at freeze”是冻结时状态；之后准确审查决定在 [ROOT_ADJUDICATION.md](reviews/corner_scope/ROOT_ADJUDICATION.md)，不改冻结原文。

主控新增的 M 计算另见 math/M_PLANE_ANNIHILATED_CURRENT_007.md、M_FULL_REFLECTION_DEFECT_009.md、M_LOCAL_HARDY_GLOBAL_TRANSFER_010.md；均保持 AUTHOR_RESEARCH。它们没有支付 mu(Mixed)=0，不作为 C 的承重依赖。

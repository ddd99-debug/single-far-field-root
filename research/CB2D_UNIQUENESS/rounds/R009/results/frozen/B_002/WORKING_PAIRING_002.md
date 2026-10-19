# B 第二子回合实际计算记录

同一 R009 activation；不重置时钟。2026-10-19，作者研究 D；本文件是逐步保存的计算，不是 native memory 或独立审查。

已全文读本次冻结 A_001/PERSONAL_DERIVATION_001.md 与 MAIN_001/PERSONAL_DERIVATION_001_v2.md。A/MAIN 冻结清单共 33 项逐一匹配；自己的 READ_LEDGER_001 中 35 项重新哈希全相同。旧读取复用不记为本次新读。

第一项实际计算：对 s,t 属于同一原 S，沿原 alpha 和合法 beta 到 sigma(t)。内壁规范源 log 满足 ell_sigma(t)=conj(ell_t)，故出射核的反射共轭是入射核。保持出射符号会多 i J/2，不能省掉。两处完整内源零式相乘，仅给 p(s)conj(p(t)) 的秩一核。它不是同一源变量上核乘积的积分。

第二项实际计算：在真实物理环域上，取 K=Phi_+(s;a)，H=Phi_-(sigma(t);a)，W=KH。两核分片齐次，而 L_k W=2 grad K dot grad H-k^2 KH。对 u=U 或 bar U，两张真实壁给

    Lambda_u(W) = integral u L_k W + J_u(W) - E_u(W),

其中 Lambda=integral_inner q_u W - integral_outer q_u W，J 是所有割线的完整跳跃 Cauchy 配对，E 是删除小圆的外法向端点项。

切口变量跳跃 a=[K], b=[H] 时，[KH]={K}b+{H}a。源参考变换为 Kcut=Kref-i m_X J_X/2、Hcut=Href+i m_Y conj(J_Y)/2，故乘积多两个线性交叉项和 +m_X m_Y J_X conj(J_Y)/4。最后一项不能以单核周期公式删除。

一般不同的四个特征端点：K 的一个内端点给 E=u(e)H(e)/2，H 的一个内端点给 E=u(e)K(e)/2。真实物理壁上的端点因 u=0 消失。共端点不能把这些有限值公式硬套到奇异值。

合法 Hermitian 情形 t=s，在一个分离的内部特征端点，令 c=1/(4pi)、K=-c(log r+i eta theta)+h+O(r log r)，theta in (0,2pi)，eta=+/-1。则 W=|K|^2，三个截断项的发散分别为

    Volume_e = -8pi c^2 u(e) log epsilon + O(1),
    Jump_e   = +4pi c^2 u(e) log epsilon + O(1),
    End_e    = -4pi c^2 u(e) log epsilon + O(1).

Volume+Jump-End 的系数为 0。特别不能仅保留正的梯度体积分，也不能只用体项与端点项两者作抵消。壁上的特征端点因 u=O(r)，三项不发生这一加权对数发散。

待完整稿逐项展开：两点 Wronskian；两个真实相位；所有源弧与 n 的反射；上述乘积试验代入 A 的分离预算；对 MAIN 的强迫 Gram 明确仍缺哪一个非齐次迹信息。不是再做 A 的单 Phi 代入，不扩展 T 的次数。

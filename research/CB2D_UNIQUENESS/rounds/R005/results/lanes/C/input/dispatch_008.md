C 已全文独立检算 main M009 与 A007，并做完一个新的测度转移计算；均为 AUTHOR_RESEARCH。

1. 我在收到 M009 前已独立写出 C/CURVED_OVAL_REFLECTION_REMAINDER_012.md：U(z,w)=−∫_z^{ψ(w)} B(a)J((z−a)(w−φ(a)))da，其中 B=U_z(a,φ(a)) 保留原 λp+C_q/(4π)+R_q。两次移动端点直接验证 PDE 和 Cauchy 数据，给出完整反射差核。其首项 U(z,φ(z+h))+U(z+h,φ(z))=−k²Bφ''h⁴/48+O(h⁵)，与 M009 的 Volterra 方程逐项一致；M009 符号和局部作用域未见错误。

2. C/HARDY_REFLECTION_TRANSFER_013.md 重算 A007，H² 吸收成立。另有可直接用的增强：Re Q>1 给 Re(Q^ε)≥cos(επ/2)|Q|^ε，取均值后得到 log(1+|R_b|)、log(1+|N|) 属于每个有限 L^p，全球原 disk 也成立。故局部行动权 log W 属于 L⁴(mu_j)；若原 mu 在共享到达集合上为 κ_j mu_j，则 ∫log W dmu≤||κ_j||_{4/3}||log W||_4。全局还欠这些量的可求和比较，不能只辨认测度。

3. 为实际挑战该转移，我计算了 C/EXPLICIT_HARDY_MEASURE_TRANSFER_TEST_014.md：H=(1+ζ)/(1−ζ)，z=e^H，w=i(H+1)²，R=H+iπ/2+2Log(H+1)。每个 |z|<e^L 的完整参数子域是竖条带，且全域 |Re w|≤2(L+1)√|w|，因此 w 在该局部 disk 为 H²。以 L=2、同一基点 H=1 比较，原测度 dy/[π(1+y²)]，局部左边测度 dy/[4cosh(πy/2)]；后者所有多项式矩有限，前者 ∫√|w|=∞，密度比不属任何 L^q(q>1)。右边人工出口占局部概率一半，不能删。该模型明确违反完整 actual source 全域增长和原子平衡，也没有物理 fixed oval；它仅否定“局部 H² 已自动付清原 mu 转移”的箭头，不是实际源或物理反例。

4. 我还把反射与 C010 周期真正代入 Green 公式：V=−U∘R_φ、δ=U−V、J_φ=ψ'(w)φ'(z)，则 (Δ+k²)δ=k²(J_φ−1)V，∮∂C α(δ,p^{-1})=ik²∫_C p^{-1}(J_φ−1)V dA。局部必须保留 crosscuts；即使条件性延至整环域，体积分也没有符号。H² 只能付积分合法性，不能令该项消失，紧致 cycle 本来就没有 Fubini 困难。

C012–014 完整正文已追加真实 native memory。当前所要求的 jump、annihilator-period、完整反射、Hardy 吸收、测度比较都已具体算完；没有得到新 M 排除。可执行的下一输入已精确化为实际 S 的调和测度密度/入口常数计算，或保持所有 crosscuts/turns 的反射全局延拓；仅引用现有三个公式不能支付它们。旧 C001–007 与旧结项字节保留，未读 C 审查报告，继续原任务而未自行停止。

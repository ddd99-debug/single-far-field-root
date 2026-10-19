# C 第二阶段关键式（一页）

**CHECKPOINT / D；T=S=I=0，新实际排除类 0。** RH_MODE=RETHLAS_ONLY；同一 problem、activation、T0/HARD_END；仅新增 002，001 不动。

反证设定中的真实 \(A=D_+\setminus\overline{D_-}\) 保留完整实 Dirichlet 核基 \(\phi_l\)。取真实材料法向迹 \(\alpha_l=\partial_{\nu_-}\phi_l\)、\(\beta_l=\partial_{\nu_+}\phi_l\)，完整源恒等式为
\[
\widetilde\phi_l=S_+\beta_l-S_-\alpha_l.
\]
本阶段实算完整内材料源值与共振核的兼容性，不重复 involution 或双壁通量预算。

**首个不相容检验的实际结果：总是相容。** 定义
\[
H_{lm}=\int_{\Gamma_+}\beta_lS_+\beta_m,
\qquad b_l=\int_{\Gamma_+}\beta_l p=-F_l(-d),\qquad H=K+iB.
\]
两壁全部四种源配对给出同一 \(H\)，两壁原平面右端给出同一 \(b\)。完整核计算得到
\[
B_{lm}=\frac1{8\pi}\int\bar F_lF_m,\quad
\ker H=\ker B=:N,\quad b\perp N,\quad
c=c_0+\eta,\quad c_0=(H|_{N^\perp})^{-1}b,\quad\eta\in N.
\]
\(N\) 正是能延入原 \(D_+\)、并在原内壁为零的材料共振部分，未删除。投影解还自动满足 \(\Im F_{c_0}(d)=\|F_{c_0}\|^2/(8\pi)\)，故正辐射与光学式也未给矛盾。

**完整点态债务已保留并证明等价：**
\[
r_\pm=(p-S_+\beta_{c_0})|_{\Gamma_\pm},\qquad
\exists c:\ S_+\beta_c=p\text{ 于 }D_+
\iff r_+=r_-=0.
\]
若两残余为零，\(w=p-S_+\beta_{c_0}\) 本身给出唯一 \(\eta\in N\) 的补全；不是非共振求逆。所有本征迹测试仅给 \(\int\beta_l r_+=\int\alpha_l r_-=0\)。

**所有圆模态与实核内值均实际展开。** 外圆的每个原源模态为
\[
[(\partial_r-\Lambda_{\rm out})X_c]_n
=\frac{-2i\,e^{ikd\cdot o}i^ne^{-in\alpha}}{\pi R H_n^{(1)}(kR)}\ne0,
\quad X_c=p-S_-\alpha_c.
\]
它对每个 \(c\) 自动成立；环域内仍有 \(X_c=\phi_c+p-S_+\beta_c\) 的 Cauchy 缺项。对原 \(a\in D_-\)，全文 (24)-(27) 保留完整 Hankel 内展开系数
\(T^a_{nl}=\frac i4\int_{\Gamma_+}H_n^{(1)}(k|y-a|)e^{-in\arg(y-a)}\beta_l\)，原条件是全部 \(T_n^a(c)=e^{ikd\cdot a}i^ne^{-in\alpha}\)。有限个系数只确定核补全，不能取代其余无限条件。

**去留与唯一首个开放箭头：** 本次矩阵兼容性攻击停在上述精确等价与残余；没有证出任一剩余系数必非零。下一条仍需原壁/原源的新限制：对每个原严格嵌套配置证明 \(r_+,r_-\) 不能同时为零。有限维、q 光滑、额外圆模态都不能支付它。M、一般 N2、完整 X2、原题仍 OPEN；不升级 I，不重开默认反射路线。

# 固定源切点勘误 v001

日期：2026-10-18。本次首次作者回应；AUTHOR_RESPONSE_NOT_RECHECKED。

绑定的原整合稿 POSTHOC_INTEGRATION.md：
SHA256 f92b62c97f3a8217646e70dd252850b5409c1878fb19472adac62e6fe63479ca。
绑定的冻结 FIRST_REPORT.md：
SHA256 901071163b02253b5666de031ef20f98004bf225ee715ad9ea7d93dbc4b237e9。
本文件不覆盖任何旧稿。它替换原整合稿 §6.2 第427–435行、式 (6.5) 及紧随其后的端点说明；§6.2 其他有限图原函数迹结论按冻结审查范围保留。

## 1. 接受错误及准确依赖

接受首报 §3：原稿把 N2b/B002 的固定上限写成 T(t)，却保留旧 U^ie，且未给出上端点项或参考场变换。这不是已说明的无害记号。若上限真的随 t 变化，该式一般不成立；原稿“移动端点……全部保留”的措辞也不成立。

本勘误只恢复固定切点，不发展移动切点定理。直接根据本次重新全文读取的 R002 N2b CHARACTERISTIC_BOUNDARY_JUMPS_001.md §2–5，尤其 (4)、(6)、(13)–(14)、(17)、(21)–(22)，以及 R006 B002 §4 (9)。二者 hash 分别为：

- N2b：f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3；
- B002：eea1559ad07a7b88bac49d900297897a7131b33a3be8672a6b862eccbd7f4fe7。

审查者关于移动切点的解释与下面的作者重建均不因此获得新的独立复查。

## 2. 固定图、完整两相和实际层

固定原内材料源 q、原单位平面波 p 和同一实际归一化 S。取正向单位速源参数 γ，周长 P=T₀，γ(0)=γ(P)=a_*。当前源弧不含切点 a_*，上限 P 在这个图中恒定。令 b=γ(t)，τ=γ′(t)，且混合图 w=φ(z) 的另一坐标留在 G* 内。该坐标不是第二个源参数端点。

对 f=q 和 f=bar(q) 分别记

\[
J_s(z,w)=J((z-\gamma(s))(w-\overline{\gamma(s)})),\quad
A_f(t;z,w)=\int_t^P J_s(z,w)f(s)\,ds,
\]
\[
B_f(z,w)=\int_0^P J_s(z,w)f(s)\,ds,\qquad H_f=-B_f.
\tag{E1}
\]

这里 J(t)=Σ_{j≥0}(-k²t/4)^j/(j!)²。与该切点兼容的零号混合参考场是 N2b 的完整源积分

\[
V_{f,0}^{ie}(z,w)=p_f(z,w)-\int_0^P E_f(t_s)f(s)\,ds
+\frac1{4\pi}\int_0^P J_s(z,w)
[\ell_z^i(s;z)+\ell_w^e(s;w)]f(s)\,ds.
\tag{E2}
\]

其中 (p_q,E_q)=(p,E)，(p_bar(q),E_bar(q))=(p^{-1},E^c)，两相使用同一源对数选择。E 是 N2b §1 给出的完整正则整函数，E^c(t)=overline(E(bar(t)))；二者均未删去。V^ie 是其合法 D×G* 单侧迹及原源积分，不被称为穿过任意光滑壁的外场解析延拓。

选定与此参考相容的 ee 对数图。正 deck 增量约定为源总对数增加 2πi，所以原场增加

\[
\Pi_f=\frac i2 B_f=-\frac i2 H_f.
\tag{E3}
\]

实际 S 的规范 R 与参考提升相差 2πin；n 在这个连通局部图中是实际既定整数，两相共同使用它，不可为满足零式而重选。参考 ee 场与其对应的 V^ie 由 N2b 匹配初始对数。定义

这里 n 是相对参考提升的对数 deck 标签，不是 B002 闭物理循环的坐标绕数 m；物理 Jordan 闭合不能将二者等同。下面的定义在同一实际源和提升上使用。

\[
V_{f,n}^{ie}=V_{f,0}^{ie}+\frac{in}{2}B_f.
\]

N2b 的固定切点跳跃于是逐相给出

\[
U_f^{ee,\mathrm{actual}}(b,w)
=V_{f,0}^{ie}(b,w)-\frac i2 A_f(t;b,w)+\frac{in}{2}B_f(b,w)
=V_{f,n}^{ie}(b,w)-\frac i2 A_f(t;b,w).
\tag{E4}
\]

对于 f=q，U_f=U；对于 f=bar(q)，U_f=U#。这是原两相，不是额外照明，也不是两个自由密度。

## 3. 固定切点微分及替换 (6.5)

先固定 w 求源迹的切向导数，最后才代入 w=φ(b)。由于 J_t(b,w)=J(0)=1，

\[
\frac d{dt}A_f(t;\gamma(t),w)
=-f(t)+\tau\int_t^P\partial_zJ_s(b,w)f(s)\,ds.
\tag{E5}
\]

当前图中 n 常数，且各参考场有 N2b 的完整光滑单侧导数迹。因此 (E4) 给出

\[
(U_f^{ee,\mathrm{actual}})_z
=(V_{f,n}^{ie})_z+\frac{i f(t)}{2\tau}
-\frac i2\int_t^P\partial_zJ_s(b,w)f(s)\,ds.
\tag{E6}
\]

同一实际公共零图上 d(U_f|S)=0，故
ω_f=−i[(U_f)_z dz−(U_f)_w dw]=−2i(U_f)_z dz。
据此，原 (6.5) 的准确替代为以下两式，所有量均在 (b(t),φ(b(t))) 取值：

\[
\boxed{q_{\mathrm{mix}}(t)=q(t)
-\tau\int_t^{T_0}\partial_zJ_s\,q(s)\,ds
-2i\tau(V_{q,n}^{ie})_z, \quad T_0=P\text{ 固定};}
\tag{6.5a-fixed}
\]
\[
\boxed{q_{\mathrm{mix}}^\#(t)=\overline{q(t)}
-\tau\int_t^{T_0}\partial_zJ_s\,\overline{q(s)}\,ds
-2i\tau(V_{\bar q,n}^{ie})_z.}
\tag{6.5b-fixed}
\]

即 ω=q_mix dt、ω#=q_mix# dt。两式的同一整数并未隐藏消失：若采用零号参考场，各式末项展开为

\[
-2i\tau(V_{f,n}^{ie})_z
=-2i\tau(V_{f,0}^{ie})_z+n\tau\,\partial_z B_f.
\tag{E7}
\]

下端点贡献是正的 f(t)。全部弧积分、完整 V^ie（包括 p_f、E_f、源对数）和整数项都保留。q_mix# 在非物理混合点不被替换为 q_mix 的共轭；没有模平方配对。

这里没有遗漏 φ′ 项：式 (E5)–(E6) 求的是固定 w 的 U_z 迹。若先沿整个图作全导数，会同时出现 φ′U_w 及弧积分的 w 导数；由 d(U_f|S)=0 恢复上述 conormal 形式，不能单独删除那些项。

## 4. 重叠固定切点图表示同一个实际提升

在重叠源弧选共同的展开参数 t，两图各有固定上限 c_a、c_b。令

\[
C_{f,ab}(z,w)=\int_{c_a}^{c_b}J_s(z,w)f(s)\,ds,\qquad
A_{f,b}=A_{f,a}+C_{f,ab}.
\tag{E8}
\]

切点本身改变源弧分割，但不改变实际 U 或规范 R。若两参考 ee 提升相差正 deck 整数 ℓ_ab，则它们的完整 ie 参考场满足

\[
V_{f,b,0}^{ie}=V_{f,a,0}^{ie}
+\frac i2 C_{f,ab}+\frac{i\ell_{ab}}2 B_f,
\qquad n_b=n_a-\ell_{ab}.
\tag{E9}
\]

这是由 (E4) 的两种源弧分割直接相减得到的兼容条件；它也可从 N2b 的初始源对数匹配和 2πi 源绕行逐项得到。在每个连通重叠片，ℓ_ab 固定，两相相同。于是

\[
V_{f,b,n_b}^{ie}-\frac i2A_{f,b}
=V_{f,a,n_a}^{ie}-\frac i2A_{f,a}.
\tag{E10}
\]

导数式同样兼容：新弧带来 −τ(C_f,ab)_z，新参考场带来
−2iτ(i/2)(C_f,ab)_z=+τ(C_f,ab)_z，恰好相消。因此两式 (6.5-fixed) 在重叠处表达同一 arriving lift，不是换根或换层。

例如固定上限增添 m 个整圈时 C_f,ab=mB_f。若保持旧 V_f,0^ie 不变，必须用 n_b=n_a+m；若令新 V_f,0^ie=旧 V_f,0^ie+(im/2)B_f，则 n 可保持同值。这是等价记账，不是实际几何 R 改变，更不是赋予选取整数的自由。对于非整圈的固定切点变化，C_f,ab 是部分源弧，不能只用整数代替。穿过切点时换成另一不含该切点的固定图，按 (E9)–(E10) 连接；不对跳变的图标签作未经说明的微分。

## 5. 为什么原 T(t) 不能保留

仅作错误定位：若在旧参考场不变时真把上限改成 σ(t)，Leibniz 公式会比 (E5) 多出
σ′(t)J_σ(b,w)f(σ(t))，故 q_mix,f 多出
−σ′(t)J_σ(b,w)f(σ(t))。而且改上限在值层面已经改变弧积分，旧参考场不再满足 (E4)。本勘误不以“吸收进余项”处理这些项，而选择上面的固定切点表述；没有新的移动切点定理。

此勘误修复表示错误，不给出原固定源的排除估计。无全局有限层、proper 投影、闭合混合循环、解析内壁或正混合配对假设。原 q、原 S、原 μ、所有壁、共振核和隐藏流体保持原范围。M/N2 仍 UNPROVED；本次修订为 AUTHOR_RESPONSE_NOT_RECHECKED。

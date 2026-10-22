**R36 正张量矩：同一实际环带上的机制评估**

execution_backend: PHAROS  
reader: sub63；2026-10-22 UTC  
status: **BOUNDED_MECHANISM_ASSESSMENT_ADVICE_ONLY**  
任务：[HELPER_R36_POSITIVE_MOMENT_MECHANISM.md](../../tasks/focus-review-1200-20261022/HELPER_R36_POSITIVE_MOMENT_MECHANISM.md)。

**结论：有一个具体、值得检验的张量自由度，但当前来源不足以判定矩可解。** 建议检查按实际 q 坐标和物理面积配平的正张量；它保持 N37 已有的同一个循环流，并消掉 lift 的仿射近似所产生的矩。然而，这个抵消同时暴露一个退化：在该仿射近似中，所有零散度张量自由度的矩像，在六维实对称矩阵空间中至多一维。实际剩余方向要由完整三列 lift 的二阶及更高阶数据提供，不能用“函数自由度无限多”或“只有六个条件”代替其可解性和保正余量。

本次没有得到实际正张量的零矩解，也没有找到阻断它的实际对偶组合。下列新增表达式是供后续判断的**未验证机制诊断**，不是新的已接受命题、作者修补或证明包。R36 的整个响应候选仍为 GM **aaf41e13aec2cb9c**，fresh 原生状态 unverified、fact_id=null；前一份 whole-object 无所见实质缺口意见保持 ADVICE 身份。

**固定对象与先要排除的假小量。**

冻结 R36 使用的同一 accepted0344 有限设计、一个合法正 h、实际根 u_h、原单位平面波、三个完整 sourced lifts，以及同一暴露环带 A。以下省略 h 下标，写

\[
 t=t_h,\quad f_j=\kappa_j/t,\quad
 \widehat H(K)=t^{-2}H_h(K),\quad z=u+iv=q_h,\quad R=|q_h|.
\]

这里 f_j 是三个实际复函数，不是三个可指定的实剖面。取实部仍在双线性配对之后。这个归一化只是为了看清接口：R36 中

\[
 V_h L_h^{-1}H_h(K)=(t_h^2V_h)L_h^{-1}\widehat H(K).
\]

因此 \(H_h=O(t_h^2)\) 不会单独给出小漂移；同一个 t 因子已进入真实 tuning response 的预算。固定正 h 的有界问题不必先付跨设计或 h 一致费用，但其结果也不能自动升级成那种一致结论。

用协变形式记录被积张量，避免将坐标偏导误认成物理正交梯度：

\[
 \mathfrak b_{ij}
 =R^2d(f_i/R)\odot d(f_j/R)-f_if_j\,d\theta\otimes d\theta,
 \qquad
 \widehat H(K)_{ij}=\operatorname{Re}\int_A K:\mathfrak b_{ij}\,dS.
\]

升指标后就是 R36 的 \(B_{ij}/t^2\)。所有收缩和张量正性按实际度量解释，\(\odot\) 带因子 1/2。\(d\theta\) 单值，\(\theta\) 本身不作全环带实函数使用。

**具体杠杆：保持原循环流，换一个配平的正张量。**

N37 P§1 已给出实际 q 坐标中的

\[
 dS=\mu(u,v)\,du\,dv=\mu(R,\theta)R\,dR\,d\theta,
 \qquad J^\flat=u\,dv-v\,du=R^2d\theta,
\]

以及 \(K_0J=\chi(R)^2\mu^{-1}\partial_\theta\)。沿用这个实际密度和同一径向 cutoff，值得检查的替代基张量是

\[
 K_{\rm circ}
 =\frac{\chi(R)^2}{\mu}
   (\partial_u\otimes\partial_u+\partial_v\otimes\partial_v).
 \tag{A}
\]

\(\partial_u,\partial_v\) 是真实曲面上的坐标切向量。式 (A) 因而包含 q 的逆雅可比及其仿射各向异性；它不是将当前壁度量改成平面欧氏度量。其作用于 J 给出原来的 \(\chi^2\mu^{-1}\partial_\theta\)，所以与原 \(K_0\) 的差属于更窄的自由度 \((K_{\rm circ}-K_0)J=0\)。它在 cutoff 平台上正定，边缘保留 \(\chi^2\) 因子，没有越过 q 零点或改动实际体。

这给出可直接检查的矩积分表达式：令 \(\nabla_z\) 仅表示 u,v 偏导，则

\[
 \widehat H(K_{\rm circ})_{ij}
 =\operatorname{Re}\int
  \chi(R)^2\left[
   \nabla_z f_i\cdot\nabla_z f_j
   -\frac{f_i\,z\cdot\nabla_z f_j+f_j\,z\cdot\nabla_z f_i}{R^2}
  \right]du\,dv.
 \tag{B}
\]

物理面积在 (B) 中与 (A) 的 \(\mu^{-1}\) 配对；它没有被近似成常数。两项依然是复双线性乘积，不能改成模平方。

把实际 f 的一阶 Taylor 部分暂记作

\[
 f_j^{(1)}=c_j+a_ju+b_jv
          =c_j+R\ell_j(\theta),
 \qquad \ell_j=a_j\cos\theta+b_j\sin\theta,
\]

其中 c,a,b 全部允许为复数且来自实际源。式 (B) 的这一部分角平均为零：常数的奇性项在径向／角向配平中相消，常数与一次项的角平均为零，一次项的两种二次平均相消。这是改变 K 的一个实质理由，超出再次要求 \(H(K)=0\)。它也比在物理坐标中直接选各向同性 \(K=\chi^2I\) 更准确；后者一般没有相同循环流和相同抵消。

但 (B) 中必须保留实际 \(f_j-f_j^{(1)}\)。二阶项与非零 c_j 的乘积就会贡献矩，不能因一阶角平均为零而删掉。当前环带有固定正内外半径；本评估没有把它换成 R=0，也没有把给定 r 的支持随意缩向零点。式 (A) 还未获得它自己的完整物理序列结论：若后续使用它，应按 N37 P§3 核对正分解和全部混合相位，不能无检查地套用原基张量的那张固定相位表。

**同一抵消为何不能作为六矩可调的依据。**

对上述仿射部分，一个更有辨别力的诊断是其在零散度张量上的商。记

\[
 \Phi_{ij}
 =\frac{c_i\ell_j'+c_j\ell_i'}{R}
   +\frac12\partial_\theta(\ell_i\ell_j).
\]

它在这个正半径环带上是光滑、周期的复函数。将仿射项代入 R36 的张量公式，得到待核的分解

\[
 \mathfrak b^{(1)}_{ij}
 =c_ic_j\left(\frac{dR\otimes dR}{R^2}
                         -d\theta\otimes d\theta\right)
   +J^\flat\odot d\Phi_{ij}.
 \tag{C}
\]

因此，在紧支撑且 \(\operatorname{div}(KJ)=0\) 的类上，仿射矩只可能沿
\(\operatorname{Re}(cc^T)\) 这一个实矩阵方向变化；该方向本身也可能为零。这里说的是矩像空间的维数，不是把一个 3×3 矩阵的秩说成一。\(K_{\rm circ}\) 对 (C) 第一项的收缩也配平为零。

对一般 \(\operatorname{div}(KJ)=r\)，同一诊断中还保留

\[
 \widehat H^{(1)}(K)
 =s(K)\operatorname{Re}(cc^T)
                  -\int_A r\,\operatorname{Re}\Phi\,dS,
 \qquad
 s(K)=\int_A K:\left(R^{-2}dR^2-d\theta^2\right)dS.
 \tag{D}
\]

这说明即使中性 carrier 的仿射矩完全消失，任意给定 r 的矩也未必能靠同一仿射自由度修正。实际非仿射项可能解除这些限制，亦可能留下兼容条件；(C)–(D) 没有证明物理问题具有这些仿射限制。

所以不能在一个退化的一阶模型上直接作“微小扰动即满秩”的推断。缩小环带可能同时缩小剩余矩和新增可调方向，两者之比没有现成的小量保证。可解方向的实际维数可以小于六；若实际所需右端落在该像中，满六维也不是必要条件。当前真正缺的是实际源给出的像、兼容关系和保正修正费用。

**可调参数来自哪里，以及应量什么。**

无需再动六个已用于实 Schur 方程的旋钮，就能写下真实的零散度张量变化。一个明确的测试族是：在同一 A 内选实周期流函数 \(\psi\)，令其导数支持在 cutoff 平台的固定紧子环带，置

\[
 w^R=(\mu R)^{-1}\partial_\theta\psi,\qquad
 w^\theta=-(\mu R)^{-1}\partial_R\psi.
\]

它保留物理面积的零散度。沿用 N37 P(2.5) 的实际张量提升

\[
 \mathcal L_Jw
 =\frac{w\otimes J+J\otimes w}{|J|^2}
    -\frac{(w\cdot J)J\otimes J}{|J|^4},
 \qquad
 D=\mathcal L_Jw+a\,\partial_R\otimes\partial_R,
 \tag{E}
\]

其中 a 为同样支持的实光滑函数。第二项湮灭 J，故这些变化保持 \(\operatorname{div}(DJ)=0\)。这是具体的函数选择，不是六个新的物理复源。这里只选了一个明确子类，没有声称它已穷尽所有允许张量。

应研究的有限矩映射是

\[
 \mathcal T:(\psi,a)\longmapsto\widehat H(D),
 \qquad
 E=\operatorname{span}_{\mathbb R}\{\mathcal T(\psi,a)\}
       \subset\operatorname{Sym}_3(\mathbb R).
 \tag{F}
\]

先问 \(-\widehat H(K_{\rm circ})\) 是否落在这个实际像内，且是否有足够小的修正，例如

\[
 \sup\|K_{\rm circ}^{-1/2}D K_{\rm circ}^{-1/2}\|<\tfrac12
 \tag{G}
\]

于 D 的固定紧支持上成立。这样有明确的正性余量；仅报告某个非零行列式或一个没有大小的右逆还不够。若在某个实际 d 维像内选出有限列 \(\widehat H(D_\ell)\)，应同时交付实际右端兼容和解系数相对于 (G) 的大小。不得预填 d=6。

中性正张量是首先应检验的对象：若本机制已有两个带正性余量的纯符号张量 \(K^+,K^-\)，其平均就是零散度、零矩的正张量。反过来，即便找到这样的 \(K_*\)，给定 r 仍须检验 \(-\widehat H(L_r)\) 的可修正性；只有获得 \(F_r=L_r+D_r\)、\(\widehat H(F_r)=0\) 后，放大 \(K_*\) 才可能用 \(\lambda K_*\pm F_r\) 支付正性。放大一个尚有非零矩的基张量会同步放大其矩，不解决中性问题。

**实际来源已付什么，尚缺什么。**

0344 P§§6–7 与 R36 P§1 保留了可追到物理源的完整公式。在暴露片上，若 \(K_y^C(x)\) 是固定 housing 的完整法导 Poisson 核，则

\[
 f_j(x)=\int K_y^C(x)\,d\mu_{h,j}(y),\qquad
 q_h(x)=q_C(x)+\int K_y^C(x)\,d\nu_h(y),
\]
\[
 \nu_h=\sum_{j=1}^3\gamma_{h,j}\mu_{h,j}+\nu_{\rm bg,h},
 \qquad \gamma_h=t_h\alpha_h.
 \tag{H}
\]

这不是任意指定 f 的模型。每个 \(\mu_{h,j}\) 都是完整 sourced lift 的实际口迹；第三列、有限 h 的第三系数、背景、全辐射核和同根反馈均在。它们可把 (B)、(F) 的实际系数写成分离核导数与真实迹测度的配对。已有总变差／质量／分离估计提供各固定阶上界和固定设计极限，尚没有为 (F) 的非退化方向提供下界或定号关系。

特别地，\(q_h=q_{\rm bg,h}+\sum\gamma_{h,j}f_j\) 的背景不能删掉，\(\gamma_h\) 不能重选。全远场 Hermitian Gram 的正性也不等于局部 \(\operatorname{Re}(df_i\,df_j)\) 的正性。即使取一个实向量 v 和实切向量 X，\(\operatorname{Re}[(X(v\cdot f))^2]\) 仍是两项实平方之差，不能替换成 \(|X(v\cdot f)|^2\)。

R19 whole card 对这里有用的范围是**作者级局部余量**：其指定族声称 \(\lambda_n\asymp s^2\)、chart 参数半径 \(\asymp s^3\)、环带 q 余量 \(\asymp s^5\)，物理 chart 的两个微分尺度 \(\asymp s^3/k,s^6/k\)，物理直径 \(O(s^6/k)\)，内含圆盘半径至少 \(cs^9/k\)。这些量明确提醒我们不能丢掉逆坐标的各向异性。它还列出实际物理误差要求 \(e_\nu\lesssim s^{17}\)、\(d_{\rm ap}M_\nu\lesssim s^{20}\)，没有支付共同 h(n) 模量。

R19 没有计算 (F) 的实际像或保正余量，原 q 的相位下界也不是三个 f 的高阶矩非退化下界。本次只读其整个独立阅读卡，没有把 R19 原证明转授为本人的阅读，更没有把其作者结论当已接受事实。缺跨设计费用不是否定一个固定 h 检验的理由；缺 (F)–(G) 的同体信息才是本机制目前的直接限制。

**什么才算实际对偶阻断。**

一个可检查的充分证书应保留散度约束。取实际常系数实对称矩阵 C，定义

\[
 \mathfrak b_C=\operatorname{Re}\sum_{ij}C_{ij}\mathfrak b_{ij}.
\]

若找到同一环带上的单值实光滑函数 \(\varphi\)，使

\[
 Q_{C,\varphi}=\mathfrak b_C-J^\flat\odot d\varphi\succeq0,
 \tag{I}
\]

则对允许的 K 有配对诊断

\[
 C:\widehat H(K)+\int_A\varphi\,\operatorname{div}(KJ)\,dS
       =\int_A K:Q_{C,\varphi}\,dS\ge0.
 \tag{J}
\]

对中性零矩 K，若右侧在要求 K 正定的区域有严格正贡献，就能阻断该正性类别。对指定 r，\(\int\varphi r\) 的符号及严格余量才是目标相关的检验。\(\varphi=\arg q\) 不是允许的全环带单值测试；不能重演 N37 已避开的局部相位极性论证。

本次没有为完整物理 f 找到这样的 C、\(\varphi\) 或严格余量。式 (I)–(J) 只是明确应寻找的证书，不是声称无限维锥已经满足强对偶，也不是从某个有限测试列不满秩就推断全锥失败。仿射模型中的 (C) 可产生等式兼容，但它的实际高阶余项必须定号／计价后才可能变成物理阻断。

R36 排除普通实暴露修正精确吸收 tuning drift 的论证，仍只作用于其指定完整场与支持类别。它不是 (I)，不排除本次的张量变化，更不提供近似不可达、全局对偶或原题不可能性结论。

**建议的首个工人问题与明确止损；本文件不派发。**

只在未来另获授权时，首问应是：**在已冻结的这个实际正 h／实际环带上，以 (A) 为基张量、(E) 为明确修正族，源公式 (H) 能否给出一个零矩修正并满足 (G)，或给出该修正族／该正性预算上的严格分离证书？** 应报告真实像维数、所有右端兼容和实际修正大小；若首次成功，再单独检查给定 r 的矩及完整有限相位实现。不要同时承诺任意零均值 r、h 一致、跨设计效率或迭代。

这一问题比再次写 \(H=0\) 多了明确基张量、实际散度核参数、归一化矩系数、退化诊断和正性阈值。成功应是一份由同一完整源支付的有限证书；“假定六矩满秩”“假定误差比右逆小”均不算成功。

若这一次有界检查最终只能返回仿射角平均抵消，或只有高阶上界而无所需兼容／修正余量，就结束这个具体微扰机制评估，记录“未得到同体可行证书”。若出现严格分离，则准确写明它只阻断所检验的修正族、正性预算或整个 A 上的正锥，依实际证明范围区分。不得自动缩半径、换源／口／模态、重用六旋钮或无限追加条件模块；失败不升级成原题反例构造不可能。

N48 的未调谐实际残差步和 R37 的固定旋钮预算是不同物理映射，本次没有读取／接管它们的新证明。当前 OPERATOR 首部已记录归档后暂停；以上只是保留给可能的未来恢复的首问，不启动新任务或自动后继。

**历史信用与个人阅读账。**

已先检索并读现有准确来源卡，未引入新外部文献结论。C127 candidate002 保留其三维单实际壁、固定基体和单载波完整非线性响应及整观察范数的正面信用；N37 已接受结果支付本次实际循环、散度逆及有限相位方法。C093–095 保留修订后局部解析双壁实逆、同一单位平面波有限远照射和联合 degree／二次残差闭合机制；其有限分离共同材料的几何出口不能当作当前 CB 出口。这些来源卡没有给出当前 R36 的零矩正张量证书。三维物理体、二维壁切空间、三复 lift 坐标和六实调谐条件始终分清；没有涉及已暂停的二维项目。

| 对象 | 本次实际阅读／用途 |
|---|---|
| 指定任务 | 全文；只机制意见、无证明生产／gate／actor。 |
| PROBLEM.md | 原固定目标与当前覆盖全文；未修改。 |
| OPERATOR.md、GUIDANCE.md | 当前暂停／执行与偏好、当前 R36/R19 及宏审接口；长历史工具输出被截断，不称全历史亲读。 |
| R36_WHOLE_RETUNED_OPERATOR_INDEPENDENT_READ.md | 全文，包括末尾绑定／边界；未把旧整读当本次新增整包审核。 |
| R36 P.md | 1–665：全部新 P§§1–9 及 Appendix F 引入；本次不重复其余 Appendix F。当前 P 哈希仍与前次 whole 绑定相同。 |
| N37，fact 91c17995419db195 | fresh statement 全文；亲读当前 P 1–275，包含完整 §§1–3 及 §4 开头。完整 proof 另取回仅用于字串绑定，不称全文重读。 |
| 0344，fact 0344a2af43a272ae | fresh statement 全文；当前 P 1–662 全文，覆盖源条件、行反馈、完整核／三列、实际 h 传递及 chart。 |
| R19_WHOLE_ATOMIC_SOURCE_INDEPENDENT_READ.md | 全卡；R19 原 S/P 未在本次亲读，所有新尺度保留 AUTHOR 身份。 |
| C127_COST_SOURCE_CARD.md | 全卡，截断部分单独补读；未继承 sub61 的原 P／原审阅读信用。 |
| C093_C095_POSITIVE_REUSE.md | 全卡；未重读或重证 R019／C093–095 原库。 |

2026-10-22 10:59–11:03 UTC 的 fresh fact_get(with_proof=true) 取回 N37 和 0344；本次所读两份 R36 sources/P 与完整 native P 分别只差两个末尾 LF，除此逐字一致。N37 native P 为 87,418 字符、本地为 87,420；0344 native P 为 33,564、本地为 33,566。取得全文与亲读范围严格按上表区分。fresh gm_get 确认 R36 未验证；当前整个 P 与 GM 中该完整组件仅差组件分隔用的两个末 LF，没有新版本替换。

本次直接核对的 SHA-256：

| 文件 | SHA-256 |
|---|---|
| 指定 HELPER task | 862e58f5a96f81a608ba2f817f2812684df29758fb07ca6f9364a6adc14659c2 |
| R36 P.md | 4ab8a795afb59a12f8adf1c8e9cf0df1fcd5611c85e3bd1f28c170ac2e8a8a7d |
| R36 sources/N37_P.md | fa12965804d259d63be9dfa9f8af78ba9f25b7e314cf57ee921b93a4068d9e9d |
| R36 sources/0344_P.md | c3d57b2e0d2334de685f19db7cd60028064f4828e0fd49807e4f4265b035457e |
| R19 whole card | ea455ff4c74995781ded15b9021f58d0c3e61ac08202618a1a39f491d7e1fd12 |
| C127 source card | 4018cec97b00f395b5bfb13664499e9f54eddadc563b10f4c3f5ae2cd118d31a |
| C093–095 source card | a99942743e54313a3f9230b3610d1df0ba751c06c533d0e6d5986aebac47fac8 |

唯一研究写入是本意见文件。没有数学程序／compute、证明包、作者修补、fact_submit、gate、新 actor、工人私有记忆读取、GM／事实图／root 策略写入、上传／外部消息、模型／账号／Goal／二维操作或自动后继。到此结束指定有界返回。

# R009 B003 — 实际反射端点、物理支匹配与原平面的内壁开弧迹

**CHECKPOINT；D / AUTHOR_RESEARCH。** 本稿支付一个具体的分支运输接口，并实际计算其原源配对；没有排除任何实际 collar，没有完整 M/N2，也不提升为 I/S/T。不是独立审查、Rethlas 或 Lean 认证。

这是同一 R009 的第三子回合。problem_id=`cb2d/CB2D-R001-20261016`；activation=`CB2D-R009-20261019T044601Z-54288054`；唯一 T0=`2026-10-19T04:46:01.745453+00:00`，HARD_END=`2026-10-19T10:46:01.745453+00:00`。数学基线 `a1d964c5e2ee721773036874f0d5c653997bcc5d`，固定任务提交 `73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0`。原 native main 定位值保持 `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`；未操作 Goal 或验证其运行状态。requested gpt-6-astra/ultra，实际后端权重 UNKNOWN。

## 1. 假设、已读依赖及准确结果

条件假设原严格嵌套等数据对 \(\overline{D_-}\subset D_+\) 及原 S 上已实现的正规有限层 \(\Delta\ne0\) mixed collar。固定原 k,d、系数一平面、两张完整真实壁及各自 q/bar q。令
\[
 G=\mathbb C\setminus\overline{D_-},\quad A=D_+\setminus\overline{D_-},
 \quad U_1=U, U_2=U^\#,
\]
\[
 \kappa=k^2/4,\quad
 \lambda=\frac{ik}{2}(d_1-id_2),\quad
 \eta=\frac{ik}{2}(d_1+id_2),\quad\lambda\eta=-\kappa,
\]
\[
 (\lambda_1,\eta_1)=(\lambda,\eta),\quad
 (\lambda_2,\eta_2)=(-\lambda,-\eta),\quad
 P_\epsilon(z,w)=e^{\lambda_\epsilon z+\eta_\epsilon w}.
 \tag{1.1}
\]
只有在物理对角才 \(U_2=\bar U_1\)、\(P_2=\bar P_1\)。\(U_1=P_1+s\)，仅 s 出射。所有共振核保持；这里不处理非嵌套 X2 的隐藏流体。

原产品 log-cover 为
\[
 \widetilde\Omega=\{(z,w,R):z\in G,w\in G^*,\ e^R=(z-a_0)(w-\bar a_0)\}.
 \tag{1.2}
\]
完整原 U 两相在该 cover 上单值全纯并满足 \(U_{\epsilon,zw}+\kappa U_\epsilon=0\)。S 是原第二物理壁零芽选择的同一正规化，映入这个 cover；不是本稿新建的零曲面。反射 sigma 满足
\[
 (z,w,R)(\sigma s)=(\bar w(s),\bar z(s),\overline{R(s)}).
 \tag{1.3}
\]

全文新读：本次 INTERFACE_CANDIDATE_003、A002 完整作者推导、MAIN 的 ACTUAL_OVAL_COVARIANCE_002、四份指定 R004 历史正文。为本次真正使用内壁开弧端点，另全文读 R007 B002 作者证明及其准确 R1 FIRST_REPORT_003（含冻结绑定）。后者范围仅为实际非退化 collar 的局部壁/图/完整场/密度继续，仍是旧 AUDIT_FINDING_ONLY；不扩成源排除。B001/B002、R008 全有限基底链及原范围按同上下文同 hash 复用。

本次结论分清三层：

* 候选的两个端点确实能构造一个分支的非局部 Cauchy 解，并沿给定路径接到**原物理支**；其 log 匹配在 §3 显式计算。
* 由此得到实际内壁一个开弧上的具体迹和一阶端点式，不只停在 mixed 图值。
* 该迹不自动为零，也没有全环域单值 H2 结论。完整原源展开和实际 q 配对仍留下一项明确的带符号路径积分。原第二壁给的已支付周期在反射拼接中抵消，没有产生额外零式。

原 S、原 disk、原 mu 均不改。R005 C 原有限审查范围保持；有限基底 R 不作 proper/全局有限支；P_hist 的 whole-open 结论不在本稿使用。没有将任何继续结果用于消除原 mu。

## 2. 两个不同的一形式：一个闭合，一个不闭合

固定评价变量 \(Q=(Z,W)\)，路径变量记为 \((z,w)\)，置
\[
 x=Z-z,\quad y=W-w,\quad T=xy,\qquad
 J(T)=\sum_{m\ge0}\frac{(-\kappa T)^m}{(m!)^2}.
\]
全级数给 \(TJ''+J'+\kappa J=0\)、\(J(0)=1\)。对任一上述实际 Helmholtz 芽 v，定义
\[
 \Omega_v^Q=v_zJ(T)\,dz-vxJ'(T)\,dw.
 \tag{2.1}
\]
直接计算两个系数的交叉导数：
\[
 \partial_w(v_zJ)= -\kappa vJ-v_zxJ',
\]
\[
 \partial_z(-vxJ')=-v_zxJ'+v(J'+TJ'')
                   =-v_zxJ'-\kappa vJ.
\]
因此 \(d\Omega_v^Q=0\) 于其**真实定义域**。对原 U，这是 cover 上闭合，不先断言 exact。对原平面 P，它在整个 \(\mathbb C^2\) 闭合并 exact：沿从原点到 (z,w) 的径向线积分构造原函数，微分该积分并用上面闭合关系即得 (2.1)。故平面路径无关不是局部的形式口号。

反射差形式却为
\[
 \chi_\epsilon^Q=P_\epsilon(z,w)J(T)
           (\eta_\epsilon\,dw-\lambda_\epsilon\,dz).
 \tag{2.2}
\]
同样直接微分得到
\[
 \boxed{\quad d\chi_\epsilon^Q=
 P_\epsilon\big[-2\kappa J-(\eta_\epsilon y+\lambda_\epsilon x)J'\big]
              dz\wedge dw.\quad}
 \tag{2.3}
\]
在路径变量 (z,w)=(Z,W) 处系数为 \(-2\kappa P_\epsilon(Q)\ne0\)。所以它**不在整个产品闭合**。拉回复一维 S 后成为全纯一形式，局部闭合，但其周期不能从平面 \(\Omega_P\) 的 exactness 得到。这是候选必须分开的两件事实。

## 3. 实际 delta 与物理 log 支：构造及证明

取原物理外壁基点 \(s_0\)，坐标 \((z_0,\bar z_0)\)，\(R_0=\log|z_0-a_0|^2\)。取同一 S 中紧的分段光滑路径 \(\alpha:s_0\to s\)，可按已付 B001 避开所用端点的坐标临界点。定义
\[
 \delta_\alpha=(\sigma\alpha)^{-1}*\alpha:
                  \sigma s\longrightarrow s.
 \tag{3.1}
\]
星号按行走顺序。没有插入 gamma，没有宣称该路径在 S 内围成紧区域。其起点满足 \(w=\bar z_s\)，终点满足 \(z=z_s\)，故物理评价点是 \(Q_s=(z_s,\bar z_s)\)。

### 3.1 产品方形同伦完全留在真实内外域产品

任何产品路径 \(\delta(t)=(z_\delta(t),w_\delta(t))\) 都可在产品中改成“先走其 z 投影，后走其 w 投影”：使用方形
\[
 (u,v)\longmapsto(z_\delta(u),w_\delta(v)),\qquad 0\le u,v\le1.
 \tag{3.2}
\]
对角与下边加右边给这两个路径。这里每个坐标始终在 G 或 G*，所以没有穿原内源面。方形是可缩的，按实际起点 R 唯一提升至 (1.2)；这就给出两条路径的实际 cover 同伦，不能替换为在 S 内作填充。闭合的 \(\Omega_U\) 在该同伦上积分相同。

还必须核对中间物理坐标点的 R。记
\[
 A_z=\int_\alpha\frac{dz}{z-a_0},\quad
 A_w=\int_\alpha\frac{dw}{w-\bar a_0},\quad
 R_s=R_0+A_z+A_w.
\]
delta 的 z 投影先反走 \(\overline{w\circ\alpha}\)，再走 \(z\circ\alpha\)，其 log 增量为 \(A_z-\overline{A_w}\)。故折线中间 Q 的提升是
\[
 \boxed{\quad R_Q=\overline{R_s}+A_z-\overline{A_w}
       =R_0+A_z+\overline{A_z}
       =\log|z_s-a_0|^2.\quad}
 \tag{3.3}
\]
最后一式用 \(\operatorname{Re}A_z=\log|z_s-a_0|-\log|z_0-a_0|\)，绕数的虚部已实际抵消。后面的 w 段增量为 \(A_w-\overline{A_z}\)，确实到达原 R_s。没有加一个方便的末端整数。

因此中间点的 U 是**原物理 U**。若只指定两坐标而未证明 (3.3)，额外的 \(2\pi iN\) 会给 \(U_\epsilon^{phys}+iN B_\epsilon/2\)；本次这个 N 准确为零。

### 3.2 原零数据 Cauchy 积分确实匹配物理芽

在 S 上 \(U_\epsilon=0\)，故 \(\Omega_{U_\epsilon}|_S=a_\epsilon J\,dz\)，其中 \(a_\epsilon=U_{\epsilon,z}\) 为实际 ambient 导数。沿折线第一段 w=W，J=1，积分为 U(Q)-U(sigma s)；第二段 z=Z，(2.1) 的 dw 系数为零。起点也是原两相零点。因此
\[
 \boxed{\quad
 \int_{\delta_\alpha}a_\epsilon J(T)\,dz
       =U_\epsilon^{phys}(z_s,\bar z_s),\qquad\epsilon=1,2.\quad}
 \tag{3.4}
\]
这不是由“投影在 G 内”单独得出的：cover 同伦和实际 R 的 (3.3) 都参与了证明。

在每个固定路径点附近，末端由 S 的局部 z section 选择，初端由 sigma(S) 的局部 w section 选择；端点非临界使它们全纯。小变动 Q 后，方形提升连续，整数差仍为零。故 (3.4) 是物理点附近的**芽相同**，不只是某条实路径上的值相同。沿 alpha 的前缀作上述构造，从 s0 的原外壁芽开始，便给沿物理路径 \(z\circ\alpha\) 的实际匹配。路径自交时各段仍按此芽继续；未据此断言另一构造的全局单值性。

## 4. 候选平面反射式合法，但其周期完整保留

令末端 section 为 \(s(Z)\)，初端为 \(r(W)\)，分别满足 z=Z、w=W，中心为 s、sigma(s)。沿同一实际 S 路径并加小端点段，定义一般 Cauchy式
\[
 C[g,a](Q)=g(r(W))+
 \int_{r(W)}^{s(Z)}[aJ\,dz-g(Z-z)J'\,dw].
 \tag{4.1}
\]
它允许初末处于不同局部图，不假设单个 \(\phi^{-1}\) 已全局延至 W。A002 的局部公式是此式端点位于同一小图的情形。

完整端点微分给
\[
 C_Z=a(s(Z))+\int[a(W-w)J'\,dz+\kappa gJ\,dw],
\]
\[
 C_{ZW}=-\kappa g(r(W))
          -\kappa\int[aJ\,dz-g(Z-z)J'\,dw]=-\kappa C.
 \tag{4.2}
\]
其中 \(-\kappa g(r(W))\) 正是移动初端项。若遗漏它，所得函数不满足原方程。路径中段固定时其参数积分整个且齐次；局部端点段提供显示的端点项。在基点两 section 重合，零长度积分给指定 g,a，故有限图链是原 Cauchy芽的继续。

对平面数学反射，g=P，\(a\,dz=\eta_\epsilon P\,dw\)。普通平面则 \(a\,dz=\lambda_\epsilon P\,dz\)。后者的 (4.1) 由 §2 的 exactness 等于 P(Q)，因为初端 w=W、末端 z=Z。两式相减，得到用户候选的准确版本：
\[
 \boxed{\quad
 (\mathcal R_{\delta,\epsilon}P_\epsilon)(Q)
 =P_\epsilon(Q)+\int_\delta\chi_\epsilon^Q.\quad}
 \tag{4.3}
\]
式中 P 是原固定平面及其真实伴随相，不是新物理入射。\(h_\epsilon=U_\epsilon^{phys}+\mathcal R_{\delta,\epsilon}P_\epsilon\) 是 A002 校正场从外壁继续到所选物理路径终点的那个芽；(3.4) 支付了其中 U 的物理匹配。

### 4.1 换路径的实际差

若 \(\alpha'=\alpha*\ell\)，其中 ell 是 s 上真实闭圈且正规化点/芽返回，则
\[
 \delta_{\alpha'}=(\sigma\ell)^{-1}*\delta_\alpha*\ell,
\]
\[
 (\mathcal R_{\alpha',\epsilon}-\mathcal R_{\alpha,\epsilon})P_\epsilon(Q)
 =\oint_\ell\chi_\epsilon^Q-\oint_{\sigma\ell}\chi_\epsilon^Q.
 \tag{4.4}
\]
对相同端点的同伦路径，该差为零；一般实际闭圈的这两个周期未证明相同。固定闭圈的右边是 Q 的整个 Helmholtz 函数，因为其系数、路径固定，J 的整个级数局部一致可积。它没有出射或零壁性质。目标 b 在小弧上移动时，ell 由短端点路径共轭运输；由于 chi 的 S 拉回闭合，共轭的两个短段积分抵消，所以周期仍可用这个固定紧闭圈计算。

在物理 Q 上，写 \(\epsilon'=3-\epsilon\)，直接用原 lambda/eta 的共轭关系给
\[
 \sigma^*\chi_\epsilon^Q=-\overline{\chi_{\epsilon'}^Q}.
\]
故 (4.4) 为 \(\Pi_\epsilon(Q)+\overline{\Pi_{\epsilon'}(Q)}\)，其中 \(\Pi_\epsilon=\oint_\ell\chi_\epsilon\)。而 \(\sigma\delta_\alpha=\delta_\alpha^{-1}\)，所以
\[
 (\mathcal R_{\delta,2}P_2)(Q)
    =\overline{(\mathcal R_{\delta,1}P_1)(Q)}.
 \tag{4.5}
\]
这是**物理点**上的两相共轭，未变为一个混合点模平方。

实际 ell 的总 log 增量为零，两个坐标绕数满足 m_z+m_w=0；反射圈有相同的坐标绕数。这控制 log 支，不控制 (4.4)，因为 (2.3) 非零。不能把产品中的同调或绕数相容性当作反射差形式 exact。

## 5. 现在实际到达内壁一个开弧：值和端点导数

取给定实际非退化 collar 的非平凡小开弧 I，缩小使端点 sections 非临界、另一坐标与原内源壁正距离。R007 B002 及准确 R1 范围支付同一 \(w=\phi(z)\) 图、完整两相、实际壁弧和密度在该点的解析继续；不支付全内壁解析。

可取一个固定紧的内部路径，随后在 collar 内作短路径到 \(s_b=(b,c(b))\) 的单侧极限；末段在 z 坐标横截物理壁，反射初段在 w 坐标横截。对紧子弧作一个有限、连续路径族。平面 (4.3) 的被积函数 entire，端点图已解析，因此它在 \(Q_b=(b,\bar b)\) 邻域有分支全纯极限。由 (3.4)，U 的极限是原物理 U，其 Dirichlet 迹为零。得到
\[
 \boxed{\quad g_{\epsilon,\alpha}(b):=h_\epsilon(b,\bar b)
 =p_\epsilon(b)+\int_{\delta_b}
 P_\epsilon(z,w)J((b-z)(\bar b-w))
       (\eta_\epsilon dw-\lambda_\epsilon dz),\quad b\in I.\quad}
 \tag{5.1}
\]
这是本次支付的**分支实际物理内壁迹**，不是 mixed 值 \(P(b,c(b))\)。它不预设为零，不扩成整内壁，不声称在整个 A 单值 H2。

令 \(c'=dc/dt\)、\(\tau=b'(t)\)，并写 \(P_s=P_\epsilon(b,c)\)、\(P_r=P_\epsilon(\bar c,\bar b)\)。从 (5.1) 对两个移动端点和 Q 全部微分：
\[
\begin{split}
 \frac{dg_{\epsilon,\alpha}}{dt}={}&
 (\lambda_\epsilon\tau+\eta_\epsilon\bar\tau)p_\epsilon
 +P_s(\eta_\epsilon c'-\lambda_\epsilon\tau)
 -P_r(\eta_\epsilon\bar\tau-\lambda_\epsilon\bar c')\\
 &+\int_{\delta_b}P_\epsilon J'
 [\tau(\bar b-w)+\bar\tau(b-z)]
 (\eta_\epsilon dw-\lambda_\epsilon dz).
\end{split}
 \tag{5.2}
\]
终端和初端的 P 值在不同的实际混合点；不能都换成 p(b)。

也可得到法向所需的两个导数。令 \(D_\epsilon=\mathcal R_\delta P_\epsilon\)，\(\psi'=dz/dw\) 为反射初端 section 导数，在物理目标中心 \(\psi'=\overline{\phi'(b)}\)，则
\[
 (D_\epsilon)_Z=\lambda_\epsilon p_\epsilon
 +P_s(\eta_\epsilon\phi'-\lambda_\epsilon)
 +\int_{\delta_b}P_\epsilon(\bar b-w)J'
                 (\eta_\epsilon dw-\lambda_\epsilon dz),
\]
\[
 (D_\epsilon)_W=\eta_\epsilon p_\epsilon
 -P_r(\eta_\epsilon-\lambda_\epsilon\psi')
 +\int_{\delta_b}P_\epsilon(b-z)J'
                 (\eta_\epsilon dw-\lambda_\epsilon dz).
 \tag{5.3}
\]
原材料法向 \(\nu=-i\tau\) 下，\(\partial_\nu h_\epsilon=f_{\epsilon,-}+\nu(D_\epsilon)_Z+\bar\nu(D_\epsilon)_W\)。这保留实际 q，而不是通过零迹错误地继承零法向。

实际 c' 仍必须同时满足两行完整固定 END 方程
\[
 \tau F_{\epsilon,z}+c'F_{\epsilon,w}+\frac i2f_{\epsilon,-}=0.
 \tag{5.4}
\]
各自 F 含全参考 E/Ec/log、远弧、原整数和原 p；不以 (5.2) 的系数取代它们，也不在某个 \(F_{\epsilon,w}=0\) 的点除以该量。

## 6. 完整源展开：内壁迹及真实 q 的开弧配对

令原完整内壁源势 \(S_\epsilon=P_\epsilon-U_\epsilon\)。使用与原 R 匹配的核
\[
 S_\epsilon(z,w)=\int_{\Gamma_-}\Phi_\epsilon(T_a,\ell_a)
                                      f_{\epsilon,-}(a)ds_a,
 \quad T_a=(z-a)(w-\bar a),
\]
\[
 \Phi_\epsilon=E_\epsilon(T_a)-\frac{J(T_a)\ell_a}{4\pi},\quad
 E_1=\left[\frac i4-\frac{\log(k/2)+\gamma}{2\pi}\right]J
       +\frac1{2\pi}\sum_{m\ge1}\frac{H_m(-\kappa T_a)^m}{(m!)^2},
 \quad E_2=E_1-iJ/2.
 \tag{6.1}
\]
在零图上 \(U_wdw=-U_zdz\)，故准确分解为
\[
 \chi_\epsilon^Q
 =J_Q[(S_\epsilon)_w\,dw-(S_\epsilon)_z\,dz]
                  -2a_\epsilon J_Q\,dz.
 \tag{6.2}
\]
将 (3.4) 代入，得到一般物理目标的
\[
 h_\epsilon(Q)=P_\epsilon(Q)-U_\epsilon^{phys}(Q)
  +\int_{\Gamma_-}f_{\epsilon,-}(a)
      \int_{\delta_Q}J_Q
            (\Phi_{\epsilon,w}\,dw-\Phi_{\epsilon,z}\,dz)ds_a.
 \tag{6.3}
\]
在 I 上 U 的物理迹为零。**没有**把外壁材料内的零源支代入该 U。

被积的全部原正则项与 Cauchy 项展开为
\[
\begin{split}
 \Phi_{\epsilon,w}dw-\Phi_{\epsilon,z}dz
 ={}&\left(E_\epsilon'(T_a)-\frac{J'(T_a)\ell_a}{4\pi}\right)
       [(z-a)dw-(w-\bar a)dz]\\
 &-\frac{J(T_a)}{4\pi}
       \left[\frac{dw}{w-\bar a}-\frac{dz}{z-a}\right].
\end{split}
 \tag{6.4}
\]
这是原固定源的具体路径积分，不是新自由 Cauchy 数据。

### 6.1 端点极限和 Fubini 的准确范围

固定紧子弧 \(I_0\Subset I\) 和上述横截终端路径族。除两个终端小段外，内源与路径坐标分离。终端 z 接近 b、w 紧离源壁；初端反射地 w 接近 bar b、z 紧离源壁。完整 log 的源绝对积分有界，而 Cauchy 因子源绝对积分有 \(C(1+|\log r|)\) 界，来自
\(\int_{-c}^c(s^2+r^2)^{-1/2}ds\)。乘有界 J_Q、P 或另一正则因子后沿横截路径仍可积。紧子弧和固定有限路径族使本次常数可统一；没有对所有到达或原 mu 作可积性声明。

因此先截断两个端点、代入全部源，再取极限，可合法交换 (6.3) 中的两重积分及下面固定 I0 的积分。不能把一整段路径放在源面上，随后对 \(1/(z-a)\) 声称绝对 Fubini；本稿没有这样做。壁上的取值用已付单侧实际继续。

取任意实 \(\zeta\in C_c^\infty(I_0)\)。这只是配对权，不改变物理源。两相真实局部配对准确为
\[
\begin{split}
 \int_{I_0}\zeta(b)\bar q_-(b)g_{1,\alpha}(b)ds_b
 ={}&\int_{I_0}\zeta\bar q_-p\,ds_b\\
 &+\int_{\Gamma_-}q_-(a)\int_{I_0}\zeta(b)\bar q_-(b)
    \int_{\delta_b}J_b(\Phi_{1,w}dw-\Phi_{1,z}dz)
                          ds_b ds_a,
\end{split}
 \tag{6.5}
\]
\[
 \int_{I_0}\zeta q_- g_{2,\alpha}
   =\overline{\int_{I_0}\zeta\bar q_- g_{1,\alpha}}.
 \tag{6.6}
\]
共轭只因合法反射路径和**物理**目标成立；右边不是正范数。两个原相均保留，q 不是可调的。

在本非退化弧 q 不为零，原 p 也不为零。可取足够小的非负 zeta，使 (6.5) 第一行的复数非零：把 \(\bar q p\) 旋到一点的实正方向并用连续性即可。故若有人进一步断言 \(g_{1,\alpha}=0\) 于此弧，必须额外证明完整源路径项准确等于这个非零平面配对的负值。

这就是本次**具体未付残余**。已支付的双零式给 (3.4) 在边界为零；它没有把 (6.4) 的差导数形式变成同一零积分。没有把 I0 扩为完整内壁，也没有拿全壁 Green 等式替换此局部负对齐义务。

## 7. 实际层、END、源面与两端修正

### 7.1 逐图 log 整数保留

沿 alpha、sigma alpha 及产品同伦用实际 cover 提升。若图参考 \(L_{j+1}-L_j=2\pi i h_j\)，实际整数 \(n_j=(R-L_j)/(2\pi i)\) 满足 \(n_{j+1}=n_j-h_j\)。反射匹配图中整数变为 \(-n_j\)，另换参考时再减其已知整数。物理中间点的总整数由 (3.3) 固定为零，不是所有中间图的 n 都为零。

若将完整源 log 写成 \(\ell^{act}=\ell^{ref}+2\pi i m(a)\)，则
\[
 \Phi^{act}=\Phi^{ref}-\frac i2m(a)J(T_a),
 \qquad S^{act}=S^{ref}-\frac i2M,
 \quad M=\int_{\Gamma_-}m(a)J(T_a)f(a)ds_a.
 \tag{7.1}
\]
在整数分段及端点不动的每个片，(6.4) 的源势形式还须减
\[
 \frac i2 J_Q(M_wdw-M_zdz).
 \tag{7.2}
\]
M 是各实际源弧上的整数加权积分，不得一概改为整个壁的一个整数 B。端点移动时，还须加下节的源端项。实际表示的这些转换与原参考一起补回，不能借 (4.3) 的无 log 外观删除原 U 的 history。

### 7.2 两个 moving endpoint 的实算

在末端 z=b(t)，原固定 END 历史给
\[
 a_\epsilon(s_b)=F_{\epsilon,z}+\frac{i f_{\epsilon,-}}{2\tau},
 \qquad U_{\epsilon,w}=F_{\epsilon,w}.
 \tag{7.3}
\]
在初端 \(\sigma s_b=(\bar c,\bar b)\)，真实反射使
\[
 U_{\epsilon,w}(\sigma s_b)
 =\overline{F_{\epsilon',z}}-\frac{i f_{\epsilon,-}}{2\bar\tau}.
 \tag{7.4}
\]
其 fixed END 弧是原弧的实际反射，z-source 变为 w-source，符号反转；没有任意补弧或重设末端整数。

现在实际微分 (3.4) 在物理内壁的零迹。固定 Q 时 \(aJdz\) 在 S 上是闭一形式，故路径族变动只给初末端项；Q 的变动保留在核导数。得到
\[
 0=\tau a_\epsilon(s_b)+\bar\tau\overline{a_{\epsilon'}(s_b)}
 +\int_{\delta_b}a_\epsilon
     [\tau(\bar b-w)+\bar\tau(b-z)]J'\,dz.
 \tag{7.5}
\]
初端的正号来自负的路径下限加 \(U_zdz=-U_wdw\)，不能只写一个终端。代入 (7.3)，两个显式密度项正好是
\[
 +\frac i2f_{\epsilon,-}-\frac i2f_{\epsilon,-}=0.
 \tag{7.6}
\]
余下是原物理 U 的零切向导数，完全相容。这里没有通过忘记端点得到 q=0。原 R004 作用量变化也是自动端点抵消；本次不是把那项旧作用常值命名成新排除。

### 7.3 哪些源面穿越已支付

产品方形和 alpha 的内部都在 \(G\times G^*\)；只在两个规定端点接触**内壁源面**，§6 的横截极限、(7.3)–(7.4) 支付它们。外物理壁在这个原内场表示中是流体内部的真实零壁，不是内源面；因此投影穿它不允许将 U 换成外源 ii 零支。

本稿没有把外壁单层公式未经修正地沿 alpha 继续进 A。若改用那套表示，每次外源面穿越都要补其实际源弧、参考与整数；这些项不是由投影在 G 中自动消失。当前计算始终用 (6.1) 的完整原内源，第二张真实壁以其实际 Cauchy 数据和下面完整周期参与，避免作未证明的外源分支识别。

## 8. 第二张完整真实壁：实际 Cauchy 值与可用周期的抵消

在原完整外壁 \(\Gamma_+\)，原 U 两相为零，且其真实导数是 \(f_{\epsilon,+}\)。正向弧长、\(\nu_+=-i\tau_+\) 给
\[
 a_\epsilon dz=\frac i2f_{\epsilon,+}ds.
 \tag{8.1}
\]
因此本次 h 的起始物理芽具有**实际**两组 Cauchy 数据
\[
 h_\epsilon|_{\Gamma_+}=p_\epsilon,\qquad
 \partial_{\nu_+}h_\epsilon=f_{\epsilon,+}-\partial_{\nu_+}p_\epsilon.
 \tag{8.2}
\]
后一个式由平面反射的 Cauchy 数据直接算得：\((\mathcal RP)_z=\eta P\phi'\)，切向导数与 P 相同，物理法向导数为 \(-\partial_\nu P\)。没有把它换成任意初值；这正是原第二壁和原出射散射场在 h 构造中的输入。

此外，对实际物理圈 gamma，完整原源的周期为
\[
 \oint_\gamma a_\epsilon J_Qdz
    =\frac i2\int_{\Gamma_+}J((Z-a)(W-\bar a))f_{\epsilon,+}(a)ds_a
    =\frac i2 B_{+,\epsilon}(Q).
 \tag{8.3}
\]
完整 B 一般不能删为零；两壁同远场仅给 \(B_+=B_-\)。在物理 Q 上，\(B_{+,2}=\overline{B_{+,1}}\)，(3.4) 的反射组合把 (8.3) 与其相反共轭配对，恰好抵消。

平面差形式的同一圈也有准确值
\[
 \oint_\gamma\chi_\epsilon^Q
 =\varepsilon k\int_{\Gamma_+}(d\cdot\nu_+)p_\epsilon(a)
                    J_Q(a)ds_a,\qquad\varepsilon=1,-1.
 \tag{8.4}
\]
此值不预设为零。若把 alpha 改为 \(\gamma*\alpha\)，因 \(\sigma\gamma=\gamma\) 逐点成立，
\[
 \delta_{\gamma*\alpha}=(\sigma\alpha)^{-1}*\gamma^{-1}*\gamma*\alpha,
\]
所以它在 (4.3)、(6.5) 中的贡献精确抵消。对一般基于 s 的圈，仍是 (4.4) 的完整残余，而不是声称所有圈都由 gamma 生成。

若 alpha 换为 alpha*ell，(6.5) 左端的确切改变量为
\[
 \int_{I_0}\zeta(b)\bar q_-(b)
   \left[\oint_\ell\chi_1^{Q_b}
        -\oint_{\sigma\ell}\chi_1^{Q_b}\right]ds_b.
 \tag{8.5}
\]
没有理由让这一个**局部**配对为零。固定闭圈所给整个齐次函数的全壁 annihilator 不支付 (8.5) 的局部为零。原外壁实际数据给 (8.1)–(8.4)，但没有补出此原内壁开弧限制；这清楚标出了第二壁输入的已付与未付部分。

## 9. 与旧稿比较、实际失败式及等级

本次候选得到的有效新接口是 (3.3)–(3.4)：sigma 提供逆端点，显式产品同伦再支付原物理芽。它比仅断言“存在路径/端点”强，也不是 A002 已计算过的局部 Cauchy 算子或曲率强迫的重写。接着真正算出了 (5.1) 的内壁开弧值、(5.2)–(5.3) 的端点导数、(6.4)–(6.6) 的完整实际源配对及 (8.5) 的路径差。

但这没有产生新的原源不相容：

* \(\Omega_P\) 的 exactness 支付候选减法；不支付 \(\chi_P\) 的周期消失。
* U 的两个 source-face 端点密度项在 (7.6) 精确抵消；它们没有迫使 q 消失。
* h 的实际内壁迹是 (5.1)，而非 U 的零迹。若要令它为零，(6.5) 要求完整源路径项与已非零的平面局部配对负对齐；该项未被原同分支零史决定为所需值。
* 第二完整真实壁的可用原源周期 (8.3) 已代入并抵消；不能把这个抵消升级成所有实际闭圈的 (4.4) 或局部 (8.5) 为零。

MAIN ACTUAL_OVAL_COVARIANCE_002 的完整证明已核读：其固定 k 数学测试给单源矩极限 \(-\tfrac14\int q_+|\chi|^2\)，并明确仅为 D 级实际源反检查。其双源乘积零式不迫单源矩为零。本稿没有重复 B002 的乘积预算，也没有借该非零矩声称源排除。R004 的完整作用量、曲率缺陷和 characteristic 面诊断同样只保留原范围。C_REVIEW_002 的 scope note 是检查者措辞澄清；本稿不进口未经另一审查的 C9，也不把 A001 限定检查扩成 A002/本稿验收。

**唯一第一开放箭头：完整原固定平面、两套真实壁源及同一实际 S 的历史，是否对 (6.5) 和 (8.5) 的具体内壁开弧残余提供一个非自动的限制，足以与实际 collar 不相容。** 本次没有支付这个箭头。这里已支付“该分支的物理内壁迹如何算”，未支付“它必须具有导致矛盾的值”。

| 状态对象 | 本次结论 |
|---|---|
| 指定非退化实际 collar 的分支物理端点 | 支付 (3.3)、(3.4)、(5.1)，局部且路径明确 |
| 原 q 开弧配对与第二真实壁 | 完整残余 (6.5)、(8.3)、(8.5)，未被迫零 |
| 全环域单值 H2 / 全内壁迹 | 未支付、未假定 |
| S 类实际排除 / 原 mu 零质量 | 无 |
| I 级减少源排除义务 | 不主张；仍按 D 级接口计算 |
| M、一般 N2、原 CB2D | UNPROVED |
| X2 / 隐藏流体识别 | NOT_COVERED |

下一可执行计算已经具体化：给定同一实际路径族，计算 (6.4) 在 (6.5) 的完整带符号值及路径改变的 (8.5)；若要利用外壁关联，必须证明它对这些局部项的额外限制。不能再把 sigma 端点存在、局部 Cauchy构造或 (7.6) 自动微分当成该计算的替代。本稿已经把它们做完。

## 10. 复现、读取与操作状态

依次核对冻结 hash；完整微分 (2.1)/(2.3)；构造 (3.2) 的产品方形并算 (3.3) 的实际 R；保留 (4.2) 的初端项；用原解析 collar 取两个横截端点极限；展开 (6.4) 全 E/Ec/J/log；最后分别代入两个 moving endpoint 与完整外壁原源 (8.3)。附带代码仅检符号与有理系数，不是原题证明证书。

READ_LEDGER_003 区分本次全文读、旧同上下文完整读且同 hash 复用、只读 scope note，以及冻结清单的哈希检查。没有把 MAIN/A 的作者结果自动接受，也没有把 64 项冻结文件哈希检查写成全文读取。历史日期不重置当前时钟。

本次没有 memory 初始化/搜索/补写或换通道；正常数学文件不等同 native memory。没有启动模型、子 agent、验证器，也没有操作 Goal/Git/服务/权限/共享配置。所有 001/002 和冻结首报保持原字节；只新增自己的 003 文件。没有完整原题 blueprint，不调用整题服务。只结束 B 本子回合，不结束 R009、不自动下一轮。

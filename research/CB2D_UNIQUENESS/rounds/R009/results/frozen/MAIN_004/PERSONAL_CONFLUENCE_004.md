# R009 MAIN004 — 同一实际反射路径的三种源表达与分片预算

2026-10-19，本次实际第四子回合合流。原 main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf；problem cb2d/CB2D-R001-20261016；activation CB2D-R009-20261019T044601Z-54288054。RH_MODE=RETHLAS_ONLY，requested gpt-6-astra/ultra，backend weights UNKNOWN。T0=2026-10-19T04:46:01.745453Z，HARD_END=2026-10-19T10:46:01.745453Z，未重置。

**CHECKPOINT；D / AUTHOR_RESEARCH。** 本稿是主控亲自计算的第四次合流，不是三位作者一致所构成的独立审查。没有新 I/S/T 级实际源排除，没有减少原 mu 的实际到达类。建议有界冻结本条反射运输排除路线；不是本 main 操作整轮关闭。正在运行而未递送的两份定向首报保持 PENDING。

## 1. 固定输入、假设与准确增量

本次全文读完 A003、B003、C003 的实际证明，并全文重读 MAIN003。三个交付 proof 的 SHA256 分别为：

- A003：6180f34b6b086d16cd07b537a874bdebb470ac6ea590b4fdb4e1636e38e62bd0。
- B003：d07164cb06cc4fd94f4f27d7e6bffdc66e770d22c3d0b9d50d723cdf7de6cffe。
- C003：3a1ccdf47932c9385834f65070145773fa6f53b4adf1f9430f15f10b7be6a852。
- MAIN003：25da61f1b1e44d9f2e3f05c876ef7648ff6af31642e23a5be669c4aa83701ea9。

14 份本次交付文件已逐一核对 INPUT_BINDING 的字节数及 SHA256；作者 ledger 是其实际读取范围证据，不使其中所有文件成为本 main 新读证明。manifest 的外部 source 路径仅作元数据，不访问。具体新读、相同 hash 旧全文复用及 metadata 范围另存 READ_LEDGER_004。

以下条件性假设原严格嵌套等数据对。记 A=D_+\setminus cl(D_-)，G=R²\setminus cl(D_-)，内障碍原总场 U=p+s 在两完整真实壁上为零。u_1=U，u_2=U#；f_{1,j}=q_j，f_{2,j}=\bar q_j，j=-,+。两相是同一个原内场的交换共轭复化，不是 X2 中可任意认同的两实际场。

固定原
\[
 \kappa=k^2/4,\quad \lambda={ik\over2}(d_1-id_2),\quad
 \eta={ik\over2}(d_1+id_2),\quad\lambda\eta=-\kappa,
 \quad P_\epsilon(z,w)=e^{\lambda_\epsilon z+\eta_\epsilon w},
 \quad(\lambda_2,\eta_2)=(-\lambda,-\eta).                 \tag{1}
\]
原 S、规范 R、原 disk 覆盖及原角测度 mu 均不变。实际反射 sigma 交换坐标共轭，R(sigma s)=bar R(s)，固定外壁物理卵形逐点。

本次限定对象是一条**已经给出的**有限实际路径 alpha:s0→s，留在 S 原产品域，避开所用坐标临界点。最后取已经实现且满足 R007 B002 准确非退化条件的 collar 的紧正规子弧；相应两端图和物理继续使用其原限定范围。不由正测集推出整源弧，不把这一条件子类等同全部 Mixed。

003 真正新支付的是：两个不同逆截面配合
\[
 \delta_\alpha=(\sigma\alpha)^{-1}*\alpha:\sigma s\longrightarrow s       \tag{2}
\]
能够给同一原物理芽及上述源面极限。非局部反射的一般构造不是本轮文献首创。本次004新增的是这些已写出的公式之间的精确差项、同圈/不同根的源差，以及分片预算的方向与残余抵消检验；仍是 D 级诊断。

## 2. 原物理芽和实际层：重新计算承重连接

对评价变量 X=(Z,W)，令 J_X(t)=J((Z-z_t)(W-w_t))，其中
\[
 J(v)=\sum_{m\ge0}{(-\kappa v)^m\over(m!)^2}.
\]
完整内源
\[
 \mathscr S_\epsilon(z,w)=\int_{\Gamma_-}f_{\epsilon,-}(a)
       \Phi_\epsilon(t_a,\ell_a)ds_a=P_\epsilon-u_\epsilon,\qquad
 \Phi_\epsilon=E_\epsilon-{J\ell_a\over4\pi},
 \quad E_2=E_1-iJ/2,                                      \tag{3}
\]
\[
 t_a=(z-a)(w-\bar a),\qquad
 \ell_a=R+l_a(z)+l_a^*(w).
\]
所有 E/Ec/J/log、实际源及正则余项完整保留。完整核满足齐次 PDE；不能只保留 log 核来证明它。

对任何完整齐次场 v，直接计算
\[
 \omega_{v,X}=J_Xv_z\,dz-v(Z-z)J'_X\,dw,\qquad
 d\omega_{v,X}=(vJ_{X,zw}-J_Xv_{zw})dz\wedge dw=0.          \tag{4}
\]
在 S 上 u_epsilon=0，故其拉回为 J_X a_epsilon dz，其中 a_epsilon=(u_epsilon)_z 是 ambient 导数。

起端截面 i(W) 满足 w_i=W；终端截面 f(Z) 满足 z_f=Z，不强迫两者来自同一个全局逆图。保持实际中段及其同伦，得到
\[
 H_{\alpha,\epsilon}(X)=\int_{\delta_X}J_Xa_\epsilon dz.
\]
一阶移动端点为
\[
 H_Z=a_f+\int_\delta a_\epsilon(W-w)J'_Xdz,\qquad
 H_W=-a_i{dz_i\over dW}+\int_\delta a_\epsilon(Z-z)J'_Xdz.  \tag{5}
\]
混合微分的额外端点含 W-w_i 或 Z-z_f，才为零，故 H_ZW=-kappa H；不能删去 (5) 的一阶端点。

为识别物理芽，产品方形 (r,t)↦(z_delta(r),w_delta(t)) 留在 G×G*。其对角路径可在此方形内同伦为先水平、后竖直；方形单连通，全部非零源乘积沿实际起始 lift 唯一提升。闭形式 (4) 沿该折线积分给目标 v 减起点 v；起点 u=0。

实际层必须另核。令
\[
 A_z=\int_\alpha{dz\over z-a_0},\quad
 A_w=\int_\alpha{dw\over w-\bar a_0},\quad
 R_s=R_0+A_z+A_w.
\]
中心物理目标 X=(z_s,bar z_s) 的水平终点 lift 是
\[
 R_X=\overline{R_s}+A_z-\overline{A_w}
     =R_0+A_z+\overline{A_z}=\log|z_s-a_0|^2.             \tag{6}
\]
没有另选整数；所有真实绕行在这一等式中抵消。加上规范单值源比值 log，可识别每一个 ell_a 的物理值，不只是 e^R。附近 lift 差为局部常整数，中心相等故芽相等：
\[
 \boxed{H_{\alpha,\epsilon}(X)=u_\epsilon^{phys}(X).}      \tag{7}
\]
方形只在原产品源域，不在 S 内填洞；(7) 也不产生任意物理路径的 S 提升。

对所选正规紧子弧 I，最后端点 s_b=(b,c) 及 sigma s_b 都有已付局部继续，可按实际横向端段取极限：
\[
 H_{\alpha_b,\epsilon}(b,\bar b)=0.                       \tag{8}
\]
沿该路径展开核时，单层 log 的绝对源积分有界，一阶 Cauchy 因子的源绝对积分为 O(1+|log r|)，再沿横向 r 积分有限。中段紧且与源分离。因此本次值积分及其一次源交换在固定路径/固定紧子弧成立；没有获得所有到达、所有层或原 mu 的统一可积界。

原 END 公式仍为
\[
 F_{\epsilon,t}=\mathcal X_{\epsilon,0}
       -{i\over2}\int_t^T J_s f_{\epsilon,-}ds
       +{i\nu\over2}B_{\epsilon,-},\quad
 a_\epsilon(s_b)=F_{\epsilon,t,z}+{if_{\epsilon,-}\over2\tau}.       \tag{9}
\]
T 固定、nu 实际、两相同规。反射初端的负号恢复
\[
 H_W=\overline{a_{\epsilon^*}(s_b)}
       +\int_\delta a_\epsilon(Z-z)J'_Xdz.
\]
物理法向数据给
\[
 \int_\delta a_\epsilon(\bar b-w)J'_Xdz=-F_{\epsilon,t,z},
 \quad
 \int_\delta a_\epsilon(b-z)J'_Xdz=-\overline{F_{\epsilon^*,t,z}}.    \tag{10}
\]
全切向微分中的 +if/2 与 -if/2 相消；两个正常导数各保留所需半项，重建原 q_-，不是 q_-=0。这里使用的是完整实际 q，不是 F_z 代替 a。

## 3. A、B、MAIN 三式在同一 delta 上的准确差

为免把边界式误用于邻域，分别定义两个**路径项**：
\[
 W_\epsilon(X)=\int_\delta J_X\mathscr S_\epsilon
                         (\eta_\epsilon dw-\lambda_\epsilon dz),
\]
\[
 D_\epsilon(X)=\int_\delta J_X
          [(\mathscr S_\epsilon)_w dw-(\mathscr S_\epsilon)_z dz],
 \quad
 I_\epsilon(X)=\int_\delta P_\epsilon J_X
                         (\eta_\epsilon dw-\lambda_\epsilon dz). \tag{11}
\]
因为同一路径在 S，P=mathscr S，所以 W=I。另一方面
\[
 (\mathscr S_\epsilon)_w dw-(\mathscr S_\epsilon)_z dz
 -\mathscr S_\epsilon(\eta_\epsilon dw-\lambda_\epsilon dz)
 =-(u_\epsilon)_w dw+(u_\epsilon)_z dz=2a_\epsilon dz,     \tag{12}
\]
最后一步用了 d(u_epsilon|S)=0。于是主控亲算的逐式关系是
\[
 \boxed{D_\epsilon-W_\epsilon=2H_{\alpha,\epsilon}
                         =2u_\epsilon^{phys}(X).}        \tag{13}
\]
这是真实原 U 的积分，不是可省掉的正则误差，也不是 h 的积分。

MAIN 的校正及正确的两种邻域表达为
\[
 h_{\alpha,\epsilon}=u_\epsilon^{phys}+P_\epsilon+I_\epsilon
       =P_\epsilon+u_\epsilon^{phys}+W_\epsilon
       =P_\epsilon-u_\epsilon^{phys}+D_\epsilon.          \tag{14}
\]
A 的 Phi 加权式和 B 的 Phi 导数式在物理零壁上因此完全吻合：
\[
\begin{split}
 g_{\alpha,\epsilon}(b)
 &=p_\epsilon(b)+W_\epsilon(b)
  =p_\epsilon(b)+D_\epsilon(b)\\
 &=\int_{\Gamma_-}f_{\epsilon,-}(a)
       \left[\Phi_\epsilon^{phys}(b;a)
        +\int_{\delta_b}\Phi_\epsilon(t;a)J_b
                    (\eta_\epsilon dw-\lambda_\epsilon dz)\right]ds_a\\
 &=p_\epsilon(b)+\int_{\Gamma_-}f_{\epsilon,-}(a)
       \int_{\delta_b}J_b(\Phi_{\epsilon,w}dw-\Phi_{\epsilon,z}dz)ds_a .
\end{split}                                                     \tag{15}
\]
第二行用了完整单层的物理连续迹 mathscr S^phys(b)=p(b)，即原 Sq=p。不能离开物理零壁后仍原封不动使用这行：正确邻域式是 (14)。这就是“三式相等”的准确范围，不是新增源排除。

为核对 B 的导数没有删项，
\[
 \Phi_wdw-\Phi_zdz
 =\left(E_\epsilon'-{J'\ell_a\over4\pi}\right)
       [(z-a)dw-(w-\bar a)dz]
  -{J\over4\pi}\left({dw\over w-\bar a}-{dz\over z-a}\right).       \tag{16}
\]
整 E'、J'ell 及两个 Cauchy 项都在。若 ell_act=ell_ref+2pi i m_a(t)，加权核须补
\[
 -{i\over2}\int_\delta m_a(t)J(t_a)J_X
                      (\eta_\epsilon dw-\lambda_\epsilon dz),
\]
导数核则补完整参考变化的
\[
 -{i\over2}J_X\{(\mathcal M_f)_w dw-(\mathcal M_f)_z dz\}.
                                                                  \tag{17}
\]
此处 mathcal M_f 是实际分段整数/源弧的完整积分；跨图还须连接实际 END、参考及端点，不能把 m_a 预先设成同一个全壁常数。使用规范 (3) 时这些项已包含，不另加两遍。

**换序限制。** (15) 的值积分在 §2 的固定紧范围合法。对正常导数及源面对角 Cauchy 边界值，先在截断路径/离壁评价点求导、完整积分，再取已经有的实际一侧迹；不得声称每个展开后的边界 Cauchy 双积分都绝对可积。必要时保留其 PV/一侧极限和 (9) 的半项。本文后面“完整源代入法向跳”采用这个顺序。

## 4. 真实第二壁和单位平面在哪里进入

原外壁提供物理起始芽和完整 Cauchy 数据
\[
 a_\epsilon dz|_{\Gamma_+}={i\over2}f_{\epsilon,+}ds,\qquad
 h_\epsilon|_{\Gamma_+}=p_\epsilon,\quad
 \partial_{\nu_+}h_\epsilon=f_{\epsilon,+}-\partial_{\nu_+}p_\epsilon.
                                                                  \tag{18}
\]
q_+ 是第二件原障碍的真实密度；不与 q_- 相同。

共同外域的复开片确有两套完整源
\[
 P_\epsilon-u_\epsilon=\int_{\Gamma_-}\Phi_\epsilon f_{\epsilon,-}
                      =\int_{\Gamma_+}\Phi_\epsilon f_{\epsilon,+}.
\]
但沿 alpha 跨外源面以后，外源表达必须写成
\[
 \mathscr S_+^{cont}=\mathscr S_+^{ref}+\mathcal H_+^{path},
 \quad a_\epsilon=\lambda_\epsilon P_\epsilon
      -\partial_z\mathscr S_+^{ref}-\partial_z\mathcal H_+^{path}.    \tag{19}
\]
实际源弧、参考变化、END、半场及整连接全部留在 H_+^path。外壁材料内的零延拓支不是原环域 U。本稿没有在原产品域之外免费替换整个 delta 的源表达。

单位 p 通过确定的两组 lambda,eta、完整 P 项和 (18) 进入；从而反射余项确是
\[
 \beta_{\epsilon,X}=P_\epsilon J_X
                         (\eta_\epsilon dw-\lambda_\epsilon dz),
 \quad
 d_t\beta_{\epsilon,X}
 =P_\epsilon[-2\kappa J_X-
  \{\eta_\epsilon(W-w)+\lambda_\epsilon(Z-z)\}J'_X]dz\wedge dw.      \tag{20}
\]
在 z=Z,w=W 该系数是 -2kappa P≠0。普通平面的 Cauchy 形式闭合，不意味 (20) 闭合。产品同伦只给额外体积分；即使其拉回曲线为零，也不能擦掉环境二形式。沿实际产品三角形，
\[
 \mathcal R_\alpha P(X)
 =P(i)+P(f)-P(X)-\int_{\triangle_\delta}d_t\beta_X.        \tag{21}
\]
这重建了 C(18) 的方向：三角形边界是先水平后竖直减 delta，两个折段的 J=1。没有把这一体项计作另一个已被源迫零的量。

## 5. 同末点闭圈、不同根及物理 gamma：分别计算

### 5.1 同一实际末点和芽

若 alpha' 与 alpha 只差实际同端点圈 ell，则
\[
 j_\epsilon(X)=h_{\alpha',\epsilon}-h_{\alpha,\epsilon}
   =\oint_{\ell-\sigma\ell}\beta_{\epsilon,X}.            \tag{22}
\]
这在 X 中整且齐次。对于原总场却有
\[
 \oint_{\ell-\sigma\ell}J_Xa_\epsilon dz=0,                \tag{23}
\]
因为两次 (7) 是同一物理芽；固定紧圈积分整，局部相等可延为整等式。不能用 (23) 令 (22) 为零。

(12) 给同一实际圈上的完整源实现
\[
 j_\epsilon
 =\int_{\Gamma_-}f_{\epsilon,-}(a)
     \oint_{\ell-\sigma\ell}\Phi_\epsilon J_X
                         (\eta_\epsilon dw-\lambda_\epsilon dz)ds_a
 =\int_{\Gamma_-}f_{\epsilon,-}(a)
     \oint_{\ell-\sigma\ell}J_X(\Phi_wdw-\Phi_zdz)ds_a.     \tag{24}
\]
两个核的源积分差是 (23) 的两倍，故为零；这不是每个 a 的核点态相等。不得去掉实际 f 后强化成自由密度定理。

固定圈的法向跳核只有评价导数：
\[
 j_Z=\oint_{\ell-\sigma\ell}P_\epsilon(W-w)J'_X
                   (\eta_\epsilon dw-\lambda_\epsilon dz),
 \quad
 j_W=\oint_{\ell-\sigma\ell}P_\epsilon(Z-z)J'_X
                   (\eta_\epsilon dw-\lambda_\epsilon dz).       \tag{25}
\]

### 5.2 同物理投影、不同实际根

若 s,s' 的 z 坐标相同但根不同，保留真实连接 lambda_Z:f(Z)→f'(Z) 及其反射连接 sigma lambda_W:i(W)→i'(W)。路径差是
\[
 j_\epsilon(X)=\int_{\lambda_Z}\beta_{\epsilon,X}
                    -\int_{\sigma\lambda_W}\beta_{\epsilon,X}.    \tag{26}
\]
不是固定闭圈，不声称整 C²。令
v_f=P(f)(eta phi'_f-lambda)，c_i=P(i)(eta-lambda psi'_i)，则
\[
\begin{split}
 j_Z&=v_{f'}-v_f+
   \left(\int_{\lambda_Z}-\int_{\sigma\lambda_W}\right)
       P(W-w)J'_X(\eta dw-\lambda dz),\\
 j_W&=-(c_{i'}-c_i)+
   \left(\int_{\lambda_Z}-\int_{\sigma\lambda_W}\right)
       P(Z-z)J'_X(\eta dw-\lambda dz).
\end{split}                                                     \tag{27}
\]
法向为 n j_Z+bar n j_W。这里使用复杂坐标 Z=x+iy,W=x-iy 的实际单位法向，不多乘2。

在共同合法评价邻域，两条原总场积分都等于 u^phys，故对应相对路径积分的 H 差为零。于是 (24) 的两种源表示仍在该邻域相等；求导必须连同 (27) 的移动端点，不允许把相对路径改称整周期。没有使用有限全局支数、proper 或任意路径返回。

### 5.3 已知物理外壁圈 gamma

sigma gamma=gamma 按行走参数逐点成立，故它在 (22) 的反射差中恰为零。单圈却有
\[
 \oint_\gamma J_Xa_\epsilon dz={i\over2}B_{\epsilon,+}(X),\qquad
 B_{\epsilon,+}=\int_{\Gamma_+}J_X f_{\epsilon,+}ds
              =\int_{\Gamma_-}J_X f_{\epsilon,-}ds.       \tag{28}
\]
最后的全壁关系因 J_X 是关于真实源变量的整齐次测试，由原环域 Green 得出，保留全部共振。

这里实际逐项核算还给
\[
 \boxed{\oint_\gamma J_X[
  (\mathscr S_\epsilon)_w dw-(\mathscr S_\epsilon)_z dz]
       =\Pi_{\gamma,\epsilon}(X)+iB_{\epsilon,+}(X),}
 \quad
 \Pi_{\gamma,\epsilon}=\oint_\gamma\beta_{\epsilon,X}.    \tag{29}
\]
因此**单圈**的导数源式与加权源式差不为已证零；仅反射匹配差或物理零壁 delta 的对应差为零。把 (15) 的边界相等偷换到任何圈会漏掉 iB_+。

C 的单圈公式符号正确：
\[
 \Pi_{\gamma,1}(X)=k\int_{\Gamma_+}(d\cdot\nu_+)pJ_Xds.    \tag{30}
\]
在物理 X，以 J 的完整角积分表示，散度计算给密度
\[
 {ik^2\over2\pi}(1-d\cdot\theta)
                  \int_{D_+}e^{ik(d-\theta)\cdot a}da.    \tag{31}
\]
体积分在 theta=d 为正面积，故邻近非零；完整角 Fourier 展开中每阶 J_n(kr) 的首个非零幂项说明该整场不恒零。这只是原 k 的数学表示。另一相相应交换且 Pi_gamma,2=-bar Pi_gamma,1 于物理评价。**这并不证明任何反射差非零**：gamma-sigma gamma=0 已经精确消去了它。将已知 gamma 插入 alpha 没有产生新的不相容返回；其它圈尚无这样的计算结论。

## 6. C(33)–(35) 的分片 Green：方向、覆盖和全部源

现在作用户指定的具体跨稿检验。条件性给定真实物理区域 Omega 的有限不交 Lipschitz 分片，每片选择上述某一实际继续分支 h_r，具所需 H²/迹；原 u_b 在真实环域内是同一光滑物理场。**不声称这种分片覆盖整个 A 已经构造。** 投影自交的参数管不能直接当单值 H² 域；可在实际重合邻域选择片和支，所有选择界面必须留下。若仅有抽象有限贴片链，先在其中确实合法的物理子片逐片应用，不能把链的重叠面积多算成环域。

界面 C 的 n 从 L 指向 R，明确固定
\[
 j=h_L-h_R,\quad j_n=\partial_nh_L-\partial_nh_R,\quad
 \mathcal B_b(j)=j\,\partial_nu_b-u_b j_n.
\]
每片计算
\[
 \int_{\partial\Omega_r}
       (h_r\partial_nu_b-u_b\partial_nh_r)ds
       =-\int_{\Omega_r}u_b\,Lh_r\,dx,\quad L=\Delta+k^2. \tag{32}
\]
左右两片相加正好给 mathcal B_b(j)，不是它的负号。材料法向下外壁贡献 +h f_{b,+}，内壁贡献 -h f_{b,-}。若所有真实壁均覆盖且外壁分支与起始芽相同，得到
\[
 \boxed{\int_{\Gamma_-} f_{b,-}g_\epsilon ds
     =C_{b\epsilon}
      +\sum_C\int_C\mathcal B_b(j_\epsilon)ds
      +\mathcal E_{b\epsilon}
      +\sum_r\int_{\Omega_r}u_b Lh_{\epsilon,r}dx,}
                                                                  \tag{33}
\]
其中 C_{bε}=int_Gamma+ f_b,+ pε；E 是所有剩余人工边界/洞边的同一 h∂nu_b-u_b∂nh 项，法向为各片的实际外法向。若只覆盖部分壁，(33) 的真实壁积分也只能取被覆盖部分，不能保留整壁 C 常数冒充已付。

在无其它边界、各片齐次且 b=2,epsilon=1 时，(33) 正是 C003(33)：
\[
 \int_{\Gamma_-}g_1\bar q_-=-\overline{F(d)}
       +\sum_C\int_C(j_C\partial_n\bar U-\bar Uj_{n,C}).    \tag{34}
\]
所以其原限定方向无断裂。MAIN003(6.5) 的方括号未明确左右约定：若保持那里 J=u_b[∂nh]-[h]∂nu_b 的写法，其“+J”必须把 [h] 定义为 R-L 才与 (33) 一致；若采用本稿 L-R，便应使用负的该 J。旧字节保留，本稿以 (32)–(33) 明确约定，不能将含混记号作为另一条已审公式。洞边项同理必须连同采用哪一种 Green 被积式核对。

若截断/拼接 chi h，L(chi h)=2grad chi·grad h+(Delta chi)h；这些体项也在 (33)，不因原片中 Lh=0 消失。一般 ph 仍有 L(ph)=4eta p h'，没有因拉回 S 而去掉它。全部共振核 e∈ker(-Delta_A^D-k²) 保留；若改用 bar e 作测试，同样得到其完整壁/割线/体项相容式，不借非共振逆。

完整源代入由 (24) 或 (26) 给
\[
 j_\epsilon(X)=\int_{\Gamma_-}f_{\epsilon,-}(a)
            \mathcal K_{\Delta,\epsilon}(X;a)ds_a,        \tag{35}
\]
\[
 \mathcal K_{\Delta,\epsilon}
 =\left(\int_{\delta_L(X)}-\int_{\delta_R(X)}\right)
       \Phi_\epsilon(t;a)J_X(t)(\eta_\epsilon dw-\lambda_\epsilon dz).
\]
同末点圈用 (25)；不同根用 (27)，全部端点项同时微分。以离源截断先算，
\[
 \mathcal B_b(j_\epsilon)
 =\int_{\Gamma_-}f_{\epsilon,-}(a)
  [\mathcal K_{\Delta,\epsilon}\partial_nu_b
                  -u_b\partial_n\mathcal K_{\Delta,\epsilon}]ds_a. \tag{36}
\]
到源壁的极限按 §3 的先积分后取完整迹进行，不用未证明的逐项绝对 Cauchy 换序。Phi 的实际 m_a、END 变化和 E/Ec 全含在 (35)；采用参考时 (17) 的对应变化及其端点仍要加回。至此 C(35) 并非一个未定义的“缺陷”代号，而是具体原源值跳与法向跳；但尚未给其符号或为零。

## 7. 实际测试跨稿残项能否强迫不相容

本次执行了下列两项具体连接检验，不把它们留成计划。

### 7.1 同端点周期的全两壁配对

(22) 的 j 是整个齐次场。对原真实环域用 u_b 的全部零壁、完整实际 f_b，直接得
\[
 \int_{\Gamma_-}f_{b,-}j\,ds
       -\int_{\Gamma_+}f_{b,+}j\,ds=0.                   \tag{37}
\]
代入 (24) 完整写为
\[
 \int_{\Gamma_-} f_{\epsilon,-}(a)
 \left[
 \int_{\Gamma_-} f_{b,-}(x)\mathcal K_{\ell-\sigma\ell}(x;a)ds_x
 -
 \int_{\Gamma_+} f_{b,+}(x)\mathcal K_{\ell-\sigma\ell}(x;a)ds_x
 \right]ds_a=0.                                        \tag{38}
\]
这里两真实壁及两相均已进入；不把 f_{b,+} 与 f_{b,-} 当同一密度。对于紧内部圈，固定源 a 的路径一形式与评价变量无关，J 整且齐次，故该核本身也是整齐次测试，内层正是既有全壁 annihilator。这不是新的非自动原源限制。

(37) 不给单独内壁项零，更不给仅在 I 上配对为零。即使额外令反射周期在外壁为零而可唯一延为零，那只是该分支差为零，校正的原迹 g 仍未成为零。不能从消除一个分支差跳到消除原 g。

### 7.2 不同根/局部分支的界面预算

不同根 j 只在实际重合邻域齐次，不能用 (37)。选其中一个确有合法分支的物理子片 Q，则
\[
 \int_{\partial Q}(j\partial_nu_b-u_b\partial_nj)ds=0.    \tag{39}
\]
将一片的 h 替换为 h+j 时，其真实壁贡献的变化、界面贡献变化及人工边界贡献，恰按 (39) 平衡。这是把 (27) 的全部法向端点真的代入预算后的结构，不是宣称周期零。

更明确：把 partial Q 分成真实外壁、内壁、内部界面及其它边界，(39) 给
\[
 \Delta\{\int_-f_b g-\int_+f_b h\}
   =\Delta\{\sum_C\int_C\mathcal B_b+\mathcal E\}.         \tag{40}
\]
对 (35) 先在紧子片代入再交换积分，左右每项都含同一个原 f_{\epsilon,-}(a) 和完整 K_Delta 的相同 Green 流；源面极限用完整迹。因而局部换支、相对端点及 cut 项补回得精确一致。不存在一个已付条件使右边全部为零而左边为非零原光学量。把实际投影管当全环域，或漏掉任一 j_n/端点/人工边界，才会伪造这样的矛盾。

给路线最强的额外有利假设——全环域单值 H² 且全部跳和人工边界消失——(33) 仍仅给
\[
 \int_{\Gamma_-}f_{b,-}g_\epsilon=C_{b\epsilon},\qquad
 (C_{b\epsilon})=
 \begin{pmatrix}-F(-d)&-F(d)\\
 -\overline{F(d)}&-\overline{F(-d)}\end{pmatrix}.          \tag{41}
\]
原单位平面的规范 Im F(d)=||F||²/(8pi)>0，两个前向项不为零；但代入 g=p+I 及原全壁 p 相容式，仅得
\[
 \int_{\Gamma_-}f_{b,-}I_\epsilon=0,                     \tag{42}
\]
不等于 g=0。完整两相条件不使 I 与 f 的配对成为模平方。对仅所选紧弧的截断配对，补集和人工边界仍在，不能从 (42) 推局部版本。这个“即使赠予全局继续也只有相容预算”的计算，是有界冻结的数学理由之一。

## 8. 与实际单源矩非零的接口：没有合法对角收缩

MAIN002 的 ACTUAL_OVAL_COVARIANCE 全文再次核算，当前仍 D 作者命题，专门审查首报尚未提供。本次不再造矩。原固定 k 的旧准确结论是
\[
 \mathcal Q_\epsilon(x,y)
 =\int_{\Gamma_-}f_{\epsilon,-}(a)G(a,x)\overline{G(a,y)}ds_a
  -\int_{\Gamma_+}f_{\epsilon,+}(a)G(a,x)\overline{G(a,y)}ds_a,
\]
\[
 \lim_{N\to\infty}N^2\iint g_N(x)\bar g_N(y)\mathcal Q_\epsilon(x,y)
       =-\tfrac14\int_{\Gamma_+}f_{\epsilon,+}|\chi|^2\ne0
                                                                  \tag{43}
\]
对适当数学测试 chi；原 k、q、入射不变。它有一个源变量 a。

本次实际内壁局部配对却是
\[
 \int_I\zeta(b)\bar q_-(b)g_1(b)ds_b
 =\int_I\zeta\bar q_-p
  +\int_{\Gamma_-}q_-(a)\int_I
       \zeta(b)\bar q_-(b)\mathcal K_{\alpha_b,1}(b;a)ds_bds_a.     \tag{44}
\]
这是两个独立实际源变量 a,b，不是 (43)。即使使用 (13)、换成导数核、再把源式相乘，源计数不变；不会产生 delta(a-b) 所需的对角收缩。 (38) 也保持两个源变量，并且其内层本就是整齐次测试 annihilator。

物理外壁零式只有 I_-=I_+=p，故其 tensor 积 I_-(x)bar I_-(y)-I_+(x)bar I_+(y)=0。它与 (43) 的非零值相容。当前无一个合法式将 (44) 或 (38) 等同 (43) 或迫 mathcal Q=0。完整源和单位 p 已用于这项检验；结论是所需桥未支付，不是对原物理问题构造了反例。

## 9. 精确裁决、第一开放箭头与唯一决定

本次未发现 A/B/C 的有限路径物理连接在已写假设内出现新的源项断裂。它们用前缀粘合或产品方形分别描述同一限定结论；本 main 的重算不构成新非作者验收。A 的加权核式和 B 的导数核式只有在完整 (13) 配合物理壁值后才相等；C 的全域预算是条件式，正常跳和其它边界不可删。MAIN003 的未指定跳方向在 §6 明确，旧文件不回写。

**第一明确失败推断：**
\[
 H_{\alpha,\epsilon}|_{\Gamma_-}=0
 \ \Longrightarrow\ h_{\alpha,\epsilon}|_{\Gamma_-}=0
\]
没有成立。实际差是完整原平面反射 P+I，已具体算出 (15)，其一切已执行的源/返回/分片插入只到 (37)–(42)，不把它消去。

**唯一目标第一开放箭头：原固定单位平面、两完整实际源及同一 S 的全历史，对 (15)/(24)/(26) 的真实校正迹和路径差给出超出 (33)–(42) 自动预算、且与两壁不相容的约束，从而排除已实现的有限层非退化 collar。**

**唯一下一决定：将本条“反射双端点运输推出原源排除”路线有界冻结为 D 级 CHECKPOINT，交外层保留精确稿并按真实后到定向报告处理其限定范围；不再把该路线的端点微分、换支预算或 tensor 重写作为新攻击。** 理由是已亲算付清物理芽连接，继而核算完整源差、实际圈、移动相对根及分片法向跳；已知圈在反射差中相消，其余局部差只产生相容预算；即使额外赠予全域继续仍只有 (42)。目前收到的完整材料没有提供另一项能让这些明确残项取不相容值/符号的可执行原源输入。未知并未标为数学不可能；新实质输入可另行判断，但本稿不请求自动下一轮、不给整轮控制决定。

| 对象 | 本次准确状态 |
|---|---|
| 有限层 Delta非零实际 collar | 有限路径物理芽、局部原源迹及双端跳重建；未排除，原 conditional 正 mu 下界不变 |
| 有限层奇异/非正规 Mixed | 未新增一般继续、唯一性或普通 mu 零质量；whole OPEN P_hist 不变 |
| finite-base 高层 / 角点 / 坐标无穷尾 | 旧有限范围保持；无新增 proper、全局有限支、普通质量或加权尾结论 |
| R005 C | 仅其同源、同 S、原 mu 条件正 Mixed 的既有 scoped AUDIT_FINDING_ONLY；未重审十九前件 |
| M / 一般 N2 / 原 CB2D | UNPROVED |
| X2 | NOT_COVERED，隐藏流体两实际场不得识别 |
| I / S / T | 本次均无新增；实际类排除数0 |
| 本稿与三份003新推导 | D / AUTHOR_RESEARCH；不是独立审查 |
| MAIN002 covariance、B003 两项新定向审查 | 本次尚未收到首报，PENDING；不是完整 M/N2 全链审查 |
| C_REVIEW002 | 仅原固定 A001 的 D 级 scoped 检查及其措辞补记；新增 C9 不继承独立认可 |
| 整题验证 / Lean | NOT_COVERED；没有完整原题 blueprint，没有调用服务 |

## 10. 依赖、复现与保存边界

复现顺序：核对固定哈希；按 (4)–(7) 计算实际 log；按 (9)–(10) 保留两端半项；直接展开 (12) 得2U差；分开检查同端点(22)、不同根(26)和物理gamma(28)–(31)；用固定 L-R 约定逐片核对(32)；源代入先截断后取完整迹；最后检验(37)–(44)的两个源变量和未消边界。没有数值物理优化或新外部定理。

R007 B002/R1、R002 S/full source、R005及R008限定结论只依已有同上下文全文记录及本次相同 hash 复用，未声称新审其所有祖先。本次全文重读的原题及 R001 归一化正文只使用所列完整源/光学常数，不导入其其它历史证明作为新前件。外部文献短记仅筛查条件；未访问或导入新外部承重定理，也不声称非局部反射一般构造首创。

沿用本地 direct-proving 与 identify-key-failures 的推导/失败归纳。当前用户明确禁止 memory/search 重试，故未调用这些操作，没有补写旧 memory；本地文件不是 native memory 成功。未开模型、子 agent、验证器，未操作 Goal/Git/服务/权限。001–003 和所有冻结对象不改。本次返回只结束004数学子回合。


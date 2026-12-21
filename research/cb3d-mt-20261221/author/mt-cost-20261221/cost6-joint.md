# 同一壁同时支付每个方向的正临界权

以下是 square 第 1 节和第 2.2 节的替代构造，仍然使用原题每个指定的 \(2\)-进方向、真实两端点和波数 \(K=1\) 的完整 (L3)。不同方向将大量使用同一段 \(s^2\) 整数；以 \(t^2\) 的半平面有理插值同时区分它们。这里 \(t,s\) 为倒置空间的坐标，\(x\) 是镜面法方向，\(a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2\)。

## 1. 同时的无限清单与承重有限块

用 arbitrary 的记号
\[
 \lambda_m=\pi/[12(m+1)],\quad \gamma_m=\sin\lambda_m,\quad
 c_m=\cos\lambda_m,\quad \psi_m=\arcsin(c_m/\sqrt2),\quad
 \alpha_m=\frac{\pi}{2\psi_m},\quad \kappa_m=c_m^2/\gamma_m^2 .
\]
有 \(2<\alpha_m\le\alpha_0<3\)，
\(\alpha_m-2\le C/(m+1)^2\)，
\(\gamma_m\asymp (m+1)^{-1}\)，
\(\kappa_m\asymp(m+1)^2\)。
取充分大的固定正整数 \(M\)，**独立于小尺度 \(r\)**。定义组
\[
                i=(n,m),\qquad
        n\ge e^{M^2},\qquad 0\le m\le(\log n)^{4/5},\qquad n,m\in\mathbb Z .        \tag{J1}
\]
每个方向包含所有足够大的整数 \(n\)，每个 \(n\) 对应的方向集记为 \(I_n\)。

取 \(r>0\) 足够小，\(rD\le1\)。在 \(j=2^m(2\ell-1),\ \ell\ge1\) 中取最接近正实数
\[
                     \frac12\left(\frac{\sqrt n}{r\gamma_m}-D\right)^3
\]
的整数，等距时取较小者，记 \(j_i\)。取原观测点
\[
 \rho_i^\pm=r(D+(2j_i+v)^{1/3}),\quad
 X_i^\pm=P+(r/\rho_i^\pm)e_m,\qquad v=0,1 ,
\]
依次为负、正端点，\(e_m=c_m e_t+\gamma_m e_s\)。记
\[
 w_i^\pm=\gamma_m^2(\rho_i^\pm)^2,\qquad
 \rho_i=\rho_i^-,\qquad \Delta_i=\rho_i^+-\rho_i^- .
\]
则
\[
 \begin{split}
 |w_i^\pm-n|&\le C r^3 2^m\gamma_m^3/\sqrt n
                         \le C r^3 n^{-1/4},\\
 \rho_i&\asymp\sqrt n/\gamma_m,\qquad
 j_i\asymp n^{3/2}/(r\gamma_m)^3,\qquad
 \Delta_i\asymp r^3/\rho_i^2 .                                      \tag{J2}
 \end{split}
\]
这是因为实目标指标与 \(n^{3/2}/(r\gamma_m)^3\) 可比，圆整至多移动 \(2^m\)，且 \(2^m\le e^{C(\log n)^{4/5}}\)。用中值定理先估 \(\rho\) 增量再估 \(w\) 即得。增大 \(M\) 使第一行远小于 \(1/8\)。每方向的 \(n\) 不同保证格点不同，异方向由进位数区分。全部格点可由减小 \(r\) 置于预选的固定有限前缀之后。计数有
\[
                \#\{i:\rho_i\le T\}\le C T^2\sum_m\gamma_m^2
                                              \le C' T^2 .           \tag{J3}
\]
不要求不同方向的 \(w\) 坐标互相分离。


每个方向的有限块 \(e^{(m+M)^2}\le n\le e^{2(m+M)^2}\) 都在 (J1) 清单内。记该块的权为 \(W_m^{\rm blk}\)，全选中方向临界权
\[
                 W_m=\sum_{i=(n,m)}j_i^{-\alpha_m/3}
\]
满足
\[
        0<c_M r^{\alpha_0}\le W_m^{\rm blk}\le W_m\le C_M r^2,\qquad 0<r\le1.          \tag{J4}
\]
事实上由 (J2) 权与
\((r\gamma_m)^{\alpha_m}\sum_n n^{-\alpha_m/2}\)
可比。在所取有限块内，
\(e^{-C M^2}\le n^{-(\alpha_m-2)/2}\le1\)，
\(\sum_n1/n\asymp(m+M)^2\)，
\(\gamma_m^{\alpha_m}\asymp(m+1)^{-2}\)。
这给出下界。上界用 \(\alpha_m-2\asymp (m+1)^{-2}\) 及 \(\sum_{n\ge1} n^{-\alpha_m/2}\le 1+2/(\alpha_m-2)\)。此处指数差的双向比较由 \(\arcsin(c_m/\sqrt2)\) 在 \(c_m=1\) 附近的一阶展开与 \(1-c_m\asymp(m+1)^{-2}\) 得到。这给 (J4)。所以对一件最终选定的真材料，权下界是正数，不依赖方向。下界不要求在任意趋零的尺度中保持。如果只考察每方向有限成功行，只数上述有限块已足够。

## 2. 最终需要的系数界

令 \(Q_i^\pm\) 是 lattice (L3) 对以上实际参数的探针，且
\[
 q=q_{\rm pol}+\sum_{i,\pm} b_i^\pm Q_i^\pm,\qquad
 \|q\|_*=\|v_* q\|_2 .
\]
只对有限组合证明统一界。多项式、\(v_*\) 按 square 第 2 节，即 \(T_y=1+|y|\)，允许所有二次以下及二次项，高阶只允许谐延拓满足相应正交的项。目标是同一 (S3)：
\[
 \begin{split}
  |b_i^-+b_i^+|+|\Delta_i b_i^+|
                   &\le C e^{C_0\rho_i^2}\|q\|_*,\\
  |[u]q_{\rm pol}|+|[us]q_{\rm pol}|
                   &\le C\|q\|_* .                                  \tag{J5}
 \end{split}
\]
常数独立于小 \(r\)、足够大的 \(M\)、有限组合及方向。此处使用成组范数，若单独取 \(|b_i^+|\) 必须保留 \(\Delta_i^{-1}\)；对固定 \(r\) 此损失可并入指数，后续运算仍用成组界。

### 2.1 同一 \(n\) 的有理插值

当 \(I_n\) 非空，记 \(z_{nm}=n\kappa_m\)。取
\[
 P_{nm}(Z)=
 \prod_{\ell\in I_n,\ \ell\ne m}
    \frac{Z-z_{n\ell}}{Z+z_{n\ell}}
    \frac{z_{nm}+z_{n\ell}}{z_{nm}-z_{n\ell}} .
\]
于是 \(P_{nm}(z_{n\ell})=\delta_{m\ell}\)。并且
\[
      \sup_{\Re Z\ge-1}\sum_{m\in I_n}|P_{nm}(Z)|
                          \le e^{C(\log n)^{4/5}}\le C_\epsilon n^\epsilon
                                    \qquad(\epsilon>0).               \tag{J6}
\]
为证此式，把 \(\kappa_m=\cot^2(\pi/(12(m+1)))\) 在实 \(m\ge0\) 上微分，其导数与 \(m+1\) 可比。因此
\[
       \frac{|\kappa_m-\kappa_\ell|}{\kappa_m+\kappa_\ell}
          \ge c\frac{|m-\ell|}{m+\ell+2}.
\]
以 \(L_n=\lceil(\log n)^{4/5}\rceil\) 计，右端的倒数乘积由将所有 \(0\le\ell\le L_n,\ \ell\ne m\) 补齐后得到的
\((C L_n)^{L_n}/(m!(L_n-m)!)\le e^{C'L_n}\)
控制。\(\Re Z\ge-1\) 上变量部分每因子模至多 \(1+2/(z_{n\ell}-1)\)，乘积一致有界。再吸收 \(I_n\) 的个数即得。


### 2.2 两个坐标合成的调节函数

对每个组指定系数 \(\mu_i,\nu_i\)，用范数
\(\|b\|_{\rm seq}=\sup_{i=(n,m)} n(|\mu_i|+|\nu_i|)\)，
这里 \(b\) 为插值输入，不是 (J5) 中的探针系数。记
\[
 \begin{split}
   B_n(w)&=\left(\frac{\sin\pi(w-n)}{\pi(w-n)}\right)^4,\\
   H(Z,w)&=\sum_{n\ge e^{M^2}} B_n(w)
        \sum_{m\in I_n}P_{nm}(Z)\,[\mu_{nm}+\nu_{nm}(w-n)] .
 \end{split}
\]
选择 \(\epsilon=1/8\)。在 \(\Re Z\ge-1\) 有
\[
 |H(Z,w)|\le C\|b\|_{\rm seq} e^{4\pi|\Im w|}
                    \sum_{n\ge e^{M^2}}\frac{n^{-1+\epsilon}}{(1+|w-n|)^3}
             \le C'\|b\|_{\rm seq}e^{4\pi|\Im w|}.                    \tag{J7}
\]
这是 (J6) 和正弦在小盘及其外的直接估计。级数局部正规收敛，关于 \(w\) 整，关于 \(Z\) 在所需半平面全纯。对整数 \(n\ge e^{M^2}\)，\(|w-n|\le1\) 时首界中的和不超过 \(C n^{-1+\epsilon}\)：指标至少 \(n/2\) 时直接提权，低指标部分由 \(C n^{-3+\epsilon}\) 控制。

对 \(i=(n,m)\) 写 \(h_i(w)=H(\kappa_m w,w)\)。在 \(|w-n|\le1/2\)，其到二阶导数至多 \(C n^{-1+\epsilon}\|b\|_{\rm seq}\)，由 Cauchy 即得。且
\[
          h_i(n)=\mu_i,\qquad
          |h_i'(n)-\nu_i|\le C n^{-2+\epsilon}\|b\|_{\rm seq}.
\]
事实上 \(B_n'(n)=0\)，其余 \(B_k\) 有四阶零，误差仅来自
\(\partial_w\sum_{\ell\in I_n} P_{n\ell}(\kappa_m w)\mu_{n\ell}\)
在 \(n\) 的值，此处可在 \(|w-n|\le n/2\) 用 (J6) 和 Cauchy。故直接读出
\[
               h_i(w_i^-),\quad
             \frac{h_i(w_i^+)-h_i(w_i^-)}{w_i^+-w_i^-}
\]
的序列算子在上述范数中与恒等相差至多
\(C\sup_{n\ge e^{M^2}}(n^{-1+\epsilon}+r^3 n^{-1/4+\epsilon})\)。
用的是二阶导数和 (J2)，两端点的微小间距没有产生额外损失。

### 2.3 调和差与精确 Helmholtz 读数

取固定 \(B_1>0\)，再取固定 \(A>B_1+32\pi^2/B_1+1\)。令
\[
   G(t,s)=e^{-t-At^2-B_1s^2}H(t^2,s^2),\qquad
   W(t,x,s)=x\,\mathop{\rm avg}_{\omega\in S^2}
                     G(t+i x\omega_1,s+i x\omega_2).
\]
\(G\) 不必在第一个变量为整函数。对 \(t\ge|x|\)，第一变量平方的实部至少零，由 (J7) 在整个积分集的一邻域内全纯。对于每个有界实紧集可取一个统一邻域，故 \(W\) 实解析。于 \(x=0\) 附近逐项展开，得到
\[
     W=\sum_{\ell\ge0}\frac{(-1)^\ell x^{2\ell+1}}{(2\ell+1)!}
                         (\partial_t^2+\partial_s^2)^\ell G .
\]
由此为调和函数，恒等定理给整个开象限 \(t>|x|\) 内调和。交换 \(a,u\) 即 \(x\to-x\)，所以 \(W\) 反对称。


(J7) 给出的指数除 \(-t\) 外不超过
\[
     -A(t^2-x^2\omega_1^2)-B_1s^2+B_1x^2\omega_2^2
                            +8\pi |sx\omega_2|\le -B_1s^2/2 .
\]
这里用 \(t^2-x^2\omega_1^2\ge x^2\omega_2^2\) 和上述 \(A\)。一阶导数也仅多项式损失，因在 \(Z,w\) 各取半径 \(1/4\) 的 Cauchy 盘即可。照 square 第 2.1 节，以
\(h(u,s)=W(u/\sqrt2,u/\sqrt2,s)\)
在 \(u>0\) 定义并沿 \(u\) 作实奇延拓，有
\(\|h/v_*\|_2\le C\|b\|_{\rm seq}\)。由该节的象限 Green 恒等式，它对所有允许多项式的积分均为零，至多除去 \(u,us\) 两个系数。所需光滑性和衰减在上面已验证。

以下用真实 \(K=1\) 的 (L3)，
\[
 Q_\rho=Q_\rho^0+\int_0^1 L_\rho(v) Q_{\rho/v}^0\,dv,\quad
 L_\rho(v)=\sum_{j\ge1}
     \frac{(-r^2/(4\rho^2))^j}{j!(j-1)!}\,v^{3/2}(1-v)^{j-1}.
\]
按 square (S4)，与 \(h\) 配对得
\[
 \int h Q_\rho=\tfrac12\rho^3
   \left[G(t,s)+\int_0^1 L_\rho(v)v^{-3}G(t/v,s/v)\,dv\right],
       \quad (t,s)=\rho(c_m,\gamma_m).                                 \tag{J8}
\]
其对 \(Q_\rho^0\) 的等式来自半空间 Poisson 积分 \(V_h(a,u,s)\) 与象限调和差的一致性，
\(V_h(a,u,s)-V_h(u,a,s)=W(t,x,s)\)。
两边有相同的两个面值，均有界，故零面差奇延拓成有界整调和函数而为零。在 \(x=0\) 的 \(x\) 导数给两倍因子。(J8) 的第二项是对原探针完整核的积分，未将物理 Helmholtz 问题换成静态问题。

在 \(|w-n|\le1/4\) 取 \(s=\sqrt w,\ \rho=s/\gamma_m,\ t=c_m\rho\)，正轴正支。把 (J8) 除以
\[
                      \tfrac12\rho^3 e^{-t-At^2-B_1s^2}.                \tag{J9}
\]
直项正是 \(h_i(w)\)。归一化积分项在此盘全纯，由 \(|L_\rho(v)|\le C r^2\rho_i^{-2}v^{3/2}\)、(J7) 及
\(\Re(At^2+B_1s^2)\ge c\rho_i^2\)
知其模至多
\[
 C r^2\rho_i^{-2}\|b\|_{\rm seq}
       \int_0^1 v^{-3/2}e^{-c'\rho_i^2(v^{-2}-1)}\,dv
                      \le C r^2 n^{-1}\|b\|_{\rm seq}.
\]
其中 \(e^{4\pi|\Im w|/v^2}\) 由大 \(n\) 吸收，只留下固定常数。在半径 \(1/8\) 的小盘上用 Cauchy，其一阶导数有同型界。故以 \(w\) 为差商变量，积分项的两读数算子范数为 \(O(r^2)\)。先取 \(M\) 充分大，再取 \(r\) 小，合并第 2.2 节的直项估计，整个归一化读数算子由 Neumann 级数可逆，逆范数至多 2。


### 2.4 系数和两个例外矩

归一 \(\|q\|_*\le1\)，记 \(M_1=|[u]q_{\rm pol}|+|[us]q_{\rm pol}|\)。固定一组 \(i\)，要 (J8) 在其两点取 \(1,1\) 或 \(0,\Delta_i\)，在其余全部组取零。相应目标由 \(1\) 或 \(\sqrt w/\gamma_m-\rho_i\) 在目标盘上给出。除以 (J9) 后，目标的值和差商在序列范数至多 \(C e^{C_0\rho_i^2}\)：在半径 \(1/4\) 的盘上普通上界和 Cauchy 足够，所有固定多项式因子均吸收。由上面的逆构造 \(h\)，与整个 \(q\) 配对得
\[
                |b_i^-+b_i^+|+|\Delta_i b_i^+|
                         \le C e^{C_0\rho_i^2}(1+M_1).                \tag{J10}
\]
常数独立于增加 \(M\) 或减小 \(r\)。

用 square 第 2.3 节的两个固定函数
\(G(t,s)=e^{-t-A_0t^2-B_1(s-s_0)^2}\)，\(s_0=0,1\)，
作同样的球平均。两个 \(u\) 矩相同，均为非零常数倍的
\[
             \left(\tfrac12\int_{-1}^1 (1+i v)^{-3}dv\right)
                       \int_0^\infty t^2 e^{-t-A_0t^2}dt>0 .
\]
两者的 \(us\) 矩之差等于共同的 \(u\) 矩。因此矩阵可逆。两平均的 (J8) 及其 \(\rho\) 导数在每组之间均至多 \(C e^{-c A_0\rho_i^2}\)，因为 \(c_m\ge\cos(\pi/12)\)，原 \(L_\rho(v)\) 及其导数只带多项式损失。把探针和写成
\[
             (b_i^-+b_i^+)Q_i^-+
                       (\Delta_i b_i^+)(Q_i^+-Q_i^-)/\Delta_i.
\]
由 (J10) 选择固定 \(A_0\) 使 \(c A_0>C_0+1\)，再增大固定 \(M\)，由 (J3) 与 \(\rho_i\gtrsim e^{M^2/2}\) 使
\(\sum_i e^{-(cA_0-C_0)\rho_i^2}\)
任意小。两式解回 \(M_1\)，吸收 \(M_1\) 的系数，得到 \(M_1\le C\)，再代回 (J10) 并齐次化即为 (J5)。

## 3. 接回物理校准

在 square 第 3 节以后沿用其 \(T_y=1+|y|\) 和 \(v_*\)。其系数输入 (S3) 已在 (J5) 证明，且 (J3) 足以逐处求和。具体地，将组按 \(\rho_i\) 非降排序，若并列任意打破并列，则 \(\rho_i\ge c\sqrt{i}\)（此处 \(i\) 表示新顺序），排序不改变任何观测点或方向。各个 \(s_m=\gamma_m,\ c_m=\cos\lambda_m\)、\(\rho_i\)、\(\Delta_i\) 满足该稿的统一方向和实际组间距假设。该稿的 Fourier 尾估计用的仅为 (S3)、这个排序下界和 (L3)；切勿对相异方向假设同一 \(w\) 排列仍成立。后续物理结论还依赖 square 的全链、Kelvin 非线性校准与有限基体，它们未在此稿独立审核。

若按 arbitrary 第 1 节同时保留一条非零外弧，则其有限反查给每个方向权的统一**上界**。上述 (J4) 给同一尺度下的统一正**下界**，二者相容。没有任何固定方向的临界和发散，因而不由本构造推出真匹配。

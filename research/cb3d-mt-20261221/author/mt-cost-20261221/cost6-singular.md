# 联合临界权的精确常数和全部中心角导数

镜面为 \(x=0\)，沿用 cost6-joint 的方向、\(P,\lambda_m,\gamma_m,\alpha_m\)。壁的指向流体法向在 \(P\) 为 \(\nu=(e_t-e_x)/\sqrt2\)，只用光滑真实壁及局部可见锥，不要求壁在邻域内平面化。唯一实验为 \(K=1,\ p=e^{iz}\)，同一证明适合固定正波数及固定相位 \(\eta\)。设
\[
   f(\lambda,\tau)=\Re(\eta\partial_x U_A(P+\tau e(\lambda))),
       \qquad e(\lambda)=\cos\lambda\,e_t+\sin\lambda\,e_s
\]
先取实变量，后用真实核全纯延拓这一实投影。中心角是 \(\lambda=0\)，不等于首个列表方向 \(\lambda_0\)。

## 1. 两个权与结论

每个指定的 \(j=2^m(2\ell-1)\)，在
\(\tau=(D+(2j+v)^{1/3})^{-1},\ 0\le v\le1\)
上选若干已证实的实零点，计重数 \(k_{mj}\)，不同 \(j\) 的区间互不相交。每个弱符号成功行至少可记一，完整两端点都为零时可记二。置
\[
                   W_m^\#=\sum_j k_{mj} j^{-\alpha_m/3}.
\]
另以 \(W_m\) 表示仅逐成功行计一次的权。只关心 \(m\to\infty\)，因为此时 \(j\ge 2^m\)，必进入固定小图。允许每方向只数有限选中行，或取其单调极限。

取充分大的固定 \(D_1\)，并写中心变量
\[
 \tau=(D_1+\sqrt w)^{-1},\qquad
 h_p(w)=\frac1{p!}\partial_\lambda^p f(\lambda,\tau)|_{\lambda=0}.
\]
这些函数在 \(\Re w>0\) 全纯，至多幂次增长。若 \(h_p\) 非零，记 \(b_p\) 为其除以常数及 \((1+w)\) 的充分高次幂，化成模不超过一的半平面全纯函数后，右半平面无穷远处的奇异内因子参数。即 \(-\log\) 模的正调和余项中边界原子贡献为 \(b_p\Re w\)；若 \(h_p\equiv0\)，记 \(b_p=+\infty\)。该数不依赖上述多项式归一化，由 tracks 第 1 节的 (P1) 等价表征
\[
  \lim_{R\to\infty}\int_1^2
    \left|\frac{-\log|h_p(Ru)|}{R}-b_p u\right|\,du=0                 \tag{J11}
\]
对所有非零 \(h_p\) 成立。

若镜像的完整复远场不同，则有
\[
                2^{1/3}\limsup_{m\to\infty} W_m^\#
                           \ \le\ \inf_{p\ge0} b_p\ <\infty.           \tag{J12}
\]
即使临界权只在极稀子列上有统一正下界，每个固定中心角系数也要含有同一正下界的奇异内因子。若逐方向只选有限行，(J12) 特别给 \(\sup_m W_m<\infty\)，这里的常数可依赖该真材料和有限例外行。单方向恒零时，计其任意有限子集仍不影响联合极限。


## 2. 真实核与联合复域

先证统一界。给实方向 \(\lambda_m\) 用
\(\tau=(D_1+z^{1/\alpha_m})^{-1}\)，\(\Re z>0\)。
此时 \(a_m=\nu\cdot e(\lambda_m)=\sin\psi_m\)，\(\psi_m=\pi/(2\alpha_m)\) 在 \((0,\pi/2)\) 的固定紧区间。若 \(X=\tau e(\lambda_m)=U+iV\)，直接用
\(\tan\psi_m\,(\Re\tau-D_1|\tau|^2)\ge|\Im\tau|\)
得到
\[
                \nu\cdot U-|\nu\times V|\ge cD_1|\tau|^2,
                          \qquad \nu\cdot U\ge c|\tau|.               \tag{J13}
\]
这一步使用每个方向自己的临界指数。

再取中心变量 \(\tau=(D_1+\sqrt w)^{-1}\)，记 \(a=\Re w>0\)，允许复角满足
\[
               |\lambda|\le c_0
                  \left(\frac{1+a}{1+|w|}\right)^{1/2}.               \tag{J14}
\]
\(X=\tau e(\lambda)=U+iV\) 仍满足 (J13)。事实上
\[
  (\nu\cdot U)^2-|\nu\times V|^2
     =|\nu\cdot X|^2-|V|^2
     =\tfrac12|\tau|^2(\cos(2\arg\tau)-|\sin\lambda|^2),
\]
且
\[
 \cos(2\arg\tau)=
 \frac{D_1^2+2D_1\Re\sqrt w+a}{|D_1+\sqrt w|^2}
       \ \ge\ c\left(D_1|\tau|+\frac{1+a}{1+|w|}\right).
\]
最后一式用 \(D_1\ge1,\ \Re\sqrt w\ge |w|^{1/2}/\sqrt2\) 及 \(a\le|w|\)。取 \(c_0\) 充分小则 \(\nu\cdot U\ge c|\tau|\) 并得 (J13)。

核验层势的统一域。以 \(P\) 为原点，真实壁源点记 \(Y\)，局部 \(|\nu\cdot Y|\le C|Y|^2\)。固定 \(D_1\) 充分大。对远于 \(C_2|\tau|\) 的点，\(C_2\) 取充分大，有 \(\Re Q\ge c|Y|^2\)，其中
\(Q=(X-Y)\cdot(X-Y)\) 用双线性积。近点由 (J13) 有
\[
         \nu\cdot(U-Y)\ge |\nu\times V|+c'|\tau|^2,\qquad
         \nu\cdot(U-Y)\ge c'|\tau| .
\]
若 \(|V|<c'|\tau|/2\)，直接有正实部下界 \(c''|\tau|^2\)。其余情形只须考虑 \(|\Im Q|\le c_3|\tau|^3\)，此时 \(U-Y\) 沿 \(V\) 的分量模至多 \(C c_3|\tau|^2\)。把它从第一个不等式中扣除，\(c_3\) 小时得
\[
         |\nu\times V|\,|U-Y|/|V|
                         \ge |\nu\times V|+c''|\tau|^2 .
\]
故 \(|U-Y|\ge |V|+c''|\tau|^2\)，从而 \(\Re Q\ge c'''|\tau|^3\)。这同时证明无负实切口且 \(|Q|\gtrsim|\tau|^3\)。


取主平方根，真实层势及其 \(x\) 导数由压力有界、壁紧致及上述下界得到全纯评价和固定幂次增长。取投影时对复变量同时用该场和其参数全共轭后的反射全纯式，即
\((\eta g(\lambda,\tau)+\overline{\eta g(\bar\lambda,\bar\tau)})/2\)。
因此有共同 \(C,N_0\) 使
\[
 \begin{split}
  |f(\lambda_m,(D_1+z^{1/\alpha_m})^{-1})|
                &\le C(1+|z|)^{N_0},\\
  |f(\lambda,(D_1+\sqrt w)^{-1})|
                &\le C(1+|w|)^{N_0}\quad\text{在 (J14) 内},\\
  |h_p(w)|&\le C^{p+1}(1+|w|)^{N_0}
                   \left(\frac{1+|w|}{1+\Re w}\right)^{p/2}.          \tag{J15}
 \end{split}
\]
最后一式为 Cauchy。若所有 \(h_p\) 恒零，则小实镜面内一开片有零法导，按 mirror 的真实镜像等价得匹配，矛盾。同理恒零的列表方向只有有限个，否则实角内部聚点再次给出开片。

## 3. 逐中心导数的共同费用

对足够大的 \(m\)，所选实零点在对应的 \(z\) 半平面内转为
\[
          \xi_{mj}=(D-D_1+(2j+v)^{1/3})^{\alpha_m},
   \qquad \xi_{mj}^{-1}
          =(1+O(2^{-m/3}))\, 2^{-\alpha_m/3} j^{-\alpha_m/3}.
\]
每个零点可有各自的 \(v\)，重复次数照计。除以固定常数及 \((1+z)^{N_0}\) 后用有限 Blaschke 乘积界，并可取单调极限。对实 \(0<z<\min\xi_{mj}\)，利用
\(\log((1+x)/(1-x))\ge2x\) 得
\[
 \log|f(\lambda_m,(D_1+z^{1/\alpha_m})^{-1})|
   \le C+N_0\log(1+z)-
       2z(1-O(2^{-m/3}))\,2^{-\alpha_m/3} W_m^\#.                     \tag{J16}
\]

取任意趋于无穷的子列使 \(W_m^\#\to W_*\)，允许暂为正无穷。设 \(R_m=A\log(m+1)\)，其中 \(A>0\) 固定。在 \(1\le u\le2\) 取 \(w=R_m u\), \(z=w^{\alpha_m/2}\)，此时 \(\tau\) 在两种表示中严格相同。由于 \(\alpha_m-2=O(m^{-2})\)，\(z/w\) 一致趋一，且 \(\min\xi_{mj}\) 至少指数增长，故 (J16) 适用。若 \(W_*=0\) 结论直接成立，否则该左侧取负并除以 \(R_m\)，其下极限一致至少为 \(2^{1/3} W_* u\)。


反过来，沿更小子列，这个归一化负对数几乎处处收敛至
\[
                     \min_{p\ge0}\{b_p u+p/A\} .                     \tag{J17}
\]
选某个 \(b_{p_0}<\infty\)。取有限整数 \(P_1>p_0\) 使
\(P_1/A>2b_{p_0}+p_0/A+1\)。
由 (J15) 在正实轴上对小角展开至 \(P_1-1\) 阶，余项绝对值至多
\(C_{P_1}(1+R_m)^{N_0}\lambda_m^{P_1}\)，其代价至少 \(P_1/A-o(1)\)。对前面的有限非零项由 (J11) 可再取一子列使所有归一化负对数几乎处处收敛。因 \(-\log\lambda_m/R_m\to1/A\)，每一项 \(\lambda_m^p h_p(R_m u)\) 的代价极限恰是 (J17) 中相应直线。不同 \(p\) 的直线截距不同，只有有限个 \(u\) 可让最小值不唯一。其余点唯一最小项在模上指数压过其他项与余项，三角不等式的两面给出 (J17)。这一处理不要求角系数同相，也不将小读数逐阶求导。

于是 \(W_*<\infty\)，且对每个 \(p\) 有
\(2^{1/3}W_*u\le b_p u+p/A\) 几乎处处。取任意大的固定 \(A\) 即有 \(b_p\ge2^{1/3}W_*\)。此论证只用了一个任意达到极限的子列。对上极限施用即得 (J12)。

## 4. 统一的复角估计和实锥内的真实场

若 \(b=\inf_p b_p>0\)，则有常数 \(C_b,c_b>0\)，在
\[
  |\lambda|\le c_b\left(\frac{1+\Re w}{1+|w|}\right)^{1/2}
\]
上成立
\[
 |f(\lambda,(D_1+\sqrt w)^{-1})|
     \le C_b(1+|w|)^{N_0}
            \exp\{-b\,\Re w+C_b|\lambda|^2(1+|w|)\}.                  \tag{J18}
\]
证明如下。对每个非零 \(h_p\)，把半平面右移至 \(\Re w>p\)。由 (J15)
\[
 \frac{(1+p)^{p/2}h_p(v+p)}
        {C_4^{p+1}(1+v+p)^{N_0+p/2}}
\]
在 \(\Re v>0\) 模至多一。其无穷远奇异参数仍是 \(b_p\)，因 (J11) 在实轴平移固定长度及除以固定多项式型模后不变。为核对平移，将移后的积分区间拆在原来的 \([R,2R]\) 与 \([2R,4R]\) 上直接用 (J11) 即可。由 tracks 第 1 节的正调和余项表示，以上函数在整个半平面内的模至多 \(e^{-b_p\Re v}\)。


因此 \(p<\Re w\) 的角项模之和至多
\[
 C(1+|w|)^{N_0}e^{-b\Re w}
     \sum_{p\ge0} \frac{(C_5 e^b|\lambda|\sqrt{1+|w|})^p}{\sqrt{p!}} .
\]
级数由 Cauchy–Schwarz 插入 \(2^{p/2},2^{-p/2}\) 控制为所需指数。对于 \(p\ge\Re w\)，用 (J15) 及 \(C c_b<e^{-b}/2\) 的几何级数即得 (J18)。右移量依赖 \(p\) 是为消去直接 Cauchy 的高阶损失。

真实镜像差的投影
\[
          V=\Re\big(\eta (U_A-U_A\circ M)\big)
\]
在一小实锥 \(0<t<t_0,\ |x|+|s|<\epsilon t\) 中满足
\[
                        |V(P+x e_x+t e_t+s e_s)|\le C e^{-c/t^2}.       \tag{J19}
\]
确实，在复盘 \(|T-t|,|S|<\epsilon_1 t\) 内用
\(\tau=(T^2+S^2)^{1/2}\)、\(\lambda=\arctan(S/T)\)、\(w=(1/\tau-D_1)^2\)
近正轴的解析支，得到 \(\Re w\asymp|w|\asymp t^{-2}\)，\(|\lambda|\le C\epsilon_1\)。取 \(\epsilon_1\) 小，(J18) 即给法导函数 \(F(T,S)=f(\lambda,\tau)\) 的 \(C e^{-c/t^2}\) 界。镜面上 \(V=0\) 且 \(\partial_x V=2F\)。故在更小锥内有
\[
      V=2x\,\mathop{\rm avg}_{\omega\in S^2}
              F(t+i x\omega_1,s+i x\omega_2)\cos(K x\omega_3).
\]
展开球平均即给第 \(2j+1\) 次系数
\(2(-1)^j(\partial_t^2+\partial_s^2+K^2)^jF/(2j+1)!\)，与真实 Cauchy 递推一致。两者在该区间解析，故相等。这个指数界只在内部窄锥，不能直接变成真实壁的 (10)，也不推出镜像匹配。

## 5. 真实临界块所迫出的奇异参数

取 cost6-joint (J1) 整张表，单行权记为 \(W_m\)。对最终固定的 \(r>0,D>0\)，有
\[
                      \lim_{m\to\infty} W_m=2^{-1/3}\pi r^2 .           \tag{J20}
\]
实际上 \(m\) 给定后所有 \(n\ge n_m=\lceil\exp(\max(M^2,m^{5/4}))\rceil\) 都在表中。在这个全尾上 (J2) 的圆整和 \(D\) 平移误差相对主项一致趋零，所以
\[
      W_m=(1+o(1))\,2^{\alpha_m/3}
              (r\gamma_m)^{\alpha_m}
                        \sum_{n\ge n_m} n^{-1-\delta_m},\qquad
       \delta_m=\alpha_m/2-1.
\]
由 \(\psi_m=\pi/4-\lambda_m^2/2+O(\lambda_m^4)\) 得
\(\delta_m=2\lambda_m^2/\pi+O(\lambda_m^4)\)，故
\(\delta_m\log n_m\to0\)。积分比较给级数为 \((1+o(1))/\delta_m\)，且
\((r\gamma_m)^{\alpha_m}=(1+o(1))r^2\lambda_m^2\)，即得 (J20)。


如只保留 \(n_m\le n\le\exp((m+M)^3)\)，每方向仅剩有限行，仍有同一极限，因 \(\delta_m(m+M)^3\to\infty\)。不同于 cost6-joint (J4) 只取其中更短的一块，这次截断保留了全尾的极限常数。每行两端都精确归零时 \(W_m^\#\ge2 W_m\)。因此经真实非匹配构造得到的每个非零中心角系数必须有
\[
                            b_p\ge2\pi r^2 .                          \tag{J21}
\]
这是由同一真场的同时有效读数推出的奇异内因子下界，不声称该下界就是实际参数。非零弧提供的方向统一权上界与 (J20) 相容。真实物理存在部分还依赖 cost6-joint 和相应 Kelvin 全链，本稿单独给出的是必要条件与指定清单的权重计算。

# 复核笔记与脚本说明

作者核对，独审原件另列。所有归一化采用 $f=F/(4\pi)$。脚本以 NumPy 或标准库直接运行，均不访问网络。

## 跳跃与相位

- $(\Delta+k^2)Sh=-h\,dS$，法向指向材料外，取内侧导数为 $+I/2+K_C^*$。在三维壁上距离小于 $\delta$ 的弱奇部分两侧 Schur 积分均为 $O(\delta)$，足以作算子范数截断。不能使用全壁平方可积核的捷径。
- $(H+iL)=2(\partial_\nu^- -ikb)S$，$b$ 在观察点。单体的全壁零迹给出 $Sq=p$ 在内部成立。入射若加 G，方程右边多出 $2(\partial_\nu-ikb)G$。同一材料永远有非零物理复核向量。
- 在真第二列 $s=\beta s^0+\gamma r$ 上，$Cs=Q$、$Js=W-P$ 于材料内。在 $\partial_\nu Q=kbP,\ \partial_\nu P=-kbQ$ 中分别代入后得到 $Hs=0,\ Ls=2r$。只在全套 (4) 下才能借极点附近的 $b\ne0$ 去掉 Neumann 余项。单体实核定理比较两个物理整实投影需要共同 W，题设 (10) 不需要预设壳双重或 $\beta$。
- 复行 $F=H^\dagger u-L^\dagger v+i(L^\dagger u+H^\dagger v)$ 满足 $\int qF=0$。有序三角形内积不再乘二。(11) 的实单行结果是两个平方之和。(12) 是两个行列式的差。展开 $d_F$ 的混合项则为 $H^\dagger u\wedge H^\dagger v+L^\dagger u\wedge L^\dagger v$。这里初稿错用了减号，见[原驳回](review-ordered/verification.json)。修订稿用独立的平方差 $4\langle d_q,d_F\rangle=|\int\bar q F|^2-|\int qF|^2$。

## 三个球的双轨复算

[球面稿](review-sphere/manuscript.md)在单位球面正交归一基中保留物理球面积分。$H=D+BW$，乘 $\mu$ 在左侧，因此非对角权取列指标。W 是这里的对角阵，不是整实投影。

运行 `python sphere-check.py` 可重现[浮点输出](sphere-output.txt)。此脚本依赖 NumPy，固定 $k=1$、48 阶，$j_l$ 用向下递推，$y_l$ 用向上递推。不同算法在舍入量级的奇异值会有差异。

|$x$|截断最小奇异值|真实压力最大残差|
|---|---:|---:|
|$\pi$|0.5361312883272084|$8.89\cdot10^{-16}$ 以下|
|$x_*$|约 $1.62\cdot10^{-16}$|$4.86\cdot10^{-16}$ 以下|
|$2\pi$|0.05474906866281164|$6.76\cdot10^{-16}$ 以下|

$x_*$ 为 $j_1$ 首个正根。假列处常数行约 $0.2020394644+0.9078460400i$，截断拼接最小奇异值约 $0.49469755$。解析推导给出假列自身处处有序且 $Ss$ 是非零常数，故不在平面迹直线上。这里无需解释浮点近零的末位数。

运行 `python sphere-rational.py` 可重现[有理区间输出](sphere-rational-output.txt)，仅需 Python 标准库，不能加 -O。脚本按引理 S3 对 48 次 Taylor 端点符号、三个有限块的行列式、Frobenius 范数上界所用的 M、两项连接权及 $v_{10}$ 作有理区间检查。无穷尾部与 Schur 补证明在正文。程序本身没有经过形式化验证。

## 分项回执

各 review 目录保留原送审声明及全文、服务输入、原始响应、原生报告、回执和绑定。每条独审事件先进入单独的 receipts 文件，之后串行合并到父事件流。长日志本机保留，哈希随各 binding.json 归档。初稿与修订稿不共用回执。版本、适用范围和驳回关系见 [status.json](status.json)。离线解压后执行 `python verify-package.py` 可核 SHA-256、送审字节、JSONL、事件唯一性与回执对应关系。程序不替代数学审核。

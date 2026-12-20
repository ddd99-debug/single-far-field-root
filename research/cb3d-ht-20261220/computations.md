# 一次指定平面波的完整复远场能否确定所有三维合法声软材料？

## 本轮可复算的输入和误差

本页对应 [半转研究导读](README.md)、[整壁搜索原稿](author/fit.md) 和 [审稿原件](review-tilt/manuscript.md)。下面的区间算术只核实指定不等式。阳性检验指不等式成立，未发现满足整壁零迹的非对称障碍物。

### 利用已冻结的输入复算

在解压后的目录执行。第一条只需要 Python 标准库，后两条需要下面列出的包。启用断言，关闭 Python 优化选项。代码实际运行环境为 CPython 3.12.14、NumPy 2.3.5、python-flint 0.7.1、SymPy 1.14.0、mpmath 1.3.0。探索性优化另用 SciPy 1.17.1。

~~~text
python -X utf8 verify-package.py
python -X utf8 replay.py
python -X utf8 check-centres.py
~~~

[完整性脚本](verify-package.py)核对文件、输入、回执和索引绑定。[重放脚本](replay.py)在临时目录复算下表，输出与[本次重放记录](replay-record.json)核对，结束后不改动原始数据。原生回执只按已存字节和内容检查，无需再调用服务。[第二种计算](check-centres.py)输出应与 [centres.json](centres.json) 的 JSON 数据一致。包中保留脚本和输入，未打包解释器和这些库。

| 脚本 | 本次核对的范围 |
|---|---|
| [certify-ms.py](author/certify-ms.py) | 180 比特 Arb/Acb 严格比较，七个中心的原输出复现，见 [certify-ms.txt](author/certify-ms.txt) |
| [edge-identity.py](author/edge-identity.py) | 最终版直角第二共振及模板代入，重放等于 [edge-identity.txt](author/edge-identity.txt)，旧版见 [失效稿](author/superseded/edge.md) |
| [straight-jet.py](author/straight-jet.py) | 直边情形相容系数，见 [guide](author/guide.md) |
| [pressure-parabolic-check.py](author/pressure-parabolic-check.py) | 权重 6，规范坐标与物理坐标两种规定。PDE 到 12 次，两支原迹到 8 和 12 次，详见[曲率稿](author/pressure-parabolic-curvature.md) |
| [spectrum-global-phases.py](author/spectrum-global-phases.py) | 三个相位盒及正行列式，复有理数计算 |
| [spectrum-load-confocal.py](author/spectrum-load-confocal.py)、[spectrum-load-rigidity.py](author/spectrum-load-rigidity.py) | 直接从齐次 PDE 核对有限阶递推。前者分三类 8、96、48 组，后者 120 组。没有验证无限阶收敛 |
| [unify-local.py](author/unify-local.py) | 从 [review-proposal](author/review-proposal.md) 与 [roots-tilted-power](author/roots-tilted-power.md) 生成整合原稿。重放稿、[作者定稿](author/tilted-integrated.md) 与 [送审稿](review-tilt/manuscript.md) 的 SHA-256 相同 |

### 严格证书说明

取 $k=1,d=e_3$，$u=(t,\sqrt{1-t^2}\sin\phi,\sqrt{1-t^2}\cos\phi)$。对每个保存的实系数向量 $q$，取

$$
 b(t)=\frac{t}{\sqrt{1+(t/\delta)^2}},\quad
 G_q=\sum_{0\le m\le l\le J}q_{lm}\Re Y_l^m(\arccos t,\phi),\quad
 a=R\exp\{b(t)[1+\alpha t\tanh G_q]\}.
$$

$R$ 是此页的基准半径，$\alpha$ 是二进制浮点 0.45 的精确值。半转像的半径为 $a(-t,\phi)$。两实体在 $t=0$ 正交横截，均为含原点的光滑正径向图。几何、源位置和连接条件见 [fit §1](author/fit.md)。由两侧半径的上下界及 $\sinh s\ge s$ 对 $s\ge0$ 有

$$
 |A\triangle RA|\ \ge\
 8\pi R^3(1-\alpha)\delta(\sqrt{1+\delta^2}-\delta).
$$

表中均为严格下界，物理体积须乘 $k^{-3}$。搜索数字按冻结数组的二进制有理数解读。每个复系数对应四个内部点源的一个轨道，核为 $e^{i|x-y|}/|x-y|$。$t=P/41,\phi=Q\pi/50$ 的壁点使用 [centres.json](centres.json) 中各组的 $P,Q$，与独立网格最大点不必相同。最后一列仅为中心处存储试验场的值。第二列和第三列里的十进制参数由 [命令表](author/fit-inputs.txt) 读入，精确值以数组为准。

| 中心 | $R,\delta$ | $J$ | 源轨道数 | 对称差体积 | (32a) 首行余量 | 壁点模 |
|---|---|---:|---:|---:|---:|---:|
| [msA.npz](author/msA.npz) | 4, .53 | 4 | 98 | 282.155072 | 2.105637 | 1.395045 |
| [msB.npz](author/msB.npz) | 7, .37 | 4 | 98 | 1221.424987 | 0.652640 | 1.451299 |
| [msC.npz](author/msC.npz) | 10, .26 | 4 | 98 | 2779.036903 | 0.223929 | 1.529131 |
| [msD.npz](author/msD.npz) | 7, .37 | 7 | 200 | 1221.424987 | 3.217487 | 2.049207 |
| [msE.npz](author/msE.npz) | 7, .58 | 7 | 242 | 1584.046829 | 0.429955 | 31.781427 |
| [msF.npz](author/msF.npz) | 9, .42 | 7 | 242 | 2812.889097 | 8.277047 | 7.791319 |
| [msG.npz](author/msG.npz) | 6, .27 | 7 | 200 | 617.362792 | 5.070787 | 1.171035 |

[第二种计算](check-centres.py)用 240 比特实区间，按 Rodrigues 有限展开连同 $(-1)^m$ 相位和标准归一化计算 $Y_l^m$。将复指数拆成实正弦、余弦，按方向点积重建每个源距，再作实部虚部分别求和。该实现和原脚本共用冻结参数及 Arb 基本算术库，但没有调用原脚本的球谐函数、复距离实现或优化器。十进制下界先用近似值选端点，再由 Arb 核验与该有理端点的严格大小关系。

**两种失败证据的区别。** 一处壁点值非零只淘汰相应试验场。更强的 [fit §3](author/fit.md) 用 $0.01$ 的实系数欧氏球和固定 $R,\delta,J$。在 $t=T/100$、$\phi$ 以 $X/10^4$ 为心、半径 $0.18$ 的复圆盘上，(32a) 同时支付 Taylor 余项和整球参数扰动。Rouché 比较给出单根，沿所写折线得到暴露壁片的复延拓。特征圆避开另一实体，且最终逃向无穷。若两真实远场相同，另一实体的真实总场及其实空间共轭都在起始弧为零。沿同一根支延拓，两个散射项乘积为 $O(|z|^{-2})$，两个入射项乘积恒为一，矛盾。此处的共轭用作解析恒等式，并未把它当作第二次出射实验。因此这些**有限参数球内任意可能的物理解**均被排除。任意系数以外的光滑形变以及其余几何仍未决。该解析推论为作者稿，原生回执只覆盖另一个径向必要条件。

### 原搜索如何重放

[trial.py](author/trial.py) 的五组搜索把同一出射球谐和形状参数同步变化。图函数与上表不同，排序靠网格软约束，未证明全局图序。保留的预跑 [fit1.npz](author/fit1.npz) 使用不同屏障，只作历史输入。后七组 [mfs.py](author/mfs.py) 用上述解析图及固定内部源。这里的 $L$ 控制采样网格，$J$ 才是形状展开上限。两种程序都在每一形状步重做复系数最小二乘并微分移动投影。训练网格、检验网格、残差实虚两行、软约束和导数校验见 [fit §2](author/fit.md)。

可在包内运行以下命令。它们在单独的临时目录执行浮点优化，结果输出到控制台。

~~~text
python -X utf8 search-replay.py
python -X utf8 search-replay.py --pilot
~~~

[搜索重放脚本](search-replay.py)按[原命令](author/fit-inputs.txt)顺序执行，严格区间检验由前面的 replay.py 负责。第一条命令的[重放输出](search-replay.json)中，五组 fit 和七组 ms 的每组参数、形状、复系数三个数组逐字节相同，所有日志在统一换行和去除首尾空白后相同。每组还列出最大绝对差、数据类型与摘要。第二条命令按 [fit §2](author/fit.md) 记载，把屏障倍数 125 改回 10、排序系数 0.76 改回 0.70，只改临时程序。所得[预跑核对](pilot-replay.json)三个数组与 [fit1.npz](author/fit1.npz) 全部相同。记录中的预跑日志是这次复算产生的，原预跑没有随数组保存完整日志。检验网格最大模约 $4.19488$，排序余量最小值约 $-0.21942$，符合该稿对失败原因的描述。以上浮点比较没有给实体存在或普遍否决提供严格证据。

如手动重跑，请另复制脚本到临时目录。msD 取 msB 的实参数作初值，输出文件名固定，勿直接覆盖包内数组。不同平台和库不保证逐比特重现优化轨迹。严格测试使用包内冻结数组。七次第二组拟合均在函数求值次数用尽时退出，不能由此判定最优值或普遍无解。未得到满足任务式 (8) 的中心，也没有执行假设已存在可逆预条件子的无穷维收缩。

## 径向稿与文件版本核对

另可运行以下标准库脚本。默认只输出检查值，不改变文件。

~~~text
python -X utf8 scale-check.py
python -X utf8 version-check.py
~~~

[指数脚本](scale-check.py)核对受审正文摘要和 48 项有理数不等式，还核对两个复乘子的符号，原输出见 [scale-check.json](scale-check.json)。详细论证次序见[径向稿核对](theorem-check.md)。

[版本脚本](version-check.py)逐个查找作者反检验正文记录的 SHA-256，生成[对照表](versions.json)。同一文件可能被多篇引用。指令中的“旧”指写反检验时的历史版本，不能自动替代归档当前稿。

| 对照种类 | 引用处数 | 核查办法 |
|---|---:|---|
| file | 9 | 与包内指定文件逐字节摘要相符，含两份原始撤回件 |
| excerpt | 1 | [directed-limit](author/directed-limit.md) 第 93–131 行，行尾用 LF，含末行行尾 |
| prior_reproducible | 3 | 由保存的文字和代码逐段复原，再核对原反检验记录中的整份摘要 |
| prior_digest_only | 6 | 对应四个不同稿本，只有早期摘要和相关反检验可定位，不能断言这六处针对包内现稿 |

后三个可复原的旧稿分别是[移动角公式修订后、补入 R1401 说明前](author/edge.md)的正文、[移动角修正后、延长导数链前](author/edge-identity.py)的脚本，以及 [cost](author/cost.md) 加入 fold 对照文字前的版本。在包外指定一个尚不存在的目录，用以下命令可输出三份旧稿和该摘录。脚本先比对摘要，不执行复原的旧程序。

~~~text
python -X utf8 version-check.py --recover ../ht-draft-copies
~~~

只有摘要可定位的四版是 [holonomic](author/holonomic.md) 两版、[directed-tail](author/directed-tail.md) 一版、[directed-caps](author/directed-caps.md) 一版。另见[形式解反检验](author/stress-holonomic-formal.md)、[方向核](author/stress-tail-kernel.md)、[方向压力](author/stress-tail-pressure.md)、[频带压力](author/stress-caps-pressure.md)和[频带扇区](author/stress-caps-sector.md)。保留了这些反检验原文、作者现稿和账本记录。上述差别均不在正式送审的[径向稿](review-tilt/manuscript.md)内。没有正式驳回稿或第二次正式送审。

**核对旧反检验时要查看现稿的三个位置。** 下列说明按现存文字核对，不声称逐字还原四份旧稿。

* [holonomic §4](author/holonomic.md) 在角图换基点时只搬移有限表示的数据，并在缩小的图上重建形式级数。不能把任意亚纯函数芽都拿到另一个点求值。另见 [stress-holonomic-formal §2.2](author/stress-holonomic-formal.md)。
* [directed-tail §3](author/directed-tail.md) 在窗口外估计乘积时先保留位移前的纯指数尾。单独的 $S^{-1}H^2$ 不能算成 $\mathfrak e^2 H^2$。这与 [stress-tail-kernel §3](author/stress-tail-kernel.md) 指出的风险相对应。
* [directed-caps §§4–5](author/directed-caps.md) 用 $n\cdot d=-2/\sqrt5$ 得到 $P_1(d)=0$，且 (325) 取 $O(1/R)$ 的径向频宽，(326) 内的另一分量才使用 $O(1/R^2)$。不能把两窗对调。另见 [stress-caps-sector](author/stress-caps-sector.md)。

### 复压力、能流和出射号

在 SymPy 1.14.0 下另运行

~~~text
python -X utf8 pressure-identities.py
~~~

[复压力代数脚本](pressure-identities.py)及[原输出](pressure-identities.json)与同一 D 原文摘要绑定。它在角向测地坐标展开极向通量、上图迹和截断恒等式，对三维外域使用任意复梯度和满足 Helmholtz 迹关系的对称 Hessian。外域中**不设**轴向导数等于 $i$ 倍原场。在壁上除以单位相位，里面 $F^s=-p$，外梯度的改变量为 $\nu q$，复算通量跳跃为

$$
 (x\cdot\nu)|q|^2-2\Re\{[1+i(b_0-z)]e^{-iz}q\}.
$$

脚本也检查半径权交换、正弦归一化、距离相位的相对导数、球面极坐标下端项和 D(29) 的符号。16 项代数余量均为精确零。这些检验没有将真实试验场代入另一件材料，不能作为整壁物理失配为零的证据。

### 围道内的并根与外帽的检验

执行 `python -X utf8 root-jet.py` 可复核[脚本](root-jet.py)与[计算记录](root-jet.json)。输入为 [roots (B3)](author/roots.md) 的 $L=4,R=8,\delta=1$。用 $Y=r-8,s=\sin\phi$，角向二阶导数写为 $(1-s^2)\partial_s^2-s\partial_s$。从两行 Cauchy 系数开始，直接把乘了 $r^2(1-t^2)$ 的 Helmholtz 方程余量消到二次，再将两支 $Y_\pm=\pm8t+O(t^2)$ 代回四次多项式。逐次消掉三、四次余量后有

$$
 \Im Y_\pm=\pm1024\sigma t^3+O(t^4),\qquad
 \Im\big((Y_+-Y_-)^2/4\big)=16384\sigma t^4+O(t^5).
$$

脚本还检查了半转交换和四个常数。采用原稿中高模远场小于 $1/10$、外帽散射高模小于 $1/8$ 的界后，光学标量在 $3\pi,5\pi$ 处分别小于 $-2399/1200$、大于 $4079/1200$。围道下界至少为 $7\rho^2/12$，外帽下界为 $|U|>53/72$，试验壁对称差体积至少为 $961\pi/2$。高模界、Cauchy 数据的实际实现和解析余项由[原文](author/roots.md)论证。有限代数只复算给定前件下的系数、符号及数值界。$\sigma=0$ 消掉显示的四次虚部，无法消掉外帽下界。

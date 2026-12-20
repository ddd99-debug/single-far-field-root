# 计算输入、精度与复算

[题面](problem.md)的数学判定仍然开放。下列计算各有不同的证明对象。零曲线的逐阶构造和双室的入射直线证明均不以浮点优化为前件。

## 如何运行

在解压后的阶段根目录执行。可分别使用两个 Python 环境。保持断言开启。脚本只在新建的临时目录写入重跑数据，读取本目录的原始脚本和对照日志，不调用审核服务、网络或 Git。

~~~text
python verify-package.py
python checks/constants.py
python checks/replay.py bounds
python checks/replay.py explore
~~~

[复算器](checks/replay.py)按依赖顺序调各入口，标准输出为 JSON，进度输出到标准错误。检验环境为 Windows、Python 3.12.14。第一组使用 python-flint 0.7.1 以及 Python 整数、分数。第二组使用 NumPy 2.3.5、SciPy 1.17.1，BLAS、OpenMP、MKL 线程各为一。本次两组分别在独立临时目录完成。对照时只将 CRLF 换成 LF，四项算术检查和十八项浮点输出分别与原始日志一致。重跑其它平台时环境头、线性代数后端和近并列值排序都有可能改变文本。逐字相同是复现记录，数学等级按下面的依赖划分。

[离线试解压的第二次复算](checks/offline-replay.json)在 19:45–19:49 UTC 从准备发布的草稿包提取脚本，以包外临时工作目录重复上述两组操作。其输出摘要已与第一次记录逐项比对。该记录中 commit 取 draft，zip_sha256 标记当时供复算的草稿，不是最终发布包摘要。最终包还包含这次复算记录和之后的审核资料。

## 原始几何与复路径的算术复核

[常数脚本](checks/constants.py)只使用整数、分数、立方根的有理包围和交错 Taylor 和。它是审核期间单独进行的复算，由标准库核验入口直接重跑，对照[原输出](checks/constants.log)。下面的两组重跑数据不含这一次检查。

* [G](author/geometry.md)在未扰动模板的 $|H|/(4\pi\tau b^3)$ 为 $59/3072$，$|A\triangle B|/(8\pi\tau b^3)$ 为 $31/96$，形变后只要求保留规定裕量。按箱谱计数选定尺度的谱隙下界为 $1/6300$。该算术不提供任何截断谱的数值代用品。
* [W5](author/wave-body.md)的指数、顺序及横截不等式成立。[联合域绕行](author/mirror-turn-union.md)中 $\theta=3\arctan(40^{-1/3})>\pi/4$，记 $R=\cos\theta$、$I=\sin\theta$，这里两字母局部使用。按 (J8) 取两项较大者，在 (J6) 三段的归一化主项下界超过 $0.32$。它不包括 $o(1)$ 项，实际裕量须按原证明取充分大的分支序号。$0.32$ 不是散射误差界。代码不替代复延拓和算子估计。

## 可审查的有限算术

| 复算入口 | 对照证据 | 证明对象 |
| --- | --- | --- |
| [有理数 Taylor 和](checks/hm-coverage/hm95_rationals.py) | [对照值](checks/hm-coverage/hm95-rational-check.txt) | [圆盘耦合](author/hm95-disk.md)所列有限有理数界 |
| [整数区间](checks/hm-mirror/mirror_hm95.py) | [对照值](checks/hm-mirror/mirror-hm95.log) | [径向根和矩阵元](author/mirror-hm95.md)的备选核验 |
| [五环证书](checks/hm-rooms/rooms-rings-cert.py) | [Arb 日志](checks/hm-rooms/rooms-rings-cert.log) | [五环稿](author/rooms-rings.md)的模态区间和解析尾参数 |
| [六环证书](checks/hm-rooms/rooms-six-cert.py) | [Arb 日志](checks/hm-rooms/rooms-six-cert.log) | [六环稿](author/rooms-six.md)的有限盒、下一残差和光学界 |

[本次复算回执](checks/replay-bounds.json)含输出正文和摘要。五环在 320 位起算，六环中段用 640 位。五环的两条圈半径为 7、13，承载圈半径为 8 至 12 的五个整数。六环用 $(185,211,237,263,289,315)/25$。脚本参数与程序同存，无外部网格。下列量沿用这两稿的记号，散射振幅是 $e^{ir}A/r$ 中的 $A$，即 FF4 振幅除以 $4\pi$。$I$ 在这里表示光学量，另有隐盘量 $G$。

* 五环全圈条件下 $I+G>18-10^{-20}$。六环四条选定的实方程在 $10^{-11}$ 盒内有唯一根，但更大的 $10^{-6}$ 盒内下一项 $R_{32}$ 的第一分量大于 $10^{-3}$。在六环稿第 3 项的 $10^{-8}$ 盒、对称性及指定至三阶密度的条件下，$I+G>100-10^{-18}$。少保留一阶密度会改变符号结论。
* 有限不等式的机器证据要与两稿的解析 DFT 别名界、积分余项和高阶逆估计一起读。浮点打印的近似极大值仅帮助诊断。没有从有限复矩阵的数值秩删除角尾。以上是指定承载类的作者证明，不能据此一般否定镜像几何。

## 浮点探索

[复算回执](checks/replay-explore.json)保留每项命令、耗时、输出摘要以及警告尾部。15 个入口生成 18 个对照数据文件。输入表、初始值、截止阶均在相应脚本。不要在原日志目录直接运行会覆写同名文件的入口。

1. [W5 实验](author/wave-experiment.md)以 [wave_control.py](checks/hm/wave_control.py) 调用 [真实单体离散正解](checks/hm/whole_wave.py) 与 [形导及回代](checks/hm/wave_check.py)。[记录](checks/hm/wave_result.jsonl)含三个分辨率、66 个实高度、奇异值、左端数据、步长及另算的壁面误差。尺度八的指定平面波实验，在 46、33 档无正则拟合中，采样 (8) 均方根由 1.114 降到 .086，(10) 的均方根从 1.072 升到 30.37，完整远场差的离散分数从 10.474 升到约 271。大步没有作为新障碍物采用。阻尼后重新正解的三个 (8) 分数仍在 1.09 至 1.11 之间。采样数、基本解离散和形导尾均无认证界。
2. [混合图](author/mixed-experiment.md)由 [run_probes.py](checks/hm/run_probes.py) 重跑四份 JSONL。它保留实际平面负载，只测混合图问题。早期扰动矩阵带宽处理错误已修正，改后作中心差分检查。较低阶下降时更高未拟合模上升。两个阻尼实验使用的额外采样限制不同，均未验证连续几何和全余项。
3. [有限环源数值](checks/hm/ring_run.py)和[极点探索](checks/hm/ring_levels.py)的输出是 [ring_observations.jsonl](checks/hm/ring_observations.jsonl) 和 [ring_levels.jsonl](checks/hm/ring_levels.jsonl)。这两份浮点记录与上面的区间证书分开。有限半径和密度不能替代一张三维真实零壁。
4. [上半平面谱搜索](author/upper-tests.md)对应 [hm-coverage](checks/hm-coverage/) 的六份 upper 数据。深度扫描、优化和复核中出现病态逆矩阵警告，具体为 upper_depth.py、upper_opt.py、upper_recheck.py。点集、行列式、复极点估计均不能认证真实传递。严谨极点论证另见 [guide-pole](author/guide-pole.md) 和 [guide-plane](author/guide-plane.md)。
5. [单子午投影](author/mirror-floating.md)由 [grazing_probe.py](checks/hm-mirror/grazing_probe.py) 的五个函数依次生成五份 JSON。复算器把依赖的两个求解脚本复制到临时目录。即使一条子午通道精确相合也不能代替全角测量。

## 单体形导的第二种数值核对

[独立分数检查](checks/wave-score-check.py)只读原始奇异值 $\sigma_j$、左向量配对 $\alpha_j$、目标分数 $\|r\|$ 和正则参数 $\gamma$，不用原矩阵求解函数。以脚本的实堆叠、归一化和列坐标，仿射拟合的目标分数平方应为
$$
   \|r\|^2-\sum_j\alpha_j^2+
          \sum_j\left(\frac{\gamma^2\alpha_j}{\sigma_j^2+\gamma^2}\right)^2 .
$$
[对照输出](checks/wave-score-check.log)中三档网格、三类目标及六个参数一共 54 个分数的回代差均小于 $10^{-10}$。列坐标按高度在检查点的无权均方根白化，表中最后一栏据此由 $\|(\alpha_j/\sigma_j)_j\|_2$ 得到，不是原日志的面积加权高度，也不等同于速度延拓的 $W^{1,\infty}$ 范数。脚本可单独执行。

这是对已存浮点表内部一致性的第二种检验。公式首两项之差是有限采样向量在 66 列张成空间的正交补能量，不能用作实际无限维算子的正距离证据。这里的 $L,R,Q$ 分别表示该实验的实投影、全反射迹和正交相位分量。

## W5 的形导符号和移动观测点

[正负步复核器](checks/wave-derivative-check.py)读入原始 46、33 档针对 $L$ 的正则参数 4 的已存阻尼步，固定这一组 66 个实系数。三档网格各以 $s=1/2,1/4,1/8,1/16$ 对正负两侧重新求解，见[完整对照数据](checks/wave-derivative-check.json)。在 NumPy、SciPy 环境中执行

~~~text
python -B checks/wave-derivative-check.py
~~~

以 $X_s=X+sH e_x$ 记壁面采样位置，法向速度为 $h=H\nu_x$，$V_h$ 记固定空间点上的 Euler 形导。对外露面内点，
$$
 \left.\frac{d}{ds}\right|_0 U_{A_s}(M X_s)
      = V_h(MX)-H(X)(\partial_xU_A)(MX).
$$
原固定壁仿射检验 (10) 的增量是 $V_h(MX)+h q_A(X)$。因此移动点差分须加上 $H(\partial_xU_A)(MX)+h q_A(X)$ 才能与该增量比较。这里没有对移动速度换相，也没有把移动点函数的导数当成仿射问题的边界值。直接用中心面元作加权。表中为 $s=1/16$ 的绝对均方根差。实投影与远场两列使用固定采样点，不需要这两项校正。

| 网格 | 实投影 | 移动点与 (10) 直接相比 | 补回两项后与 (10) 相比 | 镜像远场差的导数 |
| --- | ---: | ---: | ---: | ---: |
| 24 × 18 | 0.00489 | 0.02425 | 0.000309 | 0.00178 |
| 36 × 26 | 0.00167 | 0.02427 | 0.0000781 | 0.000152 |
| 46 × 33 | 0.000767 | 0.02426 | 0.0000178 | 0.0000203 |

最细网格实投影列的预测变化范数约为 0.02765，最后两个步长的差分之间约差 0.0000137，二者与形导列的差仍在 0.00077 左右。缩小步长没有消除这一差别。每次求解都会改变离散源点和拟合矩阵。结果只核对同一阻尼方向的浮点实现，不提供离散误差上界或牛顿收敛证明。这组核对独立于前述十八份浮点对照输出。

## 精确传递与截断的界线

对物理 $T$，本轮采用整面解析判据和真实测试，没有把点源或 Galerkin 离散的奇异值当成 $T$ 的完整奇异系统。对已独审的双室实体，[整合稿 §11](review-rooms/manuscript.md)直接证明任意正面积子集上的原波 Picard 逆代价发散。任意截断时相应的最优累计逆代价平方是 $\sum_{j\le n}|\langle \beta,v_j\rangle|^2/s_j^2$，未计尾决定是否可达。这个发散结论不需要从前若干项外推。对树状材料的真输入预算，直接用正问题和完整传递算子估计，未用源拟合系数替代孔输入。

## 与仓库的冻结版本比对

自含的文件检查不依赖旧仓库。若已有包含冻结提交及所需原始对象的本地 Git 库，可另用[取件复核器](checks/frozen.py)。把下面的 REPOSITORY 换为对应工作树或裸库路径。

~~~text
python -I checks/frozen.py REPOSITORY
~~~

脚本以提交和路径读取 Git blob，不修改分支和工作区。先逐条比对[来源表](sources.tsv)，对原生账本按指定行号截取原行，加一个 LF，再核对摘要和内容。另比对补充的 pressure-ball.md 和[索引摘录](baseline-index.tsv)。本轮在从 GitHub 独立取回的对象上复跑，见[记录](checks/frozen.log)。71 个读入的原始文件涵盖 119 条来源（含 60 条账本行）、一份补充件和两份根索引。旧索引中 92 行摘录全部逐字匹配。该检查不能确认旧证明为真。

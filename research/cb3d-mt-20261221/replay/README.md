# MT 作者计算的离线复演

**INCOMPLETE — OPEN · NOT_LEAN_FORMALIZED**

本目录复算三个作者分区的十个程序。八项正常输出与原存档逐项一致，一项准确复现旧版错误，另一项为原先没有独立 stdout 文件的符号计算补录输出。复演只检查程序在指定输入下的运算与记录一致性。原生独审的范围由各自的 `review-*/binding.json` 和稿件决定。任何一项有限计算都没有单独证明真实镜像匹配、完整唯一性或精确反例。

## 运行

在本目录执行

```text
python -I -B -X utf8 replay.py
```

默认读取相邻 `../author/` 下的 `mt-edge-20261221`、`mt-cost-20261221`、`mt-spectrum-20261221`。若三个目录位于其他位置，可用 `--author PATH` 指定共同父目录。复演时使用 Python 3.12.14、python-flint 0.7.1（FLINT 3.2.0）、SymPy 1.14.0 和 mpmath 1.3.0。程序不连接网络、不安装包。已在本地另存第三方包时，可用 `--packages PATH` 指定可信包目录，可重复指定。换版本可能改变区间输出的印刷精度或符号排列，文本不一致时须核对原因。

程序先检查所有待执行脚本和作者输出的原始 SHA-256，再在独立临时目录逐个运行已绑定的脚本。两个需要相邻程序的脚本各只带入一个已绑定的助手。子进程保持断言开启，默认每个进程限时 120 秒，可用 `--timeout` 设定秒数。默认模式逐字节核对本次输出和 [results](results/) 中的复演文件，并核对 [records.json](results/records.json) 的运行记录，不改写作者原件或既有复演件。若需在其他位置生成一份新副本，可追加 `--capture NEW_DIR`，目标必须是作者目录之外尚不存在的目录。

原始哈希覆盖 CRLF 或 LF 在内的全部字节。仅比较 stdout 时把 CRLF 统一为 LF，绝不为匹配而舍入数值。预期失败项仅比较标准错误末行的完整断言对象，忽略易变的临时路径、行号和封装调用栈。该项必须退出码为 1 且 stdout 为空，其余九项必须均以 0 退出并通过程序自身断言。

## 复演对象和边界

| 程序和输出 | 方法 | 直接检查的内容 |
| --- | --- | --- |
| [edge-order-check](results/edge-order-check.txt) | Python 分数与 Laurent 多项式 | 40 组二阶或四阶投影公式与对称递推比较，另在五个起始阶和七个角频率上检查低阶公式。该有限表中的零项为 `(2, 0)`，取 `h₇ = −4`、`h₉ = −1409/2520`。 |
| [edge-energy-check](results/edge-energy-check.txt) | Python 分数 | 起始阶 2、6、10、14、18、198，各取角频率 −3 至 3，检查扣除三个高阶项后余量的二阶差分均为零。全阶结论还需 [稳定性稿](../author/mt-edge-20261221/edge-orders-stability.md) 的论证。 |
| [edge-v0-order-check](results/edge-v0-order-check.txt) | 旧公式的失败复现 | 旧版首次在四阶投影 `m=2, j=1` 失败。残差的常数项为 `−711572/315`。原断言保存在 [旧记录](../author/mt-edge-20261221/edge-v0-order-check.txt)，符号修订见 [导读](../author/mt-edge-20261221/edge-index.md)。 |
| [cost-check](results/cost-check.txt) | 整数向外舍入区间、分数 | 复算 [三次校准稿](../author/mt-cost-20261221/cost-proof.md) 的 Ritz 上界试验、去除质量及第二特征值下界试验、半径 `[4.49,4.67]` 上的球面压力包络。 |
| [cost-shell-check](results/cost-shell-check.txt) | 整数向外舍入区间、分数 | 复算 [小开口球壳稿](../author/mt-cost-20261221/cost-shell.md) 的圆周率包络和半径 `[3.141,3.142]` 上的压力平方与相位导数相关量。 |
| [cost21-j8](results/cost21-j8.txt) | SymPy 符号运算 | 在 [抛物图稿](../author/mt-cost-20261221/cost21-parabola.md) 约定下复算 `j+4` 处零迹，并保留该阶自由谐项检验 `j+8` 处的 (PA4a) 恒等式。原稿无单列输出，本次留存。 |
| [sp-seam](results/sp-seam.txt) | SymPy 有理多项式 | 两个半圆参数图、每图 32 个子区间上的 Bernstein 系数正性检查。限于 [给定 b=4 形状](../author/mt-spectrum-20261221/sp-edge.md) 与所列 `m=2,6` 条件。 |
| [sp6-six](results/sp6-six.txt) | Python 分数 | 对 324 个有理参数三元组各检验八个等式。由有限表推出参数恒等所需的次数界和插值论证见 [六阶稿](../author/mt-spectrum-20261221/sp6-six.md)。 |
| [sp-ball-cert](results/sp-ball-cert.txt) | 800 位二进制精度 Arb/Acb 区间 | 半径 `19/2`、球心距 `43/2` 的辅助试算，有限截断 `N=64, M=106`。区间断言全部通过。此组参数未用于后续的五阶谱构造。 |
| [sp-j5](results/sp-j5.txt) | 1100 位二进制精度 Arb/Acb 区间 | 球心距 21，在 `[9.355,9.356]` 内按球贝塞尔函数 `j₅` 符号二分 850 次，有限截断 `N=66, M=106`。这是 [紧构造稿](../author/mt-spectrum-20261221/sp-compact.md) 采用的数值部分。 |

两组球面区间计算中，`X`、`Z` 是步长 `10⁻¹⁴` 的前向差商，`u` 是候选点有限展开的区间值。差商向真导数转换、无限尾控制、真实零点与合法材料的构造需另读 [sp-j5.md](../author/mt-spectrum-20261221/sp-j5.md) 和 [sp-guide.md](../author/mt-spectrum-20261221/sp-guide.md)。小残差本身没有给出精确零点。浮点搜索、导频试算、长扫描、已弃用的离散种子和网络检索均未列入本次复演。

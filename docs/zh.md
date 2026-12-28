# 换掉中间的物体，远场会变吗？

把左图的橙色物体 $A$ 换成右图的 $B$，蓝色的环一个也不动。两个物体的表面相隔一段距离，较大的 $B$ 能把 $A$ 整个包在里面。

![左右两图的蓝色环完全相同，只有橙色的中心物体从 A 换成了 B](cover.png)

对论文构造的这两个声软障碍物，用同一束平面波照射，**从任何方向观测，散射波的复远场都完全相同**。图中用三个环代表整组环。沿公共轴线[切开来看](geometry.svg)，每个实心环会留下两个圆盘。环数、间距和大小都是示意。

[论文 PDF](../edition/main.pdf) · [构造详解](construction.md) · [研究分工](contributions.md) · [历次研究记录](../history/README.md)

## 为什么要加这些环？

从远处观测散射波，能否反推出障碍物的形状？Schiffer 问题的单平面波版本把条件限制得很严。波数和入射方向事先给定，观测时能测到球面上每个方向的振幅和相位，却不能换一束波再试。

声软物体表面的总声压为零。如果同一个声场恰好在一内一外两层闭合曲面上都为零，选哪一层做边界都可以。选内层，两层之间还有声场。选外层，这片空间填成了实体。外面留下的声场完全一样。

早期的构造能找到这样的两层曲面，但需要自己挑选照到中心的波。怎样让事先给定的平面波也做得到？

离中心很远的环依然受到单位振幅的平面波照射。中心物体散射出去的波传到环上时，已经弱了许多。利用这个差别，可以调节环送往中心的波。还有一步最容易漏掉。中心物体也会把波散射回环上，改变环下一次送来的波。[论文第 3 节](../edition/main.pdf#page=6)把这部分影响算进去，求出同时满足所有边界条件的声场。

三维情形下，先固定任意波数 $k>0$ 和方向 $d\in S^2$，取入射波 $e^{ikd\cdot x}$。[定理 1.1](../edition/main.pdf#page=3) 给出的两个障碍物满足

$$
D_1=A\cup C,\qquad D_2=B\cup C,\qquad
f_{D_1}(\theta)=f_{D_2}(\theta)\quad(\theta\in S^2).
$$

其中 $\overline A\subset B$。公共部分 $C$ 由有限个互不接触的同轴实心环组成，各环都有正的厚度，与 $B$ 之间也有空隙。两个障碍物都有实解析边界，外部空间都连通。物体本身分成了几块。要求物体本身连通时，这个构造还不能回答唯一性问题。

## 一条原本排在第二位的路线

我是 [ddd99-debug](https://github.com/ddd99-debug)，负责这个项目的研究安排。9 月初，我给研究会话留了两种可能的答案。可以证明这样的观测足以唯一确定物体，也可以造出两个不同的物体，让观测结果完全相同。

项目里很快积累了一批只对特殊形状成立的结果。9 月 12 日，我追问，下一轮能解决一般情形中的哪个物理困难？9 月 20 日，我调整了任务的结束条件。证明一条辅助引理后，可以接着用它推下去，也可以放弃这条路线。

10 月 1 日，前一轮还在研究两个远场之差的驻点。即使找到一个局部最小值，误差也可能大于零。我在 [C093 的任务中](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/USER_EXECUTION_AUTHORIZATION.json)把主要精力放到另一个问题上。如果两个远场恰好相等，能推出哪些几何限制？同时让另一组模型尝试构造反例。

结果出在第二条路上。负责构造的 Codex 会话提出把反射体放远。主会话指出，普通镜面可能破坏早先证明依赖的轴对称性。改用同轴的环面，就能保留这种对称性。两名 AI 研究助手分别推导、检验环面上的散射，主会话再把它与两层零声压曲面的构造结合起来。这个过程可以在[当时的研究笔记](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/LEAD_STATIC_AND_RETURN_ATTEMPTS.md)里看到。

## 已经读过三遍，为什么还要重读？

两次模型通读和一次 Rethlas 核验都没有报告关键缺口。接下来我要求[固定这一版初稿](https://github.com/ddd99-debug/single-far-field-root/blob/97593d915cfe8ff095c889f64cd5d113aa6d0c26/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/USER_EXECUTION_AUTHORIZATION.json)，分别重建局部解析构造、环面算子和联合度数论证，检查它们之间的条件能否接上。

五个审读会话中，负责局部分析和通读全稿的两个会话都指出了[第 1364 行](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_PROOF_REQ1.md#L1364)。原稿对乘积求导后，仍然只用输入函数本身的范数去估计结果。把球的半径稍微改一点，再试越来越高阶的球谐函数，就能看出这个估计为何不成立。

后文真的需要这么强的估计吗？审读者沿着公式往下查，发现后文采用的范数已经包含输入函数的导数。于是我要求先单独交付[最小勘误](../examples/line-1364.diff.txt)，再整理英文稿，分别核对数学论证和文件是否完整。这样就能从几行修改中看出原稿错在哪里，避免在整篇重排之后猜测。

我负责选择研究路线，决定何时停下来复查，以及让下一轮审读者重点检查哪些推导。模型提出了远处反射体的设想，推导环面散射、编写计算程序，又在分项审读中找出了这个错误。[英文案例](case.md)给出了各个角色对应的原始工作。

## 研究软件也遇到过同样的问题

9 月 2 日，我要求在两个指定版本上分别检查[双机调度程序](https://github.com/ddd99-debug/single-far-field-root/pull/66)。[第一次测试](https://github.com/ddd99-debug/single-far-field-root/issues/67#issuecomment-5508655765)模拟了作者在审查期间提交新代码的情形。审读者看的是旧版本，通过标记却落到了新版本上。[修订后重测](https://github.com/ddd99-debug/single-far-field-root/issues/68#issuecomment-5510573952)，原来的九项问题解决了七项。这份改动最终没有合并。

论文也会遇到这个问题。初稿通过了一次审读，修订过的段落还能沿用原来的结论吗？[工作流说明](system.md)列出了调度程序的实现和论文版本检查的测试。

后来我也调整了研究的调度方式。9 月 18 日，我要求让正在进行的推导和验证先做到可以保存的地方，再暂停自动派发。此后每轮由我决定研究什么、何时停下来。10 月这三轮沿用了同一个 Codex 主会话，分别有五个、五个和四个关联会话参与。[十一条指令的时间与摘要](../history/decisions.tsv)可以和各轮结果对照。

## 论文、时间与复算

[原始记录](../history/README.md)将初稿、审读和修订分别对应到 2026 年 10 月 1 日的三次提交和 GitHub 评论，时间均按 UTC 计算。当时的研究没有公开。记录支持独立完成的时间早于 Wu 和 Yang 在 12 月 23 日首次提交预印本的时间，不能据此认定全球优先权。[两种构造](comparison.md)在球谐模态的选择和反射体的几何形状上都有差别。

[12 月 26 日阅读版](../edition/main.pdf)增补了研究背景，[前一天的版本](../paper/main.pdf)仍可查阅。

在仓库根目录用 Python 3.12 运行

~~~sh
python -B verification/check.py
~~~

程序重新计算[两组区间界](../verification/README.md)。[五项算术检查](../formal/FiniteData.lean) 验证了这些界能推出的数值结论。

## Lean 证明到了哪一步？

[Lean 工程](../formal/README.md) 已证明双壁问题的线性化结果。对固定的同轴环阵列，在轴向平面波照射下，散射解存在且远场唯一。加入中央障碍物后，还要证明同一组环产生的实际照明能让两面中央壁上的总场同时为零。**定理 1.1 尚未在 Lean 中完整证明。** 论文仍待外部专家审阅。

[中文证明进度与复现命令](../formal/Scattering/checks/STATUS.zh.md) · [完整核验包](../formal/snapshots/SFF-Lean-20261228-1203Z.zip)

<details>
<summary>复查一次取错证明的经过，以及各份意见对应的稿本</summary>

~~~sh
python -B -m replay case c093
python -B -m replay.audit
python -B -m replay.timeline
~~~

第一条命令重现当时怎样排除了一份内容不符的材料。文件的哈希值正确，证明的却是另一个命题。第二条列出每一版有几份对应的审读记录。第三条核对时间、提交和留存的阅读版。查验原始会话需要另行调阅私有档案。

</details>

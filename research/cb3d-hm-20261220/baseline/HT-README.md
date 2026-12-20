# 一次预定单位平面波的完整复远场能否唯一确定每件合法三维声软材料？

**INCOMPLETE — OPEN · 本轮归档暂停 · NOT_LEAN_FORMALIZED**

本轮的[原生独审](review-tilt/verification.json)通过了一条**共中心正径向图的必要条件**。它同时适用于嵌套和横截，不要求半转。未找到一件合法材料 $A\ne RA$ 使指定入射下 $P_-F_A\equiv0$。若做到，半转协变性会使 $A,RA$ 直接成为原题反例。一般三维 CB、一般严格嵌套 N、暴露横截 X、轴向 N₂ 及半转问题均未决。

[原题](problem.md) · [输入原文](prompt.txt) · [最短失败链](physical-gap.md) · [实体与选参](parameters.md) · [完整作者索引](author-index.md) · [版本与历史](history.md) · [计算及重放](computations.md) · [研究时间线](work-log.md) · [状态](status.json)

## 已经排除了什么

取预先固定的 $k>0$、单位实方向 $d$ 和唯一入射 $e^{ikd\cdot x}$。对共用一个中心的两张不同光滑正径向图，设 $W=k\max |a_{\rm phys}-b_{\rm phys}|$ 为最大径向差，$V=k^3\min(|A|,|B|)$ 用物理体积。若全方向完整复远场相同，则 $W>\pi$。令 $\mathcal R=(1-\pi^2/W^2)^{-1}$，当它充分大时，数值常量 $c>0$ 使

$$
 \min\left\{\log V,\ \log\left(\max_{D=A,B}\sup_y k^3
                   \int_{G_D\cap B_{1/k}(y)} |U_D|^2\,dx\right)\right\}
 \ge c\,\mathcal R^{1/100}\log\mathcal R .
$$

因此若最大径向差从上方趋近半波长，任何仅随 $\mathcal R$ 多项式增长的体积上限都不足以维持匹配。[定理 §10](review-tilt/manuscript.md)的 (42) 还在每个指定斜支撑点附近给出带距离惩罚的实际**自身外域**场下界。证明用单射线区间、两个真实相位、上壁压力、精确入射在材料内部的值及三维出射核。没有证得与总体积、场幅无关的统一宽度增量。两圈实心环体的管截面厚度不能代入这个径向定理。

[受审原文](review-tilt/manuscript.md) · [逐步中文核对](theorem-check.md) · [范围](review-tilt/scope.json) · [回执](review-tilt/verification.json) · [绑定](review-tilt/binding.json)

## 最接近反例的实际构形

| 构形 | 已达到 | 具体障碍 |
|---|---|---|
| [甲，两圈实心环体](author/spectrum-evidence.md) | 真实差室中分别取得第 2、3 级或第 3、4 级恰好重合于 1，可破除多余镜像 | [局域盒](author/localized.md)及[整段带](author/beam.md)各自的全部复化核仍与真实上壁压力相距至少 $c a^2$，范数为包络两开面的总变差 |
| [乙，共同出射级数](author/roots.md) | 内球半径 2，半径 8 处整圈并根，总次数不受奇偶限制，真实候选图的归一化体积差至少 $961\pi/2$ | (B4) 的特定数据有 $\Im g=16384t^4+O(t^5)$。调零这项后 (B5) 的外帽模仍大于 $2/3$ |
| [两深度和共侧修正](author/roots-evidence.md) | 同一几何既有恰双重室谱，又有真实纯入射双相激发。固定横截面宽度，归一化体积差趋于 $2abD>0$ | [修正后](author/roots-side.md) $0<2\lVert P_-F_A\rVert_2\le P(L)e^{-5\sigma L/2}$。每个有限成员都失败，材料半径随深度无界 |
| [真实整壁检验](author/pressure-evidence.md) | 去掉共同源球后，对固定外球和两片控制得到有前件的定量障碍。另有[七个实参数球](computations.md)的解析排除 | 尚未控制任意光滑全壁改形的真实复余量 |

表内为作者结果。构造出不对称实体、调准真实差室谱或把误差压小，均未给出精确反例。对两个模板，仍须在**同一件**几何找到来自完整差室核的 $w$，使 $\partial_n w=\partial_n U_O[e^{iz}]$ 在整个 $\Sigma$ 成立。根对方法还须在同一出射场中实现全局实性和光滑有向换支。详见[物理断点](physical-gap.md)。

[共同场极限 (334)](author/directed-limit.md)在作者侧把近临界峰值移到共同无界流体，仍未排除允许方向的强放大。这一步以及[两支径向频率检验](author/directed-caps.md)不属于原生回执。一般非径向拓扑、余下径向宽度和大响应几何亦未穷尽。没有把有界共同流体中的两套物理解认作同一套。

## 如何接手和复核

1. 从 [core](author/core.md) 核对量纲和几何接口。半转限制的是奇方位指标，保留所有总次数。半转角 $\pi$ 与上面的半波长阈值来源不同。
2. 通过[按问题分组的目录](author-index.md)找原稿及反检验。避免把混合入射解当作纯入射解，也避免拿逐阶更换的几何当固定紧族。已撤回双圈角度计算保留在 [superseded](author/superseded/edge.md)，使用[修订稿](author/edge.md)。[草稿摘要表](versions.json)中有四版内部旧稿只存摘要和相应反检验。全部正式送审材料及回执均在此包。
3. 查[历史依赖](history.md)、[冻结输入清单](sources.tsv)、[旧索引摘录](baseline-index.tsv)和[更早 Git 对象](archived-refs.tsv)。冻结版本为 [7321a5d2](https://github.com/ddd99-debug/single-far-field-root/tree/7321a5d2aca6ced62a99476d2f90f97a220bf9c5)。旧地图、大索引与三份大账本按路径和摘要定位，另含目标摘录。历史原稿中相对于原仓库的链接按冻结路径解释。
4. 在仓库下载 [CB-HT-20261220.zip](CB-HT-20261220.zip)，解压后在目录中执行下列命令。解压包不再内嵌 ZIP 本身。第一行只需 Python 标准库，后两行的依赖和其他计算见[计算说明](computations.md)。

~~~text
python -X utf8 verify-package.py
python -X utf8 replay.py
python -X utf8 check-centres.py
~~~

[本轮主账本](native/ht/proof_steps.jsonl) · [失败记录](native/ht/failed_paths.jsonl) · [原生审稿输入](review-tilt/request.json) · [原生服务返回](review-tilt/return.json) · [环境版本](scope.json) · [内容摘要](SHA256SUMS.txt)

只使用原生 Rethlas。主账本和径向定理账本各存同一回执，合计一次独审。无终局审稿，未用 Horizon、Lean 或 mathlib。未恢复旧 Goal、旧队列或下一阶段。

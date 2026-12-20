# 一次指定平面波的完整复远场能否确定任意合法三维声软材料？

## 全部作者稿的阅读索引

先看[最短未证链](physical-gap.md)、[参数和实体](parameters.md)与[原生范围](theorem-check.md)。本表按问题排列，稿内编号须结合文件名使用。中文条目用于定位。多个版本、例子、同一证明的分稿与反检验均保留，不能把目录行数当作独立定理数。

**只有[整合稿](review-tilt/manuscript.md)有本轮原生回执**，对应 [tilted-integrated](author/tilted-integrated.md) 的同一字节串，限定在共中心正径向图的必要条件。其余材料均按作者稿或同组反检验解读。特别是第 10 组，文件内即使有 independent、stress 或 verified 字样，也不授予原生审核状态。

请保留以下版本区别。

* 双圈角度取 [edge](author/edge.md) 和[修订脚本](author/edge-identity.py)。[旧文](author/superseded/edge.md)及[旧脚本](author/superseded/edge-identity.py)只追溯错误。
* 球 Bessel 向内零点取 [spectrum-two-radius §1](author/spectrum-two-radius.md) 的条件 (A) 或直接核零。大总阶下固定加十不够。
* 后极体积、放大、压力权与角尺度有多次修订。请按[压力导读 §§6–7](author/pressure-evidence.md)辨别已被反检验否决的假设、反设中的结论与最终无条件的必要条件。后续 (334) 和 (342) 的前提不同。
* 用 [roots-loaded](author/roots-loaded.md)、[roots-tail](author/roots-tail.md)、[roots-side](author/roots-side.md) 时保留各自极限顺序。个别英文稿中的 hard wall 按其实际写出的零 Dirichlet 条件理解。

[01 · 入口、验收与审稿](#set-1) · [02 · 甲路，真实室谱与接缝](#set-2) · [03 · 乙路，出射根对与真实形状](#set-3) · [04 · 精确双重谱与全壁误差趋零](#set-4) · [05 · 真场、单点条件与外球](#set-5) · [06 · 开片对称、圆交线、扭转与角模](#set-6) · [07 · 真实散射的几何尺度、频带与照明](#set-7) · [08 · 射线、阵列、连续源与数据型限制](#set-8) · [09 · 径向临界层、反向集中、局部放大](#set-9) · [10 · 作者侧反检验及适用域](#set-10)

<a id="set-1"></a>
### 01 · 入口、验收与审稿

先读 core 核对无界共同流体、交线迹和尺度，再按路线查看证据导读。

| 稿件 | 内容 |
|---|---|
| [core](author/core.md) | 单室拓扑、入射协变、两条压力检验、层势与奇形导 |
| [spectrum-evidence](author/spectrum-evidence.md) | 甲路证据导读，含两组环室、完整角约束与混合入射对照 |
| [pressure-evidence](author/pressure-evidence.md) | 实际压力、形导、固定外球、角谱与放大估计导读 |
| [roots-evidence](author/roots-evidence.md) | 乙路证据导读，含整圈实性、两深度试验与全尾 |
| [tilted-integrated](author/tilted-integrated.md) | 共中心正径向图的局部场增长必要条件，原生受审同文 |
| [review-proposal](author/review-proposal.md) | 整合前的径向宽度与对数下界稿 |

<a id="set-2"></a>
### 02 · 甲路，真实室谱与接缝

两张真实零壁、单一差室内的双重谱、满足全阶配对的两个局部解分别检查。

| 稿件 | 内容 |
|---|---|
| [spectrum](author/spectrum.md) | 两圈实心环体的局域盒、真双重谱与反射配对 |
| [localized](author/localized.md) | 材料内的平面测试排除局域室模族 |
| [spectrum-band](author/spectrum-band.md) | 整段带的双重谱、谱隙与局部两相解 |
| [beam](author/beam.md) | 整段带可见片上的真实入射测试 |
| [edge](author/edge.md) | 修订的第二角方程、极点及提示词双圈轮廓 |
| [pressure-edge](author/pressure-edge.md) | 接缝处两个实控制的条件计算 |
| [band-drift](author/band-drift.md) | 真重谱环室的二次系数绕转和四次配对缺陷 |
| [drift-physical](author/drift-physical.md) | 绕转系数在物理外域的代价 |
| [jet-controls](author/jet-controls.md) | 同一谱级上的成对接缝系数控制 |
| [pressure](author/pressure.md) | 同向双侧法导的形变、主符号与有限预算压力检验 |
| [spectrum-winding](author/spectrum-winding.md) | 周期直室的真配对与弯曲后的角频率障碍 |
| [spectrum-return](author/spectrum-return.md) | 闭合回流组件及二阶配对检验 |
| [channel](author/channel.md) | 交叉周期结构与两片闭合障碍 |
| [guide](author/guide.md) | 指定入射对交叉导管整股流量的限制 |

<a id="set-3"></a>
### 03 · 乙路，出射根对与真实形状

方位奇偶与总阶奇偶分开。出射试验场只有经整壁复零迹检查才能认作该壁的物理解。

| 稿件 | 内容 |
|---|---|
| [roots](author/roots.md) | 共同内球出射级数、整圈并根、首个虚部和外帽检验 |
| [roots-hardy](author/roots-hardy.md) | 整条赤道的无穷角修正 |
| [roots-band](author/roots-band.md) | 修正后的纬向延拓检验 |
| [cost](author/cost.md) | 固定赤道数据的真实外域延拓代价 |
| [fold](author/fold.md) | 扭转排除保留两行实压力的完整赤道插值 |
| [fit](author/fit.md) | 全壁拟合、七组区间证书与实参数邻域的解析排除 |
| [roots-closure](author/roots-closure.md) | 同一总场实部的两张整壁、第二偶模与虚部下界 |
| [spectrum-two-radius](author/spectrum-two-radius.md) | 双径向层的混合入射真匹配与偶相位缺失 |
| [finite](author/finite.md) | 有限球谐总场在单圈互换上的偶相位限制 |
| [odd](author/odd.md) | 真场单奇总阶与赤道扭转 |
| [roots-parity](author/roots-parity.md) | 反演奇部的有限带状谐波与赤道不对称性 |
| [pressure-odd-zonal](author/pressure-odd-zonal.md) | 赤道横截的真实奇总阶投影 |
| [roots-separate](author/roots-separate.md) | 无穷方位叠加与柱形局部交叉 |

<a id="set-4"></a>
### 04 · 精确双重谱与全壁误差趋零

特别区分非零趋零的远场差和同一固定实体上的精确等式。

| 稿件 | 内容 |
|---|---|
| [roots-rough](author/roots-rough.md) | 粗糙角窗口上的解析星体，完整远场差严格正且趋零 |
| [roots-loaded](author/roots-loaded.md) | 两种相称深度、谱调准、纯入射两相激发和整面误差 |
| [roots-tail](author/roots-tail.md) | 两个实端面修正无法消掉的衰减模 |
| [roots-side](author/roots-side.md) | 共侧位移消去第一窄向指标的全部宽向行 |
| [spectrum-global](author/spectrum-global.md) | 同一几何的双重谱和整圈真内核场任意预定有限阶相合 |
| [spectrum-load](author/spectrum-load.md) | 球腔对的远程压力传递模型 |
| [spectrum-inner](author/spectrum-inner.md) | 实际凹角旁内面改动与远端尾部 |

<a id="set-5"></a>
### 05 · 真场、单点条件与外球

每个传播结论均须回到指定开片、可达通道、误差阶或延拓前件。

| 稿件 | 内容 |
|---|---|
| [pressure-ball](author/pressure-ball.md) | 固定共同外球的两片形导下界与有条件的非线性否决 |
| [inner-gap](author/inner-gap.md) | 交集内核切球上的收缩频带 |
| [uniform-gap](author/uniform-gap.md) | 从单个频带到真实远场误差的定量传递 |
| [log-wedge](author/log-wedge.md) | 真内域场在一点高阶相合的代价 |
| [phase-cost](author/phase-cost.md) | 真室内固定球上的相位代价 |
| [roots-inner](author/roots-inner.md) | 内包络真场在一处解析缝的延拓 |
| [spectrum-point](author/spectrum-point.md) | 一处光滑交点对真实物理对称的检验 |
| [spectrum-germ](author/spectrum-germ.md) | 收敛的形式壁与真实开片 |
| [spectrum-transfer](author/spectrum-transfer.md) | 单点形式壁等式到精确物理开片 |
| [spectrum-room](author/spectrum-room.md) | 单个接缝导数列何时足以决定真实压力 |
| [spectrum-wave](author/spectrum-wave.md) | 两张零壁在光滑暴露交缝上的拟解析检验 |
| [spectrum-critical](author/spectrum-critical.md) | 临界张角的 Carleman 估计及有限阶代价 |
| [spectrum-endpoint](author/spectrum-endpoint.md) | 单点物理检验的临界对数速率 |
| [pressure-log-row](author/pressure-log-row.md) | 真切球高阶中的固定方位系数 |
| [pressure-log-band](author/pressure-log-band.md) | 真切球成比例高频带的幂次障碍 |

<a id="set-6"></a>
### 06 · 开片对称、圆交线、扭转与角模

轴线方向、是否整圈、是否保持到全阶、扭转消失阶和入射方向影响适用范围。

| 稿件 | 内容 |
|---|---|
| [one-patch](author/one-patch.md) | 两模板从一个外露开片出发的旋转限制 |
| [spectrum-group](author/spectrum-group.md) | 外包络等距群的条件刚性 |
| [spectrum-torus-axis](author/spectrum-torus-axis.md) | 环体外露开片的倾斜旋转轴 |
| [spectrum-torus-all](author/spectrum-torus-all.md) | 双圈环体的任一仿射轴旋转开片 |
| [spectrum-planar](author/spectrum-planar.md) | 平面单缝和倾斜异面轴 |
| [spectrum-skew](author/spectrum-skew.md) | 一处外露片的水平错位轴 |
| [spectrum-skew-perpendicular](author/spectrum-skew-perpendicular.md) | 非平面交缝与两垂直倾斜轴 |
| [spectrum-angular](author/spectrum-angular.md) | 非旋转变化与整条边的角频率限制 |
| [spectrum-formal-azimuth](author/spectrum-formal-azimuth.md) | 真角相位、强度与径向差异的单点检验 |
| [spectrum-load-rigidity](author/spectrum-load-rigidity.md) | 指定平面波下可交换圆交叉的共焦抛物条件 |
| [spectrum-load-confocal](author/spectrum-load-confocal.md) | 去掉交换反射后的正交圆交叉 |
| [pressure-azimuth](author/pressure-azimuth.md) | 真实平面波相位和强度的局部方位检验 |
| [pressure-mirror](author/pressure-mirror.md) | 镜像横截圆上的高方位投影 |
| [pressure-mirror-band](author/pressure-mirror-band.md) | 无旋转喷注假设的镜像圆交缝 |
| [pressure-ray](author/pressure-ray.md) | 外露一侧快速衰减改图的刚性 |
| [pressure-parabolic-linear](author/pressure-parabolic-linear.md) | 抛物交线线性化双迹的解析参数化 |
| [pressure-parabolic-products](author/pressure-parabolic-products.md) | 抛物交线非线性展开的变换乘积 |
| [pressure-parabolic-curvature](author/pressure-parabolic-curvature.md) | 首个角曲率项的三次耦合 |
| [parabolic](author/parabolic.md) | 完整抛物交叉的解析壁面运动 |

<a id="set-7"></a>
### 07 · 真实散射的几何尺度、频带与照明

注意球壳厚度、内半径、外半径和切向尺度的区别。

| 稿件 | 内容 |
|---|---|
| [bare](author/bare.md) | 无固定内核时的临界外半径和归一化压力分离 |
| [waist](author/waist.md) | 径向收腰的两实相与锥域谱限 |
| [coverage](author/coverage.md) | 受照侧需要的差室态分布 |
| [bend](author/bend.md) | 一般拓扑下横向支撑差与压力代价 |
| [forward](author/forward.md) | 远场高次尾控制的几何尺度与截束代价 |
| [roots-tip](author/roots-tip.md) | 横向界与长前尖的成本 |
| [roots-height](author/roots-height.md) | 真半转匹配的前向逃逸代价 |
| [roots-fresnel](author/roots-fresnel.md) | 实际长前向射线的对数代价 |
| [roots-arc](author/roots-arc.md) | 一条短外域弧对半转构形的排除 |
| [roots-poisson](author/roots-poisson.md) | 物理外露弧的圆周 Poisson 检验 |
| [roots-convex](author/roots-convex.md) | 一般凸支撑片的局部检验 |
| [roots-flat](author/roots-flat.md) | 无周期散射假设的平支撑片 |
| [roots-window](author/roots-window.md) | 仅在窗口中受壳层约束的壁 |
| [roots-order](author/roots-order.md) | 含容量例外的单向位移检验 |
| [roots-shift](author/roots-shift.md) | 粗糙角窗口上的重复真实位移 |
| [roots-local](author/roots-local.md) | 粗糙星体的反射相位局部检验 |
| [roots-spikes](author/roots-spikes.md) | 外包络在固定物理尺度上的必要变化 |
| [roots-grazing](author/roots-grazing.md) | 分布式双壁设计的掠射限制 |
| [roots-layer](author/roots-layer.md) | 紧掠射层的完整角响应 |
| [roots-annular-growth](author/roots-annular-growth.md) | 出射共同延拓在环带上的代价 |

<a id="set-8"></a>
### 08 · 射线、阵列、连续源与数据型限制

部分稿只排除一种合成表示。要推到一般唯一性还须控制所有真实物理数据。

| 稿件 | 内容 |
|---|---|
| [ray](author/ray.md) | 两个真实受照片间反射射线的相位与面积 |
| [rim](author/rim.md) | 照明片边缘的非线性精度极限 |
| [retro](author/retro.md) | 交叉回射结构与第二个独立相位 |
| [saddle](author/saddle.md) | 共振照明片上的两个实条件 |
| [saddle-signed](author/saddle-signed.md) | 鞍形构造的复修正和单个赤道零点代价 |
| [saddle-mix](author/saddle-mix.md) | 连续合成后的紧源出射波与角平均阻碍 |
| [axis-filter](author/axis-filter.md) | 由复角延拓的变号次数估计同一数据的实现体数 |
| [roots-cylinder](author/roots-cylinder.md) | 曲面阵列的闭合限制 |
| [roots-lattice](author/roots-lattice.md) | 展开格与曲率方向的倒格矢 |
| [roots-sphere](author/roots-sphere.md) | 任意间距和阶次交叉下的球面阵列 |
| [segments](author/segments.md) | 多条连续线段给出的同一出射波 |
| [segments-all](author/segments-all.md) | 有限条紧线段和指数多项式密度 |
| [faces](author/faces.md) | 面状连续源的半转检验 |
| [rational](author/rational.md) | 有理角振幅及其有限面源实现 |
| [characters](author/characters.md) | 直线极因子与边频率例外 |
| [no-enclosure](author/no-enclosure.md) | 不预设中心被包围的有限实中心代数振幅阵列 |
| [holonomic](author/holonomic.md) | 有限微分秩辐射对真实零壁的代数限制 |

<a id="set-9"></a>
### 09 · 径向临界层、反向集中、局部放大

这组文件共享多段论证。最终径向定理改用 [D](review-tilt/manuscript.md) 的统一编号。

| 稿件 | 内容 |
|---|---|
| [radial-gap](author/radial-gap.md) | 实际出射压力给出的半波长以上径向间隙 |
| [pressure-radial-power](author/pressure-radial-power.md) | 半转搜索的线性体积代价 |
| [polar](author/polar.md) | 极区集中和径向定量排除 |
| [pressure-back](author/pressure-back.md) | 后极有界抛物尺度上的入射限制 |
| [pressure-back-escape](author/pressure-back-escape.md) | 室能量离开有限抛物尺度 |
| [pressure-back-all](author/pressure-back-all.md) | 室场逃离整个反比尺度球 |
| [pressure-back-log](author/pressure-back-log.md) | 后向体积和径向分离的对数增益 |
| [pressure-back-power](author/pressure-back-power.md) | 后极逃逸的幂次增益 |
| [pressure-back-support](author/pressure-back-support.md) | 后极附近支撑方向、角传递与两件材料 |
| [pressure-back-super](author/pressure-back-super.md) | 有效径向支撑与角分离 |
| [pressure-back-amplitude](author/pressure-back-amplitude.md) | 无外半径上界的真场增长 |
| [pressure-back-allradial](author/pressure-back-allradial.md) | 一般共中心径向对的局部场下界 |
| [aperture](author/aperture.md) | 半转横截匹配的半径指数禁区 |
| [spectrum-aperture](author/spectrum-aperture.md) | 一般径向图对的对数间距估计 |
| [roots-local-power](author/roots-local-power.md) | 不限半径的局部放大必要性 |
| [roots-stack](author/roots-stack.md) | 半转匹配的支撑点附近超多项式增长 |
| [roots-tilted-power](author/roots-tilted-power.md) | 倾斜支撑的局部场下界，整合稿后半部分来源 |
| [spectrum-amplification](author/spectrum-amplification.md) | 倾斜支撑附近径向平均与幅度选择限制 |
| [pressure-tilted-flux](author/pressure-tilted-flux.md) | 倾斜动量平衡、向上转换项与频率扇区 |
| [ordered-pressure](author/ordered-pressure.md) | 有序压力与倾斜支撑的首个尺度缺口 |
| [causal](author/causal.md) | 有序压力检验中方向符号的恢复 |
| [directed](author/directed.md) | 区分室内放大和共同外域增长 |
| [directed-tail](author/directed-tail.md) | 有向检验的泄漏与尾估计 |
| [directed-caps](author/directed-caps.md) | 共同外域见证与两种径向频率符号 |
| [directed-limit](author/directed-limit.md) | 原距离权下的共同场峰值和两类极限 |

<a id="set-10"></a>
### 10 · 作者侧反检验及适用域

下列文件记录计算交叉检查、潜在失败点、局部修补或反例模型，不构成额外原生送审。

| 稿件 | 内容 |
|---|---|
| [stress-aperture-geometry](author/stress-aperture-geometry.md) | 支撑窗口几何 |
| [stress-aperture-kernel](author/stress-aperture-kernel.md) | 局部压力提取与重复径向截层 |
| [stress-bare-cone](author/stress-bare-cone.md) | 不固定内核的角占用 |
| [stress-bare-rim](author/stress-bare-rim.md) | 无内球的四阶临界等号 |
| [stress-bend](author/stress-bend.md) | 横向支撑界 |
| [stress-caps-pressure](author/stress-caps-pressure.md) | 带符号压力与两个频率帽 |
| [stress-caps-sector](author/stress-caps-sector.md) | 保留频率及共同外域见证 |
| [stress-channel](author/stress-channel.md) | 交叉周期结构 |
| [stress-cost](author/stress-cost.md) | 赤道延拓的低频阻碍 |
| [stress-directed](author/stress-directed.md) | 有向压力估计 |
| [stress-edge](author/stress-edge.md) | 第二角方程的算术及范围 |
| [stress-finite-elim](author/stress-finite-elim.md) | 消半径和最高角阶 |
| [stress-finite-flow](author/stress-finite-flow.md) | 固定交点的角流 |
| [stress-fold](author/stress-fold.md) | 扭转并根检验 |
| [stress-global](author/stress-global.md) | 内包络构造与有限阶延拓 |
| [stress-guide](author/stress-guide.md) | 边角和来波识别精度 |
| [stress-holonomic-formal](author/stress-holonomic-formal.md) | 形式投影与前向计算 |
| [stress-holonomic-group](author/stress-holonomic-group.md) | 有限微分秩的群论环节 |
| [stress-inner-gap](author/stress-inner-gap.md) | 真实切球间隙 |
| [stress-jet](author/stress-jet.md) | 成对喷注控制 |
| [stress-limit-annuli](author/stress-limit-annuli.md) | 室内极大点的横向环带 |
| [stress-limit-center](author/stress-limit-center.md) | 移动极限中心 |
| [stress-limit](author/stress-limit.md) | 极限中的共同场与第一正弦层 |
| [stress-log-wave](author/stress-log-wave.md) | 横截边的虚对数时间 |
| [stress-odd-twist](author/stress-odd-twist.md) | 单奇总阶与扭转 |
| [stress-one-patch-spectrum](author/stress-one-patch-spectrum.md) | 单开片的谱检验 |
| [stress-parabolic](author/stress-parabolic.md) | 抛物局部构造 |
| [stress-phase](author/stress-phase.md) | 相位代价 |
| [stress-radial-gap](author/stress-radial-gap.md) | 径向压力间隙 |
| [stress-roots-grazing](author/stress-roots-grazing.md) | 掠射极限 |
| [stress-segments](author/stress-segments.md) | 连续线段计算 |
| [stress-tail-gap](author/stress-tail-gap.md) | 有向检验与局部场下界比较 |
| [stress-tail-kernel](author/stress-tail-kernel.md) | 有向核及材料内精确代入 |
| [stress-tail-pressure](author/stress-tail-pressure.md) | 有向估计的压力与尾部 |
| [stress-waist-physical](author/stress-waist-physical.md) | 双锥真实场与压力误差 |
| [stress-waist-rays](author/stress-waist-rays.md) | 收腰射线分离 |
| [stress-waist-spectrum](author/stress-waist-spectrum.md) | 收腰的谱阈值和等号排除 |
| [stress-wave](author/stress-wave.md) | 高频压力估计 |

## 计算、检索与研究记忆

严格复算、拟合原数组和探索输出的区别见[计算说明](computations.md)。下列检索结果按原输入保留，仅为查找线索，未作为审核回执或独立数学前提。

**原程序及命令**　[certify-ms.py](author/certify-ms.py) · [edge-identity.py](author/edge-identity.py) · [fit-inputs.txt](author/fit-inputs.txt) · [mfs.py](author/mfs.py) · [pressure-parabolic-check.py](author/pressure-parabolic-check.py) · [spectrum-global-phases.py](author/spectrum-global-phases.py) · [spectrum-load-confocal.py](author/spectrum-load-confocal.py) · [spectrum-load-rigidity.py](author/spectrum-load-rigidity.py) · [straight-jet.py](author/straight-jet.py) · [trial.py](author/trial.py) · [unify-local.py](author/unify-local.py)

**原数组**　[fit1.npz](author/fit1.npz) · [fitA.npz](author/fitA.npz) · [fitB.npz](author/fitB.npz) · [fitC.npz](author/fitC.npz) · [fitD.npz](author/fitD.npz) · [fitE.npz](author/fitE.npz) · [msA.npz](author/msA.npz) · [msB.npz](author/msB.npz) · [msC.npz](author/msC.npz) · [msD.npz](author/msD.npz) · [msE.npz](author/msE.npz) · [msF.npz](author/msF.npz) · [msG.npz](author/msG.npz)

**其他计算输出**　[certify-ms.txt](author/certify-ms.txt) · [edge-identity.txt](author/edge-identity.txt) · [edge-rerun.txt](author/edge-rerun.txt) · [fitA.txt](author/fitA.txt) · [fitB.txt](author/fitB.txt) · [fitC.txt](author/fitC.txt) · [fitD.txt](author/fitD.txt) · [fitE.txt](author/fitE.txt) · [msA.txt](author/msA.txt) · [msB.txt](author/msB.txt) · [msC.txt](author/msC.txt) · [msD.txt](author/msD.txt) · [msE.txt](author/msE.txt) · [msF.txt](author/msF.txt) · [msG.txt](author/msG.txt)

**检索返回**　[retrieval-A.json](author/retrieval-A.json) · [retrieval-B.json](author/retrieval-B.json) · [retrieval-BC.json](author/retrieval-BC.json) · [retrieval-BDini.json](author/retrieval-BDini.json) · [retrieval-bottleneck.json](author/retrieval-bottleneck.json) · [retrieval-C.json](author/retrieval-C.json) · [retrieval-Carleman.json](author/retrieval-Carleman.json) · [retrieval-Cbeam.json](author/retrieval-Cbeam.json) · [retrieval-Ccost.json](author/retrieval-Ccost.json) · [retrieval-channel.json](author/retrieval-channel.json) · [retrieval-Cray.json](author/retrieval-Cray.json) · [retrieval-Ctwist.json](author/retrieval-Ctwist.json) · [retrieval-edgean.json](author/retrieval-edgean.json) · [retrieval-Hopf.json](author/retrieval-Hopf.json) · [retrieval-innercorner.json](author/retrieval-innercorner.json) · [retrieval-innergap.json](author/retrieval-innergap.json) · [retrieval-jetcontrol.json](author/retrieval-jetcontrol.json) · [retrieval-L.json](author/retrieval-L.json) · [retrieval-Mguide.json](author/retrieval-Mguide.json) · [retrieval-mixed.json](author/retrieval-mixed.json) · [retrieval-neutral.json](author/retrieval-neutral.json) · [retrieval-oddcol.json](author/retrieval-oddcol.json) · [retrieval-phaseless.json](author/retrieval-phaseless.json) · [retrieval-pobs.json](author/retrieval-pobs.json) · [retrieval-retrogcd.json](author/retrieval-retrogcd.json) · [retrieval-slab.json](author/retrieval-slab.json) · [retrieval-sphcritical.json](author/retrieval-sphcritical.json) · [retrieval-T.json](author/retrieval-T.json) · [spectrum-retrieval-M.json](author/spectrum-retrieval-M.json)

### 原生账本

以下为非空原文件。早期计划、活动标签和中间结论按写入时间保留，最终状态见 [status](status.json)。ht 与 tilt 的 verification_reports 是同一回执的两处保存。

* **ht**　[big_decisions.jsonl](native/ht/big_decisions.jsonl) · [branch_states.jsonl](native/ht/branch_states.jsonl) · [counterexamples.jsonl](native/ht/counterexamples.jsonl) · [events.jsonl](native/ht/events.jsonl) · [failed_paths.jsonl](native/ht/failed_paths.jsonl) · [meta.json](native/ht/meta.json) · [proof_steps.jsonl](native/ht/proof_steps.jsonl) · [subgoals.jsonl](native/ht/subgoals.jsonl) · [verification_reports.jsonl](native/ht/verification_reports.jsonl)
* **pressure**　[big_decisions.jsonl](native/pressure/big_decisions.jsonl) · [branch_states.jsonl](native/pressure/branch_states.jsonl) · [counterexamples.jsonl](native/pressure/counterexamples.jsonl) · [events.jsonl](native/pressure/events.jsonl) · [failed_paths.jsonl](native/pressure/failed_paths.jsonl) · [immediate_conclusions.jsonl](native/pressure/immediate_conclusions.jsonl) · [meta.json](native/pressure/meta.json) · [proof_steps.jsonl](native/pressure/proof_steps.jsonl) · [statement.md](native/pressure/statement.md) · [subgoals.jsonl](native/pressure/subgoals.jsonl)
* **roots**　[branch_states.jsonl](native/roots/branch_states.jsonl) · [counterexamples.jsonl](native/roots/counterexamples.jsonl) · [events.jsonl](native/roots/events.jsonl) · [failed_paths.jsonl](native/roots/failed_paths.jsonl) · [immediate_conclusions.jsonl](native/roots/immediate_conclusions.jsonl) · [meta.json](native/roots/meta.json) · [proof_steps.jsonl](native/roots/proof_steps.jsonl) · [statement.md](native/roots/statement.md) · [subgoals.jsonl](native/roots/subgoals.jsonl)
* **spectrum**　[big_decisions.jsonl](native/spectrum/big_decisions.jsonl) · [branch_states.jsonl](native/spectrum/branch_states.jsonl) · [counterexamples.jsonl](native/spectrum/counterexamples.jsonl) · [events.jsonl](native/spectrum/events.jsonl) · [failed_paths.jsonl](native/spectrum/failed_paths.jsonl) · [immediate_conclusions.jsonl](native/spectrum/immediate_conclusions.jsonl) · [meta.json](native/spectrum/meta.json) · [proof_steps.jsonl](native/spectrum/proof_steps.jsonl) · [statement.md](native/spectrum/statement.md) · [subgoals.jsonl](native/spectrum/subgoals.jsonl) · [toy_examples.jsonl](native/spectrum/toy_examples.jsonl)
* **tilt**　[branch_states.jsonl](native/tilt/branch_states.jsonl) · [events.jsonl](native/tilt/events.jsonl) · [meta.json](native/tilt/meta.json) · [proof_steps.jsonl](native/tilt/proof_steps.jsonl) · [statement.md](native/tilt/statement.md) · [verification_reports.jsonl](native/tilt/verification_reports.jsonl)

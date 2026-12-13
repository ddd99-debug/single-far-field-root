# 椭圆屏、三维薄体与原题的剩余问题

2026 年 12 月 4 日香港时间再次逐项比对了远端 192 个分支头和本地 trees.git 镜像。192 项提交标识全部一致，main 为 dfe8aca4e31a26fcec01e2a7ee17e499f373e384。源码与审核定位使用包含 1,019 个可达提交、45,886 个文本对象的历史索引，以及单独保存的大型原始记录。

## 已有工作在何处起作用

- C142 的完整证明是 Git 对象 c466ae4eac3653b03fb737d5d8f8d77c54ec2354。它从实心椭球的光滑边界获得径向模估计，并用两族复直线把共同零曲面限制到共焦面。平面椭圆位于退化坐标层，C142 对光滑椭球的边界估计在这里不能直接使用。
- [圆盘与三维薄体](./flat-solids-over-circular-disk.md)对任意方向证明圆盘流体的非零集合连通。对轴向入射，它还排除了所有开零曲面。其 Mosco 收敛和薄层 Poincaré 论证可以复用。原生核验编号为 20261129T131654Z_c8331cc63314。
- [椭球的全部硬散射实现](./ellipsoid-hard-realizers-and-convex-stability-v2.md)已经证明，产生同一实心椭球单列远场的硬紧集必须包含整个椭球。原生核验编号为 20261129T144309Z_19cbe822eb46。在新证明中它排除了一个已经推得的整张共焦零壁。
- [一般零体积屏的频率结果](./arbitrary-hard-carriers-and-generic-thin-obstacle-uniqueness.md)允许任意紧硬支撑，并在有界频带内留下每个方向有限个可能的例外。新椭圆屏结论覆盖每个频率和方向。Blåsten、Päivärinta 与 Sadique 的论文在给定平面上识别一般光滑平面屏，其竞争者类别为该平面上的屏。[原文](https://arxiv.org/abs/2006.06546)
- 历史 M2 的有限歧义证明、[凸实现的交并](./whole-fiber-intersection-and-convex-lattice.md)、[单列数据的非零外域](./canonical-nonzero-exterior-singular-frontier-and-unrestricted-fiber.md)和[椭球列的有界延拓范数邻域](./ellipsoid-data-neighborhood-with-focal-test.md)均保留其已有结论。本轮定量估计使用完整候选壁的小残差、参数可定义性和由远场向外壁的传播。正则性论证中的候选光滑性需要单独检验。

## 对原问题直接有用的区别

[椭圆屏与薄体证明](./an-elliptical-dirichlet-screen-and-arbitrary-three-dimensional-solids-close-to-it.md)在退化层使用真实屏的单层势。角向偶模降到椭圆上的单值解析函数，径向通量在屏边缘的正则变量中仍不为零。由此得到实际模态的延拓增长估计，能够调用 C142 的复直线结论。在正厚度的三维定理中，只有已知参考体须靠近并在投影上覆盖指定椭圆，竞争体始终可以是任何原题允许的光滑体。

[数据范数检验](./quantitative-one-column-uniqueness-near-an-elliptical-screen-without-a-realizer-prior.md)考察远场差能否从一个已知薄测试椭球向外辐射，以及相应边界迹的大小。若差在远场为 \(\epsilon\)，两个不同原题实现要求延拓迹的对数至少按 \(\log(1/\epsilon)/\log\log(1/\epsilon)\) 的一个正常数倍增长。该估计使用椭圆屏的零曲面定理。有限的远场误差独自不能给出该延拓迹的上界。

[外壁最近点](./nearest-points-of-enclosing-physical-zero-walls-contact-curvature-and-quadratic-jets.md)固定真实内障碍物并考察任意外包围体。[两相位的正则性](./two-real-helmholtz-phases-on-a-c1-wall-isolated-singularities-and-a-fourth-order-test.md)说明，已知只有 \(C^1\) 的真实零壁若有非解析点，两个二阶导数列必须同时消失，且两相位的某个实线性组合四阶导数列也消失。未发现这类点并不能证明存在外壁。

## 当前不能越过的两步

一般平面屏的孤立例外频率仍可能导致新的零曲面。把任意较小屏包进椭圆，不能继承上述模态估计。若实总场和虚总场在较大椭圆整个相对内部的平面迹都解析，而在真正屏的开内部都为零，解析延拓就会让整张较大椭圆的两相位都为零。屏的真实边缘正是此种延拓必须处理的地方。改变坐标也不会使一般屏的单层逆与椭圆角算子对易。

严格嵌套的原题反例须有同一个真实单位平面波总场，在两张彼此分离的完整光滑闭边界上同时为零。已知混合入射的精确双壁仍含非零附加入射；原题并无条件迫使任意一张壁接近某个薄屏或具备椭球分离结构。相交障碍物还允许共同外域有隐藏的有界分支，真实物理解可能在那里不同。[最近一次对原始双壁条件的历史核对](./history-crosschecks-and-the-remaining-two-wall-question-20261204.md)

原生生成稿的命题 139 给出了一个对准内部点的单层源相位下界，命题 140 研究光滑弯曲截面边缘的横向高阶模。这些命题的输入分别是实际层密度和一个切面上实际的两种 Cauchy 迹；从单次切面上的高模不能推断在另一切面上沿固定直管无侧向强迫地传播。原题保持 OPEN / NOT_LEAN_FORMALIZED，各项独立书面核验以本轮带哈希绑定的清单为准。


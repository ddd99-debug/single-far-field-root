# sub2 U1 — 实际解析人工曲线与原 cover 的精确接口审读

读 PROBLEM.md、expert_guidance/GUIDANCE.md。当前六研究份额3C+3U，本席U。你刚完成 full_closed_source_cancellation_audit.md，main已全文读完，原生wrapper自然结束。保持同一Goal/模型/账号，不新增actor、不占gate。

## 图景与具体问题

原M使用同一实际源q、完整源壁、原S/pi/mu以及两条物理行；native62d3bf00a06845a8与45afb76ace565c1e的入口和零奇异损失已付，原半矩与Mixed源不相容仍未付。你的完整审读确认固定阶全壁Bessel转移/碰撞端项相消，绝对包络的主秩落入误差，继续添固定阶没有消费者。

本次只审一个不同机制：实际散射场在真实外域内解析，因此可在完全位于外域的解析人工包围曲线上使用真实Cauchy数据和完整单层+双层Green表示。能否通过这种重表示获得合法的复源延拓/相对渐近输入，并仍控制原S、原到达sheet、原源壁Mixed面和原mu？不是把新曲线的cover或harmonic measure替换原来的对象。

先读 one_coordinate_actual_source_end_audit.md，尤其§实际源类与解析延拓：那里已经明确人工曲线可用，尚未支付全局复源奇点。不得把这条观察重新算作发现。读 source_curve_end_geometry_audit.md、full_closed_source_cancellation_audit.md及native62/45的完整陈述；按需要定位历史R002/R005的精确源表示。

请提供一份接口/文献审读而非代工证明：
1. 区分原源壁内外侧、人工曲线内外侧和同一物理解的可延拓范围；原公共零曲线哪些真实芽处于共同Green表示域，后续哪些路径会跨人工源割？
2. 查已有实际全单/双层变形的精确连续性/跳跃公式，特别源壁碰撞与完整deck周期如何运输。若人工曲线无法包围原有限坐标端又不改变分支，定位不可越过的一步，不把分支差当零。
3. 在确实可运输的域，哪些一手解析微局部/陡降结果能给两行相对而非绝对渐近？只列实际可核查假设，原C∞壁不自动解析。找不到非零系数也明确说明。
4. 原消费者必须是同一S上的端区排除或原mu可积估计；不得以新的局部盘/曲线测度结案。最多提出一个真正改变旧缺口的工人探针，允许零个。

## 历史与兄弟边界

完整有原审查的R002/R005/R008/R013继续高可信；read planar_positive_history_coverage.md相关条目，不整库重证。R002已付整分裂场与非零角类，不能从同数据差的零总系数制造入射原子。C093—C095的局部输入逆/同plane真实远材料/联合闭合表明局部源可被全边界补偿，必须保留全部源。二维不导入三维结论。

C1=max实际源根、C2=max3连通反射器、C3=max4局部SECTION；不接管他们的构造。U2将做全路线新机制审计，U3做退化角点正则性文献；本席仅此人工曲线与原cover接口。

## 交付与边界

写 literature/notes/actual_analytic_contour_original_cover_audit.md，完整来源/读取账本、正面机制、首未付箭头和是否降低难度。所有新推理ADVICE，不是fact，不提交。不改main记录、不读worker私有memory/其他项目、不外发。数学计算本轮不安排，必要计算建议交main由工人pharos compute DEFAULT执行，脚本/输出仅computation。自然交接，勿自行派后继。

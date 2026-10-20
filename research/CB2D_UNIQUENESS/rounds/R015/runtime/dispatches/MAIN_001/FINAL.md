**CHECKPOINT（D级作者结果）**。已完成两项实际计算，本阶段不结束 R015。

对原单位平面波，将半径 \(2/k\) 的圆盘平移 \(d/(256k)\)，完整远场残差满足
\[
J(0)-J(1/256)>0.14461,\qquad
\eta+\beta=\frac{29971}{30000}<1.
\]
全部源尾项、非线性余项和正壁间距均已计入。但整个固定形状平移族仍有 \(J>2.56893\) 的下界，故不是近根或反例。一般唯一性与反例构造均未完成。

已保存完整推导及证据：

- [PERSONAL_DERIVATION_001.md](results/R015_MAIN/PERSONAL_DERIVATION_001.md)
- [RESULT_001.md](results/R015_MAIN/RESULT_001.md)
- [STATE_DELTA_001.md](results/R015_MAIN/STATE_DELTA_001.md)
- [DEPENDENCY_GRAPH_001.json](results/R015_MAIN/DEPENDENCY_GRAPH_001.json)
- [READ_LEDGER_001.json](results/R015_MAIN/READ_LEDGER_001.json)
- [CHECKSUMS_001.json](results/R015_MAIN/CHECKSUMS_001.json)

第一未证箭头：非刚性真实源变化能否克服强度下界，同时保持同一范数的非线性控制及正分离。下一合流将检验具体四极法向响应；不继续纯平移迭代。
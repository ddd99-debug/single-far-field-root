# 独立检查结果

Terminal verdict: CHECKPOINT.

候选下界成立；完整证明已给出，尚未提交 fresh verifier：

    任意有两实独立 H^1_0 本征函数、共同本征值 k^2 的有界开集：
        |Q| >= 8 pi^4/(3 k^3).

    原 Lemma 2 定义的每个非空 filled mismatch 连通分量：
        |Q| > 8 pi^4/(3 k^3).

一般不连通谱问题的非严格下界在双等球上取等。原物理 Q
连通且开，结合 Faber–Krahn 的零测集等号刻画可排除等号；
PROOF.md 第 5 节给出完整论证，没有把不规则 Q 或结点边界
当作 Lipschitz，也没有假定结点分量有限。

主要检查结果：

- 零均值实线性组合必定非零，并有非零正负部；两部各有
  Rayleigh quotient k^2。
- H^1_0 正支集限制可直接用 min、正部和紧支截断证明；
  零支集无需预先假定零测度。
- 任意开集上的锐不等式可从光滑内部逼近得到。
- native Lemmas 1–2 的全类和 filled 定义保持原样；未发现
  实质错误。两独立实函数必须来自 Lemma 1，不能仅凭
  “有一个复本征函数”声称重数二。
- 作者公开书相关完整证明和等号范围已实际读完；没有以
  搜索摘要或旧 PASS 替代。

精确读取、来源边界和真实检索失败记录见 SOURCES_AND_SCOPE.md；
实际原字节绑定见 INPUT_BINDING.json。

该结论是经典锐谱不等式在原 filled mismatch 上的适用性加强，
不是原单平面波唯一性终点，也不是物理 counterpair。
第一未闭合箭头仍是：这些必要约束能否排除所有不同的同远场
原类别障碍对。Original UNRESOLVED；backend UNVERIFIED；无新 Lean。

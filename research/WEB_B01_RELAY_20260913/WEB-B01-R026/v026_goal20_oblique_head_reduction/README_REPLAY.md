# 第13轮复算

## 主提升界：独立的精确有理算术重放

从本版本目录运行：

```sh
python code/replay_lift_core.py --out replay_core
```

只使用Python标准库与 `inputs/LIFT_INPUT.json`。该输入保存父证书的原a、d0整数端点、相位常数及其来源哈希。
输出精确分数运算结果的向外十进制区间，并明确它们是保守上界的包围，不是真实算子范数的双侧区间。
这项重放检验第2节全部提升/逆/剪切不等式，不重新核验产生父PDE界的整个历史链。

## 全部新计算：提升、完整物理幅度行、内端连续投影误差

```sh
python code/certify_oblique_head.py --out replay_full
python code/verify_lift_algebra.py --out replay_algebra
```

完整接受程序先核验 `INPUT_FILES.json` 指定的六个原件。
其中 `head128_geometry_outgoing.txt` 和 `head128_source_outgoing.txt` 含第12轮原始全部有限出射列。
程序没有重新生成它们；所有十进制系数按准确有理数解释，不能相信其生成时的浮点残差。
新的完整aliasing界只使用这些整函数/有限场的解析主控，不把节点采样最大值当作上界。
`interval_helpers_original.py`按原字节导入；其旧main、求根、预测器均不执行。

`oblique_head_certificate.json`保留所有128项物理幅度系数、192个混叠因子、每个保留列的完整解析主控、
13项严格门及所有作用域标记，不只保存一个汇总常数。

## 输入恢复

本ZIP中已经包含本轮所有直接输入，因此不需要重新运行前12轮。
`archives/WEB_B01_GOAL20_ROUND12_MATCHED_HEAD_ASSEMBLY.zip`逐字节保留，SHA256为
`86f601421f7715363e5cea8db509f37e18d1e64d3c263a2425bd200558ef585f`。
父包中的源系数、几何列和证书来自同一版本，禁止混用其他同号稿。

## 数学/数值接受边界

主提升界对应真实算子定义端点，范数是同相位H²；别把它改成物理两墙导数逆界。
aliasing对应原有限生成中心上的准确连续函数及准确节点DFT之差；没有覆盖quadmath函数评价或矩阵舍入。
该中心的1.1解析环域不被赋给实际端点的未知无限尾。
三项原源、幅度、全部高反馈和完整出射性均保留。
没有通过当前完整Schur、全部c_fin或非线性零点接受门。

## 重放与发布范围

run1/run2是两个不同输出目录。3份最终JSON及3份stdout逐字节相同，见REPLAY.json。
有理代数程序只做有限回归测试；一般Schur恒等式与全频提升证明在RESULT。
这些是同作者检查，不是独立审查。

远端选择发布的范围见PUBLICATION_SCOPE.json。若大系数输入及完整aliasing原始证书仍未上传，
只有自含核心重放可直接从远端执行；全套重放应使用本研究回复中的完整ZIP。
不要把core摘要替代全套证据，也不要称远端已补齐第7至12轮旧链。

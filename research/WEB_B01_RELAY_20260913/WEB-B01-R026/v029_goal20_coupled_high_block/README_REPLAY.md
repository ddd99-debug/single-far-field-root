# 第16轮完整复算

在本版本目录执行以下命令。只需Python 3标准库，不调用旧PDE生成器、RH或旧求根程序。
输出目录必须不存在，防止旧结果被误作新运行。

```sh
python code/verify_parent_extract.py --out replay/provenance
python code/certify_coupled_high.py --out replay/certificate
python code/verify_identities.py --out replay/identities
```

主要接受入口是 `coupled_high_certificate.json`。它包围两组完整Hilbert高分量，
不是两个模式的有限方阵。具体空间、行归一化、完整低行边界见RESULT §5–8。

BOUND_INPUTS是原父证书整数端点的原样选取；三个完整父JSON保存在inputs/parents。
父包数学证明按原作者候选前件使用，逐项SHA和提取比较不等于重新审查父PDE。

本次真正重放：上述三个程序分别在run1、run2执行；三个JSON和对应stdout逐字节相同。
没有数值执行无限算子Neumann级数的所有项；精确高逆由RESULT (7.3)及(7.4)定义。
没有物理零点、原约化几何高块的截点证书或完整Schur逆。

完整恢复ZIP还携带父第15轮ZIP，可恢复较早完整证明、代码与raw。
远端发布若只包含新核心和选取端点而未包含父大数组，必须保持PARTIAL_EVIDENCE；
不能把核心可重放称为整个历史PDE链已在远端重放就绪。

## 远端自含核心

```sh
python code/replay_core.py --out replay/core
```

CORE_INPUTS.json含全部当前定量计算需要的向外有理标量输入，code/replay_core.py逐项计算完整两行、
奇部误差、主控矩阵及逆级数尾。其原始输出为run1/core/core_full_bounds.json。
这是全部新高块界的自含重放，不是父PDE数据生成/全历史审查；父完整JSON及其提取校验在恢复ZIP中。

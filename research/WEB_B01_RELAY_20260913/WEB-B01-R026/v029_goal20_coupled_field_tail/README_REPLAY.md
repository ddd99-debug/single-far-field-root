# 第16轮复算

本目录独立包含新验算需要的三份数值/算术输入及五份证明原件。只重放本轮新增接受门，无需重跑
前十五轮求解器。完整旧PDE来源仍按随包前件的作者候选状态使用；本轮不是全历史独立审计。

在此版本目录执行：

```sh
python code/certify_coupled_tail.py --out replay/certificate
python code/verify_identities.py --out replay/identities
```

第一个程序先核对 INPUT_FILES.json 的全部SHA-256，再导入原共同分母2^512区间助手。
它验证填充域径向单位、两通道四块完整误差和耦合高逆，不运行旧main、配点或求根。
`decimal_preview`只供显示；接受使用`lo_integer`、`hi_integer`和`binary_scale`。

`coupled_field_high_certificate.json`包含全部新输入读取身份、实虚出射尾、四块主部/余项、
权范数、完整Neumann尾及每个严格门。`identity_checks.json`只验证有限有理代数，不是PDE证明。
run1、run2实际重放范围及文件哈希在 REPLAY.json。

完整新包原字节携带第15轮检查点，因此其递归旧依赖仍可恢复。仅为复算本轮标量接受量，
不需要解开该父包。需要核查旧PDE链时应读取准确原件及其源码/raw，不只读取本轮提取字段。

结果不是完整DF逆，不是Schur相容证书，也不是新F=0。当前原物理端点仍外迹非零。

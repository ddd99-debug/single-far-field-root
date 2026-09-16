# 第15轮复算

本目录是 v028_goal20_quantitative_trace_tails；依赖仅是本目录 inputs/ 与 sources/ 中 INPUT_FILES.json
锁定的原字节，接受代码使用 Python 标准库。无需安装运行时、GitHub令牌或本地RH，不运行旧求解器。

在本目录执行（输出目录必须尚不存在）：

```sh
python code/certify_trace_tails.py --out replay/final > replay-final.stdout
python code/verify_identities.py --out replay/identities > replay-identities.stdout
```

将 trace_tail_certificate.json 与 run1/final 的同名文件比较，将 identity_checks.json 与
run1/identities 比较；本轮 run2 已真实重算，两个JSON及两个stdout逐字节一致，见 REPLAY.json。
脚本在导入旧算术助手前核验全部直接输入SHA256。它不会调用助手的 main/run。

## 数学范围

接受的是两个实际、同相位、p=0的纯出射迹高块，不是实两墙几何高块。
N=65536用于计算65537个正标量主控系数，没有生成65536维PDE矩阵。整个j>N及全部径向
偶/奇幂尾都有显式控制。微小正上界不会被下溢成精确零。
JSON的decimal_preview仅供显示，整数端点/2^512是权威数值。

run1/final/trace_tail_certificate.json含每个几何门、两套主/全高逆、65537项的1024项分块和及所有尾；
所有单项可由源码和锁定输入精确重算，无未提供的矩阵、场拟合或采样数据。
ACCEPTANCE.json摘录完整接受字段，但不能代替RESULT和原始代码。

有限有理检查不承担一般全阶证明；一般算子范数证明在RESULT §2–5。
本轮没有认证形状K_full的有效高尾、完整Schur、全DF逆或任何新F=0。

## 父证据

完整第14轮ZIP以原字节携带于外层检查点 archives/，其自身递归保留必要旧证据。
本轮已核验父ZIP SHA256、CRC及39项内容清单，见PARENT_ARCHIVE_VERIFICATION.json。
这不是宣称重新独立审查前14轮或重新运行其求解器。

development/中的双精度探索和131072粗界是实际开发记录；正式接受仅指run1/final、run2/final。

# 第12轮完整恢复与复算

## 接受范围先分清

本包提供同相位131维有限头候选的全部数值数据和**准确有理数组**的逆检查。该检查不认证真实端点上的PDE矩阵、连续Fourier投影误差、完整J_-识别、内Dirichlet漏尾或无限维Schur补。任何一次成功退出都不能解释为F=0、完整当前DF可逆或终端完成。

进入本版本目录后，下面各out路径必须原先不存在。新代码不调用旧root、旧预测器、旧二阶主程序、RH或其他代理。

## 1. 校验冻结字节

```bash
sha256sum -c CHECKSUMS.sha256
```

`INPUT_FILES.json`还固定直接输入原件；`prepare_input.py`和`check_input_gap.py`运行时先核验它。

## 2. 重放纯标准库接受检查

```bash
python code/check_finite_rational.py --prefix run1/binary128/head128 --out replay/finite128
python code/check_finite_rational.py --prefix run1/binary64_control/head128 --out replay/finite64
python code/check_input_gap.py --out replay/input_gap
python code/verify_transport_identities.py --out replay/algebra
```

有限数组检查先把保存的十进制数转为准确有理数，再作整数矩阵乘法；输出全行残差分子、左右缺陷范数、有限逆界、有限线性解包围及明确的false物理验收状态。64位对照的左门失败但右门通过，不可误说其有理矩阵奇异。

输入差证书只有几何/源中心之差，不是Jacobian误差。112项恒等式检查也不是PDE独立审查。

## 3. 从原件重新生成数值输入

```bash
mkdir -p replay
python code/prepare_input.py --out replay/generator_input.txt
cmp inputs/generator_input.txt replay/generator_input.txt
```

输出采用已有有理中心并作100位十进制转写。原真实端点仍是无限算子定义，不能将这些中心当成精确几何。

## 4. 重算全部同相位有限头候选

本轮实际使用当前环境已安装的GCC及libquadmath。这里不安装运行时；在拥有相同工具的环境编译。

```bash
g++ -O2 -std=c++17 code/assemble_matched_head.cpp -lquadmath -o replay/assemble128
mkdir -p replay/assembly128
replay/assemble128 inputs/generator_input.txt 128 192 1024 replay/assembly128/head128 > replay/assembly128/generator.stdout

g++ -O2 -std=c++17 -DUSE_BINARY64 code/assemble_matched_head.cpp -lquadmath -o replay/assemble64
mkdir -p replay/assembly64
replay/assemble64 inputs/generator_input.txt 128 192 1024 replay/assembly64/head128 > replay/assembly64/generator.stdout
```

参数依次为输入、几何头N、出射长度M、Fourier网格Q、输出前缀。正式配置N=128,M=192,Q=1024。所有几何头列、三个原源列、正相位1..130和物理Legendre36幅度共同装配。输出包括矩阵/逆/右端/步、内矩阵、输入相位坐标矩阵、全部有限源及几何出射系数、两端轮廓诊断。

编译选项不同可能改变浮点候选字节；允许产生另一个有理数组，但不能将其与本包原整数证书混用。正确做法是对新输出再运行`check_finite_rational.py`，其物理误差义务仍未消失。

run1两个原始C++文件在development中。run1的64位meta继承了错误的BINARY128文字标签，实际代码使用double；run2便携代码改为中性标签。数值数组及stdout逐字节重放，两个meta只首行不同。完整范围见REPLAY.json。

## 5. 原件、旧链及发布

恢复包同时携带第11轮ZIP原字节，其中递归保留前轮材料。本轮新程序使用的必要输入已经独立保存在inputs中，无须执行旧求解器。开发失败/探索记录在development，只供定位，不作接受证据。未单独写盘的编译器日志没有补造。

GitHub本轮NOT_PUBLISHED；完整本地恢复不等于远端可重放。实际读到的HEAD/LATEST见publication。独立审查未运行；全部F与c_fin仍待真实非线性闭合。

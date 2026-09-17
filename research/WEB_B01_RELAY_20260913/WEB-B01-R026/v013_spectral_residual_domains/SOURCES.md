# Sources and exact scope — R026/v013

S1. sources/R026_v012_FACTORIAL_original.md：本会话附件 v012_factorial_tail_closure 的完整原字节。
使用§2完整K、§3真实Hankel相位、§4无权尾唯一性、§5权空间方法。其一般非线性闭合未被声称。
S2. sources/R002_SOURCE_original.md：原R002/v001完整正文，git blob dbe9b032e0bba3ca2eb73c6a8e9ea00abfb710ea。
使用冻结源、0<a<1<b、辅助双球全零及受限谱二重；不重做谱计算。
S3. sources/R026_v011_MODAL_original.md：附件v011完整原字节。仅使用全部P3系数、全外迹形状导数和实际强参数控制。
S4. sources/R026_v004_SPECTRAL_original.md：git blob 01e0015db71a3dc7a382fae8b1f888ca6f2c90a6。
只使用§2公共域Riesz构造、§3 Green恒等式及§4 Hadamard公式。其非零平面源主定理不直接用于z=0；
本稿§2独立核实辅助参考谱基的实际独立性和三项校正。没有把谱Gram作为物理零验收。

远端并发依赖：v012_stable_tail_reconstruction/RESULT.md，输入SHA 29175edf4944ab697b12460ba641f2314c290188，
blob bd6a6666e3cf678fa3228bb8ada100001a1ff800。已读，未重新计数其重叠结论。
此核心不声称另含该远端原文副本；它在固定SHA仍可读取。附件S1与远端稿不交叉运行代码。

E1. NIST DLMF 10.52.1–2，整数球函数在r=0的主项：
https://dlmf.nist.gov/10.52
E2. NIST DLMF 10.53.1，完整j_n幂级数及0<a<1时j3(a)>0：
https://dlmf.nist.gov/10.53
本次通过web读取E1，并核对E2。仅使用公式，不将外部文献视为本稿谱族或尾逆的证明。

全部旧研究来源保持作者候选状态。未核查全球优先权；无本地RH、独立验证器或新数值PDE运行。

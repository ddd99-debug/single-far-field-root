# 来源及实际使用范围

- sources/v028_RESULT_original.md：第15轮完整未投影迹余项证明及相应全部raw。
  本轮使用其全正负频推导，不把仅正投影的范数上界直接升格为未投影界。
- sources/v024_RESULT_original.md 及 inputs/same_phase_certificate_original.json：同一真实端点的
  完整内外径向数据、相位圈、d和Hc单位、移动输出及其准确物理公式。
- sources/R025_JORDAN_RESULT_original.md：几何预定义Hardy目标及完整出射迹同构。
  全内迹逆的存在用于等价证明；本轮高块数值门不调用一个未认证的全内迹逆范数。
- sources/v027_RESULT_original.md：原h-only高块最终可逆性的准确范围，未将本轮混合截点
  冒称为它的原坐标截点。
- NIST DLMF §10.49：https://dlmf.nist.gov/10.49 。实际在线核对有限球Hankel公式和正平方和
  的规范。新接受量使用第15轮已展开的完整偶/奇界；没有以网页摘要代替该证明。
- NIST DLMF §14.7：https://dlmf.nist.gov/14.7 。作为Legendre规范入口；本轮仅用准确
  P3=(5mu^3-3mu)/2及其Laurent式，所有用到的导数与系数在正文/代码中明确。

所有输入文件字节在 INPUT_FILES.json 固定。新定理、两通道等价、完整块误差和收敛逆证明
是本次作者推导；不是上述网页的现成结论，也没有独立代理审查。

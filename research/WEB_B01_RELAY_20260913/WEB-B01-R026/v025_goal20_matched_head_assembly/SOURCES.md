# 准确来源及其作用域

## 直接原件

[S1] `sources/v024_RESULT_original.md` 与 `sources/v024_HANDOFF_original.md`：上一轮原字节全文，本轮用其合法同相位域、实际场身份、完整导数、主符号与Fredholm实现。原作者候选状态保留，未作独立审查。输入SHA在INPUT_FILES.json中。

[S2] `inputs/reconstruction_refined_original.json`：原第8轮 `v021_goal20_joint_material_step` 的 `reconstruction_refined` 对同一算子定义Delta1的精细包围。包内来源可能有恢复根前缀，内容SHA=c2586961aaa1c40d3048fbd986e1051af86ca61d4cf20dc131be241b6efb2421。本轮只重算端点与已有中心之差，不重算旧步。

[S3] `inputs/joint_fields_original.json`、`candidate_M256_original.json`、`constants_original.json`：原已保存近似中心、原M256及准确辅助常数包围；不会因作为生成输入而成为新精确物理解。原z坐标的10^17缩放在prepare_input.py中显式恢复。

[S4] `inputs/interval_helpers_original.py`：按原字节保留的512位整数向外算术助手，仅供输入差包围。导入不执行原main。输入验证先于导入。

完整父归档 `WEB_B01_GOAL20_ROUND11_SAME_PHASE_FREDHOLM.zip` 逐字节携带，SHA256=31c53650974439493f2576e6393d5fdb4f23b310a506b6c193f315981cd9d055。其50文件CRC及49项清单在本轮读取前验证。本轮新增接受程序无需重跑父归档中的旧求解器。

## 一手公开规范

[EXT1] NIST Digital Library of Mathematical Functions, §10.49(i), equation10.49.6（球Hankel完整有限式），以及§10.51(i)（完整递推/导数）。本轮实际读取：https://dlmf.nist.gov/10.49 和 https://dlmf.nist.gov/10.51 。这些只支持RESULT §4的球函数规范和准确代数变形，不支持本次浮点矩阵已经接近真实DF的结论。

其余相位微分、有限迹输运及有理矩阵逆接受为本轮展开的推导；有限代数检查不替代一般证明。没有引入新独立审查或控制源。

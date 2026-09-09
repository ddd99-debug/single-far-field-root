# Continuation 009 — complete verification index

Original Goal ACTIVE / UNRESOLVED. Only the exact submitted scope is certified. M55v1 is preserved history; M55v2 is the accepted clarified scope.

| Submission | Native run / session | Request SHA256 | Final native JSON SHA256 | Completion |
|---|---|---|---|---|
| [M50](verification/M50_actual_ray_and_distribution_Herglotz_obstruction/NATIVE_RUN_BINDING.json) | 20260908T235243Z_4008c11eb22a / 01a08370-3593-7910-9e13-737127e34a0d | bffd8853ad7006021bf5f33daa469eaed552d11464fe811b48b5ee1963bb6a53 | b77dd04e44448486ae6f4f09ec0cde4b8b0d1806ffc86abcc11ab69b77a1bb88 | correct, 0/0; HTTP native completion |
| [M51](verification/M51_distribution_jets_and_local_Herglotz_escape/NATIVE_RUN_BINDING.json) | 20260908T235125Z_4fa7530484c6 / 01a0836f-05ef-7cd1-b12e-4737b831eeaa | 85512735dfc28a91987b62ef8770f9761868a73a16cf1218a44768b9b7837ff1 | 2289c05fb4a44cef3040f9b496c395c4f83201a535fc7233a32418c9909fccb4 | correct, 0/0; HTTP native completion |
| [M52](verification/M52_strict_nodal_volume_and_three_dimension_count/NATIVE_RUN_BINDING.json) | 20260909T000634Z_4972252e1132 / 01a0837c-e24f-7240-aaa7-6c5e459447f3 | 74af7bb5f1501bcc112ae040a14c417348baa7cec65300c905ddbb3643f78900 | 92f132eaa224085f6b813c1fc129d56f320dac9df555c73357d391ed36a97cf1 | correct, 0/0; HTTP native completion |
| [M53](verification/M53_analytic_Herglotz_jet_escape/NATIVE_RUN_BINDING.json) | 20260909T000405Z_5cb243a43a91 / 01a0837a-a0cd-71f0-90cd-31b8216e17c1 | 77e9dbe5054b262624618659683e409d4a2934b3f17b1befd0a69da78bca20ac | 46504b8ee949da31af7c287e67b061861a1819d6a5687189a130e57fed2bf4c3 | correct, 0/0; HTTP native completion |
| [M54](verification/M54_actual_curvature_and_entire_countertests/NATIVE_RUN_BINDING.json) | 20260909T001930Z_7cfee0c8559e / 01a08388-b9bc-7353-856d-c7fe9a76ac6d | ed8597765e404c1756de02e841683869a57450856a85a423752d58f2a6ca3172 | a9ca2dc9cce3d9b84114fc09440822702de71e6b9a63110980519b383480415d | correct, 0/0; same-audit CLI resume |
| [M55 首版](verification/M55_single_flat_family_spectral_repair_and_global_Cauchy_interface/NATIVE_RUN_BINDING.json) | 20260909T013313Z_053c51489375 / 01a083cc-3b1f-70e2-b779-fb176b2ca3f5 | ed23a38ddf1ebf698b5e28d6d37ece78f140dcb82d7d490336dbb2e6c02cd0a5 | 30001f3384982fbf6798386cfcdcac16baa8dfb2273d1a90f2917385bd3b1bc3 | correct, 0/0; HTTP native completion |
| [M55v2](verification/M55v2_full_flat_family_and_explicit_Cauchy_geometry/NATIVE_RUN_BINDING.json) | 20260909T014255Z_a1b8a6a0cef8 / 01a083d5-183b-7931-a123-64dbe1048210 | 1bb81c734d43b89b7720baab34f1c867a69e9c2cc3452de32dde729ec7b8e33a | 143c9ac13fd446f640a0ae1da6d4edb8dc22e085725ff3745fd04c362f5f61f9 | correct, 0/0; HTTP native completion |
| [M56](verification/M56_analytic_annular_realization_of_actual_tangent/NATIVE_RUN_BINDING.json) | 20260909T002735Z_cc09b51f4648 / 01a08390-23a2-7652-8826-7220ece22610 | fefec54873b13ade370b61ed1f931fb27d3e64af8f590e576cbf083389833e6a | 4d72ba00e10c7c5f4a95c30a2a013f41bf17894d17d716fb8c65568d13ba4a80 | correct, 0/0; same-audit CLI resume |
| [M57](verification/M57_full_linear_range_and_flat_correction_countertests/NATIVE_RUN_BINDING.json) | 20260909T013709Z_d8872ccb9a18 / 01a083cf-d530-7c32-964e-09fe94a060f0 | 9c82e036f0a506a039589c992617ac66e5ca9f652a965043cc29080342afe278 | e4c058be8d83d9e0214c60ff7240c96a4ec94cf893ddacc11f97ef3b9c72ad55 | correct, 0/0; HTTP native completion |

For each directory, statement.md/proof.md/request.json are exact submitted inputs; NATIVE_PROMPT.md binds the service prompt. response.raw.json is a real HTTP response when present. resumed_result.raw.json is explicitly a native-file result from the same-session official CLI recovery, not HTTP. All original TRANSPORT failures remain.

M53 historical native CHECKSUMS includes a streaming log hash; use its explicit receipt exception and terminal NATIVE_RUN_BINDING. Native third-pass quota exit and later controller assembly are in runtime/QUOTA_INTERRUPTION_AND_RESUMPTION.json and runtime/CONTROLLER_POST_INTERRUPT_ASSEMBLY.json. No original-goal or Lean verdict is claimed.

| 完整提交 | 数学内容 | 接受边界 |
|---|---|---|
| [M50](verification/M50_actual_ray_and_distribution_Herglotz_obstruction/statement.md) | 实际物理虚轴双鞍点下界；辅助两球基点的分布 Herglotz 二阶曲率障碍 | 明确子序列下界，非每个大参数；允许全部实一阶速度；非原始平面唯一性 |
| [M51](verification/M51_distribution_jets_and_local_Herglotz_escape/statement.md) | 温和 Helmholtz 场的实球分布表示；逐参数 Herglotz 的光滑曲线可有非 Herglotz 二阶 jet | 局部场拓扑和强密度拓扑不同；实际 M47 应用为 O(ε³) |
| [M52](verification/M52_strict_nodal_volume_and_three_dimension_count/statement.md) | 原物理类别的严格实节点域体积下界及三维计数 3N≤M | 每个实节点域体积 >4π⁴/(3k³)；非任意同数据族有限或唯一 |
| [M53](verification/M53_analytic_Herglotz_jet_escape/statement.md) | 参数条带与 C³ 上联合全纯的逐参数 Herglotz 曲线，保持二阶 jet 和入射 endpoint | I(1)=p 不提供图面 endpoint；真实匹配仅小参数 O(ε³) |
| [M54](verification/M54_actual_curvature_and_entire_countertests/statement.md) | 实际 M47 v2 非 Herglotz、非温和、无全局多项式界；全参数整曲线与逃逸源反检验 | 两类显式反检验不证明实际递归发散；同一 fresh 会话恢复完成 |
| [M55 首版](verification/M55_single_flat_family_spectral_repair_and_global_Cauchy_interface/statement.md) | 完整单条平坦族、谱修复和 Cauchy 接口的首版 | native correct 原样保留；作者发现空壳层范围问题，以 M55v2 为接受版本 |
| [M55v2](verification/M55v2_full_flat_family_and_explicit_Cauchy_geometry/statement.md) | 同一实际 C∞ 全阶平坦族；保留全 jet 的精确壳层修复；显式非空几何的全局 Cauchy 等价 | 保留原问题空障碍物并单独证明；特定修复场的全局实现与原平面条件未证 |
| [M56](verification/M56_analytic_annular_realization_of_actual_tangent/statement.md) | 精确匹配 canonical Eulerian 一阶切向的解析双零边界壳层族 | 仅一阶固定；无整个空间入射＋出射实现；同一 fresh 会话恢复完成 |
| [M57](verification/M57_full_linear_range_and_flat_correction_countertests/statement.md) | 指定 +1 相位负载族的线性值域 iff（允许全部实光滑形状自由度）、无连续逆族及精确 flat 修复正例 | 测试负载未识别为特定 Borel 余项；正例使用辅助有限 Herglotz 入射 |

# 选择复用后才需要取得的完整材料

此处只列后续依赖清单，不安排新计算。所有“声明SHA/大小”均来自已读元数据；对应大文件、代码和证书本体**本次未读取**，因此不是本次核对通过。缺项保持未核验，不据此认定命题为假。

固定提交 C = `16b48132594517fd2cd3d4f18fc67760993db118`。下表R19本轮副本的唯一位置是 `C:research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/` 加“本轮副本”列。父来源列是INPUT_FILES记载的完整仓库路径；在C中按需取得该路径时须再比对字节。元数据的 `inherited_input_head=bdc5b66b35475e3b9ff58c4ebe64ab176985a286` 是历史声明，本次没有读取它，也没有无声拼接另一快照。

## R19声明使用的12份完整直接输入

| 本轮副本 | 原父仓库路径 | 声明字节数 | 声明SHA256 |
|---|---|---:|---|
| `inputs/outer_tests.interval.txt` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/inputs/outer_tests_parent.interval.txt` | 4977235 | `386fc8e5bdc431cc36f277ec4d51945c8122c1f0707046bebb58e4024f155cae` |
| `inputs/modal_response.json` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/inputs/modal_response_parent.json` | 250757 | `e2e2955a634034cc303e6586da1782cd3ef0509ab69f99d61f985012a07d250c` |
| `inputs/rankone.json` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/inputs/rankone_parent.json` | 4030235 | `3cda680e4a8290d4fa53e91f48563ce3018e2dd6f5f6bcbbee424c5cdc47265c` |
| `inputs/same_phase.json` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/inputs/same_phase_parent.json` | 510469 | `ef63309980a9483e1d133d1a72337ec578ba935f3e8775188ebbe872c6e2e1c4` |
| `inputs/forcing_remainder.json` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/inputs/full_remainder_parent.json` | 1726566 | `1084b06119616f1762b16465af756de0d8c3e05a100caf62e8d249aff7758767` |
| `inputs/completed_reference.json` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/run1/acceptance/completed_reference_certificate.json` | 3730088 | `f2f0a7a1656b837cbc860044bdaa526d96c1ad87d003e7dd7674720650a0ec6e` |
| `sources/B18_RESULT_original.md` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/RESULT.md` | 16090 | `48d811337ab0d729850953d816dc465fdea6a010c3eb3b8d681ba1fbbaad635f` |
| `sources/B18_HANDOFF_original.md` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/HANDOFF.md` | 3207 | `2ceaf635a10fe467e0743adfc934320ec3ef8159020cae58c6d85dff168bc0c7` |
| `inputs/abel_high.json` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/inputs/abel_high.json` | 80833 | `3e6bee56d60a5508270da3c71d7b007015bfcb0446b1032ddf927779d0aa87d6` |
| `sources/S17_RESULT_original.md` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/inputs/abel_RESULT.md` | 21707 | `089d50f586356510fb87d4b7cb6b016a996cb0547f6920fbeb2ae70a581ce435` |
| `sources/S11_RESULT_original.md` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/inputs/same_phase_RESULT.md` | 26175 | `3e0333adfce3951ce250b5f70049b6e4c8badc37611f95670447fd6fb54d96ca` |
| `sources/B16_RESULT_original.md` | `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/RESULT.md` | 19397 | `77958c191f6f3fb1e24c908950cc5b3c863c407a32672c8b6a046ffc6924d758` |
原父/本轮副本中的意义：outer_tests是完整259×386测试；modal_response承接B16实际高强迫；rankone承接B9的Pnu；same_phase和S11正文绑定真实几何/背景域；forcing_remainder为原强迫/残差；completed_reference与B18正文绑定原参考及剩余预算；abel_high与S17正文绑定原D及未投影全模态控制。只拿数值JSON、不拿对应完整PDE证明，无法满足复用条件。

B17原测试、B9真实nu、S11/S17原材料的更早父谱系与精确历史提交，仍须沿上述完整来源核对；本次只知道其直接副本身份，不以别名补全未读父链。R19 HANDOFF提到INPUT_READBACK，但本次未确认具体文件扩展名，故不猜测路径；应由本版本文件清单确认后再取。

## R19代码与历史执行证据（均未读本体）

下列代码精确位置均为上述固定 `C:R19/` 前缀加本地路径，SHA取自已读REPLAY.json：

| 代码相对路径 | 声明SHA256 |
|---|---|
| `code/certify_outer_bridge.py` | `ce75c2f2384342c65e7a9bbd5fee711b298f40d2c3c6946c4cb04510703c0b7d` |
| `code/replay.py` | `a286a0a8e97f75cae84c79ac843ecfce44f27baf02070cfb1e6546e88355a9f6` |
| `code/verify_identities.py` | `6202a2476be0e60b79ae1733dd3b3e135beaab033148bf215d151a025231d096` |
下列唯一完整输出位置由REPLAY明确给出；按需取得时使用C与完整仓库路径，不能把下面的哈希记录替代数据：

| 完整仓库路径 | 声明字节数 | 声明SHA256 |
|---|---:|---|
| `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/run1/acceptance/outer_physical_bridge_certificate.json` | 1418670 | `ad42f7dade92e63dd12e2a14b92392ad141546ebf532e40e443b55bf4d941ca7` |
| `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/run1/identities/identity_checks.json` | 1071 | `ed7d09ebdd2e023b0b440346fe4522e846259fca166bb1ab8908127dbc6902fe` |
| `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/run1/acceptance.stdout` | 522 | `3409416444226ba7164ea474f674fdb1720595dabb9e5287a3849d77c6181e31` |
| `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/run1/acceptance.stderr` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/run1/identities.stdout` | 29 | `9d385ccfdc88e91d374d47e78351f7a083f4d11bb0b718d2d39c423281daa3b3` |
| `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/run1/identities.stderr` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
REPLAY记录两次acceptance和两次identities执行均exit0，6组输出相同；源RESULT另声明21个必需门及788项有限回归。未读取证书实际的门、完整数值和日志，不能由记录直接晋升为新的数学验收。若复用，需核对代码实现与一般无限维证明的对应、向外舍入、原区间半径、各对象交叉哈希和失败字段；只有需要时才做获授权的独立重放。有限回归不替代PDE前件。

## R16新证明及其父链的待取入口

已读的唯一固定正文位置：

- `16b48132594517fd2cd3d4f18fc67760993db118:research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/RESULT.md`
- `16b48132594517fd2cd3d4f18fc67760993db118:research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/INPUT_GAP.json`

R16正文明确指向而本次未读的下一入口：

- `16b48132594517fd2cd3d4f18fc67760993db118:research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/INPUT_FILES.json`
- 同版本 `SOURCES.md`（正文明确命名，用于球函数/Legendre规范；本次未读外部DLMF资料）。

必须先由R16 INPUT_FILES取到[S11,S17,B4,B8,B9,B13,B14]全部明确版本、固定父位置、原始JSON区间及完整正文。R16代码、最终两程序、48门证书、133项回归、两次完整日志、作废开发输出和父B14真实代码的位置，本次没有读取其清单，**精确子文件名保持UNKNOWN，不编造**。R19携带的部分R16/父副本并不自动构成R16全部输入闭包。

需重点保留的依赖边界：

- S11：真实层势、密度/几何在E_1.003的来源、残差及真实h_*的A_9.92；不能把待证解析性作为隐含新假设。
- S17：全频角能量、原完整D可逆及两通道Z/B0；不能由有限2×2数值主控反推尚未建立的PDE可解性。
- B4/B8/B9：完整表示差、无根差导数变分核、原源差和全径向比值/高尾；包括全部dotu源列。
- B13/B14：原完整幅度对偶、正残差/右端逐项账目；B14 K0/K1在B0圈，wc转换必须额外乘F^5。
- R16自身：成员性证明先于逆、0/1行、共解析投影身份、全部径向Taylor余项、实际完整强迫及未经权8缩放的分量。
- 第15聊天只可作为思路来源；无法补原证书。INPUT_GAP明确其检索范围有限，不声称全世界不存在第15原件。第20不作推测。

## 接入当前本地路线之前还缺少的对象桥

若当前主研究选择工具复用，需另行冻结命题并证明：网页实际场/几何与当前所需对象的身份；系数一平面波及全部辅助系数约束；全壁而非局部迹/参考迹条件；整壁对的存在、互异性、共同远场和t→1参数族；统一解析宽度、导数界和正差商下界。上列网页结果没有提供这些桥，也没有否定它们。

这份清单不要求主研究遵循第19轮“下一步”，不要求补内壁、不要求做259维实现，不生成WEB_TASK。若当前路线不需要这些接口，不必展开以上父链。

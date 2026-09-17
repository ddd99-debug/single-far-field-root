# 按需历史证据提取（2026-09-17）

这是现有长期 Goal 的资料提取，不是第二主控或数学验收。**本次只交付可选择的条件接口；不将网页结果加入当前证明前提。** 执行配置为编排指定的 `gpt-6-astra / ultra`；隐藏 backend 为 `UNVERIFIED`。未启动 Rethlas/Horizon、验证器、数学计算或网页研究，未派发 `WEB_TASK`。

固定资料提交：`16b48132594517fd2cd3d4f18fc67760993db118`；仓库：`G:/RH_A01_20260908_001/publication`。全部 Git 读取仅为本地 `git show COMMIT:PATH`，无 checkout、fetch、reset、切分支、提交或发布。全部写入仅在本目录。

## 必须保持的证据边界

- 原件覆盖 **18/20**；第15、20轮原件缺失。第15聊天转录是 `VISIBLE_CHAT_TRANSCRIPT_REEXPORT_ONLY`，不是原证明、证书或运行记录；本次未读取该转录。
- 第16轮宣称在自身版本重建所需证明。已完整读该稿及 `INPUT_GAP.json`，只能按该版本的新证明和真实父依赖核对，不能视为第15轮原件恢复。旧404是该历史文件的记录，不是本次访问网络所得。
- 第20轮不猜测，不编造目录、文件、结论或运行。第19轮是本批最新可读原稿，**不是本地研究的强制起点**。
- 第16、19轮均声明 `AUTHOR_CHECKED_PARTIAL_RESULT_UNDER_DECLARED_PREMISES`、`INDEPENDENT_AUDIT=NOT_RUN`、`ORIGINAL_TERMINAL=UNRESOLVED`。本次状态是 `AUDIT_FINDING_ONLY`；无 `RETHLAS_VERIFIED` 或 `HORIZON_LEAN_VERIFIED`。
- 归档哈希匹配、有限代数回归与历史同作者双次执行，均不验收父 PDE 前件或完整终端。尚未读/缺失的证据不意味着命题为假。原件中的 `PUBLISH_PENDING` 是冻结的历史字段，不用于推断本地当前发布状态。

## 可供主研究选择的接口

准确命题、明示假设和边界详见 [INTERFACES.md](INTERFACES.md)。这里只列决策所需内容：

| 接口 | 已读稿件的条件性结论 | 当前路线关系 |
|---|---|---|
| I16-M：实际完整校正场的模态表示 | 对原真实层势校正 W 先证 Ac=1.002 的 z∈l2，再得全正 Hardy 相位迹逆 ||Tc^-1||<6、||z||<1.820e-17；不是有限模式外推 | 对 checkpoint 中“无限场是否真正有用”有方法层面的关联；尚未提供同一物理壁、系数一平面波或实际整壁双解 |
| I16-R：同一高块及其实际强迫响应 | 在原权8、p=0范数，||D^-1||<4.86；||D^-1 r Wfin||<0.003046，||D^-1 r_f||<1.041e-11；保留全部高模与源方向 | 提供原混合源高块的条件工具；D不是完整DF，不构造新的物理步或整壁对 |
| I19-O：外壁物理减参考差 | 对所有 n≥128 的两条实 l2 输入，||Pnu^-1 Delta_O||<0.006553；对实际高强迫反馈 <1.996e-5，右端反馈 <6.818e-14 | 可借鉴两通道相消、算子范数Taylor、合法小圈连续系数方法；对当前whole-wall路线的参数/对象识别尚未建立 |

共同限制：固定旧 P_* 的完整内迹零、完整外复迹非零。其内壁差、完整相位反馈、物理 Schur/DF、非线性合法域、全部 c_fin=0 及原平面波终端仍未闭合。I19-O 的小圈依赖 |w|>1，原内壁同取1/4圈会失去此条件，不能直接搬用。

## 与 PRE_IMPORT_CHECKPOINT 的对照

当前检查点的第一开放箭头是：构造 **ACTUAL、无辅助系数、彼此不同的 whole-wall 对**，趋近 t=1，且具有统一子午全纯宽度、一阶/二阶导数界和严格正物理差商下界，以支持 phase021 端点证明。上述网页材料没有给出这一对象链，也没有把原混合源 P_* 与该链识别。

另一当前方向是完整平面波球响应所示的无限尾逃逸与同壁用途；I16-M 的“先证实际场成员性，再用全模态逆”可作为查重/启发接口。网页稿没有给出对当前有限源排除结果的替代证明，也没有复核本地服务报告。历史提取不能改变本地尚待绑定实际验证收据的状态。

由现有 Astra/ultra 主研究自主选择不采用、仅借鉴方法、或在需要时完整核验某个依赖。此索引不要求补内壁反馈、不要求认证数值点或做259维实现，不以网页新运行作为本地继续研究的前提。

## 实际读取范围与产物

最初完整读取且保留原字节的3文件：

1. `GOAL20B_20260916/partial_archive_preservation_20260917_v001/PARTIAL_ARCHIVE_STATUS.json`
2. `GOAL20B_20260916/cumulative_export_20260917_v001/README_CUMULATIVE.md`
3. `GOAL20B_20260916/outer_physical_bridge_v001/HANDOFF.md`

仅为识别上列接口又完整读5个精确文件：

4. `GOAL20B_20260916/outer_physical_bridge_v001/RESULT.md`：准确公式、假设与剩余义务。
5. `GOAL20B_20260916/outer_physical_bridge_v001/INPUT_FILES.json`：12个明确直接输入及父路径。
6. `GOAL20B_20260916/outer_physical_bridge_v001/REPLAY.json`：实际声称的代码、证书、日志路径与验收边界。
7. `GOAL20B_20260916/modal_forcing_response_v001/RESULT.md`：R19明确继承的高响应与第16轮自立重建论证。
8. `GOAL20B_20260916/modal_forcing_response_v001/INPUT_GAP.json`：累计README明确指向的第15轮缺口边界。

上列路径均相对固定提交的 `research/WEB_B01_RELAY_20260913/`。合计8个Git对象文件；未按1474项归档负载全量读取；没有读取native transcript、敏感凭据、完整证书或源代码，没有遍历仓库历史。

此外只读3个本地上下文文件：`C:/Users/dell/.codex/skills/rh-workflow/SKILL.md`，以及本目录上一层的 `ADDENDUM.md`、`PRE_IMPORT_CHECKPOINT.md`。精确哈希见 [CONTEXT_MANIFEST.json](CONTEXT_MANIFEST.json)。

- [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json)：8项固定 Git 位置、字节数、源 SHA256、原字节副本、追加读取理由。
- [SOURCE_TABLE.md](SOURCE_TABLE.md)：同一真实读取清单的人类可读表。
- [INTERFACES.md](INTERFACES.md)：准确命题、逐项明示假设、证明/证书状态和适用范围。
- [DEPENDENCIES_TO_RETRIEVE.md](DEPENDENCIES_TO_RETRIEVE.md)：若选择复用才需取得的完整证明、输入、代码、证书与精确父路径；未取得项保持未核验。
- [BYTE_COPY_CHECK.json](BYTE_COPY_CHECK.json)：留存原字节与源SHA256/大小的本地回读比较，作用仅为保存完整性。
- `raw/`：8个原字节文件；由进程 stdout BaseStream 直接写入，未经过 shell 文本重定向或转码。
- `capture_refs.ps1`：本次有限读取使用的辅助脚本，不是数学运行器。

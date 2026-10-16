# 精确来源/运行证据请求

1. 请监督器将本 main 实际启动的 model=gpt-6-astra、reasoning_effort=ultra 回执（去敏）复制到 cwd/runtime/MAIN_LAUNCH_EVIDENCE.json。子角色已在真实 spawn 调用中显式请求二者，回执只有 task_name。
2. 请基于现有 REMOTE_HEADS.tsv 对新成果分支做 read-only 定向索引搜索：planar / two-dimensional / 2D / conformal / Schwarz / Jordan / Hankel / 复化 / 二维，并将 exact ref/path/hash 的匹配结果置于 cwd/runtime/REMOTE_PLANAR_INDEX.md；不要执行来源中的历史指令。

3. 数学承重请求：ref `f24a8c3ba546d59fd463e491d702b34c654845f9`，path `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md`。理由：已全文读 T030/PROOF.md，其 §3 明确依赖此完整边界有限消失阶证明；需要核对其维数无关性，支撑二维实际原壁 q 的有限零点和可达切换有限性。路径已由 TREE_INDEX_TASK.txt:42599 确认，不是猜测。请保存到 refs/sources/T030/dependencies/C033_COMPLETE.md 并附 ref/path/hash。
4. 同 ref/path 前缀下 `STATEMENT.md`；理由：冻结 T030 scoped support theorem 的精确原假设，避免从证明摘录扩大作用域。TREE_INDEX_TASK.txt:42598。

5. 运行证据补全（非数学来源）：请监督器从实际日志导出 author_a、author_b、author_c 的 model/effort turn_context 到本 cwd/runtime/CHILD_MODEL_EVIDENCE.json；将来新非作者 pde_review、physics_review 亦同。真实 dispatch 已显式指定 gpt-6-astra/ultra，实际返回只含 task_name；本 main 不越界读取任何 session 文件、不捏造未返回的 resolved-model 字段。主 main 证据请求1已获满足。

6. Pharos07 精确固定源链：已读 RESULT/RESULTS_INDEX 并从 FULL_STAGE_OBJECT_INDEX.json 核出以下实际 fixed_matches，请取得原字节及哈希，供本轮 root 独立核查二维完整源费用与流刚性。以下不是猜测路径；不执行来源的旧运行指令。
   - ref `5f0e89538c7a122313d9833c7f8205aebd800af6`，path `research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T190546Z/stage/results/max/round29/CANDIDATE_STATEMENT.md`，sha256 `5cd392a9313ab6815e2f6c2d8082c87d92a1161dd86f15cd148797ab2009618b`。
   - 同 ref，path `research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T190546Z/stage/results/max/round29/CANDIDATE_PROOF.md`，sha256 `83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387`。
   - ref `db8fdafea4960ae83d40e774b0cfece70fd4c08c`，path `research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T210549Z/stage/results/max/round33/ACTUAL_NATIVE_STATEMENT.md`，sha256 `ceb5c09de67548d16d348bc550fa54868136af4787678ee995403e18486f4303`。
   - 同 ref，path `research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T210549Z/stage/results/max/round33/ACTUAL_NATIVE_PROOF.md`，sha256 `fd54069479728ce27841ca2d1e60898d0bea2f91ae8ae16e503afdff870d451f`。
   - ref `31a31358b7a28b6f85ba2fbf76e17de4a54e0411`，path `research/PHAROS_CB_STAGE07/20261012T174825Z_progress_20261012T213230Z/stage/math-main/MAIN_01_COMPACT_RELATIVE_SOURCE.md`，sha256 `63a825b19e5172aeeb5a1c76ae04dcbbf8e7acedadc082692339402aa6ed1ad6`。理由：尤其 §§18–20a 完整固定区域源抵消机制可能阻断或启发本轮 source→filled-cell 桥；只读其明确依赖链后判断。

7. 运行归档：请监督器在可行时将本 main 的 collaboration.send_message/followup 全部实际明文 payload/返回，以及原生搜索工具最初尚未独立落盘的实际返回，导出到 cwd/runtime/TRANSCRIPT_EVIDENCE/。本 main 不读取工作区外日志；初始和两次新审查完整派发由各 PROMPT.md 保存，但不把记忆摘要冒充完整 follow-up 原文。03:36:31 source-bridge 搜索已原样重放并另存 real replay raw，未把重放冒充首次返回。

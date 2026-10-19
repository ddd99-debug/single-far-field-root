# C150 不可变来源、读取范围与离线复核

状态：PREPARED。新任务设计没有新增数学接受。当前绑定 32 个精确来源：复用前轮总控已回读缓存的 22 项，另加本轮新 GitHub 读取的 10 项。旧总控审查的 59 项不是本轮新抓取；终场 199 项索引只解析并与选中对象交叉核对，没有在此重审全部 199 项。

## 接受范围与使用边界

- C149 review_001 的实际 correct 仅覆盖冻结 A–C；离轴结论使用原 C0 非零。
- review_002 的实际 correct 仅覆盖冻结 A–D；D 的短程完整同 Q 传输使用原 C0 非零。A–C 不因此添加 C0 条件。
- D004–D006 保持 AUTHOR_RESEARCH；网页 C149 评审及本轮所有新方案均不是新的原生核验。
- 本轮重新核对请求 statement/proof 与冻结原文字节、actual 返回与接受记录哈希；原始 NATIVE_VERIFICATION 正文未纳入这 32 项，只将其接受哈希绑定到本轮新读取的原总控 BYTE_AUDIT。不得把此项写成再次抓取/核对原生原始正文。
- proof2 的 11 份内联依赖逐个核对请求正文和冻结证明内的精确字节与 SHA-256；字节一致并不扩大相应 consumed scope。

## 来源表

| ID | 固定来源 | UTF-8 bytes | SHA-256 |
|---|---|---:|---|
| result | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/RESULT.md) | 6843 | 7abf3a1670cc9451806b03566bc41c1bbeb3361d2c050801abf379bfff0bd3dc |
| proof2 | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_002/PROOF.md) | 172608 | 1087225c5822841937956ae63727845133899775b2c2b9868f519f988bedc676 |
| deps2 | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_002/DEPENDENCIES.json) | 4687 | 7307b6d142a8521ea8fc6b5e968385bf442cb2b2cdb091c7bf0807f72c400e76 |
| actual2 | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/bc1fd72c5ef769456fa49b19a03e342f830de9f0/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/accepted_003/files/math/review_002/ACTUAL_RESPONSE.json) | 1709 | 76c5d885f8d727ec9bcca0cb6ae16c68bedd6d1a143ce780a2b9b3c621e76aa9 |
| index | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/b8524b5590efde171e0146d1332db866cdf2d07b/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/terminal_receipt_002/files/delivery/OBJECT_INDEX.md) | 85980 | bd96113229ff576a694976c3d68c0bb065795c125625b2ffc81d9c6bb51d9539 |
| readback | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/b8524b5590efde171e0146d1332db866cdf2d07b/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/terminal_receipt_002/files/prior_receipts/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9_REMOTE_READBACK.json) | 40670 | 593bf5ae0f1c188a25423903f47a28ea28b137727f22c1e6426e21d29a5679d7 |
| review_002_STATEMENT | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_002/STATEMENT.md) | 6556 | a2ad27e6d41d2906fea673dda2e21f8115bbe5057f19308f3ba910747886546a |
| review_001_STATEMENT | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/500bbc7ea0d73cb236f0f217c425aee807d13313/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_001/files/math/review_001/STATEMENT.md) | 5175 | 3ab6a980d45cbdb83d0ef692190fc98ac05f15a642fd861bab7958830e3ecccf |
| TARGET_AND_SOURCE_LOCK | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/TARGET_AND_SOURCE_LOCK.md) | 7016 | 19667add04a55d9d25a7db6f2e5b39a954ccbcb26bf063481116f6bdb671659d |
| DERIVATION_004_FULL_ATLAS_TEST_OF_CARRYING_FACE | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/bc1fd72c5ef769456fa49b19a03e342f830de9f0/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/accepted_003/files/math/DERIVATION_004_FULL_ATLAS_TEST_OF_CARRYING_FACE.md) | 12008 | 6365ae5d604c87779de38b7a283a110d43a9c5cc2fef96da65a8cdf4a8664c2f |
| DERIVATION_005_ORIGINAL_WITNESS_COMPARISON | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/DERIVATION_005_ORIGINAL_WITNESS_COMPARISON.md) | 5185 | 76a8bf97b109d9448b988e2dd41e168c5d06d1ba871dab260bd4538887b42730 |
| DERIVATION_006_HARD_NULL_GRAPH_AND_RETAINED_CHARGE | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/DERIVATION_006_HARD_NULL_GRAPH_AND_RETAINED_CHARGE.md) | 23688 | 8eb41a0012f064f86f71b608075eaa92b0cbf89040fb884f2a4d8bec6b93208a |
| ACTUAL_Q_TRANSPORT | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/ACTUAL_Q_TRANSPORT.md) | 4681 | f80080eafbd7ebea677b9d02223d717697865f364fae23a0d0e3ee31cf6bc877 |
| SOURCE_CYCLE_ATLAS | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/SOURCE_CYCLE_ATLAS.md) | 5765 | fc6cf3f17f172fc5adbbd29bdc38e6d9b49db4190f7b1389eecded684233b7c1 |
| ACCEPTED_SCOPE_MAP | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/ACCEPTED_SCOPE_MAP.md) | 3033 | b40e1c39ff7ffe2c6366476fd0662aee02afc8218c89f898b642c878525dacf5 |
| COORDINATOR_RESULT | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/COORDINATOR_RESULT.md) | 6303 | b1306af013b25d203fadc4deb1da64b9f3787541ed0b15d8280e74811e2feeb6 |
| math/review_001/ACTUAL_RESPONSE.json | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_001/ACTUAL_RESPONSE.json) | 1647 | a27a09520203fec81aa0eaf98bb449f4da0475af3c2f20c3033c24b8e74cc9a8 |
| math/review_001/COORDINATOR_ACCEPTANCE.json | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_001/COORDINATOR_ACCEPTANCE.json) | 1635 | 50852f03843fb35d836154b5da6cca3ec2502c02b5144b697908c2c952e7a329 |
| math/review_002/COORDINATOR_ACCEPTANCE.json | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/bc1fd72c5ef769456fa49b19a03e342f830de9f0/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/accepted_003/files/math/review_002/COORDINATOR_ACCEPTANCE.json) | 2333 | 8eb5e28ad266ab11ed1e26f35be573a479627dd2c1804bddaa92de9d89108928 |
| math/review_001/PROOF.md | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/500bbc7ea0d73cb236f0f217c425aee807d13313/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_001/files/math/review_001/PROOF.md) | 116160 | e227d46144db54e1dc97d6fa03ca81dd18d0f2fb0fb8b2189aea5a74ebb494ad |
| math/review_001/REQUEST.json | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/500bbc7ea0d73cb236f0f217c425aee807d13313/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_001/files/math/review_001/REQUEST.json) | 268972 | 54e8178c95b7694e7e6bf7edaea1e8025566fd49c4f41f295503b8769434aaad |
| math/review_002/REQUEST.json | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_002/REQUEST.json) | 482653 | 8f1702a078c5319eb78da2e7af38de9804949a6b82ca42764512435d32672c0c |
| ROOT149_RESULT | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/a590d742deabacd934fc086cf057f3e4c9d43d64/research/COORDINATOR_REVIEW_C149_20261019/RESULT.md) | 15664 | ec5d927cb8af5b36cd4dce123c825bcccf5ed6a2f38c303c1da3f666491f5bb2 |
| ROOT149_NEXT_DECISION | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/a590d742deabacd934fc086cf057f3e4c9d43d64/research/COORDINATOR_REVIEW_C149_20261019/NEXT_DECISION.md) | 10025 | 5d66f87204ed6f2ed769fb618a7bad317d1b4f1fd42e44faea7875e825b95aa7 |
| ROOT149_BINDINGS | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/a590d742deabacd934fc086cf057f3e4c9d43d64/research/COORDINATOR_REVIEW_C149_20261019/SOURCE_BINDINGS.json) | 57301 | 76f8acdcb9ec72d17b72ddf5aec0221ea41d926ec58aa3eb434183deaeb29bfd |
| ROOT149_BYTE_AUDIT | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/a590d742deabacd934fc086cf057f3e4c9d43d64/research/COORDINATOR_REVIEW_C149_20261019/BYTE_AUDIT.json) | 41172 | 3c7dfa19c6a01ce1d5fa727a0c28bb01b2bce394e3417df0a59f669ad70e15a4 |
| ROOT149_RECEIPT | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/1cbdddac06c1f82f29e585e9d7fd6479305f18a8/research/COORDINATOR_REVIEW_C149_20261019/REMOTE_READBACK.json) | 5452 | 392e492241ed4bcbb41cab2bd3f1e55b870c8c30314c8a2cc98e0a6e9195631c |
| C149_TASK_DESIGN | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/c9c779f140fc5372b8ed8aad4b2557ed91cddf5c/prompts/RETHLAS_C149_TWO_WALL_GREEN_20261019/DESIGN_REVIEW.md) | 11114 | 2ada4b00bb3e2b9a1a182f80293d69e1c89b15fdca6b24bdc77e74526d831833 |
| GOV_AGENTS_md | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/1cbdddac06c1f82f29e585e9d7fd6479305f18a8/AGENTS.md) | 5902 | b3a0d5d4239592c513fcf59f43a9358efa5507ee4c8d85e86e2e3d0323c92d27 |
| GOV_control_PROJECT_CHARTER_md | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/1cbdddac06c1f82f29e585e9d7fd6479305f18a8/control/PROJECT_CHARTER.md) | 5865 | 8620a7199ec5c8395bc38dc66311d8e4ff237ea02d2daf73dfe5b91bca9d2f16 |
| GOV_control_workflow_json | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/1cbdddac06c1f82f29e585e9d7fd6479305f18a8/control/workflow.json) | 583 | b297464da24dcaa449e5b562542a0b1f060e20d7d44e2cdb20df895135d6e093 |
| GOV_collaboration_CHATBOX_HANDOFF_md | [文件](https://github.com/ddd99-debug/single-far-field-root/blob/1cbdddac06c1f82f29e585e9d7fd6479305f18a8/collaboration/CHATBOX_HANDOFF.md) | 12164 | 3a8ebe6fe5e574e530006cfd36f24cf38f7ca703471989d15218b5a12d201041 |

## 逐项阅读范围

### result

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 59d4e9e428451c85c5f3d0451b52e91827d0daae。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### proof2

Read C149 frozen A-D, complete carrying-chain proof, and consumed original 009/011/012/007/017 dependencies. Inline byte verification does not assert acceptance of every unrelated historical theorem.

Git blob SHA-1: 5206832ce25565badb26c30c09659ac408fefc7b。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### deps2

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 63dcd2f1b94b293cf23857a860203ae3c079433a。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### actual2

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 4aac18d0f25ef78f84459c4f61413482f2de9ea0。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### index

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 141457ce987ff1809d29a194389ac0c20f0c52bd。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### readback

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 217b01f228559fabf2a57985b881915a6bda2763。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### review_002_STATEMENT

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 567ed68c5341c9e926849baaa1f2276197c4774d。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### review_001_STATEMENT

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 3617e1b533af474b20edcc4e2595934ae9409ae7。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### TARGET_AND_SOURCE_LOCK

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 3aa89977a514a7115d108c3446f21e106f98c7ee。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### DERIVATION_004_FULL_ATLAS_TEST_OF_CARRYING_FACE

AUTHOR_RESEARCH: actual A0-excluded face, complete old-chart tests and finite-range gap; not independently accepted.

Git blob SHA-1: 06ee4230d8e053063110e30a9428efbfbd90c289。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### DERIVATION_005_ORIGINAL_WITNESS_COMPARISON

AUTHOR_RESEARCH: original width comparison and failed finite-range implication; does not prove source coverage false.

Git blob SHA-1: 75eeb02b1a8dd6446c7c2815952ff1be461a7067。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### DERIVATION_006_HARD_NULL_GRAPH_AND_RETAINED_CHARGE

AUTHOR_RESEARCH: complete support-contact K_M, hard graph, central patch, roots and retained Xi; not inherited correct. T zero-period claims require their target/root/class hypotheses.

Git blob SHA-1: c6cb2f6e299ce62fd632f15b1eaf78868da9c7f8。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### ACTUAL_Q_TRANSPORT

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: a21e475528bfbd5042f08783fca7512ebcf64a5a。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### SOURCE_CYCLE_ATLAS

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 194ba839681b91711d14bc24d970ddd91d972600。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### ACCEPTED_SCOPE_MAP

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 1e08993eced8faa1f34c311d1540b6b3db9be637。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### COORDINATOR_RESULT

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 79e66769fe805d7f2f7ac1947ae9f1a8ff8334f6。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### math/review_001/ACTUAL_RESPONSE.json

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 9aec5d257f86cb59df5934806c921626f1b57f56。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### math/review_001/COORDINATOR_ACCEPTANCE.json

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 48c2ab1a2644668470090db859072f9f1efe70d9。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### math/review_002/COORDINATOR_ACCEPTANCE.json

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 5057e757bf1ebe40be1a9b6489f150f54fc08f6e。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### math/review_001/PROOF.md

Frozen A-C endpoint graph, physical matching and exact witnessed incidence; consumed dependency text only, with original scope restrictions.

Git blob SHA-1: cf6dc86320c4fcf35eaa275d26dd83563449e40a。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### math/review_001/REQUEST.json

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: d2ad55db56fceed0b01fd459e34f05f4e4f3a632。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### math/review_002/REQUEST.json

Full metadata/status/binding text for the stated selected object; no unrelated proof theorem imported.

Git blob SHA-1: 2ca97747be1f4953815ad618e9b22b18bcb8dae0。来源类别：C149_REVIEW_EXACT_CACHE_REUSED_IN_C150。

### ROOT149_RESULT

Prior coordinator review and its exact mathematical/evidence scope; no new native acceptance.

Git blob SHA-1: 1b21fda304df8df159c22640b35ef1a30534ce7f。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### ROOT149_NEXT_DECISION

Prior unassigned research memorandum, used as design context. Its historical no-start language does not override current TASK execution authorization.

Git blob SHA-1: 8ab047e9360c8f9379d86d4feb7ef17bbe9f4cb3。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### ROOT149_BINDINGS

Prior 59-source manifest, provenance only. This turn reuses 22 of those exact records, not a new 59-file fetch.

Git blob SHA-1: e47999b8db34e555f712612a4f2f53851470be5a。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### ROOT149_BYTE_AUDIT

Prior 59-source audit and native raw/actual binding report. Re-read report, not a new raw-native-body audit.

Git blob SHA-1: 23efe442196b99637255e8c06e526828d7993b6a。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### ROOT149_RECEIPT

Prior private publication/readback receipt and protected-ref observations; historical facts only.

Git blob SHA-1: 737aa9997e250082862fdc8b737b46c5dba7e067。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### C149_TASK_DESIGN

Prior candidate/hostile-design discussion, not an accepted mathematical theorem.

Git blob SHA-1: 10f802a348b098f35de37913753a43d916365eea。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### GOV_AGENTS_md

Current repository governance read for project scope and execution rules; current user authorization and TASK govern this new round.

Git blob SHA-1: b64c99b47418309089d452deb373d872b5938e60。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### GOV_control_PROJECT_CHARTER_md

Current repository governance read for project scope and execution rules; current user authorization and TASK govern this new round.

Git blob SHA-1: 8eb760b51ca7495ffe9fdb2dfeda12b842f665d3。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### GOV_control_workflow_json

Current repository governance read for project scope and execution rules; current user authorization and TASK govern this new round.

Git blob SHA-1: c70c81878882b381a99b6b8ba35d48b0f13ac02c。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

### GOV_collaboration_CHATBOX_HANDOFF_md

Current repository governance read for project scope and execution rules; current user authorization and TASK govern this new round.

Git blob SHA-1: f8c523f52fd93f7c90d01c966156e010998d4d27。来源类别：FRESH_GITHUB_FETCH_IN_C150_DESIGN。

## 重跑离线核查

以已抓取的精确 UTF-8 records 为输入；不接受从显示页复制后改变换行的阅读副本。每项必须保留 ref、path、content、GitHub 返回的 sha。运行：

~~~text
python VERIFY_SOURCES.py exact_fetched_records.json report.json
~~~

脚本只做离线字节与绑定核对，不访问网络，不调用作者/核验模型，不启动工作流。SOURCE_VERIFICATION.json 保存本次实际运行结果。请求中的历史 TASK 仅作为冻结请求字节，不覆盖本轮 TASK.md 的实际执行指令。

完整 Git blob、来源类型、保护对象预读和来源范围以 SOURCE_BINDINGS.json 为准。

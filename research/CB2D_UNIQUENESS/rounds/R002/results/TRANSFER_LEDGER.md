# R002 迁移与使用台账

本台账只记录当前 R002 工作区中的数学来源与实际使用。原始 SOURCE_CATALOG、BASELINE_INDEX、SOURCE_MAP 保持原字节；其中 ACQUIRED_NOT_READ 是交付时状态，不是证明认可。历史 accepted 标签不替代证明。R001 的 unchanged 基础结论记为 reuse。

D0：逐步论证与维数无关，可在核对假设后复用。D1：需要本轮二维系数、空间或拓扑重算。D2：只迁移方法。D3：已识别的不适用、失败或范围警告。UNKNOWN：未读证明、未付假设或未使用。一个来源可对不同条款有不同分类。

## 承重链与实际使用

| 来源与精确条款 | 分类 | 假设及二维变更 | 实际阅读范围与使用 |
| --- | --- | --- | --- |
| R001 results/math/B/BOUNDARY_JET_PROOF_001.md | D0 reuse | 原本就是二维：单侧光滑壁、实 Helmholtz 相位、保形平直化、反射后有界势与给出的半整数 Carleman。不可把任意光滑函数误当解析函数。 | M 全文；X1、N2b 全文。复用有限阶、q 的有限零点；M008 本身不需要有限零点强化。 |
| R001 math/ROOT_TWO_PHASE_CONTACT_001.md 与 ROOT_ERRATA_001.md | D0 reuse | 两实际相位、完整相交壁、有限阶、正确齐次阶数；包括勘误。不能抹掉材料缺失扇区。 | X1 完整承重链；M 在综述与原有完整阅读基础上接续。用于 X1 006–015 的 m,n,alpha 条件，不是新发现。 |
| R001 math/C/ACTIVE_FILLED_CELLS.md 与 EXPOSED_GEOMETRY_DRAFT.md | D0 reuse | 全部完整活跃填充单元、无限交集/切触处理、各自 H1_0 核、隐藏流体独立。历史 BO 限定不得抹掉。 | X1/X2 完整承重链，M 读取实际使用的完整填充与全局新证明。作为 X2 全系统的几何输入。 |
| R001 math/C/STREAM_VORTEX_PROPOSITION.md | D0/D3 reuse | 流函数 Laplacian 无固定符号；Jordan 材料不推出相位零集补集单连通。 | X1 完整指定阅读；用于排除错误流函数正性，不作一般排除定理。 |
| R001 math/A/PROOF_DRAFT_001.md、ANGULAR_COMMUTATOR.md | D0 reuse / D2 | n=|f'|² 与 Delta log n=0；同一实际源、外域与法向必须一起变换。 | N1 完整指定阅读。M 通过 N1 完整新推导核对使用；不声称 M 已重读全部历史 A 链。 |
| R001 math/ROOT_FULL_SOURCE_RADIATION_001.md | D0 reuse；新接口检查 D1 | 固定同一物理圆，所有有符号整数阶、Wronskian、完整振幅锚点及全部共振核。 | M、I 全文。I/INTERFACE_CHECK 重新推导 b_m 与 q_- 核迹等价；M004 保留实际源 p。 |
| R001 math/B/MONODROMY_SOURCE_PAIRING_001.md | D0 reuse / D1 | 二维整数 Hankel 对数单值差与真实 J0 源，双相。物理 (1,-1) 回路不是径向 (1,1)。 | M、I 全文；M004 全局对数提升增加了原先未付的商延拓，M009 周期为 reuse 的全局核对。 |
| R001 FAILED_RADIAL_CLOSURE_BRIDGE_001.md、ROOT_TRANSVERSE_STRIP_COST_001.md、FAILED_SOURCE_BRIDGES_002.md | D3 | 必须保留特征源边界、横向代价、双相、完整输入；最后文件原为未审作者研究。 | I 完整指定阅读；M 全文读取实际承重的失败源桥与相应新推导。不把旧失败改称新成果。 |
| C138 PROOF_PACKET_002 §§4；C139 PROOF §2.2 | D0 | 复曲面内非零全纯方程的有限局部分支、Puiseux 参数与正规化；适用于 G x G*。不蕴含某个坐标投影全局有限度。 | M 与 L 四份 proof/dependencies 全文。M004 明写正规化的局部构造、闭分支与适当性。 |
| C138 §§5–7；C139 §§2.3–2.5 | D0 抽象引理；D2/D3 实际应用 | 柱形域闭包只增 t=0、局部纤维有界、增长与比较函数边界值等是实假设。当前有限源边界未满足。 | M、L 全文；M006 给出二维角变量及其实际域，未导入原物理定理。 |
| C138/C139 三维球面、球 Hankel 与物理排除部分 | D1/D2/D3 | 二维 Hankel 对数、Q1=C*、两独立变量，不等于三维球或椭球公式。 | 全文筛查后仅保留上述复曲线步骤；无三维物理定理作为二维证明。 |
| C142 candidate PROOF §§1–5 | D2/D3 | 专门三维径向 ODE 与完整角二次曲面上的场延拓；不是二维构造。 | L 读取 1–924 行 §§1–7 及完整 statement/dependencies；M statement/dependencies 全文，proof §§6–7 承重段 680–924 行，未声称 M 读完 §§1–5。只作范围诊断。 |
| C142 candidate Lemma 6.1 | D0 抽象；D3 适用性 | 紧径向切口 [-1,1]、已付非零端点代价、局部径向有界与截底包络。不能省去切口代价。 | M 完整 §6–7；L 完整此前定义。M006 说明实际二维源域不具该柱形覆盖。 |
| C142 candidate Lemmas 6.2,7.3 | D2/D3 | 三维复角面 Q 有两条仿射各向同性直线并张成切空间。二维 Q1 只有一复维，不能照搬直线族。 | M、L 完整承重段。未使用作二维 Liouville 排除。 |
| C142 candidate Lemmas 7.1–7.2 | D0 拓扑/迹模式；D1 域义务 | 只在通向无穷的分支先识别场；完整边界闭合要与真实例外集分离。 | M、L 指定承重段；保留隐藏流体差，不从名称推断包含关系。 |
| C142 extension STATEMENT/PROOF/TRANSFERABLE_CRITERION | D3 / D2 | 特定三维四次对象不能满足指定全角径向切口延拓；C0–C4 是独立义务。不是二维反例或二维定理。 | L 三文件全文；M 全部实际承重扩展论证与准则。用于明确方法边界，不调用三维物理基础。 |
| C033/C044/C059、Pharos04/05/07 及其余目录项 | UNKNOWN，除非下述具体阅读记录另列 | 目录/历史接受标签均不支付依赖。未申请、未读的正文不得作为承重定理。 | 本轮没有导入这些未付链。精确历史索引仅用于定向发现。 |
| arXiv:2610.12206v1 Theorem 1.2、Remark 1.4、§§4.2–4.3 | D3 量词警告 | 边界输入可依赖配置对；实势、非共振及其精确定义。不是本题任意预选单位平面波。 | M 完整相关定义、定理、证明。详见 QUANTIFIER_AND_LITERATURE.md，不作证明黑箱。 |
| arXiv:1009.1262 Theorem 3.1 与 §4 | D2/D3 | 解析/代数壁、局部非退化 Schwarz 与合法路径；Helmholtz 的非局部项不能删除。 | N1 承重证明全文；M 提取 1–260、382–1159。用于重算反射及失败例，不跨任意光滑内壁。 |
| DLMF 10.8.E2；10.17.E3 与 10.17(iii) | D1 精确二维常数 | 阶零、正实大参数的固定阶渐近；整个 J0 级数与 Y0 对数。 | I、M、L 从主源核对，完整所用式写入证明。不存在三维辐射常数替换。 |
| Young arXiv:2301.12287 Lemma 1.4.2、Theorem 1.4.3 | D2 支持；直接重证 | 光滑曲线上 Holder 密度、远离端点的 Cauchy 跳跃。原文切向极限另引来源未由 M 阅读。 | N2b 指定全文证明；M 提取 1155–1422。M008 用最近点估计与分部积分直接支付 C∞ 数据单侧正则性，不导入未读外引。 |
| Vekua 主源 ZAMP 2011 Theorem 2.5 | D2 / D3 域核对 | 原点在域内、星形性等不能自动用于顶点位于缺失扇区的实际域。 | X1 完整证明 182–553 行；M 阅读 X1 审计009。X1 011 自行推导合法 Green 变换，不以未读主源黑箱替代。 |
| arXiv:2311.06846v2 Theorem 1.6、§4.3 | D3 | 完整球邻域、无临界零、完整零集包含、可逆 hodograph 不适用于当前临界交接点。 | X1 完整承重证明；M 未将其作为新证明依赖。 |

## 字节、阅读和检索证据

精确 ref/path/hash 以只读 SOURCE_CATALOG.json、BASELINE_INDEX.json、R002_SOURCE_ADDITIONS.jsonl 为索引；本轮实际阅读以 runtime/M_READING_LEDGER.jsonl、各 lane 的 READING_LOG/READING_LEDGER 及下面机器提取的目录表相互对照。目录存在不等于已读；一个检查者读完不等于另一检查者读完。

原生检索原始返回保存于 runtime 与 lane/raw、lane/logs。N1 第一次检索的真实原返回由监督器于 06:54:41Z 事后导出，原发生于 05:59:09.595Z，见 RETRO_EXPORT_N1_001.json 与 receipt；它不同于早先标明的重放。M004 首次检索未即时保存原返回，保留 M_LOG_LIFT_SEARCH_PROVENANCE_004.json 的缺口说明，不伪造。I 的相应缺口与重放保持区分。R001 缺失明文未恢复。

L/FIRST_REPORT 是 M004 的一次独立范围审计，ELLIPSE_REPORT 是 M005 的后续精确范围检查；它们不是 COMPLETE N2/X2 的两位全链非作者审查。N2b 对 M008 的核对是另一在途作者的交叉核算，不改称最终非作者验收。


## 原始历史目录逐项索引（不改原目录状态）

| label | fixed ref | SHA256 | 本工作区正文存在 | 当前使用分类 |
| --- | --- | --- | --- | --- |
| C142/final_001/files/math/FINAL_RESULT.md | f4788f132341cad3e94de5e98ab789add29b72bb | 89890e1cc8de7fdf9421c05e1550f4736f0b20155cc8734a3f58d53699646721 | False | UNKNOWN / 未作承重导入 |
| C142/final_001/files/math/FINAL_SCOPE_DELTA.md | f4788f132341cad3e94de5e98ab789add29b72bb | 441f9792acf6092657771e371a55f783aa2b5624e7be0b44cb41c300a7d183c3 | False | UNKNOWN / 未作承重导入 |
| C142/candidate_001/files/math/STATEMENT.md | f4788f132341cad3e94de5e98ab789add29b72bb | bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5 | True | 见上表的逐条范围；非二维物理定理 |
| C142/candidate_001/files/math/PROOF.md | f4788f132341cad3e94de5e98ab789add29b72bb | f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353 | True | 见上表的逐条范围；非二维物理定理 |
| C142/candidate_001/files/math/DEPENDENCIES.md | f4788f132341cad3e94de5e98ab789add29b72bb | 977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f | True | 见上表的逐条范围；非二维物理定理 |
| C142/accepted_main_001/files/math/ACCEPTANCE.json | f4788f132341cad3e94de5e98ab789add29b72bb | 9b5ce1d12b1c2323698f700b59cc01cc2f6d5edb2d9e67df396f2f0962e7bdf7 | False | UNKNOWN / 未作承重导入 |
| C142/accepted_main_001/files/math/review_001/ACTUAL_RESPONSE.json | f4788f132341cad3e94de5e98ab789add29b72bb | caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421 | False | UNKNOWN / 未作承重导入 |
| C142/final_receipt_001/files/delivery/OBJECT_INDEX.md | f4788f132341cad3e94de5e98ab789add29b72bb | 4ae4d55945b71c80fffa233a20c2ef801c3d2ae146fcfc43b25528258d27b75d | False | UNKNOWN / 未作承重导入 |
| C142/final_receipt_001/files/math/DELIVERY_LINKS.md | f4788f132341cad3e94de5e98ab789add29b72bb | 116babdcfb346fddd478dcef919f74b3dffb1da1d18167f7a06fc50d6d8b9f3e | False | UNKNOWN / 未作承重导入 |
| C142/extension_candidate_001/files/math/extension/STATEMENT.md | f4788f132341cad3e94de5e98ab789add29b72bb | 8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5 | True | 见上表的逐条范围；非二维物理定理 |
| C142/extension_candidate_001/files/math/extension/PROOF.md | f4788f132341cad3e94de5e98ab789add29b72bb | 9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831 | True | 见上表的逐条范围；非二维物理定理 |
| C142/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md | f4788f132341cad3e94de5e98ab789add29b72bb | 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7 | True | 见上表的逐条范围；非二维物理定理 |
| C142/final_001/files/math/extension/ACCEPTANCE.json | f4788f132341cad3e94de5e98ab789add29b72bb | 77ebb91c769e144ebe8c4f25e4c8e64c9f821c653c34c4fe3103a9a2b3c8a062 | False | UNKNOWN / 未作承重导入 |
| C142/final_001/files/math/extension/review_001/ACTUAL_RESPONSE.json | f4788f132341cad3e94de5e98ab789add29b72bb | f8d7cb47c783e285e35f4de1b323f99ac023c99366142b1eb3377184de7299a3 | False | UNKNOWN / 未作承重导入 |
| C139/PROOF.md | 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848 | 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a | True | 见上表，精确证明读取另记 |
| C139/DEPENDENCIES.md | 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848 | c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0 | True | 见上表，精确证明读取另记 |
| C139/FINAL_SCOPE_DELTA.md | 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848 | 0809715f99bf826d75747a23e64b7372bbb5c3c025f601733eab997526a7caf7 | False | 见上表，精确证明读取另记 |
| C139/review_001/ACTUAL_RESPONSE.json | 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848 | 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f | False | 见上表，精确证明读取另记 |
| C138/PROOF_PACKET_002.md | da9c4f9a6f8d3da072ef7416aa756a0926451809 | 07160da7b0e4de73b6176d5bddda194389a9e5d4a0ef2e7cca6e8af35badeb9c | True | 见上表，精确证明读取另记 |
| C138/DEPENDENCIES_PACKET_002.md | da9c4f9a6f8d3da072ef7416aa756a0926451809 | 986d19086794e31ae0119ebc195598a86661a140a4cf287e855a07169f07dfdf | True | 见上表，精确证明读取另记 |
| C140/PROOF.md | c7189317c2cfe897a3077d80c41489dd2d02114f | 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0 | False | UNKNOWN / 未作承重导入 |
| C141/PROOF.md | 83e882173d92252065ae4c7838258b69c2acd679 | 1af9a80047b59f0c72e6bfe2e7985200fda8844f9d7fa62c319767d75235fb24 | False | UNKNOWN / 未作承重导入 |
| C081/SUBMITTED_STATEMENT_REQ1.md | e35ad2fd99903c48b7f130e77b4e97f9ae209e5e | 79531532b2dca6c2b515f5c0454eaa05eeacea0663008f435b42bde13c06eeae | False | UNKNOWN / 未作承重导入 |
| C081/SUBMITTED_PROOF_REQ1.md | e35ad2fd99903c48b7f130e77b4e97f9ae209e5e | 956f8aa993f2cddd3e7db2aec6ad0f0a1cf23445a43fd55834fa5eca13beb214 | False | UNKNOWN / 未作承重导入 |
| C084/SUBMITTED_STATEMENT_REQ1.md | e35ad2fd99903c48b7f130e77b4e97f9ae209e5e | 8ba8f01d0841bc2374f0e94298e82cd54d7b2733d0de25fcaffeb484c254882e | False | UNKNOWN / 未作承重导入 |
| C084/SUBMITTED_PROOF_REQ1.md | e35ad2fd99903c48b7f130e77b4e97f9ae209e5e | 370428f00c154a295a1dec410c5f60f766768982c1e081c28d5fff967daae93b | False | UNKNOWN / 未作承重导入 |
| C088/PROOF.md | e35ad2fd99903c48b7f130e77b4e97f9ae209e5e | cca6a33e09dafe6bddbe5253c9d8611499cd84d286e34a31ac708bc44fb14083 | False | UNKNOWN / 未作承重导入 |
| C088/HIDDEN_DEFECT.md | e35ad2fd99903c48b7f130e77b4e97f9ae209e5e | 5c292a8ca4f0ae973a22eecdae541ee68b9122dab87bf1c8c663e0243f88b5ae | False | UNKNOWN / 未作承重导入 |
| T030/PROOF.md | f24a8c3ba546d59fd463e491d702b34c654845f9 | 61ccb38fbad8984ea548c3054be6674954f89b387d3bdb30a861a2d8e0796738 | False | UNKNOWN / 未作承重导入 |
| Pharos04/RESULTS_INDEX.md | 9165144472966408991b26514e9be1879c6cb4a4 | 5eeee8113b9defb5a74d333b01acd12977156013efd108cafd999d5d81b105ad | False | UNKNOWN / 未作承重导入 |
| Pharos04/ALL_SOURCES_LINKS.md | 9165144472966408991b26514e9be1879c6cb4a4 | c3d5781767f68d207b72870cd6a0d95258d6bb81fdd6e32b707990ef14cb9cab | False | UNKNOWN / 未作承重导入 |
| Pharos05/ACTUAL_GRAPH_24e75b775030b033.md | 6316f557012aa0283574e89a3b988aa0dbebc0c1 | 36ce67adfb103f5eeddf8ba658178eb77ec8e29fa8396855304455247d051cbe | False | UNKNOWN / 未作承重导入 |
| Pharos07/RESULT.md | 3c3eb34d8eac190e2b4cf119a7a26d3b14f79fda | f6dc42e9217b0ee1db07c6abcb436975b4bfb9560270607dc8fe351bb90cd51b | False | UNKNOWN / 未作承重导入 |
| Pharos07/RESULTS_INDEX.md | 3c3eb34d8eac190e2b4cf119a7a26d3b14f79fda | e52f6044c415303d0344b8d84cd602d563b6f398d4ed622b921b9c67f253b2af | False | UNKNOWN / 未作承重导入 |
| Pharos07/FULL_STAGE_OBJECT_INDEX.json | 3c3eb34d8eac190e2b4cf119a7a26d3b14f79fda | 8c46a6dacf7908088476e32f8ec3c654fa1d6821f77ee2376befa291bf1ca364 | False | UNKNOWN / 未作承重导入 |

## R002 later provenance additions (original gap notes retained)

SUP010 / runtime/RETRO_EXPORT_M004_RECEIPT.json records a genuine later export of M004's original native search: original event 2026-10-16T07:02:09.646Z, call_2b5447f3ed6d4f66a001ce65659f1e84; export 08:15:37.550585Z; 6747 bytes, SHA256 168fc13ff6b512651c3280e9caf5a45b3b154c4ac4411c3b7e749f2a53804b28. Root read the receipt inside cwd, not the external supervisor raw wrapper. This is actual original output recovered later, not contemporaneous saving or a replay. It imports no theorem.

SUP012 / runtime/RETRO_EXPORT_I_RECEIPT.json likewise records I's original query output: event 05:59:31.252Z, call_b3c2d5c9e7d74112a3dd2fa6d83d61da; later export 08:37:18.838544Z; 12592 bytes, SHA256 f36102189ba47e60de80a387ef046366638146dd00b8bfd10702cd6bb5015ed3. Its prior replay remains a replay. The full original wrapper remains supervisor evidence; root read only the supplied receipt.

L's reports were frozen before notification, but exact separate notification pre-saves were missing for two send_message calls: 07:28:31.601Z / call_29a2e7e1e7664c46a5fa96b4a1410102 and 07:34:25.032Z / call_9b4337719d0d4c45a3568c8ec477db9f. Report-freeze evidence does not fill this dispatch gap. No reconstructed text is offered. Root dispatch_013's transport formula mismatch and correction_014 are separately preserved. R001 missing early plaintext remains missing.

Root's new nested-operator search at the third-hour synthesis was displayed but not automatically saved before its exec isolate ended. runtime/M_nested_native_search_013_VISIBLE_TRANSCRIPTION.json is labelled a MANUAL visible transcription, not a byte-exact original return, and may contain transcription differences; it is not accepted source evidence. No theorem was imported. Subsequent cross queries were saved directly as full returned objects in the same exec as their calls. Any later actual export must be labelled later export, without rewriting this note.

## Additional actual reading and transfer use

Root subsequently fully read R001 C/EXPOSED_GEOMETRY_DRAFT.md, ACTIVE_FILLED_CELLS.md, ROOT_TWO_PHASE_CONTACT_001.md and ROOT_ERRATA_001.md again for M012/M013. The full geometry, source, finite exposed-vertex and hidden-field distinctions are reused unchanged. This replaces only earlier limited-reading status for these exact files; their historical theorem status is not promoted.

Root fully read X1 drafts 009--018, N2b 001--005, X2's complete Hardy split and branch cocycle, and M011's complete center-change proof. New formulas are separately labelled author research or exact scoped nonauthor audit. Mathematical reading hashes/ranges are in runtime/M_READING_LEDGER.jsonl.

Jarnicki--Pflug arXiv:math/0102136v1 was downloaded and its complete eight pages read for M013. Theorem 4's full 1991 proof was not acquired, so the classical cross extension theorem is NOT imported. M013/M014 directly prove only the stated relative-subharmonic barrier and test its displayed sublevel. This is UNKNOWN for full external proof migration, not D0 accepted cross extension.
<!-- R002 final provenance supplement; prior records preserved. -->

SUP016 最终来源补记：第三小时 root nested 查询的原始清晰工具输出已由监督者后导出。原事件 2026-10-16T08:39:24.930Z，call_c60a664a9a894e48b96dc6783b2248fa；导出时间 2026-10-16T09:05:01.522444Z；15197 字节；SHA256 92ab2ef4de499ca407bda18eb89db435aa192febb38e503b289e3339e41175ed。主控完整读取当前工作区 runtime/RETRO_EXPORT_M013_RECEIPT.json 与 SUP016；没有读取工作区外原始导出。手工转录不等于原返回，后导出不等于同期保存。本次实际用途仅为来源完整性补记，未导入检索所得定理；数学转移分类 UNKNOWN / NO_THEOREM_USED。

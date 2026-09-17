# GOAL20B / V2：恢复数学研究，网页版导出，本地发布

## 用户的问题与本批回答

用户已经完成本地批量上传和网页导出约定，要求继续攻克原远场唯一性问题。
本文件是下一批20次研究回复的完整启动合同，替代旧GOAL20B中尚未执行的启动与直接GitHub写入安排。
已接受的“网页研究／导出增量ZIP—本地唯一发布者—GitHub回读”约定继续生效。
本文件不撤销旧数学，不启动归档恢复，不要求用户再批准每个局部引理。

## 1. 启动状态：输入已经恢复，不能被旧NOT_PUBLISHED挡住

```text
CAMPAIGN_ID = WEB-B01-GOAL20B-20260916
PROMPT_VERSION = V2_EXPORT_ONLY
TOTAL_RESEARCH_REPLIES = 20
INITIAL_MANUAL_RESEARCH_REPLY = 1
MAX_AUTOMATIC_FOLLOWUPS = 19
EXECUTION_MODE = WEB_CHAT_RESEARCH
LOCAL_RH_ACTION = NONE
WEB_GITHUB_MODE = READ_ONLY
PUBLICATION_OWNER = USER_AUTHORIZED_LOCAL_GIT
REPOSITORY = ddd99-debug/single-far-field-root
OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94
OUTPUT_ROOT = research/WEB_B01_RELAY_20260913/
COORDINATOR_READ_HEAD = bdc5b66b35475e3b9ff58c4ebe64ab176985a286
VERIFIED_DATA_COMMIT_RECORDED_BY_RECEIPT = eda206f4b266806c2687d5b7bf6786d12ba5ea28
READINESS_PATH = research/WEB_B01_RELAY_20260913/RECOVERY_GOAL20_20260916_v002/READINESS.json
ACTIVE_INPUT = research/WEB_B01_RELAY_20260913/WEB-B01-R026/v033_goal20_final_continuous_checkpoint/
```

协调者已从固定提交读到新READINESS：PROOF_TEXTS_COMPLETE=true、NEXT_CAMPAIGN_REQUIRED_INPUTS_COMPLETE=true、1140/1140原版本文件匹配、1291/1291非ZIP内容匹配。这里是原20轮文件恢复范围，不是全项目所有历史材料齐备或数学认证通过。

只做一次短启动读取：实际HEAD、新READINESS、ACTIVE_INPUT下的HANDOFF/RESULT及本次需要的INPUT_FILES。若HEAD已更新，先辨认只是发布元数据还是确有新数学，再冻结本批实际输入；不能无说明地混用移动HEAD。
原PR说明、旧ARCHIVE_RECOVERY目录、根LATEST/HANDOFF及原版本中的NOT_PUBLISHED是旧快照，不能覆盖新恢复收据。不要再启动00_PUBLICATION_RECOVERY，不重新核验20包或1291文件，不用前几轮消耗在权限／通道／历史审计。

网页若已经有原字节，按哈希复用。只缺本次确实承重的输入时，读取对应原文件；不能用摘要、同号异稿或假数据代替。未使用的其他历史缺项不阻塞本批。

本批尚未启动时，本次实质研究回复计1/20。若实际已开始GOAL20B，则保留其已用计数，不重置。工具调用、上传收据确认及纯文件传输不计数学轮。

## 2. 终端合同：目标不降级，构造存在性不作假设

先固定同一个k>0、d∈S²。原入射为p_d(X)=exp(i k d·X)，系数严格为一。
优先构造两个不同的非空有界声软障碍物D_-、D_+，单侧C∞边界、连通外域，并构造同一个真实总场U=p_d+s。
对嵌套构造，须closure(D_-)⊂D_+，且

    (Delta+k²)U=0 in R³\closure(D_-),
    U|partial D_-=0, U|partial D_+=0,
    s满足真实三维Sommerfeld出射条件。

须保留全边界、全空间、全部模态，准确推出同一完整复远场。闭式曲面不是必须；有完整存在证明的迭代定义、构造性解析证明或覆盖所有尾项的计算辅助证明均可。

嵌套、轴对称、解析径向图、谱二重、源窗口、259维Schur、截点128均只是当前路线，不是原猜想的附加假设。对同一固定k,d的其他合法不同障碍物反例，或覆盖原charter全部障碍物的一般唯一性证明，同样是终端候选。严谨排除一条路线不等于证明全类别唯一性。

沿用辅助源时须保留

    q_(u,z)=a_inc+(u+i/10)b_inc+z p_d,

u实、z复，a_inc、b_inc、源中心、尺度与真实球函数规范取实际冻结原文。
混合源精确双零壁是中间成果，不能冒充纯平面波。可用源紧化

    alpha_s=(1+u²+|z|²)^(-1/2), Uc=alpha_s u, Z=alpha_s z。

纯平面波方向须alpha_s→0、Uc→0、|Z|→1，且几何合法、不同及散射极限成立。参数发散或除以z本身不删除辅助项。无证地要求参数处处单调也不允许。

## 3. 正确承接第一批第20轮，而不重跑整个项目

主动读取已经补齐的原版v033_goal20_final_continuous_checkpoint/RESULT.md、HANDOFF.md、README_REPLAY.md和INPUT_FILES.json，再按需读其父证据。

原版主干状态：
- 当前具体配置仍是第9轮由原无限算子定义的下降端点；内迹精确零，外迹严格非零。不能用有限生成中心或区间中点替换它。
- 第1轮的新混合源小参数分支是保留的作者候选；其定性存在半径未被量化到当前指定幅度。
- 原本地完整混合高块截点N=128，继承逆界22.318；完整有限相容系统为259维。这些值只能在其本来的归一化、目标和输入范数下使用。
- 第18轮已有有限有理Schur候选、X/Y/x_f/Rhat与权；数组逆不是连续物理Schur逆。
- 原第20轮已证明内侧相位积分圈、完整正负Laurent混叠和输入尾估计，但没有真实节点误差epsilon_node的接受，也没有完整物理S_stat包围。
- 完整Schur、当前DF逆、联合非线性收敛和原平面波终点仍未完成；不是只差独立审查。

其他远端异稿（如v029_goal20_coupled_high_block的N=65536/5.05及v033_goal20_continuous_tail_closeout的实子午矩）仍可作为候选工具，但必须读其原文，证明需要的对象、归一化与算子对应；不拼接不同稿的数字或证明状态。

## 4. 本批近期里程碑：完整物理零，而不是继续单独准备证书

保持20轮自主研究。优先完成一个明确、完整、可复核的混合源精确双零壁记录，或取得严格超出旧定性范围的实际零区间／继续性定理。它是终端路线的近期里程碑，不是新终点。

取得后立即利用剩余轮次继续：相邻实际零区域、源端点的趋近、全局退出控制，或更直接的终端机制。不等协调者重新分配下一条引理。

当前计算路线可用，但不强制：真实Schur及右端闭合→合法非线性邻域内的精确零→继续实际零集。
若现配置病态或成本不合理，可改变预条件、积分表示、精度分配、坐标、合法参考点或研究机制。不能以沉没成本锁死在259维、某个百万尾截点或某个指定幅度。任何替代均须准确对应原物理目标。

### 4.1 采用当前Schur路线时，按总误差选择工作

统一输入／输出范数、缩放、物理幅度和实际端点后，保留

    M=[[L,B],[C,D]],
    r=C-DX, s=B-YD,
    S_stat=L-BX-Yr,
    S=L-BD^-1 C=S_stat-sD^-1 r。

取候选hatS及有限可逆预条件R，实际认证

    eta_array = ||I-R hatS||,
    eta_center = ||R(S_stat-hatS)||,
    eta_feedback >= ||R s|| ||D^-1|| ||r||。

这些量的真实上界总和<1是一项充分可逆性条件。可用更锐的结构化包含；不能省略eta_center，不能把继承常数与另一个版本的范数相乘。

右端同时保留

    r_f=f_H-Dx_f,
    f_eff=f_L-Bx_f-Yr_f-sD^-1r_f。

先定位主导误差及剩余接受余量，再决定节点数、截点和精度。少做不能改变总接受条件的尾界优化。保留段连续系数、真实S_stat、原源高行、物理幅度高反馈、真内Dirichlet校正、真实外根、生成中心到真实端点的转移均须处理。

原内侧圈积分与远端实子午矩可任选或提出更好的合法入口，但不要求双重重做。有限节点／单列误差不能冒充单位无限输入上的算子误差。大尾截点不要求生成同阶稠密方阵。

### 4.2 从线性证书到实际非线性零，不能省第二步

在真正合法的同一Banach球内，可使用

    eta=||A F(xbar)||,
    q(r)>=sup_(x in closed ball)||I-A DF(x)||,
    q(r)<1, eta+q(r)r<r。

还须A的单射性或等价机制，保证不动点对应F=0；整个球的真实几何、场、源关系和有限失配恢复均须合法。
若同宽非线性空间不成立，则使用完整匹配解析尺度迭代，证明可和宽度损失与极限物理性；不要为套普通收缩擅自删掉损失。

始终保留非零残差下的

    V_M-E e_M-(DE)[h]r_M,
    g'Dmu, (Dw)g, DB/DQ,

以及实际源—几何混合项。高块可逆、谱保持、中心可逆、小残差、下降均不单独算F=0。

## 5. 自主研究纪律：20轮推进一个目标

不要把20次回复预先切成20条独立小引理，不以每次都新建版本或多写文件作为目标。一份重要证明可以持续多轮。

第5、10、15轮在正常研究末尾简短检查：当前具体未闭义务是否减少？总误差/真实值域是否变得可接受？有无新精确零或新的物理继续范围？下一步用什么新信息？不要求人工确认，不因轮号到达而打断有效推导。

若连续检查只有更小尾或同义归约而没有改变总门，主动比较另一项具体可检验的数学机制。不是凭“未解”停止，也不是强迫制造成功。反驳错误候选时保留完整适用范围及仍有效部分。

非作者独立审查、Rethlas、Horizon、Lean只有真实运行才可登记。网页版多轮自审仍是作者自审；条件证据不得升级为无条件结果。

## 6. 固定交付模式：网页不写GitHub，不重建发布器

网页只通过已连接GitHub读取实际资料，不调用create_blob/create_tree/update_ref等写操作，不更新PR正文，不处理凭据、安装CLI或启动本地RH。

每个研究回复保存实际新增文件。成型成果，以及第5/10/15/20轮，生成一个供用户下载的增量ZIP，使用已成功的本地local_publish.py协议。首轮即可在增量中刷新六个允许WEB入口里的必要项，消除旧NOT_COMPLETE造成的误导；不能改写旧版本中的历史状态。

增量ZIP根为PUBLISH_MANIFEST.json，其余成员按最终仓库路径存放。清单例示：

```json
{
  "format": "WEB_GIT_PAYLOAD_V1",
  "repository": "ddd99-debug/single-far-field-root",
  "branch": "author/web-b01-relay-20260913",
  "batch_id": "GOAL20B-20260916-checkpoint05-v001",
  "files": [
    {"path": "research/WEB_B01_RELAY_20260913/GOAL20B_20260916/checkpoint05_v001/RESULT.md", "bytes": 1234, "sha256": "此处必须换成实际计算的64位小写SHA256"}
  ]
}
```

例示大小/hash不是实际清单；实际清单须恰好覆盖所有非目录成员，唯独不列自身。不要把本任务提示词的格式例示直接当成可发布包。输出目录可采用上述新GOAL20B命名空间，或其他未使用的授权版本路径，但整个批次统一、原字节不覆盖。

允许更新的根入口只有LATEST.json、HANDOFF.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、CURRENT_CHECKSUMS.sha256、PUBLICATION.md。本地发布明确使用--allow-index-updates。新LATEST可以指向同一个包内必定一同发布的新RESULT；在实际回读前只能写EXPORT_READY/PUBLISH_PENDING，不伪称PUBLISHED。

每个包至少含完整新增证明、HANDOFF、必要代码/证书/原输出及准确依赖路径与hash。旧不可变证据直接引用，不递归装入所有旧ZIP。不用摘要或hash代替尚未保存的真正必需输入。单文件大小遵守既有发布器校验，不改变工具规则。

不得包含凭据、token、cookie、.env、浏览器数据、模型进程控制面或可重建无关缓存。包内只有用户授权的WEB根内容。

用户按顺序将增量包交本地唯一发布者。一次导出之后可以继续研究，不因等待用户下载／机械push每次停止；若当前输入丢失、无法保存或上下文可靠性出现真实风险，再请求接手。不要并发写同一分支，不倒序导入旧checkpoint覆盖新入口。

本地发布完成后，actual data_commit与readback收据是发布事实。没有拿到收据不要写“上传成功”，没有研究工具执行不要写“认证成功”。不启动后台watcher、自动下载或另一个传输项目。

## 7. 结束、停止与计数

第n次实质研究回复末尾明确：

    CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
    CAMPAIGN_ROUND=n/20
    WEB_SESSION_STATE=CONTINUE

阶段性候选保存后继续，不默认回交决策。若完整终端候选出现，先完整自审并保存，然后请求真正独立审查；该审查未发生时状态不得写已最终通过。

第20轮或真正需要人工处理时，先保存完整RESULT/HANDOFF、可恢复状态和符合协议的增量包，再单独以最后一个非空行结束：

[[AUTO_CONTINUE:NEEDS_USER]]

只有原终端及所要求的验收确实完成，才能使用[[AUTO_CONTINUE:DONE]]。不输出含混的[[AUTO_CONTINUE]]。模型计数不是浏览器强制控制；刷新、重复请求和发布操作不重置计数，不自动开启第21轮。

现在开始本批第1轮：短读已恢复的准确输入后实际推进证明或计算，不只返回计划，不重新执行上传恢复任务。

# C111 / T016：新增证明与独立审查补读

固定归档：35219379611d7b9d278a77239e939e99072511fc。准确目录为 topology_T016/packet001，不是 review_packet001。

## 结论

这是有实质内容的旧局部正面结果：完整种子的兼容性行列式在整个 I=[0.08,0.09] 上有严格统一负导数界，因而存在唯一简单根、两种相位，并在原 C105 section 内产生恰好两条局部解析零控制分支。它还支付了该 section 自身产生的完整物理残差校正，不能只概括成“又一次形式闭合”。

精确界是 N>108 以及 -14,655,747<F'(u)<-4,876,522；配合完整无限系统的两个端点符号给出唯一简单根。D_lambda(c/t) 的行列式恰为 F'，其种子欧氏逆范数小于0.1，局部不超过0.2。这里的矩阵已经消费完整无限高模式逆，不是有限物理截断的行列式。

COLLAR_LEMMA 使用真实分离流体区、完整 CFIE 核、实际法向/面积、共同复参数邻域及两极可去坐标，建立同一固定正解析宽度中的响应列 Gamma。它没有从H1参数解析性直接偷推空间解析性。归一化球谐与未归一化Legendre权重的换算正确；Y没有被等同于物理无权L2。

真实物理关系为 R_phys=-Gamma c，且 a_Gamma|c|≤||R_phys||Y≤b_Gamma|c|。有限校正直接取已证section的实际零控制根：几何/中心代价O(E)，参数/源/完整场代价O(E/t)。源/场在t=0已有lambda依赖，不能错误乘上几何的t因子。离开零态时 (D Gamma)d 和完整源/场/几何运输项均保留。中心由真实重心恢复一次，居中行是∫x3 h/Vol(A)，没有沿用旧的居中x3-z错误。

## 必须保留的范围

两条分支和校正只在 OLD SECTION 内成立，仅处理 section-generated residual；不是任意Y残差或任意壁对的右逆。t<1时辅助入射(1-t)q_z仍存在。旧弧像落到解析t图不改变旧弧自身的分歧参数，也不证明此前有限S_base落在新缩小邻域。没有新的受保护t区间、纯平面波近根、纯平面波端点或一般CB/SC结论。

## 实际审查与服务

本次新增精确取得并全文读了R1/REPORT.md和R2/REPORT.md。两者都独立判为PROVED，明确不是service/root/形式化的验收。两者确实重建全部承重数学并在各自新目录复现所需两个新证书；原大C095证书仅读完整算法/输出，不重跑。R2保留了子进程EPERM及自身checker表示错误，修正的是检查器，不是候选证明。

两份报告均把221KB C105 omnibus列为PARTIAL，只消费实际所需的公共参数解析、域/源/中心/因子化部分；未用旧弧选择和历史回执。此准确读级是优点，不能改写成“全部历史逐字全读”。

本轮已亲自比对 statement、proof、collar 和R1/R2报告共5个SHA256，与REVIEW_COVERAGE公布的绑定全部一致。新的全部取源Git blob SHA亦重算一致。服务 ACTUAL_RETURN 实际只有 isError=true，文本为批准策略阻止工具调用；CALL_BINDING明示 mathematical_verdict=null、service_acceptance=false、backend_execution=NOT_ESTABLISHED。因此绝不能登记成服务通过。

## 本次阅读边界

已全文读新STATEMENT、26KB PROOF、10KB COLLAR、DEPENDENCIES、REPRODUCTION、REVIEW_COVERAGE、两份完整审查、SOURCE_BINDINGS及服务返回/绑定。C095旧依赖由uniqueness_strategy此前完整重建；我没有再次全读全部C105 omnibus，没有下载全部新证书源码/180KB输出，也没有重跑Node。报告中的旧执行是归档记录，不是我现场观测。

原始新增取源：fullhistory_c111_review_sources001.json。核心证明精确来源仍在fullhistory_c065_121_sources_batch11/12.json，未重复复制。机器补充记录 FULLHISTORY_C111_PROOF_SUPPLEMENT.json 包含精确statement、ref/path/Git SHA/SHA256、假设、结论、读级和全部审查/服务限制。早期/B01/aux的250原件与51claim冻结稿未因这项补读而改动计数。

# WEB-B01 HANDOFF — R026 / v002_reciprocal_symbol

BATCH_INPUT_HEAD=299a664d01ee57c4f59fc079e01ba197608c5e6b
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
CANONICAL_PROMOTION=NOT_PERFORMED
ORIGINAL_TERMINAL_A_B=UNRESOLVED

## 同一承重段的净推进

R026/v001 的完整 Jordan 零图不重证；其好圈前件现在有坐标正确、实际数据域内的有限喷射入口。R025 的 Phi_j=w/R_j(x(w)) 将外叶角环域共形双射到实倒数径向星形曲线 Sigma_j=e^(i theta)/R_j(cos theta) 与 K 圆之间。完整原像计数证明这个全域识别，不使用旧共形 Q。两壁嵌套给 Sigma_+ 在 Sigma_- 内。

原源固定且 F=0 时，实际径向系数 b_j=partial_r U(R_j,mu) 全纯。完整径向导数为 -E(b_- k_-)+b_+ k_++源响应；非零残差的切向/移动输出项不删。真实相位符号 D_r(zeta) 使用同一个 Psi_j=x o Phi_j^-1，不随圈重定义。

两轴 zeta_e=epsilon/R_-(epsilon) 位于内星形曲线上、外倒数环域内部。nu_e=Psi_+(zeta_e) 因而是已合法 O_+ 内点，epsilon*nu_e>1。无需另取远复域或原核绝对估计。Psi_-'=0、Psi_-''=epsilon R_-^2、Psi_-'''=3R_-^2(epsilon R_-'-R_-)。

若两侧实际 b 的共零阶分别为 m,n，先按真实证据消因子，再测外向量的 Wronskian W。W!=0 => ord D_r<=2m+n+1 => D_r 非恒零。另有三阶必要式 H_+'''-3(R_-'-epsilon R_-)H_+''=0（恒等退化时），用于首阶门为零后继续检验。此处 H_+ 是约化实际相位商经 Psi_+ 的复合，不是任意赋值函数。

在任意紧合法 K' 区间 (1/c,K)，非恒零性给可选好圈。正常单位存在处 Delta_normal=kappa_- kappa_+ D_r，kappa=sqrt(J)/R，单位绕数零；故正确识别同域指数。两好圈的指数差精确为负的中间 D_r 零数，不直接搬运旧 +2。

复 J 无零并非径向完整图所需：以 b_j 的真实径向评价替换旧正常乘子后，Dirichlet逆、相位层、余项及有限加边的尺度证明不使用复 sqrt(J)。这不表示正常算子在 J 零处仍有定义，也未认证一个新的、具有这种退化的物理零点。

## 第一未证步骤

尚未在未知远处精确记录上认证任何新 b_j 喷射或其非零性。没有证明 D_r 普遍非恒退化。新判据通过时可接已有 R026 完整有限图，但 c_fin=0 仍需全部满足；没有新源零点、未知分量穿越、全局取向或终端预算。

下一任务只为具体原源精确记录取得第4--5节真实内点喷射及严格误差，或从 PDE 排除所有这些必要条件同时成立。临界共零的阶数不得由近零数字猜测；必要时直接在已合法好圈上作全圈认证。未知域不存在时仍不先测符号。

## 证据与发布

RESULT、verify_reciprocal_symbol.py、run1全部raw、stdout、INPUT、REPLAY、SOURCES、作者复核及四份准确前件全文冻结。新脚本仅做18个轴反函数/对合和18个消因子行列式的有理检查，不是实际PDE值认证；旧脚本、本地RH和独立审查未运行。

分支成功状态见本版本外 publication_v002/READBACK.json；仅blob/tree不算发布。R026/v001及其他旧稿不覆盖，R015活跃选择不变。发布前单独回读HEAD；发现并发先保全，非强制增量。历史依赖归档完整性仍为false。

WEB_SESSION_STATE=CONTINUE

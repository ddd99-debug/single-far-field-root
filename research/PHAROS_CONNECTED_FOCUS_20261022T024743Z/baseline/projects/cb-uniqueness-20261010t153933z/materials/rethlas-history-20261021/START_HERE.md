# Rethlas历史接续入口 — 2026-10-21

这是来源材料，不是新的Pharos事实图。两项目各有本地副本。

- `BRANCH_HEADS_AT_LAUNCH.tsv`：174分支的固定提交；`repository.git/`是全refs与commit/tree历史的本地镜像。blob按需读取，未谎称全部证明已下载或已审查。
- `SOURCE_BYTES_MANIFEST.json`：已取到原始字节的来源、提交、git对象、SHA256与本地路径。1796以上源条目包含重复冻结副本，不以文件数量计成果。
- `SCOPE_LEDGER_AT_LAUNCH.csv`：运维接入时核对的范围与剩余审计。它是来源筛查，不是独立证明认证。
- 二维首先读 `snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/REPORT.md`、`RESUME.md`、`PROOF_INVENTORY.md`和`REVIEW_SCOPE.md`，再按承重依赖全文读证明。R001—R017都有固定分支，不从零重演历史。
- 三维首先读旧项目本身的ROUTES/最新检查点及本目录旧快照，再读`snapshots/3D_ROOT_C158/prompts/RETHLAS_C158_ALL_SCALE_FREQUENCY_COVER_20261021/ASSESSMENT_AND_DECISION.md`和`SOURCES.md`。新旧C135—C158尚须main逐项比较。
- `snapshots/3D_CARRY_*`保留C157准确证明、真实接受/复算范围及C155等来源；C157实际参数范围以原STATEMENT为准。
- R017作者分支只含任务入口，实际交付以已固定的root分支冻结正文为准。分支名称不能替代来源审计。
- 二维旧约定为`s=e^(i*pi/4)e^(ikr)F_old/sqrt(8*pi*k*r)+O(r^-3/2)`；本项目极限定义对应`F_new=e^(i*pi/4)/sqrt(8*pi*k)*F_old`。使用恒等式/范数常数前须以完整Hankel原文核对换算。同数据的等式不受这个固定非零因子影响。
- C158实际进程已在Windows发现（controller及数值lane），保持其他研究状态；Pharos不复制其当前A158任务，也不接管它。后续成果如需导入，另建新提交快照，不改本次固定清单。
- 只读获取原件：`git --git-dir materials/rethlas-history-20261021/repository.git show <固定commit>:<原路径>`。原件不在已预取blob时，Git可通过既有gh认证按需只读获取；不得push/发布。无需访问另一项目或Windows研究工作区。
- `preparation/`保留上次方案，里面“未授权启动”等语句仅描述准备时状态；本次真实授权见`../launch-20261021/USER_AUTHORIZATION.md`与当前专家指导。旧Rethlas运行指令、时钟、双轨构造、Goal UUID和自动化均不是本次运行合同。

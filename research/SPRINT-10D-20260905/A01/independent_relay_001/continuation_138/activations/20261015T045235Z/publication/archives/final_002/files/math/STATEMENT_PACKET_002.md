# C138 unrestricted T_sph — statement packet 002

Status: AUTHOR_CANDIDATE for a fresh independent native review. This is a new packet; the correct review of packet 001 covers only its restricted algebraic-patch theorem and is not a verdict on this candidate. RH_MODE=RETHLAS_ONLY.

## Exact theorem to review

For every k>0, d in S^2, a>0 and c in R^3, fix the incident field p(x)=exp(ik d dot x) with coefficient one. Let D be any bounded C-infinity admissible CB sound-soft obstacle with connected own exterior G_D=R^3 minus closure(D), with c in D and closure(D) compactly contained in B_a(c). Then the complete complex far-field patterns of D and B_a(c) for this same incident field are unequal.

There is no star-shapedness, convexity, analyticity, low-frequency, spectral simplicity, near-sphere, concentricity or radial-graph hypothesis on D. All boundary components are included. This is the specified sphere-versus-strict-inner-obstacle subcase T_sph, not general N/CB uniqueness.

## Exact field used in the proof

For A=ka, t=k|x-c|, z=k(x-c) dot d and mu=z/t, the continued sphere total field, after removing only exp(ik d dot c), is

    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    B_A(t,z)=sum_(l>=0) a_l(A) Q_l(i/t)P_l(z/t),
    a_l(A)=(2l+1)j_l(A)/h_l^(1)(A),
    Q_l(w)=sum_(m=0)^l (l+m)!/[m!(l-m)!](w/2)^m.

Every angular mode and the complete outgoing tail are retained. The formula is holomorphic for complex t!=0,z and agrees with the complete C059 punctured-space continuation on real arguments. It is not a physical evaluation through a solid or through the center.

## Carrying lemma included in this review

Let C be a nonempty closed connected pure one-dimensional complex analytic subset of C_mu x C*_t. Suppose |t| is bounded on C over every bounded mu disk and for a finite L>0,

    |Im((mu-1)t)|<=L(1+|mu|) on C.

Then t is constant on C. Neither proper projection, finite global sheet number, a meromorphic radius graph nor exclusion of t->0 ends is assumed. The proof supplies a disk maximum principle whose comparison functions vanish at those ends, a tanh comparison and a subharmonic fiber envelope.

The exact two correlated common-zero equations for W_A(t,mu)=V_A(t,t mu) and its holomorphic conjugate supply both hypotheses of this lemma. The proof also includes the construction of the required closed pure-dimensional component from the physical wall germ, entire-wall axisymmetry with all q zeros retained, local analyticity derived at a regular point, and the full-degree C059 argument forcing any positive constant zero radius to equal A. These are claims to be checked together in the fresh review, not assumed from packet 001's acceptance.

## Review and scope boundary

The author has not invoked verification. The outer coordinator controls the one independent native review after this packet is frozen. At freeze T_sph remains unaccepted pending the actual new verdict. No global novelty, general N/CB result, formalization, or final nonauthor adjudication is asserted. Failure of this candidate would leave the actually accepted packet 001 restricted result intact.

## Original complete task text

The original input follows verbatim for lineage. Later native coordinator dispatch restrictions prohibit Git writes and Horizon in this author lane and preserve the original T0 and hard end; those operational restrictions override the earlier operational clauses below. The mathematical target is unchanged.

执行一次新的 Rethlas C138 非微扰困难研究。先把本条完整指令
保存为本轮 TASK.md，上传私有仓库
ddd99-debug/single-far-field-root 的独立 author/* 分支，
固定提交并远端回读。网页侧没有声称已上传。
检查C138是否已存在，避免覆盖、回滚和重复启动。

前件：
C137最终99e34bc1c748dda09f0130ed9220dc87be4813da；
数学包2dfff15a748aa5edb03ecf25a8441615b9790d42。

读取数学包中
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/
下的FINAL_RESULT.md、STATEMENT_PACKET_002.md、
DEPENDENCIES_PACKET_002.md、ACCEPTANCE.json及RESULT_INDEX.md；
只对实际使用的前件读取完整证明，不重复验收C137。

唯一主目标T_sph：
固定任意k>0、d∈S²、a>0、c∈R³和原p=e^(ikd·x)，
证明球B_a(c)与任何满足c∈D、closure(D) compactly contained
in B_a(c)的合法CB内障碍D，不具有相同完整复远场。
D不假设共焦、近球、星形、凸、解析、低频或简单谱。
这是一般N中的非微扰子类，不是一般N/CB的等价替代。

复用并核对旧C059的完整球响应与去中心解析延拓：
ref=e033c81f139f572fd8e09969dd8c5fcd89bba31f；
目录
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/。
读取S.md、P.md、必要时P_BODY.md及真实接受/依赖记录。
旧结果只排除不同同心球整迹，未排除任意非同心整壁。

令r=|x-c|、mu=(x-c)·d/r，完整球总场为
U_a=e^(ikd·c) Σ_l≥0 (2l+1)i^l
[j_l(kr)-j_l(ka)h_l^(1)(kr)/h_l^(1)(ka)]P_l(mu)。
保留全级数、所有出射项及导数尾控制。
同远场时，Rellich及G_D内唯一延拓给U_D=U_a，
因此U_a必须在整张内壁为零。
c∈D保证所用延拓区域不含中心奇点，不删除这一前提。

先核对几何约化：
U_a绕d轴不变，在假想零壁上
0=X_dU_a=q(X_d,vec·nu)。
q不在任何开壁片恒零，故旋转场处处切于完整壁，
内壁轴对称。保留临界点、轴端点和非径向图；
不能进一步假设壁是球、星形或零模简单。

真正主攻：
利用这一指定全模态场的径向系数及角相位相关性，
排除0<r<a中的共同实零集合产生包围c的完整闭壁。
可研究共同解析因子、完整闭合零曲线，或独立的非零配对。
不把级数重建、轴对称约化、同心迹非零、定性开放性
或一般光学恒等式计作新增排除。
不预设点点非零、所有零点横截；孤立零点不是反例。
不把有权轴对称方程当作二维无权Helmholtz，不改入射。

使用简化Rethlas证明—原生独立验证—修补循环。
最多三个活动模型角色，包含ops、helper、verifier和Horizon；
最多一个原生核验在途。
新承重定理冻结且本机权限实际允许时，可调用已有
Archon Horizon；不升级重装，不用隐藏假设形式化困难目标。

本轮最多四小时，从首次处理本授权、上传准备或阅读之前
登记唯一T0。约90分钟合流具体公式和首缺口；
没有定理不默认停机，继续处理有依据的具体难点。
约180分钟优先冻结成熟对象；240分钟停止全部模型活动。
同轮已活动则继承时钟；旧Goal、Pharos和旧定时任务不恢复。
遵守真实额度、权限和更早硬限制，不以耗尽额度为目标。

实质成果和终场增量上传GitHub，给固定证明、依赖、
真实审查状态、全索引、哈希及远端回读，不只给本机路径。
保护main、C064、canonical/control、原分叉、PR91和旧冻结包。
截止后仅非模型工具处理已有字节，不自动开启C139。

先给真实启动回执和任务固定链接，再开始本轮推导。

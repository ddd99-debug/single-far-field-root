# 真实压力与移动双壁的核对索引

以下按证明依赖阅读，限本分支作者结果。独审状态以主任务索引所列的实际送审稿和回执为准。此前 HE 及其前件在主任务 review-block-pair 的整稿中核查。其正确回执不能覆盖后列新稿。

* HE 的 (HE.1) 定义了两组真实射流读数。在指定方向测量 $d_n=[q^{n-1}(\log q)^0](P_Q-P_E)$，取每个偶数 $n\ge2$。另取 $e_n=[q^{n+3}\log q]P_E$，$n=6,10,\ldots$，加上 $e_2=[q]P_E$。每组为两个实分量。$\Sigma$ 在每次真实变动后随当前外包络确定，保持同一指定纯波和已固定的尺度与法向约定。压力传递所需的早期读数见 HT，那里不需要 $e_2$。
* `edge-prefix-threshold.md` 的 HT 使用 HS、HE、FC、PD 及真实 Robin 耗散公式。若实有统一先验和 signed 图复半径 $R$，满足 $MR^2\le C$，而 HT 列表中整个前缀已达误差容限，则全压差及 $\sqrt\Phi$ 上界含 $\exp[-c\min(M,K,S)R]$。$K$ 是角频率截止，$S$ 是缩放后容差的对数指数。
* `edge-angular-growth.md`、`edge-angular-contour.md`、`edge-angular-transfer.md` 依次为 HW、HJ、HQ。对同一固定 SN 成员实现 $K=\lceil M^\sigma\log M\rceil$ 的任意固定比例后段，精确保持同一截止的先前读数。用较小复圆分离两相，再用真实活动环带和非线性球支付。
* `edge-moving-block.md`、`edge-moving-separation.md`、`edge-moving-payment.md` 为 HD、HI、HV。可取满足 $(\omega')^2-\omega\omega''\ge c>0$ 的低阶方向。对 $a=(n+2)/6$，$\omega v'+a\omega'v$ 的平方积分给出高阶强制估计。由此可在当前活动环带上直接分离两相，先付较短区间后在同一实体逐次扩展，后续各步准确保留已实现的零读数。各步重解真实外场、重调完整双重谱。这一版从 $J\asymp M^\beta$ 开始。
* `edge-moving-start.md`、`edge-moving-retention.md` 为 HX、HY。取 $\sigma<1$ 充分接近 $1$，$l_M\to\infty$ 且 $l_M=o(\log M)$，$K=\lceil M^\sigma l_M\rceil$，$J=2\lceil C_0 K/(2\log M)\rceil$。最终半径 $R=c_0M^{-\sigma}$，故 $JR\to0$，$KR\to\infty$。扩展上端依次为 $2K,4K,\ldots,M$，每一完成层实际支付自 $J$ 至其上端所有相应读数及两实分量的 $0,\ldots,K$ 余弦频率。$2\le n<J$ 时频率至 $\min(K,\lfloor M^{\sigma-\tau}\sqrt n\rfloor)$ 的读数精确保留初值。这里 $0<\tau<1/16$ 先取定，$\sigma$ 可依赖于它。所有较低读数的整角变化按 (HD.2) 缩放后为 $O(e^{-3K})$，各固定实光滑阶的变动总费用也至多为 $C_a e^{-3K}$。
* `edge-moving-gap.md` 为 HZ。可把精确保留的先前读数改成规定的指数小增量。还必须检查初始几何如果实已具备完整早期角频带的 HT 容差，它在较大初始盘上本身就可能给出更强的全压差界。HZ2 直接给出这个推论。

每个 $M$ 都从同一固定成员重开一个有限序列。序列内的扩展次数随 $M$ 无界，但只改变越来越高的读数。没有把这些有限序列接成 $\Phi\to0$ 的无限真实下降。还缺能对 $n<J$ 的初始物理误差提供 (HT.3) 全部所需频率和统一先验的构造，或绕开这一条件的物理机制。SN 逐个有限阶的可解性没有给出随 $J$ 变化的相应半径与成本控制。

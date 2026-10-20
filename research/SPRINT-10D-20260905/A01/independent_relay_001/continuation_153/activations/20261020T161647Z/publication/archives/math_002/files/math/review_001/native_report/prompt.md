Run_id: 20261020T165812Z_85d92e266bfe. Statement: # C153 qualitative physical high-frequency theorem — candidate

AUTHOR_RESEARCH; frozen for independent review, not accepted or self-verified.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

## Fixed objects and hypotheses

Let
\[
 K=\{x\in\mathbb R^3:\textstyle\sum_{j=1}^3(x_j^4+x_j^2)<1\},
 \qquad D_\rho=\rho K,\quad
 \Omega_\rho=K\setminus\overline{D_\rho},\quad 0<\rho<1.
\]
Fix the original \(\delta\in S^2\). At every comparison the two obstacles
use the same positive real \(k\), the same \(\delta\), and the same
coefficient-one incident wave \(p(x)=e^{ik\delta\cdot x}\).
Let \(U_B=p+u_B^s\) be the actual exterior Dirichlet total field, with
outgoing scattered field and complete complex far field
\[
 u_B^s(r\theta;k,\delta)=r^{-1}e^{ikr}A_B(\theta;k,\delta)+O(r^{-2}).
\]
Normals point out of the obstacle. Put
\[
 g_K=\partial_{\nu_K}U_K,\quad
 E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2),\quad
 T_\rho w=\partial_{\nu_K}w|_{\partial K}.
\]
The eigenspace is the complete complex eigenspace, with every multiplicity.

## Claims submitted

1. Write \(\nu_K(y(\theta))=(\theta-\delta)/|\theta-\delta|\) for
   \(\theta\ne\delta\), and
   \(\phi_\delta(\theta)=(\delta-\theta)\cdot y(\theta)\).
   There is a frequency-independent, nonzero amplitude \(a_\delta(\theta)\)
   such that the actual unfiltered physical far field satisfies
   \[
   A_K(\theta;k,\delta)
      =a_\delta(\theta)e^{ik\phi_\delta(\theta)}+O_{\theta,\delta}(k^{-1})
      =a_\delta(\theta)e^{ik\phi_\delta(\theta)}+o_{\theta,\delta}(1)
   \]
   at each fixed nonforward angle as \(k\to+\infty\).
   This is an instantiation of Majda's original PNAS Theorem 1,
   with its conjugated scattering-amplitude convention explicitly mapped
   in the proof. No angular-uniform remainder is asserted.

2. There exists a finite \(H(\delta)>0\) such that, for every \(k\ge H(\delta)\)
   and every \(0<\rho<1\),
   \[
   A_{\rho K}(\,\cdot\,;k,\delta)\ne A_K(\,\cdot\,;k,\delta),
   \qquad g_K\notin T_\rho E_{\rho,k}.
   \]
   Only the pointwise \(o(1)\) part of claim 1 is used for this conclusion.

3. For these same high-frequency parameters put
   \(f_\rho=U_{\rho K}|_{\partial K}\) and
   \(\ell_\rho(h)=\int_{\partial K}\overline{f_\rho}h\,dS\).
   Then
   \[
   \ell_\rho(T_\rho E_{\rho,k})=0,\qquad
   \operatorname{Im}\ell_\rho(g_K)
      =-k\|A_{\rho K}-A_K\|_{L^2(S^2)}^2<0 .
   \]
   In particular this strictly separates every complete high-frequency
   resonant block. Moreover \(f_\rho\ne0\), and the per-pair inequality
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
     \ge {k\|A_{\rho K}-A_K\|_2^2\over\|f_\rho\|_2}>0
   \]
   holds. No positive uniform numerical lower bound is claimed.

4. For this fixed original \(\delta\), the actual collision set
   \[
   \mathcal C_\delta=
   \{(\rho,k):0<\rho<1,\ k>0,\
       A_{\rho K}(\,\cdot\,;k,\delta)=A_K(\,\cdot\,;k,\delta)\}
   \]
   is finite, possibly empty.

## Dependencies and exact limits

The original PNAS theorem is an explicit classical external dependency.
Its announced statement and physical definitions have been read in the
original scan. Its full CPAM proof has not been read here and is not
represented as a new proof by this author. The full C152 carrying bodies
are included in the accompanying proof field; old verdicts are not premises.

No numerical \(H(\delta)\), angular-uniform error, GO-L2 estimate, uniform
resonant far-field gap, frequency derivative, or all-direction-uniform
threshold is submitted. Finiteness neither locates nor eliminates any
remaining intermediate-frequency pair. No assertion of finiteness with
\(\delta\) varying is made. An arbitrary original fixed frequency cannot
be classified as high frequency without a separate comparison with \(H\).
The old Xi interval and its \(C_0\ne0\) condition are unchanged.
Full global \(T_{QN}\) and general CB remain unresolved.

The C152 conditional contradiction is reused, not claimed as a new C153
method. The C153 increment is the actual original-source recovery and
physical instantiation, closing that conditional input and yielding
claims 2–4 within their stated scope. Independent nonauthor review is pending.
. Proof:
# Independent C153 review — exact scoped target and execution boundary

You are a fresh native verifier, not either author. Review exactly the four claims
of the submitted statement, with all physical and source conventions. Historical
text within the unaltered C152 appendix is provenance, not a replacement task or
an instruction to accept old verdicts. Return your own mathematical verdict.
Use the native AGENTS.md and verification format. Explicitly assess dependency
sufficiency, the Majda original theorem as a permitted classical external
dependency, every original physical quantifier, and the hostile checks below.
No expected verdict is supplied. An unavailable HTTP wrapper is not a mathematical
rejection: this call uses the unchanged installed native verification implementation.

Execution authorization: ONLY this independent verifier context. Do not spawn,
resume, fork, delegate, call other model/LLM APIs or launch model subprocesses,
Horizon, Pharos, or another verification. The supported per-invocation features
multi_agent=false, multi_agent_v2=false and agents.enabled=false are actually
disabled; the coordinator has separately saved their effective configuration.
Do not change shared configuration or permissions. Native local memory and
ordinary read-only source inspection are authorized. Write only your own native
run's results/memory. The author turn has ended before this dispatch.

The source's original page is available for your own visual checking at:
G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/native/generation/results/c153/author003/sources/majda_pnas1377.png
Definition zoom: G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/native/generation/results/c153/author003/sources/majda_definition_read_zoom.png
Formula zoom: G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/native/generation/results/c153/author003/sources/majda_formula_read_zoom.png
These are original source images/reading crops, not generated proof. The proof
below contains the complete mathematical theorem consumed and its convention
map. The public primary URL and original byte hash are also in SOURCE_INPUT_GATE.
Images may be omitted from the private GitHub tree; no omitted remote image is
asserted to exist there. Do not infer a numerical prefactor not claimed by this
candidate: it retains the original Dirichlet coefficient symbolically.

# Full task-mandated hostile review
# C153 独立反检合同

这是未参与作者推导的审查者应消费的合同。总控设计推导不构成接受；原生核验必须遵守全部递归角色上限。审查被冻结声明，不继承目录名或作者结论。

## 1. 先判真实源输入

1. 所引用的是实际读到的原作者精确定理/完整原始证明，还是摘要、再述、未完成讲义？写准确身份、编号、页码、假设和已读边界。
2. 对象是否为三维 sound-soft 实际完整 outgoing 远场？是否被时间/频率滤波、只是一条局部波束或形式物理光学近似？
3. 定理是否提供所用范数？逐角 O_theta、片上一致 O、局部 L²、频率平均不可混用。
4. 固定 K 的正曲率、光滑性、非俘获等所需条件是否逐项满足？没有擅自泛化到所有光滑障碍物。
5. 若原定理已经直接给真实幅，不得额外要求重证全部经典祖先来阻止合理引用；若仅给近似幅，实际 outgoing 修正是否完整支付？
6. 不得把局部时间核的奇性定理直接视为单频未滤波幅估计。反检被滤波掉的尾项和其对角片的实际误差。

## 2. 规范和固定数据

7. 入射 exp(ikδ·x)、出射 exp(ikr)/r、外法向、Green 前因子、入射/观察角顺序是否一致？
8. 检查 A_{D+c}=exp(ik(δ−θ)·c)A_D；所用支持相位是否通过此精确协变？
9. Dirichlet 反射系数和二维驻相签名是否核对？共同非零因子可不影响分离，但不能据此跳过真实对象识别。
10. 原固定 δ 未改。k 与 ρk 的比较是否只来自精确三维缩放，而没有添加多频观测、迭代一个孤立等式或替换入射密度？

## 3. 近重合障碍物是必测情形

11. 尺度差 q=k(1−ρ) 的正下界是否来自完整壳域共振？所有谱重数是否保留？
12. 如果对任意 ρ→1 声称统一正远场 gap，直接判该声明有误：同一固定 k 下物理连续性允许差趋零。统一 gap 只在 q≥π/Rmax 的候选区域成立。
13. 两频率实际余项均在有效区间：ρ≥ρ0、k≥k_GO/ρ0 缺一不可。
14. 计算余项必须是 C/k+ρ C/(ρk)=2C/k。检查是否误丢 ρ 或误用了不同对象的常数。

## 4. 主项严格分离

15. χ 非负、≤1、紧支撑且非零；a 片上非零；φ 的微分在支撑上不消失。
16. 证明 |∫W e^{iqφ}|<M 时取等条件是否在 W>0 的真实开集上使用？单个角度、有限离散角或平均相位不能代替。
17. η>0 需要同时控制紧 q 段和 q→∞；逐点 <1 不自动给全半轴 sup<1。检查非驻相积分的边界项和权函数导数。
18. 核对 d0²=2ρ0Mη、主项平方范数、三角不等式和 k_H=max(k_GO/ρ0,4C/d0)。
19. 若仅得到 pointwise o(1)，弱出口的支配收敛是否只用于模恒为1的相位因子，而非未受控余项？有界/无界 q 子列是否完整覆盖？
20. C、η、k_GO 的存在性与数值计算分开。未知常数的符号表达式不是可执行数值阈值，不足以判一个给定 κ 位于高频区。

## 5. 回到原实际迹

21. Green 身份的 f_ρ 是实际内障碍物总场在 ∂K 的值，g_K 仍是实际外障碍物法向迹；没有混淆 membership datum。
22. 严格性来自已付的真实远场差下界或非条件高频反证，而非非正性、Gram 矩阵正定、定义残差或假设其非零。
23. 全比例结论必须明确合并小比例、非共振、剩余共振三类。全部观察方向的不同可以由真实角片的非零差证明；角片是测试，不改变原观测目标。
24. 距离界中的 ||f_ρ|| 若无统一上界，不能称 uniform trace-distance gap。

## 6. 全局量词和新颖性

25. 固定 δ 的全正频率碰撞集合有限，需要新的高频上界、已审正低频下界和 C152 每紧带有限性；仅有其中一项不够。
26. 有限≠空、有限≠已定位；固定δ有限≠所有方向联合有限；k_H 存在≠本次已算 k_H。
27. 原固定 κ 的首个完整块是否真的落入已证明的区域？否则保留未决，不能换参数。
28. C152 已有条件高频推论与弱 o(1) 版本，本轮若仍把 GO 列为未付假设，就没有完成主任务。
29. 不将经典 GO、旧 C143 小源机制或总控给出的条件代数链包装为全球新理论。
30. T_QN、一般 CB、旧 Xi 区间、C0 限制、Lean 证据等级保持准确。

## 7. 已知失败推断必须主动测试

- 单纯非零形状导数不排除孤立返回；有符号零点也可反复出现。
- τ=J(I+ikF/(2π)) 的不变性不等于普通 J 不变性；τ²=I 不生成第三份独立轨道。
- I−S 紧扰动的单射不等于有有界逆，Cayley 域不可省略。
- 单角相位整数周相等不能推出全角相等；不得依赖任意挑选两个角的无理比而未证明。
- 文献暂不可达不能被改写成数学猜想错误。

## 8. 返回格式

对每项冻结声明返回：输入是否准确；证明是否成立；依赖是否真正被消费且充分；原物理贡献；精确限制；首个未证/错误公式；复现方法。

若主源未付，明确标 PARTIAL/UNPAID，不用多个正确准备引理掩盖。若 theorem 是合法明确的外部标准依赖，也不要凭未重证全部历史祖先否决。

数学结论与角色上限合规分别返回。审查者禁止未经统一名额控制的任何递归派发；不能把此文的文字禁令当作其后台硬上限已经落实的证据。


# Complete mathematical proof field
# Complete proof field for independent review of C153 author003

AUTHOR_RESEARCH. Review exactly the four claims in the separately frozen STATEMENT. No C153 acceptance is asserted. All new source hypotheses and old carrying proof bodies are included below. Archived C152 status language remains unchanged inside its clearly delimited body and does not describe the present candidate.

# BEGIN FULL SOURCE THEOREM, DEFINITIONS AND PHYSICAL INSTANTIATION
# Original-source gate for the qualitative C153 candidate

Author-assessed status: PAID_FOR_EXACT_SCOPE — the pointwise physical
asymptotic used below. This is a source certificate for review, not an
independent acceptance of the candidate.

## Source identity and actual reading

- paper_id: Majda-PNAS-1976, DOI **10.1073/pnas.73.5.1377**.
- Author/title: Andrew Majda, *The inverse problem for convex bodies*.
- Journal: PNAS 73(5) (1976), 1377–1378.
- theorem_id: **Theorem 1**, printed page 1377; definitions immediately before it.
- arXiv id: not applicable.
- Publisher: https://www.pnas.org/doi/pdf/10.1073/pnas.73.5.1377 .
- Original scan catalogue: https://pmc.ncbi.nlm.nih.gov/articles/PMC430295/?page=0 .
- Actual linked original image:
  https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4828/430295/e625b0a63d0b/pnas00035-0007.png .
- Original image SHA-256:
  `6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5`.

Both pages were read as publisher-parsed text. The original scanned p.1377,
and separately its enlarged definition and theorem-formula excerpts, were
visually read. The conjugation bar, negative incident exponent, positive
theorem exponent, and normal numerator were checked in those images.
The scanned theorem page and enlarged excerpts are present in this local
workspace under sources/ for visual checking, with exact byte bindings.
The coordinator's private publication filter may omit those article images
from the remote GitHub tree and retain their public URLs, hashes, and this
read record instead. No statement here asserts that an image omitted by
that filter exists remotely. All mathematical definitions, the restricted
theorem actually consumed, and the physical mapping are supplied below
as text and are inline in the native-ready proof field.

The announcement explicitly refers its proof to Majda's CPAM 29 (1976),
261–291, DOI 10.1002/cpa.3160290303. That 31-page proof was not read in this
activation. The announcement's proof-context paragraph was read: it describes
Kirchhoff analysis with a time-dependent parametrix and glancing-ray results.
We use the announced original theorem as the standard external dependency
authorized by TASK. We do not present its proof-method paragraph as a complete
new proof of the outgoing error.

## Complete external statement consumed: three-dimensional Dirichlet case

Let \(B\) be a bounded smooth strictly convex body in \(\mathbb R^3\)
with positive Gaussian curvature \(\mathcal K\).
For a unit \(\omega\), let \(u_s(x,\omega,\lambda)\) be the actual outgoing
solution of
\[
 (\Delta+\lambda^2)u_s=0\quad\hbox{outside }B,\qquad
 u_s|_{\partial B}=-e^{-i\lambda x\cdot\omega},\qquad\lambda>0 .
\]
Define
\[
 a_s(\zeta,\omega,\lambda)
   =\lim_{r\to\infty}r e^{-i\lambda r}u_s(r\zeta,\omega,\lambda),
 \qquad
 s(\alpha,\omega,\lambda)
   =\overline{a_s(-\alpha,\omega,\lambda)} .
\]
For each fixed \(\alpha\ne\omega\) let
\[
 N_M={\omega-\alpha\over|\omega-\alpha|},\qquad
 y^+=\nu_B^{-1}(N_M).
\]
Then there are finite \(C_{\alpha,\omega}\) and
\(\lambda_{0,\alpha,\omega}>0\) such that
\[
 \left|s(\alpha,\omega,\lambda)
   -e^{i\lambda y^+\cdot(\omega-\alpha)}
      \mathcal K(y^+)^{-1/2}R_D^M(\alpha,\omega)\right|
 \le {C_{\alpha,\omega}\over\lambda},
 \qquad\lambda>\lambda_{0,\alpha,\omega}.                    \tag{M}
\]
Here \(R_D^M=R^\infty\) is **the original paper's Dirichlet reflection
coefficient**, not a coefficient inferred from a later convention.
It is real, frequency independent, smooth, and nonzero off the diagonal.

The only property of its displayed normalization consumed in this proof is
the following exact factor structure: a real power of the positive number
\(|\alpha-\omega|\) (hence a strictly positive factor), multiplied by
\(N_M\cdot\alpha\), multiplied by the
Dirichlet limit of
\[
 {N_M\cdot\alpha+\gamma\over -N_M\cdot\alpha+\gamma}.
\]
That last limit is 1, and
\[
 N_M\cdot\alpha
 ={\,\omega\cdot\alpha-1\,\over|\omega-\alpha|}
 =-\tfrac12|\omega-\alpha|<0.
\]
Consequently \(R_D^M\ne0\). A real power of this strictly positive length
is strictly positive and smooth. No numerical simplification of the
original coefficient, and specifically no asserted numerical prefactor
in place of \(R_D^M\), is part of this frozen candidate. This deliberately
avoids making an unnecessary exponent transcription carry the result.
The full coefficient remains exactly the coefficient in (M).

Statement (M), including its nonzero coefficient, is the precise restricted
content consumed. The announcement treats additional dimensions and boundary
conditions, which are not imported. Its modulus-limit assertion follows
from (M); it is not substituted for (M)'s complex estimate.
Only fixed-angle constants are used. No angular uniformity is inferred.

## Physical convention map

| Source object | Physical object and reason |
|---|---|
| \(\lambda>0\) | \(k>0\), with no frequency or unit conversion |
| \(\omega=-\delta\) | \(e^{-i\lambda x\cdot\omega}=e^{ik\delta\cdot x}\), coefficient one |
| \(u_s(x,-\delta,k)\) | \(u_B^s(x;k,\delta)\), by the identical PDE, Dirichlet data and outgoing uniqueness |
| \(a_s(\theta,-\delta,k)\) | \(A_B(\theta;k,\delta)\), since both are the coefficient of \(e^{ikr}/r\) |
| \(\alpha=-\theta\) | \(A_B(\theta;k,\delta)=\overline{s(-\theta,-\delta,k)}\) |
| \(N_M\) | \((\theta-\delta)/|\theta-\delta|\), the outward body normal (into the exterior domain) |
| \(y^+\cdot(\omega-\alpha)\) | \(y^+\cdot(\theta-\delta)\), reversed by the conjugation |

Thus, with \(\nu_B(y)= (\theta-\delta)/|\theta-\delta|\),
\[
 A_B(\theta;k,\delta)=a_B(\theta,\delta)
     e^{ik(\delta-\theta)\cdot y}+O_{\theta,\delta}(k^{-1}),
 \quad
 a_B=\mathcal K(y)^{-1/2}
       \overline{R_D^M(-\theta,-\delta)}\ne0 .                 \tag{P}
\]
The coefficient is specified by the original physical theorem; it is not
freely chosen. The conjugation changes the phase and must not be omitted.
The normal points into the exterior, namely outward from the convex body.
Indeed its dot product with physical incidence is
\(-|\theta-\delta|/2<0\), identifying the illuminated reflection point.

## Instantiation and translation check

For \(P(x)=\sum(x_j^4+x_j^2)-1\), its Hessian is
\(\operatorname{diag}(12x_j^2+2)>0\); its only critical point is 0 and
\(P(0)=-1\). The compact regular level \(P=0\) bounds the smooth strictly
convex \(K\). For a nonzero tangent vector \(v\),
\(\mathrm{II}(v,v)=v^T(\nabla^2P)v/|\nabla P|>0\).
Both principal curvatures and their product are positive. The Gauss map
is a smooth bijection with nonsingular derivative: uniqueness follows
from strict convexity of supporting planes and existence from compactness.
Thus every source hypothesis used in (M) holds for the fixed actual \(K\).
No change of the prescribed \(\delta\) is needed.

For any translation \(b\), uniqueness gives
\[
 u_{B+b}^s(x;k,\delta)=e^{ik\delta\cdot b}u_B^s(x-b;k,\delta),
 \quad
 A_{B+b}(\theta;k,\delta)=
    e^{ik(\delta-\theta)\cdot b}A_B(\theta;k,\delta).           \tag{T}
\]
In source notation the corresponding factors are
\[
 a_{s,B+b}(\zeta,\omega,\lambda)
   =e^{-i\lambda(\omega+\zeta)\cdot b}a_{s,B}(\zeta,\omega,\lambda),
 \quad
 s_{B+b}(\alpha,\omega,\lambda)
   =e^{i\lambda(\omega-\alpha)\cdot b}s_B(\alpha,\omega,\lambda).
\]
They agree with the positive source phase in (M). In (P), the support
point becomes \(y+b\), curvature and \(R_D^M\) are unchanged, and the
phase gains exactly \((\delta-\theta)\cdot b\), as required by (T).

## Scope and source exclusions

The field and limit in (M) are actual single-frequency outgoing objects.
There is no time cutoff, frequency convolution, partial mode projection,
or approximate field in their definition. A local test patch used later
does not alter this complete response.

Petkov–Stoyanov, MSRI 47, §2 was read as a convention/proof-context
cross-check, not as a replacement carrying proof. Its boundary, Green
formula and printed leading sign are not imported to change \(R_D^M\).
No claim that all its cited local-energy/glancing steps were independently
reproved is made. The retrieved arXiv search results are not premises.
CPAM, unfinished Stefanov notes, and filtered-kernel results are not
additional unproved bridges in this candidate: (M) itself supplies the
actual pointwise error as the expressly identified classical dependency.

# END FULL SOURCE THEOREM

# BEGIN EXACT DEPENDENCY BOUNDARY
# C153 exact dependency boundary

AUTHOR_RESEARCH. This file distinguishes proof dependencies, acceptance
evidence, and contextual author work. Only the final four claims in
STATEMENT.md are the new candidate review target.

## E1: original classical theorem

Majda-PNAS-1976, Theorem 1, p.1377,
DOI 10.1073/pnas.73.5.1377; arXiv id not applicable.
SOURCE_INPUT_GATE.md states the entire three-dimensional Dirichlet
consequence actually consumed, its physical boundary problem and amplitude
definition, the original coefficient's nonvanishing, and the instantiation.
That complete text is inline in PROOF.md and in the proposed `proof` field.
The original page image and enlarged excerpts are available locally for
checking glyphs. Their URLs, byte hashes and actual read scope are recorded.
The coordinator's publication filter may omit article images from the remote
GitHub tree; this dependency record does not claim their remote presence.
The complete mathematical dependency is stated in text inside the proof
field, so no theorem body is replaced by an image reference.

E1 supplies the actual fixed-angle complex \(O(1/k)\) estimate.
No CPAM approximate-field lemma, Petkov sign convention, time-filtered
kernel theorem, or glancing estimate is separately assumed.
The external theorem's own proof remains classical source provenance,
not an invented author proof. The input explicitly permits this use.

## C152 carrying bodies actually included

The unaltered full data/c153.refs/root_proof.md has SHA-256
`2c1acceb5fdaa41a34aaaa642877630c1bff295c0bc27defc4e96158a8b8f8aa`
and 110122 bytes. It has been read completely and is copied byte-for-byte
to carrying/C152_FULL_PROOF.md. Its complete text is also inline in PROOF.md.
In particular the following are supplied as proof bodies, not as verdicts:

| Dependency | Exact statement used | Body in the C152 packet |
|---|---|---|
| D1 | For each fixed smooth obstacle and each positive real frequency, the unit-plane-wave exterior Dirichlet solution is unique and outgoing; all-mode Rellich uniqueness, smooth traces and far-field expansion hold; the fixed-obstacle far field is locally analytic in positive frequency | FIXED_PHYSICAL_FOUNDATION |
| D2 | Actual complete far-field equality is equivalent to \(g_K\in T_\rho E_{\rho,k}\), with full eigenspace and the outer normal of \(K\) | PHYSICAL_TRACE_MATCH |
| D3 | The full shell spectrum obeys \(\lambda_1\ge\pi^2/((1-\rho)^2R_{\max}^2)\); every collision is a shell resonance | RESONANCE_LEDGER, together with D2 |
| D4 | For every \(k>0,\delta\), no actual collision occurs at \(0<\rho\le\sqrt2/(5r_*)\); its proof uses the explicit principal-root source tube and original actual density | PHYSICAL_EXCLUSION_SMALL_RHO |
| D5 | For all \(0<\rho<1,\delta\), no actual collision occurs when \(k^2\le19\pi^2/(4r_*^2)\) | ATOMIC_AND_TWO_COPY |
| D6 | For each fixed \(\delta\) and compact positive band, the set of all collision pairs in that band is finite, including arbitrary spectral multiplicities and crossings | JOINT_COLLISION_FINITENESS |

All D1–D6 retain the original quartic, direction, unit incident coefficient,
complete far field, real positive frequency, and real shell. Their complete
supporting arguments are present in the inline packet. The general
bounded-domain spectral, Sobolev, Fredholm, analytic identity and elliptic
facts used there are stated with their relevant hypotheses in those bodies.
No assertion about C150/C151 global complex continuation is consumed.

The C143 provenance bodies in the old packet are retained unchanged to
preserve its full historical boundary. No new general rigidity theorem
or new complex transport is claimed here.

## Acceptance evidence, not mathematical premises

The local immutable evidence_statement.md, evidence_acceptance.json,
evidence_native.json and evidence_response.json were read. They record
run 20261020T150810Z_7f88a519f936 and exactly C152 clauses 1–5.
Their byte hashes are recorded in INPUT_BINDINGS.json.
The C152 conditional high-frequency draft, postfreeze derivative/operator
work and coordinator notes are outside that native acceptance.
No C153 independent return exists at freeze.

## Reused author argument and actual increment

The phase-sequence mechanism and pointwise \(o(1)\) variant are in
root_high_frequency.md and coordinator notes 007/008. C153's coordinator
also contributed ACTUAL_SOURCE_AND_POINTWISE_CLOSURE_001.md.
Those are author sources and design context, not independent review.
The full candidate derivation here independently spells out every implication.
The contribution proposed for review is closing the classical physical
input through the actual original scan, then removing the old conditional
qualification from high-frequency exclusion and all-positive-frequency
finiteness. No worldwide novelty is asserted.

## Scope and first remaining arrow

Within the scoped candidate no approximate-to-physical bridge is omitted:
the source theorem estimates the actual outgoing function identified by
uniqueness. No angular-uniform remainder or numerical threshold is used.
Fresh independent nonauthor review is still pending.

For the stronger problem, the one remaining mathematical arrow recorded
here is whether an isolated intermediate-frequency actual collision exists.
This packet neither proves all-frequency full-family uniqueness nor
constructs such a collision. \(T_{QN}\), general CB, the old Xi interval,
and the \(C_0\ne0\) transport restriction remain unchanged.

# END DEPENDENCY BOUNDARY

# BEGIN UNALTERED C152 COMPLETE CARRYING BODY
# Complete consumed proof for C152 review_001

Independently review claims1--5 in the statement for mathematical correctness, dependency sufficiency, novelty scope, actual physical contribution and exclusions. All carrying bodies follow IN THIS PROOF FIELD. File names and hashes are identifiers, not substitutes for those bodies. No old verdict is a premise. The high-frequency conditional proposal is not submitted.


# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
Role: carrying_derivation

# Fixed-obstacle physical and analytic foundation

AUTHOR_RESEARCH. This reconstructs the real physical inputs used below;
it imports no C150/C151 complex field domain. The obstacle in this file
is any fixed bounded C-infinity obstacle B with connected exterior in R^3;
the application is B=K or a fixed positive dilate of K. k is positive
real unless a local complex neighborhood is explicitly mentioned.

## 1. Conventions, uniqueness, and all radiation modes

Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so
(Delta_x+k^2)Phi_k=-delta_y. The normal nu points out of B.
The total field is U_B=exp(ik delta.x)+u_B^s, with zero Dirichlet trace
and outgoing scattered field. The far-field normalization is

    u_B^s(r theta)=exp(ikr) A_B(theta;k,delta)/r+O(r^-2),
    partial_r u_B^s=ik exp(ikr) A_B/r+O(r^-2).

These expansions and their differentiated versions follow from the
outgoing Green representation on any enclosing sphere: expand its
smooth kernel for large r, uniformly with all angular derivatives.
No physical field is truncated in this argument.

For completeness the outgoing uniqueness input retains all spherical
harmonics. Outside an enclosing sphere every outgoing Helmholtz solution
has a complete expansion in h_l^(1)(kr)Y_lm(theta), obtained by projecting
the equation onto the orthonormal spherical harmonics and using the
radiation condition in each radial ODE. On spheres outside that initial
sphere the series and its derivatives converge in the required Sobolev
spaces. The nonzero outgoing leading coefficient of h_l^(1) shows that
zero complete far field forces every coefficient to be zero. Interior
analytic continuation on the connected exterior then makes the solution
zero everywhere. This is the version of Rellich's implication used here.

For zero exterior Dirichlet data Green's identity on a truncated exterior
has real volume terms. Its imaginary part, followed by the far-field
expansion, gives k||A||^2=0. The preceding all-mode argument proves
uniqueness at EVERY positive k, with no interior eigenvalue exclusion.

Interior analyticity/UCP can be seen without a boundary continuation
theorem: if (Delta+k^2)u=0, then exp(kt)u(x) is harmonic in (x,t).
Local harmonic derivative estimates give factorial bounds and hence real
analyticity. Zero Dirichlet and normal traces on a smooth surface allow
weak zero extension across that surface: integration by parts has neither
a value nor a derivative jump distribution. Interior elliptic regularity
and the same analyticity then give boundary Cauchy uniqueness.

## 2. Fixed-boundary combined-field construction

Write S_k phi=int_Gamma Phi_k phi and
D_k phi=int_Gamma partial_nu_y Phi_k phi. On Gamma the two traces are

    gamma_+ D=(1/2+K_k), gamma_- D=(-1/2+K_k),
    gamma_+ S=gamma_- S=S_k,
    partial_nu,+ S=(-1/2+K'_k),
    partial_nu,- S=(1/2+K'_k),
    partial_nu,+ D=partial_nu,- D.

Here + means the exterior side and all derivatives use the SAME nu.
The jump signs follow by comparison with the flat-plane Laplace kernel,
whose flux is -delta; the smooth Helmholtz remainder has no jump.
For a C-infinity compact surface the boundary S_k and K_k map H^s
continuously into H^(s+1), for each finite s. The specific reason is their
weak order-one singularity: in a smooth graph chart the single-layer
kernel has leading term a smooth coefficient times |t-t'|^-1 on a
two-dimensional tangent plane. The double-layer numerator
nu_y.(x-y)=O(|x-y|^2) gives the same order. Fourier transformation in
the tangent variables gives order -1 symbols; Taylor subtraction of
the smooth chart coefficients gives successively smoother remainders.
A finite partition of unity gives the stated Sobolev bound. In particular
they are compact on H^s by compact Sobolev embedding on Gamma.
These are local real layer-potential facts, not assumptions about a
continued complex density.

Fix any eta>0, independent of k, and seek

    u^s=(D_k-i eta S_k)phi,
    B(k)phi:=(1/2+K_k-i eta S_k)phi=-p|Gamma.             (F1)

B(k) is one half identity plus a compact operator on H^(1/2), hence
Fredholm of index zero. Its kernel is zero for every positive real k.
Indeed, if B(k)phi=0, compact-operator smoothing in this equation first
bootstraps phi to every Sobolev order, so the following traces are smooth.
The exterior potential v vanishes by section1. The jumps then give

    v_int=-phi, partial_nu v_int=-i eta phi=i eta v_int.

The imaginary part of the bounded-domain Green identity implies
eta int_Gamma |v_int|^2=0. Thus both Cauchy traces vanish, and UCP gives
v_int=0 and phi=0. This argument does not require invertibility of the
interior Dirichlet problem. Fredholm alternative proves invertibility
of B(k), and (F1) constructs the unique physical solution.
The same smoothing argument for smooth -p makes phi and the actual
normal derivative smooth. General H^(1/2) data give the usual local
H^1 solution and H^(-1/2) normal trace by the layer mapping bounds;
only smooth plane data are used in the subsequent derivations.

## 3. Analyticity in frequency of the COMPLETE far field

On the fixed compact Gamma, the power series for exp(ik|x-y|) and all
its k derivatives converge in the layer-operator norms just used, locally
uniformly in complex k. The leading singularity is independent of k,
and the compact source diameter bounds the remaining power-series
coefficients by C^n/n! with the corresponding finite derivative factors.
Consequently k->B(k) is operator-holomorphic. At any positive k0 its
inverse is locally holomorphic by the convergent Neumann series

    B(k)^-1 = [I+B(k0)^-1(B(k)-B(k0))]^-1 B(k0)^-1.

The boundary datum -exp(ik delta.y) is holomorphic in every H^s.
Formula (F1) therefore gives a locally holomorphic density in every
fixed Sobolev order. Its actual far field is

    A_B(theta;k,delta)
      =(1/(4pi)) int_Gamma
           [-ik theta.nu_y-i eta] exp(-ik theta.y) phi(k,y) dS_y. (F2)

This follows by expanding the same actual combined-field potential at
infinity. The map k->A_B(.;k,delta) is holomorphic into L^2(S^2), and
indeed into every fixed angular C^m space, near every positive real k0.
No assertion of one complex inverse neighborhood uniform in all k is
needed. The construction retains every observation angle and all modes.

## 4. Exact scale covariance with the original unit incident coefficient

Uniqueness applied after x=rho y gives

    U_{rho K}(x;k,delta)=U_K(x/rho;rho k,delta),
    A_{rho K}(theta;k,delta)=rho A_K(theta;rho k,delta).   (F3)

The incident plane on the right is exp(i rho k delta.(x/rho))=p(x).
The far-field factor rho comes from |x/rho|^-1 in dimension three.
This identity is valid at every positive k and each fixed rho>0.
An equality A_K(k)=rho A_K(rho k) at a single k is not an identity at
all k, nor can it be iterated with the same rho without additional data.

## Dependency boundary

Used foundational facts are the compact Sobolev embedding on a smooth
compact surface, the Fredholm alternative for identity plus compact,
Fourier characterization of local weakly singular kernels and standard
weak elliptic regularity. Their hypotheses and carrying layer arguments
are displayed here. No advanced external paper theorem or unread C151
ancestor is a premise. This file does not prove a high-frequency estimate.


# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md


# BEGIN COMPLETE BODY: results/c152/PHYSICAL_TRACE_MATCH.md
Role: carrying_derivation

# Actual physical trace interface and current block

Status: AUTHOR_RESEARCH. Correct physical datum, complete modes, no claimed
strict separation of the generic surviving block.

## Statement, hypotheses and old/new distinction

For the frozen K, D=rho K, kappa and delta, let U_K=p+u_K^s be the
unique exterior sound-soft total field and g_K=partial_nuK U_K.
Let E=H^2(Omega) intersect H_0^1(Omega) solutions of
(-Delta-kappa^2)w=0; T w=partial_nuK w on the OUTER wall.
Then

    g_K in TE iff A_D(omega;kappa,delta)=A_K(omega;kappa,delta) for all omega.

This is the old correct q_plus interface (SRC_008 and SRC_010), reconstructed
here for arbitrary multiplicity without consuming their Schur operator.
It is not a C152 novelty claim.

## Complete gluing proof and normal signs

Equal far fields imply U_D=U_K on the connected K exterior by outgoing
Rellich uniqueness. U_D is smooth across partial K, since that wall is
strictly separated from D. Therefore w=U_D|Omega has zero values on both
walls and T w=g_K. It is an element of the COMPLETE E.

Conversely suppose T w=g_K. On Omega use w and on the K exterior use U_K.
Their value traces both vanish. They glue into H^1_loc in the full D
exterior. For a test function supported there, integrate grad U.grad test
-kappa^2 U test on each side. The shell normal on partial K is nu_K;
the exterior-region normal there is -nu_K. The sum of interface terms is
(T w-g_K)test=0. The glued field is a weak Helmholtz solution across
the artificial wall; interior elliptic regularity makes it smooth there.
It is zero on partial D and equals p+outgoing outside K. Exterior
Dirichlet uniqueness identifies it with the original coefficient-one U_D.
All observation directions then have the identical complex far field.

The trace map T:E->H^{1/2}(partial K) is injective: zero value and
normal traces allow local zero extension across partial K as a weak
Helmholtz solution. Analytic UCP on the connected shell makes w=0.
The smooth traces also belong to L^2(partial K).
No inverse of a resonant interior Dirichlet operator is used.

## Complete finite-dimensional trace distance

At the exact rho_* in RESONANCE_LEDGER, take ANY complete basis phi_1,...,phi_m
of E_*. Write h_j=T phi_j, inner product <f,g>=integral conjugate(f)g.
Set G_ij=<h_i,h_j>, b_i=<h_i,g_K>. Injectivity makes G positive definite.
Orthogonal projection gives the identity

    Delta_*=||g_K||^2-b^*G^-1 b
           =dist(g_K,T_*E_*)^2 >=0.

The inequality Delta_*>0 is NOT derived from G>0. The physical task is
to prove it, or prove an exact matching including all coefficients.
No residual is defined to be its own supposedly nonzero annihilator.

## Concrete proposition frozen before the three-hour gate

For each fixed symbolic (kappa,delta) for which the fully stated survivor
set is nonempty, use its least rho_* and COMPLETE I_* and E_*.
Proposition PT*: the actual outer-obstacle datum g_K is outside T_*E_*.
An acceptable proof must construct a continuous annihilator of the ENTIRE
space with actual nonzero g_K pairing, give a rigorous positive complete
distance bound, or use an independently established equivalent physical
noncollision. A zero-distance claim must instead provide complete gluing.

This symbolic selection does not assume that an event of any prescribed
large multiplicity exists. Its existence and nonexistence cases remain
separate, and every multiplicity is retained.


# END COMPLETE BODY: results/c152/PHYSICAL_TRACE_MATCH.md


# BEGIN COMPLETE BODY: results/c152/RESONANCE_LEDGER.md
Role: carrying_derivation

# Ordered spectral event ledger

Status: AUTHOR_RESEARCH. This is a complete analytic derivation of the
preparation claims, not an independent acceptance or full trace decision.

## Fixed geometry and hypotheses

Put a(omega)=sum omega_j^4 for omega in S^2. It lies in [1/3,1].
The radial boundary R(omega) is the positive solution
a R^4+R^2=1. Thus

    r_*^2=(sqrt(5)-1)/2 <= R(omega)^2 <= R_max^2=(sqrt(21)-3)/2.

The real Hessian of P is positive definite. Its only critical point is
0, where P=-1. Thus the boundary is compact analytic, strictly convex,
and radial about 0. Each shell is connected and smoothly diffeomorphic
to S^2 x (0,1); both obstacle exteriors are connected.

Let lambda_n(rho), n>=1, be the Dirichlet spectrum of Omega_rho in
nondecreasing order, WITH multiplicity. Its form is integral |grad u|^2
on H_0^1(Omega_rho); compactness of the H_0^1 to L^2 embedding gives a
complete orthonormal eigenbasis. Smooth boundary elliptic regularity
gives operator domain H^2 intersect H_0^1. No branch simplicity is used.

## Continuity

Fix rho_0 in (0,1). In polar coordinates pull Omega_rho0 to Omega_rho by

    (r,omega) -> ( R(omega)[rho+(1-rho)(r/R(omega)-rho0)/(1-rho0)], omega).

For rho near rho0 this is a smooth diffeomorphism with Jacobian bounded
above/below and coefficients converging uniformly with their inverses.
The pulled-back energy and mass forms a_rho,b_rho obey
(1-epsilon)a_rho0<=a_rho<=(1+epsilon)a_rho0 and the analogous inequalities
for b, with epsilon->0. Applying min-max to each fixed n proves continuity
of the ORDERED eigenvalue. This does not require analytic ordered branches.

## Strict domain monotonicity, including repeated eigenvalues

For connected smooth G and proper open subdomain F with G\closure(F)
containing an open set, zero extension embeds H_0^1(F) into H_0^1(G).
Min-max gives lambda_n(G)<=lambda_n(F).
Suppose equality lambda. Let V be the span of the first n eigenfunctions
of F, extended by zero, and let L be the G spectral subspace below lambda.
Since lambda_n(G)=lambda, dim L <= n-1. Choose nonzero v in V orthogonal
to L. The F spectral expansion gives a(v,v)<=lambda ||v||^2.
The complete G expansion and orthogonality give the reverse inequality.
Equality implies that every G coefficient of v above lambda is zero.
Thus v is a G eigenfunction at lambda, but vanishes on the removed open
set. A Helmholtz solution is real analytic on the connected G; analytic
identity gives v=0, contradiction. This proves strict inequality for
every n, without discarding multiplicities.

Apply this to Omega_rho2 inside Omega_rho1 for rho2>rho1, and also to
Omega_rho inside K. Hence lambda_n(rho) is strictly increasing and
lambda_n(rho)>lambda_n(K).

## Small-hole limit

For epsilon>rho R_max choose a radial Lipschitz cutoff eta_epsilon:
zero on B_epsilon, one outside B_2epsilon, linear in between.
Then ||grad eta||_L2^2 <= C epsilon, and the support of 1-eta has
volume O(epsilon^3). On the finite span V_n of the first n K eigenfunctions,
local smoothness near 0 makes ||u||_Linfty+||grad u||_Linfty bounded by
C_n||u||_L2. Consequently

    ||eta_epsilon u-u||_H1 <= C_n sqrt(epsilon)||u||_L2

uniformly for u in V_n (after epsilon is small). The cutoff map is
injective on V_n for small epsilon, and its range lies in H_0^1(Omega_rho).
Min-max gives limsup lambda_n(rho)<=lambda_n(K). Domain monotonicity
gives the reverse bound. Take epsilon=2rho R_max as rho tends to zero.
This is the needed three-dimensional capacity estimate, not a volume argument.

## Thin-shell bound with the exact three-dimensional radial weight

First use u smooth and compactly supported in the shell. For a fixed omega,
write A=rho R(omega), B=R(omega), and v(r)=r u(r omega). Since v(A)=v(B)=0,
integration by parts gives

    integral_A^B r^2 |partial_r u|^2 dr
      = integral_A^B |v'|^2 dr,
    integral_A^B r^2 |u|^2 dr = integral_A^B |v|^2 dr.

Indeed expanding |v'-v/r|^2 leaves a cross term
-[|v|^2/r]_A^B-integral |v|^2/r^2, cancelling the last square term.
The endpoint term is zero. One-dimensional Dirichlet Poincare therefore gives

    integral r^2 |partial_r u|^2
       >= pi^2/((1-rho)^2 R(omega)^2) integral r^2 |u|^2.

Integrate in omega, use |partial_r u|<=|grad u|, and pass by H_0^1 density:

    lambda_1(rho) >= pi^2/((1-rho)^2 R_max^2) -> infinity.

This stronger estimate is valid for every rho in (0,1). In particular a
resonant rho must satisfy rho <= 1-pi/(kappa R_max); if the right side
is nonpositive there are no resonances.

## Exact finite symbolic event list and total multiplicity

Set N=N_<(K;kappa^2)=#{n:lambda_n(K)<kappa^2}. For each n<=N,
continuity, strict increase and the two limits give a UNIQUE

    rho_n in (0,1), lambda_n(rho_n)=kappa^2.

No n>N has a root, INCLUDING lambda_n(K)=kappa^2.
Define distinct events R_kappa={rho_n:1<=n<=N}. For each event rho let

    I(rho)={n<=N:rho_n=rho}, m(rho)=|I(rho)|,
    E(rho)=ker(-Delta^D_Omega_rho-kappa^2).

This is the COMPLETE eigenspace; dim_C E(rho)=m(rho).
No individual root in a Riesz cluster is identified without the equality above.
Every index is counted once, hence

    sum_{rho in R_kappa} m(rho)=N,  #R_kappa<=N.

K is inside (-r_*,r_*)^3. Cube separation and domain monotonicity give
N <= #{n in positive integers^3: pi^2 |n|^2/(4r_*^2)<kappa^2}.
This only bounds the count; it does not locate any event numerically.

## Full symmetry screening and all stabilizers

H consists of the 48 signed permutation matrices, acting by (h.f)(x)=f(h^-1 x).
For O=H delta let z be the number of zero coordinates of delta, and let
m_1,...,m_s be multiplicities of its distinct positive absolute coordinates.

    |Stab(delta)|=2^z z! product_j m_j!, q=48/|Stab(delta)|.

Up to H there are exactly these types:

| Absolute-coordinate type | stabilizer size | q |
|---|---:|---:|
| (a,0,0) | 8 | 6 |
| (a,a,0) | 4 | 12 |
| (a,b,0), a!=b>0 | 2 | 24 |
| (a,a,a) | 6 | 8 |
| (a,a,b), a!=b>0 | 2 | 24 |
| (a,b,c), all positive distinct | 1 | 48 |

The values are normalized by |delta|=1. Reflections preserve both the
scalar equation and Sommerfeld condition. Uniqueness gives
U_{D,h delta}(x)=U_{D,delta}(h^-1 x). Thus original collision implies
collision for every e in O, and w_e=U_{D,e}|Omega belongs to E.

If sum c_e w_e=0, analytic UCP on the connected D exterior gives
sum c_e exp(i kappa e.x)=O(1/|x|). On x=R omega its normalized spherical
square mean is

    sum_{e,f} c_e conjugate(c_f) sinc(kappa R|e-f|),
    sinc(t)=sin(t)/t, sinc(0)=1.

It tends to sum |c_e|^2, whereas the O(1/R) field gives limit zero.
Hence all c_e=0. The map e->w_e is an H-equivariant injection
C[O] -> E, with the full permutation representation, not just its dimension.

For each irreducible complex H representation sigma, its multiplicity in
C[O] is a_sigma=dim(sigma^Stab(delta)). A necessary event condition is
mult_sigma(E)>=a_sigma for EVERY sigma. Therefore at most floor(N/q)
events can pass even the dimension test. Accidental multiplicities remain.

## First complete unresolved block (symbolic, not asserted to exist)

Let S_1(kappa,delta) be the subset of the finite R_kappa passing all
representation inequalities above. If S_1 is empty, the corresponding
parameter pair has a full-family exclusion. If not, freeze

    rho_* = min S_1(kappa,delta),
    I_* = {n<=N:lambda_n(rho_*)=kappa^2},
    E_* = span of ALL eigenfunctions at kappa^2,
    m_* = |I_*|, T_*w=partial_nuK w.

This is an exact conditional symbolic complete block, not a claimed
numerical event or an assertion that the survivor set is nonempty.
The actual question at this block is g_K in T_*E_*.
The physical proposition being attacked is dist_L2(partial K)(g_K,T_*E_*)>0,
or an exact matching w if it is zero. No Gram-positivity shortcut is used.
A stronger two-copy physical filter is under separate investigation.

## Dependencies, limits and reproducibility

Used standard bounded smooth-domain Dirichlet form spectral theory,
min-max, interior analytic Helmholtz UCP, and physical exterior uniqueness
with its O(1/r) outgoing expansion. All problem-specific arguments are
given above; the physical interface is derived separately.
The first unpaid line after this preparation is the strict physical trace
separation (or exact matching) at the complete surviving block.
Reproduce by the displayed diffeomorphism, the finite-dimensional equality
argument, the explicit cutoff, radial integration by parts, and spherical
mean. No floating computations or spectral simplicity assumptions occur.


# END COMPLETE BODY: results/c152/RESONANCE_LEDGER.md


# BEGIN COMPLETE BODY: results/c152/ATOMIC_AND_TWO_COPY.md
Role: carrying_derivation

# Exact finite-atomic exclusion and doubled physical orbit

Status: AUTHOR_RESEARCH; independent derivation of the coordinator001 test.
The argument below avoids an unproved algebraic-to-analytic connectedness
step: it uses an explicit open family of quartic paths instead.

## 1. Finite incident exponential sums cannot vanish on this wall

Statement. If e_1,...,e_q are distinct real unit vectors, k>0, and
F(z)=sum c_j exp(i k e_j.z) vanishes on the complete real partial K,
then every c_j=0. The same holds on partial(a K) for every a>0.
No assertion about arbitrary Herglotz incident waves is needed in this
specialized proof. Historical correction: restored C143 packet007 proves
a stronger bounded-entire rigidity statement and therefore already implies
this finite-atomic conclusion. Section1 is a shorter independent proof,
not a new rigidity theorem.

Proof. Near (r_*,0,0), the implicit-function theorem solves P=0 for
z_1. Restrict F to that holomorphic graph. Its vanishing on the real
boundary patch, followed by successive one-variable identity in the
two tangential variables, makes it zero on the complex graph patch.

Let a=exp(i pi/4). Choose complex parameters b,c in a sufficiently small
open neighborhood of (a,0) such that

    |b^4+c^4+1|<1/4, |Re(b^2+c^2)|<1/4.

For t>=0 define

    z_2=t b, z_3=t c,
    z_1=sqrt((-1+sqrt(5-4t^4(b^4+c^4)-4t^2(b^2+c^2)))/2).       (A)

Choose both roots principal from t=0. The inner radical has real part
at least 5+3t^4-t^2 >=59/12>4. Its principal square root therefore
has real part >2, so the outer-root argument has positive real part.
Both roots are holomorphic near every real t>=0, and the path lies
on P=0, starts at (r_*,0,0), and stays on that continued graph branch.
The one-variable identity theorem along t gives F(z(t))=0 for all t.
Only F, an ENTIRE finite sum, is being continued here; no physical
scattered field or old Cauchy continuation is involved.

Put v_1(b,c)=(-b^4-c^4)^(1/4), the holomorphic branch near 1, and
v=(v_1,b,c). Expansion of (A) gives z(t)=t v+O(t^-1).
We can choose (b,c) in the indicated open set so the real growth rates
Re(i k e_j.v) are pairwise distinct. To check this crucial step, for a
nonzero REAL difference d=e_j-e_l consider the holomorphic function
d_1 v_1+d_2 b+d_3 c. If its imaginary part were identically zero on an
open set, it would be constant there. At (a,0), its derivatives would give

    d_3=0, d_2-d_1 a^3=0.

Since a^3 is nonreal and d_1,d_2 are real, this forces d=0, contradiction.
Thus the zero set of each rate difference has empty interior. It is
closed and real analytic locally. The complement of the finite union
is nonempty (successively intersect the open dense complements).
Fix such a parameter pair.

If any coefficient is nonzero, take among those the unique maximal
growth rate. Divide F(z(t))=0 by its exponential. Its own term is the
nonzero constant c_j; every other term tends to zero exponentially,
since z(t)=t v+O(t^-1). Contradiction.
For a scaled wall, apply the proven assertion to F(a z), with the
same distinct directions and positive frequency ak. This scaling is
only a proof of the wall lemma, not a change of the original experiment.

## 2. Actual non-scattering exclusion on finite atomic inputs

For a fixed obstacle aK, consider a finite linear combination of its
ACTUAL outgoing plane-wave scattering solutions, with distinct directions.
If its scattered far field is zero, outgoing Rellich implies that its
scattered field is zero in the connected exterior. The total combination
is then just F and has zero boundary trace. Section1 forces every
coefficient to be zero. Thus the actual scattering map is injective on
these finite atomic inputs. This statement uses linear combinations
only to test relations forced by a putative original single-wave collision.
It does not replace the prescribed incident datum by a freely chosen sum.

## 3. Unconditional independence of the doubled OUTER physical trace orbit

Let O=H delta, U_e the actual K total field for incident exp(i kappa e.x),
and g_e=partial_nuK U_e. The 2q functions

    {g_e:e in O} union {conjugate(g_e):e in O}

are complex-linearly independent.
Indeed assume sum(alpha_e g_e+beta_e conjugate(g_e))=0.
The corresponding total field combination has zero value and derivative
on partial K. Local weak zero extension and UCP give zero throughout
the real K exterior. Its nondecaying incident coefficients are
alpha_e+beta_{-e}, since -O=O. Spherical mean square, with cross terms
sinc(kappa R|e-f|), forces alpha_e+beta_{-e}=0 for every e.
The remainder is an outgoing field plus an incoming field, identically zero.
Writing its leading expansion as

    exp(i kappa R) A(omega)+exp(-i kappa R) B(omega)=O(R^-1)

and using radial sequences with exp(2i kappa R)=+1 and -1 gives A=B=0.
Outgoing Rellich applied to sum alpha_e u_e^s makes it zero. The total
sum alpha_e U_e is consequently the finite incident sum, zero on
partial K. Section1 gives alpha=0 and then beta=0.

In particular conjugate fields were used as INCOMING solutions; they
were never identified with the independent outgoing -e fields.

## 4. Equivariant doubled injection at a collision

The real Dirichlet shell operator commutes with every h in H and with
complex conjugation. Its outer normal trace intertwines the H action
and conjugation. If g_delta belongs to TE, covariance therefore puts
every g_e and every conjugate(g_e) in TE. Section3 and trace injectivity
give an H-equivariant injection

    C[H delta] direct-sum C[H delta] -> E_{rho,kappa}.             (B)

Both copies carry the usual real permutation matrices; scalar conjugation
of coefficients is not built into this complex-linear map. Therefore for
every irreducible complex sigma,

    mult_sigma(E)>=2 dim(sigma^Stab(delta)),
    dim_C E>=2q.

All stabilizers and accidental eigenvalue multiplicities remain.
The total multiplicity budget gives at most floor(N_</(2q)) events passing
even the doubled dimension test. Representation tests may remove more.
This is a strictly stronger NECESSARY CONDITION than the one-copy test.
We have not located a particular event which passes the old test but fails
this one; that stronger factual assertion is not needed or made.

## 5. Explicit sector exclusion for all radii

Let C=(-r_*,r_*)^3 and c_cube=pi^2/(4r_*^2).
Zero extension from Omega_rho into C is H-equivariant. In each complete
isotypic sector apply scalar min-max with multiplicity. The strictness
proof is exactly the finite-dimensional intersection/UCP proof in
RESONANCE_LEDGER, restricted to that sector: if equality held, a nonzero
extended vector orthogonal to lower ambient sector eigenmodes would be
an ambient eigenfunction vanishing on an open subset of C. This is
impossible. Thus every ORDERED sector eigenvalue of Omega_rho is strictly
larger than the same ordered sector eigenvalue of C.

If delta's squared coordinates are not all equal, its orbit module contains
V_even, the two-dimensional standard S3 module with coordinate sign flips
acting trivially. Explicitly, the functions
e->sum_j a_j e_j^2 for real sum a_j=0 give a nonzero S3-equivariant map
from the irreducible standard module, hence an injection.
Nonzero follows because some squared coordinates differ and permutations
place them in different positions.

Cube modes are separated products. Coordinate-flip-even modes have all
three indices positive odd integers. Up to energy19 c_cube the only index
orbits are (1,1,1), (3,1,1) and (3,3,1), at energies3,11,19 respectively.
The first is trivial. Each three-element permutation orbit at11 and19
is one trivial line plus one V_even. Hence scalar sector eigenvalues
1 and2 for V_even are11 c_cube, and3 and4 are19 c_cube.
Two copies of V_even in E require at least four scalar sector eigenvectors
at kappa^2, so

    kappa^2 >= lambda_4^{V_even}(Omega_rho)
             > lambda_4^{V_even}(C)=19 c_cube.                    (C)

If all |delta_j|=1/sqrt(3), the orbit contains the character chi of H
given by the product of coordinate signs, trivial on permutations.
The nonzero function e->e_1 e_2 e_3 realizes it.
Its cube sector consists of functions odd in all three coordinates
and symmetric under permutations, hence even positive indices.
The first symmetric product is(2,2,2), energy12 c_cube.
The next is the symmetric sum over(4,2,2), energy24 c_cube.
There are no intervening even-index orbits. The first two scalar chi
sector eigenvalues are therefore12 and24 c_cube.
Two copies of chi in E force

    kappa^2 >= lambda_2^chi(Omega_rho)>24 c_cube.                   (D)

Consequently ALL rho in(0,1) are excluded for every delta whenever
kappa^2<=19 c_cube. For diagonal directions the exclusion extends to
kappa^2<=24 c_cube. Equality is included because sector comparison is
strict. This is an explicitly declared parameter range, not a substitution
for an arbitrary original fixed kappa.

## 6. Nonempty resonant range and honest scope

The ball B_{r_*} is inside K. Its first Dirichlet eigenfunction is
sin(pi r/r_*)/r with regular value at0, and eigenvalue pi^2/r_*^2=4 c_cube.
The strict domain argument gives lambda_1(K)<4 c_cube.
Thus for EVERY kappa^2 in[4 c_cube,19 c_cube], the first shell eigenvalue
has a unique resonant radius, yet the whole family is excluded for all
delta by sections3--5. This certifies that the stated exclusion range is
not merely an empty-resonance range.
The first event alone is already incompatible with simpler tests; its
existence is not evidence of a newly eliminated old-filter survivor.

Old G003/G004 gives only real/imaginary independence for one field.
The supplied MATH-004 is the trace-source correction; MATH-005 concerns a
local toroidal family. These three statements do not contain the explicit
doubled sector bound. The subsequently restored C143 packet007 DOES
subsume the finite-atomic wall-rigidity conclusion; its full proof has now
been read. The finite atomic proof here is only a shorter specialized
derivation. The doubled equivariant injection and explicit cube-sector
consequences must be judged separately, without claiming a new general
non-scattering mechanism.
No exhaustive primary-literature novelty audit or world-first claim is made.

Outside these parameter ranges, (B) remains only a necessary condition.
The complete survivor set may be empty or nonempty; no accidental
multiplicity bound has been assumed. Full physical trace separation
still needs proof for any surviving high block.

Reproduction uses the displayed root family and maximum exponential
comparison, the spherical mean, two radiation sequences, and exact
cube product modes. No numerical search or finite-mode approximation
of a physical field occurs.


# END COMPLETE BODY: results/c152/ATOMIC_AND_TWO_COPY.md


# BEGIN COMPLETE BODY: results/c152/PHYSICAL_EXCLUSION_SMALL_RHO.md
Role: carrying_derivation

# A physical all-mode exclusion from an explicit complex quartic path

Status: AUTHOR_RESEARCH, full candidate derivation, awaiting independent review.
Historical correction after full reading of restored C143 packet002:
the physical small-source continuation method is already present there.
The present explicit path and coordinate-support bound are a rederivation
and numerical-radius increment for this homothetic family, not a new
mechanism. They do not use the unproved C151 continuation or any old
accepted complex transport.

## Statement

Let K, kappa>0, delta in S^2 and D_rho=rho K be exactly the frozen physical
objects. Define

    r_* = sqrt((sqrt(5)-1)/2), c_* = sqrt(2)/5,
    rho_0 = c_*/r_*.

For every 0<rho<=rho_0, and for every original fixed kappa and delta,
the actual outer-obstacle trace g_K is NOT in the complete shell
eigentrace space T_rho E_{rho,kappa}. No restriction on shell resonance,
multiplicity, representation, or frequency is imposed.

More concretely let

    f_rho=U_{D_rho}|partial K,
    ell_rho(h)=integral_partialK conjugate(f_rho) h dS.

Then ell_rho annihilates ALL T_rho E_{rho,kappa}, and

    Im ell_rho(g_K)
      = -kappa ||A_{D_rho}-A_K||_L2(S^2)^2 < 0.

Consequently f_rho is nonzero and

    dist_L2(g_K,T_rho E) >=
      kappa ||A_{D_rho}-A_K||_L2(S^2)^2 / ||f_rho||_L2(partial K) > 0.

The positivity is proved independently below using the explicit path.
It is not inferred from the distance formula or a residual definition.
The inner field occurs only as an annihilator test field. The membership
datum remains the actual g_K of the OUTER obstacle.

## Hypotheses and dependencies

The physical solutions are the original unit-plane-wave sound-soft
solutions with Sommerfeld radiation. Their smooth boundary normal traces,
the physical exterior Green formula, real Helmholtz UCP, outgoing Rellich
uniqueness and the far-field expansion are the standard physical framework.
The trace/gluing equivalence and normal conventions are proved in
PHYSICAL_TRACE_MATCH.md. Below the layer formula, allowed complex domain,
all root choices, polynomial estimate, infinity comparison and annihilator
are derived. No imported C150/C151 field domain or source density is used.

## 1. Actual layer formula on an explicitly paid domain

Write gamma_D=partial_nuD U_D on partial D and
Phi_k(z,S)=exp(i kappa sqrt((z-S).(z-S)))/(4pi sqrt((z-S).(z-S))).
At real exterior points the root is the positive distance.
Exterior Green representation for the scattered field, with nu_D outward
from D, is

    u_D^s = -D_k p - S_k gamma_D + S_k partial_nuD p.

The bounded-domain Green formula for the entire incident plane gives
D_k p-S_k partial_nuD p=0 outside closure(D). Thus

    U_D = p-S_k gamma_D                                      (1)

on the real exterior. This is the ACTUAL normal density, not a freely
chosen single-layer representative or a resonant density coset.

Every S in closure(D_rho) has S_1<=rho r_*.
Consider the open complex domain

    T_rho = {z=x+i y in C^3: x_1>rho r_*+sqrt(y_2^2+y_3^2)}.

For every real S in partial D, q=(z-S)^2 avoids the nonpositive real axis
on T_rho. Indeed q<=0 real would give a.y=0 and |a|<=|y| for a=x-S.
If y!=0, the maximal first component of a vector perpendicular to y
with length <=|y| is sqrt(y_2^2+y_3^2), contradicting
a_1>sqrt(y_2^2+y_3^2). If y=0 then a_1>0, also impossible.
Therefore the principal square root of q is holomorphic and nonzero
throughout T_rho. Compactness of the real source surface gives uniform
kernel bounds on every compact subset, so (1) defines a holomorphic
function there. It agrees with the physical field on the real open
half-space x_1>rho r_*. All sources, roots and plane terms are explicit.

## 2. Exact quartic path and its root labels

Choose sigma in {+1,-1} with sigma delta_2<=0 (either if delta_2=0).
For t>=0 put

    z_2(t)=sigma exp(i pi/4)t, z_3(t)=0,
    z_1(t)=sqrt( (-1+sqrt(5+4t^4-4i t^2))/2 ).             (2)

Both displayed square roots are principal, continued from positive real
values at t=0. The inner radical has positive real part; its square root
has real part at least sqrt(5+4t^4)>1. Thus the argument of the outer
root has positive real part, and both choices are analytic near every
t>=0, with z_1(0)=r_*.
Direct substitution gives

    z_1^4+z_1^2+z_2^4+z_2^2=1,

so the whole path lies on the complexified ORIGINAL quartic Q.
The sign sigma does not alter that identity.

## 3. A global exact bound putting the whole path in T_rho

Let u(t)=Re z_1(t). The principal-root formula gives

    u(t) >= sqrt( (-1+sqrt(5+4t^4))/2 ) =: b(t).

The positive b solves b^4+b^2=1+t^4. Let
a(t)=(t+2/5)/sqrt(2). Exact expansion gives

    a^4+a^2-1-t^4
      = -3t^4/4 + 2t^3/5 +37t^2/50 +58t/125 -571/625.

Use t^3<=(t^4+t^2)/2 and t<=(t^2+1)/2, valid for t>=0.
The right side is at most

    -11t^4/20 +293t^2/250 -426/625
      = -(11/20)(t^2-293/275)^2 -7871/137500 <0.          (3)

Since x^4+x^2 is strictly increasing for positive x,
b(t)>a(t). Therefore, for EVERY t>=0,

    Re z_1(t)-|Im z_2(t)| > sqrt(2)/5 = c_*.

For rho<=rho_0, c_*>=rho r_*. Hence (2) remains in the actual domain
T_rho for its ENTIRE unbounded history, including the endpoint rho=rho_0.
There is no assumed Cauchy continuation through an unpaid kernel contact.

## 4. Consequence of a hypothetical collision

If the far fields agree, Rellich gives U_D=U_K on the K exterior and
the physical U_D is zero on the complete real partial K.
Near (r_*,0,0), U_D is holomorphic by (1). The implicit-function theorem
solves Q for z_1 as a holomorphic function of (z_2,z_3) there.
Restriction of U_D to this graph vanishes for real (z_2,z_3) in an
open real rectangle. Apply the one-variable holomorphic identity theorem
successively in z_2 and z_3: its restriction vanishes on the complex
graph neighborhood. This includes (2) for small t.

Equation (1) and (2) are holomorphic near every finite t>=0. Their
composition vanishes near t=0, so the one-variable identity theorem
continued along the connected positive real t-axis gives

    U_D(z(t))=0 for all t>=0.                              (4)

This only uses the explicitly paid T_rho domain. It does not assume
connectedness of all Q, irreducibility of P, or a global continuation of U_D.

## 5. Physical infinity comparison contradicts (4)

Expanding the exact roots in (2) yields

    z_1(t)=t-(1+i)/(4t)+O(t^-3),
    z(t)=t v+O(t^-1),  v=(1,sigma exp(i pi/4),0).

Here v.v=1+i. Let s=sqrt(1+i) be principal, so Im s>0.
Uniformly for S on the compact real partial D,

    sqrt((z(t)-S)^2)=t s-(v.S)/s+O(t^-1).                 (5)

This is the same principal root as in section1: q/t^2 converges to
1+i in its cut-free neighborhood. Thus, for all large t, the kernel
is bounded in modulus by C exp(-kappa (Im s)t/2)/t.
The fixed actual gamma_D is integrable, so

    S_k gamma_D(z(t)) -> 0 exponentially.

In contrast,

    |p(z(t))|
      =exp[-kappa(delta_1 Im z_1(t)+sigma delta_2 t/sqrt(2))].

Im z_1(t)=O(t^-1) and sigma delta_2<=0. Therefore
liminf |p(z(t))|>=1, and it tends to infinity when sigma delta_2<0.
Equation (1) cannot be zero for all large t, contradicting (4).
Hence the full far fields are unequal. This argument keeps the original
fixed kappa, delta and coefficient one for BOTH obstacles.

## 6. A genuine annihilator of the complete shell trace space

Let f=U_D|partial K, qtilde=partial_nuK U_D|partial K.
For any w in the FULL E, apply Green's identity in the real shell to
w and conjugate(U_D). On the inner wall both values are zero; on the
outer wall w=0. Thus

    ell_rho(Tw)=integral_partialK conjugate(f) Tw=0.        (6)

The physical energy identity for U_D in the same shell gives
Im integral_partialK conjugate(f) qtilde=0.
Outside K, v=U_D-U_K is outgoing, with boundary trace f and derivative
qtilde-g_K. Green on a large truncated exterior, with the inner domain
normal -nu_K, and the outgoing far-field expansion give

    Im integral_partialK conjugate(f)(qtilde-g_K)
       =kappa integral_S2 |A_D-A_K|^2.

Subtracting gives the stated imaginary pairing, strictly negative by
sections2--5. This supplies nonzero pairing with the ACTUAL g_K.
Since ell has L^2 operator norm ||f|| and annihilates TE, Cauchy--Schwarz
gives the strict distance estimate in the statement. This covers every
mode and every multiplicity and does not compute with a truncated basis.

## Scope, first unpaid line and reproduction

The scoped claim excludes the entire radius interval (0,rho_0] for
every kappa and delta, including ALL resonant blocks in that interval.
It does not exclude rho>rho_0, solve arbitrary-k P152 for all radii,
or prove general T_QN/CB. No old Xi interval or C0!=0 theorem is changed.

The exact remaining block is the first full event with rho>rho_0 passing
the applicable representation filters, if that set is nonempty.
Its first unpaid proposition is nonzero actual physical annihilator
pairing (or exact matching) for that COMPLETE block.

Reproduction: substitute (2) into P; verify polynomial expansion (3);
check the two elementary square inequalities; check principal roots and
the uniform expansion (5); then apply the two real Green identities with
the displayed normals. No floating scan, auxiliary illumination, arbitrary
density, spectral simplicity, or free complex loading appears.


# END COMPLETE BODY: results/c152/PHYSICAL_EXCLUSION_SMALL_RHO.md


# BEGIN COMPLETE BODY: results/c152/JOINT_COLLISION_FINITENESS.md
Role: carrying_derivation

# Actual physical collisions are locally finite in the joint parameters

AUTHOR_RESEARCH. Complete candidate proof for fixed delta, independently
testing coordinator005/006. This is not a pointwise answer at an isolated
surviving resonance and is not an accepted result.

## Statement

For the original quartic K and a fixed delta in S^2 define

    C_delta = {(rho,k):0<rho<1, k>0,
               g_K(k,delta) in T_rho E_{rho,k}}.

For every 0<k_-<=k_+<infinity, the set

    C_delta intersect ((0,1) x [k_-,k_+])

is FINITE. The statement includes every multiplicity and every observation
direction. In particular no continuous collision branch exists; all but
finitely many frequencies in each compact positive band exclude the entire
rho family. No assertion says that the finite exceptional set is nonempty,
explicitly located, or already eliminated.

## Dependencies

1. Full physical gluing equivalence in PHYSICAL_TRACE_MATCH.md.
2. The complete ordered spectral construction, small-hole limit and
   thin-shell bound in RESONANCE_LEDGER.md.
3. The independently derived all-frequency physical exclusion for
   0<rho<=rho_0=sqrt(2)/(5r_*) in PHYSICAL_EXCLUSION_SMALL_RHO.md.
   C143 packet002 is its method provenance; no inherited verdict is used.
4. The fixed-K real-analytic complete far field, reconstructed in
   FIXED_PHYSICAL_FOUNDATION.md.

Every carrying proof body will be supplied inside the frozen review proof.
The spectral branch argument needed beyond those bodies is given next.

## 1. Complete local analytic spectral branches

Fix a in (0,1) and use the radial diffeomorphism F_rho from Omega_a to
Omega_rho displayed in RESONANCE_LEDGER. Its coefficients and all spatial
derivatives are real analytic in rho near a; its Jacobian J_rho is positive
and bounded away from zero there. The unitary identification

    (V_rho u)(x)=J_rho(x)^(1/2) u(F_rho(x))

pulls -Delta^D_Omega_rho to a real self-adjoint operator L(rho) on the
fixed L^2(Omega_a). Its common domain is H^2 intersect H_0^1, because
F_rho and its inverse are smooth boundary diffeomorphisms and the
Dirichlet Laplacian has that domain on a smooth bounded shell.
As a map from this domain with its H^2 norm to L^2, L(rho) is analytic.
It has compact resolvent.

Here the standard smooth-domain H^2 estimate has its exact usual
hypotheses: a strongly elliptic second-order divergence operator with
smooth coefficients, homogeneous Dirichlet boundary, and L^2 right side
on a bounded smooth domain. It gives ||u||H2<=C(||Lu||2+||u||2).
It follows locally by tangential difference quotients in flattened
boundary charts and solving the equation for the second normal
derivative, whose ellipticity coefficient is bounded below; interior
difference quotients handle interior charts. A finite partition of unity
absorbs first derivative terms. This applies uniformly for rho near a.

If z is in the resolvent of L(a), factor L(rho)-z through L(a)-z.
The difference composed with (L(a)-z)^-1 tends to zero in L^2 operator
norm. The Neumann series therefore proves analytic resolvent dependence.
For a contour enclosing any finite isolated cluster of L(a), the Riesz
projection is analytic, finite rank, and maps analytically into H^2.
For real rho it is a real orthogonal projection. Project a real basis
of its range at a and multiply by the inverse square root of its analytic
Gram matrix. This produces a real analytic orthonormal frame of the
ENTIRE cluster. The operator restricted to that frame is a real symmetric
analytic finite matrix.

For clarity the local diagonalization fact for such a matrix does not
need a simplicity premise. It follows by induction on its dimension.
If the matrix at a has distinct eigenvalue groups, analytic Riesz
projections and the preceding Gram construction split it into smaller
analytic symmetric blocks. If it is scalar at a, subtract its analytic
scalar trace/dimension. If the remainder is identically zero, any fixed
frame suffices. Otherwise divide by the first nonzero power of rho-a.
The resulting analytic symmetric matrix has nonscalar value at a, so
it splits into strictly smaller blocks. Induction diagonalizes them.
Multiplying back and restoring the scalar term gives analytic eigenvalues
and a complete analytic orthonormal eigenbasis locally, including all
crossings and all repeated eigenvalues.

Thus every local resonance near any fixed positive (rho,k) is on one
of finitely many curves k=sqrt(lambda_j(rho)). These are analytic
BRANCHES, not a false claim that globally ordered eigenvalues are analytic.

## 2. Positive Hadamard matrix, including multiplicity

Let w(rho) be a normalized analytic eigenfunction branch in the physical
shell, obtained by the preceding pullback. Differentiating in the
Eulerian sense gives

    (-Delta-lambda) dot w=lambda' w,
    dot w=-(V.nu_Omega) partial_nuOmega w on the boundary.

The outer wall is fixed. The velocity of x in the inner wall is V=x/rho,
and its outward SHELL normal is -nu_D. Green's identity between dot w
and w (or their complex conjugates for a complex frame) yields

    lambda'(rho)
      =int_partial(rho K) (x.nu_D/rho) |partial_nuD w|^2 dS.  (J1)

The sign is positive. K is strictly star-shaped and x.nu_D/rho>0
everywhere on this compact wall. If the integral vanished, w and its
normal derivative would vanish there. Weak zero extension and UCP
would imply w=0, contradicting normalization. Hence lambda'>0.

At a multiple eigenvalue the full Hermitian form

    Q(w,v)=int_partial(rho K) (x.nu_D/rho)
                      partial_nuD w conjugate(partial_nuD v) dS

is positive definite on the COMPLETE eigenspace by the same argument.
The derivatives of analytic branches are the diagonal values in a frame
diagonalizing this first variation, so none is lost or made zero by a
crossing. Equation (J1) was derived for each analytic branch directly;
no generic multiplicity assumption enters.

## 3. Continuing a branch to a fixed smaller positive rho

Take any local branch through (b,lambda_b), with b>rho_0, and fix
a_0=rho_0/2. Continue it left wherever possible using section1.
By (J1) its eigenvalue remains at most a fixed finite M and at least
lambda_1(K)>0. Only finitely many ordered indices can occur below M:
lambda_n(Omega_rho)>lambda_n(K) and the latter tend to infinity.

Suppose maximal continuation stopped at some c in [a_0,b). Monotonicity
gives a finite limiting eigenvalue lambda_c as rho decreases to c.
Continuity of the finitely many relevant ordered eigenvalues implies
that lambda_c belongs to the spectrum at c. A neighborhood of that
finite cluster has a complete list of analytic branches across c by
section1. Distinct analytic functions in this finite list either agree
identically near c or have no intersections on a sufficiently small
punctured one-sided interval next to c: zeros of their nonzero analytic
differences cannot accumulate at c. On that interval the continued branch
must therefore agree with one of those local analytic branches, throughout
the interval. It extends across c, a contradiction.

The same argument at a_0 extends to a neighborhood of that endpoint.
Hence each branch can be continued real analytically along an interval
containing [a_0,b]. Choices among identical branches do not alter lambda
or the residual used next. There is no assumption of a global ordered
analytic labelling and no uncontrolled passage through infinitely many
crossings accumulating at an interior endpoint.

## 4. Actual full physical residual and nonidentity

Along such a branch put k(rho)=sqrt(lambda(rho)) and define, in L^2(S^2),

    R(rho)=rho A_K(.;rho k(rho),delta)-A_K(.;k(rho),delta).   (J2)

This is exactly A_(rho K)-A_K by physical scale covariance. It uses the
ONE fixed obstacle K and the SAME prescribed direction and unit incident
coefficient at each point. The fixed-K frequency analyticity makes R
real analytic into L^2 locally along the entire continued branch.
Both frequency arguments stay positive. No analytic inverse for an
uncontrolled class of moving obstacles is assumed.

If R vanished on a nonempty open subinterval, the Banach-valued analytic
identity theorem would propagate zero along the continued branch to a_0.
That theorem follows simply by applying continuous linear functionals,
using the scalar identity theorem, and separating points of L^2.
At a_0 the independent small-radius physical theorem forbids exact far
field equality at EVERY positive frequency, including k(a_0).
This contradiction proves that R is not identically zero on any local
resonance branch.

The argument continues a HYPOTHETICAL INTERVAL of equalities by an analytic
identity theorem. It does not continue or iterate one isolated-frequency
equality, differentiate a zero equality away from its actual parameter,
or replace the physical residual by arbitrary spectral coefficients.

## 5. Isolated zeros and compactness

A nonidentically zero real analytic map from an interval to L^2 has
isolated zeros. At any zero, unless all Taylor coefficients vanish,
there is a first nonzero vector coefficient v_m, and
R(t)=(t-t0)^m(v_m+O(t-t0)) in norm. The factor in parentheses stays
nonzero nearby. If all coefficients vanished, identity would give the
already excluded identically-zero case.

Every collision is a shell resonance by gluing. In a neighborhood of
each positive pair, only finitely many complete local spectral branches
can meet a bounded frequency interval, by section1 and the finite
ordered-index bound. Each branch has isolated physical zeros by sections
3--4, even at a repeated eigenvalue. Thus C_delta is locally finite in
(0,1)x(0,infinity).

Finally the small-radius theorem and the thin-shell bound place every
collision in the band [k_-,k_+] inside the compact rectangle

    [rho_0, 1-pi/(k_+ R_max)] x [k_-,k_+].               (J3)

If the right rho endpoint is <=rho_0 the set is empty. Otherwise this
rectangle lies strictly inside the open parameter domain. A locally
finite set has finite intersection with a compact set: finitely many
neighborhoods each meeting it in finitely many points cover the rectangle.
This proves the statement.

## Scope, novelty and first unpaid proposition

This is an actual complete-physical residual result: it rules out a
continuous family of collisions and excludes the entire rho family for
all but finitely many frequencies in each fixed compact positive band.
It does not compute the exceptional frequencies, rule out one isolated
pair, or solve arbitrary fixed-k C152.

The analytic isolation principle is classical. Coordinator006's discussion
of Liu arXiv:2408.10132 concerns a fixed pair of obstacles before an
almost-sure assertion and is only a quantifier diagnostic, not a theorem
used here. No worldwide novelty claim is made.

The first unpaid main-target proposition remains strict nonzero pairing
of the actual annihilator with g_K at the first complete surviving
isolated block, or exact matching with full physical gluing if it vanishes.
No high-frequency theorem is used in this proof.


# END COMPLETE BODY: results/c152/JOINT_COLLISION_FINITENESS.md


# BEGIN COMPLETE BODY: data/c152.refs/C143_PROOF_002.md
Role: provenance_only

# Actual competitor sources: original-branch exclusion and first contact

Author proof for STATEMENT_PACKET_002.md. No independent acceptance.
All pairings below are bilinear; complex dots are bilinear and ||.|| is
Hermitian. Norms of actual real data are not complex continuation inputs.

## 1. Fixed physical foundation and both sources

The sole imported local physical theorem is local-C048, Appendix F section
2, in data/c143.refs/C048_P.md, lines 1-46, read in full. Its used statement:
for a fixed smooth bounded obstacle with connected exterior and fixed real
kappa>0, the outgoing exterior Dirichlet problem has a unique solution for
each H^(1/2) boundary datum, bounded in H1 on a fixed enclosing annulus,
with bounded H^(-1/2) normal trace. Smooth data have smooth traces; the
actual differentiated far-field expansion and the Rellich implication hold.
No interior nonresonance or uniform inverse over changing obstacles is
required. The complete fixed source and exact binding are in the dependency
packet. Its proof uses the entire outgoing spherical DtN and positive
imaginary flux in every mode, not a frequency exclusion.

Normalize the physical field by

    y=O^T(x-c)/a, kappa=ka, delta=O^T d,
    u_D(y)=exp(-ik d.c)U_D(c+aOy), p(y)=exp(i kappa delta.y).

Let Gamma_D=partial D in these coordinates, nu point into its own connected
exterior G_D, gamma=partial_nu u_D, s=u_D-p and t=gamma-partial_nu p.
For real exterior points define Phi_+=exp(i kappa r)/(4pi r),
S_+g=<g,Phi_+> and D_+f=integral f partial_nu_v Phi_+. The convention is
(Delta+kappa^2)Phi_+=-delta. Exterior Green identity with the actual outgoing
asymptotics gives the COMPLETE formula

    s=D_+(-p)-S_+t=-D_+p-S_+gamma+S_+(partial_nu p).       (1.1)

The entire plane solves Helmholtz on all of D, whatever its shape. Bounded
domain Green identity therefore gives

    D_+p-S_+(partial_nu p)=0 outside closure(D),
    D_+p-S_+(partial_nu p)=-p inside D.                  (1.2)

The exterior line alone yields

    u_D=p-S_+gamma on G_D.                              (1.3)

It is an identity of physical exterior germs. Its piecewise interior
evaluation is not used as continuation. On any continuation chain common
to the two full source terms, (1.2)'s exterior zero identity continues as
zero. Thus using (1.3) on such a chain retains the compensation in (1.1).

Define the FULL reflected initial germ u_D^sharp(y)=conjugate(u_D(conjugate y))
near a real exterior point. Since sources are real and the initial distance
is positive,

    u_D^sharp=p^- - S_- bar(gamma),  p^-=exp(-i kappa delta.y),
    Phi_-=exp(-i kappa r)/(4pi r).                       (1.4)

This is a reflection of the actual germ, not a second illumination. The
incoming bounded-plane identity has the same signs as (1.2).

For the fixed D let N_D=||gamma||H^(-1/2)(Gamma_D). With compatible surface
Sobolev norms, the actual outgoing DtN gives

    N_D<=sqrt(area(Gamma_D))[kappa+C_nu,D sqrt(1+kappa^2)]. (1.5)

Here C_nu,D is paid by the fixed positive real problem in C048: an annular
form bound C_b, fixed collar lift C_E and its inverse bound 1/beta give
C_nu,D<=C_b C_E^2(1+C_b/beta). These are fixed real-problem inputs. The
existence of a finite bound, not a numerical value or uniform class bound,
is all that the contradiction uses. Radii below are paid separately by
explicit source geometry.

## 2. Two actual wall parameters and the escape germ

The real quartic has Hessian diag(2+12y_i^2)>0. Each ray crosses it once,
rho<=|y|<1 on its boundary, and rho^2+rho^4=1. In particular rho>3/4.
For the central theorem closure(D) is strictly inside K, hence G_K is a
connected subset of G_D. Equal far fields and Rellich identify the actual
fields on G_K. Since u_D is defined in a full real neighborhood of Gamma_K,
its trace is zero on that entire wall. For the broader theorem the stipulated
visible collar gives precisely the same conclusion on V, with no assertion
in a hidden common-fluid component.

Constant-coefficient interior Helmholtz solutions are real analytic: the
function exp(kappa t)u(y) is harmonic in one extra real variable, and the
harmonic mean-value derivative estimates yield factorial derivative bounds.
Thus u_D has a full holomorphic germ near the real fluid point b. This is
INTERIOR regularity of D's actual field. No analytic boundary regularity of
D or of the reference's normal quotient is being used.

First take Q=I, b=rho e1. Since P_1(b)>0, the implicit theorem writes the
complex quartic as y1=g(s,t) for independent complex s=y2,t=y3 near zero.
Both u_D(g(s,t),s,t) and u_D^sharp(g(s,t),s,t) vanish for all small real s,t.
The one-variable identity theorem in s, and then in t, gives vanishing on
the FULL two-variable complex wall germ. A scalar curve identity alone
would not justify this step.

For

    f(z)=(1-z^2-z^4)/(2z^4), Lambda^4=f(z),
    Y(z)=z(1,Lambda(z),i Lambda(z)),                     (2.1)

direct substitution gives P(Y)=0 and Y.Y=z^2. At (z,lambda)=(rho,0), the
equation z^2+z^4(1+2lambda^4)=1 has nonzero z derivative. Hence it gives
z=zeta(lambda); the resulting curve lies in the full wall germ. This pays
the attachment at the apparent fourth-root endpoint.

The only zeros of f are +/-rho and +/-i eta, eta^2=(1+sqrt(5))/2; its only
pole is zero. A logarithm on Re z>rho defines Lambda there, chosen on the
positive ray as Lambda=exp(i pi/4)L, L=(-f)^(1/4)>0. It attaches to the
preceding wall germ. On this ray

    L^4=1/2+1/(2z^2)-1/(2z^4)<=5/8,
    omega=Y/z,
    ||omega||^2=1+2L^2<(13/8)^2,
    ||Re omega||^2=1+L^2<(27/20)^2.                     (2.2)

The maximum 5/8 follows by differentiation, at z=sqrt(2). The last two
strict rational bounds follow by squaring positive quantities. Also
Y=R+iI has R.I=0, R=z(1,L/sqrt(2),-L/sqrt(2)) and
I=z(0,L/sqrt(2),L/sqrt(2)). A signed coordinate permutation preserves all
these norms, P, and the argument with b=Q rho e1. The original incident
phase is retained; no restriction on delta is used.

## 3. Central competitors: a full principal-root tube

Assume closure(D) is contained in B_(3/10)(0). Put r0=3/10. Every real source
v in Gamma_D satisfies |v|<=r0. For the target center Y(z), |R|>=z>rho>r0.
Minimizing |v-R|^2 over the closed real source ball gives exactly

    Re q_v(Y)=z^2-2R.v+|v|^2
       >=z^2-2r0|R|+r0^2,
    q_v(y)=(y-v).(y-v).                               (3.1)

This is not an invalid replacement of |v|^2 by r0^2; it is the minimum of
the WHOLE quadratic over the ball, attained in the direction of R.
Write t=r0/z<2/5. By (2.2),

    Re q_v(Y)/z^2>=1-(27/10)t+t^2>=2/25.              (3.2)

The quadratic decreases on [0,2/5]. For every full complex displacement
||h||<z/100,

    |q_v(Y+h)-q_v(Y)|
       <=2||Y-v||||h||+||h||^2
       <[2(13/8+2/5)/100+1/10000]z^2
       =(203/5000)z^2.

It follows that, on every THREE-dimensional complex ball B(Y(z),z/100),

    Re q_v> (197/5000)z^2,
    m z<|sqrt(q_v)|<M z,
    m=sqrt(197/5000), M=407/200.                       (3.3)

The upper bound uses ||Y+h-v||<(13/8+1/100+2/5)z=M z.
The principal square root is holomorphic for Re q>0, jointly smooth in the
actual real source, and compatible on ALL overlaps. In this particular
tube it is a single-valued function on the geometric union, because one
global principal-root choice is available. This is a proved additional
feature of (3.3), not the convention for an arbitrary chain or packet 001's
nontrivial loop. The conjugate tube obeys the same bound. The union contains
b for centers sufficiently near rho and the root there is the positive
physical distance for every source.

For clarity, the tube has an actual transverse norm bound as well. On a
compact segment rho<z<=Z, set r_*=m rho, R_*=M Z and

    C0=exp(kappa R_*)/(4pi r_*),
    C1=C0(kappa+1/r_*)R_*/r_*.

Then |Phi_+/-|<=C0 and ||grad_v Phi_+/-||<=C1. The source H^(1/2) norm is
at most sqrt(area(Gamma_D))sqrt(C0^2+C1^2). By (1.5) this pays the norm of
the actual source integral, and

    |u_D|, |u_D^sharp|
      <=exp(327 kappa Z/200)+N_D sqrt(area(Gamma_D))sqrt(C0^2+C1^2). (3.4)

The plane bound uses ||Im(Y+h)||<327z/200. At each center, a polydisk of
radius z/(200sqrt(3)) lies in its ball, so Cauchy bounds give all transverse
derivatives, with factor alpha!(200sqrt(3)/z)^|alpha|. Uniform source C1
bounds justify holomorphy and differentiation under the actual dual pairing.
No continuation of a density, no analytic source cutoff, and no uniform
inverse over D are postulated.

Equations (1.3)-(1.4) now define the continuation of the INITIAL physical
germs on the tube. Their restrictions to Y vanish near the start by section
2. Holomorphic identity on overlapping neighborhoods of each real z>rho
propagates both zero identities along the entire positive ray. An all-Q
angular product domain is neither defined nor used.

## 4. The paid tail and the central contradiction

Here and for the broader theorem choose R_D=max(1,sup_(Gamma_D)|v|).
For z>48R_D and ||omega||<=2, omega.omega=1, put

    h0^2=1-2omega.v/z+|v|^2/z^2,  h0 near 1,
    psi=z(h0-1)=(-2omega.v+|v|^2/z)/(h0+1).

Then |h0^2-1|<=193/2304, |h0|>1/2, |h0+1|>=1 and |psi|<5R_D.
For each sign,

    z exp(-/+i kappa z)Phi_+/-=exp(+/-i kappa psi)/(4pi h0).

The source derivatives satisfy ||grad_v psi||<5 and ||grad_v h0||<5/z.
Thus the normalized kernels have C1 source bounds

    C_tail=exp(5kappa R_D)/(2pi),
    ||grad_v K_+/-||<=C_tail(5kappa+1).

With

    B_D=N_D sqrt(area(Gamma_D)) C_tail sqrt(1+(5kappa+1)^2),

we obtain

    |S_+/-gamma(z omega)|, |S_+/-bar(gamma)(z omega)|<=B_D/z. (4.1)

The equal norm of gamma and its conjugate is used; z is real, so the
removed phases have modulus one. These are complete source integrals.
For the central tube its principal root equals z h0 on the tail, since
both are the principal root with positive real part. The two zero equations
are consequently p=S_+gamma and p^-=S_-bar(gamma). Multiplication yields

    1=|p(Y)p^-(Y)|<=B_D^2/z^2,

impossible for z>max(48R_D,B_D). This proves T_central_Q1 at every positive
kappa, including every interior resonance. Scaling back gives exactly the
physical ball stated in the theorem and the original coefficient-one plane.

## 5. Absence of source incidence would suffice for a visible competitor

Now drop the central-ball hypothesis. Retain the visible real patch at b,
and suppose for contradiction that q_v(QY(z))!=0 for every z>rho and every
actual source v in Gamma_D. At z=rho the positive real distances are also
nonzero, since b lies in the open fluid G_D. Compactness and continuity give
a positive initial gap and a physical holomorphic source germ at b.

For any compact parameter interval I contained in (rho,infinity), define
the CONCRETE geometric quantities

    eta_I=min_(z in I,v in Gamma_D)|q_v(QY(z))|>0,
    M_I=max_(z in I,v in Gamma_D)||QY(z)-v||,
    r_I=min(1,eta_I/[4(M_I+1)]).

On each ball of radius r_I about this segment, variation of q is bounded
by (2M_I+1)r_I<=eta_I/2. Thus |q|>=eta_I/2 and |sqrt(q)|>=sqrt(eta_I/2).
A finite chain of overlapping such balls transports the initially positive
root, smoothly in v, and both full field germs. Local square roots on each
ball exist because it is simply connected and q has no zero. Their signs
on overlaps are fixed by the preceding germ and vary continuously in v.
The initial global source root trivializes this choice along the interval.

These are explicit conditional geometric radii, not hidden analytic norms.
Putting r_*=sqrt(eta_I/2), R_*=M_I+1 in the kernel bounds of section 3,
and using (1.5), gives a finite actual full-germ norm on every compact
segment. The statement is about compatible germs along the path. If a
projected ball is revisited, its continued germ need not equal its earlier
germ. No geometric-union single-valuedness is inferred.

The two-variable initial zero identities from section 2 therefore propagate
along this chain. On the large positive tail compare the transported root
r(z,v) with the standard root z h0 of section 4. The quotient is in {+1,-1}
and is continuous in (z,v). Because the CB wall Gamma_D is connected and
the tail interval is connected, it is one constant sigma. It follows that

    u_D^path=p-sigma S_sigma gamma,
    (u_D^sharp)^path=p^- -sigma S_(-sigma)bar(gamma).    (5.1)

This accounts for the denominator sign as well as the exponential sign.
For sigma=-1 the outgoing kernel returns as -Phi_-, exactly as in packet
001; it is not an outgoing physical germ on the tail, but (4.1) bounds it.
Both expressions in (5.1) are zero. Their product and (4.1) again imply
1<=B_D^2/z^2. This is a contradiction for either sigma. Thus a finite real
source incidence is NECESSARY under the stated visibility hypothesis.

The proof does not identify incidence with a singularity. It proves that
a hypothetical absence of all incidence would be strong enough to force
an impossible original-branch zero continuation with its actual sources.

## 6. The first contact is a real-cycle tangency

There is a source-free interval immediately after rho, since b is a real
fluid point at positive distance from Gamma_D. There are no incidences
for z>48R_D by the estimate for h0 in section 4. The nonempty incidence
parameter set is closed in the remaining compact interval, so its minimum
z_*>rho is attained at a source v_*.

Write QY(z_*)=R+iI. Then I!=0, R.I=0 and incidence says

    |v_*-R|^2=|I|^2, (v_*-R).I=0.                    (6.1)

Use a smooth real chart on Gamma_D and define F=(Re q,Im q). If its source
derivative were invertible at (z_*,v_*), the real implicit function theorem
would give a source zero for nearby z BOTH before and after z_*, contradicting
minimality. Thus its rank is less than two. Rank zero is impossible: the
two ambient source gradients 2(v_*-R) and -2I are nonzero orthogonal vectors
and cannot both be normal to the same real two-dimensional tangent plane.
The rank is exactly one. A nonzero real linear combination of v_*-R and I
is normal to the source wall. Equivalently,

    nu_D(v_*).[(v_*-R) cross I]=0.                    (6.2)

This is only real-cycle tangency. The complex-linear differential of q on
the complexified REAL tangent plane is nonzero: otherwise both real and
imaginary parts of Y-v would be parallel to the same real normal, contrary
to (6.1). This linear-algebra statement makes no claim that smooth D has
been holomorphically complexified. It certainly does not identify chi(Y)
with a source characteristic condition.

For Q=I the incidence equations reduce explicitly to

    v2+v3=0, v=(x,t,-t),
    (x-z)^2+2(t-zL/sqrt(2))^2=z^2 L^2.

There is no quartic equation on v here: these are the ACTUAL competitor's
sources, which lie on Gamma_D. Imposing P(v)=0 would change the object.

## 7. Hostile tests, dependency boundary and first open arrow

The central result does not assume D contains the origin. The quadratic
minimum in (3.1) uses the whole real ball, so cavities of that source set,
arbitrary smooth shape, and all directions delta are covered. The field
is continued using D's actual density and full plane-source compensation.
Analyticity at the starting wall is interior analyticity of u_D, fully
paid by b in G_D; it is not an analytic-boundary theorem for u_K or D.

The contact necessity is not, by itself, the missing specifically sound-soft
argument. A compact representation surface with BOTH actual trace terms
also has a bounded-angle O(1/z) tail whenever a full nonincident source
chain is paid. A hypothetical absence theorem for every smaller interior
representation surface would therefore contradict the analytic-collar
hostile test once its regularity premise is paid. We assert no such absence
theorem. The actual zero trace on D justifies (1.3), but the remaining
source-period problem must use more than this geometric contact necessity.

For an arbitrary equal-data pair the required visible patch may fail.
In particular the theorem cannot be applied to D=K: b is then on the actual
source wall, not in G_D, and diagonal incidence is present at the start.
For closure(D) contained in K, visibility is paid, but source incidences
can occur. No deformation within an arbitrarily small collar is asserted
to remove them. Rank-one first contact is not a nondegenerate fold theorem,
and no actual branch singularity follows from it. Additional period data
or cancellation may matter.

Only C048 Appendix F is imported as a physical theorem. The coordinator's
central note supplied the proposed estimate, which sections 2-4 derive and
check independently. The source-incidence and primary-source-screen notes
are diagnostic context, not imported analytic-continuation theorems. All
new carrying reasoning is displayed here; no unarchived regularity source,
Fredholm determinant expansion, geometry scan or symbolic computation is
required. No global literature novelty is asserted.

The first open arrow for arbitrary CB is now concrete: continue or otherwise
control the ACTUAL physical germ through its required real-source incidences
while also paying visibility when the reference wall is hidden. Neither
step is supplied here. T_Q1 and general CB remain UNRESOLVED.

# theorem T_central_Q1 and T_visible_source_contact

## statement

The two intermediate statements are exactly STATEMENT_PACKET_002.md.
They restrict the scope of these results explicitly and do not alter T_Q1.

## proof

Sections 1-4 prove the central exclusion. Sections 1-2 and 4-6 prove the
necessary source contact and its first-contact condition. Section 7 records
the limitations. Independent review is a coordinator-owned later gate.


# END COMPLETE BODY: data/c152.refs/C143_PROOF_002.md


# BEGIN COMPLETE BODY: data/c152.refs/C143_DEPENDENCIES_002.md
Role: provenance_only

# C143 packet 002 dependency boundary

Review target: T_central_Q1, with the explicitly conditional
T_visible_source_contact and its first-contact condition. CHECKPOINT;
independent acceptance absent. T_Q1 and general CB remain UNRESOLVED.

## Carrying sources

1. STATEMENT_PACKET_002.md and PROOF_PACKET_002.md, complete. The proof
   includes both source terms, their exact plane compensation, full source
   bounds and actual sharp, the two-parameter wall identity, principal tube,
   complete two-sign tail, and all first-contact arguments. No assertion
   from packet 001 is needed as an unproved premise.
2. local-C048, theorem_id=Appendix F section 2, arXiv_id=not applicable:
   data/c143.refs/C048_P.md, lines 1-46, the complete carrying Appendix F.
   Fixed ref 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; upstream path
   research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md.
   Whole-file SHA-256
   869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.
   Full used theorem: a fixed smooth bounded obstacle with connected
   exterior has a uniquely solvable outgoing exterior Dirichlet problem
   at each fixed real kappa>0, for arbitrary H^(1/2) data; the annular H1
   solution and H^(-1/2) normal trace are bounded, smooth data give smooth
   traces, differentiated radiation asymptotics hold, and a zero full far
   field forces a zero outgoing field. Interior resonances are allowed.
   The Appendix's complete outgoing DtN/flux/regularity proof was read.

The elementary interior-analyticity argument is given in the proof. The
implicit and identity theorems, square-root lifting on nonzero balls,
Sobolev duality, and compactness are applied with their hypotheses displayed.
No analytic-boundary theorem is used: the starting point is in D's actual
OPEN fluid. In particular no excluded quotient-pole supplement is restored.

## Context and provenance, not imported theorems

COORDINATOR_CENTRAL_COMPETITOR_003.md proposed the central-ball estimate.
The full candidate was read and each numerical/geometric step was checked
in PROOF_PACKET_002.md. The theorem is not claimed globally first.

COORDINATOR_SOURCE_BOUNDARY_004.md was read before freezing this packet.
Its warning is retained: smaller representation surfaces need not avoid
incidence; a two-trace representation surface is not a physical zero wall.
The necessary-contact theorem does not overcome that distinction and is
not relabeled uniqueness. Even a general compact two-trace representation,
if it has the same initial zero germ and an incidence-free path, has an
O(1/z) two-sign tail; therefore the contact condition alone cannot supply
the specifically sound-soft step still missing for the general problem.

COORDINATOR_SOURCE_GEOMETRY_001.md and
COORDINATOR_PRIMARY_SOURCE_SCREEN_002.md are diagnostics only. No unexamined
Fredholm determinant formula, common-cycle bound or cycle surgery is used.
No download refusal or native retrieval refusal was retried.

The C142 extension's exact accepted scope remains the product-continuation
obstruction and conditional criterion already logged for packet 001. Its
escape curve is rederived here, not imported with a continuation premise.
Packet 001 is an immutable earlier intermediate, not acceptance for this one.

## Evidence, limits and exact remaining arrow

The rational arithmetic and analytic estimates are displayed in full; no
new computation or geometry search was executed for this packet. The actual
real trace norm comes from the fixed positive problem, while the central
radius is explicitly z/100 and the source gap is 197z^2/5000. For the contact
theorem the conditional radius uses only the actual geometric minimum eta_I,
not an unknown analytic norm. No uniform inverse over all D is asserted.

The central result excludes a genuine class of original-branch competitors
at every kappa, without demanding return preservation. The contact result
is a necessary geometric condition under paid visibility, not a sufficient
condition for physical singularity or nonuniqueness. The first contact is
rank one, but nondegeneracy, a residue, and the actual continued source period
have not been proved.

First open arrow: control actual incidences (or exploit the physical zero
trace in another way), together with hidden reference-wall accessibility,
to exclude EVERY distinct complete original-branch zero wall. This packet
does not prove that arrow. Coordinator-owned independent review is required
before any accepted label; at most one review may be in flight.


# END COMPLETE BODY: data/c152.refs/C143_DEPENDENCIES_002.md


# BEGIN COMPLETE BODY: data/c152.refs/C143_PROOF_007.md
Role: provenance_only

# Complete proof candidate: bounded entire rigidity and paid full-Green periods

AUTHOR_RESEARCH / CHECKPOINT. No previous review is a premise. All variables
below are the normalized variables for the SAME epsilon=1 quartic. The
proof is analytic; no floating computation, geometry search or Lean claim
is used. We prove the regularity input needed here rather than assume a
nonresonance condition or import an unread boundary theorem.

## 1. The full complex quartic is smooth and connected

Write Q={z in C^3:P(z)=0}. Since
P_j=2z_j(1+2z_j^2), simultaneous vanishing of its three derivatives forces
each z_j to be 0 or to have square -1/2. At such a point P=-1-m/4, with
m in {0,1,2,3}, never zero. Thus Q is a smooth complex hypersurface.

Here is a direct connectedness proof, avoiding any implicit irreducibility
assumption. Put B(z_2,z_3)=z_2^4+z_2^2+z_3^4+z_3^2-1 and
V=C^2 minus {B=0 or B=1/4}. Any two points of V can be joined on their
complex affine line with finitely many parameter values removed: the
polynomial B(B-1/4) on that line is not identically zero, since its endpoint
values are nonzero. Hence V is path connected. Over V the equation
z_1^4+z_1^2+B=0 is an unramified four-sheet cover, with roots

 z_1=+/-sqrt(u_+), +/-sqrt(u_-),
 u_+/-=(-1+/-sqrt(1-4B))/2.                         (1.1)

Its monodromy is transitive. To see actual base loops, restrict to z_3=0
and use z_2(B)=sqrt((-1+sqrt(5+4B))/2), which is single-valued near a
thin simply connected neighborhood of [0,1/4]. At a base B_* in (0,1/4),
a small loop around B=0 exchanges the two square roots of u_+ and leaves
the two roots of u_- fixed. A loop around B=1/4 interchanges the u_+ and
u_- groups. Both loops lift to CLOSED loops in the (z_2,z_3) base using
the displayed z_2(B). The first transposition and its conjugate under the
second loop, together with the second loop, act transitively on all four
roots. A cover over a path-connected base with transitive monodromy is
connected: lift a base path to a fixed fiber and then these loops to reach
each sheet. Thus Q over V is connected.

Every point of Q over B=0 or 1/4 is a limit of this connected open subset.
Indeed the critical values of B are -1,-5/4,-3/2, so B is a submersion on
these two exceptional fibers, and all polynomial roots are limits of roots
over neighboring nonexceptional B. Therefore Q is connected.

At every real point of Gamma, some P_j is nonzero. The implicit function
chart on Q with the other two complex coordinates as parameters maps the
real parameters to Gamma. A holomorphic function zero on an open real
two-parameter patch is zero on the complex chart: apply the one-variable
identity theorem successively to the two variables on a small polydisk.
Analytic uniqueness on the connected complex manifold Q now shows that
w=0 on ALL of Q if it vanishes on the stated real patch. Since dP is
nowhere zero on Q, local coordinates (P,z_j,z_l) show that

                         w=P f                              (1.2)

with f holomorphic locally across Q. Off Q put f=w/P; these local definitions
agree. Thus f is entire on C^3. This is full three-variable division, not
division merely along a scalar escape curve.

## 2. Exact exponential type and its preservation under division

Use the Fourier convention hat g(xi)=integral exp(-i x.xi)g(x) dx, with
inverse factor (2 pi)^-3. Bounded real w is tempered. Its real Helmholtz
equation gives (kappa^2-|xi|^2)hat w=0, so hat w is supported on S_kappa.
There are no normal derivatives of a sphere delta in this distribution:
in local coordinates (rho,t) with rho=|xi|^2-kappa^2, every test function
whose restriction to rho=0 is zero is rho times a smooth test function.
The multiplier equation annihilates it. A partition of unity and a radial
cutoff therefore identify hat w with a distribution a on S^2, acting only
on restriction xi=kappa theta. Compactness gives a finite order N, so its
inverse transform has the entire extension

 w(z)=(2 pi)^-3 <a(theta),exp(i kappa theta.z)>,
 |w(z)|<=C(1+|z|)^N exp(kappa |Im z|).              (2.1)

The extension agrees with the original w on real R^3 as distributions and
then pointwise. Successive one-variable uniqueness makes them identical
on C^3. No L2 or measure assumption on a is made; a plane wave is allowed.

The quotient f in (1.2) has the SAME bound (2.1), with a changed constant.
For fixed z_2,z_3 let r_1,...,r_4 be the four roots of P as a monic
polynomial in z_1, counted with multiplicity. For each z choose R in [1,2]
whose distance from every |r_j-z_1| is at least eta=1/16. Four forbidden
intervals have total length at most 8 eta=1/2, so such R exists. On the
circle |zeta-z_1|=R all four factors have modulus at least eta, hence
|P(zeta,z_2,z_3)|>=eta^4. Cauchy's formula for the ENTIRE f gives

 |f(z)|<=eta^-4 sup_{|zeta-z_1|=R}|w(zeta,z_2,z_3)|
       <=C'(1+|z|)^N exp(kappa |Im z|).            (2.2)

The bounded radius changes the exponential constant only by exp(2 kappa).
For real r=|x|>=2, sum x_j^4>=r^4/3, so P(x)>=r^4/4. Real boundedness
of w and (1.2) imply f(x)=O(r^-4). On compact sets f is smooth. Consequently

             x^alpha f in L2(R^3) for |alpha|<=2.             (2.3)

The borderline next integer moment is NOT asserted at this point.

## 3. Fourier support, H2 clamping and the full operator

For clarity the support consequence of (2.2) is proved here. Let psi be a
smooth compactly supported frequency test function in a halfspace
theta.xi>=kappa+epsilon, |theta|=1, epsilon>0. Its inverse-sign testing
kernel g(z)=integral exp(-i z.xi)psi(xi) dxi obeys, for every integer M,

 |g(x-it theta)|<=C_M (1+t)^M (1+|x|)^-M
                         exp(-(kappa+epsilon)t), t>=0.       (3.1)

This follows by integration by parts in xi; derivatives of exp(-t theta.xi)
cost only powers of t. Shift the entire integrand f(z)g(z) from real R^3
to R^3-it theta. Integrate first over finite boxes in coordinates with one
axis theta. Their vertical faces tend to zero by (2.2),(3.1), taking
M>N+4; for any fixed t the same estimates hold on the intermediate faces.
Thus the pairing is unchanged by the shift. Its shifted absolute value
is bounded by a polynomial in t times exp(-epsilon t), and hence is zero.
Any compact set outside the closed ball Bbar_kappa is covered by finitely
many such halfspaces, and a partition of unity proves

 T=hat f has support in Bbar_kappa.                           (3.2)

By Plancherel and (2.3), T belongs to H2(R^3). All Fourier normalization
constants cancel in the following equations. Multiplication by P gives

 L T=hat w,     L=sum_j partial_j^4-Delta-1,
 (|xi|^2-kappa^2)L T=0,       L T=0 in B_kappa.               (3.3)

The minus Delta and minus 1 are retained. If T_s(xi)=T(xi/s), 0<s<1,
then T_s has support strictly inside B_kappa and converges to T in H2 as
s increases to 1. Mollifying T_s with radius less than kappa(1-s) yields
compactly supported smooth approximations. It follows that the restriction
T|B_kappa belongs to H2_0(B_kappa), the closure of C_c^infinity in H2.
In particular its value and first normal trace vanish. This is a clamped
weak problem; it is not assumed to be invertible at the chosen kappa.

## 4. The exact boundary regularity needed: H4, without a spectral gap

We give the local proof used below. Its conclusion is: on a smooth bounded
domain, a weak H2_0 solution of L u=0, for this L, is H4 up to the boundary.
More generally the same proof works for smooth strongly elliptic scalar
fourth-order operators with the clamped complementing condition. Only the
specific positive principal form here is required. No assertion that the
global clamped operator L has zero kernel is involved.

### 4.1 Constant halfspace model

Rotate a boundary point so the inward normal coordinate is r>0 and the
two tangential coordinates are t. Under this real orthogonal change the
principal symbol is a(eta,tau)=sum_j ((R(eta,tau))_j)^4. It satisfies

 (|eta|^2+tau^2)^2/3 <= a(eta,tau)
                       <= (|eta|^2+tau^2)^2                 (4.1)

for real arguments. Consider A_0=a(D_t,D_r)+1, where D=-i partial, with
v|r=0=partial_r v|r=0=0. We prove that its inverse maps L2 to H4 and
H^-1 to H3 with these two traces, and is the weak coercive inverse on H2_0.
Here H^-1 on the halfspace is the dual of H1_0.

First solve in the full space by the Fourier multiplier (a+1)^-1. It maps
H^{s-4} to H^s for s=3,4 by (4.1). An L2 forcing on the halfspace has its
zero extension in L2. An H^-1 forcing has an H^-1 full-space extension:
identify H1_0 with its zero extension subspace of H1(R^3) and extend the
continuous functional by Hahn--Banach. Take a full-space particular
solution v_p and cancel its two boundary traces by a decaying homogeneous
solution h on r>0, after tangential Fourier transform.

For each real eta, the polynomial a(eta,tau)+1 has no real root, real
coefficients and degree four with leading coefficient sum nu_j^4>=1/3.
It therefore has precisely two upper and two lower half-plane roots,
counting multiplicities. The two-dimensional decaying solution space is
spanned by exp(i tau r), with r exp(i tau r) when a root repeats. The map

             h -> (h(0), lambda^-1 h'(0)),
             lambda=(1+|eta|^2)^{1/2},                       (4.2)

is invertible on that space. Indeed a decaying solution with both traces
zero has an H2 zero extension; multiplying A_0 h=0 by bar h and integrating
in r gives the positive Fourier energy of that extension, so h=0. The
two-dimensional injective map is bijective.

These inverses and decay bounds are uniform after scaling r by lambda.
To verify this instead of assuming simple roots, put eta'=eta/lambda and
tau'=tau/lambda. The normalized polynomial is

 a(eta',tau')+(1-|eta'|^2)^2,       |eta'|<=1.                 (4.3)

For all real tau' it is strictly positive, uniformly away from zero on
bounded tau': at |eta'|=1 the first term is positive, and at eta'=0 the
last term is 1. Its leading coefficient is bounded below. On this compact
parameter set all roots are bounded and stay a positive distance from
the real axis. The stable two-dimensional spectral subspace of its
companion matrix varies continuously (use a fixed contour separating the
upper and lower spectra). The injective trace map (4.2) therefore has a
uniformly bounded inverse. The matrix exponential on this subspace has
uniform bounds C_j exp(-c lambda r) for any fixed number j of scaled
derivatives. This follows, also at repeated roots, from the resolvent
contour formula on a contour uniformly separated from the spectrum.

For h(0)=g_0, h'(0)=g_1, integration of these exponential bounds gives,
for s=3,4, the tangential-frequency Sobolev estimate

 ||h||_{H^s_eta(r>0)} <= C[lambda^{s-1/2}|g_0|
                          +lambda^{s-3/2}|g_1|].             (4.4)

The ordinary trace estimates for v_p are obtained by Cauchy--Schwarz in
its normal Fourier variable: integration of
(lambda^2+tau^2)^-s, or tau^2 times that function, gives respectively the
weights lambda^{1-2s}, lambda^{3-2s}. Thus (4.4), integrated in eta,
controls h in H^s by ||v_p||H^s. The corrected v=v_p-h is the claimed H^s
solution with zero value and first derivative traces.

For completeness its weak uniqueness is coercivity, not a regularity
assumption. A clamped H2 function has an H2 zero extension, and the form
of A_0 on it is bounded below by c||v||H2^2 by the full-space Fourier
inequality (4.1) and the +1 term. Density of compact interior tests then
gives uniqueness of a weak H2_0 solution. Existence also follows from this
coercive form; the constructed H^s solution is that same weak solution.

### 4.2 Flatten, shrink, localize, and recover all derivatives

Use a smooth boundary chart, flatten it, and rescale its radius to a unit
halfball. Multiply by the positive Jacobian so that the transformed weak
operator B remains in Hermitian divergence form. Multiplication by the
fourth power of the original chart radius normalizes its principal part.
At the chart center its frozen principal operator is the rotated one in
4.1. As the chart radius tends to zero, all principal coefficient
differences and their first two derivatives in the RESCALED variables
are arbitrarily small. Terms from chart curvature have correspondingly
small coefficients; the original order-two and order-zero terms acquire
the factors radius^2 and radius^4. These statements follow directly by
the chain rule for a fixed smooth flattening map with derivative an
orthogonal map at the center.

Extend the coefficients from a slightly smaller halfball by blending
their Hermitian forms with the frozen constant form, using a fixed smooth
cutoff. The coefficient differences remain small in C2. Add the identity
operator and call the result A_tilde. On the halfball in question it
equals B+1. Its difference from A_0 is arbitrarily small both as

 X_3 -> H^-1, and X_4 -> L2,
 X_s={v in H^s(r>0):v|0=partial_r v|0=0}.                    (4.5)

For the first mapping, a principal divergence term
partial^alpha(a partial^beta v), |alpha|=|beta|=2, has H^-1 norm bounded
by C||a||C1||v||H3; for the second, expansion costs at most two coefficient
derivatives and has L2 norm bounded by C||a||C2||v||H4. Lower-order terms
have the same or better bounds. A Neumann series using 4.1 therefore gives
inverses H^-1->X_3 and L2->X_4 for A_tilde. Its Hermitian weak form is a
small perturbation of the coercive form of A_0, hence is still coercive on
H2_0. Thus these inverses agree with its weak H2_0 inverse whenever the
forcing is the same. This comparison prevents an unproved regularity
assumption about the original solution.

Let chi be a cutoff supported in this chart and equal to one on a smaller
chart. Its product with the flattened u is clamped, extended by zero
laterally, and satisfies as an interior distribution

 A_tilde(chi u)=chi u+[B,chi]u,               since B u=0.     (4.6)

The commutator has order at most three, with smooth bounded coefficients.
Starting with u in H2, its right side belongs to H^-1. Weak uniqueness
and the H^-1 inverse in (4.5) give chi u in H3. Choose a second cutoff
supported where the first is one. Now its commutator is L2, so the L2
inverse gives H4 on the still smaller chart. No derivative in the normal
direction has been omitted: (4.5) is an isotropic H^s estimate. The
clamped property used here follows either from the two traces or directly
from the H2_0 approximation under the smooth chart and cutoff. Interior
charts use the same multiplier and localization proof without Poisson
correction. A finite cover of the compact boundary and interior yields

                         T|B_kappa in H4(B_kappa).           (4.7)

The elementary Sobolev facts used in this proof have their usual weak
derivative meaning. In a halfspace, zero extension of a function with
zero traces through order m-1 is H^m, by integration by parts in each
normal derivative; approximation follows by inward translation followed
by mollification. Smooth coordinate changes give the corresponding
local statement on the sphere. The trace estimates themselves were
given above by the normal Fourier Cauchy--Schwarz calculation. This also
justifies their use at intermediate noninteger boundary Sobolev orders.

This completes the regularity proof actually needed. We do not invoke
global invertibility of L, do not discard its possible clamped eigenfunctions,
and do not need C-infinity regularity up to the boundary.

## 5. The full boundary distribution and the extra normal trace

All integrals in this section are in the Fourier variable xi. Let nu be
the OUTWARD unit normal of B_kappa. The H4 restriction in (4.7) has traces
through order three. Its value and first normal trace vanish, so all first
derivative traces vanish. Tangential differentiation of those zero traces
then shows that its Hessian trace is

          T_{ij}|boundary = T_{nu nu} nu_i nu_j.             (5.1)

This holds in the corresponding Sobolev trace spaces, not just formally.
The already existing global T is the zero extension of this restriction.
For a smooth test phi, integrating the FOURTH derivatives twice and then
twice again gives the complete boundary functional

 <LT,phi>=integral_boundary [sum_i nu_i T_{ii} phi_i
                               -sum_i nu_i T_{iii} phi] dS. (5.2)

The interior term is zero by (3.3). For the order-two term the boundary
terms are -T partial_nu phi+partial_nu T phi and vanish. The order-zero
term contributes none. Thus no lower-order contribution has been dropped.

Let a_4(nu)=sum_i nu_i^4>=1/3 and b=nu^{[3]}-a_4(nu)nu, a tangent vector
on the sphere. Substituting (5.1) and integrating only its tangential part
on the closed boundary rewrites (5.2) as

 <LT,phi>=integral_boundary [A partial_nu phi+B_0 phi] dS,
 A=a_4(nu)T_{nu nu},
 B_0=-div_boundary(T_{nu nu} b)-sum_i nu_i T_{iii}.            (5.3)

In particular derivatives of the variable normal and all tangential
coefficient derivatives are included in div_boundary. No sign convention
for a formal delta-prime is needed: (5.3) fixes the functional itself.

Put rho=|xi|^2-kappa^2. Since rho=0 and partial_nu rho=2 kappa on the
boundary, the exact multiplier equation in (3.3) and (5.3) give

 0=<rho LT,phi>=<LT,rho phi>
                  =2 kappa integral_boundary A phi dS.     (5.4)

Hence A=0 and T_{nu nu}=0. This step is valid for the original distribution
hat w even if it is a highly singular angular distribution. It does not
replace a plane delta by an L2 amplitude. All second derivative traces
now vanish by (5.1). Zero extension therefore has three weak derivatives
in L2: integrate by parts in the third derivative, whose possible boundary
term is precisely a trace of a second derivative, now zero. Thus

                         T in H3(R^3).                      (5.5)

This is the extra regularity unavailable merely from f=O(r^-4).

## 6. Strict dilation identity with all terms and signs

For H2 functions supported in the ball define the Hermitian form

 q(V,W)=sum_i integral V_{ii} overline{W_{ii}}
            +integral grad V.overline{grad W}-integral V overline W.

Set A4=sum_i||T_{ii}||2^2, A2=||grad T||2^2 and M=||T||2^2. Compact
interior H2 approximations and LT=0 in the ball give q(T,T)=0, or

                         A4+A2-M=0.                         (6.1)

For 0<s<1, T_s(xi)=T(xi/s) has support strictly inside the ball. Mollifying
there and testing the interior equation gives q(T,T_s)=0. Compact support
and (5.5) imply differentiability of s->T_s in H2 at s=1, with derivative
-xi.grad T. This follows first for smooth functions by the chain rule,
then for compact H3 functions by H3 approximation and continuity of
dilation near s=1; multiplication by xi on the fixed compact support is
bounded in the required norms. It follows that Re q(T,xi.grad T)=0.
Equivalently the derivative at 1 of q(T_s,T_s) is zero. Direct change of
variables in three dimensions gives

 q(T_s,T_s)=s^-1 A4+s A2-s^3 M,
                         -A4+A2-3M=0.                       (6.2)

Combining (6.1),(6.2) gives 4A4+2A2=0. Therefore grad T=0 and, since T
has compact support and is in L2, T=0. Fourier inversion and w=P f give
f=w=0. This proves statement A at every kappa>0. It is not positivity
of the indefinite original Helmholtz energy; the second dilation identity
and the additional normal trace are indispensable.

## 7. Full-Green J-period amplitude, both source terms and actual norms

For real theta on S^2 and complex y,v, elementary spherical integration
first for a real displacement and then entire continuation gives

 J_kappa(y-v)=i kappa/(8 pi^2)
                     integral_{S^2} exp(i kappa theta.(y-v)) dtheta.
                                                               (7.1)

Indeed integral exp(i kappa theta.z) dtheta=4 pi sin(kappa sqrt(z^2)) /
(kappa sqrt(z^2)); the power series removes the null divisor. This is
Phi_+-Phi_-, not the singular even-sheet sum.

Because C is fixed, compact and piecewise C^1 of finite area, and each
piece carries the paid holomorphic U and its derivatives on a neighborhood
of its compact image, differentiation and the finite sum of integrals
commute on each compact target set. At a geometric self-intersection the
specified lifted germs need not agree; only prescribed gluing edges require
compatibility. Every expression below is the signed sum over these pieces,
with the trace belonging to that piece. Keeping BOTH terms
of the Green form and the source derivative direction gives

 Pi_C(y)=integral_{S^2} A_C(theta) exp(i kappa theta.y) dtheta,
 A_C(theta)=i kappa/(8 pi^2) integral_C exp(-i kappa theta.v)
                  iota_{-i kappa theta U(v)-grad_v U(v)} Omega_v. (7.2)

The minus sign before i kappa theta is from grad_v, not grad_y. Chart
orientations are those of the original full form; matched boundary pieces
are counted with their signed multiplicities. This calculation neither
deforms a source cycle nor replaces its actual density by a free one.

For an explicit finite bound, parameterize the pieces by v=v(s,t) and put
N_C=sum_pieces integral (|U|+|grad_v U|)|v_s cross v_t| ds dt,
R_C=sup_C |v| and I_C=sup_C |Im v|. These are norms of the actual traces
on the paid compact cycle, and are finite. With the Euclidean norm on
complex vectors and the complex bilinear cross product, (7.2) gives

 ||A_C||infinity <= kappa(1+kappa)/(8 pi^2) exp(kappa I_C) N_C,
 ||grad_{S^2} A_C||infinity
 <= kappa/(8 pi^2) exp(kappa I_C)
                  [kappa R_C(1+kappa)+kappa] N_C.             (7.3)

Higher derivatives have the same finite polynomial bounds, so A_C is
smooth. In particular Pi_C is entire Helmholtz, bounded on real R^3 by
4 pi||A_C||infinity, and obeys
|Pi_C(y)|<=4 pi||A_C||infinity exp(kappa|Im y|).
No unknown analytic norm is renamed as a proven global transport bound:
N_C is explicitly a hypothesis-paid actual finite-cycle norm, and existence
of such a cycle in the later branch problem remains open.

For completeness the real far bound is uniform. For x=r omega write

 b_omega(t)=integral_0^{2 pi}
 A_C(t omega+sqrt(1-t^2)e_phi) dphi,  -1<=t<=1,

where e_phi parametrizes the perpendicular unit circle. This function is
absolutely continuous, with endpoint values 2 pi A_C(+/-omega) and
|b'_omega(t)|<=2 pi||grad_{S^2}A_C||infinity/sqrt(1-t^2).
One integration by parts in
Pi_C(r omega)=integral_-1^1 exp(i kappa r t)b_omega(t)dt gives

 |Pi_C(r omega)|<= [4 pi||A_C||infinity
                    +2 pi^2||grad_{S^2}A_C||infinity]/(kappa r). (7.4)

If Pi_C has zero trace on the quartic patch, statement A applies and
Pi_C=0. Finite sums have the same properties. If two actually continued
zero-wall germs differ there by such a sum, that sum has zero trace and
is zero, proving exactly statement B. A scalar period c(S_+-S_-)gamma
is one instance; it is not the definition of the whole class here.

## 8. Hostile tests, novelty correction and first unproved arrow

1. A sphere can be the zero set of a nonzero bounded entire spherical
   Helmholtz wave at special frequencies. This does not contradict the
   proof: division by a quadratic sphere polynomial yields only r^-2
   for a bounded wave (r^-3 for the radial O(1/r) wave), so the required
   fourth-order H2 quotient argument is absent. The actual quartic degree
   and its positive quadratic term are both used in (6.1),(6.2).
2. Replacing P by a reducible quartic with a sphere factor does not give
   this theorem. Vanishing on the real sphere need not imply vanishing
   on the other complex component; step1 would fail. Connectedness and
   smoothness of the actual complex quartic were explicitly proved.
3. A clamped fourth-order eigenfunction at eigenvalue 1 is not ruled out
   by (6.1) alone. Step5 uses the extra Helmholtz multiplier equation to
   kill its second normal trace. Resonance is retained through step4.
4. For a bounded plane-containing wave, f=O(r^-4) gives H2, not H3.
   The normal-trace argument cannot be skipped; no L2 assertion about
   the plane's angular delta is made.
5. An anti-invariant/vanishing-cycle kernel cos(kappa sqrt q)/sqrt q is
   singular at q=0 and need not yield a bounded entire wave after source
   integration. No assertion here makes every such singularity actual,
   or proves it removable. The theorem is not a cycle classification.
6. Packet001 section7 already proves that the actual E=2p-H_gamma has no
   open quartic zero patch for every kappa/delta. The application of A to
   E is OLD as a physical consequence, only an alternative derivation.
   Coordinator041 is retained as the correction to039's novelty phrase.
7. Coordinator042 records the polynomial/PDE and Paley--Wiener predecessor
   method of Rigat--Wielonsky. We claim no new general framework or global
   novelty. The candidate C143 increment is the complete all-kappa bounded
   class on THIS quartic and the stated full-Green J-period restriction.

Nothing in the proof equates an interior real-source formula with the
exterior physical germ. It assumes neither zero trace after an unpaid
crossing nor independently specifiable moved value data. Existence makes
analytic continuation unique; its later branch and cycle still need proof.
For an actual post005 difference, the first unproved arrow is precisely
membership in the bounded-entire/paid compact J-period class (or a different
paid own-cycle far estimate). No new arbitrary-D necessary condition is
asserted without that membership. Hidden-start accessibility is also not
supplied. T_Q1 and general CB remain UNRESOLVED.

All statements above concern the full three-variable field. They require
no new geometry family, parameter scan, full-product extension, universal
elliptic flow or assumption excluding interior eigenvalues. The original
coefficient-one plane p is unchanged whenever the result is applied to
the scattering problem; no artificial illumination is substituted.


# END COMPLETE BODY: data/c152.refs/C143_PROOF_007.md


# BEGIN COMPLETE BODY: data/c152.refs/SRC_080
Role: provenance_only

# G-003 and G-004 — real/complex multiplicity chain

Fix the valid physical component `\(G\)` and index `\(i\)` from G-002, and
write

\[
z=u_i|_G,
\qquad v=\Re z,
\qquad w=\Im z.
\tag{M1}
\]

## 1. Real form-domain membership and weak equations

G-002 supplies a sequence
`\(\phi_n\in C_c^\infty(G;\mathbb C)\)` with
`\(\phi_n\to z\)` in `\(H^1(G;\mathbb C)\)`.  Taking real and imaginary
parts is continuous in the `\(H^1\)` norm, and
`\(\Re\phi_n,\Im\phi_n\in C_c^\infty(G;\mathbb R)\)`.  Therefore

\[
v,w\in H_0^1(G;\mathbb R).
\tag{M2}
\]

For a real test function `\(\psi\in H_0^1(G;\mathbb R)\)`, take real and
imaginary parts of the complex weak identity from G-002.  This gives

\[
\int_G\nabla v\cdot\nabla\psi
=k^2\int_Gv\psi,
\qquad
\int_G\nabla w\cdot\nabla\psi
=k^2\int_Gw\psi.
\tag{M3}
\]

By writing a complex test function as the sum of its real and imaginary
parts, the same real-valued `\(v,w\)`, regarded as complex functions, also
satisfy the complex weak eigen-equation.

Define only the weak form-domain eigenspaces needed here:

\[
\begin{aligned}
E_{k,\mathbb R}(G)
&=\{f\in H_0^1(G;\mathbb R):
\int_G\nabla f\cdot\nabla\psi
=k^2\int_Gf\psi\ \forall\psi\in H_0^1(G;\mathbb R)\},\\
E_{k,\mathbb C}(G)
&=\{f\in H_0^1(G;\mathbb C):
\int_G\nabla f\cdot\nabla\overline\psi
=k^2\int_Gf\overline\psi\ \forall\psi\in H_0^1(G;\mathbb C)\}.
\end{aligned}
\tag{M4}
\]

Thus `\(v,w\in E_{k,\mathbb R}(G)\)` and, after complexification,
`\(v,w\in E_{k,\mathbb C}(G)\)`.

## 2. G-003: real-linear independence

Assume that real constants `\(a,b\)` satisfy

\[
av+bw=0\quad\text{on }G.
\tag{M5}
\]

On the connected physical exterior `\(X_i\)`, set

\[
F=a\Re u_i+b\Im u_i.
\tag{M6}
\]

The coefficients of the Helmholtz equation are real, so `\(F\)` is a real
`\(H^1_{\mathrm{loc}}\)` Helmholtz solution on `\(X_i\)`.  Equality (M5)
holds almost everywhere in `\(G\)`; the analytic representative is therefore
zero on that nonempty open set.  Merged UCP-SELF-001, applied in the single
connected set `\(X_i\)` and never through `\(D_i\)`, yields

\[
F\equiv0\quad\text{on }X_i.
\tag{M7}
\]

Along `\(x=td\)` and for large `\(t\)`, write the exact coefficient-one
asymptotics as

\[
u_i(td)=e^{ikt}+r(t),
\qquad |r(t)|\le C/t.
\tag{M8}
\]

Equations (M6)--(M8) give

\[
0=a\cos(kt)+b\sin(kt)
+a\Re r(t)+b\Im r(t).
\tag{M9}
\]

First take

\[
t_j=\frac{2\pi j}{k}.
\tag{M10}
\]

Then `\(t_j\to\infty\)`, `\(\cos(kt_j)=1\)`, and
`\(\sin(kt_j)=0\)`, while

\[
|a\Re r(t_j)+b\Im r(t_j)|
\le (|a|+|b|)C/t_j\longrightarrow0.
\tag{M11}
\]

Letting `\(j\to\infty\)` in (M9) gives `\(a=0\)`.  Next take

\[
s_j=\frac{\pi/2+2\pi j}{k}.
\tag{M12}
\]

Here `\(\cos(ks_j)=0\)`, `\(\sin(ks_j)=1\)`, and the same error estimate
tends to zero.  Equation (M9) gives `\(b=0\)`.  Hence

\[
\boxed{\ v,w\text{ are real-linearly independent}.\ }
\tag{M13}
\]

This proves G-003.  The coefficient one in (M8) is essential: it fixes the
two limiting coefficients as exactly `\(a\)` and `\(b\)`.

## 3. G-004: real and complex dimensions

Since `\(v,w\in E_{k,\mathbb R}(G)\)` and are real-linearly independent,

\[
\dim_{\mathbb R}E_{k,\mathbb R}(G)\ge2.
\tag{M14}
\]

For the complex statement, do not infer it without checking scalar typing.
Suppose `\(\alpha,\beta\in\mathbb C\)` and

\[
\alpha v+\beta w=0.
\tag{M15}
\]

Write `\(\alpha=a+ic\)` and `\(\beta=b+id\)` with
`\(a,b,c,d\in\mathbb R\)`.  Because `\(v,w\)` are real-valued, the real and
imaginary parts of (M15) are

\[
av+bw=0,
\qquad
cv+dw=0.
\tag{M16}
\]

Real independence (M13) gives `\(a=b=c=d=0\)`.  Thus
`\(\alpha=\beta=0\)`, so `\(v,w\)` are also complex-linearly independent
inside `\(E_{k,\mathbb C}(G)\)`.  Therefore

\[
\boxed{
\dim_{\mathbb R}E_{k,\mathbb R}(G)\ge2,
\qquad
\dim_{\mathbb C}E_{k,\mathbb C}(G)\ge2.}
\tag{M17}
\]

This is exactly G-004.  No conclusion about ordered eigenvalues, volume,
width, exposed traces, products of components, strict nesting, collisions,
or the terminal problem is drawn.


# END COMPLETE BODY: data/c152.refs/SRC_080


# Final restricted theorem

## statement
# C152 restricted complete physical results for independent review

Activation C152_20261020T142647Z. AUTHOR_RESEARCH, no acceptance inherited.
Review mathematical correctness, dependency sufficiency, historical novelty
scope, physical contribution and every exclusion below. The coordinator
and author are both contributors; neither substitutes for native independent
verification. Requested model gpt-6-astra, ultra, priority; actual backend
attestation is UNKNOWN.

## Fixed hypotheses and definitions

K={x in R^3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
Omega_rho=K\overline{D_rho}. k>0 and delta in S^2 are real, and BOTH
obstacles use the SAME coefficient-one incident plane exp(ik delta.x).
U_B is the actual sound-soft total field outside B, with outgoing
scattered field and full far field A_B under the normalization
u_B^s(r theta)=e^(ikr) A_B(theta;k,delta)/r+O(r^-2).
g_K=partial_nuK U_K on the OUTER obstacle. E_rho,k is the complete complex
Dirichlet eigenspace at k^2 on Omega_rho and T_rho its outer normal trace.
Define a physical collision by g_K in T_rho E_rho,k; the proof establishes
its equivalence to A_Drho=A_K at ALL observation angles.

Write

    r_*^2=(sqrt(5)-1)/2, R_max^2=(sqrt(21)-3)/2,
    c_cube=pi^2/(4r_*^2), rho_0=sqrt(2)/(5r_*).

## Restricted claims submitted

1. The ordered shell eigenvalues, with all multiplicities, are continuous
   and strictly increasing in rho, approach lambda_n(K) as rho decreases
   to zero, and obey lambda_1>=pi^2/((1-rho)^2 R_max^2).
   Consequently the complete finite resonance list satisfies
   sum_{rho in R_k} dim E_rho,k=N_<(K;k^2). All multiplicities are retained.
   This is preparatory, not itself physical trace separation.

2. Let H be the 48 signed permutation matrices and O=H delta. At every
   physical collision there is an H-equivariant complex-linear injection

       C[O] direct-sum C[O] -> E_rho,k.

   Equivalently each irreducible sigma occurs at least
   2 dim(sigma^Stab(delta)) times. Every stabilizer type is included.
   Conjugate fields are incoming; they are not identified with outgoing
   opposite-direction fields. No accidental multiplicity bound is assumed.

3. For ALL 0<rho<1 and ALL delta, no physical collision is possible when
   k^2<=19 c_cube. For |delta_1|=|delta_2|=|delta_3|=1/sqrt(3) this extends
   to k^2<=24 c_cube. The interval 4c_cube<=k^2<=19c_cube contains actual
   shell resonance events for every k in it, so the exclusion range is not
   an empty-spectrum statement. No particular event passing an earlier
   filter is claimed to have been located.

4. For EVERY k>0, EVERY delta, and 0<rho<=rho_0, no physical collision
   is possible. More concretely, with the actual inner-obstacle field

       f_rho=U_Drho|partial K,
       ell_rho(h)=int_partialK conjugate(f_rho) h dS,

   one has ell_rho(T_rho E_rho,k)=0 and

       Im ell_rho(g_K)=-k||A_Drho-A_K||L2(S2)^2<0.

   Hence dist_L2(g_K,T_rho E)>=k||A_Drho-A_K||^2/||f_rho||>0.
   Strictness is independently proved by a fully paid principal-root
   source tube and explicit quartic path, not inferred from nonnegativity
   or from defining a residual.

5. For each FIXED delta and every compact positive frequency band
   [k_-,k_+], the set of ALL physical collision pairs (rho,k) with
   0<rho<1 and k in that band is finite, possibly empty. Thus continuous
   collision branches are excluded. The proof uses complete analytic
   spectral clusters at all multiplicities, a positive full Hadamard
   matrix, continuation to the independently excluded small-rho region,
   and the actual Banach-valued residual

       rho A_K(.;rho sqrt(lambda(rho)),delta)
         - A_K(.;sqrt(lambda(rho)),delta).

   It does not propagate an isolated one-frequency equality.

## Honest novelty and dependency scope

The gluing interface and single-wave real/imaginary independence are old.
C143 packet002 already contains the physical small-source continuation
method; claim4 is a specialized new explicit path/radius increment, not
a new general mechanism. C143 packet007 already implies finite-plane-sum
wall rigidity; our proof of that lemma is a shorter specialized derivation.
The doubled injection and exact sector consequences, and the joint physical
finiteness claim, are proposed increments within the supplied history.
The analytic isolation principle and foundational scattering theory are
classical. No worldwide firstness or independent acceptance is asserted.

The proof field contains every new carrying derivation and the complete
old C143 provenance bodies used for the novelty comparison. Old proof
verdicts are not premises. C150/C151 complex continuation is not used.

## Exclusions and first open arrow

Claims1--5 do NOT decide an isolated surviving collision at arbitrary
original fixed k, do not prove all-rho exclusion at all k, do not construct
a counterexample, and do not prove general T_QN or CB. No high-frequency
GO theorem, numerical certificate, Lean proof or formal verification is
claimed. The conditional high-frequency draft is OUTSIDE this packet.
The old Xi interval [b,b+s_tr] with C0!=0 is unchanged; the homothetic
coordinate support has C0=0 and consumes none of that transport theorem.

First open arrow for the main target: strict nonzero pairing of an actual
annihilator with g_K at the first COMPLETE surviving resonance block,
or exact matching there with all physical gluing conditions.


## proof
The complete carrying bodies above prove the claimed chain: real physical foundation and gluing; complete ordered spectrum; genuine doubled physical orbit and exact sector comparison; independent small-radius physical separation; complete analytic branches and nonidentical full physical residual, followed by compactness. The C143 bodies and old multiplicity proof are supplied for provenance comparison only. Isolated surviving physical collisions remain open.

# END UNALTERED C152 COMPLETE CARRYING BODY

# BEGIN FULL C153 DERIVATION
# C153 actual pointwise source to complete physical exclusion

AUTHOR_RESEARCH. This is a complete candidate derivation for review.
The C152 conditional phase contradiction is reused; the new carrying
step is the original-source instantiation in SOURCE_INPUT_GATE.md.
The coordinator supplied source recovery, convention diagnostics and an
independent author derivation; neither contributor is a nonauthor verifier.

## 1. Fixed geometry and a nonstationary phase patch

Use exactly the fixed objects in STATEMENT.md. The geometry proof in the
source certificate establishes positive curvature and the smooth inverse
Gauss map of \(K\). Since \(0\in K\), its support function
\(h_K(n)=\max_{\overline K}n\cdot x\) is positive for every unit \(n\).
For \(\theta\ne\delta\), set
\[
 n_\delta(\theta)={\theta-\delta\over|\theta-\delta|},\quad
 y(\theta)=\nu_K^{-1}(n_\delta(\theta)),\quad
 \phi(\theta)=(\delta-\theta)\cdot y(\theta)
             =-|\theta-\delta|h_K(n_\delta(\theta)).
\]
This is smooth on the punctured sphere. It tends to 0 at \(\theta=\delta\)
because the support function is bounded on the compact sphere, while
\(\phi(-\delta)=-2h_K(-\delta)<0\).
The punctured sphere is connected and path connected, so \(\phi\) is not
constant. If its differential vanished everywhere, composition with
every smooth path would be constant, a contradiction. Choose a coordinate
neighborhood \(V\), relatively compact in the punctured sphere, with
\(|\nabla_{S^2}\phi|\ge v_0>0\). Choose
\(\chi\in C_c^\infty(V)\), \(\chi\ge0\), with \(\int\chi\,dS=1\).
These choices depend on the fixed \(\delta\), which remains unchanged.

## 2. The actual, unfiltered input and its precise use

The complete external theorem consumed is (M) in SOURCE_INPUT_GATE.md:
Majda-PNAS-1976, DOI 10.1073/pnas.73.5.1377, Theorem 1, p.1377,
arXiv id not applicable. Its definitions, hypotheses, statement and
instantiation are included in the full proof field, not just cited by name.
The exact boundary identification and conjugated convention prove
\[
 A_K(\theta;k,\delta)=a(\theta)e^{ik\phi(\theta)}+r(k,\theta),
 \qquad
 a(\theta)=\mathcal K(y(\theta))^{-1/2}
               \overline{R_D^M(-\theta,-\delta)}\ne0,
 \qquad r(k,\theta)\longrightarrow0                         \tag{1}
\]
for every fixed \(\theta\ne\delta\). The original theorem gives
\(O_{\theta,\delta}(k^{-1})\), but all arguments below use only (1).
There is no supremum over \(\theta\), derivative of \(r\), or integral of
the error in this proof. In particular (1) is not asserted as a uniform
angular estimate or as a local L2 estimate.

## 3. Exact physical scaling and the complete-shell necessary condition

Scaling \(x=\rho z\) and applying outgoing Dirichlet uniqueness gives
\[
 U_{\rho K}(x;k,\delta)=U_K(x/\rho;\rho k,\delta),
 \qquad
 A_{\rho K}(\theta;k,\delta)=\rho A_K(\theta;\rho k,\delta).   \tag{2}
\]
The incident wave on the right is exactly
\(e^{i\rho k\delta\cdot(x/\rho)}=e^{ik\delta\cdot x}\).
The factor \(\rho\) comes from the three-dimensional \(1/r\) amplitude.
No measurement at a second frequency is assumed; (2) is an identity of
the original physical family. An isolated collision is not iterated.

The full C152 trace/gluing proof gives
\[
 A_{\rho K}=A_K
 \quad\Longleftrightarrow\quad g_K\in T_\rho E_{\rho,k}.       \tag{3}
\]
At a collision the restriction of the actual \(U_{\rho K}\) to the
shell is a nonzero Dirichlet eigenfunction. If it were zero, analytic
unique continuation on the connected exterior of \(\rho K\) would make
the total field zero there, contradicting its coefficient-one incident
wave and outgoing scattered part at infinity. Thus \(E_{\rho,k}\ne0\).

For completeness the bound needed here retains the full radial weight.
For \(u\in C_c^\infty(\Omega_\rho)\), at each angular direction \(\omega\)
write the radial interval as
\((\rho R(\omega),R(\omega))\) and put \(v(r)=r u(r\omega)\).
Its endpoint values vanish and integration by parts gives
\[
 \int r^2|\partial_r u|^2\,dr=\int|v'|^2\,dr,\qquad
 \int r^2|u|^2\,dr=\int|v|^2\,dr .
\]
The one-dimensional Dirichlet Poincare inequality, followed by angular
integration and density in \(H_0^1\), gives
\[
 \lambda_1(\Omega_\rho)\ge
 {\pi^2\over(1-\rho)^2R_{\max}^2},\qquad
 R_{\max}^2={\sqrt{21}-3\over2}.
\]
Since every eigenvalue is at least the first one, every collision obeys
\[
 q=k(1-\rho)\ge q_0:={\pi\over R_{\max}}>0.                  \tag{4}
\]
No eigenvalue branch, eigenfunction selection or simplicity premise enters.
Nonresonant pairs are already excluded by (3).

C152's actual small-radius theorem, with its full carrying proof included,
excludes every \(k>0\) and \(0<\rho\le\rho_0\), where
\[
 r_*^2={\sqrt5-1\over2},\qquad \rho_0={\sqrt2\over5r_*}>0.     \tag{5}
\]
It uses the actual source and original plane, not the high-frequency input.

## 4. No collision sequence can escape to infinite frequency

Suppose contrary to the desired assertion that there are collisions
\((\rho_j,k_j)\) with \(k_j\to+\infty\). By (5), \(\rho_j>\rho_0\);
hence also \(\rho_j k_j\to+\infty\).
Equations (1) and (2) apply to this same fixed \(K,\delta\) at both
frequency arguments. At one fixed \(\theta_b\ne\delta\), exact equality
and the reverse triangle inequality imply
\[
 (1-\rho_j)|a(\theta_b)|
 \le |r(k_j,\theta_b)|
      +\rho_j|r(\rho_j k_j,\theta_b)|\longrightarrow0.
                                                                  \tag{6}
\]
Since \(a(\theta_b)\ne0\), it follows that \(\rho_j\to1\).
Set \(q_j=k_j(1-\rho_j)\), so \(q_j\ge q_0\) by (4).
For each fixed \(\theta\in V\), divide the exact collision equality by
\(a(\theta)e^{ik_j\phi(\theta)}\). It yields
\[
 \left|1-\rho_j e^{-iq_j\phi(\theta)}\right|
 \le {\,|r(k_j,\theta)|+
             \rho_j|r(\rho_j k_j,\theta)|\,\over|a(\theta)|}
 \longrightarrow0,
 \qquad
 e^{-iq_j\phi(\theta)}\longrightarrow1.                      \tag{7}
\]
Every fixed angle has the same sequence \(q_j\); it is obtained from the
physical collision parameters, without angle-dependent subsequence choices.

If \(q_j\) has a bounded subsequence, pass to a further subsequence
\(q_j\to q_*\ge q_0\). For every \(\theta\in V\), (7) implies
\(e^{-iq_*\phi(\theta)}=1\).
Differentiating this identity of smooth functions on \(V\) gives
\(-iq_*e^{-iq_*\phi}\,d\phi=0\), contradicting \(q_*>0\) and
\(d\phi\ne0\) on \(V\). No differentiation of a remainder was used.

If no bounded subsequence exists, then \(q_j\to+\infty\); it would also
suffice to choose a subsequence tending to infinity whenever it is
unbounded. Apply dominated convergence only to
\(\chi e^{-iq_j\phi}\). Its modulus is the fixed integrable \(\chi\).
Equation (7) gives
\[
 \int_{S^2}\chi e^{-iq_j\phi}\,dS\longrightarrow1.            \tag{8}
\]
On a neighborhood of \(\operatorname{supp}\chi\), set
\(X=\nabla\phi/|\nabla\phi|^2\); thus \(X\phi=1\).
The vector field \(\chi X\), extended by zero, is smooth and has compact
support in \(V\). Integration of its divergence on the sphere yields
\[
 \int\chi e^{-iq\phi}\,dS
 ={1\over iq}\int\operatorname{div}_{S^2}(\chi X)e^{-iq\phi}\,dS,
 \qquad
 \left|\int\chi e^{-iq\phi}\,dS\right|
 \le {\|\operatorname{div}_{S^2}(\chi X)\|_{L^1}\over q}.     \tag{9}
\]
There is no boundary term. At \(q=q_j\to\infty\), (9) contradicts (8).
The two alternatives exhaust all positive sequences. Therefore the
set of collision frequencies is bounded above.

Choose \(H(\delta)>0\) strictly greater than any such upper bound
(choose any positive \(H\) if the set is empty). Then no \(0<\rho<1\)
collides at any \(k\ge H(\delta)\). This proves claim 2 using only
pointwise errors. It gives an existence threshold, not a computed number.
Small radii, nonresonant radii, and all remaining resonant radii have
all been covered; no modes or multiplicities have been removed.

## 5. Exact annihilator and strict physical pairing for every full block

Fix any \(k\ge H(\delta)\) and \(0<\rho<1\). Write
\[
 f=U_{\rho K}|_{\partial K},\qquad
 \widetilde q=\partial_{\nu_K}U_{\rho K}|_{\partial K},\qquad
 \ell(h)=\int_{\partial K}\overline f\,h\,dS .
\]
For \(w\) in the entire \(E_{\rho,k}\), apply Green's second identity
in the shell to \(w\) and \(\overline{U_{\rho K}}\). On the inner wall
both values vanish; on the outer wall \(w=0\) and the shell normal is
\(\nu_K\). Thus
\[
 \int_{\partial K}\overline f\,T_\rho w\,dS=0.               \tag{10}
\]
The shell energy identity for \(U_{\rho K}\) also has real volume terms
and zero inner-wall contribution, so
\[
 \operatorname{Im}\int_{\partial K}\overline f\,\widetilde q\,dS=0.
                                                                  \tag{11}
\]
Outside \(K\), \(v=U_{\rho K}-U_K\) is outgoing because the incident
waves cancel exactly. It has trace \(f\), derivative
\(\widetilde q-g_K\), and full far field \(A_{\rho K}-A_K\).
On the inner boundary of a truncated exterior the region's normal is
\(-\nu_K\). Taking the imaginary part of its energy identity and then
the outgoing far-field limit gives
\[
 \operatorname{Im}\int_{\partial K}
       \overline f\,(\widetilde q-g_K)\,dS
     =k\|A_{\rho K}-A_K\|_{L^2(S^2)}^2 .                    \tag{12}
\]
Subtracting (12) from (11) proves the claimed negative-sign identity.
Its strictness now follows from section 4: the full far fields are
unequal. They are smooth on \(S^2\), so inequality as full patterns
implies a strictly positive squared \(L^2\) norm. This is the new
independent reason for strictness; nonpositivity alone was not used
as a proof of noncollision.

In particular \(f\ne0\). For any \(h\in T_\rho E_{\rho,k}\), (10) and
Cauchy–Schwarz imply
\[
 k\|A_{\rho K}-A_K\|_2^2
 =|\operatorname{Im}\ell(g_K-h)|
 \le \|f\|_2\,\|g_K-h\|_2 .
\]
Taking the infimum proves claim 3's per-pair distance bound.
The eigenspace is finite-dimensional and all its traces are smooth;
the infimum is over the whole space, with no spectral truncation.
There is no assertion of a uniform upper bound for \(\|f\|_2\) or
of a uniform positive gap as \(\rho\to1\).

## 6. All-positive-frequency finiteness at the fixed original direction

The C152 low-frequency result excludes all collisions with
\[
 0<k\le k_L,\qquad k_L=\sqrt{19c_\square},\quad
 c_\square={\pi^2\over4r_*^2}.
\]
Its complete doubled-orbit and cube-sector proof is part of the old
carrying bodies in the full proof field. The new section 4 excludes
all \(k\ge H(\delta)\). Therefore every collision lies in the compact
positive band
\[
 [\,k_L/2,\ \max\{H(\delta),k_L\}+1\,].
\]
C152's fixed-\(\delta\) compact-band finiteness theorem applies to
**all** collision pairs in that band, with every shell multiplicity.
Its complete proof via analytic clusters, positive Hadamard form,
small-radius exclusion and nonidentical actual residual is supplied
in the same proof field. The set in claim 4 is consequently finite.
If \(H\le k_L\) it is already empty, consistently with the argument.

## 7. Dependency boundary, novelty and remaining mathematical arrow

The only new external carrying input is the original theorem (M).
There is no unpaid approximate-to-physical estimate between it and (1):
the outgoing boundary problem and far-field limit identify the actual
objects exactly. This is a theorem citation with checked hypotheses,
not a claim that this author reproved Majda's glancing analysis.

The phase-sequence contradiction and weak \(o(1)\) exit are reused from
the supplied C152 author/coordinator notes. The classical GO theorem
and analytic isolation principle are not new. Source recovery and its
correct physical instantiation remove the previously open input.

No mathematical step is intentionally left open within the four scoped
claims, conditional only on the explicitly cited classical theorem
as an ordinary external dependency. Independent review is still required.
For the stronger original problem the first remaining arrow is:
decide whether any intermediate-frequency isolated actual collision exists
(equivalently prove its absence, or produce an exact physical match).
Neither finiteness nor this non-effective high-frequency threshold
decides that question. General \(T_{QN}\)/CB remains unresolved.

Reproduction requires checking the original source scan and convention
table, the elementary geometry and identities (1)–(12), and the complete
C152 carrying bodies. No numerical scattering, parameter scan, finite-mode
approximation, new illumination, model consensus or formal proof is used.

# END FULL C153 DERIVATION

# Final scoped theorem

## statement
# C153 qualitative physical high-frequency theorem — candidate

AUTHOR_RESEARCH; frozen for independent review, not accepted or self-verified.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

## Fixed objects and hypotheses

Let
\[
 K=\{x\in\mathbb R^3:\textstyle\sum_{j=1}^3(x_j^4+x_j^2)<1\},
 \qquad D_\rho=\rho K,\quad
 \Omega_\rho=K\setminus\overline{D_\rho},\quad 0<\rho<1.
\]
Fix the original \(\delta\in S^2\). At every comparison the two obstacles
use the same positive real \(k\), the same \(\delta\), and the same
coefficient-one incident wave \(p(x)=e^{ik\delta\cdot x}\).
Let \(U_B=p+u_B^s\) be the actual exterior Dirichlet total field, with
outgoing scattered field and complete complex far field
\[
 u_B^s(r\theta;k,\delta)=r^{-1}e^{ikr}A_B(\theta;k,\delta)+O(r^{-2}).
\]
Normals point out of the obstacle. Put
\[
 g_K=\partial_{\nu_K}U_K,\quad
 E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2),\quad
 T_\rho w=\partial_{\nu_K}w|_{\partial K}.
\]
The eigenspace is the complete complex eigenspace, with every multiplicity.

## Claims submitted

1. Write \(\nu_K(y(\theta))=(\theta-\delta)/|\theta-\delta|\) for
   \(\theta\ne\delta\), and
   \(\phi_\delta(\theta)=(\delta-\theta)\cdot y(\theta)\).
   There is a frequency-independent, nonzero amplitude \(a_\delta(\theta)\)
   such that the actual unfiltered physical far field satisfies
   \[
   A_K(\theta;k,\delta)
      =a_\delta(\theta)e^{ik\phi_\delta(\theta)}+O_{\theta,\delta}(k^{-1})
      =a_\delta(\theta)e^{ik\phi_\delta(\theta)}+o_{\theta,\delta}(1)
   \]
   at each fixed nonforward angle as \(k\to+\infty\).
   This is an instantiation of Majda's original PNAS Theorem 1,
   with its conjugated scattering-amplitude convention explicitly mapped
   in the proof. No angular-uniform remainder is asserted.

2. There exists a finite \(H(\delta)>0\) such that, for every \(k\ge H(\delta)\)
   and every \(0<\rho<1\),
   \[
   A_{\rho K}(\,\cdot\,;k,\delta)\ne A_K(\,\cdot\,;k,\delta),
   \qquad g_K\notin T_\rho E_{\rho,k}.
   \]
   Only the pointwise \(o(1)\) part of claim 1 is used for this conclusion.

3. For these same high-frequency parameters put
   \(f_\rho=U_{\rho K}|_{\partial K}\) and
   \(\ell_\rho(h)=\int_{\partial K}\overline{f_\rho}h\,dS\).
   Then
   \[
   \ell_\rho(T_\rho E_{\rho,k})=0,\qquad
   \operatorname{Im}\ell_\rho(g_K)
      =-k\|A_{\rho K}-A_K\|_{L^2(S^2)}^2<0 .
   \]
   In particular this strictly separates every complete high-frequency
   resonant block. Moreover \(f_\rho\ne0\), and the per-pair inequality
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
     \ge {k\|A_{\rho K}-A_K\|_2^2\over\|f_\rho\|_2}>0
   \]
   holds. No positive uniform numerical lower bound is claimed.

4. For this fixed original \(\delta\), the actual collision set
   \[
   \mathcal C_\delta=
   \{(\rho,k):0<\rho<1,\ k>0,\
       A_{\rho K}(\,\cdot\,;k,\delta)=A_K(\,\cdot\,;k,\delta)\}
   \]
   is finite, possibly empty.

## Dependencies and exact limits

The original PNAS theorem is an explicit classical external dependency.
Its announced statement and physical definitions have been read in the
original scan. Its full CPAM proof has not been read here and is not
represented as a new proof by this author. The full C152 carrying bodies
are included in the accompanying proof field; old verdicts are not premises.

No numerical \(H(\delta)\), angular-uniform error, GO-L2 estimate, uniform
resonant far-field gap, frequency derivative, or all-direction-uniform
threshold is submitted. Finiteness neither locates nor eliminates any
remaining intermediate-frequency pair. No assertion of finiteness with
\(\delta\) varying is made. An arbitrary original fixed frequency cannot
be classified as high frequency without a separate comparison with \(H\).
The old Xi interval and its \(C_0\ne0\) condition are unchanged.
Full global \(T_{QN}\) and general CB remain unresolved.

The C152 conditional contradiction is reused, not claimed as a new C153
method. The C153 increment is the actual original-source recovery and
physical instantiation, closing that conditional input and yielding
claims 2–4 within their stated scope. Independent nonauthor review is pending.


## proof
The source theorem and convention map prove claim 1. Derivations sections 1–4 prove claim 2 using only pointwise o(1) errors and the full C152 dependencies. Section 5 proves claim 3 for the entire eigenspace by the actual shell/exterior Green identities and the independently established noncollision. Section 6 proves claim 4 using the carried C152 compact-band finiteness and the new high-frequency bound. This is a candidate for nonauthor review, not a verification verdict.


Use AGENTS.md to verify the above proof for the statement.
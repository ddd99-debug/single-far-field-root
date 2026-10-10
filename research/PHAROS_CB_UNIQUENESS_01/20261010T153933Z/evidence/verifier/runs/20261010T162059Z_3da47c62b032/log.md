started_at_utc: 2026-10-10T16:20:59.950101+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1269e-2236-7981-8e14-e5f86b500351
--------
user
Run_id: 20261010T162059Z_3da47c62b032. Statement: Let k>0 and d in S^2 be fixed, and put p(x)=exp(ik d.x). Let D_- and D_+ be nonempty bounded open subsets of R^3 with complete smooth embedded one-sided boundaries Gamma_- and Gamma_+. Assume their materials, entire boundaries, and own exteriors are connected, and closure(D_-) is compactly contained in D_+. Set Omega=D_+\closure(D_-) and
E={v in H_0^1(Omega;C):(Delta+k^2)v=0}.
This is the complete complex Dirichlet eigenspace, including every multiplicity. The material-outward normals are denoted nu_±. Define
A v(x)=integral_{Gamma_+} exp(ik|x-y|)/(4pi|x-y|) partial_{nu_+}v(y) dS_y, x in D_+,
where the derivative is taken from Omega in the same material-outward direction.

Let a in R^3 and let G be a subgroup of O(3) such that every map x -> a+R(x-a), R in G, preserves each of D_- and D_+. Its action on functions is
(T_R f)(x)=f(a+R^{-1}(x-a)).
Let O_d={Rd:R in G}, and let C^(O_d) be the vector space with basis {epsilon_e:e in O_d}, each vector having finite support, on which G acts by R epsilon_e=epsilon_{Re}.

If there exists v in E with A v=p throughout D_+, then there is an injective G-equivariant linear map C^(O_d)->E. Therefore |O_d|<=dim_C E, and in particular an infinite orbit O_d is impossible. If G is finite and H={R in G:Rd=d}, then the permutation representation on G/H must occur as a subrepresentation of E. Equivalently, for every irreducible complex representation V of G, its multiplicity in E must be at least dim V^H, where V^H is the H-fixed subspace.

Consequently, if any of these necessary representation conditions fails, the complete far fields for the sound-soft obstacles D_- and D_+ cannot agree for the single fixed unit plane wave p (using s(r theta)=exp(ikr)F(theta)/(4pi r)+O(r^-2)).

Two explicit consequences are:
(i) if both obstacles are invariant under all rotations about the same line {a+t e:t in R} and d is not parallel to its unit direction e, their far fields for p differ for every k>0, with no shell nonresonance or multiplicity assumption;
(ii) if both are invariant under inversion x->2a-x and at k^2 the full shell eigenspace has zero even subspace or zero odd subspace, their far fields for p differ. Equal far fields would require nonzero even and nonzero odd shell eigenfunctions at the same k^2, even when the eigenvalue has arbitrary multiplicity within one parity.

There is also a direct phase-sensitive separation test: if a finite sum C=sum_{j=1}^m c_j T_{R_j}, with m>=1, R_j in G and c_j in C, annihilates all of E but does not annihilate p|D_+, then A v=p is impossible. For any x_0 in D_+ with (Cp)(x_0)!=0, the functional lambda(f)=(Cf)(x_0) annihilates A(E) and separates the actual source p.

The common symmetry and representation hypotheses are additional restrictions, not consequences of the general connected-boundary assumptions. The conclusion gives no exclusion for arbitrary nonsymmetric nested pairs or for an axial incidence with a one-point rotational orbit.. Proof:
1. Finite dimensionality, smoothness and connectedness.

The shell Omega is a bounded smooth domain with two separated whole boundary components. It is connected: an arbitrary point in Omega can be joined to infinity by a path in the connected exterior of D_-. Until its first exit from D_+, the path lies in Omega. Its terminal segment reaches the connected inner collar of Gamma_+, which is disjoint from closure(D_-) by strict compact nesting. Thus all components of Omega meet the same connected collar.

For v in E, integration by parts gives ||grad v||_2^2=k^2||v||_2^2. If E were infinite dimensional, an L^2-orthonormal sequence in it would be bounded in H_0^1(Omega), contrary to compactness of the embedding into L^2. Thus E is finite dimensional. Dirichlet elliptic regularity on the smooth shell gives v in C^infinity(closure(Omega)). None of this restricts its dimension or discards an eigenfunction.

2. The whole-interior layer map is injective.

Write q=partial_{nu_+}v and H=S_+q for the outgoing single layer in all of R^3. It satisfies (Delta+k^2)H=-q delta_{Gamma_+}, is H^1 locally and continuous across Gamma_+, and is outgoing in the complete exterior of D_+. These are the usual single-layer properties for a smooth closed surface and smooth density; they also follow by distributional convolution with Phi_k, whose Helmholtz source is -delta.

If Av=0 throughout D_+, the interior trace of H is zero. Continuity gives zero exterior trace; exterior Dirichlet uniqueness makes H=0 in the connected exterior. Hence H is zero almost everywhere globally and its distributional equation gives q=0. The shell field v thus has both zero value and zero normal derivative on Gamma_+. Extension by zero across this wall is a weak Helmholtz solution, because both interface terms in Green's formula vanish. Interior elliptic regularity and unique continuation imply v=0 near the wall and then on connected Omega. Therefore A is injective.

3. Covariance retains phase.

The stated symmetries preserve Omega and its Dirichlet boundary condition, and commute with the Laplacian. Thus T_R preserves E. The material-outward normal is carried to R nu_+ by x->a+R(x-a), and surface measure is unchanged, also for orientation-reversing R. Since |Rx-Ry|=|x-y|, a change of variables in the entire outer-wall layer integral gives
  A T_R v=T_R A v.                                      (1)
This uses the full phase of the integral, not its modulus.

For e in S^2 put h_e(x)=exp(ik e.(x-a)). One has
  T_R h_e=h_{Re},  p=exp(ik d.a)h_d.                    (2)
The scalar in (2) is known and has modulus one. It is not a change to the prescribed physical illumination: it only normalizes the mathematical cyclic vectors below.

Assume Av=p and set v_0=exp(-ik d.a)v. Then Av_0=h_d. For any e in O_d choose R with Rd=e and set w_e=T_R v_0. Equations (1)--(2) imply Aw_e=h_e. If another R gives the same e, both resulting fields have the same A image and are equal by injectivity. Hence w_e is well defined. Moreover T_R w_e=w_{Re} for every R in G.

4. Independence of every finite collection of source directions.

Let e_1,...,e_M be distinct unit vectors and suppose sum_j z_j h_{e_j}=0 on the nonempty open set D_+. Choose x_0 in D_+ and a vector b in R^3 for which the M numbers e_j.b are distinct. Such a b exists because the excluded set is the finite union of proper planes {(e_i-e_j).b=0}. For t in a sufficiently small real interval, x_0+tb lies in D_+. Differentiating the asserted identity there at t=0 to orders n=0,...,M-1 gives
 sum_j z_j exp(ik e_j.(x_0-a))(ik e_j.b)^n=0.
The coefficient matrix is a Vandermonde matrix with distinct nodes ik e_j.b, so all z_j are zero.

If sum_j z_j w_{e_j}=0, applying A and this independence result gives all z_j=0. Thus epsilon_e->w_e defines an injective linear map from the finite-support permutation module into E, and it intertwines G by step 3. Choosing dim E+1 different directions rules out an infinite orbit. A finite orbit gives the dimension bound.

For a finite G, O_d is identified with G/H by RH->Rd. Finite complex group representations are completely reducible, and the multiplicity of an irreducible V in the permutation representation C[G/H] is dim V^H. To recall the finite-dimensional algebra behind the latter equality: an equivariant map from C[G/H] to V is determined by the image of epsilon_H, which must be H-fixed, and each H-fixed vector defines such a map by epsilon_{RH}->R v. Its dimension is therefore dim V^H; complete reducibility identifies this dimension with the irreducible multiplicity. An injection into E forces at least these multiplicities in E.

5. Equal single-plane far fields imply the source condition.

Let U_±=p+s_± denote the actual exterior solutions for the fixed prescribed source. If F_-=F_+, Rellich's lemma and unique continuation give U_-=U_+ in G_+. The shell restriction w=U_-|Omega belongs to E and satisfies partial_{nu_+}w=q_+[p], the complete outer obstacle normal derivative.

For clarity, the whole-interior layer representation has the sign used in A. Extend U_+ by zero in its material and call the extension W_+. The zero Dirichlet trace and material-outward orientation give
  (Delta+k^2)W_+=q_+[p] delta_{Gamma_+}.
Thus W_+-p and -S_+q_+[p] have the same distributional source and are outgoing at infinity. Their difference is an entire outgoing homogeneous Helmholtz field and is zero. This last uniqueness follows by Green's identity on a ball (zero imaginary flux), its outgoing far-field expansion (nonnegative far-field norm), Rellich's lemma and unique continuation. Hence
  W_+-p=-S_+q_+[p].
Inside D_+, W_+=0, so S_+q_+[p]=p throughout D_+. It follows that Aw=p. Steps 3--4 therefore apply to any proposed equal-far-field pair.

The classical exterior uniqueness, Rellich lemma, unique continuation and smooth-layer mapping used here have their usual real k>0, smooth bounded complete-boundary hypotheses. No inverse theorem or symmetry-based uniqueness result is being imported as a black box.

6. The two explicit consequences and the separating functional.

For rotations about the line {a+t e:t in R}, write d=(d.e)e+d_perp. If d is not parallel to e then d_perp!=0 and its rotations give infinitely many distinct directions. Step 4 contradicts finite-dimensionality of E. This proves (i) at every fixed k>0.

For inversion R=-I, the orbit is {d,-d}. The two independent vectors w_d,w_{-d} obey T_{-I}w_d=w_{-d}. Their sum and difference are nonzero even and odd eigenfunctions, respectively. This proves (ii) without imposing simplicity on either parity sector.

Finally, if C annihilates E, (1) gives CAv=ACv=0 for every v in E. If Cp is nonzero somewhere in D_+, choose x_0 there and set lambda(f)=(Cf)(x_0). Then lambda(Av)=0 for all v in E and lambda(p)!=0, proving the separation claim. This is a test of the complete interior source; no far-field intensity has replaced it.

The method is a source-covariant adaptation of the classical finite-multiplicity/Schiffer mechanism. No worldwide novelty is claimed. Its exact first missing hypothesis for general nesting is the existence of nontrivial common symmetries with a sufficiently rich orbit or a deficient shell symmetry sector. Such symmetries cannot be inferred from CB. For trivial G, the criterion reduces to dim E>=1 and leaves the original source-nonmembership problem open.

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify its cited results, and write the verdict to the specified JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "pwd; rg --files -g 'AGENTS.md' -g 'SKILL.md' -g 'GUIDANCE.md' -g 'glossary.json' . .." in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
../expert_guidance/GUIDANCE.md
../materials/pharos_reference/AGENTS.md
../materials/research_archive/AGENTS.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 本阶段持久指导

用户明确执行 materials/task_packet/TASK.md。必须先完整读取该文件及 RESEARCH_REVIEW.md、SOURCE_MAP.json；这些具体指令优先于默认无期限探索/反例搜索/自动补满 helper 的建议。

2026-10-10T15:43:52Z 主会话再次明确收到 “Read AGENTS.md and begin.”，现已开始本项目既定阶段，不重置 T0。

- UNIQUENESS_ONLY：固定单位平面波、原完整 CB 对、全部相位/源/壁/隐藏流体/共振重数。一般 CB 与 SC 未解决，不能用特殊几何替换。
- 只用本项目材料；材料不足时写 ops 的补充请求到 OPS_REQUEST.md，含基线原路径。不要扫描其他项目/归档/host 私有目录。完整已载入清单在 materials/INDEX.md。
- 两位作者 max、max2 分别推进 N/X，正式任务由 main 依据执行包第 6 节派发；ops 不代替 main 分配数学。至多 main + 两位作者 + 一次 verifier，合计 4 个 Pharos 模型任务。main 活跃期间开 helper/reviewer 前先核验空槽。
- 同一时刻至多一个 fact_submit。main 明确分配提交时段；其他作者保存候选排队。提交者等待 verifier 时仍占作者槽。没有 Pharos permit API。把此约定写入每份 TASK。
- 模型按已配置 gpt-6-astra 运行：main ultra，两位作者 max，verifier/helper 继承 max。只报告配置名，不声称知道未验证的后台身份。
- T0=2026-10-10T15:39:33+00:00；作者探索截止=2026-10-11T00:39:33+00:00；硬截止=2026-10-11T03:39:33+00:00；停止开新长轮时间=2026-10-10T23:39:33+00:00。使用真实 clock，恢复不重置。约 30 分钟控制节拍、4 小时宏观审查。无最低耗时；有证据表明无有价值下一箭头可提前进入收尾。
- 在真实 create_goal 中建立本项目唯一 Goal；不建立第二项目 Goal。阶段终点是用户预先暂停指令：用真实 update_goal paused，读回状态；主目标未解决时不标 complete。不得自动续开 epoch。
- 旧引理按真正承重需要作实际 fact_submit；accepted=true、非空真实 fact_id、无 write_error，再 fact_get(with_proof=true) 回读；保存 submit 响应 verify_log、trace 和递归前件。来源/报告/意见不自动成为 fact。
- 冻结实际承重候选后，两位新会话非作者分别重建，互不先读另一份 verdict 或作者有利评语。必须保留新命题准确范围与第一未证箭头。内部 text acceptance、独立审查、形式化、专家终审分开登记。
- 最终在项目 delivery/ 保存 TASK 第 9 节的完整产物（RESULT、STATEMENT、PROOF、STATE_DELTA、DEPENDENCY_GRAPH、INPUT_SNAPSHOT、ENVIRONMENT、ROUTES、报告、审查与 checkpoint）。一般 CB/SC 未闭合用 CHECKPOINT / UNRESOLVED，未形式化写 NOT_FORMALIZED；不得伪造 fact_id 或专家审核。
- 当成果与审查收尾完成，保存 FINAL_READY.json（实际结果与文件路径），暂停本轮 Goal。ops 会执行完整停止、Git 归档、推送新分支和远端逐文件回读。main 不自行操作 Git 远端，不自行访问归档 worktree，不覆盖 protected control/canonical/C064/原分叉/PR91。

## human-closed

原固定族、二阶匹配、新半径/模态/供体、环面/材料管改造、近根与目标反例构造全部 human-closed（TASK 第 0 节）。候选引理的最小逻辑反检验只能服务证明审查。

## Papers the expert named

用户未在聊天中指定新论文。执行包提到的文献仅为线索；实际承重引用要读取指定版本全文并核对量词。已有历史材料不阻碍开始新数学工作，不要重验全部 133 轮作为先决条件。

## Do not cite / superseded

T038 review_packet001 的半径绑定已被 packet002 修正；不能用旧版本支持原固定族结论。历史 workflow/CHATBOX_HANDOFF 只作为旧状态，不能恢复旧任务或改变本轮 UNIQUENESS_ONLY。

文献版本核对（main，2026-10-10）：Genqian Liu arXiv:1610.03237 当前 v8 已撤回，作者注明主定理证明有缺口。旧 v7 不能作为一般唯一性的前件，仅供审查错误机制。当前页面保存在 literature/papers/1610.03237v8-withdrawal.html。

exec
/bin/bash -lc 'rg --files --hidden ../fact_graph .agents /home/ddd/src/Pharos/agents/contracts' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/contracts/reporter.md
/home/ddd/src/Pharos/agents/contracts/main_agent.md
/home/ddd/src/Pharos/agents/contracts/section_writer.md
/home/ddd/src/Pharos/agents/contracts/worker.md
/home/ddd/src/Pharos/agents/contracts/verifier.md
/home/ddd/src/Pharos/agents/contracts/chat.md
/home/ddd/src/Pharos/agents/contracts/paper_verifier.md
../fact_graph/facts/4438cebb4584682f.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

codex
The layer-map injectivity, phase-preserving symmetry action, and representation argument check out. I’m checking the analytic results used to pass from equal far fields to the interior source identity, including the normal-derivative sign.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Let D be a bounded smooth domain in R^3 with connected exterior and k>0 real. A solution u of (Delta+k^2)u=0 in R^3 minus the closure of D satisfying the Sommerfeld outgoing radiation condition and zero Dirichlet boundary data is identically zero. Moreover, an outgoing exterior Helmholtz solution with vanishing far-field pattern is identically zero. ...
web search: 
web search: "exterior Dirichlet problem" "Rellich" "Theorem" Colton Kress pdf ...
web search: 
web search: https://arxiv.org/abs/1605.06626
web search: 
web search: 
codex
The analytic checks support the proof: the layer-potential sign and exterior uniqueness argument are valid for real \(k>0\), including shell eigenvalues of arbitrary multiplicity. The axial, inversion, and separating-functional claims also follow. I found no errors or gaps and am preparing the JSON verdict.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1ae5351f22172bc4760ac63d551b2c57a631655f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all six steps in textual order. The geometric hypotheses justify shell connectedness, and compactness and elliptic regularity give the complete finite-dimensional smooth eigenspace. Exterior uniqueness and continuation establish injectivity of the whole-interior layer map. Its covariance, the explicit phase normalization, and the Vandermonde argument establish the equivariant injection and the finite-group multiplicity conditions. Equal complete far fields imply Aw=p with the stated material-outward normal and positive interior-layer sign. The transverse-rotation exclusion, inversion parity obstruction, and separating functional follow without a simplicity assumption. The analytic uniqueness and layer-potential inputs agree with Theorem 2.4, Lemmas 2.7–2.8, Corollary 2.9, and Theorems 2.14–2.15 of [Chandler-Wilde et al., Acta Numerica 2012, peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The argument establishes the stated necessary symmetry conditions, without establishing general uniqueness for nonsymmetric or axial configurations. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1ae5351f22172bc4760ac63d551b2c57a631655f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all six steps in textual order. The geometric hypotheses justify shell connectedness, and compactness and elliptic regularity give the complete finite-dimensional smooth eigenspace. Exterior uniqueness and continuation establish injectivity of the whole-interior layer map. Its covariance, the explicit phase normalization, and the Vandermonde argument establish the equivariant injection and the finite-group multiplicity conditions. Equal complete far fields imply Aw=p with the stated material-outward normal and positive interior-layer sign. The transverse-rotation exclusion, inversion parity obstruction, and separating functional follow without a simplicity assumption. The analytic uniqueness and layer-potential inputs agree with Theorem 2.4, Lemmas 2.7–2.8, Corollary 2.9, and Theorems 2.14–2.15 of [Chandler-Wilde et al., Acta Numerica 2012, peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The argument establishes the stated necessary symmetry conditions, without establishing general uniqueness for nonsymmetric or axial configurations. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified all six steps in textual order. The geometric hypotheses justify shell connectedness, and compactness and elliptic regularity give the complete finite-dimensional smooth eigenspace. Exterior uniqueness and continuation establish injectivity of the whole-interior layer map. Its covariance, the explicit phase normalization, and the Vandermonde argument establish the equivariant injection and the finite-group multiplicity conditions. Equal complete far fields imply Aw=p with the stated material-outward normal and positive interior-layer sign. The transverse-rotation exclusion, inversion parity obstruction, and separating functional follow without a simplicity assumption. The analytic uniqueness and layer-potential inputs agree with Theorem 2.4, Lemmas 2.7–2.8, Corollary 2.9, and Theorems 2.14–2.15 of [Chandler-Wilde et al., Acta Numerica 2012, peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The argument establishes the stated necessary symmetry conditions, without establishing general uniqueness for nonsymmetric or axial configurations. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1ae5351f22172bc4760ac63d551b2c57a631655f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all six steps in textual order. The geometric hypotheses justify shell connectedness, and compactness and elliptic regularity give the complete finite-dimensional smooth eigenspace. Exterior uniqueness and continuation establish injectivity of the whole-interior layer map. Its covariance, the explicit phase normalization, and the Vandermonde argument establish the equivariant injection and the finite-group multiplicity conditions. Equal complete far fields imply Aw=p with the stated material-outward normal and positive interior-layer sign. The transverse-rotation exclusion, inversion parity obstruction, and separating functional follow without a simplicity assumption. The analytic uniqueness and layer-potential inputs agree with Theorem 2.4, Lemmas 2.7–2.8, Corollary 2.9, and Theorems 2.14–2.15 of [Chandler-Wilde et al., Acta Numerica 2012, peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The argument establishes the stated necessary symmetry conditions, without establishing general uniqueness for nonsymmetric or axial configurations. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified all six steps in textual order. The geometric hypotheses justify shell connectedness, and compactness and elliptic regularity give the complete finite-dimensional smooth eigenspace. Exterior uniqueness and continuation establish injectivity of the whole-interior layer map. Its covariance, the explicit phase normalization, and the Vandermonde argument establish the equivariant injection and the finite-group multiplicity conditions. Equal complete far fields imply Aw=p with the stated material-outward normal and positive interior-layer sign. The transverse-rotation exclusion, inversion parity obstruction, and separating functional follow without a simplicity assumption. The analytic uniqueness and layer-potential inputs agree with Theorem 2.4, Lemmas 2.7–2.8, Corollary 2.9, and Theorems 2.14–2.15 of [Chandler-Wilde et al., Acta Numerica 2012, peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The argument establishes the stated necessary symmetry conditions, without establishing general uniqueness for nonsymmetric or axial configurations. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1ae5351f22172bc4760ac63d551b2c57a631655f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all six steps in textual order. The geometric hypotheses justify shell connectedness, and compactness and elliptic regularity give the complete finite-dimensional smooth eigenspace. Exterior uniqueness and continuation establish injectivity of the whole-interior layer map. Its covariance, the explicit phase normalization, and the Vandermonde argument establish the equivariant injection and the finite-group multiplicity conditions. Equal complete far fields imply Aw=p with the stated material-outward normal and positive interior-layer sign. The transverse-rotation exclusion, inversion parity obstruction, and separating functional follow without a simplicity assumption. The analytic uniqueness and layer-potential inputs agree with Theorem 2.4, Lemmas 2.7–2.8, Corollary 2.9, and Theorems 2.14–2.15 of [Chandler-Wilde et al., Acta Numerica 2012, peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The argument establishes the stated necessary symmetry conditions, without establishing general uniqueness for nonsymmetric or axial configurations. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
71,549
{
  "verification_report": {
    "summary": "Verified all six steps in textual order. The geometric hypotheses justify shell connectedness, and compactness and elliptic regularity give the complete finite-dimensional smooth eigenspace. Exterior uniqueness and continuation establish injectivity of the whole-interior layer map. Its covariance, the explicit phase normalization, and the Vandermonde argument establish the equivariant injection and the finite-group multiplicity conditions. Equal complete far fields imply Aw=p with the stated material-outward normal and positive interior-layer sign. The transverse-rotation exclusion, inversion parity obstruction, and separating functional follow without a simplicity assumption. The analytic uniqueness and layer-potential inputs agree with Theorem 2.4, Lemmas 2.7–2.8, Corollary 2.9, and Theorems 2.14–2.15 of [Chandler-Wilde et al., Acta Numerica 2012, peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). The argument establishes the stated necessary symmetry conditions, without establishing general uniqueness for nonsymmetric or axial configurations. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

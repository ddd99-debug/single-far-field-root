# C003 — 真实反射端点已匹配物理芽；源不相容仍未得到

Terminal verdict: **CHECKPOINT**. 等级 **D**；实际到达类排除数 **0**。

同一 CB2D-R009 第三次实质子回合；activation=`CB2D-R009-20261019T044601Z-54288054`，原 T0/HARD_END 不变。RH_MODE=RETHLAS_ONLY；requested gpt-6-astra/ultra；backend UNKNOWN。这是独立研究，不是正式验收；新证明尚未再经新非作者独立审查。

本次已实际证明候选的一段限定连接。对原 S 上从外壁物理点到 s 的有限合法路径 α，取 δ=(σα)逆*α，并保留分别满足 w_i=W、z_f=Z 的两个移动端点。完整源的闭形式

\[
\omega_X=J_XU_zdz+U\partial_wJ_Xdw
\]

在真实产品域的方形同伦上把积分化为原 U。实际目标 log 为

\[
R(\sigma s)+A_z-\bar A_w
=R_0+A_z+\bar A_z=\log|z(s)-a_0|^2,
\]

从而得到**同一物理芽**，而非只得到端点或指数相同。对给定正规有限层 Δ≠0 collar 的非临界子弧，可取真实内壁极限；不要求 bar c 落在环域，也不使用外壁内部零支。但总场极限恰是旧条件 U=0，完整 END 的半场端点项恰好补回。

随后实际算到原平面校正的内壁迹及法向：

\[
g_{\alpha,\epsilon}(b)
=P_\epsilon(b,\bar b)+
\int_{\delta_b}P_\epsilon J_{(b,\bar b)}
(\eta_\epsilon dw-\lambda_\epsilon dz).
\]

该积分已展开为完整实际 q_-/bar q_- 的源核，保留 E/Ec/J/log、实际整数和源弧。它没有被迫为零。反射差形式的环境外微分非零；同端点路径差为 Π_ℓ−Π_{σℓ}，不同投影分支则还有明确的移动端点项。特别 γ 被 σ 逐点固定，虽然单独 Π_γ 非零，其反射差为零；本文没有用它声称 δ 路径依赖。

完整推导还给出值跳、法向跳以及条件分片 Green 预算：

\[
\int_{\Gamma_-}g_1\bar q_-ds
=-\bar F(d)+\sum_C\int_C
\bigl(j_C\partial_n\bar U-\bar Uj_{n,C}\bigr)ds.
\]

是否存在整个环域的这些分片未证明，局部覆盖还须保留其他边界项。即使全部跳为零，也只回到旧的非零光学配对；这没有产生源排除。

**唯一第一开放箭头：**原固定源与同 S 全历史是否给上述明确的内壁校正值和分支跳一个超出自动预算、且与原两壁不相容的新约束。下一项可执行计算是对具体给定的实际返回/分支重合，计算完整源差及其法向跳，再代入该预算；不能默认其为零。

证明、失败式及精确范围见 [PERSONAL_DERIVATION_003.md](PERSONAL_DERIVATION_003.md)，尤其式 (9)–(10)、(14)、(16)–(21)、(25)–(35)。全文读取与字节绑定见 READ_LEDGER_003.json、INPUT_HASH_CHECK_003.json。没有升级 C001 或 C002；M、一般 N2 与原题仍未证明，X2 隐藏流体未处理，原 S/μ 不变。

只保存新 003 文件；001/002 及冻结首报保持原字节。未调用模型、子 agent、验证器或 native memory，未操作 Goal/Git/服务/权限；本地保存不代表 native 持久化或 Rethlas/Lean 认证。

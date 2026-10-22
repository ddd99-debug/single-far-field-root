# C118 — complete geometry/control response: researched boundary

本轮实际研究了旧已实现正状态上的完整两壁响应与两源控制，没有得到新的有用向量估计、增广状态、零控状态或保护范围。CB、SC 仍分别 UNRESOLVED。C117 及本轮新增推导均保持 AUTHOR_RESEARCH；没有继承旧接受标签。

## Exact object and actual calculations

The unchanged attained C111 state is S_b at t_b=tau_old/4, with the paid fixed initial label lambda=(u,chi), v=1/10 and actual c_b=t_b d_b. In normalized coordinates p=exp(i y3), I=(1-t_b)q0+t_b p+c_b.Q and U=I+P_A[-I|A]. Both complete zero walls, their own exteriors, all outgoing DtNs and both current Q columns are retained. These strict nested analytic axisymmetric ball-like materials are a selected CB/SC construction class, not a reduction of either full target. Only U-I is outgoing. No unknown field is evaluated in solid material.

We tested explicit real-phase, linear geometric, whole-seed reduced, seed-high/current-control and implicit-transport trials. The strongest discriminating trial uses the old seed HIGH inverse on correctly identified reduced coordinates, current two low rows, both current Q high-return columns and current outer recovery. It does not apply a seed physical inverse to arbitrary current complex traces.

For the stable actual source F=R_*/t_b^2=-Rhat_B+E Rhat_A, let (v_F,q_F) be its complete current reduced load. With T the current high map, T0 its seed version, Llow the current low map and VQ,qQ the two current control blocks, the trial is

    Khat=Llow T0^-1 VQ-qQ,
    khat=Khat^-1(Llow T0^-1 v_F-q_F),
    hhat=T0^-1(v_F-VQ khat),
    jhat=b_R^-1 Rcoord(e^(-i chi)[E(a hhat)-F+Gamma khat]).

Khat is independently bounded only under the old full-product-norm margin: ||Khat+Id||<=theta+m0 D^2<3/4. Its comparison with the true 2x2 K is second order; the complete wall defect is still

    eta_F=(T0-T)hhat,
    e_F=e^(i chi)zeta/c0 [H_Q eta_F-mu_S(H_Q eta_F)].

mu_S is the CURRENT b_R dS weighted mean of the ENTIRE high lifting. The rbar trial is W+(hhat,jhat),khat: thus -W is canceled BEFORE any norm. The exact response-error recovery feeds eta_F through the full T inverse and both current Q columns. No scattering tail is put to zero.

## What the source test did and did not establish

The trial is exact on pure real Gamma loads. The actual generated source contains E(H_A N_A Q_j)-H_B N_B Q_j, a full shape derivative of Gamma_j plus H_B Lambda_B Gamma_j (and tangential pullback terms when present), rather than mere Gamma loading. A concrete, legal real-radius seed test has a nonzero high coefficient for E N_A Q_j. It disproves a UNIVERSAL automatic extra-deformation factor based only on exact-Q calibration. It is not the actual generated H at S_b and does not disprove favorable cancellation for the actual full source.

The explicit H/(1-t_b) trial removes that displayed denominator; the old direct bound for F was already denominator-free. For the whole reduced-seed trial, generic trial/error summation is exactly M0/(1-theta), the old inverse majorant. No strict improvement follows from those separate norms. The corresponding current-column trial likewise lacks a useful source-specific high-defect and strong-cost enclosure.

## Nonlinear and physical payment

The physical test tangent is Htrial=h^rho/t_b-t_b(hhat,jhat), chat=d_b+t_b khat. Its whole wall-residual derivative is exactly -t_b e_F. A finite step therefore has a linear term -s t_b e_F plus the COMPLETE changing second derivative. The actual B DtN residual, tangential trace, moving normal/area, chart acceleration, source derivatives, weighted constant and corrected barycenter remain. Strong Laurent recovery pays the thirteenth map derivative, both means/modulus, two poles and the full tail. The old delta^-15/delta^-40 correction spends 8delta0 width in addition to trial/recovery costs.

The missing joint inequality is a useful bound on the actual correlated eta_F AND canceled strong trial cost, making |s|t_b||e_F||+2M_R(s/r_path)^2 fit the residual cap while protecting every width, source and geometric margin. Only old-domain generic bounds were obtained. No useful new step or region is certified. In particular I-p=(1-t)(q0-p)+c.Q remains; neither c small nor auxiliary t progress proves a plane-wave endpoint.

## Accurate grades and next decision

Correctness: explicit author derivations and root/lead reconstruction, no nonauthor acceptance. Corpus-relative contribution: trial/source discrimination and scope correction; closest old tools are identified. No firstness claim. Actual-state increment: zero. Terminal contribution: NO_NEW_TERMINAL_BRIDGE. No new carrying theorem was prepared; independent reviews NOT_DISPATCHED, fresh NOT_SUBMITTED, Lean NOT_FORMALIZED. Missing useful estimates are not a noninvertibility, physical-unreachability or uniqueness theorem.

**唯一推荐决定：停止通用预条件和有限控制核心的继续扩写；若另行授权续研，只集中研究实际 F 中有向源、形状调制与显式 Hessian 的联合高尾抵消，同时支付强壁成本。** 该发现任务不要求预先已有逆或近根。本轮不启动 C119。

## Actual lifecycle and archive scope

The same native mathematical turn completed without error and all three independently spawned native authors completed before actual normal close returns. A supported pause request and readback confirm the SAME topology Goal paused; the old Goal remains byte-equivalent paused. T0=2026-10-06T08:09:10Z; native completion/pause readback=2026-10-06T08:36:52.186528Z. Backend identity, global hidden queue and legacy34478 remain UNKNOWN. Actual counters were not reset. Private additive publication/readback is recorded separately; archive and CI cannot upgrade the mathematics.

Read FULL_VECTOR_TRIAL_AND_DEFECT and GEOMETRY_CONTROL_AND_NONLINEAR_BUDGET in topology_T023, then lead006, A002–005, B003–005 and C002–004. Original prompts, actual requests/returns, derivations, failures and scope corrections remain bound. C095, C064, old evidence, local fork/index, canonical and PR91 merge state are preserved.

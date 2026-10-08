# D011 — proposed joint source limit and whole-material implementation

AUTHOR_RESEARCH. D2 is independently attacking the complete source estimate in steer006. No result below is treated as accepted. This is a finite physical step question, not an endpoint or a uniform continuation theorem.

## Why this is a different substitution

D009/D2_005 keep m positive and fixed while N grows, and find t_N -> 0. Their constants cannot be used uniformly as m changes. The new trial sets L=log N, m_N=L^(-2), r_i=R+i pi/k, b_i=m_N r_i/N, with R fixed FIRST from the actual two backgrounds. Its COMPLETE interaction norm can be O(m_N L), so the inverse method is the OLD small-interaction method. The question is whether the true pair output, with all source returns, approximates -m_N F to relative error. It is not another claim of a new inverse.

The explicit source trial is v0_i=exp(-ikR)sqrt(b_i)S_(kb_i)^(-1)exp(-ikb_i mu). Full even/odd parity gives
t0=(1/(4pi))sum_i(b_i/r_i)(M_c(kb_i)+M_s(kb_i))=m_N(1+O(m_N)).
The complete paired source formulas suggest
|t_N-t0| <= C m_N^2 L^(3/2)+O(S_N),
||Q1(v1-v2)||=o(m_N),
||E_N|| <= C_ret m_N/R,
where S_N=O(m_N L/N). Constants must be proved uniformly for this small radius cap; no fixed-m asymptotic constant may be silently imported. Choosing finite R sufficiently large compared with C_ret/||F|| and then a finite sufficiently large N would pay a full L2 relative correction. This is precisely the pending D2 test.

## Fixed finite arrays to complete CB materials

Conditional here only on an ACTUAL finite detached-array margin, not on its formal derivative. Suppose two finite detached physical configurations have residual F_det and
||F_det-(1-lambda)F||_2 <= lambda||F||_2/2,
with F!=0, 0<lambda<1/2. All their sphere equations, old walls and scattered fields are already exact.

Fix a closed ball W in D1 minus closure(D2), after exchanging the labels if needed. Such a witness exists for distinct smooth one-sided materials. There are finitely many detached components. In each OWN connected exterior choose a finite embedded tree joining the old connected material to its added balls, avoiding W for the second material. Removing W from that exterior does not disconnect it: reroute any path crossing this closed ball through its genuine exterior collar. Tree edges can be chosen sequentially with disjoint compact interiors and positive clearance from old material except at prescribed root charts. No requirement that the two different physical trees avoid each other is imposed; each actual problem has its own complete domain. In particular a first-material field is never evaluated through the second material.

Thicken each tree by a sufficiently small positive radius and smooth all root/cap transitions. Attaching balls along a TREE introduces no handle. Each own material is diffeomorphic to its original material by successive boundary-connected sums with balls; its whole boundary and own exterior remain connected. The witness remains. This does not make an arbitrary CB material unknotted or SC; its original topology is retained.

For each FIXED finite configuration use the zero-extended variational spaces in one enclosing ball, with the exact outgoing outer DtN. They are mathematical H1 spaces, not physical field extensions. A logarithmic cutoff of a fixed finite arc has gradient squared integral O(1/|log eta|). Applied to the smooth detached field away from roots it gives H1 error O(1/sqrt(|log eta|)); at roots the detached zero trace and its actual bounded gradient give the additional O(sqrt eta) error. Smooth old zero-boundary test functions can be recovered by the same cutoff. Compact L2 embedding, the Gårding estimate of the complete outgoing form, and uniqueness of the limiting detached exterior problem give a uniform inverse for this shrinking-neck family: otherwise normalized bad solutions would converge to a nonzero homogeneous limiting solution, a contradiction. Apply that inverse to the cutoff residual, then the fixed enclosing-sphere farfield map. Thus each complete physical farfield error is at most C_fixed/sqrt(|log eta|). Every added wall and all old return sources are present.

This is the already used C006/C068 forward mechanism, not new mathematics. Choose eta AFTER the finite array so that both errors sum to at most lambda||F||/8. The connected pair then obeys a strict finite correction with residual error at most 5lambda||F||/8. Its new geometric margins are positive, but can be extremely small. No N-uniform connection constant follows.

## Optional removal of shared open walls pays an actual error

If a later design needs no common open patch, it cannot assert a generic perturbation preserves data. Here only a STRICT finite inequality is being preserved. For the fixed newly connected second material, a small constant signed normal offset is a smooth diffeomorphic perturbation below its reach. Its complete physical farfield varies continuously (indeed differentiably) in L2 by the fixed-domain outgoing problem. Choose its amplitude small enough that the actual farfield change is at most lambda||F||/8 and that W remains outside it.

Arbitrarily small offset values avoiding common open patches exist: on the first compact wall, the smooth signed distance to the second wall can be constant on an open patch for at most countably many values, since such disjoint open sets each contain a distinct member of a countable basis. Any common open patch of a parallel offset has one of those values. Choose outside that countable set, within the paid positive amplitude interval. This supplies NO equality-preserving generic-position reduction, no control of transverse contact constraints, and no endpoint claim. Both actual fields are recomputed. The resulting finite residual bound is
||F_new-(1-lambda)F|| <= 3lambda||F||/4,
so ||F_new|| <= (1-lambda/4)||F||.

## Cumulative failure boundary tested explicitly

For this joint-limit implementation the farthest center is R+N pi/k, b_max is of order m_N, and the finite number of added components grows with N. The neck choice may require |log eta| >= [C_fixed/(lambda||F||)]^2. These are actual geometric quantities; they are not controlled by the L2 output estimate. In the proposed sequence N->infinity, support escapes, bulb curvature grows, and neck reach degenerates. Thus that asymptotic itself cannot be a bounded smooth CB endpoint.

Reapplying the finite step changes the entire background response and its constants. The old estimates do not permit installing a new array on an already occupied set of centers or freezing the old Green kernel. A proof of useful repeated correction must either recycle a FINITE actual geometry through complete real wall controls, or prove another finite realization with independently paid cumulative budgets. None is supplied by the present joint limit. This is the first open terminal arrow, not a theorem that all such recycling or all continuation is impossible.

## Contribution discipline

All layer/connection/parallel-wall statements above are standard or reused tools. The potentially useful calculation is the source-specific full pair error in the joint scaling, under independent author attack. Even if correct it is a finite target-aligned step and an implementation cost comparison, not a near-root, a new matched state, or a CB/SC endpoint. Compare it against the FULL C069 sections1,2,5,7 before assigning novelty; generic finite cone/Neumann/connection composition is not new coverage.

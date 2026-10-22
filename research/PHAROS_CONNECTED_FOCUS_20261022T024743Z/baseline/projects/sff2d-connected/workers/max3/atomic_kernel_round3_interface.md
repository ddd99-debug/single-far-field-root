# Surviving single-atom interface after the finite-atomic test

This note records the assigned successor interface and retained historical constraints. It is not a new theorem, native fact, or physical construction. The complete finite-atomic theorem was accepted separately as fact_id d485c004149d13c6.

## What the diagnostic does and does not address

The submitted theorem uses the same real finite sum at both obstacles. Its angular measure contains antipodally paired atoms, its scattered field is zero, and between consecutive zero loops its annular total field has one real phase. The exact kernel clause tests both universal angular regularity and the inference from a trivial L2 matching kernel to distributional injectivity. Its illumination is not the original coefficient-one complex plane wave.

For the original target, fix the original k>0 and direction d before choosing any obstacle. The incidence is p(x)=exp(ik d.x), with coefficient exactly one. For a hypothetical strictly nested matching pair D,Omega, define K_s=ker_H^(-s)(F_Omega-F_D), s>1/2, in the project's current far-field normalization. The original matching statement is delta_d in K_s. Merely asserting K_s intersect C delta_d={0} rewrites the nested uniqueness problem; it supplies no intermediate exclusion mechanism.

## Complete time-reversal companion

The retained R017 R001 section 5 calculation uses the old far-field normalization F_old. For a hypothetical common original far field F_old(theta;d), its second common incident density is

    a_TR = delta_(-d) + g_TR,
    g_TR(theta) = -i/(4*pi) conjugate(F_old(-theta;d)).

Here theta is a direction on S^1; -theta denotes its antipode. The current normalization is F_current=c_k F_old with c_k=exp(i*pi/4)/sqrt(8*pi*k), so the identical formula may be written

    g_TR(theta) = -i/(4*pi*conjugate(c_k))
                  conjugate(F_current(-theta;d)).

The total-field decomposition retained from that source is

    conjugate(U_D)
      = (conjugate(p)+H_(g_TR)) + (conjugate(s_D)-H_(g_TR)).

The second parenthesis is outgoing; conjugate(s_D) by itself is incoming. The reverse atom and the smooth correction are known only as their combined matching incidence. They cannot be separated into two matching vectors. In the retained historical calculation, the full time-reversal map on common incident densities is an involution, so a second application returns the original density. An original plane wave has nonzero actual scattering; consequently its smooth correction must be retained. The single real phase and zero scattering of the atomic construction do not model this two-phase configuration.

## Actual full-boundary source constraints

Keep the original admissible class: each obstacle is nonempty, bounded, connected and open, its complete boundary is connected, smooth, one-sided and embedded, and its complete exterior is connected. No analyticity, convexity, symmetry, nonresonance or pointwise nonvanishing of the source may be imposed on the original class.

For j in {D,Omega}, let Gamma_j=boundary(j), let nu_j point from material into fluid, and let q_j=partial_(nu_j)U_j be the actual normal derivative of the independently solved original plane-wave problem on the entire Gamma_j. The retained full-source representation uses

    Phi_k(x)=i H_0^(1)(k|x|)/4,
    (Delta+k^2)Phi_k=-delta_0,
    (S_(Gamma_j)q_j)(x)=integral_(Gamma_j) Phi_k(x-y)q_j(y) ds_y.

If W_j is U_j in the full exterior and zero in the material, the exact source constraints are

    W_j=p-S_(Gamma_j)q_j,
    (Delta+k^2)W_j=q_j delta_(Gamma_j),
    F_current,j(theta)=-c_k integral_(Gamma_j)
                           exp(-ik theta.y)q_j(y) ds_y.

Both the logarithmically singular -Y_0/4 part and the regular i J_0/4 part of Phi_k remain present. The source is the actual q_j on its complete connected wall, not an independently chosen density, a finite-mode projection, or an arbitrary annular eigenfunction normal trace.

For a hypothetical matching pair with closure(D) contained in Omega, put Gamma=boundary(D), Sigma=boundary(Omega), A=Omega\closure(D). The common field must satisfy the two complete Dirichlet conditions and the actual normal traces. The retained source identity is

    S_Sigma q_Omega - S_Gamma q_D = U_D 1_A.

Equivalently, for every smooth compactly supported test function phi,

    integral_Gamma q_D phi - integral_Sigma q_Omega phi
       = integral_A U_D (Delta+k^2)phi.

The complete real Dirichlet eigenspace at k^2 on A must be kept, with arbitrary multiplicity, and the outer normal-trace map acts on that entire space. At the inner wall its annular outward normal is -nu_D. No inverse across the annular resonance, no truncation to two modes, and no source-nonvanishing assumption is available. These identities describe the required physical configuration; a legal outer zero wall would itself satisfy them, so rewriting them alone does not exclude it.

## Remaining research question and scope

A successor operator argument needs a new condition genuinely forced by the same actual sources on the complete connected walls, and a proof that it excludes the combined delta_d / (delta_(-d)+g_TR) matching configuration. L2 spectral flow, smooth physical eigenfunctions, finite-dimensionality, reciprocity and repeated time reversal do not supply that new implication. The original full problem also retains nonnested complete comparison regions and their hidden bounded fluid; the strictly nested interface is only one branch.

The historical formulas above are retained as source constraints and an open research interface, not promoted to new native facts in this round. Sources: literature/notes/history_r017_interfaces.md sections 2-3 (IFACE, SOURCE); literature/notes/operator_methods_single_column.md sections 4-6; the previously read R017 R001 PERSONAL_DERIVATION.md sections 5-6 at fixed root a3331d9111f12cbdccee1ec8171929016b26866d. Accepted fact d485c004149d13c6 supersedes the operator source note's earlier label "unproved suggestion" for the finite-atomic test. Its other literature conclusions are unchanged.

No new physical construction or original-plane-wave counterexample search is proposed here. Further atomic variants would repeat the completed diagnostic; a successor O assignment should specify the new actual-source condition before proof work begins.

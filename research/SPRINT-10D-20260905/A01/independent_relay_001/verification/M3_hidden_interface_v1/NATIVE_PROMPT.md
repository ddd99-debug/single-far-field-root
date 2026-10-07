Run_id: 20260908T123424Z_c833285bfdff. Statement: Fix k>0 and d in S^2 and the coefficient-one plane wave exp(ik x dot d). Let D_0,...,D_m be bounded open C-infinity one-sided obstacles with connected individual exteriors, whose physical sound-soft total fields U_i have equal full complex far fields. Do not assume connected pairwise common exteriors. Extend U_i by zero to W_i inside closure(D_i). Choose R strictly containing all obstacles and use outward obstacle normal nu_i. Set q_R(f,g)=integral_(B_R)(grad f dot conjugate(grad g)-k^2 f conjugate(g)), F_R=integral_(boundary B_R)(partial_r U)conjugate(U) for the common outer field, B_ij=integral_(boundary D_i)(partial_nu_i U_i)conjugate(W_j), and v_i=W_i-W_0. Then all these integrals are well defined, q_R(W_i,W_j)=F_R-B_ij, F_R is real, B_ii=0, B_ij=conjugate(B_ji), q_R(v_i,v_j)=-B_ij+B_i0+B_0j, and q_R(W_i-W_j,W_i-W_j)=2 Re B_ij. Possible nonzero B_ij contributions are confined to parts of boundary D_i lying in G_j adjacent to bounded common-exterior components. The compression M_ij=-B_ij+B_i0+B_0j (i,j>=1) vanishes iff B_ij=i(t_i-t_j) for real t_i with t_0=0. Hermitian symmetry and zero diagonal alone imply no nonpositive sign: B_ij=c>0 off diagonal has M=c(I+J)>0 in every finite size. The explicit two-mode box fields defined in the proof are exact Helmholtz fields with complementary Dirichlet faces and independent real/imaginary parts, and their cross energy takes either sign at the two displayed widths. They are auxiliary local fields, not physical obstacle counterexamples. Finally, if all zero extensions of an equal-data family lie in the complex span of finitely many selected family extensions W_i1,...,W_is, then every member boundary is contained in the union of those selected boundaries. This last assertion is conditional on finite span and supplies no unconditional counting or global uniqueness theorem. Neither original full uniqueness nor an exact distinct equal-data physical obstacle pair is claimed.. Proof:
Execution constraints from the user: use installed runtimes/packages only, no pip/uv/bootstrap/install/upgrade, no paid API, no model downgrade. Existing Python: C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. Preserve the native independent verification workflow. The following is the complete standalone scoped mathematical proof, with historical comparison paragraphs omitted because no prior result is a premise.

# Extension to arbitrary equal-data families: exact interface identity and hostile test

CHECKPOINT

RH_MODE=RETHLAS_ONLY. This is fresh work following the frozen candidate_v1. The frozen statement, proof and source audit are unchanged. Visibility is the original and continuation packets and the authorized staged references. N19's normalized statement, full blueprint, and genuine report were read before considering hidden continuation. No B contact or external private history was used.

## Target and precise hypotheses

Fix the original k>0, d∈S² and p(x)=exp(ikx·d), with coefficient one. Let D₀,…,D_m be admissible smooth bounded obstacles with connected individual exteriors G_i. Their physical sound-soft total fields U_i have the same full complex far field. Do NOT assume that G_i∩G_j is connected.

Let W_i be U_i extended by zero to closure(D_i). Choose R containing all closed obstacles. Rellich and continuation make every U_i equal to one field U in a neighborhood of ∂B_R and outside that sphere. Put

    q_R(f,g)=∫_{B_R}(∇f·conj(∇g)-k² f conj(g)),
    F_R=∫_{∂B_R}(∂_r U)conj(U),
    B_ij=∫_{∂D_i}(∂_{ν_i} U_i)conj(W_j),
    v_i=W_i-W₀.

Here ν_i points from D_i into G_i. The original smooth boundaries are used in B_ij; no regularity assumption on a bounded common-exterior component is introduced. Every v_i is continuous, H¹, and compactly supported in B_R.

## Exact theorem: the surviving boundary matrix

Under the full physical hypotheses just stated,

    q_R(W_i,W_j)=F_R-B_ij,                     (1)
    F_R is real, B_ii=0, B_ij=conj(B_ji),     (2)
    q_R(v_i,v_j)=-B_ij+B_i0+B_0j.             (3)

In particular,

    q_R(W_i-W_j,W_i-W_j)=2 Re B_ij.           (4)

The integrand defining B_ij vanishes at every point of ∂D_i visible from the unbounded common exterior, and at every point in closure(D_j). A possible nonzero contribution is confined to a patch of ∂D_i lying in G_j and adjoining a bounded common-exterior component.

### Proof

The zero extension W_j belongs to H¹ and has a continuous trace on every original smooth boundary. Integrate the Helmholtz equation for U_i against conj(W_j) in B_R\closure(D_i). This is a standard Green identity with an H¹ test, justified by smooth approximation on this smooth domain. The inner outward normal for the integration domain is -ν_i. Therefore

    ∫_{G_i∩B_R}(∇U_i·conj(∇W_j)-k² U_i conj(W_j))
      =∫_{∂B_R}(∂_r U)conj(U)-∫_{∂D_i}(∂_{ν_i}U_i)conj(W_j).

The weak gradient of W_i is ∇U_i in G_i and zero inside D_i, so the left side is exactly q_R(W_i,W_j). This proves (1) with its sign fixed.

Because W_i=0 on ∂D_i, B_ii=0. Taking i=j in (1) gives F_R=q_R(W_i,W_i), which is real. Hermitian symmetry of q_R then gives B_ij=conj(B_ji). Expanding q_R(W_i-W₀,W_j-W₀) proves (3). Replacing the base obstacle by D_j proves (4).

For localization, let Ω_ij be the unbounded component of G_i∩G_j. At x∈∂D_i∩closure(Ω_ij), either x∈closure(D_j), in which case W_j=0 by definition, or x∈G_j. In the latter case approach x from Ω_ij and use U_i=U_j there plus U_i=0 on ∂D_i; continuity gives W_j(x)=0. If x∈∂D_i∩G_j is not in closure(Ω_ij), shrink a ball about x inside G_j. The exterior side of the smooth D_i boundary in that ball is connected and belongs to one common-exterior component, necessarily bounded. Hence only the stated hidden interfaces can contribute. All boundary integrals remain over the smooth ∂D_i, so no Green formula over a rough chamber was silently used. ∎

## What exact cancellation would require

Let M_ij=-B_ij+B_i0+B_0j for indices i,j≥1. It is the Hermitian Gram matrix of the form q_R on the differences. The frozen connected-common-exterior proof makes every B_ij zero pointwise by mutual zero traces, and hence M=0.

Without connectivity, (1)–(4) prove Hermitian symmetry but do not make M zero. In fact M=0 is equivalent to a very particular boundary matrix: there must be real numbers t_i, with t₀=0, such that

    B_ij=i(t_i-t_j).

Indeed M=0 first gives 2 Re B_i0=0 from the diagonal, so write B_i0=it_i; then B_ij=B_i0+B_0j=i(t_i-t_j). The converse follows by substitution. Thus even exact complex energy isotropy needs a special rank-at-most-two boundary structure, not merely the ordinary symmetry from Green's identity.

For a weaker min-max repair, it would suffice to prove M is negative semidefinite: then q_R≤0 on span_C{v_i}, and its complex dimension is at most N_{B_R}(k²). No such sign follows from (1)–(4).

Moreover this would repair only the finite-dimensional-span step. The binary evaluation step also used connected-overlap field equality: in a hidden component, W_i and W_j can both be nonzero with different values. A dimension bound by itself would not reproduce the frozen cardinality argument. This is a second downstream obstruction, not a reason to conceal the first one.

## Hostile algebraic test: the derived identities allow arbitrarily many positive directions

For any m and any real c>0, set B_ii=0 and B_ij=c for i≠j, including the base index 0. This matrix is Hermitian with zero diagonal, precisely as (2) requires. Its compressed matrix is

    M=c(I_m+J_m),

where J_m is the all-ones matrix. It is positive definite: for z∈C^m,

    z*Mz=c(∑|z_i|²+|∑z_i|²)>0 unless z=0.

Thus the identities and symmetries already proved are compatible algebraically with arbitrarily large positive rank. A finite negative index of the Dirichlet form does not bound this positive rank. This is an algebraic obstruction to that inference, not a realization by actual obstacles.

## Exact local Helmholtz hostile test: either sign survives Dirichlet portions and phase independence

This test keeps the local PDE, complementary Dirichlet faces, and local real/imaginary independence. It does not impose the full outgoing one-plane-wave scattering problem, and so does not refute a still-possible physical global cancellation theorem.

Let

    L=π√6/k,   μ=k√(2/3),   ν=k/√6=μ/2,
    φ₁(y,z)=sin(πy/L)sin(πz/L),
    φ₂(y,z)=sin(2πy/L)sin(πz/L),
    H_a=(0,a)×(0,L)×(0,L).

Define on the whole box

    f_a(x,y,z)=sin(μx)φ₁(y,z)+i sin(νx)φ₂(y,z),
    g_a(x,y,z)=sin(μ(a-x))φ₁(y,z)+i sin(ν(a-x))φ₂(y,z).

Both functions solve (Δ+k²)u=0 exactly: the two transverse eigenvalues are k²/3 and 5k²/6, which complement μ²=2k²/3 and ν²=k²/6. The field f_a is zero at x=0 and on all lateral faces; g_a is zero at x=a and on all lateral faces. Each field has independent real and imaginary parts on every nonempty open subset. A relation would extend analytically throughout the box; on any interior x slice with both sine factors nonzero, φ₂/φ₁=2cos(πy/L) varies with y, forcing both coefficients to vanish.

Orthogonality gives ∫φ₁φ₂=0 and ∫φ₁²=∫φ₂²=L²/4=:M₀. Green's identity, using only the x=0 face where g_a need not vanish, yields

    q_{H_a}(f_a,g_a)=-M₀[μ sin(μa)+ν sin(νa)].                 (5)

The other boundary contributions vanish because g_a=0 at x=a and both fields vanish on lateral faces. In (5), the normal derivative of f_a at x=0 is -μ φ₁-iν φ₂; multiplying by conj(g_a) confirms both displayed negative signs.

At a_-=π/(2μ),

    q_{H_{a_-}}(f_{a_-},g_{a_-})=-M₀ μ(1+√2/4)<0.

At a_+=3π/(2μ),

    q_{H_{a_+}}(f_{a_+},g_{a_+})= M₀ μ(1-√2/4)>0.

Multiplying g_a by a constant phase preserves its local PDE, Dirichlet faces and phase independence and rotates this cross-energy. Thus the local mechanism has neither a fixed sign nor a fixed complex phase.

This box is an auxiliary bounded Lipschitz region, not a complete hidden component realized by two smooth physical obstacles. Its purpose is exact: partial Dirichlet conditions, selfadjointness and physical-style local phase independence alone do not eliminate the interface terms. A proof of physical cancellation must invoke additional global coupling which this example lacks.

## A conditional support rigidity fact

Even without connected pairwise common exteriors, finite-dimensionality would have a geometric consequence. Suppose the zero extensions of an equal-data family lie in the complex linear span of finitely many chosen extensions W_{i₁},…,W_{i_s}. Then

    ∂D_j ⊂ ∂D_{i₁}∪…∪∂D_{i_s}

for every family member D_j.

To prove this, take a point of ∂D_j outside that finite union and a small ball avoiding the union. Each basis extension is either identically zero there or a real-analytic Helmholtz solution there. Consequently W_j is analytic in the whole ball. It vanishes on the nonempty obstacle-side open half of the ball, so analyticity makes it zero on the exterior-side open half as well. This contradicts physical nontriviality in G_j. The point therefore cannot exist.

This is conditional on the finite span; it does not establish that span. It also does not by itself supply a finite counting bound: arbitrary smooth basis boundaries can have complicated hidden intersection sets, and the frozen binary coding is unavailable. No unsupported global counting consequence is drawn from this fact.



Use AGENTS.md to verify the above proof for the statement.
# Actual ball direction versus all real common-wall controls

Complete scoped author candidate. Original problem remains UNRESOLVED. The starting pair below is HYPOTHETICAL, not a constructed counterexample.

Fix the original k>0, d in S², and p(x)=exp(ik x·d), with coefficient one. Suppose D_j=A_j∪C, j=1,2, is a distinct original-admissible same-data pair in the exact C084 one-active-component form. Thus E is the unbounded common fluid,

    E = R³ \ (K_* ∪ closure(C)),

K_* is the compact connected active filled component, closure(C) is separated from K_*, and A_j retains ALL original material in K_*, including any internal shared material. Every original exterior G_j is connected. No smoothness or finite-intersection hypothesis is imposed on K_*.

Choose j for which Ω=int(K_*)∩G_j is nonempty, and let

    E_k(Ω) = {v∈H¹_0(Ω;C): (Δ+k²)v=0 weakly},
    m = dim_C E_k(Ω).

The complete eigenspace is used. If both defects are nonempty, every bound below holds with either m, hence with their minimum.

When C is nonempty, fix a relatively open patch P⊂∂C and a compact K_P⊂P. Let X be the real Hilbert space of H⁵(∂C;R) functions supported in K_P, with its H⁵ norm. When C is empty, set X={0}. Let U=U_1=U_2 on E, and let q be the common actual material-to-fluid normal derivative on ∂C. For h∈X, define w_j[h] as the complete outgoing solution on G_j with trace −h q on ∂C and zero on every A_j wall. Set

    A h = w_2[h]^∞ − w_1[h]^∞,
    Y = L²(S²;C), viewed as a real Hilbert space.

Let G_j(x,z) be the FULL outgoing Dirichlet Green function for D_j, normalized by (Δ_x+k²)G_j=−δ_z and far field exp(ikr)G_j^∞(θ,z)/r. Define the actual leading common-ball mismatch

    b(z) = −4π U(z)[G_2^∞(·,z)−G_1^∞(·,z)],  z∈E.

These point-source Green functions are analytic tools for the exact physical ball response. No active source, new incidence or freely chosen complex loading is added to the physical problem.

## A. A finite exceptional set for the entire control space

The set

    Z_X = {z∈E: U(z)≠0 and b(z)∈ran_R A}

contains at most floor((m−2)/2) points. In particular it is finite, despite X being infinite dimensional. This is a statement about the ACTUAL required direction b(z), not an arbitrary worst-case right-hand side. Centers at which U(z)=0 are expressly excluded from this count.

## B. Joint actual nonlinear response and legal geometry

Fix z∈E with U(z)≠0 and z∉Z_X. Choose a bounded linear ambient extension of the common normal graph, supported in a fixed collar of K_P and away from K_*, z and a surrounding sphere. Write C_h for the resulting deformation. There exist δ>0, a_0>0 and K<∞, depending on these fixed actual objects, such that for smooth real h∈X with ||h||_X<δ and 0<a<a_0, the obstacles

    D_j(h,a)=A_j∪C_h∪B_a(z)

are distinct and original-admissible. Their complete actual far-field difference F(h,a), for the unchanged original unit plane, satisfies

    ||F(h,a)−A h−a b(z)||_Y
       ≤ K[||h||_X²+a||h||_X+a²].

All angular modes, old wall responses and ball feedback are included. The active material difference remains unchanged in K_*.

## C. Actual bounded-cost repair is impossible

For every finite M>0 put

    δ_M = dist_Y(−b(z), A{h∈X: ||h||_X≤M}).

Then δ_M>0. For every smooth real h∈X with ||h||_X≤Ma, the complete response obeys

    ||F(h,a)||_Y ≥ aδ_M − Ka²(M²+M+1).

In particular this is at least aδ_M/2>0 whenever the preceding legal radii hold, Ma<δ, and a≤δ_M/[2K(M²+M+1)] (omit the last restriction when K=0).

Consequently no common-wall repair with H⁵ cost O(a) can restore the complete far field at this center. If a_n↓0 and smooth exact repairs h_n→0 in X do exist, then necessarily ||h_n||_X/a_n→∞. In every nonempty open O⊂E, a center meeting these hypotheses exists, since U has no open zero set and Z_X is finite.

## Scope boundary

This does not exclude larger-cost or non-Lipschitz corrections, rougher norms, changes of the active A_j, or an isolated original pair. A weak H⁵ control used in the proof is only a linear limiting object; it is not promoted to a C∞ physical endpoint. The original fixed background is retained throughout and is changed only in the expressly stated physical test. Background sensitivity is not original uniqueness.

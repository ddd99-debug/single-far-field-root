# The physical spectral exception: source check and exact attack

phase_id=phase_002; execution_id=resume_003. This document distinguishes source statements, independent derivations, and the missing original implication. It is not covered by the scoped native verdict.

## Primary source and reading boundary

Annalena Albicker and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on unbounded domains*, Inverse Problems 36 (2020) 085014, DOI [10.1088/1361-6420/ab98a3](https://doi.org/10.1088/1361-6420/ab98a3). paper_id=Albicker-Griesmaier-2020; arXiv id not supplied. [Published primary PDF](https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf), [KIT preprint record](https://publikationen.bibliothek.kit.edu/1000117730).

Both PDFs and extracted texts are retained in downloads/phase_002/resume_003/. Sections 2–3, the localized-wave proof in Section 4, and the statements and proofs of Theorems 5.3 and 5.5 were read. The displayed exception definition on published page 13 was also inspected in the rendered theorem_5_3_page13.png: text extraction loses closure bars. Theorem 3.2's proof refers to its reference [31]; that reference chain is not represented as an independently read book proof. The algebraic mechanism needed here is reconstructed below.

The exact monotonicity part used as a starting point is Theorem 5.3(a): for bounded open Lipschitz B,D in R^n, n=2 or 3, with connected R^n\closure(D), if closure(B) is contained in D and the obstacle is Dirichlet, then

    Re F_article <=fin -H_B* H_B.

Here H_B:L²(S^(n-1))->H^(1/2)(boundary B) is the Herglotz trace; <=fin means the right side minus the left has finitely many negative eigenvalues. There is no interior nonresonance assumption in this part. In dimension three F_article=4pi F_ours. The enclosing-probe result Theorem 5.5 has additional interior Dirichlet/Neumann nonresonance assumptions; it is not applied to T1. Neither theorem concerns only one known column of F.

## 1. A boundary Hilbert space makes the exception unambiguous

The following is an independent operator reconstruction for a smooth Dirichlet D. Write Sigma=boundary D and Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|). Let

    S:H^(-1/2)(Sigma)->H^(1/2)(Sigma)

be its single-layer trace, let S_i use the decaying kernel exp(-|x-y|)/(4pi|x-y|), and let G map exterior Dirichlet data to the article-normalized outgoing far field. Set X=H^(-1/2)(Sigma) with the positive inner product induced by S_i. The Yukawa potential energy identity gives positivity and coercivity in this norm. The leading singularity of S-S_i cancels; the remaining boundary kernel gains additional regularity, so it is compact from H^(-1/2) to H^(1/2). These facts also appear in source Theorem 3.2(d,e).

With the dual adjoint A=G*:L²(S²)->X, its *Hilbert* adjoint in the S_i metric is

    A^dagger=G S_i.

This distinction is necessary: G* is not being confused with a Hilbert adjoint into an unspecified Sobolev metric. The familiar boundary representation gives H_D=S*G* for the incident trace H_D, and the scattered trace is -H_D. Therefore

    F_article=-G S*G*,
    H:=-Re F_article=A^dagger T A,
    T=S_i^(-1) Re S=I+compact.                         (1)

The real-part factor T is self-adjoint on X. These identities may be recovered without a nonresonance inversion of S: the exterior Green representation and its adjoint give H_D=S*G*, then exterior uniqueness gives F_article=-G H_D. They remain valid when S has a kernel.

Let W be the finite sum of eigenspaces of T with eigenvalues at most 1/2. The correct angular exception is

    E=A^dagger W.                                     (2)

For f perpendicular to E, (Af,w)_X=0 for every w in W, and hence

    (Hf,f)=(TAf,Af)_X >=(1/2)||Af||_X².

There is no justification for replacing E by the negative spectral subspace of H, the nonzero spectral subspace of H, or A^(-1)W. The finite-dimensional counterexample in EXACT_HOSTILE_TESTS.md explicitly disproves the last replacement. Published page 13 prints a preimage-style span in terms of G*psi being an eigenvector of its boundary compact K. Taken literally, that definition alone does not justify the next orthogonality implication. The adjoint pullback gives the needed finite exception and repairs that algebraic step. This observation does not refute Theorem 5.3(a).

## 2. The probe changes the exceptional operator

For closure(B) contained in D, let P map the outgoing Dirichlet solution outside B to its trace on Sigma. The positive separation of the boundaries makes P compact. Exterior uniqueness gives G_B=G P, and the trace identity gives

    H_B=J_B A,    J_B=S_B* P*.

Use the appropriate Sobolev Hilbert adjoints, or a weaker L²(boundary B) norm if desired. The operator whose sign matters for the actual comparison is

    H-H_B*H_B=A^dagger T_B A,
    T_B=T-J_B^dagger J_B=I+compact.                    (3)

Its bad boundary spectral space W_B, for example the eigenvalues <=1/2 of T_B, generally differs from W. The actual angular exception can be chosen as E_B=A^dagger W_B. For f perpendicular to E_B, equation (3) is nonnegative. This reconstructs the finite-exception part needed from Theorem 5.3(a).

Equation (3), rather than the spectrum of H alone, identifies the probed PDE exception. In particular, zero modes of T may become *negative directions of T_B*. Discarding kernel directions before introducing the probe loses precisely the mechanism tested by T1.

## 3. Exact detection of the supplied standing wave by that exception

Take D to be either T1 obstacle, V_0(x)=V(kx), and q=partial_nu V_0 on Sigma with outward obstacle normal. It is real, smooth and nonzero. The physical total field for g0 is exactly V_0 and its scattered field is zero.

In the article normalization,

    A g0=q.                                          (4)

Here the extension of A to distributions is defined by its smooth angular kernel. To check (4) directly, let w_t be the outgoing solution with exterior Dirichlet datum t. Its article far field has the Green formula

    Gt(omega)=integral_Sigma
      [t(y) partial_nu exp(-ik omega·y)
       -partial_nu w_t(y) exp(-ik omega·y)] dS_y.

Pair with the real antipodally invariant g0. The second term is zero because V_0 vanishes on Sigma, and the first gives integral_Sigma t q. This is exactly the dual-adjoint identity (4).

The interior Green formula gives the single-layer potential S_potential q=V_0 in D and zero outside. Its trace is zero, so S q=0; since q is real, also S* q=0. Hence Tq=0. Thus q lies in W and

    <g0,A^dagger q>=||q||_X²>0.                       (5)

So an actual smooth angular exception detects the standing g0. At the same time H g0=0: both Fg0 and F*g0 vanish, by unitarity of I+ikF/(2pi). Consequently g0 pairs to zero with every nonzero angular eigenfunction of H. There is no contradiction between these two facts; the spaces are different.

For the actual probe B={|x|<1/k}, J_B q=H_Bg0 is nonzero because V is strictly positive there. Equation (3) now gives

    (T_B q,q)_X=-||H_Bg0||²<0.

Therefore the spectral projection w=projection_(W_B)q is nonzero, and

    <g0,A^dagger w>=(q,w)_X=||w||_X²>0.               (6)

This answers the exceptional-space test against the full accepted physical T1, with the probe included. It is not an argument that a single atom inherits an L² estimate.

## 4. Why a single atom and a standing atomic combination differ

If a smoothing self-adjoint angular operator annihilates delta_d, each of its nonzero eigenfunctions vanishes at d. If it annihilates g0, only the weighted sum of eigenfunction values at all T1 atoms vanishes. The new scoped native proof makes the distinction stronger for T1: its full physical difference kernel is exactly span{g0}, so no individual atom is in that kernel.

That distinction alone does not give the required orthogonality to E_B, nor to the relative two-obstacle PDE exceptions. The actual resonant projections for an arbitrary physical pair are written in GENERAL_PHYSICAL_DERIVATIONS.md, equations (6)-(7). They are necessarily nonzero for a nonzero physical kernel element. An argument using only nonzero angular spectral orthogonality cannot silently remove them.

## First unsupported implication and reproducibility

The unsupported general implication is that the angular null relation at delta_d imposes the additional resonant compatibility needed to exclude P_R delta_d from B_1 K_R for every distinct physical pair. The source supplies a finite exceptional space, not this implication. Its multi-incidence localized-wave method selects L² densities outside specified finite spaces; it does not select the prescribed delta_d, and an approximate identity has unbounded L² norm. The verified T1 obstruction shows why that limiting shortcut fails.

Read the retained primary text and page-13 rendering, then reproduce equations (1)-(6) and the exact matrix check. The arithmetic script is EXACT_CHECKS.py. The true native theorem-search outputs are retained as search_monotonicity.json, relative_search.json, groundstate_search.json, interface_search.json and crossing_search.json. Unrelated search hits are not imported as premises.

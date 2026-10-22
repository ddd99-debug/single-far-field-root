# Main derivation 01 — controlled deformation of restriction spaces; N commutator

2026-10-11, same foundations stage. UNVERIFIED MAIN DERIVATION; not a native fact, no novelty or general uniqueness claim. Actual source reads: C020 S2/P2 in full; MATH003 master in full; C076 new proof §§1–7 in full; C087 REQ3 statement and proof §§1–5. C076 appendices have not yet been personally read by main. Operator reading is recorded separately.

## X: a precise extension of the propagation consumer

Let S be an integer spectrum whose tail separation tends to infinity, and H_S its closed Fourier subspace in L²(T). C076 §§1–2 proves that every nonempty open arc has bounded-below restriction on H_S, and that f in H_S agreeing with an analytic function on an arc has a globally analytic representative. These are historical inputs here, not current accepted predecessors. Below is an explicit derivation to be checked by a worker before submission.

Suppose K:H_S→L²(T) is compact and is uniformly analytic smoothing: for constants C,R>0, every f in H_S has a periodic smooth Kf with

    ||∂_θ^j Kf||_∞ ≤ C R^(-j) j! ||f||_2,  j≥0.

Set T=ι+K, where ι is inclusion, and M=T(H_S). The conclusion is that M is closed, restriction M→L²(I) is bounded below on every open arc, and any element of M whose restriction is analytic on one arc is globally analytic. Unlike C076's original class, M need not have sparse Fourier support.

First ker T is finite dimensional. Otherwise take an orthonormal sequence f_n there; compactness of K gives a convergent subsequence Kf_n, while f_n=-Kf_n, impossible. On H_0=(ker T)^⊥, T is bounded below: a normalized sequence f_n with Tf_n→0 has a weakly convergent subsequence f_n⇀f; compactness gives Kf_n→Kf, hence f_n→-Kf strongly. Its limit lies both in ker T and H_0, contradiction. Thus M is closed and its minimal preimage map M→H_0 is bounded.

For g=Tf, if g is analytic on I, then f|I=g|I-Kf|I is analytic. C076's analytic-reconstruction lemma makes f analytic on the entire circle; hence g is also globally analytic. In particular g|I=0 implies g=0 globally by the analytic identity theorem. This argument never gives physical values in material.

For the quantitative lower bound, suppose ||g_n||_2=1, g_n∈M, ||g_n||_L²(I)→0. Choose the bounded minimal preimages f_n∈H_0. After a subsequence f_n⇀f and Kf_n→Kf in L². Then g=Tf has g|I=0, so g=0 and f=0 by minimality. Therefore Kf_n→0. On I, f_n=g_n-Kf_n tends to zero, and the C076 lower restriction bound on H_S implies f_n→0 in L². This contradicts ||Tf_n||=1. All compactness arguments concern one fixed actual angular space, not a geometry-uniform constant.

The safe-fluid-box propagation in C076 §3 now applies to M itself. The restricted range is closed. In a real-analytic fluid box, every continuous annihilator of that range applied to the actual angular slice is an analytic scalar function of meridian variables. Vanishing on an open meridian subset propagates through that box. On overlaps the auxiliary representatives are globally analytic by the preceding argument, so agreement on the overlap arc extends to the safe larger arc. Connectedness of the actual exterior minus the rotation axis then propagates the relation. This is a proper-space consumer only when the propagated M actually excludes the original source-end Cauchy trace; being closed alone does not suffice.

**Unpaid producer:** the complete nonrotational wall recurrence has not been shown to give such a fixed T=ι+K, much less the uniform analytic smoothing bound. A Fourier shift with coefficient of nondecaying size is not compact. Even a compact but merely smooth perturbation does not supply the analytic-reconstruction step. The max2 probe must calculate the actual first coupling, its degree dependence and free coefficients before this lemma has a physical application. It may instead disprove this particular route. No arbitrary C∞ wall is declared analytic.

## N: what derivative closure of the finite incidence space would really require

For an actual nested shell eigenfield v with an entire local incidence f=Pv, reconstruct its true exterior field U_v=f-S_-q_- on G_-, equal to v in the shell and zero on both complete walls. For a real constant vector b, differentiating gives a Helmholtz field b·∇U_v whose incident part is b·∇f and whose outgoing part is -b·∇S_-q_-; its boundary values on each actual wall are

    (b·ν_-)q_- on Γ_-,       (b·ν_+)q_+ on Γ_+.

Consequently differentiation does NOT preserve the two-wall Dirichlet space. Let r_b be the unique outgoing solution on the actual connected G_- with inner trace -(b·ν_-)q_-. Then the physical response to b·∇f is b·∇U_v+r_b. It has the second complete zero wall exactly when

    r_b|Γ_+ = -(b·ν_+)q_+.

This is a full two-wall Poisson compatibility, with the real-frequency exterior problem well posed but no shell inverse assumed. It is the precise correction missing from a Cayley–Hamilton argument based only on finite dimensionality of P(E_ent). No extra illumination is measured: derivative fields are mathematical tests, and matching their two walls is an additional conclusion to prove, not supplied data.

At the layer level, with β=b·ν and b_T=b-βν on Γ_+,

    b·∇_x P v = S_+[div_Γ(q_+ b_T)] - D_+[β q_+]

in D_+, where Dσ(x)=∫Γ ∂_(ν_y)Φ(x,y)σ(y)dS. This follows from ∇_xΦ=-∇_yΦ and integration by parts on the COMPLETE closed wall. The double-layer term is retained; there are no patch-edge omissions. Finite dimensionality cannot replace it by a compatible single-layer eigentrace.

If an entire finite-dimensional incidence space were invariant under all Cartesian derivatives, the restricted commuting derivative matrices would supply constant-coefficient annihilators of the INCIDENT fields. This does not supply an annihilator of the actual total field, which is what the operator X note's source consumer requires. There are TWO separate unpaid arrows: incidence-space derivative invariance, and transfer through the physical response. The second cannot be inferred from the first.

Following the operator's explicit commutator check, write R(f)=U_f and C_b f=partial_b R(f)-R(partial_b f). Then C_b f is outgoing with complete-wall trace (b·nu)q_f, and C_b f=-r_b in the notation above. It cannot vanish for a nonzero physical response and nonzero real b: a maximum of the height b·x on the compact smooth wall gives a patch with b·nu≠0; vanishing of the commutator would give zero Cauchy data on that patch and force U_f=0 in the connected true exterior. Even I=span(p_d) is derivative invariant while C_b p_d is nonzero. For a polynomial differential operator, the iterated response commutators must all be retained. MATH003 identifies the related translation/Ward content as old. These calculations test a proposed transfer, not a new bridge.

## Status

The X compact-perturbation calculation is a complete abstract candidate argument conditional on C076's two functional-analytic inputs; applicability is OPEN. The N calculation explicitly locates the two-wall derivative defect and is not claimed novel. General N, X, CB and SC all remain OPEN. Main has submitted no fact. Next: compare max2's actual coupling to compactness/analytic smoothing, and max's complete detector pairing to the conjugation/radical identities.

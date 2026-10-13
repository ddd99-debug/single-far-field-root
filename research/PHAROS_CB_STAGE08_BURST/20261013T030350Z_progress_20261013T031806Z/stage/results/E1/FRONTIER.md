# E1 first frontier — 2026-10-13T03:14Z

General original CB pairs, fixed coefficient-one p, all hidden components retained. Candidate identities only; no fact submission. Full f8b and 4cd carrying proofs have now been read.

Put W_j=1_{G_j}U_j, h=W_1-W_2, mu=q_1 delta_{Gamma_1}-q_2 delta_{Gamma_2}. Then h is compact H^1 and Lh=mu. For smooth a,

    <a p,mu> = -integral grad a.(p grad h-h grad p).

The antisymmetric bilinear current has the complete interface law

    div(W_2 grad W_1-W_1 grad W_2)
      =W_2 q_1 delta_{Gamma_1}-W_1 q_2 delta_{Gamma_2}.

It vanishes on the two difference-material regions and on E, and retains

    integral_{Gamma_1} a W_2 q_1 - integral_{Gamma_2} a W_1 q_2
       =-integral_H grad a.(U_2 grad U_1-U_1 grad U_2).

This computes the hidden-fluid contribution without identifying U_1 and U_2 there. It also shows precisely that a bilinear antisymmetric pairing cannot retain the original common E term.

The next implementation is the sesquilinear mixed current

    K=conjugate(W_2) grad W_1-W_1 grad conjugate(W_2),
    div K=conjugate(W_2)q_1 delta_{Gamma_1}-W_1 conjugate(q_2)delta_{Gamma_2}.

On E, K=2i Im(conjugate(U)grad U), so this variant retains the common physical phase current. Unlike diagonal stress, its interface has cross-field traces, and its hidden term uses both own fields. Full source evaluation and mixed energy/stress are being derived.

First unpaid arrow: show a source-sensitive sign or bound on these complete cross-interface/hidden-fluid terms. A zero compact-current integral is not an upper bound, and retaining phase current is not yet retaining the positive Fgap/collar budget.

Original consumer: a general original-pair obstruction if the cross-interface law can be made incompatible with the fixed p; conditional A2 only if the exact accepted collar entrance is separately present. No general N, X, CB or SC conclusion follows yet.

# Actual-source nonreality and the normalized normal identity

Author derivation, not independently verified. All norms and farfields use the FF4 convention of the common actual object.

## Statement and hypotheses

Fix any one of the actual smooth bounded nonempty CB materials in the common object, with k>0, p(x)=exp(ik d.x), U=p+s, U=0 on the entire wall Gamma, outgoing s, and nu outward from material. Put q=partial_nu U, h=conj(p)q, H=S q, w=conj(p)H. The given actual-source representation is H=p inside D and H=-s in its connected exterior.

Then w=1 in D, w=1 on Gamma, its interior normal derivative is zero, and its exterior normal derivative is -h. Moreover

    -Im integral_Gamma h dS = k/(16 pi^2) integral_S2 |F(omega)|^2 d omega > 0.

In particular, the actual h cannot be real-valued. This is stronger than merely saying it need not be pointwise positive. It is not a new uniqueness theorem.

## Complete derivation

The boundary condition gives s=-p. Consequently the exterior normal derivative of w=-conj(p)s is

    partial_nu w = -conj(p) partial_nu s + ik(d.nu)conj(p)s
                 = -conj(p)[partial_nu s + ik(d.nu)p] = -h.

Inside material w is the constant one, a statement about a mathematical layer, not an extension of U. Thus the jump of partial_nu w, exterior minus interior, is -h. With L=Delta+2ik d.grad, Lw=-h delta_Gamma distributionally. The boundary normal identity retains the actual density and is not a freely chosen integral-equation source.

Now use H=-s in G. Green's first identity on B_R minus closure(D) has real volume term integral(|grad H|^2-k^2|H|^2). Its boundary terms are the outer flux and minus integral_Gamma conjugate(H)partial_nu H. Taking imaginary parts gives

    Im integral_Gamma conjugate(H)partial_nu H
      = lim_R Im integral_partial_B_R conjugate(H)partial_r H
      = k/(16 pi^2) integral_S2 |F|^2.

Here H=-s has outgoing FF4 amplitude -F. On Gamma, H=p and partial_nu H=ik(d.nu)p-q. Therefore conjugate(H)partial_nu H=ik(d.nu)-h. The divergence theorem gives integral_Gamma d.nu=0, proving the displayed identity with its exact sign and normalization.

Strict positivity: if F vanished identically, the exterior Rellich implication already used in the common object would give s=0 in connected G. The boundary condition would then require the nowhere-zero p to vanish on Gamma, a contradiction. Thus its L2 norm is nonzero.

## Immediate consequences and limits

For the hypothetical equal-farfield pair, both imaginary source totals equal the same strictly negative number. Subtracting the two radiation identities yields zero; it does not leave a positive pair obstruction. In fact forward farfield equality already gives integral_Gamma1 h1=integral_Gamma2 h2, since F_j(d)=-integral h_j. No positive-sign hypothesis for h can be inferred from the nonnegative phase |x-y|-d.(x-y).

Confidence: algebraic derivation checked locally, author-only. The nonreality assertion is not fragile under the stated actual-field hypotheses. The candidate inference from nonnegative phase to source positivity is rejected; it contradicts this identity. No physical counterexample was sought or produced.

## Dependencies and reproducibility

Definitions and actual-source representation: FULL common-object read. Green's identity and differentiation are displayed. The already stipulated outgoing/Rellich property is used only for strict positivity. No foreign accepted fact, spectral simplicity, absence of resonance, symmetry, nesting, or discarded mode is used.

Reproduce by inserting s=-p into the normal derivative, taking the imaginary part of Green's identity on the full exterior, and using the stated FF4 asymptotic. No floating-point calculation is involved.

## First unproved arrow

Derive a sign or coercive restriction on the actual two-source difference that remains strictly nonzero when the farfields agree. The one-source positive radiated power above cancels for equal farfields.

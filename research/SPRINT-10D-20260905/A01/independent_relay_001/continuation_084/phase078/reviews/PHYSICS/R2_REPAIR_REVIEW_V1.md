# PHYSICS review: exact full-wall repair addendum

Reviewed input: tasks/R2/PHYSICAL_REPAIR_ADDENDUM_V1.md, SHA256 AD9A4E85FAA4341575861A8A410F91A63BD817241435E847AA4D36E3A6217C9E. This supplements, and does not replace, RING_REVIEW_V1.md. No native verifier was called.

## Audit outcome

No gap found in either scoped conclusion: full exterior Dirichlet repair removes the free coefficient c, and the specified positive algebraic choice of epsilon/a gives an actual admissible pair with unequal physical far fields. The latter uses the complete carrying exposed-angle proof, not a previous verdict.

## Whole physical repair

On each TRUE exterior, u_Dj^s-c Phi_j is homogeneous and outgoing and has whole-wall trace -p-c Phi_j. The difference between it and any proposed radiating correction has zero Dirichlet data on EVERY physical component. The standard exterior uniqueness proof uses the imaginary Green flux, zero inner-wall trace, nonnegative outgoing far-field flux and Rellich. It does not use an interior DtN map or an interior nonresonance assumption. Thus the corrected total field is exactly U_Dj and has no dependence on c. The auxiliary equality of far fields disappears from the repair problem: the repaired difference is exactly the original physical scattering difference for the chosen two solids.

## Exact independent gradient and exposure check

At the outer intersection circle use tau_1=(15+sqrt(33))/16, so 1<tau_1<2. The lower D1 wall z=-t meets the upper D2 wall z=h+t at h=-2t. For larger rho up to sqrt(2)a the open gap h+t<z<-t exists. Its midpoint path z=h/2 reaches rho>sqrt(2)a, where both solids are absent, then infinity. Thus this outer circle is exposed to the unbounded common component E. It is not the hidden boundary circle at the smaller root.

The two defining functions are

    F1=rho^2/(2a^2)+z^2/epsilon^2-1,
    F2=rho^2/(2a^2)+(z-h)^2/epsilon^2-1.

At the intersection their outward gradients, scaled to vertical magnitude one, are exactly

    (epsilon^2 rho/(2a^2 t),-1)=(eA,-1),
    (epsilon^2 rho/(2a^2 t)-h',+1)=(eB,+1),

because h'=-8 epsilon rho/a^2. The opposite vertical signs are required by the actual solid sides. Their determinant has magnitude e(A+B)>0, so the intersection is transverse. This independently confirms that the rejected same-vertical-sign angle bound is inapplicable; it was an orientation counterattack error, not an error in the addendum's construction.

Equation (8) is the positive root of 2sqrt(2)ABe^2-(A+B)e-2sqrt(2)=0. Consequently the dot product e^2AB-1 equals e(A+B)/(2sqrt(2)), whereas the cross-product magnitude equals e(A+B). The oriented cosine is therefore exactly 1/3. This calculation uses arbitrary positive A,B satisfying the displayed geometry; the author's decimal check is unnecessary for the proof.

If theta/pi were rational, the integer recurrence P_0=2, P_1=X, P_(n+1)=X P_n-P_(n-1) would give the monic integer polynomial P_N(X)-2 with root X=2cos(theta)=2/3 for some N>=1. A rational root of a monic integer polynomial is an integer, contradiction. Thus theta/pi is irrational.

## Carrying dependency and exact applicability

I read the complete carrying statement and proof of exposed-contact assertions 1--3 in staged_continuation/terminal_stage_20260926d/carrying_inputs/C033_P.md, SHA256 B5F7F3AF282308EDE31607404922070735CA859E668B5AD234B4D708AD4F433E. This includes the finite-boundary-order proof, legal equality only on E, and the leading homogeneous harmonic polynomial argument yielding rational tangent-plane angles. No later cluster-recombination assertion in that file is needed here.

The exact used implication is: for two original admissible sound-soft fields for the same fixed k,d and coefficient-one plane, equality of full complex far fields forces the angle at every E-exposed transverse old-wall contact to be a rational multiple of pi. The constructed solids are bounded, analytic and one-sided with connected individual exteriors. The contact is explicitly E-exposed and transverse. Assuming equality of their REPAIRED physical far fields would meet all hypotheses and contradict the exact angle above. Hence those actual far fields differ.

The proof never applies the exposed-angle theorem to the nonzero-boundary auxiliary fields. It applies it to the physical fields only after exterior Dirichlet repair. This distinction is essential and correctly maintained.

## Scope and first open arrow

This closes the realization test for one explicit pair. It is an application of an existing carrying theorem, not a new general uniqueness theorem. It does not assert that all compact-cut mechanisms produce irrational exposed angles.

First open arrow: general equal-far-field continuations => simultaneous complete zero walls for distinct original admissible obstacles, or a general obstruction to those walls.

Terminal verdict for the original-task lane: CHECKPOINT.

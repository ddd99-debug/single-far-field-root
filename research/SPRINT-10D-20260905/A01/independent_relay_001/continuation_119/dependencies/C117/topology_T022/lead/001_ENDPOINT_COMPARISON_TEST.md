# Endpoint comparison test for the ACTUAL normalized q0 forcing

Working derivation; not a new family or accepted theorem. The full seed formulas are C095 infinite_inverse.tex, read in full. The comparison uses the same finite seed outgoing field s0 with its central singularity retained inside the actual A. It is valid only when that inclusion and the real radial graph charts below are paid. This idea has explicit-multipole comparison ancestry; novelty is NOT asserted.

## Actual objects and exact comparison

Fix lambda. Write c=t d and V=p-q0+sum d_j Q_j, so I=q0+tV. Let U0=q0+s0 be the complete old seed field with zeros at radii R_A=a,R_B=b. At a complete current zero state, U=I+P_A[-I|A]. Since s0 is outgoing on the WHOLE current A exterior,

    U_A[q0]=U0-P_A[U0|A],
    D:=U-U0=t U_A[V]-P_A[U0|A].                         (1)

There is no evaluation of an unknown actual field in solid. The explicit U0 is defined on a neighborhood of both old-to-new radial segments; its central singularity is inside all materials. Every occurrence of P_A is the same complete actual outgoing solver.

Represent the current walls as x_i(omega)=(R_i+rho_i(omega))omega. Put v_i=rho_i omega, h_i=v_i dot nu_i. Taylor's exact endpoint identity, with U0(R_i omega)=0, is

    U0(x_i)=grad U0(x_i).v_i-J_i,
    J_i=int_0^1 theta Hess U0(R_i omega+theta v_i)[v_i,v_i]dtheta.

At the COMPLETE zero U, grad U(x_i)=a_i nu_i (a_A=a,a_B=b). Hence

    U0|i=a_i h_i-r_i,  r_i=grad D(x_i).v_i+J_i,
    M q0=L_U(h_A,h_B)-r_B+E r_A.                        (2)

This identity retains the tangential component of v_i through grad D.v_i. Neither the separate q0 nor V trace is set to zero. All normal and graph factors are actual. It does not differentiate E at a trial geometry or claim a full-zero identity along the intervening segment.

Let ell_S be the actual trace-to-control functional of the complete real augmented solve, with ell_S M f=Pi_S f and ell_S L_U=0 on lawful real normal pairs in its analytic domain. Then

    Pi_S q0=ell_S(-r_B+E r_A).                           (3)

This step is valid ONLY where that whole real solve has been proved. It does not build ell outside the old domain.

## Attempted source-specific estimate and present gap

On a fixed smaller legal analytic width, (1) suggests the concrete majorant

    ||r_B-E r_A|| <= C_forward [||rho||^2+t||rho||||V||],
    |Pi_S q0|/t^2 <= ||ell_S|| C_forward
                          [(||rho||/t)^2+(||rho||/t)||V||]. (4)

The norms must retain the actual analytic trace order, real normal projection, E, graph pullback, poles, and the spare-width costs for gradients. A real C2/Sobolev estimate alone is NOT the normalized all-mode analytic estimate required by the current task. No numerical value or new uniform constant is asserted.

Inside the old section, rho=O(t), d bounded and the old forward/real inverse supply such finite smaller-width bounds; this is OLD_LOCAL. The first attempted nonautomatic substitution is to control the ACTUAL residual in (3), including its normalized tail-to-low return, on a larger paid domain without replacing it by an arbitrary-source full inverse bound. Equations (1)-(3) expose that target but do not close it. The role of a potential improvement over the supplied Hessian formula is avoiding a differentiable path of selected states or deleting split-source transports; it is not an automatic domain extension.

Next test: reconstruct the source-specific high-return in (3) and compare its normalized operator difference to the old WHOLE complex neighborhood. If it only yields the same product of old inverse and forward constants, classify as a failed improvement, not as a new obstruction or theorem.

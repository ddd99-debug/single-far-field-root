# Actual joint-rotation repair test

AUTHOR_ONLY, outside req1. This is a downstream calculation with the actual full exterior fields, not a new accepted uniqueness theorem.

Let A be a real skew matrix, R_s=exp(sA), v=Ad, and L_A=(Ax).grad. Set q_v=ik(v.x) exp(ikd.x). Uniqueness and Euclidean covariance give the exact actual-field identity

 U_(R_s D,d)(x)=U_(D,R_s^-1 d)(R_s^-1 x).

Differentiating on every compact old exterior subset yields the Eulerian shape field

 w_D=-L_A U_D[p]-U_D[q_v].

Both terms are full solutions, not a finite jet replacement for the original field. The incoming parts cancel because L_A p=-q_v, so w_D is outgoing. On the WHOLE old boundary,

 w_D=-(Ax.nu_D) partial_nu U_D[p],

since U_D[q_v] has zero Dirichlet trace and tangential derivatives of U_D[p] vanish. The source is generally nonzero and is retained. The smooth-parameter differentiation can be justified directly by pulling back the exterior variational form in Appendix F with a compactly supported extension of the rotation, then applying the fixed invertible operator and a Neumann-series perturbation; no actual pair path with fixed data is assumed.

At a hypothetical original pair, U_1[p]-U_2[p]=0 only on the unbounded common exterior. There the exact identity gives

 w_1-w_2=-(U_1[q_v]-U_2[q_v]).

Thus the unknown new incident direction is exactly balanced by the unknown difference of the physical shape responses. Rotating BOTH geometry and incident direction does preserve pair equality, but differentiating that valid covariance family cancels the two unknown terms instead of proving either zero. It does not yield incident-direction equality with fixed obstacles. Rotations fixing d have v=0 and provide no missing incident direction.

First unsupported line in this possible repair: setting w_1-w_2=0 solely because the original fields agree. Their full inner Dirichlet shape data live on different walls, and equality of exterior original fields does not grant equal outgoing solutions for those new data. This is not a constructed physical counterpair or a statement that every geometric continuation is impossible.


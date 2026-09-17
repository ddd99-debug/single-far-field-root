# Complete common-ball test for an arbitrary physical same-plane pair

Fix the ORIGINAL k>0,d in S2 and coefficient-one incident plane p_d=exp(ik d dot x). Every obstacle below is a bounded open one-sided C-infinity subset of R3 with connected exterior, with arbitrary permitted components (the empty obstacle is also allowed). Use Phi_k(x)=exp(ik|x|)/(4pi|x|) and far-field normalization s(x)=exp(ik|x|)F(hat x)/|x|+O(|x|^-2). Write U_D(x;alpha) for the physical total field for the coefficient-one plane of direction alpha. Define G_D(x,z)=Phi_k(x-z)+H_D(x,z), the full outgoing Dirichlet Green function, and beta_D(z)=ik+4pi H_D(z,z). These auxiliary directions define the operator and are NOT additional data assumed in the original problem.

(A) For fixed D and a center z separated from its closure, the ACTUAL obstacle D_epsilon=D union B_epsilon(z) is admissible for all sufficiently small epsilon>0. Its original-plane far field obeys

 F_(D_epsilon)(hat x;d)=F_D(hat x;d)-epsilon P_D(hat x,z)+epsilon^2 beta_D(z)P_D(hat x,z)+O(epsilon^3),
 P_D(hat x,z)=U_D(z;d)U_D(z;-hat x).

The remainder is in the complete C(S2) norm (and any fixed angular C^m norm), locally uniformly for z in compact subsets of the exterior. This is an actual finite-radius, all-mode, full-background expansion; neither factor is replaced by its free-space value.

(B) Suppose D1,D2 are DISTINCT original-admissible obstacles whose original full complex far fields agree. Let Omega be their unbounded common exterior, U their common original total field there, and V ANY nonempty open ball with compact closure outside a ball containing both obstacles. Then

 C_z(hat x)=U(z)[U_D1(z;-hat x)-U_D2(z;-hat x)]

is nonzero in L2(S2) for an OPEN DENSE set of centers z in V. For every such fixed z and every sufficiently small positive epsilon,

 ||F_(D1 union B_epsilon(z))-F_(D2 union B_epsilon(z))||_L2 >= (epsilon/2)||C_z||_L2 >0.

Both augmented obstacles remain distinct and admissible and use exactly the original plane. Thus any hypothetical distinct original pair is separated by a generic common small ball in EVERY remote probe region. No distinct original pair is asserted to exist.

(C) For every center z as above, the first-order contrast at EXACT backscatter hat x=-d vanishes automatically. Its next term is

 F_(D1 union B_epsilon(z))(-d;d)-F_(D2 union B_epsilon(z))(-d;d)
 =4pi epsilon^2 U(z)^2[H_D1(z,z)-H_D2(z,z)]+O(epsilon^3).

No nonvanishing of this diagonal coefficient at every center is asserted. In particular a first-order backscatter check is insufficient for the complete contrast in(B). If, in addition to original equality, the augmented full far fields agree along radii epsilon_n(z)->0 for EVERY z in a nonempty remote open ball, then D1=D2. This extra perturbation-data hypothesis is NOT a consequence assumed from the original measurement.

Scope: these results test physical transport of an ambiguity through common additions, with both old walls and all interactions retained. They do NOT prove original full uniqueness, construct an original counterpair, or derive extra measurements from a single column. No boundary, component, convexity, nesting or symmetry restriction on the original D1,D2 is used.

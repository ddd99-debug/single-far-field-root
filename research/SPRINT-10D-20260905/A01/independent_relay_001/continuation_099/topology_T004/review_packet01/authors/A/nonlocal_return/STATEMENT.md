# Frozen candidate scope: a nonlocal real averaging mechanism cannot return to a physical wall

Author-side complete scoped argument, not independently reviewed or verified. Original CB and SC remain UNRESOLVED. Terminal verdict for this lane: CHECKPOINT.

Fix any k>0,d in S2 and the literal coefficient-one p(x)=exp(ik d.x). Let D be any nonempty bounded C-infinity one-sided smooth material with connected exterior. Let U_D=p+s_D be its actual whole-wall sound-soft field, with only s_D outgoing and

    s_D(r theta)=exp(ikr) f_D(theta)/(4pi r)+O(r^-2).

Choose a unit e perpendicular to d. For every real a!=0, let f_± be the actual far fields for D±a e under the SAME incident p and put g_a=(f_++f_-)/2. This uses fixed positive REAL weights, not adjustable complex sources. Then:

1. g_a(theta)=cos(ka theta.e) f_D(theta). No material E in the above sound-soft class has far field g_a, regardless of the topology or size of E. In particular no complete smooth zero wall with a connected exterior can realize the averaged total field in a common physical exterior. This excludes one proposed response-averaging/real-wall-return mechanism; it is not uniqueness for two arbitrary actual materials.

2. Put gamma=k/(16pi^2), J_e=integral_(S2)(theta.e)^2 |f_D(theta)|^2 dtheta>0, and

       Q_a=gamma integral sin^2(ka theta.e)|f_D(theta)|^2 dtheta>0.

   For any actual material response f_E, let delta=||f_E-g_a||_C0(S2), A_a=1+2gamma sqrt(4pi)||g_a||_L2 and B=4pi gamma. Then

       delta >= 2 Q_a/[ A_a+sqrt(A_a^2+4 B Q_a) ].        (A-N1)

   If0<k|a|<=pi/2, then

       (4gamma/pi^2)(ka)^2 J_e <= Q_a <= gamma(ka)^2 J_e.

   Thus physical repair in the full far-field C0 norm cannot be o(a^2), while the two underlying actual translations each cost at most|a| in integrated maximum normal speed. These are exact source-dependent bounds, not numerical estimates of a missing inverse.

3. If additionally D is a positive smooth axisymmetric radial body about d, the source-specific outgoing direction w=partial_e^2 U_D cannot have boundary trace -h partial_nu U_D for ANY real smooth h. It passes outgoing continuation on the entire actual exterior but fails real divisibility. Consequently no twice smoothly differentiable real normal-graph family through D can have far-field expansion

       f_(D_a)=f_D-(k^2 a^2/2)(theta.e)^2 f_D+o(a^2)

   in C0(S2). The finite result1 already rules out exact equality at nonzero a for any family, even without differentiability.

No nonauthor or verifier is requested by this bounded author. No candidate original CB/SC proof has been assembled. The exact scope, complete proof, first unsupported continuation and source provenance are in PROOF.md and DEPENDENCY_SCOPE.md.

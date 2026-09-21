# Actual second-order full-wall correction by balanced positive common radii

Fix the original k>0,d in S² FIRST and the coefficient-one plane p=exp(ik x·d). Let A,B,C0 be bounded smooth one-sided sound-soft obstacles, with closure(A) compactly inside B, connected shell B\closure(A), closure(C0) disjoint closure(B), and all required original exteriors connected. C0 may be empty and may otherwise have multiple components. Assume A,B,C0 are each invariant under the half-turn R about a line parallel to d; translate coordinates on that line so R fixes the d-axis. This coordinate choice leaves the coefficient-one original plane as the physical incidence, including its actual constant coordinate phase if an origin shift is used; alternatively choose the line through0 from the start. For the theorem take the line through0, avoiding any phase renormalization.

Let D=A union C0, u=U_D be the ACTUAL original-plane response, Gamma=boundary B, T=u|Gamma, and N=||T||_L2(Gamma)>0. Put F=||T||²/2. B is a target for u, not a zero boundary imposed on it. The actual outgoing Green function G_D includes ALL A/C0 wall reactions. Define

 V(y)=int_Gamma G_D(y,x) conjugate(T(x))dS_x.

This is the actual adjoint layer for F, not a new physical incidence. Its full backward amplitude is V^infinity(−d)=N²/(4pi)>0.

There exists a fixed unit omega sufficiently close to but different from−d, with omega!=R omega, and an unbounded sequence of FINITE distances t_n, explicitly chosen by

 k(1+d·omega)t_n+arg V^infinity(omega)=pi/2+2pi n,

such that the following holds for all sufficiently large n and every0<b<b0, where b0>0 can be chosen independent of those large n. Add to the COMMON C0 two positive balls centered at p=t_n omega and Rp, with radii b+a and b−a. For |a|<=b/4 they are strictly separated from each other and every old wall; all obstacles and exteriors remain original-admissible. Let T_b(a) be the COMPLETE actual trace on Gamma of U_(D union B_(b+a)(p) union B_(b−a)(Rp)), and F_b(a)=||T_b(a)||²/2.

Then F_b is even, F_b'(0)=0, and the full second derivative is negative:

 c1/t_n <= kappa_b:=−F_b''(0) <= C1/t_n,
 sup_(|a|<=b/4)|F_b''''(a)| <= C4/t_n,                     (1)

for positive constants depending on the fixed actual background, target and chosen omega. They include the complete positive squared first-response norm and the actual second-response term. They do not discard any old-wall interaction or the imaginary diagonal self-radiation term.

After reducing b0 if necessary, the definite legal imbalance a=+b/4 or−b/4 gives

 F_b(a) <= F_b(0)−kappa_b b²/64,
 ||T_b(a)|| <= [1−kappa_b b²/(32||T_b(0)||²)]^(1/2)
                            ||T_b(0)|| < ||T_b(0)||.       (2)

Both radii stay in[3b/4,5b/4], their sum is exactly2b, the target geometry and its ACTUAL E,N(E),Q are fixed, and every old A/C0 component remains. This is a genuine second-order full complex wall-norm correction when the balanced first-order direction is orthogonal to the actual residual. It is not full stationarity under all shape directions, nonnegative-Hessian classification, a mass-preserving step, or an exact zero wall. Only scattered parts are outgoing.

The cost and limitation are quantitative. The sum of the two absolute radius changes is b/2; the full gain lies between positive constant multiples of b²/t_n. The actual new field differs from u in every fixed smooth shell-collar norm by O(b/t_n), uniformly in |a|<=b/4. Hence for the fixed nonzero baseline T and sufficiently small b/t_n,

 ||T_b(a)||>=N/2>0.                                      (3)

Increasing remoteness makes gain per radius displacement O(b/t_n), rather than producing a uniform contraction. No summability/infinite endpoint or uniform constants for successively changing backgrounds are asserted. In the near-annular half-turn setting of the supplied A-D proof, its stronger complete-cluster phase margin also continues to exclude an endpoint for this controlled small additional response.

Original full-class uniqueness/counterpair alternative UNRESOLVED. This theorem is the executed second-order repair and finite-gain test, not a new original completion or a relabeling of the old first-order insertion lemma.

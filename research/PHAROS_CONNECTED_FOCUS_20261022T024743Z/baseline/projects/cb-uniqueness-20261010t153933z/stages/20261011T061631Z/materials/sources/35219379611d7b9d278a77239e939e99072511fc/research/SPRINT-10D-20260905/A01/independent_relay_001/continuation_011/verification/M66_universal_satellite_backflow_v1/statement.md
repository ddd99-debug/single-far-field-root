# Normalized candidate: universal satellite-induced physical backflow

Fix the original k>0 and d in S^2, with coefficient-one incident p_d(x)=exp(ikx·d). Let D be any nonempty bounded open C-infinity one-sided sound-soft obstacle with connected exterior G_D. No connectivity of D or its boundary, geometric shape restriction or interior spectral exclusion is assumed.

Let U_D=p_d+u_D^s be the exact outgoing physical solution and J_D=Im(conj(U_D)grad U_D).

1. The set {x in G_D:(I-d tensor d)J_D(x)!=0} is open dense in G_D.
2. In every nonempty exterior open set one can choose a center x0 such that adding any sufficiently small disjoint ball B_epsilon(x0) creates an exact physical total field with
   J_(D union B_epsilon(x0))(x0+epsilon r*omega*)·d <= -c*
   for fixed r*>1, omega* in S^2 and c*>0 independent of epsilon. The obstacle remains admissible. Its full complex far-field change satisfies, for every fixed m,
   f_(D union B_epsilon(x0))-f_D
   =-4pi epsilon U_D(x0)G_D^infinity(.,x0)+O_(C^m(S^2))(epsilon^2),
   where G_D is the outgoing Dirichlet Green function and G_D^infinity(.,x0)!=0. Consequently the data change is nonzero and has L^2 norm bounded above and below by positive constants times epsilon.
3. There is a sequence D_n, each obtained by adding one disjoint ball to D, with closure(D_n)→closure(D) in Hausdorff distance and f_(D_n)→f_D in every C^m(S^2), such that every D_n has backward longitudinal physical current on a nonempty exterior open set and f_(D_n)!=f_D.

Far fields are expressed by u^s(r theta)=e^(ikr)f(theta)/r+O(r^-2); any other common fixed nonzero prefactor preserves all equality/convergence assertions.

These are scoped analytic author claims, with the complete general-background Green construction and exact operator estimates in PROOF.md. No pending earlier verification is a premise. The result does not establish a topology-preserving C-infinity boundary perturbation theorem, a uniform bound over backgrounds/centers, an equal-data pair, or original alternative A. Original A and B remain unresolved.

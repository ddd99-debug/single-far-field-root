# C087 A1 selected complete scoped statement

Fix the original k>0 and d in S² and the incident field p=exp(ikd·x) with coefficient exactly one. An admissible obstacle is a nonempty bounded open subset of R³ with complete one-sided C-infinity boundary and connected exterior; the obstacle and its boundary need not be connected. U_D=p+s_D denotes its physical complete Dirichlet solution, only s_D is outgoing, q_D=partial_nu U_D with normal from material into fluid, and s_D(r theta)=exp(ikr) f_D(theta)/r+O(r^-2).

1. For any hypothetical unchanged admissible original same-data pair, let W_j be U_j zero-extended through its own solid, and T(v)=2 Re(grad v tensor grad conjugate(v))-(|grad v|²-k²|v|²)I. Then S=T(W2)-T(W1) has compact support and
   div S=|q2|²nu2 dS_Gamma2-|q1|²nu1 dS_Gamma1.
   Thus every smooth vector multiplier X satisfies
   integral_Gamma2 |q2|²X·nu2-integral_Gamma1 |q1|²X·nu1=-integral S:DX.
   Complete pressure vectors and torques are equal. Also
   integral_Gamma2 (x·nu2)|q2|²-integral_Gamma1 (x·nu1)|q1|²
   =-2k² integral_R³(|W2|²-|W1|²).
   Every original material wall and each hidden common-fluid field is retained.

2. For every nonempty actual admissible obstacle,
   P_D:=integral_Gamma |q_D|²nu=2k² integral_S²(theta-d)|f_D(theta)|²,
   so d·P_D<0.

3. There is an actual admissible two-ball obstacle at these same fixed k,d,p for which one entire material component has d·integral_component |q|²nu>0, while the complete pressure has the strict negative sign in item 2. More precisely, for a background ball D0=B_R(0), fixed z outside its closure and the full actual field of D0 union B_a(z),
   integral_partial B_a(z) |q_a|²nu=4pi a grad|U_D0(z)|²+O(a²).
   The remainder is bounded in norm by C a² for fixed k,R,z and sufficiently small a; it includes the complete background reaction. Choose R=1/k, a downstream nonzero-q point y, then z=y+t nu(y) for sufficiently small fixed t, and then a sufficiently small legal a. This gives the opposite component sign. The new two-ball obstacle is provably not a same-data replacement for D0.

4. The actual balls B_R(t d), with R fixed and t varying, have the same complete pressure vector and torque, but different t give different full complex far fields. Their exact far fields satisfy f_t(theta)=exp(ikt(1-theta·d))f_0(theta).

These are AUTHOR_RESEARCH scoped statements. Items 3 and 4 are actual unmatched physical diagnostics, not alternative B. The original unrestricted uniqueness/counterpair problem remains UNRESOLVED. No claim of pair-specific coercivity, equality-preserving repair, or sourcewise zero follows.


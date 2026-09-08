# M39: actual second-order far-field agreement criterion


Normalize k=1, d=e_z. Use the first two positive j_1 zeros a<b,
U_0=j_1(r)Psi with Psi=theta_x+i theta_y, and the canonical complete
first-order plane-direction field W_p and real velocities f_a,f_b from
the full supplied first-order construction. Thus

    W_p=exp(iz)+V, V outgoing,
    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R).

For Q_R=f_R partial_r W_p, define the actual central coefficients
q_R,l, tau_l and C_l exactly as in the complete paired-block theorem:
write the m=1 part as Psi M_R(t), expand M_R=sum m_R,l P_l', set
q_R,l=Im m_R,l, tau_l=h_l(b)/h_l(a), and

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.           (1)

The following are equivalent:

(i) The actual sequence C_l is rapidly decreasing in every polynomially
weighted sequence norm.

(ii) There exist real C-infinity functions g_a,g_b such that the genuine
obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R(theta)
                                      +epsilon^2 g_R(theta)}, R=a,b, (2)

with the same genuine incident field

    v_epsilon=(1-epsilon)U_0+epsilon exp(iz),             (3)

have scattered far-field difference O(epsilon^3) in C^m(S^2) for every
fixed m as real epsilon tends to zero. For sufficiently small real
epsilon both are admissible smooth balls deformed by radial graphs,
and D_a(epsilon) is strictly contained in D_b(epsilon).

(iii) There exist real C^2 paths of C-infinity radial graphs with first
coefficients f_a,f_b and some real smooth second coefficients g_a,g_b
whose scattered far-field difference is
o(epsilon^2) in the smooth far-field topology under (3). Here C^2 is
understood in each fixed spatial C^m norm, so that the complete shape
derivatives and boundary traces exist.

The implications do not assert (i), (ii), or (iii) unconditionally.
They assert equivalence for the explicitly specified first derivative.
The incident plane has coefficient epsilon here. There is no equality
of exact data at nonzero epsilon, and no extension to epsilon=1.


Full M36 formal range and its entire carrying proof accompany this submission. They are mathematical dependencies, not prior verdicts. Original Goal UNRESOLVED.

Explicitly, the paths in (iii) are based at the spheres r=a,b and have radial expansions R+epsilon f_R+epsilon^2 g_R+o(epsilon^2) in each fixed C^m norm. The g_R in (iii) are independently existential, not fixed by another condition.

# Complete compensated response of one actual sound-soft wall

This is a proposed scoped nonlinear response statement. It does not assert an equal-data pair, a matching inverse, a near-root, new uniqueness coverage, or CB/SC completion.

Fix k>0, d in S2, and the coefficient-one incident p(x)=exp(ik d.x). Let D be a nonempty bounded one-sided C-infinity material in R3 such that D, its ENTIRE boundary Gamma=partial D, and its WHOLE own exterior G=R3\closure(D) are EACH connected. Let U_D=p+s_D be its actual sound-soft total field, with only s_D outgoing. Write q=partial_nu U_D, where nu points from material into fluid, H=div_Gamma nu, and Lambda_D for the COMPLETE outgoing exterior Dirichlet-to-normal operator. Let E_D be the complete outgoing Dirichlet solution operator. Far fields use

    E_D[z](r theta)=exp(ikr) T_D[z](theta)/(4pi r)+O(r^-2).

For sigma>0 put K_sigma={zeta in C3:zeta.zeta=1, |Im zeta|<=sigma}, and use the supremum norm Y_sigma on this compact set for the holomorphic extension of a far field. No boundary analyticity is assumed.

There are a relatively compact nonzero-q wall patch, real a in C_c-infinity of that patch, and a real smooth phi with |grad_Gamma phi|>0 on its support, such that

    J=Im(bar(q) grad_Gamma q), e=grad phi/|grad phi|,
    r=div_Gamma[a^2 |grad phi|^-1 (I-e tensor e)J]

is not identically zero. Division by q below occurs only on this supported patch; all other normal zeros remain. Define real profiles

    h_N=a cos(N phi),
    g_N=H h_N^2+2h_N Re(Lambda_D(q h_N)/q),
    W_N=-E_D[q h_N].

For each positive integer N, m_N=||W_N^infinity||_Ysigma is positive and satisfies m_N=O(N^-L) for every fixed L, with no monotonicity assertion. Set

    t_N=sqrt(N m_N), epsilon_N=t_N^2/N=m_N,
    rho_N=t_N h_N+(t_N^2/2)g_N.

For all sufficiently large N the SINGLE real normal graph x -> x+rho_N(x)nu(x) bounds a lawful material D_N, related to D by a smooth ambient diffeomorphism equal to the identity outside a fixed collar. Its topology and all three connectedness conditions are preserved. Moreover rho_N tends to zero in every fixed C^m seminorm. Its ACTUAL same-p scattered far field satisfies

    (F_D_N-F_D)/epsilon_N -> G_D=(i/4)T_D[r/bar(q)] !=0

in Y_sigma. In particular every angular mode is included. Epsilon normalizes the response increment; it never changes the incident coefficient.

The limiting G_D is not in the EXACT single-wall real first-derivative image

    { -T_D[q h]: h in C-infinity(Gamma;R) }.

No assertion about the closure of this image or a bounded inverse is made.

There is also a complete fixed-observation version. Let A and B each satisfy these material, whole-boundary and whole-exterior hypotheses, and let closure(A) be strictly inside B, with positive gap and connected shell. Apply the construction to D=A while keeping the entire B fixed. Use the observation norm X defined in the proof, containing Y_sigma and a small complex neighborhood of a fixed real collar of the ENTIRE B wall. Define m_N, t_N and epsilon_N with THIS X norm of W_N. Then the same actual graph construction satisfies

    (U_A_N-U_A)/epsilon_N -> V=(i/4)E_A[r/bar(q_A)]

in X, hence its complete B value and same-oriented normal traces converge in every fixed C^m norm. The limiting Cauchy pair is nonzero. The original positive separation, the two materials' topology and all CB conditions remain. SC is preserved if present at the base.

Thus the actual fixed-B mismatch has an expansion by that specific generated Cauchy pair. The target mismatch is not shown to be its negative or in a controllable cone. This fixed-B assertion does not extend to the same-scale joint moving-wall residual: that residual contains h_B(q_B+Lambda_B f), with f=U_A|B, already at first order. No cumulative matching iteration, protected matched range, or distinct equal-data endpoint is asserted.

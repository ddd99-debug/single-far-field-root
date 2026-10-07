# Actual nonzero-parameter finite compatibility correction

AUTHOR DERIVATION after req2 submission. This is not covered by req2 unless included in a later exact request. It uses the complete source-domain and explicit-control statements in S2/P2, whose fresh verification is pending as this draft is written. The correction below concerns ACTUAL fields at each small real parameter, not a formal jet or a new two-wall existence assertion.

Fix the exact compatible base u,chi and the actual conformal trial walls Phi_t,Q_t. Work on ONE fixed ellipse E_H with H>log(b/a) and strict margins, choosing a common small parameter disk as in the source theorem. For each t let R_t(q) denote the actual outgoing inner-obstacle total field with entire incidence q, restricted to the outer trial wall and expressed in its radial mu coordinate. The forward problem is linear in q; its source estimates prove that this trace map is holomorphic in t with values holomorphic in E_H for each member of the finite-dimensional space span{q0,p,Q1,Q2}. These are axisymmetric incidences throughout.

Let F_t^0=R_t((1-t)q0+t p), and F_t^j=R_t(Q_j), j=1,2. Write
G_t^j=Im(B^# exp(-i chi)F_t^j)/gamma
on the real interval, and use coefficient conjugation for the holomorphic extension in mu. These are real analytic in real t; their holomorphic t extensions use conjugation of the coefficients of their Taylor expansions, equivalently conjugate(F_(conjugate(t))(conjugate(mu))). They do not apply the nonholomorphic operation t->conjugate(t) to an arbitrary fixed holomorphic function and call it holomorphic. By the full first-field identity, G_t^0=O(t^2) in the fixed ellipse.

For a real analytic scalar forcing G on that ellipse, define C(G)=(A h-G)_(1,2), where h is the unique bounded candidate from all rows>=3. The source and base-inverse estimates show C is a continuous real-linear map from this ellipse space to R2. It extends complex-linearly to its complexification. No varying-wall inverse is used in defining C.

The explicit controls give C(G_0^1)=-e1 and C(G_0^2)=-e2. Therefore the real analytic matrix
M(t)=(1-t)[C(G_t^1),C(G_t^2)]
satisfies M(0)=-I and is invertible for all sufficiently small real t, with a holomorphic inverse on a common smaller complex disk. The vector
b(t)=C(G_t^0)/t^2
has a removable singularity at0 and is analytic there. Define the REAL analytic functions d(t)=-M(t)^(-1)b(t). Now set
q_t=(1-t)q0+t p+t^2(1-t)[d_1(t)Q1+d_2(t)Q2].                  (F)
Its ACTUAL mismatch is F_t=F_t^0+t^2(1-t)sum_j d_j(t)F_t^j by linearity of the actual forward problem. Hence its full scalar forcing satisfies
C(G_t)=C(G_t^0)+t^2 M(t)d(t)=0
IDENTICALLY for every sufficiently small real t. Both compatibility coordinates vanish exactly at nonzero parameters. Its projected high-mode candidate h_t remains O(t^2) in every fixed smaller admissible exponential coefficient weight. In particular the complete base equation is
A h_t=G_t-(G_t)_0 P0,
where (G_t)_0 is the ACTUAL remaining constant coefficient. It has not been assumed zero. The true outer trace F_t has not been assumed zero either, and h_t is a correction candidate, not an already implemented pair of zero walls.

The incident field (F) is globally entire in x for every parameter where it is defined, has q'_0=p-q0, and thus the actual inner solution has the exact full W. Its outgoing part remains nonzero near0. To retain an endpoint-preserving incidence on the full interval without assuming a global analytic continuation of d, choose a fixed smooth real cutoff equal1 on a smaller local interval and supported within the domain of d. Extend cutoff*d by zero and use it in (F) on [0,1]. This preserves the local exact compatibility correction and gives q_1=p with coefficient exactly one. It asserts no walls outside the local parameter neighborhood and no analytic continuation of d to1.

This is a concrete finite part of a Lyapunov-Schmidt correction for the actual physical residual, supported by the new actual-source domain. It does not supply the infinite deformed-wall inverse, impose the second whole zero wall, or finish the original Goal. The remaining physical arrow is unchanged.

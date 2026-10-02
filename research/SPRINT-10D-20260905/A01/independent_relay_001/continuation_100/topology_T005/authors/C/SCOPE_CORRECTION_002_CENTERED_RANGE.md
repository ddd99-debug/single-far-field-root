# Exact centered range and the limited meaning of drift

This adds the lead's subsequently supplied algebraic range refinement to TRANSLATION_GAUGE_CHECK.md without rewriting that earlier note.

Let m be a continuous real centering differential on the complete joint control space, with m(v_translation)=1. Every h has the exact decomposition `h=h_center+m(h)v_translation`, where m(h_center)=0. At a fixed-plane root, J(v_translation)=0. Therefore `ran J=ran(J restricted to ker m)` exactly, as sets, without a Fredholm, closed-range or finite-cokernel assertion. Before the endpoint, their difference is contained in the single span of the actual small vector J(v_translation). This improves the generic instruction to analyze the range; it does not establish an inverse or characterize that common range.

For a dual functional psi annihilating the centered range, J*psi is a scalar multiple rho*m. Evaluating on v_translation gives rho=(psi,Jv_translation)_R. Under the lead's sign convention `Jv_translation=(1-t)MR`, rho=(1-t)(psi,MR)_R and hence rho=0 at the endpoint. Thus the endpoint centered annihilator is the original annihilator. No extra adjoint condition is created simply by centering.

The earlier discussion of large source-center parameters did not prove an exit. In fact for the **affine** incident, real shifts preserve a uniform bound for the finite regular q0 on every fixed complex ball, and q0(x+z e3)=O(1/|z|) there. The larger-ball X_L coefficient estimate yields uniform boundedness/decay in X_L. Multiplying by 1-t proves convergence to p after arbitrary real recentering, even if z diverges. Thus source-center drift by itself is not an affine input obstruction and is not adopted as one.

This does not give compact centered geometry, bounds on derivatives of z(t), an all-mode inverse or an endpoint pair. C's smoothed-plane alternative has a different behavior under unbounded recentering, proved separately, and must not be conflated with this affine identity.

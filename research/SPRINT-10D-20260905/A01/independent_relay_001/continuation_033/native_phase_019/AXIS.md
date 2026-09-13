# Actual kernel at the complex-axis endpoint

AUTHOR TEST after req2; not part of either verifier request. This tests the specific axis difficulty in the proposed exact-width inverse. It is neither an actual exterior singularity claim nor an arbitrary-load countermodel.

Assume the common Phi is holomorphic and univalent on a fixed annulus containing Q^2 and1 with margins; Q is positive real. Fix the physical outer north pole at Z=Phi(1),rho=0. For the inner meridian source put w=Q exp(i psi), wstar=Q exp(-i psi)=Q^2/w. The exact squared three-dimensional distance is then independent of the source azimuth and equals
D(w)=[Phi(1)-Phi(w)][Phi(1)-Phi(Q^2/w)].
At the complex endpoint w=1 set Lambda=Phi'(1)[Phi(1)-Phi(Q^2)]. Univalence and Phi'!=0 give Lambda!=0. Taylor expansion gives
D(w)=Lambda(1-w)(1+O(1-w)).
The branch is inherited from the actual outgoing Green function by the continuation in KERNEL. Thus its local expansion is
G=1/[4pi sqrt(Lambda)](1-w)^(-1/2)+i/(4pi)+O((1-w)^(1/2)).
This is a complex source-coordinate branch point at the boundary of the continuation strip, not a singularity of the actual field at a real exterior axis point. The half-order type is unchanged under the actual near-linear Phi; its leading coefficient cannot disappear merely from a small meridian deformation.

For the inner radial normal derivative, differentiate in Q at fixed psi, so w_Q=w/Q and (wstar)_Q=wstar/Q. Then D_Q=-Lambda/Q+O(1-w). Consequently
partial_Q G=1/[8pi Q sqrt(Lambda)](1-w)^(-3/2)+O((1-w)^(-1/2)).
The leading coefficient of the actual source unit-normal derivative divides this by sqrt(Phi'(1)Phi'(Q^2)), a nonzero factor on the near-sphere branch. The source area in the axisymmetric integral is 2pi Y Q sqrt(Phi'(w)Phi'(wstar))dpsi, with Y=[Phi(w)-Phi(wstar)]/(2i). Its endpoint Y is nonzero. Thus the area factor does not erase the half-order branch at this complex endpoint; it does supply the exact normal/measure factors that any weighted trace estimate must keep.

For an outer angle near0 the two endpoint divisors separate into w=exp(i theta) and w=exp(-i theta), and coalesce at the pole. A uniform operator estimate must treat this two-variable coalescence. The calculation above shows a stable, explicit local type; it does not prove that integrating it yields a bounded invertible Q^(-N) operator on a particular Jacobi/Sobolev space. At the spherical base that bounded operator is known from the exact Legendre diagonalization despite this kernel branch. Thus this test gives no failure of the actual family and no permission to discard the axis.

This is a useful next local input for the factorization proposed in NEXT_TEST. A proof would have to combine it with the off-axis endpoint terms, their actual densities, the normal Bezout elimination and the finite entire controls. Those steps remain unproved here.

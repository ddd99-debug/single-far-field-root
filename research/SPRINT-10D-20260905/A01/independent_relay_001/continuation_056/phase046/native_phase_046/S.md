# Exact geometry test of the executed nonlinear trial

This is a standalone scope-limited candidate. Let P_n be the Legendre polynomial with P_n(1)=1, N=64, and let the 65 rational numbers h_0,...,h_64 be the exact decimal strings in the complete coefficient table in P.md, extracted unchanged from the actual saved nonlinear trial. Put
T=(-15+sqrt(160 pi^2-375))/4, a=-pi+sqrt(pi^2+T), b=a+2pi,
rho(mu)=a+sum_{n=0}^{64}h_n P_n(mu).

(A) The real radial surface {rho(omega_3)omega:omega in S^2} bounds a nonempty bounded real analytic, one-sided sound-soft-admissible geometric obstacle with connected exterior. This assertion concerns geometry only; no zero trace is asserted. In fact sum|h_n|<10^-22 and 0.7<a<0.71.

(B) The holomorphic radial meridian parametrization
Gamma(lambda)=rho((lambda+lambda^-1)/2)((lambda-lambda^-1)/(2i),(lambda+lambda^-1)/2)
and its scalar complex-coordinate version Psi(lambda)=Gamma_2(lambda)+i Gamma_1(lambda)=lambda rho((lambda+lambda^-1)/2) are NOT injective on 1/4<|lambda|<4. They have two distinct reciprocal parameters in that annulus which map respectively to (0,0) and0. Consequently this SAME radial parametrization cannot be a univalent holomorphic meridian map on the larger symmetric annulus a/b<|lambda|<b/a, since b/a>9. On |lambda|=4, max|rho((lambda+lambda^-1)/2)|>1.

(C) The inference from this trial's real radial smallness and numerical projected convergence to an injective extension of THIS parametrization to that annulus is therefore false. This does not exclude another parametrization, an exact corrected wall, a physical solution near the trial, any earlier accepted local family, or an original same-plane counterpair. It asserts no actual-source singularity and no bound on the full PDE residual. The floating/high-precision Newton computations are provenance, not premises for the polynomial theorem: its input is the complete exact rational coefficient list supplied here.

The original inverse-scattering Goal remains unresolved. No original theorem, physical pair, infinite-tail convergence or formalization is claimed.

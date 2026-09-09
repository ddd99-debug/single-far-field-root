# Scoped exact results from the ATD portability check

Author-side candidate, 2026-09-09; no fresh native verification has been run here. The original fixed-plane-wave uniqueness problem remains unresolved.

Fix k>0. Let C={x1,x2,x3>0}, with faces S1={x3=0}, S2={x2=0}, S3={x1=0} restricted to its closure, and use the outward cone normals -e3,-e2,-e1. Let rho in C^3 satisfy Re rho_j<0 and rho dot rho=-k^2, where the dot product is bilinear. Put v=exp(rho dot x), P=b dot x and let a,eta be constants. All face integrals below are over the full faces.

1. The exact completed integral

       F=eta*a integral_S1 v
         +sum_j integral_Sj P*partial_nu(v)
         -sum_j=2,3 integral_Sj partial_nu(P)*v

   equals

       (eta*a-b3)/(rho1*rho2)
       -k^2*[b1/(rho1^2*rho2*rho3)
             +b2/(rho1*rho2^2*rho3)
             +b3/(rho1*rho2*rho3^2)].

   For admissible CGO rho=tau*d+i*sqrt(tau^2+k^2)*d_perp, the tau^-2 coefficient is therefore proportional only to eta*a-b3. All tangential linear contributions are of order tau^-4. This identity also has a coordinate-free Green version for every decaying trihedral cone with the same anchored plane.

2. Choose eta=a=1 and the entire local Helmholtz field

       f(x)=cos(k*x3)+sin(k*x3)/k+sin(k*x1)/k.

   Then P=x1+x3. Choose the paper's cone angle phi0=pi/2 and its allowed directions

       d=-(1,1,1)/sqrt(3),   d_perp=(1,-1,0)/sqrt(2).

   The coefficient of tau^-2 in F is zero, whereas the exact spherical-coefficient quantity printed as (6.41) in arXiv:2604.12835v1 is sqrt(3)/(k*sqrt(2*pi))>0. Thus that local coefficient-extraction implication is not a consequence of the Helmholtz equation, the specified geometry, or the exact integral (6.37). No physical obstacle realization of this local field is claimed.

3. With all normals outward from P_h=C intersect B_h, the precise Green identity for an analytic Helmholtz field f=P_N+delta is equation (G) in PROOF.md. The expression printed as Appendix B, (B.2), differs from it by the anchored-face term stated there. For the exact local Dirichlet data u'=u=sin(k*x3)/k, P_N=x3, the printed left side minus printed right side is exactly

       -2 integral_(S1 intersect B_h) exp(rho dot x) dS.

   Its tau^2-scaled limit for the directions above is -12/5, so the printed local identity fails under that explicit normal convention. Correcting the same left side requires retaining the actual normal trace. Alternatively, the changed trace-based left side in equation (D) of PROOF.md has an exact anchored Dirichlet trace error and no anchored normal load. Its full-cone expression is -k^2*integral_C P_N*v minus integral_S1 P_N*partial_nu(v). This is only a local algebraic repair, not a quantitative or global theorem.

4. If an analytic Helmholtz field U vanishes on a C^3 graph x3=h(x1,x2), with h(0)=0 and grad h(0)=0, and q=U3(0), then for i,j<=2

       Uij(0)=-q*hij(0),      U33(0)=q*Delta h(0).

   The exact flattened operator is (H) in PROOF.md. A spherical Bessel example verifies nonzero curvature terms. Hence neither Euclidean odd reflection nor tangent-plane Dirichlet coefficient relations transfer unchanged to a curved surface. The precise tangent-face Laplace moment of the quadratic correction is given in (M).

These are finite local identities and portability diagnostics, not a claim that the paper's physical main theorem is false. They do not exclude a different corrected ATD argument, do not realize an equal-data physical pair, and do not resolve the original unrestricted obstacle problem.

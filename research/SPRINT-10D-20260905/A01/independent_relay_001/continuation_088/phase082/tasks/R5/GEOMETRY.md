# Prescribed finite real geometry

In dimensionless y coordinates (original k,d transformation in ERROR_BOUND.md), n=(x,y,z) in S2 and p=exp(i y3). Set

r1(n)=5+0.6(3z^2-1)/2+0.4 x(x^2-3y^2)+0.25xz,
r2(n)=r1(n)+pi.

D_j={t n:0<=t<r_j(n)}. These are complete real-analytic, one-sided, bounded star-shaped obstacles with connected exteriors. They are strictly nested, with radial separation exactly pi; no diagonal coalescence or small containing ball is used. Lower bounds are r1>=31/8 and r2>=31/8+pi. Upper r1<=49/8, and the spherical-gradient bound is L=13/4. Both walls are genuinely nonspherical and have no axial rotational symmetry because of the incompatible cubic and xz terms. They share no boundary patch. This selected geometry is not excluded by applying a sphere theorem or C033 shared-patch rigidity. No claim is made that its shell spectrum is resonant or has the multiplicity necessary for a same-data pair.

The initial controlled real correction proposal was to vary the second graph by a0+a2 P2(z)+a3 Re(x+iy)^3 while keeping sum|a_j|<=pi-1.5, hence retaining a positive gap>=1.5. Every trial would need a new whole exterior solve. The MATLAB run never started because its existing license failed. The replacement pure-stdlib diagnostic evaluates ONLY the finite baseline. It must stop before optimization if its rigorous complete-boundary error bound swamps the far-field signal. No numerical field is continued through material.

The outgoing point-source functions are used only as an approximate linear PDE solver at these fixed real legal geometries. They are not a proposed finite source representation of an exact physical endpoint.

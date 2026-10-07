# B2 substantive progress — same shell, full response

## Independent cylinder reconstruction

No error found in B1's exact two-cylinder proof after checking its own-fluid access, all positive/negative frequencies and Bessel phase bound. The common bore connects along the axis; only U2 is used in 1<rho<3/2. The finite endpoint coefficients have an exponential factor exp(-kappa_n h), giving absolute summability on the imaginary axis. Cesaro averaging extracts each distinct signed frequency without a finite-mode approximation. The phase integral has the correct sign and gives the required separation pi/8 > 3/16. This is author reconstruction, not final acceptance.

## Actual finite transverse response attempt

For a real map Psi(x_perp,z)=(F(x_perp,z),z), identity near Sigma, p composed with Psi=p. Write M=D_perp F, v=partial_z F, J=det M. Then

    C e_z=J(-M^-1 v,1),  div(C e_z)=0.

It follows by direct integration against tests zero on all material walls that (A^0-A^Psi)p=0, INCLUDING the mass difference. The exact full difference is consequently

    w_j=(A_j^Psi)^-1 (A_j^0-A_j^Psi)s_j.

This does not free the load: s_j=-p on the entire old material wall, and the two actual s_j and forward inverses differ. On a locally dilated tunnel F=a(z)x_perp, the strong transformed Helmholtz operator is

    L_a = Delta_perp + a^2(partial_z^2+1)
          +a'^2(D^2+D)-a a''D-2a a'D partial_z,
    D=x_perp dot grad_perp.

Every coefficient defect annihilates p exactly. Applied to the actual scattered field the forcing is still unknown and need not have the sign of the complete residual. No matching base has appeared. Whole chamber resonance relations and both actual exterior source loads must stay in the reconstruction.

## New physical obstruction under active exact checking

The fixed upper caps are arcs of circles centered at (rho,z)=(3/4,5),(5/4,5), radius 1/2, intersecting at q=(1,5+sqrt(3)/4). Their complete rings have accessible common fluid above q, independently of tunnel reprofiling supported below |z|=7/2.

For azimuthal integer m, sqrt(rho) times a Fourier component obeys the two-dimensional equation with potential

    V_m=1+(1/4-m^2)/rho^2.

Set a=sqrt(3)/4, w=(rho-1)+i(z-5), zeta=(w-i a)/(w+i a). Both circular arcs become the lines arg zeta=+/-pi/3. The transformed potential Q_m has

    partial_x Q_m(0)=16a^2(5/4-m^2)=3(5/4-m^2),

which is nonzero for EVERY integer m. A formal jet calculation indicates that any nonflat solution vanishing on both lines would instead require partial_x Q_m(0)=0: its first degree N is a positive multiple of 3, its degree N+1 term is zero, and the degree N+3 Poisson equation fails the two-line compatibility unless that derivative vanishes. The denominator difference is exactly N/[8(N+1)(N+2)].

If this calculation closes with the finite boundary-order lemma, it excludes arbitrary finite tunnel reprofiles retaining these exposed cap rings, even nonaxisymmetric ones; it does not exclude cap-changing designs or full CB. It pays a physical obstruction missed by the cylinder-only screen, not a residual-by-continuity statement. Full proof and counterchecks are the next action.

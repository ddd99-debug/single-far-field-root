# R005 C012: complete curved-oval reflection remainder for the actual field

Status: AUTHOR_RESEARCH / local exact calculation. This continues the fixed-oval route after C010 and C011. It does not assume that the source wall is analytic, that the oval bounds a compact side, or that a reflected local solution has the required global scattering behavior. The calculation uses the actual field U and its actual Cauchy data on a regular physical outer zero oval.

## Statement and exact local domain

Use a regular neighborhood of the physical outer oval already present in the R002 normalization. Its complexified graph is w=phi(z), with phi holomorphic and phi' nonzero. Shrink to a simply connected chart in which psi=phi^{-1} exists. The identity phi(z)=conjugate(z) on the physical arc gives psi(w)=conjugate(phi(conjugate(w))) in the reflected chart. Define the holomorphic reflection

    R_phi(z,w)=(psi(w),phi(z)).

This fixes the zero graph and is an involution on its local domain. It does not generally preserve the Helmholtz operator off that graph.

Put c=k^2/4 and

    J(t)=sum_(m>=0) (-c t)^m/(m!)^2,
    B(a)=U_z(a,phi(a)).

B is the actual continued outer Cauchy derivative. In terms of the ORIGINAL source q on Gamma_-, it is

    B(a)=lambda p(a,phi(a))+C_q(a)/(4pi)+R_q(a,phi(a)),

with the full original source remainder and the actual branch. It is not a new freely chosen source density. On the physical outer arc B=(i/2)q_+ conjugate(tau_+), where q_+ is the normal derivative of that same actual U, itself fixed by the original q and p.

The exact local representation is

    U(z,w)=-integral_z^{psi(w)}
          B(a) J((z-a)(w-phi(a))) da.                (1)

The path lies in this simply connected chart, and the integrand is holomorphic in a. All powers of the original J series are retained. Formula (1) is proved directly below and is not an imported reflection theorem.

## Direct proof of the full representation

For K(a;z,w)=J((z-a)(w-phi(a))), the series identity

    t J''(t)+J'(t)+cJ(t)=0

gives K_zw=-cK. Let V denote the right side of (1). Differentiating its moving lower endpoint gives

    V_z=B(z)-integral_z^{psi(w)} B(a)K_z da.

On differentiating in w, the upper endpoint contributes zero because K_z(a=psi(w))=J'(0)(w-phi(psi(w)))=0. Thus

    V_zw=-integral B K_zw da=-cV.

On w=phi(z), both endpoints coincide, so V=0 and V_z=B. These are the same Cauchy values as the actual U.

Here is a direct uniqueness check avoiding a hidden analytic-Cauchy theorem. Write D=U-V in coordinates (z,v), where v=w-phi(z). The equation is

    D_zv-phi'(z)D_vv+cD=0.

The trace D(z,0)=0 and the original-coordinate derivative D_z|_(w fixed)=0 imply D_v(z,0)=0 because phi' is nonzero. Expanding D=sum D_n(z)v^n gives

    (n+1)D'_(n+1)-phi'(n+2)(n+1)D_(n+2)+cD_n=0.

Starting with D_0=D_1=0, this recurrence makes every D_n zero. Thus U=V in the local chart. The reflected original phase U# has the identical representation with its actual B#=U#_z(a,phi(a)); no phase has been equated to an auxiliary solution.

## Complete odd-reflection defect

Applying (1) at R_phi(z,w) and reversing the endpoints gives

    U(z,w)+U(R_phi(z,w))
      =integral_z^{psi(w)} B(a)
          [J((psi(w)-a)(phi(z)-phi(a)))
                    -J((z-a)(w-phi(a)))] da.         (2)

This is the full local reflection remainder. Its two kernel arguments are generally different. The term is therefore not erased by the fact that the field vanishes on the fixed oval. When phi is affine the two arguments coincide exactly, recovering the straight-line odd reflection. For a curved oval there is a concrete nonzero curvature term.

Set psi(w)=z+h and a=z+sh, 0<=s<=1, within this analytic chart. Then w=phi(z+h), and the two arguments satisfy

    t_original=-s(1-s)phi' h^2
                 -(s/2)(1-s^2)phi'' h^3+O(h^4),
    t_reflected=-s(1-s)phi' h^2
                 -(s^2/2)(1-s)phi'' h^3+O(h^4).

Thus

    t_reflected-t_original=(1/2)s(1-s)phi'' h^3+O(h^4).

Since J'(0)=-c and B(z+sh)=B(z)+O(h), (2) gives the exact leading jet

    U(z,phi(z+h))+U(z+h,phi(z))
        =-(c/12)B(z)phi''(z)h^4+O(h^5)
        =-(k^2/48)B(z)phi''(z)h^4+O(h^5).           (3)

Consequently a point-to-point odd-reflection rule fails wherever the actual B and curvature derivative phi'' are both nonzero. The remainder starts at fourth order; checking only the boundary value and the first few boundary jets would miss it. If a particular point has B phi''=0, (2), not a blanket vanishing claim, remains the exact formula.

For a circular Schwarz function phi(z)=R0^2/z, this discrepancy can also be checked without a Taylor expansion:

    t_reflected=(R0^2/(zw))t_original.

Off the fixed circle the factor is not one. This is a necessary abstract test of the reflection arrow only. It is not a proposed pair of scattering obstacles or a matching experiment.

## Why this does not yet constrain a compact mixed cycle

In the favorable compact annulus of C008, the actual common-zero graph is w=phi(z). Formula (1) restricted to that graph has coincident endpoints and says U=0 identically. Its U# companion does the same. Hence local reflection of the outer oval adds no further equation for the off-diagonal value on that graph. The actual source restriction is in the continuation of B and phi and in their original global scattering data, not in the coincident-endpoint identity.

To use (2) at an inner mixed cycle, one must continue psi, phi, B and its integration path from the fixed-oval chart. Critical values of w, source walls, and nonclosing actual lifts cannot be crossed by declaration. If a path has accumulated a genuine loop, its integral and source-deck increment must remain. The compact-side and degree-one hypotheses in C008 do not automatically make phi univalent throughout that annulus, so even a global inverse psi is a separate unpaid assertion.

The difference of kernels in (2) is structurally the same complete Riemann-kernel effect retained in the N2b jump, but no global identification with the C010 arc remainder is asserted here. Such an identification would require a legitimate homotopy of the actual integration paths, including their original source turns. Deleting the difference merely because J=1 on a characteristic endpoint would be the same missing-remainder error in another coordinate system.

## Precise next calculation and first unpaid line

The next executable refinement is to continue the local formula (2) along one actual finite mixed branch while keeping each inverse branch and every period increment, then compare its resulting contour with the original source contour in C010. The target would be an explicit equality for the complete off-diagonal correlation, not an odd-reflection assertion. The first unpaid line is global existence and path control of that continuation; no regularity improvement of a smooth source wall supplies it.

This calculation closes one local shortcut and supplies the exact term that would need global control. It does not exclude compact cycles, corner exits or infinity, and proves neither M nor the full uniqueness target.

## Grounding and reproduction

Native SEARCH_006 was saved before its call and its actual result saved after. It returned a harmonic Neumann reflection lemma (arXiv:1807.09903), which does not cover this Helmholtz Dirichlet calculation. Primary web search WEB_009 located Savina, arXiv:1009.1262, on nonlocal Dirichlet reflection. Its PDF download failed with the actual curl error SEC_E_NO_CREDENTIALS. No theorem or proof from that paper is imported, and a search summary is not treated as a read proof. Equations (1)-(3) are established in full directly above.

Reproduce differentiation of both moving endpoints, the Taylor recurrence, the reflection endpoints, and the coefficient integral integral_0^1 s(1-s)ds=1/6. Preserve the full actual B formula rather than treating it as a free density. C001--C007 and the earlier RESULT/STATE/checksum files remain untouched.

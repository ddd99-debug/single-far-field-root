# Full smooth adjoint: the radiation kernel and its sign defect

AUTHOR_UNVERIFIED. Stage11 N controlled round02. Execution backend PHAROS.
This is a calculation at the original hypothetical strictly nested pair
of accepted fact ccec61f8b1a236b2, with its fixed unit plane, both complete
walls, Green convention and all shell modes. No submission is authorized.

Write U for the actual inner total field, q and r for its material-outward
inner and outer conormals, and G for the outgoing inner Dirichlet Green
function, (Delta+k^2)G=-delta. For real smooth f on the COMPLETE outer
wall put lambda=i r f and W_f=integral G f conjugate(r). Then

    Z_lambda=-i W_f,
    K_lambda=Im(q partial_nu- W_f),   C_lambda=0.

The sign K_lambda is the negative of the scalar adjoint A*f in ccec;
its zero set agrees. The complete inner condition has not been discarded.

Let w_f=W_f|Gamma+, and let R(f)=k||F_Wf||^2/(16 pi^2). Reciprocity of
G and the real nature of f give the exact symmetric kernel

    M(x,y)=Re(r(x) conjugate(r(y))) Im G(x,y),
    R(f)=integral integral f(x)f(y) M(x,y) dS_x dS_y.

The imaginary Green kernel is smooth across x=y; its singular free-space
part has imaginary limit k/(4 pi). The forced compact mode W_1=conjugate(U)
has zero outer trace. Its real and imaginary shell components separately
imply ImG applied to Re r and Im r is zero. Consequently

    integral M(x,y)dS_y=0,
    R(f)=-1/2 integral integral (f(x)-f(y))^2 M(x,y)dS_x dS_y.

This is not a nonnegative jump-weight formula: M is positive near the
diagonal wherever r!=0 and ImG(x,x)>0. The latter follows from the
positive radiated norm of the original inner Green point source. Thus
the displayed weight -M has a genuinely negative near-diagonal part.
This checks only this proposed local-sign mechanism, not the absence
of some different symmetrization using K=0.

For the actual phase current J=Im(conjugate(U) grad U), rho=|U|^2,
write W_f/conjugate(U)=a+i b only on {U!=0}. Direct substitution gives

    div(rho grad a)+2 J dot grad b=0,
    div(rho grad b)-2 J dot grad a=0.

The current term is skew and cannot be deleted. On a regular inner
patch, K=0 means partial_nu- W_f=mu conjugate(q), mu real, and the
accepted ccec collar expansion gives

    a|Gamma-=mu, b|Gamma-=0,
    b(y+t nu-)=t^2 [j_q dot grad_Gamma mu]/(3|q|^2)+O(t^3),
    j_q=Im(conjugate(q) grad_Gamma q).

For any real smooth extension Phi into the shell with outer trace f,
the undivided bilinear Green current gives

    R(f)=-Im integral_Omega grad Phi dot (U grad W_f-W_f grad U).

In a region where the quotient is defined, its integrand is
grad Phi dot (rho grad b-2a J). The undivided identity is global and
includes every zero of U. No removal of nodal sets is permitted.

First unpaid arrow: K=0 has not been shown to make this signed
physical-current integral zero. Even that kernel theorem would give
a range-closure result at a hypothetical pair, not exclusion of the
original fixed pair. The continuing calculation must use the complete
inner equation and retain the outer shell/exterior normal derivatives.
